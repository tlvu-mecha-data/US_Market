# Elevance Health, Inc. (ELV) — research

> **Current buy price: $273.03** (2026-12-29: fair value $455.06 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-22 · Industry: healthcare_services (neutral) · Outcome: **Watch, buy price $168.95** (price $378.87, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/RVum6LtEwXvAXnrpYTNr6w

## 1. The answer
Second-largest US health insurer (Anthem Blue Cross plans) plus Carelon services. 2026 is a recovery year (adjusted EPS guide
raised to at least $29), but ROE has slid from ~17% to ~14% and the retained earnings test fails. ~16x unlevered owner earnings;
~7%/yr expected at $378.87. Buy price $168.95 (high risk, 40% MOS).

## 2. Business
- [Fact] Q3 2026: operating revenue $50.4B (+0.7%), benefit expense ratio 90.6% (-70 bp); Medicaid revenue $15.0B, members 8.2M
  (-4.9%); Medicare Advantage members 1.9M (-15.5%); Carelon revenue $19.3B (+5%), operating gain $0.9B (+17%) (Q3 8-K).
- [Inference] Blue Cross licenses in 14 states give local network scale; prices and margins are capped by employers and by
  government programs (Medicaid, Medicare Advantage, ACA), which are now ~half of members.

## 3. Numbers (USD millions)
| Year | Revenue | Net income | Net margin | ROE (start-of-year equity) | Equity end (approx.) |
|---|---|---|---|---|---|
| 2018 | 92,131 | 3,750 | 4.1% | — | 28,600 |
| 2019 | 104,260 | 4,807 | 4.6% | 16.8% | 31,900 |
| 2020 | 121,867 | 4,572 | 3.8% | 14.3% | 33,500 |
| 2021 | 138,639 | 6,158 | 4.4% | 18.4% | 36,100 |
| 2022 | 156,595 | 5,894 | 3.8% | 16.3% | 36,300 |
| 2023 | 171,340 | 5,987 | 3.5% | 16.5% | 39,400 |
| 2024 | 176,810 | 5,980 | 3.4% | 15.2% | 41,400 |
| 2025 | 199,125 | 5,662 | 2.8% | 13.7% | 44,100 |
Source: Webull; equity = book value per share x shares.

## 4. Retained earnings test
- Tool 2020-2025: **10 cents per $1 retained: fails.**
- [Inference] Per share: EPS $14.19 (2018) → ~$22 GAAP guide 2026 (+$7.8); book value $110.88 → $206.75 (+$95.9) ≈ **8 cents: fails**.

## 5. Balance sheet and cash
- [Fact] 30 Sep 2026: debt $30.8B, cash $10.3B (mostly in regulated insurers), parent cash ~$2.4B; investments $40.2B back reserves.
- [Fact] 9M 2026: buybacks $1.69B, dividends $1.12B; 2026 operating cash flow guide at least $6.5B (8-K). 2025 CFO only $4.3B.

## 6. Now
- [Fact] Q3 2026 GAAP EPS $6.27 (+17.9%), adjusted $6.99 (+15.9%); 2026 guide GAAP ≥ $22.00, adjusted ≥ $29.00 (raised) (8-K).
- [Fact] 9M 2026 includes a $935M accrual for a CMS notice on historical risk-adjustment data (8-K).

## 7. Management
- [Inference] The CMS risk-adjustment accrual is a warning sign about Medicare coding; not a fraud finding. TODO: 10-K legal note, proxy.

## 8. Valuation (tools/valuation.py → valuation.md)
- Unlevered owner earnings $7.0B [Inference]: adjusted profit ~$6.4B less ~$0.4B recurring charges + after-tax interest ~$1.1B.
  All cash treated as needed by the insurers (as for UNH, CI). EV $113.3B → 16.2x.
- Growth 7% then 5%, terminal 3%, discount 10%, exit 13x, 65% paid out, MOS 40%.
- Intrinsic $455.06; after MOS $273.03; 20%-a-year price $168.95 → **buy $168.95**. Expected ~7.1%/yr at $378.87.

## 9. Risks
Medical cost trend; government rates (Medicaid, Medicare Advantage); ACA subsidy changes; CMS risk-adjustment audits; PBM reform (CarelonRx).

## 10. Peers
UNH buy $206 at $349.16 (~10%/yr, Medicare billing probe); CI buy $167 at $253.76 (~12.8%). ELV is the most expensive of the three on owner earnings.
