"""CAAS fair value, 2026-12-29. USD millions unless noted. Run: python3 cases_2026-12-29.py
Part 1: what the company would be worth to someone who controlled it and could take the money out.
Part 2: what an outside owner can expect, in four weighted cases. Inputs marked G are guesses."""
SH = 30.17            # shares, m
BOOK = 443.8 / SH     # owners' equity per share, June 30 2026

# ---- normal year, owners' share only
sales = 800           # between 2025 (766) and the 2026 target (850)
margin = 0.055        # G: 2014-25 average 3.8%; 2023-25 average 6.7%; rivals 3.5-4.9% in 2025
subsidy = 5           # government grants, 3.8-6.3 a year in 2021-24
tax = 0.19            # 2025: 11.6 / 61.4
partners = 0.17       # partners' share of net income: 17.5% in 2025, 20.8% in 2024, 13.1% in H1 2026
profit = (sales * margin + subsidy) * (1 - tax) * (1 - partners)
print(f"normal profit for owners {profit:.1f} = ${profit/SH:.2f} a share (reported, 12 months to June 2026: $1.90)")

# ---- part 1: in full control
mult = 8              # G: Hong Kong steering makers trade at 11-13x, cut for size and customer pressure
spare_cash = 170 - 52 + 20 - 40       # end-2025 net cash 170 less pledged 52, plus ~20 made in H1 2026, less 40 to run on
cash_owners = spare_cash * 0.85 * 0.90   # partners' part (G), 10% China tax
stakes = 61.5 * 0.5   # venture funds and Sentient at half: they lost money in 2024 and H1 2026
full = (profit * mult + cash_owners + stakes) / SH
print(f"in full control ${full:.2f} (profit {profit*mult/SH:.2f}, cash {cash_owners/SH:.2f}, stakes {stakes/SH:.2f}); book ${BOOK:.2f}")

# ---- part 2: outside owner, 12% a year asked for because there is no say over the money
r = 0.12
def pv(price, years, div=0.0):
    return price / (1 + r) ** years + sum(div / (1 + r) ** t for t in range(1, years + 1))
cases = {
  # nothing changes: book grows 7% a year, stock stays at 0.30x book (0.28x now), 12 cents a year paid
  # (ten years to 2025: dividends and buybacks came to about 11 cents a share a year)
  "nothing changes": (0.45, pv(0.30 * BOOK * 1.07 ** 10, 10, 0.12)),
  # family buys outsiders out in three years between 0.46x (SORL 2020) and 0.57x (its own 2017 bid) of today's book
  "family buyout":   (0.20, pv(0.515 * BOOK, 3)),
  # a third of normal profit is paid every year from 2028 and the stock goes to 8x normal profit
  "regular payouts": (0.25, pv(8 * profit / SH * 1.05 ** 3 + 1.0, 3, profit / SH / 3)),
  # price cuts bring 2018-22 margins back, or a governance shock
  "goes wrong":      (0.10, 1.50),
}
fair = 0
for k, (w, v) in cases.items():
    fair += w * v
    print(f"{k:16s} weight {w:.0%}  value today ${v:.2f}")
print(f"fair value for an outside owner ${fair:.2f}; less 40% = ${fair*0.6:.2f}")
for dw in (0.10, 0.40):
    c = {k: v for k, (w, v) in cases.items()}
    rest = 0.25 - dw
    f = c["nothing changes"] * (0.45 + rest) + c["family buyout"] * .2 + c["regular payouts"] * dw + c["goes wrong"] * .1
    print(f"  if the chance of regular payouts is {dw:.0%}: ${f:.2f}")
for m in (0.04, 0.07):
    p = (sales*m+subsidy)*(1-tax)*(1-partners)
    print(f"  one-off check, margin {m:.1%}: profit ${p/SH:.2f} a share, full control ${(p*mult+cash_owners+stakes)/SH:.2f}")
