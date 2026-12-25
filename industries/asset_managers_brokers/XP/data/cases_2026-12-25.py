"""XP cases, 2026-12-25. Work in reais first, then dollars. Run: python3 cases_2026-12-25.py"""
FX, SHARES = 5.65, 510.0            # R$ per $, diluted shares (M): 498.0 issued after the November cancellation + ~12 staff shares to come
EQUITY = 26200.1 - 0.46 * 498 * FX  # owners' equity Sep 30, 2026 less the $0.46 dividend paid Dec 17, 2026 (R$M)
BOOK = EQUITY / SHARES / FX
PRICE = 16.78


def dollars(roe, payout, real_loss, tax=0.09):
    """Book growth and cash after tax, both in dollars, as a share of start-of-year book."""
    return (1 + roe * (1 - payout)) / (1 + real_loss) - 1, roe * payout * (1 - tax) / (1 + real_loss)


def worth(book, growth, cash, exit_pb, want, years=5):
    pv, b = 0.0, book
    for t in range(1, years + 1):
        pv += b * cash / (1 + want) ** t
        b *= 1 + growth
    return pv + b * exit_pb / (1 + want) ** years


def yearly(book, growth, cash, exit_pb, price):
    lo, hi = -0.9, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if worth(book, growth, cash, exit_pb, mid) > price else (lo, mid)
    return mid


CASES = {"weak": (0.12, 0.50, 0.06, 0.9), "base": (0.20, 0.60, 0.035, 1.6), "good": (0.24, 0.60, 0.01, 2.2)}
print(f"book ${BOOK:.2f}, without goodwill and intangibles ${(EQUITY - 3029.8) / SHARES / FX:.2f}")
for name, (roe, payout, real, pb) in CASES.items():
    gr, c = dollars(roe, payout, real)
    print(f"{name}: dollar return on book {gr + c:.2%} (growth {gr:.2%}, cash {c:.2%}); 10%/yr price ${worth(BOOK, gr, c, pb, .10):.2f}; "
          f"20%/yr price ${worth(BOOK, gr, c, pb, .20):.2f}; return at ${PRICE}: {yearly(BOOK, gr, c, pb, PRICE):.1%}")
print("From $13.95 (20%/yr price):")
print(f"  old inputs ${worth(10.05, .10, .10, 1.6, .2):.2f}")
print(f"  own exchange rate and shares ${worth(26200.1 / SHARES / FX, .10, .10, 1.6, .2):.2f}")
print(f"  December dividend out of book ${worth(BOOK, .10, .10, 1.6, .2):.2f}")
for label, args in {"60% paid out": (0, 0), "real loses 3.5%/yr": (.035, 0), "9% tax on payouts": (.035, .09)}.items():
    gr, c = dollars(.20, .60, *args)
    print(f"  {label} ${worth(BOOK, gr, c, 1.6, .2):.2f}")
gr, c = dollars(.20, .60, .035)
value = BOOK * (gr + c - .04) / .06
print(f"  value ${value:.2f}, less 40% ${value * .6:.2f} (this one is lower and sets the buy price); less 35% ${value * .65:.2f}")
gr, c = dollars(.20, .60, 0)
print(f"If the real never fell: 20%/yr price ${worth(BOOK, gr, c, 1.6, .2):.2f}, return at ${PRICE} {yearly(BOOK, gr, c, 1.6, PRICE):.1%}")
# kept money, profit with a 17% tax in every year (R$M)
pre = {2020: 2421, 2021: 3815, 2025: 5449}
owners = {2021: 3589.4, 2022: 3579.1, 2023: 3898.7, 2024: 4513.4, 2025: 5169.8}
out = {2021: 0, 2022: 1815, 2023: 3542 + 916 - 2097, 2024: 2037 + 1354, 2025: 495 + 1901}
for base in (2020, 2021):
    kept = sum(owners[y] - out[y] for y in owners if y > base)
    print(f"kept since {base}: {kept:,.0f}; profit at 17% tax +{(pre[2025] - pre[base]) * .83:,.0f} -> {(pre[2025] - pre[base]) * .83 / kept:.2f} per real; "
          f"reported profit -> {(owners[2025] - {2020: 2076.4, 2021: 3589.4}[base]) / kept:.2f}")
print(f"each R$1bn paid out in a lawsuit = ${1000 / SHARES / FX:.2f} a share")
