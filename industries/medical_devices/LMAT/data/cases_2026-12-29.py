"""LMAT fair value cases, 2026-12-29. USD millions, per share in USD. Run: python3 cases_2026-12-29.py
Owner earnings start from 2026: operating profit after tax + depreciation and amortisation - normal capex - working capital growth.
Stock pay stays a cost. Interest on the cash is left out; the cash is counted separately. Leases stay in operating costs, so no lease debt."""
SHARES = 23.07          # Q3 2026 diluted, 10-Q
PRICE = 74.13           # Webull, Dec 29 2026, during trading
CASH = 389.7            # Sep 30 2026, 10-Q
NOTES = 172.5           # convertible notes at face
BOUGHT = 19.2 + 31.75   # B. Braun grafts (Oct 14) and Wexler Surgical (Dec 17), paid or owed since Sep 30; counted at what they cost
OPCASH = 10.0           # till money
NET = CASH - NOTES - OPCASH   # spare cash after the notes, including the money that went into the two purchases
IDLE = NET - BOUGHT           # still in the bank
TAX = 0.245             # 2025 rate before option benefits 25.1%, 9M 2026 22.4%
DA = 10.9               # 9M 2026 8.17 annualised


def oe(op, capex, wc):
    return op * (1 - TAX) + DA - capex - wc


def ev(o, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        o *= 1 + (g1 if t <= 5 else g2)
        pv += o / (1 + r) ** t
    return pv + o * (1 + gt) / (r - gt) / (1 + r) ** 10


def irr(o, g1, mult, price, share=1.0):
    """five years: owner earnings received, then sold at mult x year-5 owner earnings; net cash kept at full"""
    lo, hi = -0.5, 0.6
    cost = price * SHARES - NET
    for _ in range(80):
        m = (lo + hi) / 2
        pv, x = 0, o
        for t in range(1, 6):
            x *= 1 + g1
            pv += x * share / (1 + m) ** t
        pv += x * mult / (1 + m) ** 5
        lo, hi = (m, hi) if pv > cost else (lo, m)
    return m


CASES = {  # op profit, capex, working capital, g1, g2, terminal, cash share, exit multiple, one-off loss
    # weak also takes $15m after tax off for a half-year stop of Artegraft shipments
    "weak": (72.0, 9.0, 4.0, 0.04, 0.035, 0.03, 0.70, 14, -15.0),
    "base": (76.0, 9.0, 6.0, 0.09, 0.06, 0.03, 0.80, 20, 0.0),
    "good": (78.0, 9.0, 7.0, 0.125, 0.08, 0.03, 1.00, 24, 0.0),
}
if __name__ == "__main__":
    print("spare cash after notes", round(NET, 1), "still idle", round(IDLE, 1), "per share", round(IDLE / SHARES, 2))
    for k, (op, cx, wc, g1, g2, gt, cs, mult, one) in CASES.items():
        o = oe(op, cx, wc)
        v = ev(o, g1, g2, gt) + IDLE * cs + BOUGHT * min(1.0, cs + 0.2) + one
        print(k, "owner earnings", round(o, 1), "business", round(ev(o, g1, g2, gt)), "x", round(ev(o, g1, g2, gt) / o, 1),
              "per share", round(v / SHARES, 2), "return at price", round(irr(o, g1, mult, PRICE) * 100, 1))
    o = oe(*CASES["base"][:3])
    print("price now: business costs", round((PRICE * SHARES - NET) / o, 1), "x owner earnings")
    for g1 in (0.05, 0.07, 0.09, 0.11, 0.13):
        print("g1", g1, [round((ev(o, g1, g2, 0.03) + IDLE * 0.8 + BOUGHT) / SHARES, 1) for g2 in (0.04, 0.06, 0.08)])
    o = oe(39.0, 8.0, 4.0)  # Artegraft gone for good: about $58m of sales at ~65% contribution
    print("no Artegraft", round((ev(o, 0.07, 0.05, 0.03) + IDLE * 0.8 + BOUGHT) / SHARES, 1))
    o = oe(*CASES["base"][:3])
    for g in (0.12, 0.13, 0.14, 0.15, 0.16):
        print("growth needed for today's price, cash in full:", g, round((ev(o, g, 0.07, 0.03) + NET) / SHARES, 1))
