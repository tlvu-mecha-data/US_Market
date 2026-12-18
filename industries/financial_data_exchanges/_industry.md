# Industry: Exchanges, ratings and financial data

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-17
Valuation type: Operating (EV / owner earnings) for all names. None of them lends money; clearing houses hold members'
margin, but that is not the company's own capital.

> **Verdict in one paragraph.** This folder is five different businesses that all sell "trust and plumbing" to financial
> markets. **Futures and options exchanges** (CME, Cboe, ICE's energy side) own products that cannot be traded anywhere else,
> so they have real monopolies: CME earned a 62% operating margin and paid out almost all its profit, yet earnings per share
> still grew 14% a year (2020–2025). **Credit ratings** (Moody's, S&P Global) are a legal duopoly with 40%+ margins but swing
> with bond issuance. **Index providers** (MSCI, S&P Dow Jones) collect a slice of every passive fund. **Data terminals and
> research** (FactSet, Morningstar, S&P's Capital IQ) are where 2026's AI fear hit hardest. **Credit bureaus and scores**
> (Equifax, TransUnion, FICO) have good moats but poor returns on new capital (bureaus) or a regulator now cutting prices
> (FICO). The tailwind is confirmed for exchanges, ratings and indices (record volumes and issuance in 2026).
> **Deep dives: CME and Moody's first, then S&P Global and MSCI. Among the smaller growers: Tradeweb, Cboe and Broadridge.**
> FICO is a special case worth a later look. Equifax, TransUnion, FactSet and MIAX go to the too hard pile for now.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings.

## 1. Industry economics

### The five businesses in this folder

| Group | Companies | How they make money | What protects them |
|---|---|---|---|
| Futures and options exchanges | CME, CBOE, ICE (energy, Brent, NYSE), NDAQ (Nasdaq listings), MIAX | A fee per contract traded and cleared, plus market data sold to every trader | Each futures contract lives at one exchange and its own clearing house; open positions cannot move elsewhere. Cboe holds the only licence for S&P 500 index options (SPX) and owns VIX. |
| Bond and swap trading venues | TW (Tradeweb), MKTX (MarketAxess) | A fee per trade on electronic bond and swap trading | Liquidity: dealers and investors go where the others already are. Weaker than futures, because the same bond trades on several venues. |
| Credit ratings | MCO, SPGI | Issuers pay for a rating on each new bond and a yearly fee to keep it | Law and habit: many investors may only hold rated bonds and most issuers want two ratings, from the two biggest agencies. |
| Index and analytics | MSCI, SPGI (S&P Dow Jones), FICO scores, VRSK (insurance data) | Basis points on money tracking an index; licence fees; subscriptions | The index name is written into fund rules; a FICO score is written into lenders' processes; Verisk's insurance forms and loss data are the industry standard. |
| Data terminals, research, processing | FDS, MORN, SPGI (Capital IQ), BR (proxy and trade processing), EFX, TRU (credit bureaus) | Subscriptions per user; per-item processing fees; per-report fees | Workflow lock-in and proprietary data, but software and AI can copy the workflow part. |

[Inference from the companies' 10-K business descriptions.]

### Supply, demand and cycles

- **Exchanges like volatility.** Trading jumps when markets are nervous (rates, tariffs, war). CME's quarterly volume set a
  third-quarter record in 2026: 29.4M contracts a day, +16%; revenue $1.74B, +13% [Fact: CME 8-K, Q3 2026]. Cboe's options
  revenue rose 23% in the same quarter [Fact: Cboe Q3 2026 release]. The bad years are calm, low-rate years (2017, 2021 for
  futures), not recessions. [Inference]
- **Ratings follow bond issuance.** When rates jumped in 2022, issuance collapsed and Moody's earnings per share fell 37% in
  one year ($11.78 → $7.44) [Fact: SEC data], then recovered to $13.67 by 2025. The 2026 drivers are refinancing ($5 trillion of
  US and European debt due in four years, per Moody's), AI data-centre and power debt (about four times last year), and private
  credit (rated deals +40%) [Reference: Moody's Q3 2026 call].
- **Index fees follow stock markets.** MSCI and S&P Dow Jones earn basis points on ETF assets, so a 30% market fall cuts that
  revenue by roughly as much, with no cost saving. [Inference]
- **Credit bureaus follow lending, mostly mortgages.** Equifax and TransUnion called 2026 a "challenging US mortgage market"
  [Reference: Equifax Q3 2026 release]. ICE's mortgage software (bought as Ellie Mae and Black Knight for ~$22B in cash plus
  shares) grew only 4% in Q3 2026 with a 2% GAAP operating margin [Reference: HousingWire].

### What decides cost and competitive advantage

- Almost all costs are fixed (technology, staff), so each extra trade, rating or subscription is nearly pure profit. That is
  why the best names have 40–60% operating margins and need almost no capital: capital spending is 1–4% of revenue for the
  exchanges, ratings and index firms, but ~8–10% for the credit bureaus [Fact: SEC data, 5-year averages].
- **Vertical clearing is the deepest moat.** A futures position opened at CME must be closed at CME. US stocks, by contrast,
  trade on 16+ venues under SEC rules, so cash equity trading earns thin margins (Nasdaq, NYSE, Cboe all pay rebates to
  traders). This is why reported revenue for NDAQ, CBOE and ICE includes large "transaction-based expenses" passed back to
  traders, and their operating margin on reported revenue (25–38%) looks lower than it is on net revenue. [Inference]
- **The two ratings agencies and two big index providers are habits written into contracts and laws.** New entrants (Kroll,
  Fitch in ratings; Solactive and self-indexing by asset managers) win at the margin, mostly on price. [Inference]

### Regulation and policy that matter

- **Ratings:** SEC oversight of rating agencies (NRSROs). The 2008 crisis cost S&P $1.375B (DOJ and states, 2015) and Moody's
  $864M (2017) [Reference]. That memory is the main reputational risk.
- **Exchanges:** SEC (stocks, options) and CFTC (futures). Rule changes on market data fees, payment for order flow, 24-hour
  trading and new competitors (Cantor's FMX for Treasury futures, prediction markets) can shift share. CME now owns a stake in
  FanDuel's prediction-market business [Fact: CME Q3 2026 8-K footnote].
- **Credit scores:** on 28 September 2026 the regulator of Fannie Mae and Freddie Mac (FHFA, director Bill Pulte) put
  VantageScore (owned by the three bureaus) on the same pricing grid as FICO for mortgages. FICO shares fell ~25% that day and
  ~65% from their peak; Rocket Mortgage made VantageScore its preferred score; TransUnion promised VantageScore 4.0 at $0.99
  through 2028 [Reference: Motley Fool, 2026-09-29].
- **AI:** in February 2026 new AI agent tools for financial research set off a sell-off in information-services stocks; S&P
  Global lost about $40B of market value in ten days and gave a weak 2026 outlook [Reference: TIKR 2026-11-23, Investing.com].
  The parts at risk are desktop research and data screens (FactSet, Capital IQ ~6% of S&P revenue, Morningstar Direct); ratings,
  indices, exchange data and clearing are not replaced by a chatbot, because their value is the legal or contractual standard,
  not the information itself. [Inference]

### Tailwind or headwind for the next 10 years

**Tailwind, confirmed for exchanges, ratings and indices; neutral for credit bureaus and scores; headwind risk for desktop
data terminals.** [Inference]

- For: more debt to refinance and build (AI, power, private credit), more passive investing and ETFs, more retail options
  trading and risk management, more market data sold worldwide (CME market data revenue +20% in Q3 2026 [Fact: 8-K]).
- Against: AI copying research workflows; fee pressure on index licences; political pressure on scores and on exchange data
  fees; competition from new venues; a long calm market would cut trading volumes.
- Evidence it is still working in 2026: CME record Q3 revenue (+13%), Cboe net revenue +18% and guidance raised to "high teens"
  organic growth, Moody's ratings margin 64%, S&P Dow Jones Indices revenue +20% in Q3, Tradeweb revenue +19% in 2025
  [Fact/Reference: company Q3 2026 releases and FY2025 release].

## 2. Key metrics to compare companies in this industry

- Volume (contracts or trades a day) and revenue per contract: price power shows as stable or rising revenue per contract
- Recurring share of revenue (subscriptions, index fees, market data) vs transaction share
- Operating margin on **net** revenue for exchanges (after rebates)
- Retention of subscriptions (FactSet ASV retention >95%; Moody's Analytics ~99% recurring)
- ROE on start-of-year equity, but read with care: buybacks have made equity negative (MSCI, FICO, Verisk) and acquisitions
  paid in shares have made it huge (S&P Global after IHS Markit, CME after CBOT/NYMEX, ICE). The per-share retained test is the
  fairer measure here.
- Cash spent on acquisitions and what it earned

## 3. Peer table

USD millions. Source: SEC EDGAR companyfacts (10-K data), pulled 2026-12-17; prices and P/E from Webull, close 2026-12-17.
Script: `data/peer_metrics.py` → `data/peer_metrics_2026-12-17.csv` (one row per company) and `data/yearly_2026-12-17.csv`
(every year). Same definitions as the payments study:

- **ROE** = net income of year t ÷ equity at the end of year t−1. 5y = average of the last 5 fiscal years.
- **ROIC** = operating income × 0.78 ÷ (equity + debt − cash) at the start of the year, 5-year average.
- **Retained, company** = (net income last year − net income 5 years earlier) ÷ sum of (net income − dividends − net buybacks).
  "n/a" = paid out everything or more.
- **Retained, per share** = (EPS last − EPS 5 or 10 years earlier) ÷ sum of (EPS − dividends per share) in between. Dividends
  include special dividends. Hurdle for both: **≥ 20%**. Buybacks count as money kept, so buying back stock at 30× earnings
  scores badly here; that is intended (Buffett: buybacks only create value below intrinsic value).

### Exchanges and trading venues

| Ticker | Last FY | Revenue | Net income | Op. margin 5y | ROE 5y | Worst ROE 5y | ROIC 5y | Retained, company 5y | Retained, per share 5y | Retained, per share 10y | EPS growth 5y | CFO / NI | SBC / rev | Shares 5y | Net debt / EBITDA | Market value | P/E TTM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CME** | FY2025 | 6,521 | 4,072 | **62%** | 12%* | 10% | 11%* | n/a (paid out 96%) | n/a (paid out all) | n/a | **14%** | 1.0 | 1.5% | +0.5% | net cash | $110B | 25× |
| **CBOE** | FY2025 | 4,714† | 1,100 | 25%† | 18% | 6% | 17% | 37% ✅ | **29%** ✅ | **25%** ✅ | **20%** | 1.5 | 1.1% | −4% | net cash | $38B | 26× |
| ICE | FY2025 | 12,640† | 3,315 | 38%† | 12%* | 6% | 3%* | 17% ❌ | 12% ❌ | 12% ❌ | 9% | 1.4 | 1.9% | +4% | 3.1× | $97B | 24× |
| NDAQ | FY2025 | 8,262† | 1,788 | 26%† | 16% | 10% | 9% | 38% ✅ | 17% ❌ | 21% ✅ | 11% | 1.4 | 2.0% | +16% (Adenza) | 3.6× | $61B | 30× |
| **TW** | FY2025 | 2,052 | 813 | 38% | 9%‡ | 5% | 11%‡ | 44% ✅ | **28%** ✅ (2020–24) | listed 2019 | 18–34%‡ | 1.8 | 5.0% | +14%‡ | net cash | $28B | 28× |
| MKTX | FY2025 | 846 | 247 | 43% | 23% | 18% | 40% | n/a | −6% ❌ | 11% ❌ | −3% | 1.3 | 3.7% | −3% | net cash | $5.9B | 20× |
| MIAX | FY2025 | 1,364† | −70 | 4% | — | — | — | — | — | — | loss | — | 4.2% | IPO Aug 2025 | net cash | $3.8B | n/m |

### Ratings, indices and data

| Ticker | Last FY | Revenue | Net income | Op. margin 5y | ROE 5y | Worst ROE 5y | ROIC 5y | Retained, company 5y | Retained, per share 5y | Retained, per share 10y | EPS growth 5y | CFO / NI | SBC / rev | Shares 5y | Net debt / EBITDA | Market value | P/E TTM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MCO** | FY2025 | 7,718 | 2,459 | 40% | 77%§ | 50% | 28% | 36% ✅ | 12% ❌ | 15% ❌ | 8% | 1.2 | 3.0% | −5% | 1.2× | $80B | 28× |
| **SPGI** | FY2025 | 15,336 | 4,471 | 41% | 13% since 2023§ | 7% | — | n/a (paid out >100%) | 12% ❌ | 15% ❌ | 9% | 1.2 | 1.5% | +26% (IHS Markit) | 1.5× | $132B | 27× |
| **MSCI** | FY2025 | 3,134 | 1,202 | **54%** | equity negative§ | — | **42%** | n/a | **24%** ✅ | **26%** ✅ | 17% | 1.3 | 3.6% | −9% | 3.3× | $45B | 33× |
| VRSK | FY2025 | 3,073 | 908 | 45% | equity tiny§ | — | 23% | n/a | 11%¶ | 10%¶ | 9% | 1.4 | 1.8% | −15% | 1.6× | $26B | 31× |
| **BR** | FY2026 (Jun) | 7,477 | 1,124 | 16% | 35% | 30% | 15% | 59% ✅ | **30%** ✅ | **27%** ✅ | 16% | 1.3 | ~1% | −1% | 2.0× | $22B | 21× |
| FICO | FY2026 (Sep) | 2,535 | 835 | 45% | equity negative§ | — | **61%** | n/a | 20% ✅ | 22% ✅ | **22%** | 1.2 | 7.3% | −21% | 3.9× | $13.5B | 17× |
| FDS | FY2026 (Aug) | 2,476 | 533 | 30% | 33% | 24% | 24% | 32% ✅ | 9% ❌ | 8% ❌ | 7% | 1.4 | 3.4% | −5% | 1.3× | $10.4B | 20× |
| MORN | FY2025 | 2,446 | 374 | 16% | 17% | 5% | 16% | n/a | 19% ❌ (just under) | 18% ❌ | 11% | 2.0 | 2.3% | −2% | 0.8× | $8.2B | 19× |
| EFX | FY2025 | 6,074 | 660 | 20% | 17% | 13% | 10% | 10% ❌ | 6% ❌ | 8% ❌ | 5% | 1.9 | 1.3% | +1% | 2.7× | $19.5B | 27× |
| TRU | FY2025 | 4,576 | 455 | 15% | 15% | −5% | 6% | 7% ❌ | 6% ❌ | 14% ❌ | 5% | 1.6 | 3.2% | +2% | 3.0× | $13.4B | 17× |

\* CME's equity ($28.7B) is mostly goodwill and intangibles from buying CBOT and NYMEX in 2007–08 with shares; ICE's ($28.9B)
from paying ~$22B in cash for acquisitions since 2016 (NYSE, Ellie Mae, Black Knight) [Fact: SEC data]. CME's low ROE is old
purchase accounting; its tangible capital is near zero. ICE's low ROE is a real cost: it keeps paying for growth.
† NDAQ, CBOE, ICE and MIAX report revenue before rebates paid to traders. On net revenue Cboe's operating margin is roughly
55–60% [Inference, approximate].
‡ Tradeweb: equity is mostly goodwill pushed down from LSEG's purchase of Refinitiv, so ROE understates the business. FY2025 GAAP
profit includes a $271M gain on Canton Coin crypto holdings; adjusted EPS was $3.47 (+19%) vs GAAP $3.78 [Fact: TW FY2025
release]. The per-share test is therefore shown on 2020–2024 (EPS $0.88 → $2.33). The share count change reflects its
Up-C structure (LSEG's units), not staff dilution. TODO: need LSEG's exact voting and economic stake from the 2026 proxy.
§ Buybacks made equity tiny or negative (Moody's before 2019, MSCI, FICO, Verisk), so ROE means little; S&P Global's equity
jumped from $2B to $36B when it bought IHS Markit with shares in 2022, so its ROE fell from 300%+ to 7–13%. Use ROIC and the
per-share test for these.
¶ Verisk's EPS includes gains and losses on businesses sold in 2021–2023 (Wood Mackenzie, energy, financial services) and a
$2.35B AccuLynx purchase that it cancelled in December 2025 after a slow FTC review [Reference: Verisk 8-K 2025-12-29]. The
continuing insurance business is better than this test shows; it needs its own clean numbers.

## 4. Verdict: who is the best business here and why

### Great businesses (deep dive next, each in its own thread) — the big names first

1. **CME Group (CME)** — the best business in the folder. Owns the world's main interest-rate futures (Treasury, SOFR), the
   E-mini stock index futures, oil (WTI) and gold, with its own clearing house. 62% operating margin, revenue fell in only one of ten years (2021, −4%),
   and it pays out nearly all its profit (regular plus a yearly special dividend) while EPS still grew from $5.87 to $11.16
   (2020–2025) [Fact: SEC data]. That is growth with no capital, which is Buffett's ideal. Risks to study: volume after
   volatile years, the Cantor FMX challenge in Treasury futures, prediction markets and 24/7 crypto venues, Google Cloud move.
2. **Moody's (MCO)** — purest ratings business (ratings about half of revenue at a 64% margin; analytics 99% recurring)
   [Reference: Q3 2026 call]. Passes the company retained test (36%) but only 12–15% per share, because it buys back stock at
   25–35× earnings. Key questions: what is normal issuance (not 2021, not 2022)? How much does private credit add? Does AI help
   or hurt Moody's Analytics?
3. **S&P Global (SPGI)** — the twin of Moody's in ratings, plus S&P Dow Jones Indices (with CME as minority partner), Capital
   IQ and commodity data (Platts). Per-share test 12–15%: the 2022 IHS Markit deal issued ~26% more shares for a business that
   earns less than ratings, and the AI sell-off hit Capital IQ. Study with
   Moody's, like Visa with Mastercard: buy whichever falls further below its buy price. TODO: need the status of the Mobility
   spin-off.
4. **MSCI (MSCI)** — index fees on passive funds plus risk analytics. 54% margin, ROIC 42%, passes the per-share test (24–26%)
   with EPS growth of 17% a year. Equity is negative from debt-funded buybacks (net debt 3.3× EBITDA), which is the main thing
   to check, along with fee pressure from big asset managers and the ESG business. Dearest name at 33×.

### Smaller and mid-size growers (Murphy's preferred hunting ground) — deep dive after the big four

5. **Tradeweb (TW)** — electronic trading of Treasuries, swaps and corporate bonds. Revenue +18% a year (2020–2025), operating
   income tripled ($263M → $835M), net cash, passes the retained test (28% per share, 2020–2024). It is winning share from
   MarketAxess in high-grade credit. Questions: control by LSEG, the 2025 crypto-coin gain, SBC 5% of revenue.
6. **Cboe (CBOE)** — owns SPX options and VIX, the products growing fastest with retail and short-dated options. EPS
   $4.27 → $10.42 (2020–2025), passes the per-share test (29%), net cash. Past mistakes: a crypto exchange bought and written off
   in 2022 and foreign stock exchanges now being sold (Australia sold to TMX in July 2026 [Fact: Q3 2026 release]). The new
   focus could make it simpler and better.
7. **Broadridge (BR)** — processes proxy votes and shareholder mail for almost every US broker, plus trade processing for
   banks. Lower margin (16%) but steady, passes both retained tests best in the folder (30% per share, 59% company basis), P/E
   21×. Question: how much of the proxy fee is set by regulators, and how safe is it from digital delivery?

### Special case: great business, policy shock (watch; deep dive once the dust settles)

- **FICO** — the best capital returns here (ROIC 61%, EPS $7.90 → $36.32 in six years, shares −21%) came from raising the
  price of mortgage scores many times over. In September 2026 the mortgage regulator put VantageScore on equal terms and Rocket
  Mortgage switched. The stock is at 17× after a 65% fall. Whether this is a bargain depends on how much mortgage pricing FICO
  loses, which nobody can know yet. Revisit after two quarters of FY2027 results (scores revenue by segment). [Inference]
  Deep dive done 2026-12-18 at Murphy's request ([FICO/research.md](FICO/research.md)): **Watch at $209**, high risk. Mortgage
  is ~$850M of revenue and ~60% of operating profit; base case assumes a 25% mortgage revenue reset (intrinsic $410), bear
  −50% ($261). The price ($633) still assumes FY2026 mortgage profit holds.

### Watch, not now

- **ICE** — great energy futures (Brent, European gas) and NYSE, but it keeps buying growth: ~$22B of cash acquisitions since
  2016, a mortgage software arm earning a 2% GAAP margin, retained test 12% per share. Watch for the mortgage arm's returns.
  Deep dive done 2026-12-18 ([ICE/research.md](ICE/research.md)): Watch at $52; it agreed in July 2026 to buy MarketAxess
  for $6.0B in cash.
- **Nasdaq (NDAQ)** — turning into a software company (Adenza, Verafin); per-share test 17% (5y) / 21% (10y), shares +16% from
  the Adenza deal, debt 3.6× EBITDA, P/E 30×. Deep dive 2026-12-18: Watch at $34 (intrinsic $50, EV/OE 38×); per-share
  retained test 17¢ GAAP / 14¢ non-GAAP 2020–25, so the Adenza payback is still not visible; see [NDAQ/research.md](NDAQ/research.md).
- **Verisk (VRSK)** — insurance-data near monopoly with 45% margins. Deep dive 2026-12-17 ([research](VRSK/research.md)):
  Watch at $67; continuing business clean, but retained test fails ($0.09–0.15) and a Delaware court order (upheld Oct 2026)
  makes it keep pursuing the $2.35B AccuLynx purchase if the FTC clears it.
- **Morningstar (MORN)** — honest, family-controlled; but per-share test 18–19% (just under the hurdle) and
  its research/data products face the same AI threat as FactSet. Deep dive 2026-12-18: **Watch at $98** (PitchBook growth
  down to +4.6% organic in 9M 2026; see [MORN/research.md](MORN/research.md)).
- **MarketAxess (MKTX)** — still a 40%+ margin, net-cash business, but losing US high-grade share to Tradeweb (17.4% vs 18.3% a
  year earlier, Q3 2026) and EPS has fallen since 2020 ($7.85 → $6.64). A small cap Murphy might like, but not until share
  stabilises.

### Too hard pile (reasons in `portfolio/too_hard.md`)

| Ticker | Reason group | Short reason |
|---|---|---|
| EFX | poor returns on capital / regulation | 2017 data breach of ~147M people [Reference]; retained test 6–8% per share; capital spending ~10% of revenue for a decade; mortgage-dependent; caught in the FICO/VantageScore fight. |
| TRU | leverage / poor returns | Net debt 3.0× EBITDA, 2023 net loss of $206M [Fact: SEC data], retained test 6% (5y); price war in scores (VantageScore at $0.99). |
| FDS | technology disruption | AI research agents threaten the core terminal; EPS fell in FY2026 ($15.55 → $14.57) and FY2027 guidance came in below forecasts; retained test 8–9%. Can't predict 2031 earnings. |
| MIAX | unpredictable cash flow | Listed August 2025, loss in FY2025, profits so far include one-off gains (sale of MIAXdx, crypto tokens); options fees under pressure. Too young to judge. |

### What the industry teaches (for later industries)

- The best moat is a product that can only be traded, cleared or quoted in one place (CME futures, SPX options, an index name,
  a rating required by law). Information alone, which AI can rebuild, is a weaker moat than it looked in 2021.
- Share-funded mergers (SPGI–IHS Markit, NDAQ–Adenza) and cash-funded ones (ICE) both show up as a weak per-share retained test
  even when the core business is excellent. The test is doing its job: it shows that the shareholder got little for what the
  company kept or issued.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| CME | **Watch** (deep dive 2026-12-17; intrinsic $192) | $134 | [CME/research.md](CME/research.md) |
| MCO | **Watch** (deep dive 2026-12-17; EV/OE 39×, price ~3× buy price) | $152 | [research](MCO/research.md) |
| SPGI | **Watch** (deep dive 2026-12-17; EV/OE 34×, price ~2.7× buy price; Mobility spun off Jul 2026, Capital IQ under review) | $169 | [research](SPGI/research.md) |
| MSCI | **Watch** (deep dive 2026-12-17; EV/OE 45×, price ~3.5× buy price; debt 3.2× EBITDA, BlackRock 10.8% of revenue) | $182 | [research](MSCI/research.md) |
| TW | **Watch** (deep dive 2026-12-17; EV/OE 40×, price ~2.6× buy price; Trumid purchase H1 2027, LSEG controls 89.9% of votes) | $47 | [research](TW/research.md) |
| CBOE | **Watch** (deep dive 2026-12-17; intrinsic $210, EV/OE 34×, price ~2.5× buy price; S&P licence extended to 2051) | $147 | [research](CBOE/research.md) |
| BR | **Watch** (deep dive 2026-12-17; intrinsic $139) | $94 | [BR/research.md](BR/research.md) |
| VRSK | **Watch** (deep dive 2026-12-17; intrinsic $103, EV/OE 34.5×, price ~3.1× buy price; retained test fails; AccuLynx court order) | $67 | [research](VRSK/research.md) |
| MORN | **Watch** (deep dive 2026-12-18; intrinsic $151, EV/OE 24×, price ~2.3× buy price; PitchBook slowed to +4.6%, debt-funded buybacks) | $98 | [research](MORN/research.md) |
| FICO | **Watch** (deep dive 2026-12-18; intrinsic $410, bear $261, EV/OE 22× before interest, price ~3× buy price; mortgage ~60% of operating profit now contested by VantageScore, debt 3.3×; filed under software in the map) | $209 | [research](FICO/research.md) |
| ICE | **Watch** (deep dive 2026-12-18; intrinsic $87, EV/OE 29× before interest, price ~3.3× buy price; MarketAxess $6.0B cash deal closing Q1 2027, retained test 12c fails) | $52 | [research](ICE/research.md) |
| NDAQ | **Watch** (deep dive 2026-12-18; intrinsic $50, EV/OE 38×, price ~3.2× buy price; retained test fails per share after Adenza, debt ~2.4× EBITDA) | $34 | [research](NDAQ/research.md) |
| MKTX | Watch, not now (filed under asset_managers_brokers; being bought by ICE) | — | this file |
| EFX, TRU, FDS, MIAX | Too hard (MIAX filed under asset_managers_brokers) | — | `portfolio/too_hard.md` |

Note for the industry map: TW, MKTX, MIAX (now in `asset_managers_brokers`) and FICO (now in `software`) belong in this
folder by what they do. Suggest moving them with hand fixes in `screen/industry_overrides.csv`.

## Sources

- SEC EDGAR companyfacts and companyconcept APIs (data.sec.gov), 10-K facts for all 17 companies, pulled 2026-12-17.
- Webull: prices, market values and trailing EPS, close 2026-12-17.
- [CME Group Q3 2026 results (press release, 2026-10-21)](https://www.cmegroup.com/media-room/press-releases/2026/10/21/cme_group_inc_reportshighestq3revenueonrecordforq32026.html)
- [Cboe Q3 2026 results (via Finviz)](https://finviz.com/news/412485/cboe-global-markets-reports-results-for-third-quarter-2026)
- [Moody's Q3 2026 earnings call (via Webull)](https://www.webull.com/news/15786445438331904)
- [TIKR: Ackman, AI fears and S&P Global (2026-11-23)](https://www.tikr.com/blog/bill-ackman-says-ai-fears-hit-a-single-digit-slice-of-sp-global-heres-what-drives-the-rest)
- [Investing.com: S&P Global shares fall on weak 2026 forecast, AI concerns](https://www.investing.com/news/economy-news/sp-global-forecasts-2026-profit-below-estimates-shares-plunge-4496477)
- [Motley Fool: why Fair Isaac plunged (2026-09-29)](https://www.fool.com/investing/2026/09/29/why-fair-isaac-corporation-plunged-today/)
- [Finviz: FICO after mortgage pricing change](https://finviz.com/news/397031/fair-issac-stock-crumbles-after-mortgage-pricing-monopoly-ends)
- [Finviz: FactSet FY2027 guidance](https://finviz.com/news/397092/factset-shares-fall-35-as-fiscal-2027-guidance-comes-in-below-expectations)
- [Tradeweb FY2025 results (BusinessWire, 2026-02-03)](https://www.businesswire.com/news/home/20260203654712/en/tradeweb-reports-fourth-quarter-and-full-year-2025-financial-results/)
- [MarketAxess Q3 2026 results](https://www.morningstar.com/news/business-wire/20261022207701/marketaxess-reports-third-quarter-2026-financial-results)
- [HousingWire: ICE mortgage tech Q3 2026](https://www.housingwire.com/articles/ice-mortgage-tech-q3-revenue/)
- [MIAX Q3 2026 results (via Finviz)](https://finviz.com/news/412072/miami-international-holdings-reports-third-quarter-2026-results)
- [Verisk ends effort to acquire AccuLynx (2025-12-29)](https://www.nasdaq.com/press-release/verisk-ends-effort-acquire-acculynx-2025-12-29)
- [Equifax Q3 2026 results](https://finviz.com/news/404349/equifax-delivers-strong-10-revenue-growth-in-third-quarter-2026-driven-by-8-diversified-markets-revenue-growth-despite-challenging-us-mortgage-market-returns-158-million-cash-to-shareholders)
