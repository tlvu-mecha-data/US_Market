"""BBSI value per share, three cases. USD millions. Run: python3 cases_2026-12-30.py
Cash that owners could take out each year, at a 10% rate. Payroll cash and collateral are not counted as spare."""

SHARES = 24.3      # diluted: 23.96M outstanding (Oct 21, 2026) plus about 0.35M for stock awards
BILL26 = 9042.1 * 1.035   # 2025 gross billings (10-K) x the middle of the 2026 outlook (+3% to 4%)
TAX = 0.265

CASES = {
    # core: operating profit without old-year items, % of billings (2022 0.62, 2023 0.59, 2024 0.50, 2025 0.48, 2026E ~0.46)
    # old: old claims and returned premium a year; inv: interest; gap: capex above depreciation
    # wc: own money tied up per $ of new billings; irs: cost of refused client credits; spare: cash and collateral above needs
    "weak": dict(w=.30, core=(.42, .38), g=(.025, .025), tg=.020, old=0, inv=4, gap=6, wc=.010, irs=60, spare=10),
    "base": dict(w=.45, core=(.47, .52), g=(.045, .040), tg=.025, old=4, inv=5, gap=5, wc=.010, irs=15, spare=25),
    "good": dict(w=.25, core=(.52, .59), g=(.065, .055), tg=.030, old=8, inv=6, gap=4, wc=.010, irs=3, spare=40),
}


def value(c, r=.10, dcore=0.0):
    b, pv, rows = BILL26, 0.0, []
    for t in range(1, 11):
        g = c["g"][0] if t <= 5 else c["g"][1]
        nb = b * (1 + g)
        m = c["core"][0] + (c["core"][1] - c["core"][0]) * min(1, (t - 1) / 3) + dcore
        infl = 1.02 ** (t - 1)
        pre = nb * m / 100 + c["old"] * infl + c["inv"] * infl
        ni = pre * (1 - TAX)
        cash = ni - c["gap"] * infl - c["wc"] * (nb - b)
        pv += cash / (1 + r) ** t
        rows.append((2026 + t, nb, ni, cash))
        b = nb
    # after year 10
    nb = b * (1 + c["tg"])
    infl = 1.02 ** 10
    ni = (nb * (c["core"][1] + dcore) / 100 + (c["old"] + c["inv"]) * infl) * (1 - TAX)
    cash = ni - c["gap"] * infl - c["wc"] * (nb - b)
    pv += cash / (r - c["tg"]) / (1 + r) ** 10
    return (pv + c["spare"] - c["irs"]) / SHARES, rows


if __name__ == "__main__":
    for r in (.09, .10, .11):
        vals = {k: value(c, r)[0] for k, c in CASES.items()}
        tot = sum(CASES[k]["w"] * v for k, v in vals.items())
        print(f"rate {r:.0%}:", {k: round(v, 2) for k, v in vals.items()}, "weighted", round(tot, 2))
    for k, c in CASES.items():
        rows = value(c)[1]
        print(k, [(y, round(nb), round(ni, 1), round(ni / SHARES, 2), round(cash, 1)) for y, nb, ni, cash in rows if y in (2027, 2029, 2031, 2036)])
    for d in (-.05, .05):
        print("core margin", d, round(sum(c["w"] * value(c, .10, d)[0] for c in CASES.values()), 2))
    for name, k in (("no IRS cost", 0), ("all $54.6M paid by BBSI", 54.6)):
        print(name, round(sum(c["w"] * (value(c)[0] + (c["irs"] - k) / SHARES) for c in CASES.values()), 2))
    # return at a price: the rate that makes the value equal the price (information only)
    for k in list(CASES) + ["weighted"]:
        lo, hi = .035, .30
        f = (lambda r: sum(c["w"] * value(c, r)[0] for c in CASES.values())) if k == "weighted" else (lambda r: value(CASES[k], r)[0])
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) > 27.78 else (lo, mid)
        print("return at $27.78", k, round(lo * 100, 1))
