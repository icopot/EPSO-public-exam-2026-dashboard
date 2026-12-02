"""Simplified 2026 personal income tax + employee social contribution models.

Case modelled for every country: resident employee, single, no children, no other income,
standard deductions only, private sector, full year, no church tax, no optional pension.
Young-people regimes (e.g. PT 'IRS Jovem', PL '<26 relief', HU '<25 exemption', EL '<30 rates')
are NOT applied: they are flagged separately so the comparison stays like-for-like.

Each function returns (employee_sic, income_tax) in national currency for annual gross wage g.
Parameter sources are listed in TAX_SOURCES (file: data/Param_Tax_2026.csv).
"""


def prog(x, brackets):
    """Progressive tax. brackets = [(upper_limit, rate), ...] with last upper=None."""
    tax, lower = 0.0, 0.0
    for upper, rate in brackets:
        if upper is None or x <= upper:
            tax += max(0.0, x - lower) * rate
            return tax
        tax += (upper - lower) * rate
        lower = upper
    return tax


# ----------------------------------------------------------------------------- AT
def AT(g):
    reg, spec = g * 12 / 14, g * 2 / 14
    cap_m = 6930.0                                   # HBGL 2026 per month
    reg_b = min(reg, cap_m * 12); spec_b = min(spec, cap_m * 2)
    sic = reg_b * 0.1807 + spec_b * 0.1707           # AK+WBF not levied on special payments
    taxable = max(0, reg - reg_b * 0.1807 - 132)     # Werbungskostenpauschale
    t = prog(taxable, [(13539, 0), (21992, .20), (36458, .30), (70365, .40),
                       (104859, .48), (1e6, .50), (None, .55)])
    t = max(0, t - 496)                              # Verkehrsabsetzbetrag 2026
    t += max(0, spec - spec_b * 0.1707 - 620) * 0.06  # 13th/14th salary at 6%
    return sic, t


# ----------------------------------------------------------------------------- BE
def BE(g):
    sic = g * 0.1307
    net_sic = g - sic
    # special social security contribution (single), annual
    if net_sic <= 18592.02: bbsz = 0
    elif net_sic <= 21070.96: bbsz = (net_sic - 18592.02) * 0.0536
    elif net_sic <= 37344.02: bbsz = 132.86 + (net_sic - 21070.96) * 0.017
    elif net_sic <= 60181.95: bbsz = 409.50 + (net_sic - 37344.02) * 0.011
    else: bbsz = 660.72
    sic += bbsz
    prof = min(net_sic * 0.30, 6070)                 # forfait professional expenses 2026
    taxable = net_sic - prof
    br = [(16710, .25), (29490, .40), (51070, .45), (None, .50)]
    t = max(0, prog(taxable, br) - prog(11170, br))  # tax-free amount 2026
    t *= 1.07                                        # average communal surcharge 7%
    return sic, t


# ----------------------------------------------------------------------------- BG
def BG(g):
    sic = min(g, 2111.64 * 12) * 0.1378
    return sic, (g - sic) * 0.10


# ----------------------------------------------------------------------------- HR
def HR(g):
    sic = g * 0.20                                   # pension pillars I+II
    taxable = max(0, g - sic - 7200)                 # personal allowance 600/month
    t = prog(taxable, [(60000, .224), (None, .324)])  # average local rates (OECD calibration)
    return sic, t


# ----------------------------------------------------------------------------- CY
def CY(g):
    si = min(g, 68000) * 0.088; ghs = g * 0.0265
    sic = si + ghs
    taxable = g - min(sic, g / 5)
    t = prog(taxable, [(22000, 0), (32000, .20), (42000, .25), (72000, .30), (None, .35)])
    return sic, t


# ----------------------------------------------------------------------------- CZ
def CZ(g):
    sic = g * 0.071 + g * 0.045
    t = prog(g, [(1762812, .15), (None, .23)])
    return sic, max(0, t - 30840)


# ----------------------------------------------------------------------------- DK
def DK(g):
    atp = 1188.0
    am = (g - atp) * 0.08
    pi = g - atp - am                                  # personal income
    empl = min((g - atp) * 0.1275, 63300)             # beskaeftigelsesfradrag 2026
    job = min(max(0, (g - atp) - 224500) * 0.045, 3100)
    ti = pi - empl - job                              # taxable income
    pf = 54100                                        # personfradrag 2026
    bund = max(0, pi - pf) * 0.1201
    mellem = max(0, pi - 641200) * 0.075
    top = max(0, pi - 777900) * 0.075
    kom = max(0, ti - pf) * 0.2505                    # average municipal tax 2026
    return atp, am + bund + mellem + top + kom


# ----------------------------------------------------------------------------- EE
def EE(g):
    sic = g * 0.016                                   # unemployment insurance (II pillar excluded)
    t = max(0, g - sic - 700 * 12) * 0.22
    return sic, t


# ----------------------------------------------------------------------------- FI
FI_STATE = [(22000, .1264), (32600, .19), (40100, .3025), (52100, .3325), (None, .375)]

def FI(g):
    pension, unemp = 0.0730 * g, 0.0089 * g
    daily = 0.0084 * g if g >= 17000 else 0          # sickness daily-allowance contribution
    sic = pension + unemp + daily
    medical = 0.0110 * g                               # medical care contribution 2026 (tax-like)
    net = g - 750 - sic                                # standard expense deduction
    # municipal earned income allowance
    base = max(0, g - 2500)
    eia = min(base, 7230 - 2500) * 0.51 + max(0, g - 7230) * 0.28
    eia = max(0, min(eia, 3570) - max(0, net - 14000) * 0.045)
    m_ti = max(0, net - eia)
    basic = max(0, 4000 - max(0, m_ti - 4000) * 0.18)  # basic deduction
    m_ti = max(0, m_ti - basic)
    municipal = m_ti * 0.0757
    state = prog(net, FI_STATE)
    yle = min(max(0, net - 15150) * 0.025, 163)
    # earned income tax credit (tyotulovahennys)
    credit = min(max(0, g - 2500) * 0.18, 3430) - max(0, net - 33000) * 0.0203
    credit = max(0, credit)
    taxes = state + municipal + medical
    taxes = max(0, taxes - credit)
    return sic, taxes + yle


# ----------------------------------------------------------------------------- FR
def FR(g):
    sic = g * 0.1145
    csg_crds = g * 0.9825 * 0.097
    csg_ded = g * 0.9825 * 0.068
    net_imp = g - sic - csg_ded
    abat = min(max(net_imp * 0.10, 509), 14555)
    taxable = net_imp - abat
    t = prog(taxable, [(11600, 0), (29579, .11), (84577, .30), (181917, .41), (None, .45)])
    if t < 1982:
        t = max(0, t - (897 - 0.4525 * t))            # decote (single)
    return sic, t + csg_crds


# ----------------------------------------------------------------------------- DE
def DE_tariff(x):
    x = int(x)
    if x <= 12348: return 0.0
    if x <= 17799:
        y = (x - 12348) / 10000; return (914.51 * y + 1400) * y
    if x <= 69878:
        z = (x - 17799) / 10000; return (173.10 * z + 2397) * z + 1034.87
    if x <= 277825: return 0.42 * x - 11135.63
    return 0.45 * x - 19470.38

def DE(g):
    rv = min(g, 101400); kv = min(g, 69750)
    sic = rv * (0.093 + 0.013) + kv * (0.073 + 0.0145 + 0.018 + 0.006)
    vorsorge = rv * 0.093 + kv * (0.070 + 0.0145 + 0.024) + min(rv * 0.013, 1900 - 0)
    taxable = max(0, g - 1230 - 36 - vorsorge)
    t = DE_tariff(taxable)
    soli = 0.0 if t <= 20350 else min(0.055 * t, (t - 20350) * 0.119)
    return sic, t + soli


# ----------------------------------------------------------------------------- EL
def EL(g):
    sic = min(g, 7572.62 * 14) * 0.1337
    taxable = g - sic
    t = prog(taxable, [(10000, .09), (20000, .20), (30000, .26), (40000, .34), (60000, .39), (None, .44)])
    red = max(0, 777 - max(0, taxable - 12000) * 0.02)
    return sic, max(0, t - red)


# ----------------------------------------------------------------------------- ES
ES_STATE = [(12450, .095), (20200, .12), (35200, .15), (60000, .185), (300000, .225), (None, .245)]
ES_MADRID = [(13362.22, .085), (19004.63, .107), (35425.68, .128), (57320.40, .174), (None, .205)]

def ES(g):
    sic = min(g, 5101.20 * 12) * 0.0650
    rn = g - sic - 2000
    if rn <= 14852: red = 7302
    elif rn <= 17673.52: red = 7302 - 1.75 * (rn - 14852)
    elif rn <= 19747.5: red = 2364.34 - 1.14 * (rn - 17673.52)
    else: red = 0
    base = max(0, rn - red)
    mp = 5550
    t = (prog(base, ES_STATE) - prog(mp, ES_STATE)) + (prog(base, ES_MADRID) - prog(mp, ES_MADRID))
    return sic, max(0, t)


# ----------------------------------------------------------------------------- HU
def HU(g):
    return g * 0.185, g * 0.15


# ----------------------------------------------------------------------------- IE
def IE(g):
    prsi = g * 0.042375 if g > 352 * 52 else 0         # 4.2% to Sep, 4.35% from Oct 2026
    it = prog(g, [(44000, .20), (None, .40)]) - 2000 - 2000 - 1000  # personal, employee, rent credits
    usc = prog(g, [(12012, .005), (28700, .02), (70044, .03), (None, .08)]) if g > 13000 else 0
    return prsi, max(0, it) + usc


# ----------------------------------------------------------------------------- IT
def IT(g):
    sic = g * 0.0949
    r = g - sic
    t = prog(r, [(28000, .23), (50000, .33), (None, .43)])
    if r <= 15000: d = 1955
    elif r <= 28000: d = 1910 + 1190 * (28000 - r) / 13000
    elif r <= 50000: d = 1910 * (50000 - r) / 22000
    else: d = 0
    if 25000 < r <= 35000: d += 65
    if 20000 < r <= 32000: cuneo = 1000
    elif 32000 < r <= 40000: cuneo = 1000 * (40000 - r) / 8000
    else: cuneo = 0
    irpef = max(0, t - d - cuneo)
    local = r * 0.0173                                  # regional+municipal (OECD calibration)
    bonus = 0
    if r <= 20000:
        bonus = r * (0.071 if r <= 8500 else 0.053 if r <= 15000 else 0.048)
    return sic, irpef + local - bonus


# ----------------------------------------------------------------------------- LV
def LV(g):
    sic = g * 0.105
    t = prog(max(0, g - sic - 550 * 12), [(105300, .255), (None, .33)])
    return sic, t


# ----------------------------------------------------------------------------- LT
def LT(g):
    sic = g * 0.195
    v = g / 12
    if v <= 1153: npd = 747
    else: npd = max(0, max(747 - 0.49 * (v - 1153), 400 - 0.18 * (v - 642)))
    if v > 1153 and 747 - 0.49 * (v - 1153) >= 400 - 0.18 * (v - 642):
        npd = 747 - 0.49 * (v - 1153)
    npd = max(0, min(npd, 747))
    taxable = max(0, g - npd * 12)
    t = prog(taxable, [(36 * 2300, .20), (60 * 2300, .25), (None, .32)])
    return sic, t


# ----------------------------------------------------------------------------- LU
LU_TARIFF = [(13230, 0), (15435, .08), (17640, .09), (19845, .10), (22050, .11), (24255, .12),
             (26550, .14), (28845, .16), (31140, .18), (33435, .20), (35730, .22), (38025, .24),
             (40320, .26), (42615, .28), (44910, .30), (47205, .32), (49500, .34), (51795, .36),
             (54090, .38), (117450, .39), (176160, .40), (234870, .41), (None, .42)]

def LU(g):
    ssm = 2704.0 * 12
    sic = g * 0.08 + g * 0.0305 + max(0, g - ssm / 4) * 0.014
    taxable = max(0, g - (g * 0.08 + g * 0.0305) - 540 - 396 - 480)
    t = prog(taxable, LU_TARIFF)
    t *= 1.07 if taxable <= 150000 else 1.09
    if g < 936: cis = 0
    elif g <= 11265: cis = 600
    elif g <= 40000: cis = min(696, 600 + (g - 11265) * 0.029)
    elif g <= 80000: cis = 696 - (g - 40000) * 0.0174
    else: cis = 0
    return sic, max(0, t - cis)


# ----------------------------------------------------------------------------- MT
def MT(g):
    sic = min(g * 0.10, 2923.0)
    t = prog(g, [(12000, 0), (16000, .15), (60000, .25), (None, .35)])
    return sic, t


# ----------------------------------------------------------------------------- NL
def NL(g):
    box1 = prog(g, [(38883, .3575), (78426, .3756), (None, .4950)])
    ahk = 3115 - max(0, g - 29736) * 0.06398
    ahk = max(0, ahk)
    if g <= 11965: ak = g * 0.08324
    elif g <= 25845: ak = 997 + (g - 11965) * 0.31009
    elif g <= 45592: ak = min(5685, 5301 + (g - 25845) * 0.0195)
    else: ak = max(0, 5685 - (g - 45592) * 0.0651)
    total = max(0, box1 - ahk - ak)
    # split: national insurance premiums (27.65% on first bracket) shown as SIC
    sic = min(g, 38883) * 0.2765
    sic = min(sic, total)
    return sic, total - sic


# ----------------------------------------------------------------------------- PL
def PL(g):
    sic = min(g, 282600) * (0.0976 + 0.015) + g * 0.0245
    health = (g - sic) * 0.09
    base = max(0, g - sic - 3000)
    t = prog(base, [(120000, .12), (None, .32)]) - 3600
    return sic, max(0, t) + health


# ----------------------------------------------------------------------------- PT
PT_BR = [(8342, .125), (12587, .157), (17838, .212), (23089, .241), (29397, .311),
         (43090, .349), (46566, .431), (86634, .446), (None, .48)]

def PT(g):
    sic = g * 0.11
    ded = max(sic, 4587.09)
    t = prog(max(0, g - ded), PT_BR)
    t = max(0, t - 250)                                   # personal/general family expenses credit
    return sic, t


# ----------------------------------------------------------------------------- RO
def RO(g):
    sic = g * 0.35
    return sic, (g - sic) * 0.10


# ----------------------------------------------------------------------------- SK
def SK(g):
    sic = g * 0.094 + g * 0.05                             # health 5% from 2026
    zd = g - sic
    nczd = 5966.76 if zd <= 26367.26 else max(0, 12558.55 - zd / 4)
    t = prog(max(0, zd - nczd), [(43983.32, .19), (60349.21, .25), (75010.32, .30), (None, .35)])
    return sic, t


# ----------------------------------------------------------------------------- SI
def SI(g):
    sic = g * 0.221 + g * 0.01 + 37.17 * 12               # incl. LTC 1% and flat health contribution
    taxable = g - (g * 0.221 + g * 0.01)
    allowance = 5551.93 * 1.03
    t = prog(max(0, taxable - allowance), [(9721.43, .16), (28592.44, .26), (57184.88, .33),
                                            (82346.23, .39), (None, .50)])
    return sic, t


# ----------------------------------------------------------------------------- SE
def SE(g):
    pbb = 59200.0
    ki = 0.3238                                           # average municipal tax 2026
    # grundavdrag (under 66)
    if g <= 0.99 * pbb: ga = 0.423 * pbb
    elif g <= 2.72 * pbb: ga = 0.423 * pbb + 0.20 * (g - 0.99 * pbb)
    elif g <= 3.11 * pbb: ga = 0.77 * pbb
    elif g <= 7.88 * pbb: ga = 0.77 * pbb - 0.10 * (g - 3.11 * pbb)
    else: ga = 0.293 * pbb
    ga = min(ga, g)
    ti = g - ga
    municipal = ti * ki
    state = max(0, ti - 643000) * 0.20
    pension_fee = min(g, 8.07 * 59200 * 1.0) * 0.07       # offset by tax reduction below
    # jobbskatteavdrag (simplified 2026)
    if g <= 0.91 * pbb: j = (g - ga) * ki
    elif g <= 3.24 * pbb: j = (0.91 * pbb + 0.3874 * (g - 0.91 * pbb) - ga) * ki
    elif g <= 8.08 * pbb: j = (1.813 * pbb + 0.251 * (g - 3.24 * pbb) - ga) * ki
    else: j = (3.027 * pbb - ga) * ki
    j = max(0, min(j, municipal))
    public_service = min(ti * 0.01, 1249)
    tax = municipal + state - j + public_service
    tax = max(0, tax - pension_fee) + pension_fee * 0     # pension fee fully credited
    return pension_fee, max(0, tax)


MODELS = {c: globals()[c] for c in
          ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "EL", "HU", "IE",
           "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]}
