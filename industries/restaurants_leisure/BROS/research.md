# BROS — Dutch Bros Inc.

> **Current buy price: $15.78** (2026-12-29: fair value $26.30 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | restaurants_leisure (drive-through coffee and drinks; mostly company-operated, some franchised) |
| Exchange | NYSE (Class A shares; Up-C structure) |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $26.30 (10% discount rate, owner earnings ~$150m growing 18%/yr for 5 years, then 10%, then 3%) |
| Old buy price, before 2026-12-29 (USD/share) | **$14.51** (the 20%-a-year price; intrinsic less 40% is $15.78). Price $32.51, Webull close 2026-12-17 ($33.40 intraday 12-18) |
| Risk / margin of safety | High / 40% |
| Expected return at today's price | ~4% a year |
| ROE on start-of-year equity (all owners, 25% tax) | 5.0% (2023), 9.4% (2024), 13.3% (2025), ~15% TTM. Below the 15% bar but rising |
| $ earned per $1 retained | **Passes, narrowly**: ~28c per $1 of added capital from end-2023; ~20c from end-2022 |

> Plain-English Claude Doc: https://claude.ai/artifact/WZXq9ygVSKTvCThio9sTfZ

> Labels: **[Fact]** with a source · **[Inference]** our reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. **Numbers:** data.sec.gov is blocked here, so yearly figures are Webull annual
> statements and quarters to Q3 2026. Q3 2026 revenue ($549.8m), net income ($37.2m before NCI), shops, same-shop sales, debt,
> TRA and share counts match the company's Q3 2026 release (8-K exhibit 99.1).

## 1. How it makes money

- 1,273 drive-through shops at 2026-09-30 (960 company-operated, 313 franchised), up from 1,081 a year earlier. 48 openings in
  Q3 2026; 30 franchised shops in Phoenix East Valley bought back on 2026-07-27. [Fact: 8-K Q3 2026]
- Sells customized cold coffee, its own Rebel energy drinks, tea, smoothies; young, frequent customers; loyalty app. Q3 2026
  revenue $549.8m: company shops $515.0m, franchising and other $34.8m. [Fact: 8-K Q3 2026]
- Company-shop contribution 28.1% of shop revenue in Q3 2026 (29.0% for 9M); adjusted EBITDA margin 18.4%. New shops annualize
  ~$2.0m vs $1.8m underwriting. [Fact: 8-K Q3 2026; Reference: Finviz summary of the call]
- 2026 guidance: revenue >= $2.1b, same-shop sales >= 5%, adjusted EBITDA ~$380m (cut from $385-390m), capex $370-390m (raised),
  >= 185 openings; ~250 openings in 2027. [Fact: 8-K Q3 2026]

## 2. Up-C structure, TRA and control

- Pre-IPO owners hold OpCo units swappable 1:1 for Class A; fully exchanged diluted shares 178.0m (Class A diluted 138.2m +
  39.8m units). We value 100% of the business on 178.0m shares. [Fact: 8-K Q3 2026]
- Tax receivable agreement liability $973.8m: the company pays the pre-IPO owners 85% of tax it saves from the step-up when
  units are exchanged. [Fact: 8-K Q3 2026] [Inference] We tax all pre-tax profit at a normal 25%, so the TRA's cost is already
  charged; the $974m is not subtracted a second time.
- Co-founder Travis Boersma controls the vote through high-vote shares. [Reference: earlier filings; TODO: confirm in 2026 proxy]

## 3. Quality

| Year | Revenue ($m) | Pre-tax ($m) | Profit at 25% tax ($m) | Equity end, all owners ($m) | ROE on start equity |
|---|---|---|---|---|---|
| 2022 | 739.0 | -16.7 | -12.5 | 252.0 | — |
| 2023 | 965.8 | 16.9 | 12.7 | 675.9 | 5.0% |
| 2024 | 1,281.0 | 84.9 | 63.7 | 763.9 | 9.4% |
| 2025 | 1,638.2 | 135.6 | 101.7 | 897.9 | 13.3% |
| TTM Q3 2026 | 2,008.7 | 168.4 | 126.3 | 1,009.1 | ~15% |

[Fact: Webull]. Reported profit before NCI was lower-taxed (2025 $117.3m) because the founders' OpCo share is taxed in their hands.

- Return on capital [Inference]: unlevered after-tax earnings TTM ~$148m ((168.4 + 28.7 interest) x 0.75) on capital $1,420m
  (equity $1,009m + debt and finance leases $605m - cash $195m) = ~10%.
- Retained / added-capital test [Inference]: capital end-2023 $1,017m -> Q3 2026 $1,420m (+$402m); unlevered after-tax earnings
  $37m (2023) -> $148m TTM (+$111m) = **28c per $1**. From end-2022 ($687m capital, ~$1m earnings): +$147m on +$733m = **20c**.
  Shops built with pre-2023 money are maturing now, which flatters the later window. Equity also moves with deferred tax assets
  booked on unit exchanges.
- Capital: no dividend; $331m new shares in 2023; capex above owner earnings every year (FCF negative 2022-2025).

## 4. Valuation (see valuation.yaml / valuation.md)

- Owner earnings 2026E ~$150m unlevered (9M pre-tax $137.3m + Q4 ~$35m + net interest ~$28m, x 0.75). Maintenance capex = D&A.
- EV $6,237m (market cap $5,787m + debt $198m + finance leases $407m - excess cash $155m) = 41.6x owner earnings.
- Growth 18% (yrs 1-5), 10% (6-10), 3% terminal; discount 10% -> intrinsic $26.30. [Inference] Generous: the DCF does not charge
  growth capex beyond owner earnings.
- 20%-a-year test: ROIC 15% means 18% growth uses all earnings, nothing paid out; exit 22x OE in 2031 -> **$14.51**.
- Sensitivity: $8.14 (14% growth, 16x) to $23.10 (22% growth, 28x). All below $32.51.

## 5. Issues

1. Traffic fading: system same-shop sales 8.3% (Q1 2026) -> 5.8% (Q2) -> 4.4% (Q3); visits +0.4% (Q3) vs +4.7% a year earlier;
   company blamed gas prices and "choppiness". [Fact: 8-K Q3 2026; Reference: NRN 2026-11-05]
2. Cannibalization flagged for 2027 as openings cluster in existing states. [Reference: Finviz call summary]
3. Competition: McDonald's beverages (incl. an energy drink), 7 Brew in the same states; management says no impact. [Reference: NRN]
4. TRA $974m and founder control (above).
5. Capital-hungry: 2026 capex $370-390m vs ~$150m owner earnings; growth leans on finance leases and debt.
6. Young: profits only since 2024; 10-year earnings range is wide -> high risk, 40% MOS. Not too hard: shop economics are visible
   and the format is simple.
- No dishonesty red flags found in this pass.

## 6. Decision

**Watch, buy price $14.51** (price $32.51, ~124% above). Expected ~4%/yr at today's price.
What would change it: visits growing 2%+ through the 2027 opening wave with ROE above 20%, or a price near $15.
Review on: Q4 2026 results (Feb 2027).
