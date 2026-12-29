# Oracle Corporation (ORCL) — research

> **Current buy price: $57.56** (2026-12-29: fair value $95.93 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-22 · Industry: software (tailwind) · Outcome: **Watch, buy price $43.50** (price $120.98, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/NMB1VEzF4jREfEwwzwZzee

## 1. The answer
Oracle's old database and apps business is a strong, sticky cash machine, but the company is now borrowing heavily to build AI data centres for a few very large customers. At $120.98 it costs about 28.0x owner earnings and the expected return is about 3.5% a year. Buy price $43.50 (high risk, 40% margin of safety).

## 2. Business
- [Fact] Database, middleware and business apps (licences, support, cloud apps) plus Oracle Cloud Infrastructure (OCI), which rents computing power, now mostly for AI training (Webull segment data not available; 10-K FY2026).
- [Inference] The database/apps side has very high switching costs. The AI cloud side is capital-heavy, competes with Amazon, Microsoft and Google, and depends on a few customers' ability to pay.

## 3. Numbers (USD millions; fiscal years end 31 May)
| FY | Revenue | Net income | Net margin | EPS | Capex | Operating cash |
|---|---|---|---|---|---|---|
| 2021 | 40,477 | 13,746 | 34.0% | $4.55 | 2,135 | 15,887 |
| 2022 | 42,432 | 6,717 | 15.8% | $2.41 | 4,511 | 9,539 |
| 2023 | 49,959 | 8,503 | 17.0% | $3.07 | 8,695 | 17,165 |
| 2024 | 52,971 | 10,467 | 19.8% | $3.71 | 6,866 | 18,673 |
| 2025 | 57,394 | 12,443 | 21.7% | $4.34 | 21,215 | 20,821 |
| 2026 | 67,351 | 17,087 | 25.4% | $5.83 | 55,663 | 31,977 |
Source: Webull (SEC data site blocked); revenue = net income / net margin. FY2021 included a one-time tax gain. TODO: check against 10-K.

## 4. ROE and retained earnings
- ROE is meaningless: debt-funded buybacks pushed equity below zero in FY2022 (Webull book value per share -$2.33).
- Per share: EPS $2.97 (FY2019) to $5.83 (FY2026), +$2.86, on ~$17.3 of earnings kept after dividends (FY2020-26) = **~17 cents per $1: fails** (and much of the gain came from buybacks paid with debt).

## 5. Balance sheet (30 Nov 2026)
- [Fact] Total debt $145.4B incl. leases, cash $34.7B, preferred $5.0B, equity $81.7B; shares out 3,139m (up from ~2.8B in 2024: the company now issues stock) (Webull).
- [Fact] FY2026: operating cash $32.0B, capex $55.7B, so free cash flow about -$23.7B, funded by $40.2B of new debt and $6.2B of stock.

## 6. Now
- [Fact] Q2 FY2027 (to 30 Nov 2026): revenue $22.1B, operating income $7.4B, net income $5.0B, EPS $1.58. Q1: revenue $19.3B, EPS $1.56.
- [Fact] Share price $120.98, 52-week range $92.27-$248.46.

## 7. Management
- [Inference] Founder Larry Ellison controls a large stake; long record of capital return, now reversed into a debt-funded build. TODO: proxy, customer concentration in 10-K.

## 8. Valuation (tools/valuation.py → valuation.md)
- Normal owner earnings $18.0B [Inference]: TTM net income (~$18.1B), with upkeep capex assumed equal to depreciation; growth capex excluded.
- Growth 12% then 6%, exit 15x, discount 10%, MOS 40% (high risk: debt, customer concentration, unproven returns on AI capex).
- Intrinsic $95.93; buy price **$43.50**; expected return at $120.98: 3.5% a year.

## 9. Risks
Returns on $55B+ a year of AI capex are unknown; a few AI customers carry much of the new backlog; debt $145B and rising; owner earnings could be far lower than net income if the new data centres wear out fast.

## 10. Peers
MSFT and GOOGL (deep dives done) run similar AI clouds with net cash; Oracle is the most indebted.
