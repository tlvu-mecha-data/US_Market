# Industry: Consumer staples (packaged food, household and personal products, tobacco, beverages, food and drug retail)

Wind: headwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). Cigarette makers and several household names have **negative equity**
(years of buybacks), so judge them on return on capital and cash flow, not ROE.

> **Scope.** One study covers the three folders that make up US consumer staples: `food_household` (packaged food,
> household and personal products, tobacco), `beverages` (its `_industry.md` points here), and the food, drug and discount
> part of `retail` (Walmart, Costco, BJ's, PriceSmart, Casey's, Dollar General, Dollar Tree and the grocers). The rest of
> `retail` (home improvement, apparel, e-commerce, specialty) is **not** part of this study and stays free in the queue.
> Owner: Duet (research queue row 60).
>
> Claude Doc version: https://claude.ai/artifact/CwHcgWKxSnVwUHgAnbKgdq

> **Verdict in one paragraph.** Consumer staples are the most predictable businesses in the market, which is why Buffett owns
> Coca-Cola and Kraft Heinz taught him the limits. In 2026 the industry is split in two. **Packaged food is in a real
> headwind:** volumes have fallen for about three years, big food EPS fell about 17% in 2025, and the big names now cut prices
> to close the gap with store brands [Reference: TD Cowen and CFRA via Supermarket Perimeter, 2026-02-17]. GLP-1 weight-loss
> drugs, SNAP limits on candy and soda in 18 states, and shoppers moving to Walmart, Costco and store brands all push the same
> way. Several food makers have lost money in the last two years (KHC, CAG, SJM, GIS) and their shares are 20–60% below their
> highs. **The best economics sit with a few brand owners with real pricing power** (Coca-Cola, Procter & Gamble, Philip
> Morris, Monster), **and with the scale retailers who win the share that brands lose** (Costco, Walmart, BJ's, Casey's).
> Those are priced as safe havens (P/E 26–47), so they will mostly end as Watch at lower prices. The cheap names are cheap
> for a reason, but a few smaller companies with long records of high returns now trade at modest prices after falls
> (Sprouts, Ingredion, National Beverage). **Deep dives, big first:** KO, PG, PEP, PM, COST; **then mid and small:** MNST,
> CASY, SFM, FIZZ, INGR.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party,
> not verified in filings. **Numbers:** SEC EDGAR (data.sec.gov) was blocked from this Duet session on 2026-12-18, so the peer
> tables use the **Webull connector** (annual financial indicators, up to 10 years, pulled 2026-12-18): treat them as
> [Reference] until each deep dive checks the 10-K. Script and inputs: `industries/food_household/data/peer_metrics_webull.py`,
> `inputs_webull_a.py`, `inputs_webull_b.py`, `inputs_webull_c.py`, prices `prices_2026-12-18.csv` (intraday), output
> `peer_metrics_2026-12-18.csv`, tables printed by `peer_tables_md.py`.
> **Known data problems:** Brown-Forman (BF-B) is not in Webull, so it is missing. Walmart's 3:1 split is not adjusted in
> FY2017–18 (dropped); Coca-Cola Consolidated's 10:1 split is not adjusted in 2024 and 2016–18 (dropped); Monster's per-share
> basis changes before 2022 (only 4 years kept, and its P/E on 5-year EPS is not reliable: use the TTM P/E); KDP before 2018
> is pre-merger Dr Pepper Snapple (dropped); e.l.f. is missing FY2019; BellRing before its 2022 spin-off is dropped. Coca-Cola's
> worst EPS fall (−81%) is the one-off 2017 US tax-reform charge, not a business fall. Fiscal years are labelled by the year
> they end in (Walmart, Dollar General, Kroger end in January; P&G, Clorox, Estée Lauder in June; Costco in August/September).

## 1. Industry economics

### The parts of the industry and how each makes money

| Part | Companies in our data | How they make money | What protects the best ones |
|---|---|---|---|
| **Soft drinks and energy drinks** | KO, PEP, KDP, MNST, CELH, FIZZ, COCO, COKE (bottler) | KO and MNST sell concentrate to bottlers: tiny capital, 20–30% net margins. PEP and KDP also make and deliver, so lower margins | Brands built over a century, shelf space and cold coolers controlled by the bottlers |
| **Beer, wine, spirits** | STZ, TAP, SAM, (BF-B, DEO abroad) | Brewing and distilling; spirits age for years | Brands, but young adults drink less; beer volumes falling |
| **Tobacco and nicotine** | PM, MO, TPB | Cigarettes with very high margins and price rises each year as volumes fall 2–4%; PM shifting to heated tobacco (IQOS) and nicotine pouches (ZYN) | Addiction, regulation that blocks new entrants, no advertising allowed |
| **Household and personal products** | PG, CL, KMB, CLX, CHD, EL, ELF, IPAR, ENR, SPB, EPC | Branded goods used every day (detergent, toothpaste, diapers, razors); beauty is more fashion | Scale in advertising and research, retailer relationships |
| **Packaged food** | MDLZ, HSY, GIS, KHC, CPB, SJM, CAG, MKC, HRL, POST, LW, FLO and smaller | Brands in snacks, cereal, sauces, meat; most volume sold through Walmart, Kroger, Costco | Weaker than before: store brands are good enough in many aisles |
| **Ingredients and processing** | ADM, INGR, TSN, (BG) | Turning crops and animals into ingredients and meat; commodity margins 2–7% | Low cost and scale only; cyclical |
| **Food, drug and discount retail** | COST, WMT, BJ, PSMT, CASY, DG, DLTR, KR, ACI, SFM and regional grocers | Thin margins (1–5%) on very high sales per dollar of capital; clubs earn most of their profit from membership fees | Scale buying, lowest prices, members who renew 90% a year |

[Inference from company descriptions; margins Fact: Webull]

### What decides who wins

- **Pricing power is the moat, and it is shrinking for most food brands.** After two years of price rises in 2022–23,
  shoppers traded down. Big food prices rose only about 1% in 2025–26 and companies held prices flat or cut them to defend
  volume, which hit margins harder than expected [Reference: TD Cowen via Supermarket Perimeter, 2026-02-17]. The brands that
  kept pricing power are the ones that are hard to copy: Coca-Cola, Marlboro and IQOS/ZYN, Tide and Gillette, Monster.
- **The retailer now holds the power.** Walmart, Costco and the club stores take a bigger share of every year's grocery
  spending, and they push store brands (Kirkland, Great Value) next to the branded product at a lower price. Analysts say this
  shift to mass and club channels squeezes food makers' margins [Reference: Sturdivant & Co. via Supermarket Perimeter]. This
  is why the staples retailers are in this study: the share the brands lose goes to them. [Inference]
- **Light capital and negative equity.** The best brand owners need little capital, so they pay out almost everything and
  borrow to buy back shares. That makes book equity tiny or negative (PM, MO, CL, CLX, KMB, COKE), so ROE looks huge or
  meaningless. Use return on invested capital and the retained test on total capital in the deep dives. [Inference]
- **Debt-funded deals destroyed value at several food makers.** Kraft Heinz, Conagra, Smucker (Hostess) and Campbell's
  (Sovos) took on debt for acquisitions, then wrote down the brands. Losses in KHC 2025, CAG FY2026 and SJM FY2025–26 are
  mostly write-downs of what they paid [Fact: Webull EPS; Inference: cause, check in 10-K]. Rule 7: avoid until the
  balance sheet and brands stabilise.

### Headwinds and tailwinds

- **Volumes:** big food volumes fell about 2% early in 2026 and have been weak for about three years; TD Cowen expects big
  food organic sales growth of only 1.5% in 2026 [Reference: Supermarket Perimeter, 2026-02-17].
- **GLP-1 drugs (Ozempic, Wegovy, Zepbound and pills):** households with a user cut spending most on salty snacks, baked
  snacks and cookies. TD Cowen estimates about a 0.2-point yearly hit to volumes now, growing as prescriptions spread; BofA
  sees little effect until insurers cover the drugs more widely [Reference: Supermarket Perimeter]. Snack makers (MDLZ, HSY,
  PEP's Frito-Lay, CPB snacks, FLO) are most exposed. [Inference]
- **SNAP limits:** USDA waivers let 18 states exclude candy and sugary drinks from food stamps [Reference: Supermarket
  Perimeter]. Hits candy, soda and dollar stores at the margin.
- **Tariffs and costs:** tariffs on coffee, cocoa and pasta ended in November 2025; steel and aluminium tariffs still raise
  can costs [Reference: same]. Cocoa's 2024–25 spike is why Hershey's EPS halved in 2025 (8.61 → 4.34) [Fact: Webull].
- **Alcohol:** Molson Coors, Constellation and Boston Beer all show falling or volatile earnings; fewer young adults drink.
  Headwind for beer. [Inference; EPS Fact: Webull]
- **Tailwinds:** energy drinks keep growing (Monster, Celsius); nicotine pouches and heated tobacco grow fast inside PM;
  club warehouses and Walmart keep gaining share and membership income; convenience stores with food (Casey's) grow.

### Wind call

**Packaged food: headwind confirmed. Beverages: neutral (soft and energy drinks fine, beer a headwind). Food and discount
retail: neutral, with a tailwind for the scale winners (Costco, Walmart, BJ's, Casey's).** Most of the industry is still
predictable enough to value (rule 2), which is its great strength; the risk is paying today's safe-haven prices for brands
whose volumes are slowly shrinking. [Inference]

## 2. Key metrics to compare companies in this industry

- Organic growth split into **volume and price**, and whether price rises stick
- Gross margin trend (pricing power vs input costs) and advertising / sales
- Return on invested capital (ROE is distorted by negative equity at PM, MO, CL, CLX, KMB, COKE)
- Retained earnings test on total capital, and how much growth was bought with debt-funded deals
- Net debt / EBITDA (food makers that bought brands with debt are 3–5×)
- For retailers: same-store sales, membership fee income and renewal rate (COST, BJ, PSMT), sales per square foot,
  operating margin, inventory turns
- Share of sales to Walmart (often 20–30% for a food maker), exposure to snacks and sweets (GLP-1), share of sales abroad

## 3. Peer tables

Data: Webull annual financial indicators, pulled 2026-12-18 [Reference until checked in the 10-K]. ROE = diluted EPS ÷ book
value per share at the start of the year. **Retained proxy** = rise in EPS ÷ rise in book value per share over the window
(EPS gained per $1 of book added). It is **not** the repo's standard retained test (that needs dividends per share) and is
distorted by buybacks and write-downs; n/m = book value fell, equity negative, or the ratio is meaningless. "Worst EPS fall" =
the largest drop in EPS from an earlier peak inside the window. P/E TTM is Webull's; "P/E on 5y avg EPS" = price ÷ average EPS
of the last 5 fiscal years. Prices intraday 2026-12-18.

### 3a. Beverages

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KO | 2025 (10) | 46% / 40% | 5% | 0.42 / 0.74 | 24% / 21% | 4% | 0 | -81% | 0.67 | 401.7 | 27.5 | 37.6 | -7% |
| PEP | 2025 (10) | 52% / 58% | 44% | 0.17 / 0.23 | 10% / 11% | 8% | 0 | -42% | 0.81 | 189.0 | 17.4 | 22.1 | -16% |
| KDP | 2025 (8) | 8% / 7% | 6% | 0.32 / 0.36 | 13% / 12% | 8% | 0 | -33% | 0.54 | 47.8 | 30.6 | 25.2 | -12% |
| MNST | 2025 (4) | 24% / 24% | 19% | 0.48 / 0.48 | 21% / 21% | 19% | 0 | -3% | 0.17 | 87.2 | 40.6 | 58.6 | -11% |
| COKE | 2025 (7) | n/m (neg. equity) | n/m | n/m | 7% / 5% | 0% | 0 | -2% | 1.17 | 14.6 | 29.5 | 56.2 | -2% |
| FIZZ | 2026 (10) | 45% / 45% | 33% | 0.03 / 0.20 | 14% / 14% | 12% | 0 | -18% | 0.25 | 3.3 | 20.3 | 19.4 | -14% |
| COCO | 2025 (7) | 22% / 26% | 6% | 0.15 / 0.23 | 8% / 8% | 2% | 0 | -76% | 0.28 | 3.6 | 31.8 | 92.4 | -26% |
| CELH | 2025 (10) | -10% / -6% | -91% | 0.02 / 0.03 | 1% / -3% | -29% | 4 | to a loss | 0.42 | 9.0 | 40.0 | 292.7 | -40% |
| STZ | 2026 (10) | 9% / 15% | -1% | n/m / 0.19 | 7% / 15% | -1% | 4 | to a loss | 0.62 | 23.3 | 12.4 | 38.4 | -16% |
| TAP | 2025 (10) | 1% / 3% | -17% | n/m / -37.71 | 1% / 6% | -19% | 3 | to a loss | 0.54 | 6.5 | 7.9 | 66.9 | -29% |
| SAM | 2025 (10) | 7% / 14% | 2% | -2.53 / 0.07 | 3% / 7% | 1% | 0 | -92% | 0.29 | 2.2 | loss | 38.6 | -19% |

### 3b. Tobacco

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PM | 2025 (10) | n/m (neg. equity) | n/m | n/m | 25% / 25% | 19% | 0 | -22% | 1.12 | 283.2 | 26.5 | 31.9 | -15% |
| MO | 2025 (10) | n/m (neg. equity) | n/m | n/m | 28% / 28% | -5% | 1 | to a loss | 1.10 | 126.9 | 15.7 | 19.3 | -5% |
| TPB | 2025 (10) | 27% / 32% | 9% | 0.10 / 0.10 | 10% / 9% | 4% | 0 | -74% | 0.51 | 1.1 | 40.2 | 26.9 | -62% |

### 3c. Household and personal products

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG | 2026 (10) | 30% / 26% | 7% | 0.27 / 0.62 | 18% / 17% | 6% | 0 | -74% | 0.57 | 403.8 | 26.3 | 28.2 | -2% |
| CL | 2025 (10) | n/m (neg. equity) | n/m | n/m | 12% / 14% | 10% | 0 | -32% | 0.98 | 75.7 | 37.2 | 35.0 | -6% |
| KMB | 2025 (10) | n/m (neg. equity) | n/m | n/m | 11% / 11% | 8% | 0 | -37% | 0.91 | 34.2 | 10.4 | 17.2 | -10% |
| CLX | 2026 (10) | n/m (neg. equity) | n/m | n/m | 6% / 10% | 2% | 0 | -84% | 0.97 | 13.3 | 19.7 | 29.6 | -12% |
| CHD | 2025 (10) | 19% / 23% | 13% | -0.02 / 0.14 | 12% / 14% | 8% | 0 | -49% | 0.55 | 26.1 | 34.1 | 41.2 | -4% |
| EL | 2026 (10) | 10% / 22% | -21% | n/m / n/m | 3% / 7% | -8% | 1 | to a loss | 0.81 | 39.1 | 107.5 | 69.5 | -10% |
| ELF | 2026 (7) | 15% / 13% | 2% | 0.02 / 0.01 | 8% / 7% | 2% | 0 | -80% | 0.53 | 6.7 | 79.4 | 93.4 | -11% |
| IPAR | 2025 (10) | 22% / 17% | 8% | 0.38 / 0.27 | 11% / 9% | 6% | 0 | -36% | 0.30 | 4.2 | 24.8 | 30.5 | -8% |
| ENR | 2026 (10) | 61% / 64% | -63% | n/m / -0.62 | 2% / 3% | -8% | 2 | to a loss | 0.94 | 1.9 | 16.3 | 33.4 | -6% |
| SPB | 2026 (10) | 33% / 34% | 3% | -0.05 / -0.02 | 15% / 12% | 2% | 0 | -95% | 0.45 | 1.6 | 33.6 | 6.2 | -27% |
| EPC | 2026 (10) | 4% / 2% | -21% | -1.16 / -1.44 | 3% / 1% | -17% | 2 | to a loss | 0.58 | 1.2 | loss | 24.6 | -11% |
| HLF | 2025 (10) | n/m (neg. equity) | n/m | n/m | 5% / 6% | 3% | 0 | -66% | 1.18 | 1.9 | 10.5 | 6.5 | -14% |
| NUS | 2025 (10) | 7% / 13% | -18% | n/m / 0.15 | 3% / 4% | -8% | 1 | to a loss | 0.43 | 0.3 | loss | 4.9 | -53% |
| UG | 2025 (10) | 29% / 32% | 18% | -1.37 / n/m | 25% / 28% | 20% | 0 | -56% | 0.14 | 0.0 | 11.9 | 12.3 | -19% |

### 3d. Packaged food, big

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MDLZ | 2025 (10) | 14% / 14% | 9% | -0.79 / 0.23 | 11% / 12% | 6% | 0 | -48% | 0.64 | 79.8 | 19.9 | 22.6 | -8% |
| HSY | 2025 (10) | 43% / 67% | 19% | -0.14 / 0.05 | 15% / 14% | 8% | 0 | -50% | 0.66 | 34.1 | 20.6 | 25.3 | -27% |
| GIS | 2026 (10) | 20% / 26% | -1% | n/m / -0.47 | 10% / 11% | -0% | 1 | to a loss | 0.75 | 16.3 | loss | 9.0 | -35% |
| KHC | 2025 (10) | 1% / 2% | -16% | n/m / n/m | 2% / 4% | -39% | 2 | to a loss | 0.49 | 28.1 | loss | 50.0 | -13% |
| MKC | 2025 (10) | 16% / 21% | 14% | 0.02 / 0.07 | 11% / 12% | 10% | 0 | -28% | 0.56 | 12.8 | 8.6 | 17.4 | -32% |
| HRL | 2026 (10) | 10% / 13% | 6% | -0.50 / -0.13 | 6% / 8% | 4% | 0 | -53% | 0.41 | 10.2 | 20.2 | 14.2 | -29% |
| CPB | 2026 (10) | 18% / 34% | 10% | -0.79 / -0.21 | 7% / 9% | 3% | 0 | -76% | 0.73 | 6.0 | 20.5 | 9.5 | -30% |
| SJM | 2026 (10) | -0% / 5% | -16% | n/m / n/m | 0% / 5% | -14% | 3 | to a loss | 0.66 | 13.4 | 56.9 | n/m | -10% |
| CAG | 2026 (10) | 3% / 9% | -21% | n/m / -1.48 | 2% / 5% | -17% | 1 | to a loss | 0.63 | 6.3 | loss | 27.5 | -32% |
| TSN | 2026 (10) | 5% / 10% | -3% | -3.20 / -0.23 | 2% / 4% | -1% | 1 | to a loss | 0.49 | 21.8 | 49.0 | 26.4 | -7% |
| ADM | 2025 (10) | 12% / 10% | 5% | -0.08 / 0.00 | 3% / 3% | 1% | 0 | -71% | 0.56 | 29.6 | 12.1 | 12.5 | -29% |
| INGR | 2025 (10) | 15% / 16% | 4% | 0.25 / 0.14 | 7% / 7% | 2% | 0 | -76% | 0.46 | 5.3 | 9.7 | 10.8 | -29% |
| LW | 2026 (10) | 82% / 90% | 17% | -0.01 / -0.01 | 9% / 10% | 4% | 0 | -70% | 0.75 | 7.1 | 28.1 | 14.4 | -12% |
| POST | 2026 (10) | 12% / 10% | 0% | 0.13 / 0.19 | 6% / 4% | 0% | 0 | -100% | 0.76 | 3.2 | 12.4 | 11.2 | -36% |
| FLO | 2025 (10) | 13% / 13% | 6% | n/m / -1.05 | 4% / 4% | 2% | 0 | -66% | 0.69 | 0.9 | 30.9 | 5.2 | -62% |

### 3e. Packaged food, small and mid

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JBSS | 2026 (10) | 21% / 20% | 14% | 0.01 / 0.18 | 6% / 6% | 4% | 0 | -10% | 0.42 | 0.7 | 12.3 | 11.3 | -32% |
| TR | 2025 (10) | 10% / 10% | 8% | 0.21 / 0.15 | 12% / 12% | 11% | 0 | -31% | 0.25 | 2.6 | 31.0 | 31.2 | -24% |
| JJSF | 2026 (10) | 8% / 8% | 2% | 0.19 / -0.04 | 5% / 5% | 2% | 0 | -82% | 0.32 | 1.7 | 24.5 | 25.5 | -6% |
| BRBR | 2026 (4) | n/m (neg. equity) | n/m | n/m | 9% / 9% | 6% | 0 | -33% | 1.50 | 2.0 | 13.8 | 11.5 | -48% |
| FRPT | 2025 (10) | -0% / -2% | -8% | 0.17 / 0.12 | -1% / -1% | -10% | 8 | 0% | 0.32 | 3.1 | 26.8 | 427.9 | -26% |
| VITL | 2025 (6) | 13% / 13% | 1% | 0.28 / 0.28 | 5% / 5% | 0% | 0 | -89% | 0.32 | 0.4 | loss | 14.5 | -74% |
| LWAY | 2025 (10) | 13% / 7% | -7% | 0.26 / 0.26 | 4% / 2% | -3% | 2 | to a loss | 0.19 | 0.3 | 40.7 | 39.3 | -40% |
| SMPL | 2026 (10) | 5% / 5% | -9% | -0.53 / -0.21 | 5% / 5% | -12% | 3 | to a loss | 0.29 | 1.1 | loss | 20.0 | -44% |

### 3f. Food, drug and discount retail

| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs | Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COST | 2026 (10) | 32% / 30% | 26% | 0.23 / 0.26 | 3% / 3% | 2% | 0 | 0% | 0.60 | 458.1 | 47.1 | 62.3 | -8% |
| WMT | 2026 (8) | 20% / 20% | 14% | 0.39 / 0.48 | 2% / 2% | 1% | 0 | -18% | 0.63 | 963.8 | 46.5 | 60.3 | -10% |
| BJ | 2026 (5) | 49% / 49% | 31% | 0.11 / 0.11 | 3% / 3% | 3% | 0 | 0% | 0.71 | 12.1 | 18.5 | 25.0 | -16% |
| PSMT | 2026 (10) | 12% / 12% | 10% | 0.13 / 0.10 | 3% / 3% | 2% | 0 | -19% | 0.44 | 5.2 | 31.1 | 38.8 | -16% |
| CASY | 2026 (10) | 19% / 19% | 16% | 0.20 / 0.19 | 3% / 3% | 2% | 0 | -34% | 0.56 | 28.6 | 36.5 | 56.7 | -16% |
| DG | 2026 (10) | 29% / 29% | 17% | -0.34 / 0.13 | 5% / 6% | 3% | 0 | -52% | 0.72 | 31.0 | 18.0 | 17.6 | -9% |
| DLTR | 2026 (10) | 4% / 7% | -42% | n/m / n/m | -0% / 1% | -17% | 3 | to a loss | 0.72 | 27.9 | 18.2 | 1194.0 | -4% |
| KR | 2026 (10) | 19% / 25% | 12% | n/m / -0.21 | 1% / 2% | 1% | 0 | -59% | 0.88 | 40.1 | 13.8 | 25.6 | -9% |
| ACI | 2026 (10) | 37% / 28% | 3% | n/m / n/m | 2% / 1% | -1% | 1 | -85% | 0.93 | 4.9 | loss | 5.6 | -43% |
| SFM | 2025 (10) | 31% / 31% | 24% | 0.40 / 0.46 | 4% / 4% | 3% | 0 | -14% | 0.66 | 4.4 | 9.2 | 15.0 | -49% |
| IMKTA | 2026 (10) | 13% / 17% | 5% | -0.20 / 0.04 | 3% / 3% | 1% | 0 | -69% | 0.36 | 1.3 | 13.6 | 8.6 | -27% |
| WMK | 2025 (10) | 8% / 8% | 6% | -0.06 / 0.02 | 2% / 2% | 2% | 0 | -36% | 0.33 | 1.8 | 17.4 | 17.8 | -15% |
| VLGEA | 2026 (10) | 11% / 9% | 5% | 0.20 / 0.12 | 2% / 2% | 1% | 0 | -34% | 0.49 | 0.5 | 10.7 | 10.7 | -28% |
| NGVC | 2026 (10) | 20% / 15% | 6% | 0.25 / 0.36 | 3% / 2% | 1% | 0 | -26% | 0.65 | 0.7 | 13.9 | 18.9 | -18% |


## 4. Verdict: the best businesses here and what to study

**Best businesses (to study first, big names to learn the industry):**

1. **Coca-Cola (KO):** concentrate model, net margin 24% (5y), ROE 46%, retained proxy 42c per $1 (74c over 10y). P/E 27.5.
   The benchmark of the industry and a Buffett holding. Likely Watch well below $93.
2. **Procter & Gamble (PG):** the best household-products franchise; ROE 30%, net margin 18%, 27c per $1 retained, no loss
   year. P/E 26. Learn how pricing and advertising scale work here.
3. **PepsiCo (PEP):** snacks plus drinks, ROE 52%, but net margin only 10% and retained 17c; EPS down 42% from peak in 2025
   (Frito-Lay volumes, GLP-1, write-downs). P/E 17 after a 16% fall: worth a deep look at normal earnings.
4. **Philip Morris (PM):** net margin 25%, EPS growing 7%/yr, retained proxy 1.28 (negative equity, so judge on ROIC); IQOS
   and ZYN are a real growth business inside a declining cigarette business. P/E 26.5.
5. **Costco (COST):** never had an EPS fall in 10 years, ROE 32% with special dividends, 23c per $1 retained, EPS +13%/yr.
   P/E 47: the most expensive name here; study it to know the price to wait for.

**Then mid and small growers (Murphy's hunting ground):**

6. **Monster (MNST):** no debt (debt/assets 0.17), net margin ~21%, ROE ~24%, retained ~48c, sales growing; P/E 41.
7. **Casey's (CASY):** convenience stores with kitchens across the Midwest; ROE 19% every year (worst 16%), EPS +18%/yr
   (5y), 20c per $1 retained. P/E 36.5.
8. **Sprouts (SFM):** (Full study 2026-12-29: fair value $54.09, buy price $35.16, wait; see `../retail/SFM/research.md`.) ROE 31% (worst 24%), retained 40c, P/E 9 after falling 49% from its high. Same-store sales slowed from
   11.7% (Q1 2025) to 1.6% (Q4 2025) and the company guided to falling same-store sales for 2026 [Reference: Grocery Dive,
   2026-02-25]. **Closest to a buy price on the numbers**, but the deep dive must decide whether normal earnings are nearer
   2023's ($2.50) or 2025's ($5.30). [Inference]
9. **National Beverage (FIZZ):** LaCroix; ROE 45% (worst 33%), never a loss, low debt, P/E 20. But the retained proxy is
   only 3c over 5 years (it pays most profit out as specials) and the founder controls ~75% of shares. [Fact: Webull;
   control Inference from float, check proxy]
10. **Ingredion (INGR):** starches and sweeteners, steadier than its peers (net margin 7%, ROE 15%, retained 25c over 5y);
    P/E 9.7 and 29% below its high. A commodity-adjacent business, so it needs a 35–40% margin of safety. Second closest
    to a buy price. [Inference]

**Watch later (good, but not first):** WMT (great, P/E 47), MO (cigarettes only, P/E 16, yield 5.8%, negative equity),
HSY (cocoa hit, P/E 21, 27% below high), CL, CHD, KMB (one-off gains in TTM EPS), MDLZ, COKE (bottler, EPS +33%/yr but
negative equity and debt), BJ (ROE 49% on thin equity), DG, PSMT, IPAR, TR, JBSS, KR, ELF, COCO, MKC (TTM EPS includes a
one-off gain).

**Not now (losses, heavy debt from deals, falling volumes, or other issues):** KHC, CAG, SJM, GIS (FY2026 loss), CPB, FLO
(shares −61% from high, dividend cut in 2026 to pay down debt [Reference: Yahoo Finance, 2026-05-23]), HRL, TSN, ADM, POST,
LW, BRBR, SMPL, VITL (−74%), FRPT, LWAY, TAP, STZ, SAM, CELH, EL, NUS, HLF, EPC, ENR, SPB, DLTR, ACI, TPB (−62%), regional
grocers IMKTA, WMK, VLGEA, NGVC (low returns on capital, family control).

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| KO, PG, PEP, PM, COST, MNST, CASY, SFM, FIZZ, INGR | queued for deep dives (research queue rows 60a–60j, owner Duet) | | |

Sources: [Supermarket Perimeter, "Food industry outlook improves little for 2026"](https://www.supermarketperimeter.com/articles/13778-food-industry-outlook-improves-little-for-2026);
[Grocery Dive on Sprouts](https://www.grocerydive.com/news/sprouts-farmers-market-grocery-same-store-sales-share-price-declines/813086/);
[Yahoo Finance on Flowers Foods](https://finance.yahoo.com/markets/stocks/articles/flowers-foods-resets-nature-own-042116374.html).
