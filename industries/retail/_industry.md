# Industry: Retail (home improvement, off-price, auto parts, specialty, e-commerce)

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). Mostly steady; home improvement, furniture and fashion are cyclical with
housing and the consumer. Value cyclicals on normal margins, not 2021-22 peaks.

Scope: every retail company **except** the consumer staples part, which the consumer staples study (queue row 60) owns:
Walmart, Costco, BJ's, PriceSmart, Dollar General, Dollar Tree, Kroger, Albertsons, Sprouts, Casey's and other grocers.
Amazon and eBay are in `internet_platforms`. Owner: Duet (queue row 62).

> **Verdict in one paragraph.** Retail is a hard industry with a few great businesses inside it. Most stores fight on price
> with no moat, and fashion chains and department stores lose money in bad years (Macy's, Kohl's, Gap, American Eagle, Signet
> all had loss years). The winners have something customers cannot get cheaper elsewhere: **Home Depot** (scale and pros),
> **O'Reilly and AutoZone** (parts on the shelf within an hour, for a car fleet that keeps getting older), **TJX and Ross**
> (off-price buying power: they buy brands' leftover stock cheaply), **Ulta** (beauty, loyalty programme), **Williams-Sonoma**
> (own brands, high margins) and **Tractor Supply** (rural, needs-based). These earned 12–22% on total assets for ten years with
> no loss year, and most buy back so much stock that book equity is small or negative, so judge them on return on assets and
> earnings growth per share, not ROE. **Among small and mid caps: Boot Barn** (fast grower) **and Buckle** (very profitable,
> cheapest). **Winmark** (franchisor of resale stores) is a near-perfect business model but tiny. Wind: **neutral**, as the
> first pass said. 2026 sales held up (eMarketer: +5.4%) but slow to +3.7% in 2027, middle and lower-income households are
> squeezed, and tariffs raise costs. Most good names are 15–35% below their 52-week highs, so this is a fair time to study them.

> Claude Doc version of this study: https://claude.ai/artifact/TX3YGGThd81GsSaWv66YZ3

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings. **Numbers:** SEC EDGAR (data.sec.gov) was blocked from this session on 2026-12-18, so the peer table uses
> the **Webull connector** (annual financial indicators, 10 years, pulled 2026-12-18) — treat as [Reference] until each deep
> dive checks the 10-K. Script and inputs: `data/peer_metrics_webull.py`, output `data/peer_metrics_2026-12-18.csv`. Prices:
> Webull snapshot, 2026-12-18 intraday. Webull labels a fiscal year ending late January 2026 as FY2026.

## 1. Industry economics

### The businesses in this folder

| Group | Companies | What decides who wins |
|---|---|---|
| Home improvement | HD, LOW, FND, TSCO (rural) | Scale in buying and logistics; serving contractors (pros); tied to housing turnover and home prices |
| Off-price apparel and home | TJX, ROST, BURL | Buying power with brands, fast-changing stock ("treasure hunt"), lowest costs; does well when shoppers trade down |
| Auto parts | ORLY, AZO, AAP | Parts available fast (hub stores, delivery to garages); older cars need more repairs; DIY + commercial |
| Specialty (beauty, home, sport, western, jewellery) | ULTA, WSM, RH, ARHS, DKS, ASO, BOOT, SIG, BBWI, SBH | Brand or category ownership, loyalty, own-label margins; fashion and big-ticket items are cyclical |
| Fashion apparel and department stores | ANF, URBN, GAP, AEO, BKE, M, KSS | Fashion right or wrong each season; department stores lose share to off-price and online |
| Discount variety | FIVE, OLLI | Low prices and new stores; growth from opening stores |
| General merchandise and electronics | TGT, BBY | Scale; thin margins, online price comparison |
| Car dealers and used cars | AN, PAG, LAD, KMX, CVNA, MUSA (fuel stations) | Low margins (2–4%), car-loan and floor-plan debt, cyclical |
| Pet and online | CHWY, W | Thin margins, short profit record |
| Franchisor / pawn | WINA, FCFS | Royalty model (Winmark); pawn loans (FirstCash) |

[Inference from company descriptions.]

### How the money is made

- **Retail is a game of small margins on fast-turning stock.** A store earns 3–15 cents on each $1 of sales, so turning
  inventory and keeping rent and wages low decides the result. Return on assets shows this best: the best retailers earn
  12–22% on total assets every year, the weak ones 2–5%. [Fact: Webull ROA] [Inference]
- **Scale is the main moat.** Home Depot, TJX and the parts chains buy cheaper and spread costs over more stores than anyone.
  Auto parts adds a second moat: having the right part in stock near the garage within an hour, which online sellers cannot
  match. [Inference]
- **Buybacks shrink book equity.** HD, LOW, ORLY, AZO, BBWI and WINA have negative or near-zero book equity because they spend
  more than their profits on buybacks, often with borrowed money. ROE is meaningless for them; judge them on return on assets,
  return on invested capital (deep dive), EPS growth per share and debt against cash flow. [Fact: Webull book value per share]
- **Leases are debt in all but name.** Store leases are long; in a downturn sales fall but rent does not. The deep dives must
  add lease obligations when they judge debt. [Inference]

### Tailwinds and headwinds in 2026

- **Consumer:** US retail sales held up in 2026 (+5.4%), forecast +3.7% in 2027; real spending flat for the top third of
  households and falling for the middle and bottom third; November 2026 jobs −6,000, weakest wage growth in five years
  [Reference: eMarketer, Dec 2026]. Trading down helps off-price (TJX, ROST, BURL) and discount chains. [Inference]
- **Housing:** home sales and remodelling have been slow since rates rose in 2022; Home Depot's EPS fell from the FY2023 peak
  ($16.69 → $14.23). A housing recovery would lift HD and LOW; the deep dives must value them on normal years.
  [Fact: Webull EPS] [Inference]
- **Auto parts:** cars on the road keep getting older and new cars are expensive, which supports repair spending. AutoZone
  same-store sales +4.1% and EPS $37.51 in Q1 FY2027 (to Nov 21, 2026), lower fuel prices helped [Reference: Transport Topics,
  2026-12-08]. Electric cars need fewer parts, but the change is slow. [Inference]
- **Tariffs:** much of what US stores sell is made in Asia; tariffs raise costs and squeeze margins unless passed on.
  TODO: each deep dive to read its company's 10-K risk section for the tariff cost.
- **Online:** Amazon and Walmart's site take share in commodity categories (electronics, toys, pet food); auto parts,
  off-price, beauty services and home improvement for pros resist best. [Inference]

### Wind call

**Neutral confirmed.** Pick by company, not by industry: a handful of scale winners keep compounding while many chains shrink.
[Inference]

## 2. Key metrics to compare companies in this industry

- Return on total assets every year (works even with negative equity) and return on invested capital incl. leases (deep dive)
- Net margin through 10 years, worst year, loss years
- Same-store sales growth and new-store growth
- EPS growth per share (buybacks count, but only if paid from cash flow, not new debt)
- Debt to assets, lease obligations, debt vs cash flow
- Inventory turns and gross margin

## 3. Peer table

Data: Webull annual financial indicators, pulled 2026-12-18 [Reference until checked in the 10-K]. ROA = Webull return on
assets. ROE = diluted EPS ÷ book value per share at the start of the year, only where start book value is positive (n/m
otherwise). **Retained proxy** = rise in EPS ÷ rise in book value per share over 5 years (EPS gained per $1 of book added);
not the repo's standard test and n/m where book value fell; each deep dive runs the standard test. P/E = price ÷ trailing
EPS. EPS growth over the ~10 years available.

### 3a. The big companies (understand the industry here)

| Ticker | ROA 5y / 10y | Worst ROA | ROE 5y | Retained proxy 5y | Net margin 5y | Worst margin | Loss yrs | Debt/assets | Mkt cap $B | P/E | vs 52-wk high | EPS growth 10y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HD | 19% / 21% | 14% | n/m (tiny book) | 23c | 9.9% | 8.4% | 0 | 0.88 | 331 | 23.1 | −14% | 9%/yr |
| LOW | 16% / 13% | 7% | n/m (negative) | n/m | 8.1% | 3.3% | 0 | 1.18 | 122 | 18.3 | −24% | 15%/yr |
| TJX | 14% / 15% | 0.3% (2020) | 63% | 110c | 7.9% | 0.3% | 0 | 0.72 | 154 | 25.5 | −17% | 12%/yr |
| ROST | 13% / 16% | 0.8% (2020) | 44% | 64c | 9.1% | 0.7% | 0 | 0.60 | 63 | 23.2 | −22% | 10%/yr |
| ORLY | 17% / 17% | 15% | n/m (negative) | n/m | 14.9% | 12.1% | 0 | 1.05 | 70 | 26.7 | −15% | 17%/yr |
| AZO | 15% / 15% | 13% | n/m (negative) | n/m | 13.9% | 11.8% | 0 | 1.12 | 47 | 18.7 | −23% | 15%/yr |
| ULTA | 21% / 19% | 3.5% (2020) | 60% | 81c | 11.0% | 2.9% | 0 | 0.60 | 27 | 22.5 | −11% | 16%/yr |
| WSM | 22% / 17% | 10% | 60% | 68c | 13.5% | 4.9% | 0 | 0.62 | 21 | 18.0 | −33% | 20%/yr |
| TSCO | 12% / 14% | 11% | 52% | 49c | 7.5% | 5.8% | 0 | 0.76 | 19 | 19.2 | −35% | 14%/yr |
| TGT | 8% / 8% | 5% | 33% | −7c | 4.1% | 2.5% | 0 | 0.73 | 75 | 15.4 | −8% | 6%/yr |
| BBY | 9% / 9% | 6% | 43% | n/m | 3.1% | 2.2% | 0 | 0.80 | 20 | 13.7 | −10% | 3%/yr |
| BURL | 5% / 7% | −3.5% | 51% | 59c | 4.1% | −3.8% | 1 | 0.82 | 14 | 20.3 | −40% | 14%/yr |
| DKS | 12% / 10% | 6% | 39% | 12c | 8.5% | 3.4% | 0 | 0.68 | 11 | 12.4 | −47% | 16%/yr |

### 3b. Small and mid caps (where Murphy expects the best candidates)

| Ticker | ROA 5y / 10y | Worst ROA | ROE 5y | Retained proxy 5y | Net margin 5y | Worst margin | Loss yrs | Debt/assets | Mkt cap $B | P/E | vs 52-wk high | EPS growth 10y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOOT | 12% / 9% | 2.6% | 26% | 18c | 10.3% | 2.2% | 0 | 0.46 | 4.3 | 17.3 | −32% | 34%/yr |
| BKE | 26% / 21% | 15% | 60% | n/m (special dividends) | 17.7% | 9.8% | 0 | 0.57 | 2.0 | 9.2 | −29% | 8%/yr |
| WINA | 143% / 100% | 46% | n/m (negative) | n/m | 49% | 33% | 0 | 3.16 | 0.9 | 22.0 | −48% | 9%/yr |
| FIVE | 8% / 11% | 6% | 23% | 18c | 8.2% | 6.3% | 0 | 0.56 | 10.3 | 16.0 | −27% | 20%/yr |
| OLLI | 8% / 9% | 5% | 12% | 2c | 8.2% | 5.6% | 0 | 0.36 | 5.7 | 21.6 | −19% | 17%/yr |
| ASO | 11% / 7% | 0.6% | 35% | 10c | 8.3% | 0.4% | 0 | 0.59 | 3.7 | 9.8 | −19% | 28%/yr (IPO 2020) |
| FND | 6% / 7% | 4% | 17% | 1c | 6.0% | 4.1% | 0 | 0.56 | 4.7 | 20.1 | −42% | 17%/yr |
| ANF | 11% / 6% | −3.3% | 33% | 76c | 7.2% | −3.6% | 1 | 0.60 | 7.5 | 13.7 | −7% | turnaround |
| URBN | 8% / 8% | 0% | 17% | 31c | 6.1% | 0.0% | 0 | 0.44 | 6.1 | 10.6 | −24% | 12%/yr |
| MUSA | 13% / 12% | 6% | 69% | 229c | 2.5% | 1.1% | 0 | 0.87 | 8.9 | 13.7 | −23% | 18%/yr |
| FCFS | 6% / 6% | 4% | 13% | 24c | 8.1% | 5.5% | 0 | 0.57 | 7.5 | 18.9 | −27% | 18%/yr |
| ARHS | 9% / 9% | 4.7% | 73% (small base) | n/m | 6.8% | 2.6% | 0 | 0.70 | 1.6 | 24.7 | −26% | 7 yrs only |
| SBH | 7% / 8% | 4.5% | 43% | n/m | 4.9% | 3.2% | 0 | 0.69 | 1.6 | 8.6 | −17% | 3%/yr |

Others in the data file: GAP, AEO, SIG, BBWI, RH, M, KSS, AAP, AN, PAG, LAD, KMX, CHWY, CVNA (see section 4).
[Fact: Webull indicators and prices 2026-12-18; TJX/ROST/ULTA 2020 lows are the COVID year.]

## 4. Verdict: who is the best business here and why

### Ranking of business quality (not price)

1. **O'Reilly (ORLY) and AutoZone (AZO): the steadiest retailers in America.** Net margin 12–15% in every one of 10 years, ROA
   13–17%, EPS +15–17% a year, no loss year (not even 2020). Older cars and fast parts delivery to garages protect them from
   online. Both have negative equity from buybacks and debt/assets above 1 — the deep dive must check debt against cash flow.
   AZO is cheaper (P/E 19 vs 27). [Fact: Webull] [Inference]
2. **Home Depot (HD): the best big-box business.** ROA 14–25% every year, margin 8–11%, retained proxy 23c. EPS has fallen
   since FY2023 with housing ($16.69 → $14.23); value it on normal housing years. Recent purchases for the pro business add
   debt (TODO: amounts from the 10-K). P/E 23. [Fact: Webull] [Inference]
3. **TJX and Ross (ROST): off-price leaders.** ROE 44–63% on start equity, retained proxy 64–110c, only the 2020 store
   closures hurt. Trade-down helps them. TJX is bigger and international; Ross is US-only and 22% below its high. P/E 23–25.
4. **Ulta (ULTA) and Williams-Sonoma (WSM): best specialty chains.** ULTA ROA 21%, ROE 60%, 81c retained; WSM ROA 22%, margin
   13.5%, 68c retained, EPS +20%/yr, 33% below its high (furniture is cyclical, tariffs on imports). [Fact: Webull]
5. **Tractor Supply (TSCO): needs-based rural retail.** Margin 5.8–7.5% every year, ROE 52%, P/E 19, 35% below high. [Fact]
6. **Lowe's (LOW): good but second to HD.** Lower and more volatile margins (3.3–10%), negative equity. Later.
7. **Target, Best Buy, Dick's, Burlington: decent, not great.** Thin margins (TGT 4%, BBY 3%) or one loss year (BURL); DKS's
   FY2026 margin fell to 4.9% and book value per share jumped, which looks like the Foot Locker purchase [Fact: Webull]
   [Inference: deal to check]. Watch.

### Small and mid caps

- **Boot Barn (BOOT): best grower.** Western and work wear, EPS +34% a year for ~10 years, no loss year, little debt
  (debt/assets 0.46), P/E 17, 32% below its high. Fashion risk (western trend) to test. [Fact: Webull] [Inference] Full study
  2026-12-30: good, not very good; wait, fair value $121, buy price $78.73. Older stores have hardly grown since fiscal 2022.
- **Buckle (BKE): most profitable and cheapest.** Net margin 10–18% every year, ROA 15–26%, pays most profit out as special
  dividends, no debt [confirmed in 10-K]. P/E 9.2. Slow growth and teen fashion risk. [Fact: Webull] Full deep dive
  2026-12-24: wait, buy price $25.89; 2026 profit is down ~5% without one-time money.
- **Winmark (WINA): best business model, tiny.** Franchisor of Plato's Closet and other resale stores; royalty margins near
  50%, ROA above 45% every year; negative equity from special dividends and borrowing. Market value $0.9B, 48% below high.
- **Watch, not now:** Five Below and Ollie's (new-store growers, but ROA only ~8% and retained proxy 2–18c); Academy (P/E 9.8
  but EPS falling since 2022); Floor & Decor (housing, ROA 6%); Murphy USA (fuel margins 1–3%); FirstCash (pawn, ROA 6%);
  Abercrombie (turnaround, a loss year in 2020); Urban Outfitters; Arhaus (7 years of data); Sally Beauty (slow).

### Suggested deep dives (each in its own thread)

| Order | Ticker | Why |
|---|---|---|
| 1 | **HD** | Best big-box business; learn the industry here; housing slump now |
| 2 | **ORLY** | Steadiest margins and growth; check debt from buybacks |
| 3 | **AZO** | Same model, cheaper (P/E 19); compare with ORLY |
| 4 | **TJX** | Off-price leader, trade-down tailwind |
| 5 | **ROST** | Off-price #2, US only, 22% below high |
| 6 | **ULTA** | Best specialty returns, beauty loyalty |
| 7 | **WSM** | High margins, 33% below high; tariff and furniture-cycle test |
| 8 | **TSCO** | Needs-based rural chain, 35% below high |
| 9 | **BOOT** | Best small/mid grower. Full study 2026-12-30: Watch, wait; fair value $121, buy price $78.73 (price $129.50) |
| 10 | **BKE** | Most profitable and cheapest small cap. Done 2026-12-24 (full): Watch, wait, buy price $25.89 (close $39.66) |
| 11 | **WINA** | Royalty franchisor, near-perfect model; set a price. Full study 2026-12-29: Watch, wait; fair value $176, buy price $123 (price $238.22) |
| 12 | **ASO** | Cheap, low debt, big buybacks, but losing ground to Dick's. Full study 2026-12-30: Watch, wait; fair value $63, buy price $40.98 (price $58.35) |
| Later | LOW, FIVE, OLLI, DKS, TGT | Good but weaker returns or a deal to digest |

Rough first look at price [Inference, not a valuation]: earnings yield (1 ÷ P/E) plus 5-year EPS growth gives BKE ~20% and WSM
~20% (WSM's growth came partly from the 2021-22 home boom), ORLY ~17%, TJX, AZO and TSCO ~15–16%, HD ~8–13%. The deep dives
normalise earnings and apply the 30% margin of safety; BKE is the most likely to come near a buy price.

### Too hard (added to `portfolio/too_hard.md`)

| Ticker | Reason |
|---|---|
| KSS, M | Department stores shrinking for a decade, loss years (Macy's −22% margin in 2020), low returns |
| AAP | Advance Auto Parts: losses, restructuring, margin −3.7% worst year; Webull per-share data missing |
| CVNA | Carvana: losses in 7 of 10 years, heavy debt history |
| CHWY | Chewy: losses in 6 of 10 years, ~1% net margin |
| RH | Very large swings, negative equity, debt/assets 0.99, shares −75% from high |
| ~~BBWI~~ | Bath & Body Works: negative equity, debt/assets 1.25, EPS shrinking. On Watch since 2026-12-22; full ten-year study 2026-12-29: was very good, now average and slipping; own shops and site -3.5% in 2026 while US beauty grows 5-7%; fair value $18, buy $11.70 |

Watch only, no deep dive planned: GAP, AEO, SIG (fashion and jewellery cyclicals with loss years); AN, PAG, LAD, KMX (car
dealers: 2–4% margins, floor-plan and car-loan debt, 2021-23 peak earnings).

Where dealers earn their gross profit, how service held up in 2008-09, and a check of the Pabrai dealership video: `car_dealers_pabrai_video.md`.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| (deep dives pending: see `portfolio/research_queue.md` rows 62a–62k) | | | |

## 6. Sources

- Webull financial indicators (annual, 10 years) and snapshots for 40 tickers, pulled 2026-12-18 (`data/`).
- [Reference] eMarketer, "Strong holiday sales mask retailers' biggest risk for 2027", Dec 2026.
- [Reference] Transport Topics, "AutoZone delivers strong earnings as gas prices fall", 2026-12-08.
- TODO: SEC 10-K check of the key lines for each pick in its deep dive.
