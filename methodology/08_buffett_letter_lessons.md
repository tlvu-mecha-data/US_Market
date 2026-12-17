# 08 — Lessons from Buffett's letters applied here

Each rule names the letter it comes from and where the repo applies it.

## 1. ROE, not EPS, measures management (1979)

> "The primary test of managerial economic performance is the achievement of a high earnings rate on equity capital employed
> (without undue leverage, accounting gimmickry, etc.) and not the achievement of consistent gains in earnings per share."

- **Applied:** `tools/valuation.py` computes ROE each year as net income ÷ **equity at the start of the year**
  (previous year's `equity_end`), and the 5-year average. The watchlist shows it next to every company.
- Why start-of-year equity: the capital management had to work with all year. Using year-end equity hides the effect of
  retained earnings added during the year.
- Discount ROE that comes from heavy leverage, large buybacks that shrank equity to near zero, or write-downs. In those cases
  look at return on tangible capital or ROIC instead and write why.

## 2. The retained earnings test: $1 kept must earn its keep (1984, "unrestricted earnings")

> "For every dollar retained by the corporation, at least one dollar of market value will be created for owners."

The person's rule makes it concrete: **every $1 retained must add at least $0.20 of yearly earnings.**

```
Retained (year t)      = net income − dividends − net buybacks
Return on retained     = (net income last year − net income first year) ÷ sum of retained over the years in between
Pass if                  ≥ 20%
```

- **Applied:** `tools/valuation.py` runs this over the last 5 years of `history` and warns when it fails.
- If the company paid out everything, the test is "n/a": that is fine, management is not wasting retained money.
- A cyclical company can pass or fail because of where the window starts. Check it over a full cycle too.

## 3. Owner earnings, not reported earnings (1986)

- Maintenance capex and SBC are real costs. See `03_valuation.md`.

## 4. Economic goodwill and capital-light businesses (1983)

- The best businesses grow with little extra capital (See's Candies). Prefer high returns on **tangible** capital.
- Inflation hurts capital-heavy businesses most.

## 5. Moats and pricing power (1991, 2007)

- A great business has a durable moat: it can raise prices without losing share. Look for it in gross margin stability.
- 2007 letter: "great, good and gruesome" businesses. Gruesome = grows fast, needs heavy capital, earns little. Avoid.

## 6. Buybacks only below intrinsic value (1984, 1999, 2011)

- Buybacks add value only when the price is below intrinsic value and the company has spare cash.
- Buybacks that only offset SBC are staff pay.

## 7. Margin of safety and Mr. Market (1987, Graham)

- Mr. Market offers prices; we use him, not follow him. The margin of safety protects against our own errors.

## 8. Avoid leverage and things you can't understand (2008, 2017)

- "Never risk what you have and need for what you don't have and don't need."
- Too hard is a valid answer.

## 9. Management candour (every letter)

- Read the shareholder letters. Does management explain mistakes in plain words? Is it the same story year after year?

## 10. Banks (1990 Wells Fargo, 2009)

- A bank is only as good as its management's lending discipline. See `06_banks.md`.
