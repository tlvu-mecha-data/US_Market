"""Robert Half (RHI): cycle margins and three weighted cases. 2026-12-30 (Duet). USD millions.
History: 10-K segment tables 1999-2025 (company-adjusted segment income: after stock pay and severance).
Every assumption about the future is ours [Guess/Inference]."""

# year: contract revenue, income, permanent placement revenue, income, Protiviti revenue, income
HIST = {
    1999: (1922.1, 194.3, 159.2, 39.3, 0, 0), 2000: (2446.9, 232.4, 252.5, 63.9, 0, 0),
    2001: (2264.2, 172.8, 188.7, 20.3, 0, 0), 2002: (1763.2, 47.4, 100.0, -6.9, 41.7, -35.4),
    2003: (1746.9, 38.3, 94.8, 2.6, 133.3, -21.4), 2004: (2187.5, 151.9, 135.9, 16.9, 352.3, 63.1),
    2005: (2640.2, 250.2, 219.2, 44.6, 479.0, 86.8), 2006: (3133.9, 314.8, 336.3, 74.8, 543.4, 60.8),
    2007: (3649.3, 372.9, 444.1, 86.1, 552.3, 20.9), 2008: (3626.2, 349.0, 427.5, 60.5, 546.9, 7.3),
    2009: (2471.1, 104.5, 181.9, -7.0, 383.6, -30.8), 2010: (2568.3, 108.4, 221.2, 17.5, 385.6, -10.9),
    2011: (3051.0, 209.1, 302.2, 35.3, 423.8, 5.0), 2012: (3324.3, 276.8, 334.2, 55.7, 452.7, 10.9),
    2013: (3369.8, 301.2, 347.7, 54.4, 528.3, 42.7), 2014: (3680, 359, 395, 78, 624, 60),
    2015: (3930, 400, 421, 85, 743, 96), 2016: (4026.8, 394, 419.3, 80, 804.3, 81),
    2017: (4011.0, 355.7, 439.2, 77.7, 816.5, 83.9), 2018: (4330.6, 404.8, 512.0, 90.8, 957.7, 93.3),
    2019: (4412.1, 410.2, 533.4, 83.9, 1128.9, 127.7), 2020: (3477.3, 237.3, 370.1, 28.8, 1261.6, 155.7),
    2021: (4038.7, 393.9, 569.9, 106.5, 1852.8, 305.5), 2022: (4532.8, 492.3, 725.2, 127.6, 1980.1, 270.7),
    2023: (3895.3, 292.8, 567.5, 75.0, 1929.7, 187.7), 2024: (3357.9, 130.5, 487.2, 46.1, 1950.8, 160.2),
    2025: (2990.1, 48.6, 439.5, 21.6, 1948.9, 112.4),
}
# 2026 = nine months reported plus the middle of the company's fourth-quarter forecast (split is ours)
B26 = dict(c=2962.0, p=447.0, v=1909.0)

SHARES = 102.35       # outstanding Sep 30, 2026, unvested restricted shares included
SPARE_CASH = 100.0    # [Guess] $321M less about $220M for the first-quarter drain, a dividend and pay days
LAWSUIT = 50.0        # [Guess] Gentry damages; nothing is booked by the company
RATE = 0.10
WC = 0.10             # [Inference] cash tied up per $1 of added sales (receivables less wages owed)


def avg(a, b):
    out = []
    for i in (0, 2, 4):
        rev = sum(HIST[y][i] for y in range(a, b + 1)); inc = sum(HIST[y][i + 1] for y in range(a, b + 1))
        out.append(inc / rev if rev else 0)
    t = sum(sum(HIST[y][1::2]) for y in range(a, b + 1)) / sum(sum(HIST[y][0::2]) for y in range(a, b + 1))
    simple = sum(sum(HIST[y][1::2]) / sum(HIST[y][0::2]) for y in range(a, b + 1)) / (b - a + 1)
    return t, simple, out


def path(first, last):
    """growth or margin for years 1..10: the list, then its last value held"""
    return first + [last] * (10 - len(first))


CASES = {
    "Weak": dict(w=0.35, tax=0.32, tg=0.00,
                 gt=path([0.03, 0.00, -0.03, -0.04, -0.04, -0.03], -0.02), gv=path([0.02], 0.01),
                 mc=path([0.023, 0.025], 0.025), mp=path([0.08], 0.07), mv=path([0.06], 0.06)),
    "Base": dict(w=0.45, tax=0.30, tg=0.025,
                 gt=path([0.035, 0.05, 0.05, 0.04], 0.025), gv=path([0.03, 0.04], 0.03),
                 mc=path([0.028, 0.042, 0.053], 0.060), mp=path([0.095, 0.11], 0.12), mv=path([0.070, 0.077], 0.080)),
    "Good": dict(w=0.20, tax=0.29, tg=0.03,
                 gt=path([0.055, 0.09, 0.08, 0.06], 0.035), gv=path([0.05, 0.06, 0.06, 0.06, 0.05], 0.04),
                 mc=path([0.035, 0.055, 0.072], 0.080), mp=path([0.11, 0.135], 0.145), mv=path([0.08, 0.09], 0.10)),
}


def value(k, rate=RATE, dm=0.0, show=False):
    x = CASES[k]; c, p, v = B26["c"], B26["p"], B26["v"]; pv = 0; prev = c + p + v; rows = []
    for i in range(10):
        c *= 1 + x["gt"][i]; p *= 1 + x["gt"][i]; v *= 1 + x["gv"][i]
        rev = c + p + v
        op = c * (x["mc"][i] + dm) + p * (x["mp"][i] + dm) + v * (x["mv"][i] + dm)
        ni = op * (1 - x["tax"]); cash = ni - WC * (rev - prev); prev = rev
        pv += cash / (1 + rate) ** (i + 1); rows.append((2027 + i, rev, op, op / rev, ni, ni / SHARES))
    cash = ni * (1 + x["tg"]) - WC * rev * x["tg"]
    pv += cash / (rate - x["tg"]) / (1 + rate) ** 10
    per = (pv + SPARE_CASH - LAWSUIT) / SHARES
    if show:
        for r in rows:
            if r[0] in (2027, 2028, 2029, 2030, 2031, 2036):
                print("   %d sales %.0f op %.0f (%.1f%%) profit %.0f = $%.2f a share" % (r[0], r[1], r[2], 100 * r[3], r[4], r[5]))
    return per


if __name__ == "__main__":
    for a, b in ((1999, 2025), (2002, 2025), (2008, 2025), (2009, 2025), (2016, 2025), (2019, 2025), (2020, 2025)):
        t, s, o = avg(a, b); print(a, b, "all %.1f%% weighted, %.1f%% simple; contract %.1f, perm %.1f, Protiviti %.1f" % (100*t, 100*s, *[100*z for z in o]))
    tot = 0
    for k in CASES:
        z = value(k, show=True); tot += z * CASES[k]["w"]; print(k, "weight", CASES[k]["w"], "value $%.2f" % z)
    print("WEIGHTED $%.2f; less 30%% $%.2f; less 35%% $%.2f; less 40%% $%.2f" % (tot, tot*.7, tot*.65, tot*.6))
    for r in (0.09, 0.11, 0.12): print("rate", r, "$%.2f" % sum(value(k, r) * CASES[k]["w"] for k in CASES))
    for dm in (-0.01, 0.01): print("margin", dm, "$%.2f" % sum(value(k, dm=dm) * CASES[k]["w"] for k in CASES))
    # what the price of $34.63 implies
    lo, hi = 0.05, 0.25
    for _ in range(60):
        m = (lo + hi) / 2
        if sum(value(k, m) * CASES[k]["w"] for k in CASES) > 34.63: lo = m
        else: hi = m
    print("discount rate at which the three cases are worth $34.63: %.1f%%" % (100 * lo))
    for k in CASES:
        lo, hi = 0.035, 0.40
        for _ in range(60):
            m = (lo + hi) / 2
            if value(k, m) > 34.63: lo = m
            else: hi = m
        print("  ", k, "return at $34.63: %.1f%%" % (100 * lo))
    # history repeats on 2026 sales
    rev = sum(B26.values()); t, s, o = avg(2008, 2025)
    print("history margin on 2026 sales %.0f: op %.0f, after 30%% tax %.0f = $%.2f" % (rev, rev*s, rev*s*.7, rev*s*.7/SHARES))
    op26 = 43.439 * 0 + 139.8 + 1335 * 0.040
    print("2026 op estimate %.0f" % op26)
