# Bristol-Myers Squibb Company (BMY) — research

> **Current buy price: $30.09** (2026-12-29: fair value $42.98 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-22 · Industry: pharma_biotech (neutral) · Outcome: **Watch, buy price $14.41** (price $55.75, Webull close 2026-12-21)

Filing check 2026-12-22: buy price $14.41 (was $15.23) after taking out interest on spare cash that was counted twice; intrinsic about $42.98; about -3% a year at the Dec 21 price.

Claude Doc: TODO (daily Doc limit; make after 00:00 UTC Dec 27)

## 1. The answer
~12x unlevered owner earnings and a 4.5% dividend, but Eliquis and Opdivo (most of today's profit) lose US patents around 2028,
and the big deals (Celgene $74B, Karuna $14B) have not lifted per-share earnings. About -2%/yr expected at $55.75 on a 9x exit.
Intrinsic ~$45; 20%-a-year price $14.41.

## 2. Business
- [Fact] Q3 2026: revenue $13.1B (+7%). Growth Portfolio $7.7B (+12%); Legacy $5.4B (+1%) — Eliquis +25% to $4.7B,
  Revlimid -47%, Pomalyst -81%, Opdivo -6% (Q3 2026 8-K Ex. 99.1).
- [Fact] 2026 guide: revenue $49.75-50.25B (raised); non-GAAP EPS $6.35-6.55, cut from $6.75-7.00 for ~$1.2B acquired IPRD (same).
- [Fact] Cobenfy (schizophrenia, from Karuna): 9M 2026 sales only $176M (same).
- [Inference] Oncology and hematology franchises are real, but the company has to keep buying drugs to stay level.

## 3. Numbers (USD millions)
| Year | Revenue | Net income (GAAP) | ROE (start-of-year equity) | Equity end (approx.) |
|---|---|---|---|---|
| 2018 | 22,561 | 4,920 | — | 14,100 |
| 2019 | 26,145 | 3,439 | 24.4% | 51,600 |
| 2020 | 42,518 | -9,015 | -17.5% | 37,800 |
| 2021 | 46,385 | 6,994 | 18.5% | 37,000 |
| 2022 | 46,159 | 6,327 | 17.1% | 31,100 |
| 2023 | 45,006 | 8,025 | 25.8% | 29,400 |
| 2024 | 48,300 | -8,948 | -30.4% | 16,300 |
| 2025 | 48,194 | 7,054 | 43.3% | 18,700 |
Source: Webull; equity = book value per share x shares. Losses in 2020 (Celgene IPRD/CVR) and 2024 (Karuna IPRD $12.1B [Reference]).
Average ROE 2021-25: 14.8% (below our 15% warning).

## 4. Retained earnings test
- Tool: n/a (window starts in a loss year). [Inference] Per share: GAAP EPS $3.01 (2018) → $3.46 (2025); non-GAAP ~$3.98 (2018,
  [Reference]) → ~$6.45 (2026 guide) while ~$90B of deals were paid partly in shares and debt → **fails** on a per-share view.

## 5. Balance sheet and cash
- [Fact] 30 Sep 2026: cash and marketable securities $13.0B, debt $42.9B, net debt $29.9B (from $34.0B at end-2025) (8-K).
- [Fact] 2025: operating cash flow $14.2B, capex $1.3B, dividends $5.0B, debt repaid $5.2B (Webull).

## 6. Now
- [Fact] Q3 2026 non-GAAP EPS $1.35 (-17%) after $1.6B acquired IPRD (8-K).

## 7. Management
- [Inference] No fraud-type red flags. Capital allocation (Celgene CVR, Karuna) has been costly. TODO: proxy, 10-K legal note.

## 8. Valuation (tools/valuation.py → valuation.md)
- Unlevered owner earnings $12.0B [Inference]: non-GAAP profit ~$13.2B + after-tax interest ~$1.7B, less ~$3B a year as the cost of
  buying replacement drugs. EV $144.3B → 12.0x.
- Growth -4% (years 1-5), +3% (6-10), terminal 2%, discount 10%, exit 9x, 80% paid out, MOS 30%.
- Intrinsic $44.61; after MOS $31.23; 20%-a-year price $14.41 → **buy $14.41**. Expected ~-2.3%/yr at $55.75.

## 9. Risks
Eliquis and Opdivo patent losses (~2028); Medicare price negotiation (Eliquis is on the first list); weak Cobenfy launch; deal risk.

## 10. Peers
PFE buy $6.78 (same cliff logic), MRK, ABBV, JNJ, AMGN, GILD (pharma study, Dec 21).
