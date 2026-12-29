# Industry: Internet platforms

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-18
Valuation type: Operating (EV / owner earnings). Stock pay is a cost; investment gains excluded; AI capex judged separately.

> **Verdict in one paragraph.** The internet giants are some of the best businesses ever built (Alphabet and Meta: 30–40%
> operating margins, ROIC 44–47%, retained earnings test 17–63c), and online travel has quietly become a great business too
> (Booking: 33% margin). But **2025–26 changed the shape of Big Tech**: Alphabet, Meta and Amazon now spend $100–250B a year
> each on AI data centres, 3–6× their depreciation, and Alphabet's debt rose from $49B to $125B in 2026 [Fact: SEC 10-Q tags].
> Whether that spending earns a good return is unknowable today; we value them treating it as growth (generous) and still find
> them fully priced (Alphabet ~2%, Meta ~1% a year expected). **The best value is Booking (~11% a year expected, price $152,
> buy price $103, redone 2026-12-29) and CarGurus (~13%, buy $25).** Yelp is the cheapest on paper (6× owner earnings) but its ad clicks are
> shrinking as AI answers replace local search, so it goes to the too hard pile. The wind: **tailwind** for search/ads, cloud,
> travel marketplaces; **headwind** for sites whose traffic depends on Google search (Yelp, TripAdvisor, Cars.com).

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-18 by `data/peer_metrics.py` (29 companies) and `data/latest_quarter.py`;
> prices Webull close 2026-12-17. Booking per-share figures after its 25-for-1 split (2026) [Reference: AOL/Motley Fool].
> Foreign filers (BABA, PDD, SE, TCOM, BIDU) file 20-Fs without full XBRL and are left out.

## 1. Industry economics

| Group | Companies | How they make money | Moat |
|---|---|---|---|
| Search, social, video ads | GOOGL, META, PINS, SNAP, RDDT | Advertising | Network effects, data, attention; scale in ad auctions |
| E-commerce and cloud | AMZN, MELI, EBAY, ETSY | Retail margin, seller fees, ads, cloud (AWS), payments and credit (MELI) | Logistics scale, Prime, AWS switching costs |
| Travel and local marketplaces | BKNG, EXPE, ABNB, TRIP, YELP | Commission per booking, ads | Two-sided networks (hotels and travellers), direct traffic, loyalty |
| Vertical marketplaces | CARG, CARS, ZG, CSGP, UPWK | Subscriptions from dealers, agents | Most traffic in the niche |
| Mobility and delivery | UBER, DASH | Take rate on rides and orders | Density of drivers and riders |
| Ad tech | APP, TTD, MGNI | Share of ad spend | Data and algorithms; changes fast |

- **What decides winners:** direct traffic (people who come without paying Google) and two-sided networks. Booking gets most
  bookings direct or via its app and earns 33% margins; Expedia 13%; TripAdvisor and Yelp depend on Google traffic and
  shrink. [Fact: SEC margins; Inference for the cause]
- **AI changes two things:** (1) Big Tech must spend enormous capital to stay in front (capex/revenue 13–25% vs ~5–10% before
  2023 [Fact: SEC peer table]); (2) AI answers inside search reduce clicks to other websites [Reference: Yelp Q3 2026 paid
  clicks −8%].
- **Regulation:** Google lost US search and ad-tech antitrust cases (2024–25) with remedies still being set [Reference];
  Booking faces EU (DMA) and US FTC pricing rules [Reference: StockTitan Q3 2026]. Airbnb faces city short-stay bans.

## 2. Key metrics

Revenue growth, GAAP operating margin, capex / revenue and capex / D&A (new), SBC / revenue, share count, retained earnings
test, direct traffic share (TODO per company).

## 3. Peer table

USD millions unless noted; SEC EDGAR 10-K data pulled 2026-12-18 (`data/peer_metrics_2026-12-18.csv`). "—" = not
meaningful (negative equity, losses, missing tags). Market cap = Webull close 2026-12-17 × latest diluted shares.

| Ticker | Mkt cap $B | Revenue FY | Revenue growth 5y/yr | Op margin 5y | Op margin last FY | ROIC 5y | ROE 5y (start eq.) | $ per $1 retained, company 5y | $ per $1 retained, per share 5y | Capex / revenue 5y | SBC / revenue | Share count 5y | P/E last FY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GOOGL | 3423 | 402,836 | 17% | 30% | 32% | 47% | 33% | 0.63 | 0.24 | 15% | 6% | — | 26 |
| AMZN | 2809 | 716,924 | 13% | 8% | 11% | 26% | 22% | 0.29 | 0.27 | 13% | 3% | 6% | 36 |
| META | 1812 | 200,966 | 19% | 37% | 41% | 44% | 31% | 0.48 | 0.17 | 25% | 10% | -11% | 30 |
| APP | 154 | 5,481 | 30% | 43% | 76% | 29% | 84% | — | 0.68 | 0% | 4% | -0% | 46 |
| UBER | 125 | 52,017 | 36% | 2% | 11% | 2% | 19% | 3.84 | 1.65 | 1% | 4% | 21% | 12 |
| BKNG | 121 | 26,917 | 32% | 30% | 33% | -81% | -24% | — | 0.34 | 2% | — | -21% | 22 |
| ABNB | 114 | 12,241 | 29% | 19% | 21% | 240% | 35% | — | — | 0% | 13% | 1% | — |
| DASH | 75 | 13,717 | 37% | -3% | 5% | 27% | -7% | — | — | 2% | 8% | 31% | 80 |
| MELI | 73 | 28,893 | 49% | 12% | 11% | -115% | 40% | 0.33 | 0.37 | 5% | — | 2% | 37 |
| EBAY | 47 | 11,100 | 5% | 23% | 21% | 18% | 99% | — | -0.13 | 5% | 5% | -35% | 23 |
| EXPE | 31 | 14,733 | 23% | 9% | 13% | 21% | 43% | — | 1.26 | 6% | 3% | -7% | 24 |
| RDDT | 20 | 2,203 | 27% | -6% | 20% | 53% | 55% | 8.93 | — | 1% | 16% | 44% | 38 |
| PINS | 14 | 4,222 | 20% | 4% | 8% | 11% | 16% | 1.07 | 0.23 | 1% | 21% | 15% | 33 |
| CSGP | 13 | 3,247 | 14% | 9% | -2% | 6% | 4% | -0.15 | -0.19 | 9% | 6% | 10% | 1521 |
| MTCH | 11 | 3,487 | 8% | 24% | 25% | 25% | -832% | — | 0.22 | 2% | 7% | 3% | 18 |
| SNAP | 9 | 5,931 | 19% | -20% | -9% | 27% | -32% | — | — | 3% | 17% | 16% | — |
| ETSY | 9 | 2,884 | 11% | 6% | 9% | 75% | -35% | — | -0.33 | 0% | 8% | -9% | 53 |
| TTD | 7 | 2,896 | 28% | 14% | 20% | 30% | 12% | — | 0.17 | 5% | 17% | 1% | 16 |
| ZG | 7 | 2,583 | 10% | -3% | -1% | -2% | -4% | — | — | 6% | 15% | 10% | 305 |
| MGNI | 5 | 714 | 26% | -7% | 14% | -5% | -3% | — | — | 6% | 11% | 59% | 35 |
| GRND | 3 | 440 | 25% | 23% | 29% | 37% | -184% | — | — | 0% | 12% | 28% | 40 |
| WIX | 3 | 1,993 | 15% | -7% | 0% | 34% | -133% | — | — | 0% | — | 6% | 65 |
| CARG | 3 | 907 | 10% | 16% | 27% | 50% | 17% | — | — | 2% | 6% | -12% | 21 |
| YELP | 1 | 1,465 | 11% | 8% | 13% | 24% | 12% | — | 0.39 | 3% | 9% | -11% | 8 |
| EVER | 1 | 693 | 15% | -0% | 8% | 8% | 2% | 3.90 | 5.74 | 1% | 4% | 138043% | 11 |
| UPWK | 1 | 788 | 16% | 1% | 16% | -6% | 8% | — | 0.80 | 0% | 8% | 18% | 8 |
| TRIP | 1 | 1,891 | 26% | 3% | 4% | 7% | -2% | — | — | 4% | 6% | -3% | 24 |
| CARS | 1 | 723 | 6% | 8% | 8% | 5% | 10% | — | 3.79 | 0% | 4% | -6% | 40 |
| SABR | 1 | 2,771 | 16% | -3% | 11% | -1% | -38% | — | — | 3% | 2% | 35% | 1 |

## 4. Who passes

| Group | Names | Why |
|---|---|---|
| **Deep dives done (Watch)** | Big: GOOGL, META, AMZN, BKNG, ABNB. Mid/small: MELI, EXPE, CARG | High ROIC, GAAP-profitable, strong networks |
| **Watch, not now** | EBAY (no growth, retained test fails), APP (76% margin, very new model; reported SEC scrutiny of data practices 2025 [Reference]), UBER (profit only since 2023, 2025 profit boosted by tax benefit), DASH, RDDT, MTCH, PINS | Too short a record of real profit, or no growth |
| **Too hard** | YELP, TRIP, SNAP, TTD, ZG, CSGP, WIX, SABR, CARS, UPWK, ETSY, MGNI, EVER, GRND | Traffic falling to AI search (YELP, TRIP, CARS), losses (SNAP, ZG, WIX), collapse in growth (TTD −64% in a year), debt (SABR), negative equity and falling buyers (ETSY), share-count growth (MGNI) |

## 5. Deep-dive results (2026-12-18)

| Ticker | Price | Normal OE ($m) | EV/OE | Intrinsic | 20%-a-year price | **Buy price** | Expected return now |
|---|---|---|---|---|---|---|---|
| GOOGL | $279.92 | 112000 | 29.8x | $209.39 | $136.20 | **$136.20** | 2.1% |
| META | $703.80 | 60000 | 30.4x | $481.29 | $308.10 | **$308.10** | 0.8% |
| AMZN | $259.43 | 66000 | 44.4x | $124.43 | $73.28 | **$73.28** | -6.4% |
| BKNG (redone 2026-12-29) | $151.58 | 7776 | 16.1x | $170.25 | $103.26 | **$103.26** | 11.1% |
| ABNB | $182.45 | 2350 | 44.3x | $92.07 | $63.99 | **$63.99** | -7.0% |
| MELI | $1,445.32 | 2900 | 28.0x | $1,344.33 | $680.10 | **$680.10** | 4.9% |
| EXPE | $233.66 | 1690 | 19.5x | $205.86 | $102.04 | **$102.04** | 3.5% |
| CARG (redone 2026-12-29) | $32.74 | 187 | 15.2x | $33.77 | $20.42 | **$20.42** | 7.0% |
| YELP (too hard) | $17.99 | 139 | 6.4x | — | — | reference $16.59 (shrinking case) | 17% if it only shrinks 2%/yr |

MELI gets 40% margin of safety (Latin American currencies, credit book). Yelp's line is a reference only.

## 6. Method notes and guesses

- **AI capex rule (all three giants):** maintenance capex = 1.1× D&A; everything above is growth. If even half of the excess is
  needed just to keep up, owner earnings fall ~35% (GOOGL), ~60% (META) or more than 100% (AMZN). This is the biggest
  uncertainty in the study; recheck after each 10-K.
- Investment gains (Alphabet's and Amazon's AI start-up stakes) excluded from owner earnings; Amazon's ~$99B of leases not
  deducted (TODO).
- Booking and Expedia: part of cash backs customer prepayments, so $6B and $5B of cash are treated as needed [Guess]. Booking redone 2026-12-29: $6.45B of guests' prepaid money plus $1.47B of unpaid fines [Fact: 10-Q].
- 2026-12-29 (CARG full deep dive): split a listings site's growth into customers and price. CarGurus' US dealer count is the same as in 2019, so all growth is price, and adjusted EBITDA hides about $52M of stock pay. Capital One's $17-a-share offer for Cars.com (Dec 21, 2026) is about 6.3x adjusted EBITDA [our estimate], a market test for the group: use it when CARS, ZG or CSGP are looked at again.
- 2026-12-29 (BKNG full deep dive): reported profit of the last 12 months held a one-off $1.0B US regulator charge, so 'last 12 months x (1 - tax)' was too low; check one-offs in both directions. Interest earned on guests' prepaid money ($807M) is not normal profit. Booking's marketing is 4.4% of bookings and Expedia's 6.4%: use direct share and this ratio to see AI or Google damage early. European hotels' damage claims (2004-2024) name Booking; check whether Expedia has the same exposure.
