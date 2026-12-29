# Industry: Software

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Stock-based pay is a real cost** (it is inside GAAP operating income; we never
add it back) and share counts are diluted.

> **Verdict in one paragraph.** Software has the best economics of any industry we have studied (gross margins 70–90%, little
> capital, recurring subscriptions), but **2026 broke the old certainty**. AI agents threaten seat-based pricing and let
> customers build or replace simple tools, and the market sold the group hard ("SaaSpocalypse", Feb 2026; software in a bear
> market by March) [Reference: Motley Fool 2026-03-27, financialcontent 2026-02-16]. Now Adobe trades at ~12× earnings,
> Intuit −59% and Salesforce −40% from their highs [Fact: Webull]. Our rule 2 asks whether we can see 2031 earnings within a
> range: **yes for payroll (ADP, Paychex), mission-critical systems of record, and Microsoft; much less for seat-based
> application software.** We keep the wind **tailwind for infrastructure, security and payroll, neutral-to-headwind for
> seat-based apps**. Ten deep dives, all Watch. **Adobe is the closest to a buy (~15% a year expected at $202, buy price
> $158), then Intuit (~12%, buy $197) and Microsoft (~8%, buy $269).** Many fast growers that still lose money under GAAP
> (Snowflake, CrowdStrike, Cloudflare, Zscaler, Datadog, Atlassian, HubSpot) go to the too hard pile for now.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (53 companies) and
> `data/latest_quarter.py`; prices Webull close 2026-12-17. Many fiscal years end Jan–Jun; labelled by the calendar year they end in.

## 1. Industry economics

### Groups

| Group | Companies | How they charge | AI effect (our view) |
|---|---|---|---|
| Platforms and infrastructure | MSFT, ORCL, NOW, SNOW, DDOG, NET, MDB | Usage and subscriptions; cloud capacity | Tailwind (AI runs on them), but MSFT and ORCL now spend huge capex |
| Payroll and HR | ADP, PAYX, PAYC, PCTY, WDAY | Per employee per month + interest on client funds | Mostly safe: regulated, compliance-heavy, priced per employee not per seat |
| Creative, finance and tax apps | ADBE, INTU, ADSK, DOCU | Seats / subscriptions, TurboTax per return | Most exposed: AI image, document and tax tools lower switching costs |
| CRM and workflow | CRM, HUBS, TEAM, MNDY | Seats | Exposed: agents may replace seats |
| Security | FTNT, PANW, CHKP, CRWD, ZS, OKTA, QLYS | Appliances + subscriptions | Tailwind (more attacks, AI attacks) |
| Vertical / mission-critical | VEEV, TYL, MANH, ROP, SSNC, GWRE, PTC, CDNS, SNPS, BSY, ACIW | Long contracts, deep in customers' operations | Mostly safe: data and workflows are the moat |

### What makes a software moat, and what AI changes

- **Switching costs and data** (payroll records, chip-design flows, government systems, drug-trial data) are the strongest
  moats; customers rarely leave. [Inference]
- **Seats** are the weak point: if one AI agent does the work of five users, revenue per customer falls. Intuit's CEO said
  pricing was driving TurboTax customers away (2026) [Reference: Stocktwits/earnings coverage]; Adobe's growth slowed while
  generative-image rivals multiplied [Reference; see project files companies/ADBE/].
- **Stock-based pay** is 8–25% of sales at most of the group (MSFT 4%, ADP 1%, PAYX 1% are the exceptions) [Fact: SEC]. GAAP
  operating margins, not "adjusted" ones, are what we use.
- **Retained earnings test:** most software retains little (buybacks) or loses money; MSFT passes (25–28c), ADP 27c, PAYX
  41–45c, PAYC 20c, PCTY 24c, NOW 36c, PTC 33c, CRM 33c (per share 10y). ADBE 16c and CDNS 13c fail on the per-share test
  because they bought stock at 40–60× earnings. [Fact: SEC data, peer table]

## 2. Key metrics

Revenue growth, GAAP operating margin, SBC / revenue, share count trend (dilution), ROIC, FCF / net income (much higher than 1
when SBC is large: FCF overstates owner earnings), net revenue retention and remaining performance obligations (TODO per
company).

## 3. Peer table

USD millions unless noted; SEC EDGAR 10-K data pulled 2026-12-18 (`data/peer_metrics_2026-12-18.csv`). ROE on start-of-year
equity. "—" = not meaningful (negative equity or losses). Market cap = Webull close 2026-12-17 × latest diluted shares.

| Ticker | Mkt cap $B | Revenue FY | Revenue growth 5y/yr | Gross margin 5y | Op margin 5y | Op margin last FY | ROIC 5y | ROE 5y (start eq.) | $ per $1 retained, company 5y | $ per $1 retained, per share 10y | SBC / revenue | Share count 5y | FCF / NI 5y | P/E last FY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSFT | 3273 | 331,839 | 15% | 69% | 45% | 47% | 60% | 43% | 0.28 | 0.25 | 4% | -2% | 0.7 | 24 |
| PLTR | 500 | 4,475 | 33% | 81% | 10% | 32% | -116% | 1% | 1.18 | — | 15% | 33% | 3.2 | 309 |
| PANW | 356 | 11,480 | 22% | 72% | 7% | 6% | 38% | 68% | 0.55 | 0.18 | 15% | 14% | 3.6 | 1165 |
| ORCL | 350 | 67,357 | 11% | 0% | 29% | 31% | 18% | 239% | 0.18 | 0.18 | 7% | -4% | 0.0 | 21 |
| CRM | 152 | 41,525 | 14% | 76% | 13% | 20% | 6% | 7% | — | 0.33 | 8% | 3% | 2.5 | 20 |
| FTNT | 137 | 6,800 | 21% | 78% | 26% | 31% | -115% | -96% | — | 0.26 | 4% | -9% | 1.4 | 74 |
| NET | 128 | 2,168 | 38% | 76% | -13% | -10% | 22% | -21% | — | — | 21% | 16% | -0.7 | — |
| ADP | 124 | 21,947 | 8% | 45% | 27% | 28% | 79% | 85% | — | 0.27 | 1% | -6% | 1.2 | 28 |
| SNOW | 96 | 4,684 | 51% | 66% | -38% | -31% | -37% | -23% | — | — | 34% | 12% | -0.7 | — |
| SNPS | 91 | 9,774 | 18% | 76% | 17% | 11% | 18% | 19% | 0.01 | 0.04 | 10% | 22% | 1.3 | 115 |
| CDNS | 88 | 5,297 | 15% | 0% | 29% | 28% | 50% | 30% | 0.33 | 0.13 | 9% | -2% | 1.3 | 79 |
| ADBE | 86 | 23,769 | 13% | 88% | 35% | 37% | 46% | 38% | — | 0.17 | 8% | -12% | 1.4 | 12 |
| NOW | 83 | 13,278 | 24% | 78% | 10% | 14% | 27% | 18% | 0.68 | 0.36 | 15% | 2% | 2.7 | 47 |
| INTU | 76 | 21,448 | 17% | 0% | 24% | 27% | 18% | 19% | — | 0.22 | 10% | 1% | 1.8 | 17 |
| DDOG | 73 | 3,427 | 42% | 80% | -1% | -1% | 2% | 2% | 0.40 | — | 22% | 21% | 11.6 | 649 |
| CRWD | 60 | 4,812 | 41% | 75% | -5% | -6% | 40% | -9% | — | — | 23% | 15% | -8.8 | — |
| ROP | 48 | 7,902 | 14% | 70% | 28% | 28% | 6% | 15% | 0.07 | 0.06 | 2% | 2% | 1.0 | 31 |
| ADSK | 47 | 7,206 | 14% | 91% | 20% | 22% | 52% | 66% | — | 0.31 | 11% | -3% | 2.0 | 42 |
| VEEV | 44 | 3,195 | 17% | 73% | 24% | 29% | 76% | 16% | 0.16 | 0.20 | 15% | 4% | 1.6 | 49 |
| WDAY | 44 | 9,552 | 17% | 0% | 3% | 8% | 4% | 6% | — | — | 17% | 13% | 4.3 | 63 |
| ZS | 43 | 3,353 | 38% | 77% | -9% | -4% | 76% | -25% | — | — | 25% | 18% | -3.9 | — |
| PAYX | 39 | 6,512 | 10% | 72% | 40% | 39% | 51% | 46% | — | 0.41 | 1% | -1% | 1.1 | 22 |
| OKTA | 38 | 2,919 | 28% | 74% | -18% | 5% | 0% | -28% | — | — | 19% | 41% | -1.3 | 162 |
| TTWO | 38 | 6,656 | 15% | 50% | -33% | -2% | -16% | -30% | — | — | 5% | 59% | 0.0 | — |
| TEAM | 34 | 6,572 | 26% | 83% | -2% | 0% | 49% | -78% | — | — | 24% | 4% | -3.6 | — |
| TWLO | 28 | 5,067 | 24% | 49% | -14% | 3% | -7% | -7% | — | — | 12% | 9% | -0.5 | 844 |
| PTC | 23 | 2,733 | 9% | 82% | 29% | 33% | 13% | 18% | 0.72 | 0.33 | 9% | -2% | 1.3 | 22 |
| SSNC | 20 | 6,272 | 6% | 48% | 23% | 23% | 8% | 12% | 0.35 | 0.20 | 4% | -5% | 1.8 | 25 |
| GEN | 19 | 5,000 | 14% | 81% | 37% | 42% | 26% | -225% | 0.73 | — | 5% | 3% | 1.5 | 20 |
| CHKP | 18 | 2,725 | 6% | 0% | 36% | 30% | 2139% | 29% | — | 0.09 | — | -23% | 1.3 | 17 |
| TYL | 18 | 2,332 | 16% | 44% | 13% | 15% | 7% | 8% | 0.12 | 0.12 | 6% | 6% | 2.1 | 56 |
| DOCU | 16 | 3,220 | 17% | 79% | 3% | 9% | 16% | 13% | — | — | 19% | 13% | 2.9 | 53 |
| DT | 15 | 2,018 | 23% | 81% | 10% | 12% | 9% | 11% | 0.20 | — | 15% | 6% | 2.0 | 93 |
| MANH | 14 | 1,081 | 13% | 55% | 23% | 26% | 3088% | 66% | — | 0.10 | 10% | -5% | 1.5 | 65 |
| PAYC | 13 | 2,052 | 20% | 83% | 28% | 28% | 43% | 32% | 0.44 | 0.20 | 6% | -4% | 0.8 | 30 |
| BSY | 13 | 1,502 | 13% | 80% | 20% | 24% | 11% | 36% | 0.25 | — | 5% | 11% | 1.7 | 45 |
| GWRE | 11 | 1,475 | 15% | 58% | -4% | 10% | -5% | -1% | — | — | 12% | 2% | -9.5 | 81 |
| DBX | 10 | 2,521 | 6% | 81% | 18% | 27% | -104% | -115% | — | — | 12% | -34% | 1.8 | 19 |
| PCTY | 10 | 1,771 | 23% | 69% | 18% | 22% | 31% | 22% | 0.84 | 0.24 | 8% | -3% | 1.8 | 35 |
| HUBS | 9 | 3,131 | 29% | 84% | -4% | 0% | 33% | -7% | — | — | 17% | 19% | -6.8 | 189 |
| QLYS | 8 | 669 | 13% | 81% | 29% | 33% | -23% | 37% | — | 0.19 | 12% | -11% | 1.6 | 42 |
| ESTC | 8 | 1,739 | 23% | 74% | -10% | -2% | -98% | -12% | — | — | — | 23% | -6.4 | 22 |
| CVLT | 8 | 1,184 | 10% | 82% | 5% | 6% | -176% | 27% | — | 0.32 | 10% | -4% | 3.1 | 109 |
| APPF | 7 | 951 | 25% | 7% | 6% | 16% | 6% | 15% | -0.12 | 0.32 | 7% | 2% | 1.9 | 52 |
| OTEX | 5 | 5,246 | 9% | 72% | 17% | 21% | 7% | 10% | — | 0.18 | 2% | -9% | 1.8 | 8 |
| PEGA | 5 | 1,746 | 11% | 74% | 4% | 15% | -113% | 10% | — | 866.90 | 9% | 11% | 6.9 | 13 |
| ACIW | 5 | 1,760 | 6% | 51% | 17% | 19% | 9% | 13% | 0.93 | 0.14 | 4% | -11% | 1.4 | 20 |
| ALRM | 4 | 1,011 | 10% | 63% | 10% | 13% | -255% | 14% | 0.22 | 0.21 | 3% | 16% | 1.3 | 26 |
| SPSC | 3 | 752 | 19% | 67% | 15% | 16% | 19% | 11% | 0.31 | 0.19 | 7% | 5% | 1.7 | 31 |
| BLKB | 2 | 1,128 | 4% | 55% | -1% | 17% | 1% | 10% | — | — | 8% | -0% | -5.1 | 20 |
| PRGS | 2 | 978 | 17% | 83% | 18% | 16% | 11% | 19% | — | 0.29 | 7% | -3% | 2.5 | 22 |
| CCSI | 1 | 350 | 1% | 82% | 44% | 43% | 24% | -40% | -0.18 | — | 5% | -2% | 1.2 | 8 |
| NTNX | 0 | 2,854 | 15% | 85% | -2% | 10% | 2% | -67% | 1.93 | — | 13% | 42% | 1.1 | 9 |

Not in the table: EA (taken private 2025-26, no longer in the SEC ticker list), FICO (studied in `financial_data_exchanges`).

## 4. Who passes

| Group | Names | Why |
|---|---|---|
| **Deep dives done (Watch)** | Big: MSFT, ADBE, INTU, CRM, ADP. Mid/small: PAYX, VEEV, CHKP, PAYC, PCTY | GAAP-profitable for years, ROIC 13–79%, honest records; prices down 20–60% in 2026 for several |
| **Watch, not now** | ORCL (debt and AI capex), CDNS, SNPS (Ansys debt), ROP, PTC, TYL, MANH, FTNT, QLYS, SSNC, BSY, GEN, WDAY, NOW, ADSK, OTEX, CCSI, NTNX (2026 profit includes a tax benefit) | Good businesses, but too dear on GAAP earnings (CDNS 64×, MANH 66×, FTNT 62×), retained tests weak, or heavy debt |
| **Too hard** | SNOW, CRWD, NET, ZS, DDOG, TEAM, HUBS, OKTA, TWLO, ESTC, PLTR, PANW, DOCU, PEGA, CVLT, DBX, BLKB, PRGS, APPF, TTWO | GAAP losses or tiny profits after stock pay (SBC 15–34% of sales), or rule 2: we cannot see their 2031 earnings; PLTR at ~140× earnings; DBX, BLKB negative equity and shrinking; PRGS fell 18% on 2026-12-18 |

## 5. Deep-dive results (2026-12-18)

| Ticker | Price | Normal OE ($m) | EV/OE | Intrinsic | 20%-a-year price | **Buy price** | Expected return now |
|---|---|---|---|---|---|---|---|
| MSFT | $439.20 | 130000 | 25.0x | $387.70 | $269.20 | **$269.20** | 8.1% |
| ADBE (full dive 2026-12-25) | $209.30 | 7638 | 10.7x | $254.72 | $159.20 | **$152.83** | 12.5% |
| INTU | $274.02 | 5200 | 14.7x | $329.00 | $198.59 | **$197.40** | 12.1% |
| CRM | $159.24 | 8000 | 20.3x | $131.79 | $59.95 | **$59.95** | 3.3% |
| ADP | $306.51 | 4700 | 26.7x | $199.01 | $143.99 | **$143.99** | 2.2% |
| PAYX | $107.84 | 2100 | 20.3x | $85.67 | $58.77 | **$58.77** | 6.6% |
| VEEV | $265.42 | 785 | 49.0x | $133.63 | $102.88 | **$93.54** | -7.2% |
| CHKP | $166.93 | 730 | 19.4x | $147.28 | $109.47 | **$103.10** | 5.4% |
| PAYC | $238.79 | 455 | 28.3x | $167.55 | $109.30 | **$109.30** | 0.8% |
| PCTY | $174.13 | 290 | 32.5x | $112.24 | $69.66 | **$69.66** | -1.6% |

ADBE, INTU and CRM get 40% margin of safety (AI disruption = high risk); ADP 25% (low risk); the rest 30%.

## 6. Method notes and guesses

- Assumptions in `data/assumptions.yaml`; `data/make_valuations.py` writes each `valuation.yaml`.
- Microsoft's AI capex (TTM $136B vs $38B D&A) is treated as growth spending; if a large share is needed just to keep its
  position, owner earnings and the buy price fall a lot. This is the single biggest judgement in this study.
- Salesforce's long-term debt rose from $14.4B to $39.3B in 2026 [Fact: 10-Q tags]; we assume a debt-funded buyback
  (diluted shares ~800m vs 956m in FY2025) [Inference: TODO confirm in the 10-Q].
