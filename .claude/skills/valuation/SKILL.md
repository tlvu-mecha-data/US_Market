---
name: valuation
description: Value or revalue a US company with EV/Owner Earnings (operating companies) or P/B-ROE (banks, insurers, brokers), and compute the buy price as fair value less the margin of safety. Use to value, update a buy price after a new 10-K or 10-Q, or check if a ticker is cheap enough.
---

# Valuation

Method: `methodology/03_valuation.md`. Quality tests: `methodology/08_buffett_letter_lessons.md`.

1. Open `industries/<industry>/<TICKER>/valuation.yaml`. **Replace every placeholder** with real numbers; fill `source` and `updated`.
   - `history`: at least 6 years so ROE (start-of-year equity) and the retained earnings test cover 5 years. Cyclicals: a full cycle.
   - `equity_end` = parent shareholders' equity at year end. `dividends`, `buybacks_net` (repurchases − issuance for cash)
     from the cash flow statement. D&A, capex, SBC from the cash flow statement.
   - Remove one-offs with `other_adjustments`. Interest on excess cash already taken out of EV → consider removing it from OE.
   - Diluted shares; latest balance sheet including lease liabilities.
2. Choose **conservative, justified** assumptions and write the reasons in `research.md` section 6:
   - Cyclicals: `normalize_years` ≥ 5 or set `normalized_owner_earnings`.
   - `growth_1_5` ≤ reinvestment × historical ROIC and ≤ a sensible industry growth rate.
   - `exit_ev_oe` ≤ the company's own median and the industry's.
   - `risk` → margin of safety (low 25% / medium 30% / high 40%).
3. Run `python3 tools/valuation.py industries/<industry>/<TICKER>/valuation.yaml --write` → `valuation.md`.
4. Sanity checks: EV/OE vs history and peers; the sensitivity table — does fair value depend on one optimistic assumption?
   Fair value alone sets the buy price now, so go through the checks in `methodology/03_valuation.md` section 5.
   (banks: also check normal profit ÷ total assets against the ROA kept for ten years, `methodology/06_banks.md`)
   ROE and retained earnings warnings — explain them in `research.md`.
5. Update section 6 and the header table of `research.md`, run `python3 tools/portfolio.py`, commit.
