# GE — GE Aerospace

> **Current buy price: $102.07** (2026-12-29: fair value $157.03 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | aerospace_defense |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $157 (bear ~$121, bull ~$194 if 2026 record earnings are the new normal) |
| Buy price (USD/share) | **$102** (price $331.85, Webull close 2026-12-17) |
| Risk / margin of safety | Medium-high / 35% |
| ROE on start-of-year equity | 24% (FY2024), 45% (FY2025); adjusted net income on start equity ~35% (FY2025), ~45% (2026E) |
| $ earned per $1 retained (per share) | ~$0.41 (FY2024–25 retained $8.41/share; adjusted EPS $4.60 → ~$8.05 in 2026E). Passes, helped by the aftermarket boom |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18). SEC EDGAR data could not be reached from the Duet workspace; history is from Webull
> statements checked against the FY2025 and Q3 2026 earnings releases (8-K), the 10-K FY2025 and the 10-Q Q3 2026.
> Lean pass; TODOs at the end. Plain-English write-up for Murphy (Claude Doc "GE Aerospace deep dive"): https://claude.ai/artifact/KHcFPAddUbN3eLpCNNwp3s

## 0. Thesis summary

- **How it makes money:** jet engines (alone and through CFM, its 50/50 venture with Safran: LEAP, CFM56) sold near cost, then
  decades of spare parts and overhauls. Installed base ~50,000 commercial and ~30,000 military engines. FY2025 CES revenue
  $33.3B, of which services $25.0B (75%) and equipment $8.3B. Defense & Propulsion (DPT) $10.6B. [Fact: 10-K FY2025; 8-K Q4 2025]
- **Why it is good:** CES margin 26.6% (FY2025), 27.9% (Q3 2026); services backlog over $170B; adjusted operating profit $7.3B
  (2024) → $9.1B (2025) → $10.9–11.0B guided 2026; free cash flow $6.2B → $7.7B → $9.1–9.4B guided, above net income. [Fact: 8-Ks]
- **Management:** CEO Larry Culp (since 2018) broke up the conglomerate (GE HealthCare Jan 2023, GE Vernova Apr 2024), cut debt,
  and has a good record on guidance (2026 raised each quarter). Heavy buybacks ($7.4B in 2025, $4.0B 2026 YTD; $16B left). [Fact]
- **Biggest risks:** (1) the aftermarket is at a boom: new-plane shortages keep old CFM56 engines flying and spare-part prices
  high; 2020 showed what a travel shock does; (2) run-off long-term care insurance (~$34B of liabilities, a $328m reserve charge
  in 2026); (3) the $11.75B CPP castings deal (closing 2H 2027); (4) GE9X certification delay. [Fact/Inference]
- **Valuation:** normal unlevered owner earnings ~$8.0B vs EV ~$356B (44×). Intrinsic $157, buy price **$102**. Even if 2026
  record earnings are normal and grow 12% a year, value ~$194, far below $332. Expected return at today's price about −2% to
  +2% a year. **Watch.**

## 1. How the business makes money

### 1.1 Segments

| Segment | FY2024 revenue | FY2025 revenue | FY2025 op. profit | Margin | YTD 2026 margin | Source |
|---|---|---|---|---|---|---|
| Commercial Engines & Services (CES) | 26,881 | 33,314 | 8,861 | 26.6% | 27.2% | 8-K Q4 2025, Q3 2026 |
| Defense & Propulsion Technologies (DPT) | 9,478 | 10,554 | 1,296 | 12.3% | 13.1% | same |
| Adjusted total (after corporate, eliminations) | 35,121 | 42,322 | 9,055 | 21.4% | 22.0% | same |

GAAP revenue ($45.9B in 2025) also includes run-off insurance revenue (~$3B a year), which is outside the aerospace business.

### 1.2 Drivers
- Departures and engine age drive shop visits. CFM56 (older fleet, very profitable service) is flying longer because Airbus and
  Boeing cannot deliver new planes fast enough; LEAP (newer, less profitable service so far) is reaching its first heavy shop
  visits. Management expects LEAP service margins to improve "starting in 2028 and beyond". [Fact: Q3 2026 webcast]
- Q3 2026: CES services revenue +17% (spare parts +20%+, internal shop visits +12%), equipment +38%, orders +49%. 2027 services
  growth guided low double digits. [Fact: 8-K Q3 2026]

### 1.3 Capital needs
Capex $1.27B in FY2025 (2.8% of revenue), about the same as depreciation ($1.22B). Customer advances and long-term service
agreements fund much of the working capital; FCF conversion was 113% (2025) and is guided above 100% (2026). [Fact: 8-K, Webull]

## 2. Industry and competitive position

### 2.1 Industry
Tailwind for the commercial aftermarket: ~18,000-plane backlog (about 10 years of production), fewer retirements, more flying.
Defense is a budget tailwind with lower margins. See `../_industry.md`.

### 2.2 Peers (from `../_industry.md`, Webull data)

| Metric | GE | RTX | HEI | TDG |
|---|---|---|---|---|
| Operating margin last year | 17% GAAP (21% adjusted) | 10% | 23% | 45% |
| ROE on start equity, last | 45% | 11% | 19% | negative equity |
| P/E (TTM) | 39× | 32× | 58× | 35× |

### 2.3 Moat
Wide moat [Inference]: engines are certified for a plane for decades, the engine maker (and CFM) controls the parts and the
repair data, and airlines buy service agreements tied to flight hours. Only three big makers compete (GE/CFM, Pratt & Whitney,
Rolls-Royce), and on the A320neo/737 MAX market CFM has the 737 MAX alone and most A320neo orders. [Reference for share]
Threats: independent repair shops and copied parts (HEICO-type PMA), airline pushback on spare-part prices. [Inference]

### 2.4 Cyclicality
GE Aviation's profit fell from ~$6.8B (2019) to ~$1.2B (2020) when air travel stopped [Reference: GE 2020 annual report, not
re-checked]. The aftermarket recovers, but a shock can cut a year or two of earnings. Value on normal earnings.

## 3. Management and capital allocation
- Larry Culp, CEO since Oct 2018, kept the run-off insurance and Bank BPH tails but finished the three-way split. [Fact]
- Capital use FY2023–25: buybacks ~$20.4B, dividends ~$3.0B, capex ~$3.2B; borrowings cut from $24.1B (2022) to ~$20B. [Fact: Webull cash flow]
- Big new deal: Consolidated Precision Products (castings) for **$11.75B**, ~$7B cash plus debt, close expected 2H 2027. Buys a
  key supplier (castings are the bottleneck of engine output) but at an unknown price multiple (CPP's profit not disclosed). [Fact: 10-Q Q3 2026] [Inference]
- Guidance record: 2026 adjusted EPS guide $7.10–7.40 (Jan) → $8.00–8.10 (Oct). [Fact: 8-Ks]
- TODO: proxy (pay targets, insider stakes); stock-based compensation amount.

## 4. Financials

### 4.1 Summary (USD millions)

| Year | GAAP revenue | Adjusted revenue | Adjusted op. profit | GAAP net income | Adjusted EPS | Equity (end) | ROE (start equity, GAAP) | FCF |
|---|---|---|---|---|---|---|---|---|
| 2023 (old GE) | 35,348 | — | — | 9,481 | — | 27,403 | 28% | — |
| 2024 | 38,702 | 35,121 | 7,253 | 6,556 | 4.60 | 19,341 | 24% | 6,203 |
| 2025 | 45,855 | 42,322 | 9,055 | 8,704 | 6.37 | 18,677 | 45% | 7,694 |
| 9M 2026 | 39,859 | 37,533 | 8,262 | 6,561 | 6.13 | 17,523 (Sep) | — | 6,728 |
| 2026E (guide) | — | ~+19–20% | 10,900–11,000 | — | 8.00–8.10 | — | ~45% (adjusted) | 9,100–9,400 |

Sources: Webull statements; 8-K Q4 2025 and Q3 2026. FY2023 and earlier mix in GE Vernova and gains on the GE HealthCare stake.

### 4.2 Earnings quality
- Adjusted profit removes run-off insurance profit (+$1.0B pre-tax in 2025), pension income (+$0.8B), stake gains and
  restructuring/separation costs. Adjusted net income ($6.8B in 2025) is the better measure of the aerospace business. [Fact]
- Equity is small ($17.5B) because of $20B+ of buybacks and the spin-offs; that inflates ROE. Tangible equity is only ~$4.5B
  (goodwill + intangibles ~$13B). [Inference]

### 4.3 Retained earnings test
Per share, FY2024–25: adjusted EPS $4.60 + $6.37 less dividends $1.12 + $1.44 = **$8.41 retained**; adjusted EPS rose from
$4.60 (2024) to ~$8.05 (2026E midpoint) = $3.45 → **~41 cents per $1**. Passes the 20c bar. Buybacks and the boom both helped.
The repo tool (GAAP, company totals) shows "n/a": GE paid out ~96% of GAAP earnings in 2023–25, so little was retained.

### 4.4 Balance sheet
Borrowings $19.3B, cash $8.8B plus $1.5B time deposits at Sep 2026 → net debt ~$9.0B, about 1× operating profit. Plus the
CPP purchase (~$7B cash, rest debt) in 2027. Comfortable. [Fact: 10-Q Q3 2026]

## 5. Red flags and tails
- **Run-off insurance:** long-term care reserves $23.8B (locked-in rate) at Dec 2025, insurance liabilities $34.1B at Sep 2026;
  2026 reserve review cost $328m pre-tax (care-cost inflation). Statutory capital contributions not disclosed beyond "future
  contributions" (TODO: check 10-K note). Valued here at zero, which assumes no more large top-ups. [Fact/Inference]
- **Bank BPH (Poland):** mortgage litigation, $1.1B of liabilities in discontinued operations. Small. [Fact]
- **History:** old GE's 2017–2018 accounting and insurance shocks (SEC settlement $200m in 2020) [Reference]. Current
  management clean; no material weakness. [Fact: 10-Q]
- **GE9X:** deliveries waiting for midseal certification; revenue deferred. [Fact: 8-K Q3 2026]
- No company-specific red flag that sends GE to the too hard pile. [Inference]

## 6. Valuation

Normal owner earnings (unlevered): normal adjusted operating profit **$9.8B** (2025 actual $9.06B; 2026 guide $10.95B; ~10% off
2026 for peak spare-part pricing and old engines flying longer) × (1 − 18% tax) = **~$8.0B**. Capex ≈ depreciation; SBC already
inside operating profit. Growth 10% a year for 5 years, 6% for 5 more, 3% after; 10% discount rate; exit 22× after 5 years;
margin of safety 35%.

| Case | Normal OE | Growth 1–5 | Intrinsic value/share |
|---|---|---|---|
| Bear (2025 level) | ~$6.8B | 8% | ~$121 |
| **Base** | **~$8.0B** | **10%** | **$157** |
| Bull (2026 record is normal) | ~$9.0B | 12% | ~$194 |

- After 35% margin of safety: **$102**. Highest price for 20% a year: $121. **Buy price $102** (lower of the two).
- At $331.85: EV ~$356B = 44× normal OE, ~40× 2026E; adjusted P/E 41×. Expected return ~−2% a year (base) to ~+2% (bull). See `valuation.md`.

## 7. Decision
**Watch, buy price $102.** One of the best businesses in the industry (wide moat, 75% of CES from services, cash above profit,
shareholder-minded management), but the price assumes the boom lasts and grows for a decade. Revisit after the FY2026 10-K
(late Jan 2027), the 2027 guidance and any travel shock that knocks the price down.

What would change it: CES margins and services growth holding through a slower year (raise normal OE to ~$9B → buy ~$125), or
another big insurance top-up / bad CPP integration (lower).

## TODO
- Stock-based compensation (10-K note), lease liabilities, pension funded status.
- Run-off insurance statutory capital plan (10-K Note on insurance).
- CPP revenue and profit (purchase multiple).
- Proxy: pay targets, insider stakes.
- Check FY2019–20 GE Aviation segment profit in the old annual reports (SEC blocked here).
