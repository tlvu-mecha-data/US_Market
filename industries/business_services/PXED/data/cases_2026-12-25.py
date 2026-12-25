"""PXED: weak, base, good and "aid lost" cases (USD millions, fiscal years to August, 2026-12-25).

Same formulas as tools/valuation.py. Run: python3 cases_2026-12-25.py. All forecasts are [Inference].
Owner earnings are after advertising, software spending, stock pay, yearly "one-time" charges and tax, and before interest on cash.
"""
PRICE = 20.96                                   # close 2026-12-24
SH_OUT, RSU_LEFT, PSU = 36.57, 0.80, 0.30       # Dec 18, 2026 count (proxy); awards still to vest, our estimate after the October vesting
OPT_N, OPT_K = 3.408, 8.49                      # options and average exercise price, Aug 31, 2026 (10-K)
SHARES = round(SH_OUT + RSU_LEFT + PSU + OPT_N * (1 - OPT_K / PRICE), 1)

# --- owner earnings, fiscal 2027
EBITDA27 = 232.5        # middle of management's 225-240 (excludes stock pay and "one-time" items)
DA, SBC, YEARLY, TAX = 24.0, 28.0, 18.0, 0.26
PRE = EBITDA27 - DA - SBC - YEARLY              # 162.5
OE27 = PRE * (1 - TAX)                          # capex 20.5 vs D&A 23.5 in FY2026: taken as equal

# --- cash, Aug 31, 2026 (10-K) and what is already spoken for
CASH = 331.7
HOLD = dict(fuel50=31.5 + 8.5, severance=11.0, data_theft=7.0, tax_dispute=23.9, loan_claim=37.0, empty_offices=11.6, tuition_and_working=60.0)
MINORITY = 1.9


def cases_path(first, g):
    out = [first]
    for x in g:
        out.append(out[-1] * (1 + x))
    return out


def case(p, gt, ex, extra=0.0, pay=0.85, mos=0.40, r=0.10, h=0.20, shares=SHARES):
    net = CASH - sum(HOLD.values()) - MINORITY - extra
    pv = sum(x / (1 + r) ** (i + 1) for i, x in enumerate(p)) + p[9] * (1 + gt) / (r - gt) / (1 + r) ** 10
    ev = lambda q: sum(p[i] * pay / (1 + q) ** (i + 1) for i in range(5)) + p[4] * ex / (1 + q) ** 5
    v, p20 = (pv + net) / shares, (ev(h) + net) / shares
    lo, hi = -0.95, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (ev(m) + net) / shares > PRICE else (lo, m)
    return dict(y2027=p[0], y2031=p[4], y2036=p[9], value=v, after_mos=v * (1 - mos), p20=p20, buy=min(v * (1 - mos), p20), ret=lo * 100)


# Base: 2028 +2% (management expects growth again), 2029-30 -6% a year as some programs lose loans, then +1%.
BASE = cases_path(OE27, [.02, -.06, -.06, .01, .01, .01, .01, .01, .01])
# Weak: people who come on their own keep falling. Sales -5% a year for four years, about half of the lost sales falls to profit.
WEAK = cases_path(OE27 * .95, [-.15, -.17, -.18, -.12, 0, 0, 0, 0, 0])
# Good: search settles, employer students grow, the test hurts little.
GOOD = cases_path(OE27 * 1.03, [.05, .05, .05, .05, .04, .04, .03, .03, .03])

if __name__ == "__main__":
    print("shares", SHARES, "| pre-tax", PRE, "| owner earnings 2027", round(OE27, 1))
    net = CASH - sum(HOLD.values())
    print("held back", round(sum(HOLD.values()), 1), "| spare cash", round(net, 1), "| EV today", round(PRICE * SHARES - net + MINORITY, 0),
          "| EV/OE", round((PRICE * SHARES - net + MINORITY) / OE27, 2))
    show = lambda n, d: print(f"{n:52s}", "  ".join(f"{k} {v:6.1f}" if k[0] == 'y' or k == 'ret' else f"{k} {v:6.2f}" for k, v in d.items()))
    show("weak (claims cost 60 more, sells at 4x)", case(WEAK, 0.0, 4, 60))
    show("BASE (sells at 6x, about today's)", case(BASE, 0.01, 6))
    show("good (sells at 8x)", case(GOOD, 0.025, 8))
    show("base, exit 5x", case(BASE, 0.01, 5))
    show("base, exit 8x (what Strayer's owner fetches)", case(BASE, 0.01, 8))
    show("base, no earnings-test damage", case(cases_path(OE27, [.02, .01, .01, .01, .01, .01, .01, .01, .01]), 0.01, 6))
    show("base, stock pay 38 (last quarter x4)", case(cases_path((PRE - 10) * (1 - TAX), [.02, -.06, -.06] + [.01] * 6), 0.01, 6))
    show("base, no yearly charges", case(cases_path((PRE + YEARLY) * (1 - TAX), [.02, -.06, -.06] + [.01] * 6), 0.01, 6))
    show("base, only the money for tuition held back", case(BASE, 0.01, 6, -(HOLD['tax_dispute'] + HOLD['loan_claim'])))
    show("base, no spare cash at all", case(BASE, 0.01, 6, net))
    show("base, claims cost 200 more", case(BASE, 0.01, 6, 200))
    W, B, G = (case(WEAK, 0., 4, 60)['value'], case(BASE, .01, 6)['value'], case(GOOD, .025, 8)['value'])
    print("weighted value: aid lost 5% (worth 0), weak 30%, base 45%, good 20% =", round(.30 * W + .45 * B + .20 * G, 2))
