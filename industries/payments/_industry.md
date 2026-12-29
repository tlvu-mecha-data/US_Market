# Industry: Payments and card networks

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: tailwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-17
Valuation type: Operating (EV / owner earnings). Exception: American Express is a lender too, value it as financial (P/B and ROE).

> **Verdict in one paragraph.** Payments is really three businesses that look alike from far away. **Card networks** (Visa,
> Mastercard) are toll roads: they never lend, need almost no capital, and earned 40–60% ROE on start-of-year equity for a
> decade (Mastercard far higher because buybacks shrank its equity). **Closed-loop issuers** (American Express) earn 30–35%
> ROE but carry credit risk. **Processors and fintechs** (Fiserv, FIS, Global Payments, PayPal, Block, Toast, …) fight on
> price, buy each other with debt, and most earned 2–20% ROE with large goodwill write-downs. The tailwind (cash moving to
> cards and digital) is real, but nearly all of the profit from it lands at the networks. **Deep dives: Visa and Mastercard
> first, American Express second.** Everything else goes to watch or the too hard pile for now.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party, not
> verified in filings.

## 1. Industry economics

### How the money flows (a $100 card purchase in the US)

```
Shopper ── pays $100 ──> Merchant ── gets ~$97.5–98.5 from ──> Acquirer / processor (Fiserv, Global Payments, Stripe, Toast…)
                                                                   │  keeps its markup (~0.2–0.6% for small merchants, far less for big ones)
                                                                   ▼
                                    Card network (Visa / Mastercard)  keeps ~0.10–0.15% in network fees
                                                                   │
                                                                   ▼
                                    Issuing bank (Chase, Citi, …)     keeps interchange ~1.5–2.5%, carries credit risk and rewards cost
```

[Inference from public fee schedules; rough US averages, Europe is much lower because interchange is capped at 0.2–0.3%.]

- **Card networks** (V, MA) earn a tiny fee on a huge volume: Visa handled ~$16+ trillion of payments volume in FY2026
  [Reference: Visa FY2026 results]. They run the rules and the switch; banks carry the credit risk; merchants and processors do
  the selling. Revenue grows with nominal spending (inflation + real growth + cash-to-card shift) plus cross-border travel
  (the most profitable part) plus "value-added services" (fraud, data, tokenisation).
- **Closed-loop** (AXP) is network + issuer + acquirer in one. It earns the merchant fee, card fees and interest on loans, so it
  looks like a bank with a premium brand.
- **Merchant acquirers / processors** (FISV, GPN, FIS, FOUR, TOST, XYZ's Square) sell the terminal and the merchant account.
  Revenue is a slice of volume, but the slice shrinks every year as merchants shop around. Scale and software that the
  merchant runs its business on (Clover, Toast POS) are the only defences.
- **Wallets and fintech** (PYPL, XYZ's Cash App, AFRM, CRCL) mostly ride on top of the networks. Their margins depend on
  funding mix (balance vs card), credit losses (BNPL, Cash App Borrow) or interest rates (Circle earns the interest on
  stablecoin reserves).
- **Business payments** (CPAY, PAYO, FLYW) and **money transfer** (WU, EEFT's Ria) are niches with their own economics: fleet
  card fees, FX spreads, ATM fees.

### Supply, demand and cycles

- Demand = consumer and business spending in dollars. It falls only in deep recessions (Visa and Mastercard revenue fell
  ~5–9% in 2020 and recovered within a year [Fact: SEC data]). Inflation helps the networks because fees are a percent of value.
- Cross-border travel is the cyclical part (it collapsed in 2020).
- Credit risk sits with issuers (banks, AXP, Affirm, Cash App lending), not with V/MA. That is the main reason the networks are
  steadier than everyone else in this folder.

### What decides cost and competitive advantage

- **Two-sided network effect (V, MA, AXP):** shoppers carry the card because merchants take it, and merchants take it because
  shoppers carry it. Discover, a well-funded challenger, never broke out in 40 years and was finally sold to Capital One
  [Inference]. This is the strongest moat in the folder.
- **Scale and switching costs (processors):** banks rarely change their core processor (FIS, Fiserv); merchants change acquirer
  often. So the bank-tech side has sticky revenue but little growth, the merchant side has growth but price competition.
- **Software lock-in (Toast, Clover, Square):** if the POS runs the restaurant, the payment margin is protected. Young and not
  proven through a cycle.

### Regulation and policy that matter

- **Interchange and network fees:** the merchant class action settlement (approved by the court in June 2026, appeal
  expected, may not be final until 2029) cuts US interchange and lets merchants steer to cheaper cards [Reference: American
  Banker, 2026-06-10]. Interchange is mostly the banks' money, so the direct hit to V/MA is small; the risk is rules that force
  routing choice on credit cards (the Credit Card Competition Act keeps coming back in Congress).
- **Antitrust:** the US DOJ sued Visa in September 2024 for monopolising debit; the case is still in discovery [Reference:
  DOJ press release; Payments Dive]. A loss could lower Visa's US debit pricing.
- **Real-time bank payments:** Pix in Brazil and UPI in India took most small payments away from cards in a few years,
  because the central bank built a free rail. FedNow in the US has little traction so far. [Inference] This is the biggest
  long-term risk to the networks, mostly outside the US.
- **Stablecoins:** the GENIUS Act (July 2025) created a legal path for dollar stablecoins. So far Visa and Mastercard are
  partners (settlement in USDC, stablecoin-linked cards), not victims. Circle earns interest on reserves, so its profit moves
  with short-term rates. [Reference]
- **Consumer protection:** fee and fraud cases have hit the fintech side (Corpay/FleetCor FTC case, Block's Cash App
  settlements). See section 5.

### Tailwind or headwind for the next 10 years

**Tailwind for the networks, neutral to headwind for most processors.** [Inference]

- For: cash and cheques still ~15–20% of world consumer spending; e-commerce, tap-to-pay, B2B payments (an unbuilt market
  several times the consumer one) and cross-border travel keep growing; agentic AI shopping needs tokenised, fraud-safe
  credentials, which the networks already sell.
- Against: government-built instant payment rails (the real disruptor outside the US), fee regulation and litigation, and
  big tech wallets that sit between the shopper and the card.
- Evidence it is still working: Visa FY2026 net revenue +15% (its fastest in 15 years, excluding the post-COVID rebound),
  cross-border volume +14% in the September quarter, processed transactions +10% [Reference: Digital Transactions,
  2026-10-28]. Mastercard revenue grew 12% a year from 2019 to 2025 [Fact: SEC data].

## 2. Key metrics to compare companies in this industry

- Payments volume growth and processed transactions (real usage, not price)
- Take rate (net revenue ÷ volume): stable or rising means pricing power; falling means the slice is being competed away
- Cross-border share of revenue (highest margin, most cyclical)
- Operating margin and how it held in 2020
- ROE on start-of-year equity, and return on tangible capital where buybacks or acquisitions distort equity
- Goodwill ÷ equity and past write-downs (the processor industry's history is debt-funded mergers that were written down)
- SBC ÷ revenue and share count change (fintechs pay staff in shares)
- Credit losses (only for lenders: AXP, AFRM, XYZ)

## 3. Peer table

USD millions. Source: SEC EDGAR companyfacts (10-K data), pulled 2026-12-17; prices from Webull on 2026-12-17.
Script output: `data/peer_metrics_2026-12-17.csv`.

- **ROE** = net income of year t ÷ equity at the end of year t−1 (start of year). 5y = average of the last 5 fiscal years.
- **Return on retained (company)** = (net income last year − net income 5 years earlier) ÷ sum of retained earnings in between,
  where retained = net income − dividends − net buybacks (the repo's rule, `methodology/08_buffett_letter_lessons.md`).
  "n/a" means the company paid out everything or more (fine: nothing left to waste).
- **Return on retained (per share)** = (EPS last − EPS 5 years earlier) ÷ sum of (EPS − dividends per share) in between.
  This treats buybacks as money kept and reinvested in the company's own shares, so it is the fair test for heavy buyers.
  Hurdle for both: **≥ 20%**.

| Ticker | Last FY | Revenue | Net income | Op. margin 5y | ROE 5y | ROE 10y | Worst ROE 5y | Retained, company 5y | Retained, per share 5y | CFO / NI 5y | SBC / rev | Shares 5y | Goodwill | Equity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V** | FY2026 (Sep) | 45,903 | 23,504 | 63% | 51% | 41% | 40% | n/a (paid out all) | **21%** ✅ | 1.1 | 2% | −14% | 20,801 | 36,111 |
| **MA** | FY2025 | 32,791 | 14,968 | 55% | 173%* | 137%* | 136%* | n/a (paid out 98%) | **23%** ✅ | 1.1 | 2% | −10% | 9,560 | 7,737 |
| **AXP** | FY2025 | 41,304 | 10,833 | (bank) | 35% | 30% | 34% | **104%** ✅ | **30%** ✅ | 1.9 | 1% | −14% | 4,872 | 33,474 |
| CPAY | FY2025 | 4,528 | 1,070 | 44% | 31% | 27% | 25% | n/a | 12% ❌ | 1.5 | 2% | −18% | 7,565 | 3,884 |
| PYPL | FY2025 | 33,172 | 5,233 | 17% | 20% | 17% | 11% | n/a | 11% ❌ | 1.5 | 3% | −18% | 10,864 | 20,256 |
| EEFT | FY2025 | 4,244 | 310 | 11% | 19% | 18% | 5% | n/a | 39%† | 2.6 | 1% | −13% | 1,042 | 1,308 |
| FISV | FY2025 | 21,193 | 3,480 | 24% | 9% | 21% | 4% | n/a | 28%† | 2.0 | 2% | −20% | 37,703 | 25,792 |
| GPN | FY2025 | 7,706 | 1,400 | 18% | 4% | 9% | 0% | n/a | 35%† | 2.6 | 2% | −19% | 17,077 | 22,889 |
| XYZ | FY2025 | 24,194 | 1,306 | 1% | 2% | 1% | −17% | 77%† | 38%† | 1.4 | 5% | +29% | 11,849 | 22,204 |
| FIS | FY2025 | 10,677 | 382 | 14% | −10% | −2% | −35% | n/a | n/a | — | 2% | −16% | 17,762 | 13,899 |
| WU | FY2025 | 4,051 | 500 | 19% | (tiny equity) | — | — | −33% ❌ | −5% ❌ | 0.9 | 1% | −21% | 2,098 | 958 |
| TOST | FY2025 | 6,153 | 342 | −6% | first profit 2024 | — | −25% | — | — | — | 4% | IPO 2021 | 113 | 2,124 |
| AFRM | FY2026 (Jun) | 4,261 | 1,930‡ | −32% | −4% | — | −38% | — | — | — | 7% | IPO 2021 | 524 | 5,484 |
| FOUR | FY2025 | 4,180 | 119 | 4% | 18% | — | −10% | n/a | — | 3.8 | 2% | IPO 2020 | 2,704 | 1,442 |
| CRCL | FY2025 | 2,747 | −70 | — | — | — | −12% | — | — | — | 21% | IPO 2025 | 266 | 3,329 |
| PAYO, MQ, FLYW, RPAY, LSAK, USIO | | 85–1,053 | −257 to 73 | −33% to 6% | negative or < 10% | | | | | | 1–17% | rising | | |

\* Mastercard's ROE is huge because buybacks keep equity tiny ($7.7B against $15B of profit). The honest reading is "it needs
almost no capital"; compare it with Visa on return on tangible capital in the deep dive.
† Window starts at a bad year (2020 COVID for EEFT and XYZ; big amortisation years for FISV and GPN), so the per-share figure
flatters. FISV then wrote off $6.45B of goodwill in Q3 2026 and GPN lost $1.5B in the first nine months of 2026, which this
FY2025 window does not yet show [Fact: 10-Q data].
‡ Affirm's FY2026 profit includes a one-off $1.44B tax benefit (release of the deferred tax valuation allowance); pre-tax profit
was $493M [Fact: 10-K data].

Market value and P/E on 2026-12-17 (Webull, P/E on last full-year EPS): V $760B, 34x · MA $563B, 34x (39x FY2025 EPS) · AXP
$200B, 17x · CPAY $30B, 26x · PYPL $45B, 10x · FISV $26B (loss TTM) · GPN $23B (loss TTM) · FIS $12B · XYZ $45B, ~35x FY2025 ·
TOST $19B, 35x · AFRM $23B · CRCL $11B · EEFT $2.5B, 11x · WU $1.8B, 6x.

## 4. Verdict: who is the best business here and why

### Great businesses (deep dive next, each in its own thread)

1. **Visa (V)** — the best business in the folder by the numbers. 63% operating margin, ROE on start-of-year equity rising from
   31% (2020) to 62% (FY2026) while equity stayed flat, every dollar of profit paid out, and per-share earnings still grew
   ~17% a year (EPS $4.89 → $12.33, FY2020–FY2026). Passes the retained test per share (21%). Risks to study: DOJ debit case,
   US interchange settlement and routing rules, Pix/UPI-style instant payments abroad, litigation provisions (FY2025 and
   FY2026 carried $1.8–2.6B of "unusual" charges [Reference: Webull income statement]).
2. **Mastercard (MA)** — Visa's twin with a slightly lower margin (55%) but faster growth (revenue 12% a year 2019–2025,
   EPS $7.94 → $16.52) and more value-added services. Passes the retained test per share (23%). The folder already has a
   tool-test valuation with placeholder assumptions; the deep dive replaces those. Key question: is it worth paying the same
   ~34x as Visa for ~2 points more growth?

   V vs MA in one line: same moat, same risks. A deep dive on both lets us buy whichever falls further below its buy price.

### Good business with a different kind of risk (deep dive after V and MA)

3. **American Express (AXP)** — closed loop with a premium, rich customer base; ROE 34–36% every year since 2021 on only 1%
   SBC; passes both retained tests (company 104%, per share 30%). But it is a lender: it borrows ~$56B and carries credit
   losses, so it must be valued like a bank (P/B and ROE, `methodology/06_banks.md`) and stress-tested for a recession. Buffett
   has owned it since 1991 [Reference], which is a useful check, not a reason.
   **Deep dive 2026-12-17 (`AXP/research.md`):** the business is as good as it looked (ROE 36–38%, survives a Wells Fargo
   style stress test easily), but the retained test per share is ~16% from any normal start year (30% only from the 2020
   trough), and the Fed/OCC AML cease-and-desist orders of October 2026 are still open, so it fails bank gate 1. Murphy chose
   **Watch at $164** anyway (2026-12-17).

### Watch, not now

- **PayPal (PYPL)** — moved to **Too hard** after the deep dive (2026-12-17, `PYPL/research.md`). Cheap (P/E 10×, EV/owner
  earnings 14×) but PayPal-branded revenue fell in 2026 as it paid big merchants to keep the button, growth moved to
  low-margin Braintree, the per-share retained test fails ($0.09 per $1, 2021–TTM), and the new CEO (Enrique Lores, since
  March 2026) is mid-turnaround with a new CFO coming in February 2027. Base intrinsic value $68 (redone after the share-pay fix); a
  reference buy price would be $38. A Stripe/Advent approach (~$60.50/share) was rejected and dropped in August 2026 [Reference: Axios].
  Revisit if branded checkout grows ≥5% for four straight quarters.
- **Euronet (EEFT)** — deep dive done 2026-12-17 (`EEFT/research.md`): **Too hard**. Honest founder-run business (ATMs,
  prepaid, Ria money transfer), ROE ~22% but return on invested capital ~13%; per-share earnings flat since 2019 ($6.31 →
  $6.14 TTM) despite $2.3B of buybacks, and remittance profit fell 28% in 9M 2026 (US remittance tax, immigration policy).
  P/E 11× but ~14× owner earnings; reference value ~$69 ≈ price, $41 after a 40% margin of safety, $24 for 20% a year (redone after the share-pay fix).
- **Toast (TOST)** — deep dive done 2026-12-17 (`TOST/research.md`): **Too hard** (too young). Restaurant POS with real
  software lock-in, no debt, operating income $512M TTM (from $16M in 2024), but only two profit years, almost no tax paid
  yet (old losses), and the FTC plus seven states sued it on 29 Oct 2026 over hidden fees and hard cancellation. Price
  $32 = ~45× owner earnings; reference value ~$25 (bear $17, bull $36), $15 after a 40% margin of safety. Revisit after
  FY2028 results and the FTC outcome.

### Too hard pile (reasons in `portfolio/too_hard.md`)

| Ticker | Reason group | Short reason |
|---|---|---|
| TOST | unpredictable cash flow | Too young: two profit years, tax-free profit, FTC suit (Oct 2026) open; price assumes the bull case. |
| CPAY | management | Federal courts found FleetCor (now Corpay) charged hidden fees and the CEO personally liable; $100M FTC settlement in Sept 2026. Great numbers (ROE 31%), untrustworthy treatment of customers. |
| FISV | management / accounting | $6.45B goodwill write-off (Q3 2026), revenue falling, SEC and DOJ investigations into its 2025 guidance, securities class action. |
| GPN | leverage / acquisitions | Serial debt-funded acquirer (Heartland, TSYS, now Worldpay); ROE 0–7% since 2020; $1.5B loss in 9M 2026; net leverage 3.5x. |
| FIS | acquisitions | $17.7B of write-downs in 10 years (Worldpay), ROE negative 2022–2023, now buying Issuer Solutions from GPN. |
| XYZ | dilution / regulation | ROE ~2% 5y average, share count +29% in 5 years, Cash App consumer-protection and AML settlements with CFPB and states (2025) [Reference]. |
| WU | technology disruption | Cash remittance losing to digital; profit falling, retained test negative. |
| AFRM | hard to understand | Consumer lender; profit is mostly a one-off tax benefit; depends on credit and funding markets. |
| CRCL | unpredictable cash flow | Earnings = interest on stablecoin reserves, so they move with Fed rates; shares paid to staff = 21% of revenue. |
| FOUR | leverage / acquisitions | Debt-funded acquisitions, thin net margin (3%), founder stepped back as CEO. |
| PAYO, MQ, FLYW, RPAY, LSAK, USIO | unpredictable cash flow / dilution | Small, barely profitable or loss-making, SBC 6–17% of revenue, share counts rising. |

### What the industry teaches (for later industries)

- The tailwind is not the same as the profit. In payments, almost all of the profit from the cash-to-card shift went to the
  two networks that never lend and never acquire big companies. The processors grew revenue too, but bought each other with
  debt and wrote it off.
- Heavy buybacks make start-of-year ROE look enormous (MA) or meaningless (WU with near-zero equity). Use the per-share
  retained test and return on tangible capital for those, and say so.

## 5. Companies in this folder

| Ticker | Status | Buy price | Research |
|---|---|---|---|
| V | **Watch** (deep dive 2026-12-17) | **$171** (intrinsic $244, price $419; redone after the share-pay fix, was $163) | `V/` |
| MA | **Watch** (deep dive 2026-12-17) | **$246** (intrinsic $352, price $643; redone after the share-pay fix, was $235) | `MA/` |
| AXP | **Watch** (deep dive 2026-12-17; Murphy chose Watch despite open Fed/OCC AML orders) | **$164** (intrinsic $286, price $298) | `AXP/` |
| PYPL | **Too hard** (deep dive 2026-12-17) | none (reference $38; intrinsic $68, price $54; redone after the share-pay fix) | `PYPL/`, `portfolio/too_hard.md` |
| TOST | **Too hard** (deep dive 2026-12-17) | none (reference $15; intrinsic $25, price $32) | `TOST/`, `portfolio/too_hard.md` |
| EEFT | **Too hard** (deep dive 2026-12-17) | none (reference $24; intrinsic $69, price $67; redone after the share-pay fix) | `EEFT/`, `portfolio/too_hard.md` |
| CPAY, FISV, GPN, FIS, XYZ, WU, AFRM, CRCL, FOUR, PAYO, MQ, FLYW, RPAY, LSAK, USIO | Too hard | — | `portfolio/too_hard.md` |

## Sources

- SEC EDGAR companyfacts API (data.sec.gov), 10-K and 10-Q facts for all 21 companies, pulled 2026-12-17.
- Webull: prices and market values 2026-12-17; Visa annual income statements FY2020–FY2026 (diluted EPS, DPS).
- [American Banker: judge approves card network fee settlement (2026-06-10)](https://www.americanbanker.com/payments/news/judge-approves-card-network-fee-settlement-with-merchants)
- [DOJ: Justice Department sues Visa for monopolizing debit markets (2024-09)](https://www.justice.gov/opa/pr/justice-department-sues-visa-monopolizing-debit-markets)
- [Digital Transactions: Visa fiscal 2026 results (2026-10-28)](https://www.digitaltransactions.net/visa-posts-a-robust-final-quarter-to-fiscal-2026/)
- [FTC: FleetCor agrees to pay $100 million (2026-09-17)](https://ftc.gov/news-events/news/press-releases/2026/09/fleetcor-agrees-pay-100-million-resolve-administrative-action-after-federal-court-finds-it-violated)
- [Corpay Q3 2026 results, SEC exhibit 99.1](https://www.sec.gov/Archives/edgar/data/0001175454/000117545426000054/ex991q3_2026.htm)
- [Panabee: Fiserv Q3 2026, $6.45B impairment and investigations](https://www.panabee.com/news/fiserv-earnings-q3-2026-report) (AI-written summary; check in the 10-Q)
- [Nasdaq: Global Payments Q1 2026 call highlights](https://www.nasdaq.com/articles/global-payments-q1-earnings-call-highlights)
- [SiliconANGLE: PayPal Q2 2026 and Stripe bid](https://siliconangle.com/2026/07/28/paypal-tops-q2-estimates-raises-full-year-forecast-amid-stripe-takeover-bid/) · [Axios: Stripe and Advent end PayPal pursuit](https://www.axios.com/2026/08/28/stripe-advent-end-paypal-pursuit)

## Gaps filled 2026-12-18 (US_Market, after the internet platforms study)

Every company in this folder's `_companies.md` was already named in this study. The gaps were payments businesses filed in
other folders. Numbers: `data/gaps_peer_metrics.py` (SEC EDGAR, pulled 2026-12-18); prices Webull close 2026-12-17.

| Ticker | Filed in | Op margin 5y / 10y | Worst op margin 10y | ROE 5y | $ per $1 retained (company 5y / per share 10y) | Net debt / EBITDA | Decision |
|---|---|---|---|---|---|---|---|
| JKHY | it_services | 24% / 23% | 22% | 25% | 0.31 / 0.13 | 0.0 | **Deep dive: Watch, buy $82** (price $149; ~5%/yr expected) — [JKHY/research.md](JKHY/research.md) |
| WEX | business_services | 23% / 20% | −6% | 14% | — / — | 1.0 (excl. bank deposits) | Watch, not now: fleet and benefits payments with its own bank; ROE 9% (10y), 2020 loss; check fee practices (peer CPAY was found liable) |
| PAY | payments neighbour | 4% / 4% | −1% | 8% | 0.37 / — | — | Watch, not now: bill-pay grower (+45% EPS 5y) but 4% margin and P/E 49 |
| CASS | business_services | 24% / 18% | 20% | 13% | — / 0.08 | — | Watch, not now: freight-invoice payments with a bank inside; slow growth, retained test fails |
| EVTC | payments neighbour | 23% / 24% | 20% | 33% | 0.10 / 0.08 | 3.8 | Too hard (leverage; Puerto Rico concentration) |
| MKTX | asset_managers_brokers | 43% / 46% | 40% | 23% | — / 0.11 | net cash | No deep dive: ICE agreed to buy it for $6.0B cash (July 2026); trading halted 2026-12-18 [Fact: Webull status] |

Financial data and exchanges: every name in that folder already has a deep dive or a too-hard entry, so no gap remains there.
