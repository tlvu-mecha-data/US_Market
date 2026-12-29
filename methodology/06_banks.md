# 06 — Banks the Buffett way

Run three gates before valuing a bank. Fail gate 1 → **Too hard**.

## Gate 1 — Disqualify at once

- Loan growth far above peers for 3+ years, especially in commercial real estate, construction or one sector.
- Uninsured deposits a large share of funding together with large unrealised losses on securities (the 2023 failures).
- Regulatory enforcement (consent orders) about lending, sales practices or anti-money-laundering that is still open.
- Earnings propped up by reserve releases while problem loans rise.

## Gate 2 — Quality score

**ROA comes first (Murphy, 2026-12-28).** Judge a bank on return on assets, not ROE. A bank can lift ROE by borrowing more;
ROA shows what the lending itself earns. ROA = net income ÷ average of opening and closing total assets. Ask two questions:

1. **Is it good next to other banks?** Compare with banks of its size, or its own country for foreign banks
   (`industries/banks/roa_comparison.md`, 295 studied banks).
2. **Has it kept it?** Look at ten years or more, including the bad ones, not at the latest year.

| Long-term ROA | Test, last ten fiscal years [our cut-offs, set from the studied banks; Murphy can change them] |
|---|---|
| Strong | Middle year ≥ 1.25%, at least 1% in 8 of 10 years, worst year ≥ 0.70% |
| Uneven | Middle year ≥ 1.25%, but not steady enough for Strong |
| Average | Middle year ≥ 1.00%, and at least 1% in half the years |
| Weak | Anything lower. Normally **Rejected** (poor business), unless something lasting has changed and the write-up proves it |
| Short record | Fewer than 8 years of figures: not judged yet, so not a buy on returns alone |

- Check one-off gains and losses (a business sold, a bond sale at a loss, a deal) before trusting any single year.
- A high ROA can come from risky lending. It never overrides gate 1.
- Banks in low-rate countries (Japan, Korea, Canada, much of Europe) run on thin ROA. They still have to beat other uses of
  our money, so Weak stays Weak, but compare them with their own neighbours too.
- **Valuation check:** normal profit ÷ latest total assets must not be more than 10% above both the middle year and the average
  of the last ten years, unless the write-up explains why. If it is, cut the normal profit.

Other measures, after ROA:

| Metric | What good looks like |
|---|---|
| ROE on start-of-year equity, through a cycle | For information and for valuation: ≥ 12–15% without leverage above peers |
| Cost of deposits vs peers | Lower = deposit franchise (a moat) |
| Efficiency ratio | Lower than peers, steady |
| Net charge-offs, worst year 2008–2010 and 2020 | Lower than peers |
| CET1 ratio | Comfortably above the requirement |
| Retained earnings test | ≥ $0.20 per $1 retained |

## Gate 3 — Stress test (Buffett, Wells Fargo, 1990 letter)

- Assume 10% of loans run into trouble and 30% of those are lost: loss = loans × 10% × 30%.
- Can one year's pre-provision profit absorb it, so the bank stays profitable and keeps its equity? If not, it fails.

## Valuation

`type: financial` in `valuation.yaml`: fair P/B = (sustainable ROE − g) / (r − g). Book value per share after any reserve
shortfall and, for banks with big held-to-maturity securities, after unrealised losses.
