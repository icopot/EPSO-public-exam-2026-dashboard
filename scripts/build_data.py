"""Builds the CSV files in ../data from inputs.py and tax2026.py."""
import csv, os
from inputs import *
from tax2026 import MODELS

OUT = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(OUT, exist_ok=True)
CODES = [c for c, *_ in COUNTRIES]
NAME = {c: n for c, n, *_ in COUNTRIES}
CUR = {c: cur for c, _n, _l, cur in COUNTRIES}
FX_2022 = {"CZK": 24.566, "DKK": 7.4396, "HUF": 391.29, "PLN": 4.6861, "RON": 4.9313, "SEK": 10.6296}

REGION = {  # UN M49 geoscheme; Cyprus assigned to Southern Europe (as in EuroVoc)
    "DK": "Northern", "EE": "Northern", "FI": "Northern", "IE": "Northern", "LV": "Northern",
    "LT": "Northern", "SE": "Northern",
    "AT": "Western", "BE": "Western", "FR": "Western", "DE": "Western", "LU": "Western", "NL": "Western",
    "HR": "Southern", "CY": "Southern", "EL": "Southern", "IT": "Southern", "MT": "Southern",
    "PT": "Southern", "SI": "Southern", "ES": "Southern",
    "BG": "Eastern", "CZ": "Eastern", "HU": "Eastern", "PL": "Eastern", "RO": "Eastern", "SK": "Eastern",
}
YOUTH_REGIME = {
    "PT": "IRS Jovem: under-35s get 100% exemption in year 1 of work, then 75/50/25% (cap 55x IAS)",
    "PL": "Under-26 relief: no PIT on employment income up to PLN 85,528/year",
    "HU": "Under-25 PIT exemption up to the average wage",
    "EL": "Under-25: 0% on income up to EUR 20,000; age 26-30: 9% in the EUR 10-20k bracket",
    "HR": "Under-25: 100% PIT reduction; age 25-30: 50% reduction",
}

def w(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(header)
        wr.writerows(rows)

r1 = lambda x: None if x is None else round(x, 1)
r2 = lambda x: None if x is None else round(x, 2)
r4 = lambda x: None if x is None else round(x, 4)

# ---------------------------------------------------------------- Dim_Country
w("Dim_Country.csv",
  ["CountryCode", "ISO3", "CountryName", "Region", "Currency2026", "EuroArea2026", "MainTestLanguage"],
  [[c, ISO3[c], NAME[c], REGION[c], CUR[c], "Yes" if CUR[c] == "EUR" else "No", lang]
   for c, _n, lang, _cur in COUNTRIES])

# ---------------------------------------------------------------- Fact_EPSO
assert sum(APPLICANTS.values()) == APPLICANTS_TOTAL_PUBLISHED, sum(APPLICANTS.values())
w("Fact_EPSO.csv", ["CountryCode", "Applicants"], [[c, APPLICANTS[c]] for c in CODES])

# ---------------------------------------------------------------- Fact_TestLanguage
assert sum(a for a, _ in TEST_LANGUAGE.values()) == TEST_TOTAL_PUBLISHED[0]
assert sum(t for _, t in TEST_LANGUAGE.values()) == TEST_TOTAL_PUBLISHED[1]
w("Fact_TestLanguage.csv", ["TestLanguage", "Applicants", "TestTakers"],
  [[l, a, t] for l, (a, t) in TEST_LANGUAGE.items()])

# ---------------------------------------------------------------- Fact_Population
w("Fact_Population.csv",
  ["CountryCode", "PopTotal", "Pop25_29", "Pop30_34", "Pop25_34", "TertiaryShare25_34", "Graduates25_34"],
  [[c, POP_TOTAL[c], POP_25_29[c], POP_30_34[c], POP_25_29[c] + POP_30_34[c], TERTIARY_25_34[c],
    round((POP_25_29[c] + POP_30_34[c]) * TERTIARY_25_34[c] / 100)] for c in CODES])

# ---------------------------------------------------------------- Fact_Unemployment
w("Fact_Unemployment.csv",
  ["CountryCode", "YouthUnemp15_24", "GradUnemp25_39", "GradUnempFlag"],
  [[c, UNEMP_15_24_2025[c], UNEMP_TERT_25_39_2025[c], UNEMP_TERT_FLAGS.get(c, "")] for c in CODES])

# ---------------------------------------------------------------- Fact_Prices (purchasing power)
def lci(year, c):
    v = LCI[year][c]
    if v is None and year == 2025 and c == "BE":       # BE 2025 not published: EU growth applied
        v = LCI[2024]["BE"] * LCI[2025]["EU"] / LCI[2024]["EU"]
    return v

def real_change(c, y0, y1):
    a, b = lci(y0, c), lci(y1, c)
    if a is None or b is None: return None
    return ((b / a) / (HICP[y1][c] / HICP[y0][c]) - 1) * 100

prices = []
for c in CODES:
    prices.append([c, PLI_2024[c], HICP[2010][c], HICP[2019][c], HICP[2025][c],
                   r1(lci(2010, c)), r1(lci(2019, c)), r1(lci(2025, c)),
                   r1(real_change(c, 2010, 2025)), r1(real_change(c, 2019, 2025)),
                   "BE 2025 LCI estimated with EU27 growth" if c == "BE" else
                   ("MT: LCI 2010 not available" if c == "MT" else "")])
w("Fact_Prices.csv",
  ["CountryCode", "PLI2024", "HICP2010", "HICP2019", "HICP2025", "WageIndex2010", "WageIndex2019",
   "WageIndex2025", "RealWageChange2010_2025", "RealWageChange2019_2025", "Note"], prices)

# ---------------------------------------------------------------- Fact_Salaries
def growth_2026(c):
    g = LCI_YOY_2026Q2[c]
    if g is None:
        g = (lci(2025, c) / LCI[2024][c] - 1) * 100
    return g

sal, tax_rows = [], []
for c in CODES:
    cur = CUR[c]
    fx22 = FX_2022.get(cur, 1.0)
    fx25 = FX_2025[c]
    tert = SES_TERTIARY[c] if SES_TERTIARY[c] else SES_ALL[c] * SES_TERTIARY_EU / SES_ALL_EU
    high22 = tert * SES_UNDER30[c] / SES_ALL[c]
    low22 = SES_UNDER30[c]
    up = lci(2025, c) / LCI[2022][c] * (1 + growth_2026(c) / 100)
    res = {}
    for k, g22 in (("Low", low22), ("High", high22), ("Mid", (low22 + high22) / 2)):
        g_nac = g22 * fx22 * up
        sic, tax = MODELS[c](g_nac)
        res[k] = (g_nac / fx25, sic / fx25, tax / fx25, (g_nac - sic - tax) / fx25)
    gross, sic, tax, net = res["Mid"]
    epso = (EPSO_AD5_NET_NOEXPAT_SINGLE if c == "BE" else EPSO_AD5_NET_EXPAT_SINGLE) * 12
    pli_be = PLI_2024["BE"]
    net_pps = net / (PLI_2024[c] / 100)
    epso_pps = epso / (pli_be / 100)
    sal.append([c, cur, r4(fx25), round(tert), round(SES_UNDER30[c]), round(SES_ALL[c]), r4(up),
                round(res["Low"][0]), round(res["High"][0]), round(gross), round(sic), round(tax),
                round(net), round(res["Low"][3]), round(res["High"][3]), r4(net / gross), round(net_pps),
                epso, round(epso_pps), r2(epso / net), r2(epso_pps / net_pps),
                "Imputed (EU tertiary premium)" if SES_TERTIARY[c] is None else ""])

w("Fact_Salaries.csv",
  ["CountryCode", "Currency", "FX2025", "SES2022_Tertiary_EUR", "SES2022_Under30_EUR", "SES2022_All_EUR",
   "Uprating2022_2026", "GradGross2026_Low", "GradGross2026_High", "GradGross2026", "GradSIC2026",
   "GradTax2026", "GradNet2026", "GradNet2026_Low", "GradNet2026_High", "NetToGross", "GradNet2026_PPS",
   "EPSONetAnnual", "EPSONetAnnual_PPS", "EPSOToLocalNet_Nominal", "EPSOToLocalNet_Real", "Note"], sal)

# ---------------------------------------------------------------- Param_EPSO
w("Param_EPSO.csv", ["Parameter", "Value", "Unit", "Source"], [
    ["AD5 step 1 basic salary", EPSO_AD5_BASIC_MONTHLY, "EUR/month", "eu-careers salary grid (1 Jul 2025; 2026 update not yet adopted)"],
    ["AD5 net, single, with expatriation allowance", EPSO_AD5_NET_EXPAT_SINGLE, "EUR/month", "eu-careers salary examples"],
    ["AD5 net, single, without expatriation allowance", EPSO_AD5_NET_NOEXPAT_SINGLE, "EUR/month", "eu-careers salary examples"],
    ["Duty station assumed", "Brussels", "", "Belgian nationals: no expatriation allowance"],
    ["Price level index Belgium (EU27=100)", PLI_2024["BE"], "index", "Eurostat prc_ppp_ind 2024"],
    ["Applicants (final)", APPLICANTS_TOTAL_PUBLISHED, "people", "EPSO news 19906"],
    ["Test takers, Part 1 (9-13 Nov 2026)", TEST_TOTAL_PUBLISHED[1], "people", "EPSO news 20946"],
])
print("ok")

# ---------------------------------------------------------------- Param_Tax_2026
PWC = "https://taxsummaries.pwc.com/{}/individual/taxes-on-personal-income"
PWC_SLUG = {"AT": "austria", "BE": "belgium", "BG": "bulgaria", "HR": "croatia", "CY": "cyprus",
    "CZ": "czech-republic", "DK": "denmark", "EE": "estonia", "FI": "finland", "FR": "france",
    "DE": "germany", "EL": "greece", "HU": "hungary", "IE": "ireland", "IT": "italy", "LV": "latvia",
    "LT": "lithuania", "LU": "luxembourg", "MT": "malta", "NL": "netherlands", "PL": "poland",
    "PT": "portugal", "RO": "romania", "SK": "slovak-republic", "SI": "slovenia", "ES": "spain",
    "SE": "sweden"}
RULES = {
 "AT": ("PIT 0/20/30/40/48/50/55% (thresholds 13,539 / 21,992 / 36,458 / 70,365 / 104,859 / 1m); 13th-14th salary at 6% after 620 exempt; Verkehrsabsetzbetrag 496; employee SSC 18.07% (17.07% on 13th-14th)", "No", ""),
 "BE": ("PIT 25/40/45/50% (16,710 / 29,490 / 51,070); tax-free amount 11,170; lump-sum expenses 30% max 6,070; municipal surcharge 7%; SSC 13.07% + special SSC", "No", ""),
 "BG": ("Flat 10% on gross minus SSC; employee SSC 13.78% capped at EUR 2,111.64/month", "Matches Eurostat 2025", ""),
 "HR": ("PIT 22.4% / 32.4% (average local rates, threshold 60,000) after EUR 7,200 allowance; pension contributions 20%", "Calibrated on Eurostat 2025", ""),
 "CY": ("0% to 22,000; 20% to 32,000; 25% to 42,000; 30% to 72,000; 35% above; social insurance 8.8% + GHS 2.65% (deductible)", "Yes", "https://www.ey.com/en_cy/technical/tax-alert/tax-legi-february-2026"),
 "CZ": ("15% / 23% (threshold CZK 1,762,812); taxpayer credit CZK 30,840; employee social 7.1% + health 4.5%", "Matches Eurostat 2025", ""),
 "DK": ("AM contribution 8%; personal allowance DKK 54,100; bottom tax 12.01%; average municipal tax 25.05%; middle/top tax 7.5% above 641,200 / 777,900; employment allowance 12.75% max 63,300; ATP DKK 1,188", "No", ""),
 "EE": ("Flat 22%; universal basic exemption EUR 700/month (tax hump abolished); unemployment insurance 1.6% (2nd pension pillar excluded)", "Yes", "https://emta.ee/uudised/maksumuudatused-2026"),
 "FI": ("State scale 12.64/19/30.25/33.25/37.5% (22,000 / 32,600 / 40,100 / 52,100); average municipal tax 7.57%; medical care contribution 1.10%; earned income credit max 3,430; employee pension 7.30%, unemployment 0.89%, daily allowance 0.84%", "Partly", "https://www.veronmaksajat.fi/neuvot/henkiloverotus/tyo-elake-ja-etuudet/ansiotulojen-verot-ja-maksut/valtion-tulovero/"),
 "FR": ("Income tax 0/11/30/41/45% (11,600 / 29,579 / 84,577 / 181,917); 10% expense allowance; decote; CSG-CRDS 9.7% on 98.25% (6.8% deductible); employee SSC 11.45%", "No", ""),
 "DE": ("2026 tariff (basic allowance 12,348); solidarity surcharge only above 20,350 of tax; employee SSC: pension 9.3%, unemployment 1.3%, health 7.3% + 1.45%, care 1.8% + 0.6% childless; ceilings 101,400 / 69,750", "Partly (SSC)", "https://taxsummaries.pwc.com/germany/individual/other-taxes"),
 "EL": ("9/20/26/34/39/44% (10k steps to 40k, then 60k); tax reduction EUR 777 minus 2% above 12,000; employee SSC 13.37%", "No", ""),
 "HU": ("Flat 15%; employee contributions 18.5%", "Matches Eurostat 2025", ""),
 "IE": ("20% to 44,000, 40% above; credits: personal 2,000 + employee 2,000 + rent 1,000 (assumes renting); USC 0.5/2/3/8% (12,012 / 28,700 / 70,044); PRSI 4.2% (4.35% from Oct)", "No", ""),
 "IT": ("IRPEF 23/33/43% (28,000 / 50,000); employment credit art. 13 TUIR; cuneo fiscale extra deduction 1,000 (20-32k, tapering to 40k); regional/municipal 1.73% (OECD calibration); INPS 9.49%", "Partly (IRPEF)", "https://taxsummaries.pwc.com/italy/individual/taxes-on-personal-income"),
 "LV": ("25.5% to 105,300, 33% above; non-taxable minimum EUR 550/month; employee SSC 10.5%", "No", ""),
 "LT": ("20/25/32% (36 and 60 average wages); NPD max 747/month tapering; employee SSC 19.5%", "No", ""),
 "LU": ("Class 1 tariff 0-42% + 7% employment fund; deductions 540 + 396 + 480; employee tax credit up to 696; SSC pension 8%, health 3.05%, care 1.4%", "No", ""),
 "MT": ("Single rates 0/15/25/35% (12,000 / 16,000 / 60,000); Class 1 SSC 10% capped (~EUR 2,923/year)", "No", ""),
 "NL": ("Box 1 35.75/37.56/49.50% (38,883 / 78,426); general credit 3,115 (taper 6.398% from 29,736); labour credit max 5,685 (taper 6.51% from 45,592); national insurance 27.65% inside bracket 1 shown as SIC", "Yes", "https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen"),
 "PL": ("12% / 32% (120,000); tax-free 30,000; costs 3,000; employee SSC 13.71%; health 9% (not deductible)", "Matches Eurostat 2025", ""),
 "PT": ("IRS 2026 9 brackets 12.5% to 48% (thresholds +3.51%, rates 2nd-5th -0.3pp); specific deduction 4,587.09; general credit 250; SSC 11%", "Yes", "https://www.cgd.pt/Site/Saldo-Positivo/leis-e-impostos/Pages/novidades-IRS.aspx"),
 "RO": ("Flat 10% on gross minus contributions; CAS 25% + CASS 10%", "Matches Eurostat 2025", ""),
 "SK": ("19/25/30/35% (43,983.32 / 60,349.21 / 75,010.32); NCZD 5,966.76 tapering; employee social 9.4% + health 5% (from 2026)", "Yes", "https://www.forvismazars.com/sk/en/insights/publications-and-events/cee-tax-guide-2026"),
 "SI": ("16/26/33/39/50% (9,721 / 28,592 / 57,185 / 82,346); general allowance ~5,718; SSC 22.1% + LTC 1% + flat health contribution 37.17/month", "No", ""),
 "ES": ("State + Madrid regional scales; work-income reduction; personal minimum 5,550; other expenses 2,000; employee SSC 6.50% (incl. MEI 0.15%)", "No", ""),
 "SE": ("Average municipal tax 32.38%; state tax 20% above SEK 643,000; basic allowance and job tax credit (PBB 59,200); pension fee 7% fully credited; public service fee", "No", ""),
}
from validate_util import check
trows = []
for c in CODES:
    rule, ver, url = RULES[c]
    d67, d100 = check(c)
    trows.append([c, rule, ver, url or PWC.format(PWC_SLUG[c]), d67, d100, YOUTH_REGIME.get(c, "")])
w("Param_Tax_2026.csv", ["CountryCode", "Rules2026", "Verified", "SourceURL",
                         "CheckVsEurostat2025_AW67_pp", "CheckVsEurostat2025_AW100_pp",
                         "YouthRegimeNotApplied"], trows)
print("tax params ok")
