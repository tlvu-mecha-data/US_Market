# 03 — Valuation: EV / Owner Earnings

Tool: `tools/valuation.py` reads `industries/<industry>/<TICKER>/valuation.yaml`. Money in USD millions, price in USD per share,
shares in millions (diluted).

## 1. Owner earnings

Buffett (1986 letter): owner earnings = reported earnings + depreciation and amortisation − the capex needed to **keep**
the competitive position and volume ± working capital needed. For US GAAP companies:

```
Owner earnings =  Net income attributable to the parent
                + Depreciation and amortisation (cash flow statement)
                − Maintenance capex
                − Working capital increase needed to stand still (not for growth)
                ± One-off items (gains on sales, impairments, legal settlements, tax one-offs)

(Stock-based compensation is already deducted inside GAAP net income. Keep it there; see below.)
```

### Owner earnings must recur
- It is cash the business earns **every year** from ongoing operations.
- **Not** owner earnings: proceeds from selling a business or assets, one-off tax benefits, mark-to-market gains on investments.
  Value those as **assets** (`non_operating_assets`), not with an EV/OE multiple.

### Maintenance capex
- Not in the filings → estimate. Default: **maintenance capex ≈ D&A × factor** (factor > 1 when assets are old and replacement
  costs have risen).
- Greenwald method: maintenance capex = capex − (average PP&E / revenue × revenue growth).
- Read the 10-K MD&A for growth projects vs replacement.
- Amortisation of acquired intangibles is not a cash cost, but acquisitions are how some companies grow. If a company grows
  by buying, treat average acquisition spend as part of capex.

### Stock-based compensation is a cost
- US GAAP expenses SBC in the income statement, but "adjusted" numbers add it back, and the cash flow statement adds it back too.
  **We keep it as a cost.** Starting from GAAP net income it is already deducted, so do **not** subtract it again (the field
  `sbc` is shown for information only). Starting from operating cash flow (which adds SBC back), subtract it. Never use
  "adjusted" earnings that exclude it. Use the **diluted** share count.
  (Fixed 2026-12-17: before that date the tool subtracted SBC from net income a second time; all valuations were redone.)
- Buybacks that only offset SBC dilution are a staff cost, not a return to owners.

### Notes
- Interest is already deducted from net income. Since EV also adds debt, the default here is **conservative**: keep owner earnings
  after interest and add debt to EV (a deliberate double penalty for leverage). For a heavily indebted company where you want
  precision, set `add_back_interest: true`.
- Interest income on excess cash is in net income. If excess cash is subtracted from EV, consider removing that interest income
  from owner earnings (`other_adjustments` negative).

## 2. Enterprise value (EV)

```
EV = Market cap (price × diluted shares)
   + Debt (short and long term) + lease liabilities
   − Excess cash (cash + short-term investments − cash needed to operate)
   + Minority interest
   − Non-operating assets valued separately (conservatively)
```

- Cash needed to operate: default ~2% of revenue. Write the assumption down.
- Cash held overseas or trapped by regulation (insurers, banks' subsidiaries) is not excess cash.

**EV/OE** = EV / normalised owner earnings. The inverse **OE/EV** is the owner earnings yield, comparable to the 10-year
Treasury yield and to the 20% target.

Rule of thumb for 20% a year: expected return ≈ **OE yield + growth of OE per share + change in the multiple**.
Example: OE yield 6% + growth 10% + flat multiple ≈ 16% → not enough; wait for a lower price.

## 3. Intrinsic value

Discount 10 years of owner earnings in two stages plus a terminal value:

- Years 1–5: growth `growth_1_5` (conservative, justified: industry growth, reinvestment × ROIC).
- Years 6–10: `growth_6_10` (default: average of `growth_1_5` and `terminal_growth`).
- Terminal value: Gordon growth with `terminal_growth` (default 3%).
- Discount rate `discount_rate` default **10%** [Guess: US cost of equity, about the 10-year Treasury plus an equity premium].
  **Do not** use 20% as the discount rate for intrinsic value. 20% is the return hurdle, checked separately in section 4.

Equity value = intrinsic EV − (debt − excess cash + minority interest − non-operating assets).

## 4. 20% a year return test

Buy today, hold N years (default 5):
- Owner earnings grow at `growth_1_5`; each year the part **paid out or kept as cash** = OE × payout
  (with `reinvestment_roic`: payout = 1 − growth / ROIC; the rest is reinvested to create the growth).
- Sell in year N at `exit_ev_oe` (conservative: ≤ the company's own 10-year median and the industry's).
- The tool reports the expected return at today's price and the **highest price for 20% a year**.

## 5. Buy price

```
Buy price = min( Intrinsic value per share × (1 − margin of safety) ,  Highest price for 20% a year )
```

Margin of safety by `risk`: low 25%, medium 30% (default), high 40% [Guess: confirm with the person]. Override with
`margin_of_safety`, never below 25% without writing why.

## 6. Financial companies (banks, insurers, brokers)

EV and capex mean nothing for a bank. Use **P/B tied to sustainable ROE** (`type: financial`):

```
Fair P/B = (sustainable ROE − g) / (r − g)
Intrinsic value per share = book value per share × fair P/B
```

- Sustainable ROE must reflect **credit quality through the cycle** (normalised charge-offs, reserve adequacy, unrealised losses
  on held-to-maturity securities). Deduct missing reserves from book value.
- Return test: book value grows at ROE × retention, dividends are received, sell at `exit_pb`.
- The one-stage formula assumes the company grows only at `terminal_growth` from today. For a high-ROE financial that still
  grows fast (American Express), it undervalues the business. Then fill `eps_normalized` and `growth_1_5` (and optionally
  `growth_6_10`): the tool discounts 10 years of earnings in two stages plus a terminal value, paying out each year what
  growth does not need (payout = 1 − growth ÷ sustainable ROE), and shows the one-stage value as a cross-check.
- Banks: run the gates in `06_banks.md` **before** valuing. Quality is judged on ROA; the sustainable ROE must pass the ROA check there.

## 7. Relative valuation (supplement, not a substitute)

- EV/OE, EV/EBIT, P/E, P/B now **vs the company's 10-year range** (low / median / high).
- vs **industry peers** (table in `industries/<industry>/_industry.md`), with a reason for any premium or discount.
