# Forestar Group Inc. (FOR) — research

> **Current buy price: $20.75** (2026-12-29: fair value $34.59 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-21 · Industry: homebuilders (neutral) · Outcome: **Watch, buy price $13.74** (price $19.08, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/RbWj2ZCvUMegvWi5175aXY

## 1. The answer
Half of book value (0.51x) and 6.9x earnings with almost no net debt, but it is controlled by D.R. Horton, which buys about
86% of its lots, so outside shareholders depend on the prices DHI pays. Returns on equity are low (8% in FY2026) and the
20-cent test fails. About 14%/yr on normal earnings at $19.08; buy price $13.74 (MOS 40%, high risk).

## 2. Business
- [Fact] Buys raw land and develops finished residential lots, sold mainly to D.R. Horton and other builders; FY2026 sold
  13,545 lots at ~$111K each (Q4 FY2026 release).
- [Fact] ~86% of FY2026 lots went to D.R. Horton (11,629 of 13,545, derived from the release). 18,600 owned lots are subject
  to D.R. Horton's right of first offer. The release calls Forestar a majority-owned subsidiary of D.R. Horton.
- [Reference] D.R. Horton owns roughly 62% of the shares. TODO: confirm stake and the master supply agreement terms in the 10-K.

## 3. Numbers (USD millions; fiscal years end Sep 30)
| FY | Revenue | Net income | Net margin | ROE (start-of-year equity) | Equity end (approx.) |
|---|---|---|---|---|---|
| 2019 | 428 | 33 | 7.7% | — | 808 |
| 2020 | 932 | 61 | 6.5% | 7.5% | 872 |
| 2021 | 1,326 | 110 | 8.3% | 12.6% | 1,003 |
| 2022 | 1,519 | 179 | 11.8% | 17.8% | 1,199 |
| 2023 | 1,437 | 167 | 11.6% | 13.9% | 1,374 |
| 2024 | 1,509 | 203 | 13.5% | 14.8% | 1,599 |
| 2025 | 1,662 | 168 | 10.1% | 10.5% | 1,777 |
| 2026 | 1,635 | 143 | 8.7% | 8.0% | 1,916 |
Source: Webull (SEC data site blocked); equity approximated as BVPS x shares. TODO: check against 10-K.

## 4. Retained earnings test
- BVPS $16.84 (FY2019) → $37.56 (FY2026): +$20.7. EPS $0.79 → $2.78 (+$2.0). **About 8–10 cents per retained dollar: fails.**
- [Inference] Operating cash flow was negative in most years as money went into more land; the business grows its land book
  faster than its profits.

## 5. Balance sheet
- [Fact] 30 Sep 2026: cash $657M, debt $794M, net debt to capital 6.7%, liquidity $1.3B; real estate $2.53B.
- [Fact] Lots: 58,200 owned + 26,200 controlled; 21,500 owned lots under contract (~$2.2B of future revenue).

## 6. Now
- [Fact] FY2026: revenue $1.64B (-2%), EPS $2.78 ($3.29), gross margin ~19.7%. FY2027 guidance: 12,000–13,000 lots,
  revenue $1.4–1.5B (down).

## 7. Management and governance
- [Inference] The key issue is related-party control: DHI sets much of Forestar's demand and, through the relationship,
  influences lot prices. That is why it trades at half of book. No dishonesty found, so Watch, not Too hard, but a
  high-risk margin of safety (40%). TODO: proxy, related-party section of the 10-K.

## 8. Valuation (tools/valuation.py → valuation.md)
- Normal owner earnings $150M [Inference]: ~10% net margin on ~$1.5B revenue; net income used as owner earnings (land is
  working capital).
- Growth 3%, terminal 2.5%, discount 10%, exit 8x, MOS 40%.
- Intrinsic $36.80; after MOS $22.08; 20%-a-year price $13.74 → **buy $13.74**. Expected ~14%/yr at $19.08.
- Sensitivity: OE $120M → buy ~$10.89, ~8%/yr.

## 9. Risks
DHI control and pricing; land write-downs in a deep downturn; low ROE even in good years.

## 10. Peers
Lot developer, not a builder; cheapest on book in the group. DHI (its parent) buy $86.

## Filing check (2026-12-22)
- [Fact] FY2026 (Webull, matching the Q4 FY2026 8-K used in the write-up): revenue $1,635.1M, operating income $181.4M, non-operating (mostly interest) income $10.7M, net income $142.6M, diluted shares 51.2M.
- Starting figure: a 10% net margin, which includes the interest earned on the $657M cash that is also counted in EV. Corrected: owner earnings $150M -> $142M. **Buy price changed from $14.77 to $13.74** (intrinsic $34.59; ~13%/yr at $19.08).
