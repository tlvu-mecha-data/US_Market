"""Espey (ESP): three cases for the value of a share, 2026-12-29. USD millions. Fiscal years end June 30.

Past figures come from the 10-Ks (research.md section 3). Everything after the September 2026 quarter is our assumption.
Working capital = unpaid bills + work under way + deposits paid to suppliers - customers' advance payments - other bills owed.
It was 43-64% of sales in fiscal 2015-23, 5% in June 2025 and 30% in September 2026, because customers now pay ahead.
Each case rebuilds part of it, so cash that is really customers' money is not counted as the owners'.
The employee share plan's yearly cost stays in the costs; its 0.16M unreleased shares are therefore left out of the count.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX, SHARES = 0.10, 0.20, 2.92      # 3.040 out - 0.163 unreleased plan shares + 0.045 for options
CASH, OPERATING_CASH = 40.5, 2.0          # 30 Sep 2026, no debt
WC_NOW = 14.3                             # 30 Sep 2026

CASES = {  # sales, gross margin, overhead for fiscal 2027-31; working capital as a share of sales at the end; long growth; own equipment above wear
    "weak": dict(w=0.30, g=0.02, sales=[46.5, 47, 44, 42, 43], gm=[.28, .24, .22, .21, .21], oh=[4.7, 4.8, 4.8, 4.9, 5.0], wc=.50, eq=0.3),
    "base": dict(w=0.45, g=0.03, sales=[47.5, 51, 53, 55, 57], gm=[.30, .29, .285, .28, .28], oh=[4.8, 5.0, 5.2, 5.4, 5.6], wc=.42, eq=0.3),
    "good": dict(w=0.25, g=0.03, sales=[49, 55, 60, 65, 69], gm=[.31, .32, .32, .32, .32], oh=[4.8, 5.2, 5.6, 6.0, 6.3], wc=.35, eq=0.4),
}


def flows(c):
    wc, rows = WC_NOW, []
    for i in range(5):
        s = c["sales"][i]
        op = s * c["gm"][i] - c["oh"][i]
        profit = op * (1 - TAX)
        target = (WC_NOW / 47.6 + (c["wc"] - WC_NOW / 47.6) * (i + 1) / 5) * s
        left = 0.75 if i == 0 else 1.0     # the September 2026 quarter is already in the cash
        cash = (profit - c["eq"]) * left - (target - wc)
        wc = target
        rows.append((2027 + i, s, op, profit, wc, cash))
    return rows


def end_cash(c, rows):
    _, s, _, profit, _, _ = rows[-1]
    return (profit - c["eq"]) * (1 + c["g"]) - c["wc"] * s * c["g"]


def value(c, rate=RATE):
    rows = flows(c)
    years = [0.25, 1, 2, 3, 4]            # middle of what is left of fiscal 2027, then middle of each year
    pv = sum(r[5] / (1 + rate) ** t for r, t in zip(rows, years))
    end = end_cash(c, rows) / (rate - c["g"]) / (1 + rate) ** 4.5
    return (pv + end + CASH - OPERATING_CASH) / SHARES, rows


def yearly_return(c, price):
    lo, hi = c["g"] + 0.005, 0.6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid)[0] > price else (lo, mid)
    return lo


def main():
    total = 0
    for name, c in CASES.items():
        v, rows = value(c)
        total += c["w"] * v
        print(f"\n{name} (weight {c['w']:.0%}): ${v:.2f} a share; yearly return at $43.19: {yearly_return(c, 43.19):.1%}")
        for y, s, op, p, wc, cash in rows:
            print(f"  FY{y}: sales {s:5.1f}  operating profit {op:5.2f} ({op/s:.1%})  after tax {p:5.2f}  working capital {wc:5.1f}  cash {cash:5.2f}")
    print(f"\nWeighted fair value ${total:.2f}; 40% off ${total*.6:.2f}; 35% off ${total*.65:.2f}; 30% off ${total*.7:.2f}")
    for r in (0.08, 0.09, 0.11, 0.12):
        print(f"  weighted at {r:.0%}: ${sum(c['w']*value(c, r)[0] for c in CASES.values()):.2f}")
    b = CASES["base"]
    v0 = value(b)[0]
    print(f"  one point of gross margin, base: ${value(dict(b, gm=[x+.01 for x in b['gm']]))[0]-v0:.2f}")
    print(f"  working capital stays 30% of sales, base: ${value(dict(b, wc=.30))[0]-v0:.2f}")
    print(f"  gross margin 35% kept, base: ${value(dict(b, gm=[.35]*5))[0]:.2f}")
    print(f"  gross margin 23.6% (16-year average), base: ${value(dict(b, gm=[.236]*5))[0]:.2f}")


if __name__ == "__main__":
    main()
