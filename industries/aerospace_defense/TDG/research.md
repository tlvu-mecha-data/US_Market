# TDG — TransDigm Group

> **Current buy price: $503.60** (2026-12-29: fair value $839.34 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | aerospace_defense |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $839 (hopeful case ~$680 for the 20%-return price with 11% growth and a 25× exit) |
| Old buy price, before 2026-12-29 (USD/share) | **$478** (price $1,251.89, Webull close 2026-12-17) |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity | Not meaningful: equity negative every year FY2017–26 (−$10.0B at FY2026) after $19.2B of debt-funded special dividends |
| Return used instead | After-tax return on start-of-year invested capital (net debt + equity) 21% (FY2026), 26% (FY2025), 19% (FY2024); 11–17% FY2018–23 |
| $ earned per $1 added (replaces retained test) | FY2017→26: $14.3B capital added, operating profit +$3.3B → **23c pre-tax / 18c after tax**; FY2021→26: 30c / 23c. Borderline pass |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18). SEC EDGAR data could not be reached from the Duet workspace; history is from Webull
> statements checked against the FY2026 earnings release (8-K Ex. 99.1) and 10-K FY2026 (both filed 2026-11-10).
> Lean pass; TODOs at the end. Plain-English write-up for Murphy (Claude Doc "TransDigm (TDG) deep dive"): https://claude.ai/artifact/Ad2NyBNutNsT8yLYBwzcEG

## 0. Thesis summary

- **How it makes money:** a holding company of engineered aircraft-component makers. ~90% of FY2026 sales from proprietary
  products; ~55% aftermarket. Customer mix (typical range): commercial aftermarket 30–35%, commercial OEM 25–30%, defense
  35–40%. [Fact: 10-K FY2026 Item 1]
- **Why it is good:** operating margin 34–47% every year FY2017–26 (34% in Covid FY2020); EBITDA as defined $5,563m (52.7%) in
  FY2026; FY2027 guide sales $11.95–12.15B, EBITDA as defined $6.20–6.35B, GAAP EPS $42.06–42.91. [Fact: 8-K Q4 FY2026]
- **Management:** clear, repeated playbook (buy proprietary part makers, cut cost, price for value, use debt, return excess
  via special dividends/buybacks). Record of value creation is strong; FY2026: $4.4B of acquisitions (Simmonds $757m, JPE+VSA
  $2,142m, Prince & Izant $1,058m, 12 bolt-ons) and $2.8B buybacks at ~$1,187. [Fact: 8-K, 10-K FY2026]
- **Biggest risks:** (1) leverage: total debt $34.8B, net debt ~5.8× EBITDA as defined, EBIT/interest 2.4×; (2) political /
  DoD pricing scrutiny on sole-source spares; (3) aftermarket at a high point; (4) growth depends on more acquisitions.
- **Valuation:** normal unlevered owner earnings ~$3.9B vs EV ~$105B (27×). Intrinsic $839; buy price **$478**. Expected
  return at today's price ~7% a year. **Watch.**

## 1. How the business makes money

- Thousands of small, highly engineered parts (pumps, valves, actuators, sensors, ignition, seat belts, cockpit, electrical
  power) where TransDigm is often the only certified source; each part is a tiny share of a plane's cost, so customers rarely
  resist price. [Fact: 10-K Item 1 for proprietary share; Inference for pricing power]
- Aftermarket (~55%) earns more than OEM. Defense share 35–40% is larger than often assumed. [Fact: 10-K FY2026]
- Capital needs are tiny: capex $274m on $10.6B sales (2.6%); FCF (CFO − capex) $1.9B FY2026 after $2.0B interest. [Fact: Webull CF]
- FY2027 drivers guided: commercial OEM up high-single to low-double digit; aftermarket and defense up high single digit. [Fact: 8-K]

## 2. Industry and competitive position

- See `../_industry.md`: TDG has the best margins in the folder; peers HEI (PMA copies + niche parts, low debt), Loar (2024
  IPO, same playbook), Woodward, Curtiss-Wright. [Reference: industry study 2026-12-18]
- **Moat:** certification (FAA/defense qualification makes switching slow and costly) + proprietary designs + small spend per
  part. Durable as long as pricing does not trigger regulation or customer/government push-back. [Inference]
- **Cyclicality:** FY2020–21 sales fell from $5.2B to $4.8B, margin held at 34–36%. Shares are far more cyclical than the
  business because of the debt. [Fact: Webull IS; Inference]

## 3. Returns — how judged without ROE

Equity is negative every year (FY2026 −$10.0B) because special dividends were borrowed: dividends paid FY2017–26 total
$19.2B (FY2017 $2.6B, FY2019 $1.7B, FY2020 $1.9B, FY2022 $1.1B, FY2024 $2.0B, FY2025 $9.6B = $90/share). So ROE and the
retained-earnings test (tool output shows "n/a") do not apply. Used instead [script `data/metrics_2026-12-18.txt`]:

| FY | Op. margin | Invested capital (net debt + equity, $m) | After-tax ROIC on start capital | Net debt / EBIT | EBIT / interest | FCF ($m) |
|---|---|---|---|---|---|---|
| 2017 | 41.2% | 8,161 | — | 7.7× | 2.4× | 718 |
| 2018 | 43.3% | 8,996 | 15.6% | 6.6× | 2.5× | 949 |
| 2019 | 36.8% | 12,537 | 16.5% | 8.0× | 2.2× | 913 |
| 2020 | 33.8% | 11,377 | 10.6% | 8.9× | 1.7× | 1,108 |
| 2021 | 35.9% | 12,395 | 11.7% | 8.9× | 1.6× | 808 |
| 2022 | 40.9% | 13,023 | 13.8% | 7.6× | 2.1× | 829 |
| 2023 | 43.5% | 14,294 | 17.0% | 5.7× | 2.5× | 1,236 |
| 2024 | 43.7% | 12,329 | 18.7% | 5.4× | 2.7× | 1,880 |
| 2025 | 47.0% | 17,521 | 25.9% | 6.5× | 2.6× | 1,816 |
| 2026 | 45.3% | 22,484 | 21.0% | 6.8× | 2.4× | 1,913 |

Tax assumed 23% (FY2027 guide implies ~23%). Invested capital is unaffected by debt-funded dividends (debt up, equity down by
the same amount), so its growth ≈ money put into acquisitions and the business.

- **Return on money added:** FY2017→26 +$14.3B capital, +$3.34B EBIT → 23c pre-tax / 18c after tax per $1 a year;
  FY2021→26 30c / 23c; FY2023→26 23c / 18c. Around the 20c rule: pass before tax, slightly under after tax. [Inference]
- Tangible invested capital (ex goodwill and intangibles) ~$4.4B earns >100%: the true cost is acquisition prices. [Inference]
- Per share: GAAP diluted EPS $7.88 (FY2017) → $35.56 (FY2026), +18%/yr, with ~4% more diluted shares (55.5m → 57.6m). [Fact: Webull]

## 4. Balance sheet and debt

- Total debt $34,763m (incl. $873m securitization, finance leases), cash $2,279m; net debt ~$32.5B ≈ 5.8× FY2026 EBITDA as
  defined. Interest expense $2,008m FY2026, ~$2,255m guided FY2027. ~75% of gross debt fixed (policy ≥75% fixed); variable debt
  partly hedged with swaps and collars. [Fact: 8-K, 10-K FY2026]
- TODO: maturity schedule and covenants (10-K note 10) not read.
- Stock comp $158m FY2026, $157m FY2025 (inside operating income). Diluted shares 57.6m vs 54.6m outstanding (option pool). [Fact: 10-K]

## 5. Red flags and tails

- **DoD pricing:** 10-K risk factors: subsidiaries are periodically subject to pricing reviews; the government can audit costs
  and may limit prices to "costs approved by the auditor, plus a nominal fee"; suspension/debarment possible. [Fact: 10-K FY2026]
  DoD Inspector General reports (2019, 2021) found excess profit on spares; TDG refunded some money. [Reference, TODO: verify]
- **Leverage as policy:** not dishonest, openly stated, but a deep downturn plus high rates would hurt shareholders badly.
- **Option-heavy pay:** management paid mainly in options (dividend equivalents $59m FY2026, $208m FY2025). [Fact: 10-K]
- Not a "too hard" case: business is easy to explain and earnings predictable; the issues are price and leverage. [Inference]

## 6. Valuation

- **Owner earnings (unlevered):** FY2026 EBITDA $5,217m − capex $274m − 23% tax on EBIT $4,783m ($1,100m) = **$3,843m**.
  FY2027 guide (EBITDA as defined $6,270m mid, less ~$350m of add-backs, capex ~$300m, D&A ~$520m) → ~$4.2B after normal
  working capital. Normal: **$3.9B** (≈5% below the FY2026–27 average for the aftermarket high point). Interest tax shield
  (~$0.5B/yr) ignored: conservative.
- **EV:** 57.6m diluted × $1,251.89 = $72.1B + debt $34.8B − excess cash $2.0B + minority $0.1B = **$105.0B → 26.9× OE**.
- **Assumptions:** growth 9% (yrs 1–5), 6% (6–10), 3% terminal; discount 10%; reinvest at 18% after-tax ROIC → 50% payout;
  5-year hold, exit 22×; MOS 40% (high risk).
- **Result** (`valuation.md`): intrinsic **$839**; after MOS $504; 20%-return price **$478** → buy price **$478**. Expected return at
  $1,252 ≈ 6.9%/yr. Sensitivity: 11% growth + 25× exit → $680; 7% + 19× → $303. Leverage makes per-share value swing hard.

## 7. Decision

**Watch, buy price $478** (price $1,251.89, 2026-12-17). Superb business; at 27× owner earnings and 5.8× leverage the price
pays for years of growth. A 20% return needs a ~60% fall, which only a crash would bring.
- What would prove me wrong: net debt below 5× while organic growth stays high single digit, with deals still earning ~20%+.
- Review on: Q1 FY2027 results (early Feb 2027).

## TODO
- Operating lease liabilities; debt maturities and covenants (10-K note 10).
- Verify DoD IG reports and refunds from the original reports.
- Sole-source share of sales (10-K gives proprietary ~90%).

## Filing check (2026-12-22, Duet)

This write-up was already built from the company's latest results filing (see `source` in valuation.yaml), so the numbers were not fetched again. Stock pay check: owner earnings start from cash flow or an adjusted figure, so nothing is counted twice. No change.
