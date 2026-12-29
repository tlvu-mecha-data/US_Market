# ODFL — Old Dominion Freight Line

> **Current buy price: $86.54** (2026-12-29: fair value $123.63 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | transportation (less-than-truckload, LTL) |
| Exchange | Nasdaq |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $124 |
| Buy price (USD/share) | **$87** (price $167.68, Webull close 2026-12-17) |
| Risk / margin of safety | Medium, 30% |
| ROE on start-of-year equity | 19–37% 2017–25; 31% average 2021–25; 24.1% in 2025 (trough year) |
| $ earned per $1 retained | 30c on the repo formula (buybacks count as paid out), passes; 10c company / 12c per share if buybacks count as kept, fails |

> Labels: **[Fact]** with a source · **[Inference]** ours · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. FY2016–25 and Q4 2025–Q3 2026 from Webull statements. FY2025 checked against
> ODFL's 8-K Ex. 99.1 (Q4/FY2025 release, 2026-02-04, ir.odfl.com): revenue $5,496.4m, operating income $1,361.0m, operating
> ratio 75.2%, net income $1,023.7m, EPS $4.84, equity $4,311.1m, cash $120.1m, capex $415.0m, buybacks $730.3m, dividends
> $235.6m — all match. Q3 2026 checked against the 8-K Ex. 99.1 (Oct 2026): revenue $1,590.7m, OR 71.5%, net income $343.7m,
> EPS $1.65 — match. SEC EDGAR structured data not reachable from Duet.
> Plain-English write-up for Murphy (Claude Doc "Old Dominion Freight Line (ODFL) deep dive"): https://claude.ai/artifact/6Ub1rW4EwpdYXzEdweMwP2

## 0. Thesis summary

- **How it makes money:** picks up small shipments (pallets, not full trucks) from ~thousands of shippers, pools them through
  ~260 service centers and delivers them across the US. Price per hundred pounds and freight volume (tons per day) drive
  revenue; most costs (drivers, terminals, trucks) are fixed, so volume swings move profit a lot. [Fact: 8-K releases]
- **Why it is good:** best service in LTL (lowest claims, on-time) lets it raise prices every year, even in a slump: revenue
  per hundredweight +3.9% in 2025 while tonnage fell 8.8%. Operating margin 25–29% from 2021 to 2025 vs Saia ~11–15%; never a
  loss year; almost no debt ($20m). Owns its terminals and has ~35% spare door space for the next upturn. [Fact: 8-K FY2025,
  Q3 2026; Reference: FreightWaves Oct 2026 for door space]
- **Weak point for our rules:** most retained money went into buybacks at 25–35x earnings, which earn only ~3c per $1. Money put
  into new terminals earned ~27c per $1 — the business itself passes easily; the buybacks drag the per-share figure.
- **Biggest risk:** price. At $167.68 the stock is ~29x normal owner earnings and ~28x 2026's likely profit, which already
  includes a fuel-surcharge boost. A long freight slump, or a strong rival (FedEx Freight spun off June 2026), would hurt.
- **Valuation:** expected return at today's price about **8% a year**; buy price **$87**. **Watch.**

## 1. How the business makes money

- One segment: LTL trucking. FY2025 revenue $5.5B (−5.5%): tonnage per day −8.8%, revenue per hundredweight +3.9%.
  [Fact: 8-K FY2025]
- 2026 recovery is starting: Q3 2026 revenue $1.59B (+13%; +5% without fuel surcharges, diesel +48% y/y); tonnage flat in Q3,
  up 1.6% in September, the first rise in over two years; 4.9% general price rise on Oct 5. Q4 2026 guide: revenue
  $1.54–1.58B, operating ratio 73.5%. [Fact: 8-K Q3 2026; Reference: FreightWaves Oct 2026]
- Fuel surcharges pass diesel costs on with a lag; high diesel lifts revenue and, for a while, profit. That boost fades when
  fuel prices fall. [Inference]

## 2. Industry and position

- See `industries/transportation/_industry.md`. LTL is a network business: service centers near cities are hard to get, so the
  top carriers (ODFL, Saia, XPO, FedEx Freight, ArcBest, TForce) keep pricing discipline. Yellow's 2023 bankruptcy removed a
  big low-price rival. [Fact: industry file]
- ODFL has the best operating ratio in the group (71.5% Q3 2026 vs Saia ~85–89%) and in past upturns grew 9–10 points faster
  than the market. [Fact: 8-K; Reference: management via FreightWaves]
- Wind: neutral. Industrial freight is weak; reshoring and e-commerce help slowly. [Inference]

## 3. Management and capital allocation

| Year | Revenue | Op. margin | Net income | ROE (start equity) | Dividends | Buybacks | Payout | FCF (CFO − capex) |
|---|---|---|---|---|---|---|---|---|
| 2017* | 3,358 | 17.1% | 359 | 19.4% | 33 | 8 | 11% | 154 |
| 2018 | 4,044 | 20.2% | 606 | 26.6% | 43 | 163 | 34% | 312 |
| 2019 | 4,109 | 19.9% | 616 | 23.0% | 55 | 241 | 48% | 505 |
| 2020 | 4,015 | 22.6% | 673 | 21.8% | 71 | 364 | 65% | 708 |
| 2021 | 5,256 | 26.5% | 1,034 | 31.1% | 92 | 599 | 67% | 662 |
| 2022 | 6,260 | 29.4% | 1,377 | 37.4% | 134 | 1,277 | 103% | 916 |
| 2023 | 5,866 | 28.0% | 1,240 | 33.9% | 175 | 454 | 51% | 812 |
| 2024 | 5,815 | 26.6% | 1,186 | 27.9% | 224 | 967 | 100% | 888 |
| 2025 | 5,496 | 24.8% | 1,024 | 24.1% | 236 | 730 | 94% | 955 |

*2017 excludes the $104.9m one-off tax-reform gain. USD millions. [Fact: Webull; 2025 matches 8-K]

- **Retained earnings test.** Repo formula (net income − dividends − buybacks kept): 2020–25 kept $1.15B, profit rose $351m →
  **30c per $1, passes** (tool output). If buybacks count as money kept (the basis used for UNP and CNI): 2016–25 kept $7.1B,
  profit rose $728m → **10c**; per share, kept $31.02, EPS rose $1.19 → $4.84 → **12c, fails**. 2025 is a trough year, so
  both are on the low side. [Fact-based calculation]
- **Where the money went:** capex above depreciation 2017–25 = $2.4B (new service centers, doors, trucks); after-tax operating
  profit rose ~$660m → **~27c per $1** reinvested in the business. Buybacks 2016–25 = $4.9B at roughly 25–35x earnings → ~3–4c
  per $1. [Inference from Webull figures]
- Shares down from ~249m (2016, split-adjusted) to 208m (Q3 2026): −17%. Stock pay ~$16m a year, small. [Fact: Webull; 10-Q
  Q2 2026 equity statement]
- Management: CEO Marty Freeman (since 2023), long-tenured team, Congdon family still involved. Kept investing in capacity
  through the slump, cut 2026 capex to $265m with spare doors on hand. [Fact: 8-K FY2025 for capex guide; Reference: news]
- Issues: a 401(k) fee class action settled for $1.9m (small); 10-Q says no legal matter is material. No red flags found.
  [Reference: Law360; Fact: 10-Q Q2 2026 note 4]

## 4. Financial strength

- Q3 2026: debt $20m, cash $466m, equity $4.67B. Cash from operations ~1.3x net income over 2016–25 (profits turn into cash).
  Strongest balance sheet in trucking. [Fact: 8-K Q3 2026, Webull]
- TODO: operating lease liability (10-K note; small, it owns most service centers).

## 5. Valuation

- Owner earnings = net income + depreciation − maintenance capex (= depreciation; spending above that is growth). Stock pay is
  already inside net income. Normal through the cycle: **$1.2B** (net income 2021–25 average $1.17B; peak $1.38B in 2022;
  trough $1.02B in 2025; 2026 on track for ~$1.25B helped by fuel). [Inference]
- EV $34.6B (market cap $34.9B + debt $20m − excess cash $0.35B) → **28.8x owner earnings** (3.5% yield).
- Assumptions: growth 9% for 5 years (freight recovery, prices +4–5% a year, share gains), 6.5% years 6–10, 3% after; exit
  24x (ODFL's P/E ranged ~20–35x over 2016–25); discount 10%; reinvest at 27%.
- Result (`valuation.md`): intrinsic value **$124**; after 30% margin of safety $87; 20%-a-year price $102 → **buy price $87**.
  At $167.68 the expected return is about **8% a year**. Even with 13% growth and a 30x exit, the 20%-a-year price is ~$142.

## 6. Decision

- **Watch, buy price $87** (price $167.68 on 2026-12-17; intraday ~$170 on 2026-12-18; 52-week range $153–251).
- Why: the best business in trucking, but the price already assumes a strong upturn; it would need to fall ~48% to give us
  30% margin of safety and 20% a year.
- What would prove me wrong: a long upturn with tonnage +5–8% a year and margins back to 29–30%, with earnings near $2B by
  2030; then ~$120–140 would be a fair entry.
- Review on: a price under ~$120, or two quarters of tonnage up 5%+.

## TODO

- Operating lease liability (10-K FY2025 note). Exact stock pay (10-K cash flow statement).

## Filing check (2026-12-22, Duet)

This write-up was already built from the company's latest results filing (see `source` in valuation.yaml), so the numbers were not fetched again. Stock pay check: owner earnings start from cash flow or an adjusted figure, so nothing is counted twice. No change.
