"""OWL checks and cases, 2026-12-25. USD millions unless noted. Inputs: research.md sections 2, 4, 8 and 10."""
TAX, PRICE = .22, 9.60
SHARES = 692.8 + 572.6 + 301.3 + 37.2 + 30.9 + 14.2 + 457 / PRICE   # A, C, D, incentive units, unvested RSUs (Dec 2025), ICONIQ first and second award
DEBT = 432.5 + 59.8 + 700 + 400 + 1000 + 750 + 350                  # principal, Sep 30, 2026
CLAIMS = DEBT + 83 - (214 - 100) - .75 * 540                        # + KAM earnout - spare cash - investments at 75%
INTEREST = .07397 * 59.8 + .03125 * 700 + .04375 * 400 + .0625 * 1000 + .0675 * 750 + .04125 * 350 + 30  # last: credit line and fees


def owner(fre, stock=365, other=30):
    """after stock pay, spending above depreciation (15) and support paid to its funds (15); before interest; full tax"""
    return round((fre - stock - other) * (1 - TAX))


def value(oe, g, g2, gt=.03, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 - CLAIMS) / SHARES


def ev_at(oe, g, x, pay=.95, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, x, h=m) > SHARES * PRICE + CLAIMS else (lo, m)
    return lo


def equity_view(oe, g, x, h=.20):
    """holder's cash: profit after interest each year, then sale value less the debt still owed"""
    pv, o = 0, oe
    for t in range(1, 6):
        o *= 1 + g
        pv += (o * .95 - INTEREST * (1 - TAX)) / (1 + h) ** t
    return (pv + (o * x - CLAIMS) / (1 + h) ** 5) / SHARES


def solve(f, target):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > target else (lo, m)
    return lo


if __name__ == "__main__":
    print(f"shares {SHARES:,.0f}m, debt {DEBT:,.0f}, claims {CLAIMS:,.0f}, interest {INTEREST:.0f}")
    for name, fre, g, g2, x in [
        ("Weak: individuals keep leaving, lending fees shrink", 1350, .00, .02, 10),
        ("Base", 1610, .07, .05, 16),
        ("Good: withdrawals end, new funds deploy", 1700, .12, .07, 20)]:
        oe = owner(fre)
        lev = oe - INTEREST * (1 - TAX)
        ev = SHARES * PRICE + CLAIMS
        print(f"{name}: OE before interest {oe:.0f}, after {lev:.0f} (${lev / SHARES:.2f}/sh, {PRICE * SHARES / lev:.1f}x), EV {ev:,.0f} = {ev / oe:.1f}x, "
              f"value ${value(oe, g, g2):.2f}, 20% price ${(ev_at(oe, g, x) - CLAIMS) / SHARES:.2f}, return {irr(oe, g, x):.1%}, "
              f"equity view: 20% price ${equity_view(oe, g, x):.2f}, return {solve(lambda h: equity_view(oe, g, x, h), PRICE):.1%}")
    b = owner(1610)
    print("exit multiple 13/16/19:", [round((ev_at(b, .07, x) - CLAIMS) / SHARES, 2) for x in (13, 16, 19)])
    print(f"without the second ICONIQ award: ${(ev_at(b, .07, 16) - CLAIMS) / (SHARES - 457 / PRICE):.2f}")
    print("Profit per share by one yardstick: (fee profit - ordinary stock pay - interest) x (1 - 22%) / shares")
    for y, fre, sbc, i, sh, de, div in [(2022, 800.1, 99.5, 60.1, 1398.6, .53, .46), (2023, 997.7, 158.6, 75.7, 1420, .65, .56),
                                       (2024, 1253.4, 215.5, 121.9, 1464.9, .77, .72), (2025, 1496.5, 312.7, 163.8, 1559.1, .84, .90),
                                       ("LTM Sep 2026", 1629.9, 351.3, 182.6, 1578.4, .89, .915)]:
        e = (fre - sbc - i) * (1 - TAX) / sh
        print(f"  {y}: ${e:.2f} a share; company's figure ${de}; dividend ${div} = {div / e:.0%} of ours, {div / de:.0%} of theirs")
    print("Cash test: operating cash less fixed assets, against dividends, partner payouts, buybacks, tax-agreement payments, tax on staff shares")
    for y, ocf, cx, a, p, bb, tra, w in [(2023, 949, 68, 248, 546, 0, 0, 15), (2024, 1000, 64, 368, 735, 0, 28, 39),
                                        (2025, 1256, 58, 547, 929, 54, 54, 80), ("9M 2026", 1173, 30, 465, 763, 25, 65, 43)]:
        print(f"  {y}: in {ocf - cx:,}, out {a + p + bb + tra + w:,}, gap {ocf - cx - (a + p + bb + tra + w):,}")
    gain = (1629.9 - 351.3) - (800.1 - 99.5)
    issued, debt = (1594 - 1398.6) * 17, 3638 - 1625
    print(f"New money since 2022: shares ~{issued:,.0f} (at ~$17) + debt {debt:,.0f} = {issued + debt:,.0f}; profit before interest and tax +{gain:.0f} = "
          f"{gain / (issued + debt):.0%}, after tax {gain * (1 - TAX) / (issued + debt):.0%}")
    bdc = [("OCIC", 121.2), ("OTIC (est.)", 17), ("OBDC", 90.3), ("OTF", 83.6)]
    tot = sum(v for _, v in bdc)
    print(f"Fees a quarter from the four lending funds: {tot:.0f} of 690 = {tot / 690:.0%}; the two that individuals are leaving {138.2 / 690:.0%}")
    print(f"If OCIC and OTIC shrink 15% a year for two years: fees -{138.2 * 4 * (1 - .85 ** 2):.0f}; at 70% margin, after tax ${138.2 * 4 * (1 - .85 ** 2) * .7 * (1 - TAX) / SHARES:.3f} a share")
    print("From the old $7.90, one change at a time (reference = lower of worth less margin and the 20%-a-year price)")
    st = dict(oe=1000, sh=1600, cl=3638 - 114 - 540, g=.10, g2=.07, x=20, m=.35)
    for label, ch in [("Old numbers", {}),
                      ("Real share count, 1,697m", dict(sh=SHARES)),
                      ("Debt, earnout and investments as they stand", dict(cl=CLAIMS)),
                      ("Owner profit $948m before interest", dict(oe=owner(1610))),
                      ("Growth 7% then 5% (was 10% then 7%)", dict(g=.07, g2=.05)),
                      ("Sale at 16x (was 20x)", dict(x=16)),
                      ("Margin 40% (was 35%)", dict(m=.40))]:
        st.update(ch)
        SHARES, CLAIMS = st["sh"], st["cl"]
        w, e = value(st["oe"], st["g"], st["g2"]), (ev_at(st["oe"], st["g"], st["x"]) - st["cl"]) / st["sh"]
        print(f"  {label}: worth ${w:.2f}, less margin ${w * (1 - st['m']):.2f}, 20% price ${e:.2f} -> ${min(w * (1 - st['m']), e):.2f}")
