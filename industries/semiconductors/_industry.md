# Industry: Semiconductors and equipment

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). **Cyclical: value every company on earnings normalised over a full cycle
(rule 8), never on 2026 earnings.** Memory and AI spending are at a record high in 2026.

> **Verdict in one paragraph.** The long-run tailwind is real: more chips go into everything, and AI data centres have made
> the industry more than twice as big in two years (WSTS expects about $1.8 trillion of chip sales in 2026, +127%, and
> $2.6 trillion in 2027 [Reference: WSTS via AnySilicon, 2026-12-01]). But this is **the most cyclical tailwind industry in
> the repo**, and 2026 is a peak year for memory prices and AI building. Chip shares fell hard in November (the SOX index lost
> 17% in one week, its worst since 2001 [Reference: MarketWatch, 2026-11-20]); equipment makers are 50–57% below their highs.
> **The best and steadiest economics are in the "picks and shovels"**: TSMC (the foundry everyone needs) and the four big
> equipment makers ASML, KLA, Lam Research and Applied Materials. None of them lost money in 10 years, their worst year cut
> earnings only 1–18%, and returns on equity were 31–124%. Chip *designers* earn as much at the top but swing far more; memory
> (Micron) is a commodity at a record peak; most second-tier makers lose money in downturns. **Deep dives, big first:** TSM,
> ASML, KLAC, LRCX, AMAT, NVDA, TXN, AVGO; **then small and mid growers:** Nova (NVMI), Monolithic Power (MPWR), Camtek (CAMT),
> Teradyne (TER), Cirrus Logic (CRUS), NVE (NVEC). Many names will end as "Watch" at prices well below today's, and several
> are too hard to predict.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. **Numbers:** SEC EDGAR (data.sec.gov) was blocked from this Duet session on 2026-12-18, so the peer
> tables use the **Webull connector** (annual financial indicators, up to 10 years, pulled 2026-12-18) — treat them as
> [Reference] until each deep dive checks the 10-K / 20-F. Script and inputs: `data/peer_metrics_webull.py`,
> `data/inputs_webull_a.py`, `data/inputs_webull_b.py`, prices `data/prices_2026-12-18.csv` (intraday), output
> `data/peer_metrics_2026-12-18.csv`. Fiscal years labelled by the year they end in (NVDA ends January, so its "FY2026" ended
> January 2026; MU August, AMAT October, LRCX and KLAC June, QCOM September, ADI November).
> **Known data problems:** Webull's older per-share figures are not split-adjusted for NVDA (before FY2019), AVGO (before
> FY2018) and LRCX (before FY2019), so those years are dropped; Webull's KLAC per-share figures look about 10× too small from
> FY2020 (ratios inside FY2020–26 still hold, earlier years dropped, P/E uses Webull's TTM P/E); TSM is per ordinary share in
> Taiwan dollars and ASML looks like euros (ratios hold; P/E from the ADR price). Qorvo is gone: it combined with Skyworks in
> October 2026 [Reference: Yole/Verdict news], so SWKS figures before then are Skyworks alone.

## 1. Industry economics

### The parts of the industry and how each makes money

| Part | Companies in our data | What they sell | How they make money | How cyclical |
|---|---|---|---|---|
| **Chip designers ("fabless")** | NVDA, AVGO, AMD, QCOM, MRVL, ARM, MPWR, CRUS, ALAB, CRDO, LSCC, RMBS, SIMO | Chip designs made for them by a foundry (mostly TSMC); ARM and Rambus license designs | Price per chip set by performance; no factories, so high margins and little capital. Winners take most of each product generation | Medium to high: product cycles, a few big customers (Apple, hyperscalers), export rules |
| **Foundries (contract makers)** | TSM, GFS, TSEM, (INTC foundry) | Manufacturing of other companies' designs | Wafer price × wafers. Huge fixed cost; the leader at the newest process charges the most and fills its fabs first | Leader mild, followers severe (GFS loss in 5 of 8 years) |
| **Equipment makers** | ASML, AMAT, LRCX, KLAC, TER, NVMI, CAMT, ONTO, FORM, KLIC, ACMR, VECO, COHU; parts suppliers MKSI, UCTT, ICHR, AEIS; materials ENTG | Machines that print (lithography), etch, deposit, inspect and test chips, plus spare parts and service for the machines already in fabs | Paid when chipmakers build or upgrade fabs (capex), plus a growing service base on tens of thousands of installed tools | Orders swing with capex, but the big four had **no loss year in 10 years** and a worst earnings fall of 1–16% [Fact: Webull] |
| **Analog and power chips (own fabs)** | TXN, ADI, NXPI, MCHP, ON, STM, POWI, DIOD, NVEC, ALGM, AOSL | Thousands of small chips that manage power, sensors, motors, signals in cars, factories, phones | Low price per chip but tens of thousands of products that last 10–20 years once designed in; own cheap 200/300 mm fabs | Inventory cycles: 2023–25 downturn cut EPS 45–100%, margins stayed positive at the best (TXN never below 25%) |
| **Memory** | MU (also SK hynix, Samsung abroad) | DRAM, high-bandwidth memory (HBM) for AI, NAND flash | Commodity bits; price set by supply and demand | **Extreme:** MU net margin from −38% to +64% in 10 years |
| **Packaging and test services** | AMKR, (ASX abroad) | Packaging and testing chips for others | Labour and capital heavy, thin margins (AMKR 6–8%) | Medium |

[Inference from company descriptions; margins Fact: Webull]

### What decides who wins

- **Scale at the leading edge.** Each new process costs more (a leading-edge fab costs tens of billions); only TSMC has kept
  both technology and enough customers to fill fabs. Intel lost the lead and has lost money in 2024–25; GlobalFoundries quit the
  race and lost money in 5 of 8 years. [Fact: Webull] [Inference]
- **Monopolies and oligopolies in equipment.** ASML is the only maker of EUV lithography; KLA dominates inspection; Lam leads
  etch; Applied leads deposition. Customers cannot easily switch because each process step is qualified on a tool. This is
  why equipment makers keep 18–33% net margins through downturns. [Inference]
- **Design wins that last.** Analog chips stay in a car or factory design for a decade. AI chips are the opposite: each
  generation (every 1–2 years) must be won again, and customers (Google, Amazon, Microsoft, Meta) design their own chips with
  Broadcom and Marvell. [Inference]
- **Software and ecosystem.** NVIDIA's CUDA software keeps developers on its chips; ARM's instruction set is licensed to almost
  every phone. [Inference]
- **Cost position in commodities.** In memory the lowest-cost producer survives the bust; Micron is the third of three.
  [Inference]

### Cycles: what normal earnings look like

- The industry has a boom-bust every 3–5 years (2018–19 memory bust, 2020–22 shortage boom, 2023–25 analog and memory bust,
  2025–26 AI and memory boom). [Inference]
- **2026 is extreme:** WSTS expects memory sales to rise about 345% in 2026, to more than $1 trillion, and memory to be about
  59% of all chip sales in 2027, against 29% in 2025 [Reference: WSTS Dec 2026; 247wallst 2026-12-08]. NAND contract prices
  fell 7.8% in November 2026, the first fall in 23 months [Reference: 247wallst]. Micron's FY2026 (Aug) EPS was $74 against
  $7.59 the year before [Fact: Webull] — that is a peak, not a base.
- Hyperscaler capex is forecast at $733B in 2026 and $935B in 2027: still growing, but the increase shrinks from $323B to
  $202B [Reference: 247wallst, citing analyst estimates]. A slower increase is what usually hurts equipment orders and AI chip
  prices.
- So every valuation here must use an average of good and bad years. The peer table shows P/E on the 5-year average EPS next
  to the current P/E for that reason.

### Tailwinds and risks

- **Tailwinds:** AI data centres (accelerators, networking, memory, power chips); more electronics in cars and factories;
  reshoring of fabs to the US, Japan and Europe (government subsidies) means more equipment; analog recovery: ADI saw book-to-
  bill above 1 in all industrial markets early 2026, with auto softer [Reference: Yahoo Finance, 2026-03-03].
- **China export rules (the biggest risk for equipment):** Applied, Lam and KLA sold about $19B to China in 2025; ASML about
  30% of its sales [Reference: Tom's Hardware 2026-04-22]. The proposed MATCH Act (H.R. 8170, in committee) would ban DUV
  lithography exports to China and presume denial for servicing tools at SMIC, CXMT, YMTC, Hua Hong and Huawei. New limits on
  AI chips to China hit NVIDIA and AMD in November 2026 [Reference: MarketWatch 2026-11-20]. China is also building its own
  tool makers. [Reference]
- **Taiwan:** most leading-edge chips are made by TSMC in Taiwan; a blockade or war would be a disaster for the whole
  industry. Not predictable; it limits how much of the portfolio should sit here. [Inference]
- **AI spending slowdown:** if the hyperscalers' spending stops rising, NVIDIA, Broadcom, Marvell, Astera, Credo and the memory
  makers fall first. [Inference]
- **Company-specific issues seen in 2026 news:** a short-seller report on AMD (whether its chips reached Chinese servers; AMD
  calls it inaccurate) and NVIDIA's search for a successor to its CEO [Reference: MarketWatch 2026-11-20]. Deep dives check.

### Wind call

**Tailwind confirmed for the long run, at a cyclical peak now.** Demand grows faster than the economy for decades, but
2026–27 earnings are well above normal in memory and AI. Buy only the businesses that stay profitable in a bust, at prices
based on normal earnings. The November sell-off makes the work worth doing now. [Inference]

## 2. Key metrics to compare companies in this industry

- Gross and net margin through the whole cycle, **worst year** and number of loss years
- Worst fall in EPS from a previous peak (how deep the bust goes)
- ROE on start-of-year equity and $ earned per $1 retained (buybacks distort both at KLAC, QCOM, TXN)
- Share of revenue from service / installed base (equipment), from the top 1–2 customers (CRUS–Apple, AVGO/MRVL–hyperscalers)
- Share of revenue from China, and exposure to export rules
- Capex / revenue (TXN's fab build), inventory days (analog), R&D / revenue
- Stock-based pay / revenue (high at designers; it is a real cost, rule 10)

## 3. Peer tables

Data: Webull annual financial indicators, pulled 2026-12-18 [Reference until checked in the 10-K]. ROE = diluted EPS ÷ book
value per share at the start of the year. **Retained proxy** = rise in EPS ÷ rise in book value per share over the window
(EPS gained per $1 of book added). It is **not** the repo's standard retained test (that needs dividends per share) and is
distorted by buybacks and stock-paid acquisitions; n/m = book value fell or the ratio is meaningless. "Worst EPS fall" = the
largest drop in EPS from an earlier peak inside the window. P/E TTM is Webull's; "P/E on 5y avg EPS" = price ÷ average EPS
of the last 5 fiscal years (blank where per-share data are in another currency or unreliable). Prices intraday 2026-12-18.

### 3a. Foundry and equipment leaders (the picks and shovels)

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TSM | 2025 (10) | 36% / 31% | 21% | 0.34 / 0.34 | 41% / 38% | 32% | 0 | -18% | 0.31 | 1,814 | 22.7 | n/m | -28% |
| ASML | 2025 (10) | 60% / 44% | 21% | 0.56 / 0.57 | 29% / 26% | 22% | 0 | -1% | 0.61 | 532 | 33.6 | n/m | -30% |
| AMAT | 2026 (10) | 48% / 46% | 34% | 0.32 / 0.39 | 26% / 24% | 18% | 0 | -12% | 0.42 | 249 | 24.8 | 34.5 | -57% |
| LRCX | 2026 (8) | 67% / 65% | 47% | 0.54 / 0.65 | 28% / 26% | 22% | 0 | -13% | 0.47 | 239 | 28.4 | 49.2 | -56% |
| KLAC | 2026 (7) | 132% / 124% | 78% | 0.88 / 0.92 | 33% / 31% | 21% | 0 | -16% | 0.65 | 192 | 37.0 | n/m | -52% |

### 3b. Chip designers

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NVDA | 2026 (8) | 105% / 84% | 16% | 0.82 / 0.78 | 42% / 38% | 16% | 0 | -55% | 0.24 | 3,256 | 14.6 | 70.7 | -44% |
| AVGO | 2026 (9) | 43% / 32% | 10% | 0.45 / 0.38 | 33% / 30% | 11% | 0 | -78% | 0.45 | 1,838 | 41.4 | 90.6 | -22% |
| AMD | 2025 (10) | 16% / 26% | -8% | 0.02 / 0.09 | 10% / 7% | -12% | 2 | -80% | 0.18 | 814 | 107.8 | 326.7 | -25% |
| QCOM | 2026 (10) | 60% / 120% | -16% | 0.25 / 1.48 | 24% / 18% | -22% | 1 | to a loss | 0.50 | 176 | 13.0 | 18.5 | -36% |
| MRVL | 2026 (10) | 0% / 3% | -6% | 0.79 / 0.34 | -2% / 5% | -17% | 6 | to a loss | 0.36 | 151 | 108.6 | n/m | -48% |
| ARM | 2026 (6) | 12% / 12% | 7% | n/m / n/m | 18% / 18% | 10% | 0 | -45% | 0.23 | 200 | 214.5 | 319.5 | -59% |

### 3c. Analog, power and microcontrollers

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TXN | 2025 (10) | 50% / 50% | 28% | -0.07 / 0.27 | 36% / 34% | 25% | 0 | -45% | 0.53 | 262 | 37.2 | 40.5 | -13% |
| ADI | 2026 (10) | 8% / 10% | 5% | n/m / 0.19 | 24% / 22% | 15% | 0 | -50% | 0.34 | 172 | 34.9 | 59.7 | -20% |
| NXPI | 2025 (10) | 30% / 21% | 0% | 0.98 / 1.03 | 19% / 15% | 1% | 0 | -97% | 0.61 | 68 | 21.1 | 29.4 | -20% |
| MCHP | 2026 (10) | 18% / 14% | -0% | -0.20 / -0.03 | 15% / 11% | -0% | 1 | to a loss | 0.55 | 34 | 47.0 | 31.1 | -40% |
| ON | 2025 (10) | 24% / 22% | 1% | -0.03 / -0.01 | 18% / 13% | 2% | 0 | -94% | 0.39 | 27 | 40.2 | 22.5 | -49% |
| STM | 2025 (10) | 21% / 20% | 1% | -0.10 / -0.00 | 16% / 12% | 1% | 0 | -96% | 0.27 | 41 | 82.4 | 18.2 | -43% |

### 3d. Memory and the weaker manufacturers

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MU | 2026 (10) | 36% / 32% | -12% | 0.83 / 0.66 | 16% / 21% | -38% | 1 | to a loss | 0.29 | 992 | 10.4 | 45.5 | -38% |
| INTC | 2025 (10) | 3% / 13% | -18% | -1.70 / -0.25 | 1% / 12% | -35% | 2 | to a loss | 0.40 | 299 | loss | 101.8 | -60% |
| GFS | 2025 (8) | 6% / 2% | -15% | 0.51 / n/m | 7% / -7% | -44% | 5 | to a loss | 0.30 | 22 | 113.6 | 38.7 | -57% |

### 3e. Small and mid caps with steady records (Murphy's hunting ground)

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MPWR | 2025 (10) | 36% / 27% | 14% | 0.18 / 0.19 | 32% / 24% | 14% | 0 | -60% | 0.16 | 73 | 82.2 | 109.7 | -12% |
| NVMI | 2025 (10) | 24% / 22% | 12% | 0.22 / 0.21 | 26% / 21% | 6% | 0 | -35% | 0.44 | 10 | 37.4 | 63.6 | -48% |
| CAMT | 2025 (10) | 20% / 20% | 8% | 0.06 / 0.08 | 22% / 18% | 6% | 0 | -58% | 0.51 | 4.3 | 35.4 | 57.4 | -57% |
| ONTO | 2025 (10) | 10% / 10% | 0% | 0.13 / 0.03 | 18% / 14% | 1% | 0 | -97% | 0.11 | 9.1 | 61.1 | 55.9 | -52% |
| TER | 2025 (10) | 25% / 27% | 14% | -0.18 / 0.42 | 21% / 18% | -2% | 1 | -51% | 0.33 | 38 | 27.9 | 63.1 | -50% |
| NVEC | 2026 (10) | 26% / 21% | 15% | n/m / n/m | 57% / 55% | 46% | 0 | -34% | 0.04 | 0.4 | 22.4 | 23.7 | -37% |
| CRUS | 2026 (10) | 18% / 16% | 8% | 0.23 / 0.16 | 16% / 14% | 8% | 0 | -63% | 0.14 | 5.4 | 13.7 | 19.9 | -40% |
| PLAB | 2026 (10) | 13% / 10% | 4% | 0.13 / 0.16 | 15% / 10% | 3% | 0 | -23% | 0.13 | 1.2 | 9.3 | 9.4 | -65% |
| POWI | 2025 (10) | 11% / 13% | 3% | n/m / -0.12 | 15% / 17% | 5% | 0 | -88% | 0.13 | 2.5 | 56.3 | 29.8 | -50% |
| SIMO | 2025 (10) | 20% / 18% | 7% | 0.16 / 0.04 | 15% / 16% | 8% | 0 | -72% | 0.32 | 5.4 | 17.1 | 42.3 | -55% |
| AEIS | 2025 (10) | 14% / 18% | 5% | 0.02 / 0.03 | 8% / 12% | 4% | 0 | -73% | 0.47 | 9.4 | 33.3 | 66.2 | -42% |
| ENTG | 2025 (10) | 12% / 16% | 6% | -0.04 / 0.04 | 9% / 11% | 5% | 0 | -60% | 0.53 | 24 | 60.4 | 84.8 | -17% |
| TSEM | 2025 (10) | 14% / 15% | 6% | 0.10 / -0.00 | 18% / 15% | 6% | 0 | -73% | 0.13 | 16 | 46.6 | 59.4 | -55% |
| AMKR | 2025 (10) | 16% / 14% | 7% | 0.01 / 0.06 | 8% / 6% | 3% | 0 | -54% | 0.45 | 8.0 | 13.0 | 16.0 | -66% |

### 3f. Small and mid caps with losses, short records or heavy cycles

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RMBS | 2025 (10) | 16% / 4% | -28% | 0.55 / 0.27 | 28% / 1% | -68% | 5 | to a loss | 0.11 | 10 | 39.1 | 69.7 | -46% |
| LSCC | 2025 (10) | 26% / 13% | -26% | -0.13 / 0.16 | 19% / 8% | -18% | 3 | -99% | 0.19 | 26 | 582.2 | 216.1 | -0% |
| ALAB | 2025 (4) | -19% / -19% | -62% | 0.23 / 0.23 | -23% / -23% | -73% | 3 | 0% | 0.11 | 41 | 92.3 | n/m | -53% |
| CRDO | 2026 (7) | 7% / 1% | -31% | 0.27 / 0.24 | 1% / -6% | -47% | 4 | 0% | 0.10 | 19 | 31.7 | 222.8 | -68% |
| FORM | 2025 (10) | 8% / 10% | 6% | -0.08 / 0.10 | 9% / 9% | -2% | 1 | -63% | 0.15 | 6.3 | 37.2 | 93.4 | -49% |
| KLIC | 2026 (10) | 12% / 14% | -6% | -2.17 / 0.29 | 8% / 10% | -10% | 1 | to a loss | 0.32 | 3.2 | 17.7 | 29.5 | -55% |
| DIOD | 2025 (10) | 12% / 11% | -0% | -0.03 / 0.04 | 10% / 8% | -0% | 1 | to a loss | 0.21 | 3.9 | 34.5 | 22.1 | -32% |
| SLAB | 2025 (10) | 32% / 20% | -16% | -0.39 / -0.26 | 52% / 29% | -33% | 3 | to a loss | 0.14 | 7.5 | loss | 26.2 | -0% |
| ALGM | 2026 (8) | 10% / 9% | -7% | -0.09 / -0.26 | 8% / 7% | -10% | 2 | to a loss | 0.33 | 6.3 | 206.0 | 88.7 | -53% |
| MTSI | 2026 (10) | 26% / 5% | -57% | 0.25 / 0.70 | 22% / -2% | -77% | 5 | to a loss | 0.27 | 20 | 61.4 | 109.6 | -37% |
| SWKS | 2026 (10) | 12% / 18% | 3% | -1.25 / -0.27 | 15% / 20% | 4% | 0 | -87% | 0.39 | 19 | 69.1 | 18.0 | -16% |
| MKSI | 2025 (10) | 3% / 10% | -41% | n/m / 0.14 | -2% / 6% | -51% | 1 | to a loss | 0.69 | 14 | 25.1 | n/m | -53% |
| ACMR | 2025 (10) | 12% / 13% | -2% | 0.06 / 0.06 | 12% / 10% | -1% | 1 | to a loss | 0.33 | 2.8 | 24.6 | 37.5 | -68% |
| SMTC | 2026 (10) | -31% / -12% | -144% | n/m / n/m | -24% / -8% | -126% | 3 | to a loss | 0.61 | 12 | 45.9 | n/m | -39% |
| VECO | 2025 (10) | 9% / -4% | -50% | 0.12 / n/m | 8% / -10% | -75% | 6 | to a loss | 0.33 | 2.4 | 100.8 | 47.0 | -54% |
| COHU | 2025 (10) | 5% / 2% | -13% | -0.27 / -0.21 | 0% / -1% | -17% | 5 | to a loss | 0.37 | 2.0 | loss | 72.8 | -43% |
| UCTT | 2025 (10) | 1% / 7% | -21% | -2.55 / -0.47 | -0% / 2% | -9% | 3 | to a loss | 0.55 | 1.9 | 70.7 | n/m | -72% |
| ICHR | 2025 (10) | 3% / 11% | -8% | -0.65 / -0.12 | -0% / 2% | -6% | 3 | to a loss | 0.30 | 1.2 | 778.6 | 122.4 | -72% |
| AOSL | 2026 (10) | 20% / 13% | -11% | -0.29 / -0.13 | 8% / 5% | -14% | 4 | to a loss | 0.17 | 0.8 | loss | 11.6 | -52% |
| SITM | 2025 (9) | -0% / -18% | -85% | -0.03 / -0.07 | -18% / -13% | -56% | 6 | to a loss | 0.11 | 16 | 548.6 | n/m | -42% |

Filed in other folders but part of this study: ASML, NVMI, CAMT, ACMR, COHU, VECO (`industrial_machinery`), AEIS
(`tech_hardware`). Chip design software (SNPS, CDNS) stays with the `software` study. Not in the tables: WOLF (restructured
2025), INDI, NVTS, AMBA, MXL and other money-losing small caps; Qorvo (now part of Skyworks).

## 4. Verdict: who is the best business here and why

### Ranking of business quality (not price)

1. **TSMC (TSM): the centre of the industry.** Net margin never below 32% in 10 years, ROE 31–36%, retained proxy 34 cents per
   $1, worst EPS fall 18%. Makes nearly every advanced chip for NVIDIA, Apple, AMD, Broadcom. Risks: Taiwan, US tariffs, huge
   capex. P/E 23 at −28% from the high. Foreign filer (20-F). [Fact: Webull] [Inference]
2. **ASML: monopoly in EUV lithography.** No loss year, worst net margin 22%, ROE 44–60%, retained proxy 56–57 cents; 2025 EPS
   barely fell in the 2023–24 slowdown. Risks: China ~30% of sales and the MATCH Act; Dutch export rules. P/E 34. Filed in
   `industrial_machinery`. [Fact: Webull] [Reference: Tom's Hardware]
3. **KLA (KLAC): inspection and measurement leader.** Highest returns in the repo (ROE >100% because buybacks shrank equity),
   net margin 21–33%, worst EPS fall 16%. Every new process needs more inspection. −52% from high, P/E 37 (TTM).
4. **Lam Research (LRCX): etch and deposition, most exposed to memory.** ROE 47–67%, worst margin 22%, worst EPS fall 13%,
   retained proxy 54–65 cents. −56% from high, P/E 28 (49 on 5-year average EPS). Memory peak and China are the risks.
5. **Applied Materials (AMAT): broadest tool range.** ROE 34–48%, worst margin 18%, worst EPS fall 12%, retained proxy 32–39
   cents. −57% from high, P/E 25 (35 on 5-year average). Flagged a $600M 2026 revenue hit from China rules [Reference: Yahoo
   Finance].
6. **NVIDIA (NVDA): best economics, hardest to predict.** Net margin 42% (5y), ROE 84–105%, retained proxy 78–82 cents; P/E only
   15 on trailing EPS after a 44% fall, but 71 on the 5-year average — EPS rose almost thirty-fold from FY2023 to FY2026. The question for
   the deep dive is what NVIDIA earns in a normal year 5–10 years out (custom chips, China, AI spending). May end "too hard".
7. **Texas Instruments (TXN): best analog business.** Net margin never below 25% in 10 years, ROE 28–50%, dividend 2.1%. EPS
   fell 45% in the 2023–25 downturn while it built new 300 mm fabs, so the 5-year retained proxy is negative — the deep dive must
   judge whether the fab build earns 20 cents per $1. P/E 37 near the cycle bottom; −13% from high.
8. **Broadcom (AVGO): custom AI chips, networking and VMware software.** ROE 32–43%, retained proxy 38–45 cents, never a loss.
   Debt from acquisitions (debt/assets 0.45), P/E 41. EPS fell 77% in FY2019 (after a one-off tax gain in FY2018) and 63% in FY2024 (VMware deal costs).
9. **Then:** ADI (fine business, ROE only 8–10% because of the Maxim goodwill [Inference]), QCOM (P/E 13, Apple modem loss and licensing
   disputes [Inference]), NXPI (ROE 21–30%, auto heavy, EPS fell 97% in the bust). Later deep dives.
10. **Weakest big names:** MU (commodity at a record peak), AMD (P/E 108, short-seller report to check), MRVL (losses in 6 of
    10 years), INTC (losses 2024–25, turnaround), GFS (losses 5 of 8 years), ARM (6 years of history, P/E 215).

### Small and mid caps

- **Nova (NVMI): best small/mid candidate.** Measurement tools for chip fabs; net margin 21–26%, worst year 6%, ROE 22–24%,
  retained proxy 21–22 cents, EPS +37%/yr for 5 years, no loss year. −48% from high, P/E 37. Israeli company (files 20-F?
  TODO: check), filed in `industrial_machinery`. [Fact: Webull]
- **Monolithic Power (MPWR):** power chips for AI servers, cars, industry; ROE 27–36%, margin never below 14%, EPS +30%/yr, low
  debt. Excellent business, expensive (P/E 82 TTM). Deep dive to set a watch price. Now $73B, more mid/large than small.
- **Camtek (CAMT):** inspection for advanced packaging (HBM, AI chips); ROE 20%, margin 18–22%, no loss year. Retained proxy only
  6–8 cents (large cash pile from convertible bonds). −57% from high, P/E 35.
- **Teradyne (TER):** chip test equipment plus robots; ROE 25–27%, one small loss year, −50% from high, P/E 28.
- **Cirrus Logic (CRUS):** audio and power chips, mostly for Apple; ROE 16–18%, never a loss, P/E 14 — cheapest quality name,
  but one customer. Deep dive must measure Apple dependence.
- **NVE (NVEC):** tiny ($0.4B) spintronic sensor maker; net margin 46–59% every year, no debt, pays out more than it
  earns. Full study 2027-01-02: product sales flat for 15 years, one customer 37% of sales. Watch, buy $33.20.
- **Later:** Onto (ONTO, ROE only 10%), Photronics (PLAB, photomasks, P/E 9, −65%, check the Taiwan/China joint ventures),
  Power Integrations (POWI, P/E 56 at a trough), Silicon Motion (SIMO, P/E 17, merger history), Advanced Energy (AEIS).
- **Watch, not now:** Entegris (debt/assets 0.53 after deals [Inference], P/E 60), Tower (TSEM, P/E 47), Amkor (AMKR, thin margins), Lattice (LSCC,
  P/E 582 at trough), Rambus (RMBS, losses 5 of 10 years until 2022), Astera Labs and Credo (ALAB, CRDO: 4–7 years of history,
  −53% and −68% from highs), MCHP and ON and STM (wait for analog recovery to show in normal margins), SWKS (just merged with
  Qorvo), FORM, KLIC, DIOD, SLAB, ALGM.

### Suggested deep dives (each in its own thread)

| Order | Ticker | Why |
|---|---|---|
| 1 | **TSM** | Centre of the industry; margin never below 32%; Taiwan risk must be judged |
| 2 | **ASML** | EUV monopoly; no loss year; China and MATCH Act exposure |
| 3 | **KLAC** | Inspection leader; highest returns; −52% |
| 4 | **LRCX** | Etch/deposition; memory exposure; −56% |
| 5 | **AMAT** | Broadest tools; −57%; China hit |
| 6 | **NVDA** | Best economics, P/E 15 TTM after −44%; can normal earnings be estimated? |
| 7 | **TXN** | Best analog; fab build ending; near cycle bottom |
| 8 | **AVGO** | Custom AI chips + VMware; debt from deals |
| 9 | **NVMI** | Best small/mid: steady margins, +37%/yr EPS, −48% |
| 10 | **MPWR** | Excellent power-chip grower; set a watch price |
| 11 | **CAMT** | Advanced-packaging inspection; −57% |
| 12 | **TER** | Test equipment; −50% |
| 13 | **CRUS** | Cheap (P/E 14); Apple dependence |
| 14 | **NVEC** | Tiny, 50%+ margins, no growth; set a price |
| Later | ADI, QCOM, NXPI | Good big names, after the leaders |
| Later | ONTO, PLAB, POWI, SIMO, AEIS | Small/mid, lower returns or more checks needed |
| Later | MU | After the memory cycle turns down; value on normal earnings only |

### Too hard (added to `portfolio/too_hard.md`)

INTC (losses 2024–25, turnaround and government stake), GFS (losses in 5 of 8 years), MRVL (losses in 6 of 10 years,
one-off gains, TODO: check 10-K), MKSI (debt/assets 0.69, 2023 write-down, worst margin −51%), SMTC (negative equity in FY2024, 3 loss years),
ACMR (operations mostly in China, operating cash flow negative in most years), and the money-losers VECO, COHU, UCTT, ICHR,
AOSL, SITM (3–6 loss years each). [Fact: Webull]

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| ASML | Watch (deep dive 2026-12-18) | $645 (price $1,396.20) | [research](ASML/research.md) |
| LRCX | Watch (deep dive 2026-12-18) | $103 (price $199.65) | [research](LRCX/research.md) |
| AVGO | Watch (deep dive 2026-12-18) | $135 (price $389.05) | [research](AVGO/research.md) |
| NVEC | Watch (full study 2027-01-02) | $33.20 (price $79.29) | [research](NVEC/research.md) |
| TSM, KLAC, AMAT, NVDA, TXN, MPWR, TER, CRUS; NVMI, CAMT (filed in industrial_machinery) | Queued for deep dive (Duet) | | |
| ADI, QCOM, NXPI, ONTO, PLAB, POWI, SIMO, AEIS, MU | Later deep dive | | |
| AMD, ARM, MCHP, ON, STM, ENTG, TSEM, AMKR, LSCC, RMBS, ALAB, CRDO, SWKS, FORM, KLIC, DIOD, SLAB, ALGM | Watch, not now | | |
| INTC, GFS, MRVL, MKSI, SMTC, ACMR, VECO, COHU, UCTT, ICHR, AOSL, SITM | Too hard | | |

## Lessons from deep dives

- 2026-12-25 (PLAB deep dive): photomask profit follows spare capacity. Prices rose in 2021-23 when mask makers were full, and operating margin went from 11% to 25%; older chip masks have lost 22% of sales since. Use a ten-year margin, not the last five. Much of the cash and profit in Taiwan and China sits in half-owned ventures with DNP, so count only the holders' half, after tax. Tekscend (Tokyo) is the larger independent and is gaining. PLAB: buy $15.53 to $10.49.

## Sources

- Webull connector: `get_financial_indicators` (annual, up to 10 periods) for 54 tickers and `get_stock_snapshot` prices,
  pulled 2026-12-18; inputs in `data/`. SEC EDGAR was not reachable from this session; deep dives must check every number in
  the 10-K / 20-F.
- [Reference] WSTS Autumn 2026 forecast, via AnySilicon, 2026-12-01 (2026 $1.8T +127%, 2027 $2.6T, memory +345%).
- [Reference] 247wallst, R. Castellano, 2026-12-08 (2027 growth closer to 29%; hyperscaler capex $733B → $935B; NAND price
  fall November 2026; memory share of sales).
- [Reference] MarketWatch via Morningstar, 2026-11-20 (SOX −17% in a week; export limits; AMD short-seller report; NVIDIA CEO
  succession).
- [Reference] Tom's Hardware, 2026-04-22 (MATCH Act H.R. 8170; AMAT/LRCX/KLA China revenue ~$19B in 2025; ASML ~30% China).
- [Reference] Yahoo Finance, 2026-03-03 (ADI CFO on industrial and auto cycle); Yahoo Finance/Reuters on Applied Materials'
  $600M 2026 China revenue hit.
- [Reference] Yole Group / Verdict, October 2026 (Skyworks completed the Qorvo combination).
