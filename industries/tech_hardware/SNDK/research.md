# Sandisk Corporation (SNDK) — research

> **Current buy price: $40.58** (2026-12-29: fair value $67.63 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-22 · Industry: tech_hardware (neutral) · Outcome: **Watch, buy price $34.75** (price $91.85, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/34SV9dUwh1AtHxLqptviNK

## 1. The answer
Sandisk makes NAND flash memory (with Kioxia in a joint venture). AI data-centre demand sent flash prices to records: net income was $19.4B over the last four quarters, after three loss years. Memory is a commodity with violent cycles, so we value it on mid-cycle earnings of ~$4B, not the peak. On that basis it costs about 26.8x owner earnings and the expected return is about -5.9% a year. Buy price $34.75.

## 2. Business
- [Fact] NAND flash chips, SSDs for data centres and PCs, memory cards and USB drives; wafers made in Japan with Kioxia (10-K FY2026). Spun off from Western Digital in February 2025.
- [Inference] One of five NAND makers (Samsung, SK Hynix/Solidigm, Kioxia, Micron, Sandisk); prices swing with supply.

## 3. Numbers (USD millions; fiscal years end early July)
| Period | Revenue | Net income | EPS |
|---|---|---|---|
| FY2023 | — | — | -$2.31 |
| FY2024 | — | — | -$0.72 |
| FY2025 | ~7,395 | ~-1,650 | -$1.41 |
| FY2026 | ~20,413 | ~11,525 | $9.22 |
| Q2 FY2026 | 3,025 | 803 | $0.64 |
| Q3 FY2026 | 5,950 | 3,615 | $2.88 |
| Q4 FY2026 | 8,965 | 6,903 | $5.46 |
| Q1 FY2027 | 11,031 | 8,101 | $6.58 |
TTM EPS $15.56. Source: Webull (SEC data site blocked); annual revenue and net income derived from EPS and margin, so approximate. TODO: check against 10-K.

## 4. ROE and retained earnings
- ROE 92% in FY2026 after losses before; not a guide in a commodity cycle. Retained earnings test not meaningful (new company, one boom year).

## 5. Balance sheet (2 Oct 2026)
- [Fact] Cash $5.1B, long-term investments $2.3B, no debt, equity $18.1B; ~$9.6B spent on buybacks (treasury stock); 1,152m shares out (Webull).

## 6. Now
- [Fact] Close $91.85 on 2026-12-21 (trading ~$85 on 2026-12-22); 52-week range $28.33-$294.30; P/E ~6x TTM.

## 7. Management
- [Inference] CEO David Goeckeler. TODO: proxy, Kioxia JV terms.

## 8. Valuation (tools/valuation.py → valuation.md)
- Normal owner earnings $4.0B [Inference]: average of loss years (FY2023-25) and boom (FY2026, TTM) gives roughly $3-4 a share; ~$4B on 1.23B diluted shares.
- Growth 8% then 5%, exit 10x (commodity), MOS 40%.
- Intrinsic $67.63; buy price **$34.75**; expected return at $91.85: -5.9% a year (higher if prices stay high longer).

## 9. Risks
Flash prices fall as new supply arrives; Samsung/SK Hynix capacity; Japan fab risk; customer concentration.

## 10. Peers
MU Watch $156, WDC Watch $63.36, STX Watch $100.75.
