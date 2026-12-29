# Meritage Homes Corporation (MTH) — research

> **Current buy price: $59.50** (2026-12-29: fair value $85.00 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-21 · Industry: homebuilders (neutral) · Outcome: **Watch, buy price $35.96** (was $38 before the Dec 23 interest-on-cash fix) (price $54.76, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/RLgt2Ac8sv7mQJgj4td22v

## 1. The answer
Cheap on book (0.70x) but earnings are falling fast and the 20-cent test fails badly. On a modest margin recovery
(8.5% net) it returns ~13%/yr at $54.76; if margins stay at today's ~6%, ~6%/yr. Buy price $38; intrinsic ~$89.

## 2. Business
- [Fact] Entry-level and first move-up homes, mostly spec-built; Q3 2026 closing ASP $365K; 348 communities, mainly Sun Belt
  (Q3 2026 release, 8-K Ex. 99.1).
- [Inference] Most rate-sensitive buyers; margin is given up through rate buydowns when demand is weak.

## 3. Numbers (USD millions, split-adjusted)
| Year | Revenue | Net income | Net margin | ROE (start-of-year equity) | Equity end (approx.) |
|---|---|---|---|---|---|
| 2018 | 3,529 | 227 | 6.4% | — | 1,841 |
| 2019 | 3,667 | 250 | 6.8% | 13.6% | 2,010 |
| 2020 | 4,501 | 423 | 9.4% | 21.0% | 2,409 |
| 2021 | 5,141 | 737 | 14.3% | 30.6% | 3,118 |
| 2022 | 6,292 | 992 | 15.8% | 31.8% | 4,007 |
| 2023 | 6,138 | 739 | 12.0% | 18.4% | 4,693 |
| 2024 | 6,395 | 786 | 12.3% | 16.8% | 5,240 |
| 2025 | 5,858 | 453 | 7.7% | 8.6% | 5,434 |
| TTM Q3 2026 | ~4,950 | ~290 (EPS $4.43) | ~6% | ~5% | 5,044 (30 Sep) |
Source: Webull (SEC data site blocked); equity approximated as BVPS x diluted shares. TODO: check against 10-K.

## 4. Retained earnings test
- BVPS $22.60 (2018) → $78.30 (Q3 2026): +$55.7. EPS $2.79 → $4.43 TTM (+$1.64), or ~$7.7 normal (+$4.9).
  **3–9 cents per retained dollar: fails badly.**

## 5. Balance sheet
- [Fact] 30 Sep 2026: debt 1,851.8 (senior and convertible notes), cash 677.5, net debt 1,174.3, net debt to capital 18.9%
  (debt to capital 26.9%); no revolver borrowings. ~71,800 lots owned or controlled (80,800 a year earlier).

## 6. Now
- [Fact] Q3 2026: closings 3,187 (-14%), revenue 1,162.4 (-17%), home GM 17.4% (adjusted 17.9% vs 20.1%), SG&A 11.0%,
  net orders 3,083 (-15%), absorption -21%, backlog 1,611 homes / $637M; EPS $1.04 (-25%). Land spend -40%.
- [Fact] 9M 2026: EPS $3.22 (-37%); buybacks $285M (4.1M shares); dividends $94M; 177% of earnings returned.

## 7. Management
- [Inference] No red flags found. Returning more than earnings can't last in a weak year. TODO: need 2026 proxy.

## 8. Valuation (tools/valuation.py → valuation.md)
- Normal owner earnings $500M [Inference]: 8.5% net margin on ~$5.9B revenue (2018-19 6.4-6.8%, 2021-22 14-16%).
- Growth 3%, terminal 2.5%, discount 10%, exit 10x, MOS 30%.
- Intrinsic $89.39; after MOS $62.57; 20%-a-year price $38.31 → **buy $38**. Expected ~13%/yr at $54.76.
- Sensitivity: OE $380M (today's level) → buy $24, ~6%/yr.

## 9. Risks
Entry-level demand turns first; spec inventory to discount; payouts above earnings.

## 10. Peers
TOL $94 (~12%), PHM $84 (~12%), DHI $86 (~10%), NVR $3,455 (~11%), LEN $34 (~8%), MTH $38 (~13% / ~6%).

## Filing check (2026-12-23)
- Starting figure: a normal net margin (~8.5%) on revenue. Net income includes interest earned on cash (Webull 'other' income ~$44-45M a year in 2024-25 holds that plus the mortgage and title business), while the $677M cash is also counted in EV. [Inference] About $28M a year of interest (~$20M after tax) is taken out, as for M/I Homes. Shares (64.42M at Sep 30 2026) and notes ($1,852M) match the Q3 2026 8-K used in the write-up.
- **Buy price changed from $38 to $35.96** (intrinsic $85.00; ~12%/yr at $54.76). The Claude Doc was updated to $35.96 the same day.
