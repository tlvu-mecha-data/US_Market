"""Optex Systems (OPXS): three cases for the value of a share, 2026-12-29. USD millions. Fiscal years end about Sept 30.

Sales and gross margins by plant come from the 10-Ks (research.md sections 3 and 4); everything after FY2026 is our assumption.
Share pay is inside overhead, so it is a cost. Rent is inside costs, so lease liabilities are left out.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX, SHARES = 0.10, 0.21, 7.05          # shares: 6.993 out + unvested units and performance shares likely to vest
CASH, DEBT, OPERATING_CASH = 8.5, 0.25, 0.9    # 27 Sep 2026; operating cash = 2% of sales
WORKING_CAPITAL = 0.40                         # stock and unpaid bills per $ of sales, FY2026 level
SALES_2026 = 44.5

CASES = {  # Richardson sales, its gross margin, Applied Optics sales incl. to Richardson, its margin, overhead, equipment, depreciation
    "weak": dict(w=0.30, g=0.02,
        rich=[15.5, 13.5, 13, 13, 13.3], rm=[.20, .18, .18, .18, .18],
        aoc=[18.5, 18.5, 19, 19.5, 20], am=[.29, .29, .29, .29, .29],
        oh=[6.9, 6.4, 6.2, 6.3, 6.4], eq=[4.5, 1.2, .9, .9, .9], dep=[.7, .9, .9, .9, .9]),
    "base": dict(w=0.45, g=0.025,
        rich=[17, 17.5, 18.5, 19, 19.5], rm=[.23, .24, .24, .24, .24],
        aoc=[19.5, 21, 22.5, 23.5, 24.5], am=[.31, .31, .315, .315, .315],
        oh=[7.0, 6.9, 7.0, 7.2, 7.4], eq=[6.2, 1.5, 1.2, 1.2, 1.2], dep=[.8, 1.1, 1.1, 1.1, 1.1]),
    "good": dict(w=0.25, g=0.03,
        rich=[19, 22, 24, 25, 26], rm=[.25, .26, .27, .27, .27],
        aoc=[21, 26, 30, 32, 34], am=[.32, .33, .33, .33, .33],
        oh=[7.3, 7.9, 8.5, 8.8, 9.1], eq=[6.2, 2.0, 1.5, 1.5, 1.6], dep=[.8, 1.2, 1.3, 1.3, 1.3]),
}


def value(c, rate=RATE, price=None):
    prev, pv, rows = SALES_2026, 0.0, []
    for i in range(5):
        sales = c["rich"][i] + c["aoc"][i] - 1.4      # 1.4 sold inside the company
        op = c["rich"][i] * c["rm"][i] + c["aoc"][i] * c["am"][i] - c["oh"][i]
        profit = op * (1 - TAX)
        cash = profit + c["dep"][i] - c["eq"][i] - WORKING_CAPITAL * (sales - prev) * (0.7 if sales < prev else 1)  # stock runs down slower
        pv += cash / (1 + rate) ** (i + 1)
        rows.append((2027 + i, sales, op, profit, profit / SHARES, cash))
        prev = sales
    last = rows[-1]
    steady = last[3] - WORKING_CAPITAL * last[1] * c["g"]     # equipment = depreciation after 2031
    end = steady * (1 + c["g"]) / (rate - c["g"]) / (1 + rate) ** 5
    total = pv + end + CASH - OPERATING_CASH - DEBT
    return total / SHARES, rows


def main():
    total = 0
    for name, c in CASES.items():
        v, rows = value(c)
        total += c["w"] * v
        print(f"\n{name} (weight {c['w']:.0%}): ${v:.2f} a share")
        for y, s, op, p, eps, cash in rows:
            print(f"  FY{y}: sales {s:5.1f}  operating profit {op:5.2f}  net {p:5.2f}  ${eps:4.2f} a share  cash {cash:5.2f}")
        for r in (0.09, 0.11, 0.12):
            print(f"    at {r:.0%}: ${value(c, r)[0]:.2f}")
    print(f"\nWeighted fair value ${total:.2f}; 40% off ${total*.6:.2f}; 30% off ${total*.7:.2f}")
    for r in (0.09, 0.11, 0.12):
        print(f"  weighted at {r:.0%}: ${sum(c['w']*value(c, r)[0] for c in CASES.values()):.2f}")


if __name__ == "__main__":
    main()
