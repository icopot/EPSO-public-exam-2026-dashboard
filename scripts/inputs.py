"""Raw inputs fetched from primary sources (Eurostat API, EPSO).
Every block lists the exact API query used so the numbers can be re-checked.
Retrieved 27 Nov 2026.
"""

COUNTRIES = [
    # code, ISO2 (Eurostat), name, EU-staff test language, currency 2026
    ("AT", "Austria", "German", "EUR"),
    ("BE", "Belgium", "French/Dutch", "EUR"),
    ("BG", "Bulgaria", "Bulgarian", "EUR"),
    ("HR", "Croatia", "Croatian", "EUR"),
    ("CY", "Cyprus", "Greek", "EUR"),
    ("CZ", "Czechia", "Czech", "CZK"),
    ("DK", "Denmark", "Danish", "DKK"),
    ("EE", "Estonia", "Estonian", "EUR"),
    ("FI", "Finland", "Finnish", "EUR"),
    ("FR", "France", "French", "EUR"),
    ("DE", "Germany", "German", "EUR"),
    ("EL", "Greece", "Greek", "EUR"),
    ("HU", "Hungary", "Hungarian", "HUF"),
    ("IE", "Ireland", "English", "EUR"),
    ("IT", "Italy", "Italian", "EUR"),
    ("LV", "Latvia", "Latvian", "EUR"),
    ("LT", "Lithuania", "Lithuanian", "EUR"),
    ("LU", "Luxembourg", "French/German", "EUR"),
    ("MT", "Malta", "Maltese", "EUR"),
    ("NL", "Netherlands", "Dutch", "EUR"),
    ("PL", "Poland", "Polish", "PLN"),
    ("PT", "Portugal", "Portuguese", "EUR"),
    ("RO", "Romania", "Romanian", "RON"),
    ("SK", "Slovakia", "Slovak", "EUR"),
    ("SI", "Slovenia", "Slovenian", "EUR"),
    ("ES", "Spain", "Spanish", "EUR"),
    ("SE", "Sweden", "Swedish", "SEK"),
]
ISO3 = {"AT": "AUT", "BE": "BEL", "BG": "BGR", "HR": "HRV", "CY": "CYP", "CZ": "CZE",
        "DK": "DNK", "EE": "EST", "FI": "FIN", "FR": "FRA", "DE": "DEU", "EL": "GRC",
        "HU": "HUN", "IE": "IRL", "IT": "ITA", "LV": "LVA", "LT": "LTU", "LU": "LUX",
        "MT": "MLT", "NL": "NLD", "PL": "POL", "PT": "PRT", "RO": "ROU", "SK": "SVK",
        "SI": "SVN", "ES": "ESP", "SE": "SWE"}

# ---------------------------------------------------------------- EPSO
# https://selection.eu-careers.europa.eu/en/news/ad5-graduates-final-number-candidates/19906
# Final applicants by Member State (posted 08/05/2026, updated 25/06/2026). Total 174,727.
APPLICANTS = {
    "AT": 1705, "BE": 7996, "BG": 1460, "HR": 1208, "CY": 670, "CZ": 1717, "DK": 987,
    "EE": 381, "FI": 2700, "FR": 10939, "DE": 11699, "EL": 10085, "HU": 1271,
    "IE": 1730, "IT": 79343, "LV": 537, "LT": 724, "LU": 630, "MT": 299, "NL": 2729,
    "PL": 5777, "PT": 5033, "RO": 7420, "SK": 1659, "SI": 435, "ES": 13789, "SE": 1804,
}
APPLICANTS_TOTAL_PUBLISHED = 174727

# https://selection.eu-careers.europa.eu/en/news/ad5-graduates-over-75000-candidates-took-part-first-testing-phase/20946
# Part 1 (reasoning tests, 9-13 Nov 2026), by LANGUAGE SELECTED FOR TESTING (not nationality).
# language: (applicants, test_takers)
TEST_LANGUAGE = {
    "Italian": (67476, 24711), "English": (27975, 12423), "French": (15624, 7530),
    "Spanish": (12031, 6106), "German": (10961, 5055), "Greek": (8479, 4243),
    "Romanian": (5691, 2732), "Polish": (4762, 2129), "Portuguese": (4475, 1866),
    "Dutch": (4225, 2150), "Finnish": (2221, 969), "Swedish": (1584, 651),
    "Czech": (1535, 650), "Slovak": (1241, 646), "Bulgarian": (1116, 678),
    "Hungarian": (1083, 658), "Croatian": (1079, 635), "Danish": (846, 302),
    "Lithuanian": (595, 364), "Latvian": (423, 254), "Slovenian": (357, 210),
    "Estonian": (286, 160), "Maltese": (175, 92), "Irish": (142, 60),
}
TEST_TOTAL_PUBLISHED = (174382, 75274)

# https://eu-careers.europa.eu/benefits-and-pay/salary-and-allowances/salary-levels-and-progression_en
EPSO_AD5_BASIC_MONTHLY = 6152.64          # grid from 1 July 2025 (2026 update not yet adopted)
EPSO_AD5_NET_EXPAT_SINGLE = 5734          # monthly net, Brussels/Luxembourg, single, with expat allowance
EPSO_AD5_NET_NOEXPAT_SINGLE = 4749        # monthly net, single, no expat allowance (nationals of duty-station country)

# ---------------------------------------------------------------- EUROSTAT
# Population 1 Jan 2025, demo_pjangroup (sex=T, unit=NR). 2026 not yet published (checked).
POP_TOTAL = {"BE": 11883495, "BG": 6437360, "CZ": 10909500, "DK": 5992734, "DE": 83577140,
    "EE": 1369995, "IE": 5440278, "EL": 10372335, "ES": 49128297, "FR": 68882600,
    "HR": 3874350, "IT": 58943464, "CY": 982966, "LV": 1860565, "LT": 2890664,
    "LU": 681973, "HU": 9539502, "MT": 574250, "NL": 18044027, "AT": 9197213,
    "PL": 36497495, "PT": 10749635, "RO": 19043151, "SI": 2130850, "SK": 5419451,
    "FI": 5635971, "SE": 10587710}
POP_25_29 = {"BE": 740188, "BG": 270718, "CZ": 530337, "DK": 407325, "DE": 4964993,
    "EE": 67753, "IE": 328096, "EL": 516871, "ES": 2697971, "FR": 3923846, "HR": 231346,
    "IT": 3036266, "CY": 66112, "LV": 81617, "LT": 158685, "LU": 51398, "HU": 535482,
    "MT": 50791, "NL": 1184374, "AT": 577659, "PL": 1974906, "PT": 713597, "RO": 992052,
    "SI": 111318, "SK": 289601, "FI": 339824, "SE": 628626}
POP_30_34 = {"BE": 787629, "BG": 342893, "CZ": 689599, "DK": 413233, "DE": 5249263,
    "EE": 88157, "IE": 344293, "EL": 541539, "ES": 2873686, "FR": 4076937, "HR": 229020,
    "IT": 3196769, "CY": 78091, "LV": 116706, "LT": 201498, "LU": 55459, "HU": 611457,
    "MT": 58140, "NL": 1218065, "AT": 637047, "PL": 2399832, "PT": 729077, "RO": 1071040,
    "SI": 119443, "SK": 364196, "FI": 383005, "SE": 771034}

# Tertiary attainment (ISCED 5-8), age 25-34, 2025, % - edat_lfse_03 (sex=T, unit=PC)
TERTIARY_25_34 = {"BE": 52.7, "BG": 41.2, "CZ": 36.0, "DK": 52.5, "DE": 40.9, "EE": 44.3,
    "IE": 66.8, "EL": 42.8, "ES": 52.5, "FR": 55.8, "HR": 42.0, "IT": 31.1, "CY": 60.0,
    "LV": 44.7, "LT": 60.8, "LU": 65.2, "HU": 32.6, "MT": 47.7, "NL": 56.1, "AT": 43.7,
    "PL": 45.2, "PT": 42.5, "RO": 23.0, "SI": 42.8, "SK": 36.3, "FI": 38.2, "SE": 53.6}

# Youth unemployment 15-24, annual 2025, % of labour force - une_rt_a (sex=T, unit=PC_ACT)
UNEMP_15_24_2025 = {"BE": 17.4, "BG": 13.1, "CZ": 10.4, "DK": 13.8, "DE": 7.1, "EE": 20.7,
    "IE": 11.8, "EL": 19.1, "ES": 24.9, "FR": 19.8, "HR": 18.3, "IT": 20.6, "CY": 13.5,
    "LV": 14.8, "LT": 14.1, "LU": 19.4, "HU": 13.9, "MT": 9.6, "NL": 8.8, "AT": 11.5,
    "PL": 12.2, "PT": 19.5, "RO": 26.1, "SI": 12.1, "SK": 15.3, "FI": 21.8, "SE": 24.3}
UNEMP_15_24_2025_EU = 15.2

# Unemployment of tertiary graduates aged 25-39, 2025, % - lfsa_urgaed (isced11=ED5-8, sex=T)
# flags: ES, FR 'd' (definition differs); SI 'u' (low reliability)
UNEMP_TERT_25_39_2025 = {"BE": 4.4, "BG": 1.8, "CZ": 2.0, "DK": 6.7, "DE": 3.9, "EE": 5.8,
    "IE": 3.7, "EL": 9.3, "ES": 7.0, "FR": 5.9, "HR": 4.0, "IT": 5.0, "CY": 4.4, "LV": 4.1,
    "LT": 4.2, "LU": 5.2, "HU": 2.5, "MT": 2.6, "NL": 2.9, "AT": 4.4, "PL": 1.7, "PT": 5.1,
    "RO": 2.2, "SI": 3.2, "SK": 3.0, "FI": 5.5, "SE": 6.1}
UNEMP_TERT_25_39_2025_EU = 4.6
UNEMP_TERT_FLAGS = {"ES": "d", "FR": "d", "SI": "u"}

# Price level index, actual individual consumption, EU27=100, 2024 (latest) - prc_ppp_ind
PLI_2024 = {"BE": 118.7, "BG": 56.9, "CZ": 80.2, "DK": 142.8, "DE": 109.1, "EE": 96.5,
    "IE": 141.2, "EL": 83.0, "ES": 90.7, "FR": 107.9, "HR": 73.3, "IT": 98.1, "CY": 95.1,
    "LV": 77.2, "LT": 78.2, "LU": 150.7, "HU": 68.3, "MT": 93.1, "NL": 121.0, "AT": 119.7,
    "PL": 70.2, "PT": 85.0, "RO": 57.4, "SI": 91.0, "SK": 81.1, "FI": 127.2, "SE": 123.0}

# HICP annual average index (2015=100), CP00 - prc_hicp_aind
HICP = {
    2010: {"EU": 93.03, "BE": 92.09, "BG": 96.66, "CZ": 92.6, "DK": 94.1, "DE": 92.7, "EE": 87.96,
           "IE": 96.2, "EL": 99.27, "ES": 94.08, "FR": 94.05, "HR": 92.55, "IT": 92.6, "CY": 95.09,
           "LV": 92.96, "LT": 92.43, "LU": 91.44, "HU": 89.47, "MT": 91.79, "NL": 92.05,
           "AT": 90.14, "PL": 92.7, "PT": 93.22, "RO": 87.73, "SI": 93.86, "SK": 91.69,
           "FI": 90.83, "SE": 96.43},
    2019: {"EU": 105.04, "BE": 107.77, "BG": 104.99, "CZ": 107.8, "DK": 102.5, "DE": 105.5,
           "EE": 110.50, "IE": 101.7, "EL": 102.46, "ES": 104.26, "FR": 104.95, "HR": 103.04,
           "IT": 103.2, "CY": 100.78, "LV": 108.53, "LT": 109.47, "LU": 105.93, "HU": 109.46,
           "MT": 105.54, "NL": 105.78, "AT": 106.98, "PL": 104.8, "PT": 103.71, "RO": 108.15,
           "SI": 105.11, "SK": 106.33, "FI": 103.58, "SE": 106.93},
    2025: {"EU": 132.86, "BE": 135.49, "BG": 142.50, "CZ": 155.4, "DK": 121.3, "DE": 131.9,
           "EE": 162.57, "IE": 121.9, "EL": 122.75, "ES": 126.65, "FR": 124.43, "HR": 137.82,
           "IT": 124.3, "CY": 118.06, "LV": 150.85, "LT": 155.99, "LU": 127.93, "HU": 173.96,
           "MT": 125.90, "NL": 135.86, "AT": 139.01, "PL": 153.7, "PT": 124.83, "RO": 160.06,
           "SI": 131.04, "SK": 149.23, "FI": 122.01, "SE": 132.35},
}

# Labour cost index - wages and salaries (D11), NACE B-S, index 2020=100 - lc_lci_r2_a
LCI = {
    2010: {"EU": 79.9, "BE": 84.7, "BG": 48.6, "CZ": 61.5, "DK": 84.1, "DE": 77.1, "EE": 55.4,
           "IE": 88.4, "EL": 114.6, "ES": 88.6, "FR": 84.1, "HR": 86.5, "IT": 88.3, "CY": 103.0,
           "LV": 52.9, "LT": 40.7, "LU": 78.9, "HU": 50.3, "MT": None, "NL": 82.2, "AT": 73.7,
           "PL": 63.4, "PT": 91.2, "RO": 33.4, "SI": 79.3, "SK": 60.6, "FI": 85.6, "SE": 78.0},
    2019: {"EU": 96.7, "BE": 98.5, "BG": 92.0, "CZ": 91.0, "DK": 97.6, "DE": 97.8, "EE": 97.7,
           "IE": 97.0, "EL": 96.4, "ES": 96.3, "FR": 98.0, "HR": 99.7, "IT": 96.0, "CY": 101.5,
           "LV": 94.5, "LT": 90.5, "LU": 99.3, "HU": 92.1, "MT": 95.8, "NL": 94.2, "AT": 93.8,
           "PL": 94.3, "PT": 91.8, "RO": 92.7, "SI": 95.5, "SK": 91.1, "FI": 98.4, "SE": 97.6},
    2022: {"EU": 105.7, "BE": 107.2, "BG": 125.5, "CZ": 106.1, "DK": 104.5, "DE": 105.0,
           "EE": 115.8, "IE": 108.3, "EL": 106.0, "ES": 103.4, "FR": 104.9, "HR": 112.0,
           "IT": 101.0, "CY": 108.0, "LV": 114.3, "LT": 125.4, "LU": 107.6, "HU": 127.5,
           "MT": 106.7, "NL": 103.5, "AT": 106.6, "PL": 120.6, "PT": 105.3, "RO": 116.9,
           "SI": 110.4, "SK": 112.0, "FI": 105.5, "SE": 105.8},
    2024: {"EU": 117.0, "BE": 119.0, "BG": 163.9, "CZ": 120.1, "DK": 111.5, "DE": 115.5,
           "EE": 138.7, "IE": 119.5, "EL": 118.5, "ES": 112.9, "FR": 112.5, "HR": 147.5,
           "IT": 107.0, "CY": 120.6, "LV": 142.6, "LT": 155.8, "LU": 116.8, "HU": 166.0,
           "MT": 114.7, "NL": 116.0, "AT": 123.1, "PL": 153.5, "PT": 118.7, "RO": 155.2,
           "SI": 129.7, "SK": 130.4, "FI": 111.8, "SE": 114.2},
    2025: {"EU": 121.8, "BE": None, "BG": 185.6, "CZ": 128.1, "DK": 114.4, "DE": 120.0,
           "EE": 149.4, "IE": 124.1, "EL": 128.2, "ES": 116.3, "FR": 114.5, "HR": 164.1,
           "IT": 110.2, "CY": 124.7, "LV": 153.7, "LT": 169.8, "LU": 120.9, "HU": 181.6,
           "MT": 114.2, "NL": 122.9, "AT": 127.1, "PL": 167.1, "PT": 126.5, "RO": 170.9,
           "SI": 143.0, "SK": 139.2, "FI": 116.4, "SE": 118.6},
}
# LCI wages, % change 2026-Q2 vs 2025-Q2 (NSA) - lc_lci_r2_q
LCI_YOY_2026Q2 = {"BE": None, "BG": 9.9, "CZ": 5.6, "DK": None, "DE": 2.9, "EE": 6.5, "IE": 3.9,
    "EL": 4.0, "ES": 4.7, "FR": 2.1, "HR": 8.7, "IT": 1.8, "CY": 3.9, "LV": 4.1, "LT": 9.3,
    "LU": 1.5, "HU": 7.9, "MT": 2.9, "NL": 4.4, "AT": 3.2, "PL": 4.7, "PT": 3.7, "RO": 3.2,
    "SI": 6.9, "SK": 2.7, "FI": 3.2, "SE": None}

# Structure of Earnings Survey 2022, mean annual gross earnings, EUR, NACE B-S_X_O, firms 10+
# earn_ses22_30 (isced11=ED5-8 and TOTAL) ; earn_ses22_27 (age=Y_LT30 and TOTAL)
SES_TERTIARY = {"BE": 65186, "BG": 18326, "CZ": 32562, "DK": 76638, "DE": 75732, "EE": 26966,
    "IE": 66790, "EL": 29706, "ES": 40809, "FR": 50736, "HR": 23690, "IT": 46588, "CY": 39608,
    "LV": 25547, "LT": 29732, "LU": 103390, "HU": 25767, "MT": None, "NL": 68139, "AT": 69993,
    "PL": 22401, "PT": 35273, "RO": 25039, "SI": 39417, "SK": 26554, "FI": 57995, "SE": 53707}
SES_TERTIARY_EU = 50948
SES_ALL = {"BE": 53642, "BG": 12592, "CZ": 22285, "DK": 65622, "DE": 51042, "EE": 22763,
    "IE": 53862, "EL": 24513, "ES": 31186, "FR": 40679, "HR": 16802, "IT": 36715, "CY": 30042,
    "LV": 19486, "LT": 23174, "LU": 74542, "HU": 16563, "MT": 30710, "NL": 50942, "AT": 52526,
    "PL": 17388, "PT": 23112, "RO": 16592, "SI": 30082, "SK": 19501, "FI": 49426, "SE": 46956}
SES_ALL_EU = 39058
SES_UNDER30 = {"BE": 38114, "BG": 12496, "CZ": 18901, "DK": 44389, "DE": 34307, "EE": 21542,
    "IE": 36983, "EL": 16734, "ES": 22954, "FR": 27589, "HR": 14013, "IT": 27060, "CY": 19616,
    "LV": 18011, "LT": 22440, "LU": 48369, "HU": 14411, "MT": 26464, "NL": 34109, "AT": 37371,
    "PL": 14435, "PT": 17452, "RO": 14724, "SI": 24430, "SK": 16600, "FI": 37410, "SE": 40169}

# Annual net earnings (Eurostat-OECD tax-benefit model) 2025, single no children - earn_nt_net
# Values in national currency (euro-area countries incl. BG and HR in EUR).
AW_GROSS = {  # P1_NCH_AW100, GRS
    2019: {"BE": 49783, "BG": 7851.91, "CZ": 410579, "DK": 432300, "DE": 51800, "EE": 16816.73,
           "IE": 52845, "EL": 20301, "ES": 27292.47, "FR": 39106.82, "HR": 13245.04, "IT": 31369,
           "CY": 22332, "LV": 12804, "LT": 15435, "LU": 60896, "HU": 4593599, "MT": 25069,
           "NL": 52970, "AT": 48397.73, "PL": 58586, "PT": 17293.43, "RO": 54384, "SI": 20265,
           "SK": 13153.88, "FI": 46117, "SE": 455072},
    2025: {"BE": 59544, "BG": 18621.54, "CZ": 660984, "DK": 534456, "DE": 58008, "EE": 29364,
           "IE": 61716, "EL": 29652, "ES": 35076, "FR": 44400, "HR": 24612, "IT": 40056,
           "CY": 34692, "LV": 26208, "LT": 31380, "LU": 83760, "HU": 9230652, "MT": 32868,
           "NL": 60636, "AT": 62628, "PL": 112896, "PT": 27768, "RO": 119616, "SI": 38964,
           "SK": 24240, "FI": 54528, "SE": 559512},
}
AW_GROSS_EUR_2025 = {"BE": 59544, "BG": 18621.54, "CZ": 26773.49, "DK": 71610.26, "DE": 58008,
    "EE": 29364, "IE": 61716, "EL": 29652, "ES": 35076, "FR": 44400, "HR": 24612, "IT": 40056,
    "CY": 34692, "LV": 26208, "LT": 31380, "LU": 83760, "HU": 23206, "MT": 32868, "NL": 60636,
    "AT": 62628, "PL": 26628.30, "PT": 27768, "RO": 23722.04, "SI": 38964, "SK": 24240,
    "FI": 54528, "SE": 50559.99}
# TAX and SOC for single without children, 2025, NAC, at 50 / 67 / 100 % of AW
AW_TAX = {
    50: {"BE": 2802.16, "BG": 802.77, "CZ": 18733.80, "DK": 85613.52, "DE": 2118.74, "EE": 1496.88,
         "IE": 1643.33, "EL": 765.50, "ES": 472.04, "FR": 2115.72, "HR": 647.77, "IT": 1669.16,
         "CY": 0.0, "LV": 1430.06, "LT": 1662.13, "LU": 2584.65, "HU": 692298.90, "MT": 613.50,
         "NL": 520.56, "AT": 1031.33, "PL": 6268.89, "PT": 0.0, "RO": 3369.44, "SI": 1517.08,
         "SK": 901.00, "FI": 2173.57, "SE": 29962.44},
    67: {"BE": 6827.43, "BG": 1075.72, "CZ": 35588.89, "DK": 121473.13, "DE": 4236.94, "EE": 3375.56,
         "IE": 4056.43, "EL": 1813.55, "ES": 2800.15, "FR": 3345.55, "HR": 1342.22, "IT": 2757.53,
         "CY": 216.45, "LV": 2446.88, "LT": 3251.84, "LU": 6962.06, "HU": 927680.53, "MT": 2010.39,
         "NL": 1619.04, "AT": 3720.13, "PL": 9746.71, "PT": 1006.71, "RO": 5209.28, "SI": 2850.07,
         "SK": 1579.04, "FI": 4983.18, "SE": 48354.15},
    100: {"BE": 14802.92, "BG": 1605.55, "CZ": 68307.60, "DK": 194208.48, "DE": 8972.50, "EE": 6356.72,
          "IE": 12283.87, "EL": 4189.26, "ES": 5807.95, "FR": 6970.16, "HR": 2797.67, "IT": 8634.91,
          "CY": 2379.94, "LV": 4420.72, "LT": 6168.34, "LU": 17568.87, "HU": 1384597.80, "MT": 4757.00,
          "NL": 9126.83, "AT": 9053.66, "PL": 16497.77, "PT": 3264.47, "RO": 7775.04, "SI": 5437.64,
          "SK": 2895.23, "FI": 12159.85, "SE": 89284.65},
}
AW_SOC = {
    50: {"BE": 646.25, "BG": 1283.02, "CZ": 38337.07, "DK": 1188.00, "DE": 6250.36, "EE": 234.91,
         "IE": 1265.18, "EL": 1982.24, "ES": 1113.66, "FR": 2541.90, "HR": 2214.15, "IT": 1900.66,
         "CY": 1986.12, "LV": 1375.92, "LT": 3059.55, "LU": 5100.50, "HU": 853835.31, "MT": 1643.40,
         "NL": 4468.42, "AT": 5003.08, "PL": 7739.02, "PT": 1527.24, "RO": 20932.80, "SI": 4844.65,
         "SK": 1624.08, "FI": 2339.25, "SE": 19600.00},
    67: {"BE": 4264.68, "BG": 1719.25, "CZ": 51371.68, "DK": 1188.00, "DE": 8375.49, "EE": 314.78,
         "IE": 1695.34, "EL": 2656.20, "ES": 1492.31, "FR": 3406.15, "HR": 3298.01, "IT": 2546.88,
         "CY": 2661.40, "LV": 1843.73, "LT": 4099.80, "LU": 6873.28, "HU": 1144139.32, "MT": 2202.16,
         "NL": 7878.64, "AT": 7522.37, "PL": 10370.29, "PT": 2046.50, "RO": 28049.95, "SI": 6341.65,
         "SK": 2176.27, "FI": 3134.60, "SE": 26200.00},
    100: {"BE": 8326.64, "BG": 2566.05, "CZ": 76674.14, "DK": 1188.00, "DE": 12500.72, "EE": 469.82,
          "IE": 2530.36, "EL": 3964.47, "ES": 2227.33, "FR": 5083.80, "HR": 4922.40, "IT": 3801.31,
          "CY": 3972.23, "LV": 2751.84, "LT": 6119.10, "LU": 10314.56, "HU": 1707670.62, "MT": 2838.14,
          "NL": 10715.73, "AT": 11227.41, "PL": 15478.04, "PT": 3054.48, "RO": 41865.60, "SI": 9247.58,
          "SK": 3248.16, "FI": 4678.50, "SE": 39200.00},
}
AW_NET_2019 = {"BE": 30188.71, "BG": 6092.92, "CZ": 307852.09, "DK": 277243.13, "DE": 31486.26,
    "EE": 14169.6, "IE": 38252.2, "EL": 15112.49, "ES": 21481.84, "FR": 28153.78, "HR": 9282.7,
    "IT": 21500.18, "CY": 20282.76, "LV": 9144.05, "LT": 9794.92, "LU": 42650.77, "HU": 3054743.25,
    "MT": 19107.19, "NL": 37402.24, "AT": 32325.12, "PL": 43946.3, "PT": 12823.4, "RO": 34310.27,
    "SI": 13298.17, "SK": 9975.02, "FI": 32135.14, "SE": 343379}
AW_NET_2025 = {"BE": 36414.44, "BG": 14449.94, "CZ": 516002.26, "DK": 339059.52, "DE": 36534.77,
    "EE": 22537.46, "IE": 47026.77, "EL": 21498.27, "ES": 27040.72, "FR": 32346.04, "HR": 16891.93,
    "IT": 27787.67, "CY": 28339.82, "LV": 19035.44, "LT": 19092.56, "LU": 55876.57, "HU": 6138383.58,
    "MT": 25272.86, "NL": 40793.43, "AT": 42346.93, "PL": 80920.19, "PT": 21449.05, "RO": 69975.36,
    "SI": 24275.58, "SK": 18096.61, "FI": 37689.65, "SE": 431027.35}

# Exchange rate NAC per EUR, 2025 average, implied by earn_nt_net (NAC / EUR for AW gross)
FX_2025 = {c: AW_GROSS[2025][c] / AW_GROSS_EUR_2025[c] for c in AW_GROSS[2025]}
