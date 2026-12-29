# Toll Brothers, Inc. (TOL) — research

> **Current buy price: $110.45** (2026-12-29: fair value $157.79 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

Updated: 2026-12-21 · Industry: homebuilders (neutral) · Outcome: **Watch, buy price $86** (price $128.60, Webull close 2026-12-21)
Claude Doc: https://claude.ai/artifact/7bqPo3fFnLNUwWotbU7unj

## 1. The answer
Good, conservatively run luxury builder with a strong balance sheet. At $128.60 it returns about 10% a year on normal
earnings, short of 20%. Buy price $86 (the 20%-a-year price, after the interest check of 2026-12-23); intrinsic value about $158.

## 2. Business
- [Fact] Luxury homes, average delivered price $1.008M in FY2026; 10,484 deliveries; also apartments and land through joint
  ventures (Q4 FY2026 release, 8-K Ex. 99.1).
- [Fact] FY2026 revenue $10.97B, net income $1.13B, diluted EPS $11.94 (FY2025 $13.49) (Webull, release).
- [Inference] Older, wealthier, often cash buyers make Toll less rate-sensitive than entry-level builders but more tied to the
  stock market. Adjusted gross margin 25.8% is near PulteGroup and well above Lennar.

## 3. Numbers (USD millions; fiscal years end Oct 31)
| FY | Revenue | Net income | Net margin | ROE (start-of-year equity) | Equity end (approx.) |
|---|---|---|---|---|---|
| 2019 | 7,224 | 590 | 8.2% | — | 5,269 |
| 2020 | 7,078 | 447 | 6.3% | 8.5% | 5,063 |
| 2021 | 8,790 | 834 | 9.5% | 16.5% | 5,541 |
| 2022 | 10,276 | 1,287 | 12.5% | 23.2% | 6,465 |
| 2023 | 9,995 | 1,372 | 13.7% | 21.2% | 7,269 |
| 2024 | 10,847 | 1,571 | 14.5% | 21.6% | 8,048 |
| 2025 | 10,967 | 1,347 | 12.3% | 16.7% | 8,708 |
| 2026 | 10,970 | 1,133 | 10.3% | 13.0% | 8,616 |
Source: Webull annual statements (SEC data site blocked); equity approximated as BVPS x diluted shares, FY2026 actual.

## 4. Retained earnings test
- BVPS $35.99 (FY2019) → $95.32 (FY2026): +$59.33. EPS $4.03 → $11.94: +$7.91. **≈13 cents per retained dollar: fails.**
- [Inference] Shares fell from ~146M to ~90M through buybacks; per-share growth came largely from that, not from high returns
  on new money. FY2026 is below mid-cycle, so on normal EPS (~$12.6) it is still ~14.5 cents.

## 5. Balance sheet and land
- [Fact] 31 Oct 2026: cash 1,656, debt 2,855, net debt to capital 10.9% (15.3% a year earlier), equity 8,616,
  JV investments 843, 90.392M shares outstanding.
- [Fact] ~73,900 lots controlled, 41% owned, 59% optioned.

## 6. Now
- [Fact] Q4 FY2026: net income $381M, EPS $4.11; contracts -14.7% units / -16.4% value; backlog $4.81B, 4,097 homes (-12%);
  Q4 impairments and write-offs $48M (FY $110M).
- [Fact] FY2027 guidance: 8,500–9,500 deliveries at $1.000–1.010M, adjusted GM 25.0%, SG&A 11.0%, 525–535 communities.
- [Fact] FY2026 buybacks $708.8M at ~$143.39 (4.9M shares).
- [Inference] Guidance implies roughly $0.9–1.0B of net income in FY2027.

## 7. Management
- [Inference] No red flags found. Conservative since the 2008 bust. TODO: need FY2026 proxy (pay, SBC detail).

## 8. Valuation (tools/valuation.py → valuation.md)
- Normal owner earnings $1,060M [Inference]: ~11% net margin (FY2019–26 average) on ~$10.5B revenue; interest is capitalised. Filing check 2026-12-23: net income includes about $70M a year of pre-tax interest and other income on its $1.7B of cash and about $56M of joint-venture income, while the cash and the joint ventures ($843M) are also added to the value; about $90M after tax taken out, so I now use $1.06B (was $1.15B).
- Growth 3%, terminal 2.5%, discount 10%, exit 11x, MOS 30% (medium risk).
- Intrinsic value $157.79; after MOS $120.26; 20%-a-year price $86.33 → **buy $86**. Expected return at $128.60 about 10%/yr.

## 9. Risks
Luxury demand follows the stock market; margins still falling (27.3% → 25.8% → 25.0% guided); owned land can be written down.

## 10. Peers
PHM $82 (~11.7%/yr), DHI $84 (~9.5%), NVR $3,455 (~11%), LEN $34 (~8%), TOL $86 (~10%), after the 2026-12-23 interest check.
