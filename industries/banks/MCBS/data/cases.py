"""MCBS: the three cases in research.md section 6. USD millions; 28.78M shares; book 583.9; tangible book $17.94 a share."""
SH, BV, TBV, ASSETS = 28.78, 20.29, 17.94, 4598
def value(eps, roe, g1, g2, gt=.03, r=.10):
    v, e = 0, eps
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        v += e * (1 - g / roe) / (1 + r) ** t
    return v + e * (1 + gt) * (1 - gt / roe) / (r - gt) / (1 + r) ** 10
for name, nii, fee, cost, loss, g1, g2 in [("weak", 151, 20, 80, 16, .025, .025), ("base", 164, 22, 80, 8, .05, .04), ("good", 172, 26, 81, 4, .065, .05)]:
    n = (nii + fee - cost - loss) * .73
    e = n / SH
    print(f"{name}: profit {n:.1f}, EPS {e:.2f}, ROA {n/ASSETS*100:.2f}%, fair {value(e, e/BV, g1, g2, .03 if name != 'weak' else .025):.2f}, growth paid from tangible capital {value(e, e/TBV, g1, g2, .03 if name != 'weak' else .025):.2f}")
print("stress 10% x 30% of 3,980:", 3980 * .03, "against", 164 + 22 - 80, "normal profit before losses")
