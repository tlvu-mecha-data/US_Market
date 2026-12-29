"""ACN cases, 2026-12-25. Owner earnings (OE) BEFORE purchases of companies, USD M; deals = yearly spend on purchases."""
SH, PRICE = 600, 225.76                      # 590.7M outstanding Oct 2, 2026 plus staff share awards
DEBT, CASH, KEEP, NCI = 11009, 7389, 1500, 2400   # Nov 30, 2026; NCI: 1,883 book, ~174 a year of profit x 14
CLAIMS = DEBT - (CASH - KEEP) + NCI


def value(oe, g1, g2, gt, pay, pay_end, r=.10, claims=CLAIMS, sh=SH):
    """pay = share of OE left after deals in years 1-5; it moves to pay_end over years 6-10."""
    pv, p = 0, pay
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        if t > 5:
            p = pay * (pay_end / pay) ** ((t - 5) / 5)
        pv += oe * p / (1 + r) ** t
    return (pv + oe * (1 + gt) * pay_end / (r - gt) / (1 + r) ** 10 - claims) / sh


def ev_at(oe, g, pay, x, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, pay, x):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, pay, x, m) > SH * PRICE + CLAIMS else (lo, m)
    return lo


def show(name, oe, g1, g2, gt, deals, pay_end, x):
    pay = 1 - deals / oe
    v = value(oe, g1, g2, gt, pay, pay_end)
    print(f"{name}: value ${v:.2f}, less 30% ${v * .7:.2f}, 20% price ${(ev_at(oe, g1, pay, x) - CLAIMS) / SH:.2f}, "
          f"return at ${PRICE} {irr(oe, g1, pay, x):.1%}")


if __name__ == "__main__":
    ev = SH * PRICE + CLAIMS
    print(f"claims {CLAIMS}, EV {ev:,.0f}, {ev / 9000:.1f}x before deals, {ev / 5200:.1f}x after")
    show("Weak: own work flat, prices cut", 7600, 0, 0, .01, 2000, .87, 9)
    show("BASE: 5% growth, 3 own + 2 bought; deals fade to half in years 6-10", 9000, .05, .04, .03, 3800, .79, 14)
    show("Base, deals never fade", 9000, .05, .04, .03, 3800, 1 - 3800 / 9000, 14)
    show("Base, multiple stays at today's 15.9x", 9000, .05, .04, .03, 3800, .79, 15.9)
    show("No deals at all, 2.5% own growth, cash paid out", 9000, .025, .025, .025, 0, 1, 14)
    show("Good: 7% growth, margin +0.7 point", 9600, .07, .055, .03, 3800, .79, 18)
    print("growth_6_10 for the tool:", 1.04 * (.79 / (5200 / 9000)) ** .2 - 1)
    print("Steps from $169.43 (20%-a-year price):")
    old = 10211 - (12838 + 6 - 4000) + 1209
    for n, oe, pay, x, cl, sh in [
            ("old study", 9500, .9, 16, old, 617), ("November balance sheet and share count", 9500, .9, 16, CLAIMS, SH),
            ("restructuring counted as a cost, OE 9,000", 9000, .9, 16, CLAIMS, SH),
            ("deals of 3,800 a year taken out", 9000, 5200 / 9000, 16, CLAIMS, SH),
            ("sale at 14x, not 16x", 9000, 5200 / 9000, 14, CLAIMS, SH)]:
        print(f"  {n}: ${(ev_at(oe, .05, pay, x) - cl) / sh:.2f}")
