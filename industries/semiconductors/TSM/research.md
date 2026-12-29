# TSM — Taiwan Semiconductor Manufacturing Co., Ltd.

> **Current buy price: $229.26** (2026-12-29: fair value $382.10 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | semiconductors |
| Exchange | NYSE (ADR; 1 ADR = 5 ordinary shares listed in Taiwan as 2330) |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/ADR) | $382 |
| Old buy price, before 2026-12-29 (USD/ADR) | **$206** (price $357.07, Webull close 2026-12-17) |
| Risk / margin of safety | High / 40% (Taiwan) |
| ROE on start-of-year equity (5y avg) | 36.3% (FY2021–25: 32.3%, 46.9%, 28.5%, 33.9%, 40.1%); 2026 on track for ~53% (peak) |
| $ earned per $1 retained (5y) | 45 cents (repo window FY2020→FY2025, ends at a peak); 32 cents over FY2016→FY2025. Passes the 20c hurdle |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18). Lean pass; TODOs at the end. **Numbers:** data.sec.gov was blocked from this session, so
> yearly figures are Webull's annual statements in NT$ (TSMC reports in Taiwan dollars under IFRS and files a 20-F and 6-Ks, not a
> 10-K). Q3 2026 revenue, margins and EPS were checked against TSMC's 6-K earnings release on sec.gov and match. Dollar figures
> use one constant rate, NT$31.8 per US$ (TSMC's own Q4 2026 guidance rate).

## 0. Thesis summary

- **How it makes money:** makes chips designed by others (NVIDIA, Apple, AMD, Broadcom, Qualcomm…) and is paid per wafer.
  Leading-edge nodes (2/3/5/7 nm) were 79% of wafer revenue in Q3 2026. [Fact: 6-K Q3 2026]
- **Why it is great:** the only foundry that has kept both the newest technology and enough customers to fill its fabs.
  Net margin never below 32% in 10 years, ROE on start equity 21–47%, worst EPS fall 18% (2023). [Fact: Webull]
- **Management:** Chairman and CEO C.C. Wei. Conservative balance sheet (net cash ~NT$3.0T), dividend raised every year
  since 2021 (NT$11 → NT$22 a share in 2025), almost no buybacks or share issuance. [Fact: Webull]
- **Biggest risks:** Taiwan (a blockade or war would stop the business and the ADR could lose most of its value; not
  predictable), 2026 is a cyclical and AI-spending peak (net margin 51% vs 40% average), overseas fabs dilute margin 3–4 points,
  US Section 232 chip tariffs still pending. [Fact/Reference/Inference]
- **Valuation:** normal owner earnings ~US$61B vs EV ~US$1.78T (29×, 3.4% yield). Intrinsic ~$382 per ADR, buy price **$206**.
  Expected return at $357 is about 6% a year. **Watch.**

## 1. How the business makes money

### 1.1 Products, customers, channels
Contract chip manufacturing (foundry) plus advanced packaging (CoWoS) that joins AI chips with memory. Customers are chip
designers and device makers; the largest are NVIDIA and Apple [Reference: industry reporting; 20-F names customers by share —
TODO]. Fabs mainly in Taiwan (Hsinchu, Taichung, Tainan, Kaohsiung); overseas in Arizona (second fab volume production
expected Q3 2027), Japan (Kumamoto; second fab 3 nm in 2028), China (Nanjing, Shanghai) and Germany (Dresden). [Reference:
Xenospectrum on the Q3 2026 call]

### 1.2 Revenue and profit (NT$ billions, Webull)

| Year | Revenue | Net income | Net margin | ROE (start equity) | FCF / NI |
|---|---|---|---|---|---|
| 2016 | 948 | 334 | 35.3% | — | 62% |
| 2019 | 1,070 | 345 | 32.3% | 20.6% | 42% |
| 2021 | 1,587 | 597 | 37.6% | 32.3% | 44% |
| 2022 | 2,264 | 1,017 | 44.9% | 46.9% | 51% |
| 2023 | 2,162 | 838 | 38.8% | 28.5% | 34% |
| 2024 | 2,894 | 1,173 | 40.5% | 33.9% | 73% |
| 2025 | 3,809 | 1,718 | 45.1% | 40.1% | 58% |
| 9M 2026 | 3,899 | 2,042 | 52.4% | — | — |

Q3 2026: revenue NT$1,494B (US$46.7B, +50.9% in NT$), gross margin 66.4%, operating 58.7%, net 51.1%, EPS NT$29.43
= US$4.60 per ADR. Q4 2026 guidance US$52.3–54.3B, gross margin 65–67%. Full-year 2026 growth ~44% in US$. [Fact: 6-K Q3
2026; Reference: Xenospectrum for the full-year figure]

### 1.3 Drivers
Wafers × price per wafer, with the mix moving to newer nodes (3 nm 33%, 5 nm 28%, 2 nm 8% of wafer revenue in Q3 2026) and to
AI. TSMC expects AI accelerator revenue to grow at a mid-to-high-50s % rate a year over 2024–29 and said demand far exceeds
supply. [Fact: 6-K; Reference: call summary]

### 1.4 Capital needs
Very capital-heavy: capex NT$1,283B in 2025 (34% of revenue) and a US$60–64B budget for 2026; the CFO said 2026–28 capex will
"significantly exceed" the past three years. Free cash flow was 56% of net income over 10 years. We treat depreciation as the
maintenance capex; the rest is growth. Risk: at the leading edge, staying in place costs more each node, so part of "growth"
capex is really the cost of keeping the lead. [Fact: Webull; Reference: call; Inference]

## 2. Industry and competitive position

Peers (from `../_industry.md`, Webull): Samsung Foundry and Intel Foundry are the only rivals at the leading edge; Intel lost
money in 2024–25, GlobalFoundries quit the race and lost money in 5 of 8 years. TSMC's 10-year worst EPS fall (18%) is in line
with the big equipment makers (ASML 1%, AMAT 12%, LRCX 13%). [Fact: Webull]

**Moat:** process technology lead + scale + trust (it does not compete with its customers) + an ecosystem of design tools and
IP built for its processes. Customers design a chip for one foundry's process, so switching costs a full redesign.
[Inference]

**Bad years:** 2019 (smartphone slump, EPS −2%), 2023 (inventory correction, EPS −18%). Margins stayed above 32% both times.
[Fact: Webull]

## 3. Management and capital allocation

Dividend per share NT$8 (2018) → NT$22 (2025), paid quarterly; payout ~1/3 of earnings, the rest reinvested at ROE 30%+.
Debt (NT$1.07T, mostly bonds) is small next to cash (NT$4.1T). No meaningful share issuance (25.93B shares for a decade).
[Fact: Webull] TODO: 20-F board, pay, related parties.

## 4. Financials and owner earnings

- ROE on start-of-year equity 21–47% every year 2017–2025; 5-yr average 36.3%. [Fact: Webull; valuation.md]
- Retained earnings test (repo window FY2020→FY2025): 45 cents of extra yearly profit per $1 kept; 32 cents over 2016→2025
  (the 2016→2019 stretch earned almost nothing on what was kept). Passes. [Fact: computed]
- Earnings quality: cash from operations ran 1.1–1.4× net income; profit sharing is paid in cash, so no share-based pay to add
  back. [Fact: Webull]
- Balance sheet (Sep 2026): cash and short-term investments NT$4,095B, debt and leases NT$1,070B. [Fact: Webull]

## 5. Red flags

- None on honesty or accounting found in this lean pass. [Inference]
- **Taiwan:** China's naval presence around Taiwan has become routine and drills in late 2026 renewed blockade fears; the US
  Congress's USCC 2026 report has a chapter on Taiwan. This is a risk to the whole industry that no analysis can price; we
  handle it with a 40% margin of safety and by keeping position size small. [Reference: Modern Diplomacy 2026-11-13; USCC
  2026 report] [Inference]
- **Tariffs:** USTR proposed up to 15–25% on Taiwanese goods (hearings from Jan 25, 2027) but chips are exempt there; chips are
  under separate Section 232 tariffs, the bigger risk. [Reference: TIKR 2026-11-27]
- **China:** the Nanjing fab's US export licence status (VEU) changed; small share of profit. [Reference] TODO check 20-F.

## 6. Valuation

- **Normal earnings, not peak:** 2026 is on track for ~NT$2.89T net income (9M NT$2.04T + Q4 at guidance and ~50% net margin),
  net margin 51% vs a 10-year average near 40%. We assume normal 2026 revenue ~NT$5.1T (about 9% below the run rate) at a 40%
  net margin = NT$2.05T, less ~NT$0.10T after-tax interest on cash (cash is taken out of EV) = **NT$1.95T ≈ US$61.3B** owner
  earnings, ~$11.8 per ADR. [Inference]
- Growth 14% a year for 5 years, 9% for 5, then 4%; discount 10% → **intrinsic ~$382 per ADR**. [Guess]
- 20% a year test: 55% of owner earnings paid out or kept as cash (10-year FCF/NI), exit at 18× in 5 years → **highest price
  $206**. After a 40% margin of safety the intrinsic gives $229. Buy price is the lower: **$206**. [Computed: valuation.md]
- At $357 the expected return is ~6% a year. At $206 the ADR would be ~12× this year's peak EPS (~US$17.5) and ~17× normal.
- Sensitivity: growth 10–18% and exit 12–24× give $130–305 (valuation.md).

## 7. Decision

**Watch, buy price $206 per ADR.** The best business in chips and the centre of the AI build-out, but the price assumes the
2026 peak lasts and gives nothing for Taiwan risk. Review after the Q4 2026 results (mid-January 2027), the 2027 capex guide,
and any Section 232 chip tariff decision. Even at the buy price, keep the position small because of Taiwan. [Inference]

## TODO
- Read the FY2025 20-F: customer concentration, risk factors on Taiwan, Nanjing, board and pay.
- Check FY2016–2025 yearly numbers against the 20-F (Webull used).
- Overseas fab margin dilution by year; long-term gross margin target.
