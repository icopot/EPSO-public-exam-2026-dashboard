from inputs import AW_GROSS, AW_TAX, AW_SOC, COUNTRIES
from tax2026 import MODELS

rows = []
for c, *_ in COUNTRIES:
    out = [c]
    for p in (50, 67, 100):
        g = AW_GROSS[2025][c] * p / 100
        sic, tax = MODELS[c](g)
        mine = (sic + tax) / g * 100
        ref = (AW_TAX[p][c] + AW_SOC[p][c]) / g * 100
        out += [round(mine, 1), round(ref, 1), round(mine - ref, 1)]
    rows.append(out)
print(f"{'cc':3} " + " | ".join(f"{p:>3}%: mine  ref  diff" for p in (50, 67, 100)))
for r in rows:
    print(f"{r[0]:3} " + " | ".join(f"     {r[i]:5} {r[i+1]:5} {r[i+2]:5}" for i in (1, 4, 7)))
