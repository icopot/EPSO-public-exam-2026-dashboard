from inputs import AW_GROSS, AW_TAX, AW_SOC
from tax2026 import MODELS

def check(c):
    out = []
    for p in (67, 100):
        g = AW_GROSS[2025][c] * p / 100
        sic, tax = MODELS[c](g)
        v = round((sic + tax) / g * 100 - (AW_TAX[p][c] + AW_SOC[p][c]) / g * 100, 1)
        out.append(v if v != 0 else 0.0)
    return out
