#!/usr/bin/env python3
"""Checks behind MRP's research.md. Run: python3 value_model.py
$ millions unless per share. Inputs: 10-Q Sept 30, 2026; 10-K 2025; credit agreement March 25, 2026 (s7.27).
Same per-share model as tools/valuation.py (type financial). Slump shares and loss sizes are OUR guesses."""
SH, EQ, PRICE = 166.05, 5850.9, 23.40              # shares (m), equity Sept 30 2026, Dec 24 2026 close
BV = EQ / SH
DEBT, CASH = 3127.5 + 210.6, 64.5                  # notes, revolver, term loan; rental-home facility
LAND = 9902.4                                      # homesites under option at Sept 30, 2026
INV = {"Lennar master": (5874.2, .085), "other builders": (3371.2, .108)}
DEP_RATE = 1003.2 / LAND
Q_NI = [64.8, 112.8, 105.1, 122.2, 122.9, 125.9, 130.0]  # Q1 2025 (from Feb 7) to Q3 2026
DIV = [.38, .69, .73, .75, .76, .77, .79]


def price_for(ret, roe, pb, nav=BV, keep=0.0, n=5):
    v, b = 0.0, nav
    for t in range(1, n + 1):
        v += roe * b * (1 - keep) / (1 + ret) ** t
        b += roe * b * keep
    return v + b * pb / (1 + ret) ** n


def ret_at(price, *a, **k):
    lo, hi = -.5, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if price_for(m, *a, **k) > price else (lo, m)
    return lo


if __name__ == "__main__":
    print(f"book {BV:.2f}  price/book {PRICE/BV:.2f}  payout yield {.80*4/PRICE:.1%}")
    print(f"profit since spin-off {sum(Q_NI):.0f} = {sum(Q_NI)/SH:.2f} a share; declared {sum(DIV):.2f}; kept {sum(Q_NI)/SH-sum(DIV):.2f}")
    print(f"return on start equity: Q3 2026 x4 {130.0*4/5851:.1%};  9 months 2026 annualised {378.8/.75/5856.3:.1%}")
    for k, (c, y) in INV.items():
        print(f"{k}: fees {c*y/12:.1f} a month;  left after 1.25% manager fee and 6.6% new debt: {y-.0125-.066:+.2%}")
    print(f"profit added per borrowed dollar, Q2 2025 to Q3 2026: {(130.0-112.8)*4/(DEBT-1011.2):.1%}")
    print(f"manager fee x4 {30.3*4:.0f} = {30.3*4/EQ:.1%} of equity, {30.3/(134.9+30.3):.0%} of pre-tax profit before the fee; exit fee ~{3*115/SH:.2f} a share")
    nd = DEBT - CASH
    pf = .40 / .60 * EQ                            # management: ~40% after the Dream Finders deal
    for tag, d in (("Sept 30", nd), ("after October deals (~40%)", pf)):
        room45 = EQ - d * .55 / .45
        print(f"{tag}: net debt {d:.0f}, leverage {d/(d+EQ):.1%}; loss that breaks the 45% limit {room45:.0f} = {room45/(LAND+600):.0%} of land, {room45/SH:.2f} a share")
    print(f"loss that breaks the $4,392M net worth floor: {EQ-4392.2:.0f}")
    land = LAND + 600                              # plus about $600M of Dream Finders/Beazer land
    print("slump: share of land dropped x net loss after deposits and exit fee")
    for tag, drop, sev in (("mild", .15, .20), ("bad", .30, .30), ("2008 again", .45, .40)):
        loss = land * drop * sev
        fees = land * drop * .093 * 2              # two years without fees while it is resold
        lev = pf / (pf + EQ - loss)
        print(f"  {tag}: write-off {loss:.0f} ({loss/SH:.2f}), lost fees {fees:.0f} ({fees/SH:.2f}), book {BV-loss/SH:.2f}, leverage {lev:.0%} vs 45% limit")
    bad = land * .30 * .30 + land * .30 * .093 * 2
    print(f"one bad slump every 12 years costs {bad/SH:.2f} a share = {bad/12/EQ:.1%} of equity a year; today's ~9.2% less that = {.092-bad/12/EQ:.1%}")
    b2 = BV - land * .30 * .30 / SH
    for name, roe, pb, nav in (("good: no slump", .09, .90, BV), ("normal", .07, .70, BV), ("weak: bad slump soon", .05, .55, b2)):
        f = nav * roe / .10
        print(f"{name}: worth {f:.2f}  less 35% {f*.65:.2f}  20%-a-year price {price_for(.2, roe, pb, nav):.2f}  return at {PRICE} {ret_at(PRICE, roe, pb, nav=nav):.1%}")
    print(f"payout at 7% normal return {BV*.07:.2f} vs {.80*4:.2f} now")
