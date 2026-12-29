# PYPL — PayPal Holdings, Inc.

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Reference prices below that rest on it are history; the verdict has not been reviewed again. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | payments (digital wallets and processing) |
| Exchange | Nasdaq |
| Updated | 2026-12-17 |
| Status | **Too hard** — cheap, but we can't see what it will earn in 5–10 years |
| Intrinsic value (USD/share) | $68 base case (redone 2026-12-17; old bear/bull $30/$79 before the share-pay fix; section 6) — reference only |
| Buy price (USD/share) | None (Too hard). Reference: **$38** if it ever left the pile (was $29 before the share-pay fix; price on 2026-12-17: $54.24) |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity (5y avg) | 20% (2022–TTM Q3 2026); 10-year 17%. Goodwill is ~55% of equity |
| $ earned per $1 retained (5y) | Company basis: n/a (paid out 136% of profit). Per share: **$0.09** ❌ (range $0.09–$0.14 by start year) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not
> verified · **[Guess]** an assumption we chose. Fiscal year = calendar year. "TTM" = 12 months to 30 Sep 2026 (FY2025 − 9M
> 2025 + 9M 2026); the FY2026 10-K comes out in early February 2027. Money in USD millions.

## 0. Thesis summary

- **How it makes money:** PayPal takes a fee (about 1.8% of volume) when someone pays a merchant with PayPal, Venmo or a card
  run through its Braintree processing arm, and it earns interest on customer balances and loans. It pays card networks and
  banks for most of the money it moves, so it keeps only about 46% of revenue as "transaction margin". [Fact: 10-K FY2025;
  Q3 2026 earnings release]
- **Is it a great business?** No longer. Operating margin 14–18% (Visa ~63%, Mastercard ~55%), ROE ~20% on equity that is
  half goodwill, and the per-share retained earnings test fails: since 2021 each $1 kept (all spent on buybacks) added only
  ~$0.09 of yearly EPS. Revenue keeps growing 4–5% a year but profit per dollar of volume keeps falling.
- **The moat is eroding where it matters most.** The high-margin part — the PayPal button at online checkout ("branded
  checkout") — is roughly flat in 2026 [Reference: earnings call coverage] while Apple Pay, Shop Pay, card networks' own
  click-to-pay and stored cards take share. Growth comes from Braintree (low-margin processing), Venmo, buy now pay later and
  credit — lower quality or riskier earnings. [Fact: 10-Q Q3 2026 MD&A; Inference]
- **Management:** third CEO in three years. The board removed Alex Chriss in February 2026 because "execution has not been
  where it needs to be, particularly in branded checkout"; Enrique Lores (ex-HP CEO) started March 2026; the heads of the
  consumer and small-business groups left in June 2026; the CFO leaves February 2027. Shareholders are suing over statements
  about branded checkout and the 2027 targets (Feb 2024–Feb 2026). [Fact: 8-Ks, 10-Q Q3 2026 Note 13]
- **Valuation (redone 2026-12-17):** EV/OE 10.8× (owner earnings $4.6B, OE yield 9.3%), P/E 10×. Intrinsic value ~$68 base
  case. For 20% a year we would need ~$38; with a 40% margin of safety ~$41. Expected return at $54: ~11% a year.
- **Decision: Too hard.** Not because it is dishonest or about to fail — it has $13B of cash and investments, pays out more
  than it earns and is cutting costs — but because we cannot say what its checkout business will earn in 2031 within a range
  we trust. "Cheap" here is the market's correct price for a shrinking moat. Revisit if branded checkout grows again for two
  years.

## 1. How the business makes money

### 1.1 Products, customers, channels

PayPal runs a two-sided network: ~440 million active accounts (consumers and merchants; TODO: need the merchant count
from the 10-K) in ~200 markets [Fact: Q3 2026 release; 10-K FY2025 Item 1]. Products [Fact: 10-K FY2025 Item 1]:

- **PayPal branded checkout** — the yellow button online. Consumers pay from a stored card, bank account, PayPal balance or
  PayPal credit without retyping details. This is the high-margin core: the merchant pays ~3% and PayPal chooses the cheapest
  funding source. [Inference on margin: transaction expense is lowest when funded from balance or bank]
- **Braintree** — "unbranded" card processing for large merchants (Uber, Airbnb and others [Reference]). Big volume, thin
  margin, priced against Stripe and Adyen.
- **Venmo** — US peer-to-peer app (~60+ million users [Reference]); earns from instant transfers, debit card, "Pay with Venmo"
  at merchants. Growing revenue; still small in profit [Inference].
- **Credit and BNPL** — Pay in 4/Pay Monthly, merchant loans (PayPal Working Capital), and a revenue share on PayPal/Venmo
  credit cards issued by a partner bank (Synchrony [Reference]). Loans on the balance sheet: $5.6B net plus $3.7B held for sale
  at 30 Sep 2026 [Fact: XBRL, 10-Q Q3 2026]. PayPal sells most BNPL receivables to outside buyers (KKR in Europe, Blue Owl in
  the US [Reference]).
- **Other:** Xoom (remittance), Hyperwallet (payouts), Honey (shopping coupons, revenue declining [Fact: 10-K FY2025 MD&A]),
  PayPal USD stablecoin (PYUSD), Zettle point-of-sale, Fastlane (guest checkout).

Scale [Fact: 10-K FY2025 Item 1 and MD&A; 10-Q Q3 2026]: TPV $1.79 trillion in 2025 (+7%), $1.44 trillion in 9M 2026 (+9%);
25.4 billion transactions in 2025; customer money held $38.4B (not PayPal's money, kept in safe assets); 23,800 employees;
42% of revenue from outside the US.

### 1.2 Revenue and profit

| USD m | 2023 | 2024 | 2025 | TTM Q3 2026 | Source |
|---|---|---|---|---|---|
| Transaction revenues | 26,857 | 28,842 | 29,798 | | 10-K FY2025 Note 2 |
| Other value-added services (interest, credit, partner fees) | 2,914 | 2,955 | 3,374 | | " |
| **Net revenues** | **29,771** | **31,797** | **33,172** | **34,295** | SEC XBRL |
| Transaction margin dollars (non-GAAP) | ~13.7B | ~14.6B | 15.5B (+6%) | Q3: 3.95B (+2%) | earnings releases |
| — of which interest on customer balances | | | ~1.3B | Q3: 0.29B | 4Q'25 and 3Q'26 releases [Inference: TM$ minus TM$ ex-interest] |
| GAAP operating income | 5,028 | 5,325 | 6,065 | 5,828 | SEC XBRL |
| Operating margin | 16.9% | 16.7% | 18.3% | 17.0% | [Inference] |
| Net income | 4,246 | 4,147 | 5,233 | 4,727 | SEC XBRL |

GAAP operating margin 2016–2025: 14.6%, 16.2%, 14.2%, 15.3%, 15.3%, 16.8%, 13.9%, 16.9%, 16.7%, 18.3% [Inference from SEC
XBRL]. PayPal does not report segment profit.

**Mix is moving the wrong way [Fact: 10-Q Q3 2026 MD&A, Transaction revenues]:** in 9M 2026 transaction revenue grew because
Braintree added ~$1.1B and Venmo ~$230M, while **revenue from PayPal-branded products fell ~$230M** "attributable to higher
co-marketing campaigns and incentives with large merchants… and lower foreign exchange fee revenue". In Q3 alone PayPal-
branded revenue fell ~$240M. TPV grew 9% in 9M 2026 but revenue only 5% and transaction margin dollars ~2–3%.

Take rate (revenue ÷ TPV) [Inference]: ~1.90% (2024) → 1.85% (2025) → 1.80% (TTM). It has fallen every year for a decade as
low-margin Braintree volume grew faster than branded checkout.

### 1.3 Revenue drivers and costs

- **Volume:** e-commerce growth plus share. Branded checkout volume grew ~5–6% in 2024–25 and slowed to low single digits in
  2026 [Reference: SiliconANGLE, BigGo summary of Q3 2026 call "branded checkout stagnation"]. TODO: need the exact branded
  checkout growth by quarter from PayPal's earnings presentations (investor.pypl.com, not reachable from here).
- **Price:** falling. Large merchants get incentives and co-marketing (recorded as lower revenue). [Fact: 10-Q]
- **Transaction expense** (paid to card networks, banks, processors) is the largest cost: 0.89% of TPV in 2025 (0.93% 2024,
  0.94% 2023) [Fact: 10-K FY2025 MD&A]. PayPal pays Visa and Mastercard on most card-funded payments — it sits *on top of*
  the networks, not beside them.
- **Losses:** transaction losses (fraud, buyer protection) 0.07% of TPV and credit losses $383M in 2025 [Fact: 10-K].
- **Interest on customer balances** (~$1.3B in 2025, ~8% of transaction margin and a larger share of operating profit
  [Inference]) falls when the Fed cuts rates — already a headwind in 2026 [Fact: 10-Q, other value added services].
- **Opex:** technology $3.1B, sales and marketing $2.3B, G&A $2.0B, restructuring $0.3–0.4B every year [Fact: 10-K FY2025].
  New programme (April 2026): ≥$1.5B gross run-rate savings over 2–3 years, "a significant portion" reinvested [Fact: 10-Q
  Q3 2026 Note on restructuring].

### 1.4 Capital needs

Light on fixed assets: capex $0.6–0.9B a year (2.5% of revenue), below D&A since 2022 [Fact: XBRL]. But it needs **balance-
sheet capital** for regulated subsidiaries (PayPal Europe is a Luxembourg bank), for buyer-protection reserves and for loans:
"not all of our cash is available for general corporate purposes" [Fact: 10-Q Q3 2026 Liquidity]. Acquisitions were the big
use of capital until 2021: $8.9B in 2016–2025 (iZettle 2018, Honey 2020 ~$4B, Paidy 2021 ~$2.7B), none 2022–2025, $122M in
2026 [Fact: cash flow statements]. Honey has since shrunk [Fact: 10-K FY2025 MD&A] — at least part of that money was lost.

## 2. Industry and competitive position

### 2.1 Industry (summary of `../_industry.md`)

Payments has a tailwind (cash → cards → digital), but nearly all of the profit lands at Visa and Mastercard. Wallets and
processors ride on top of the networks, pay them, and compete on price. PayPal names as competitors: card networks and
issuers' own wallets and click-to-pay, Apple, Google, Amazon, Shopify (Shop Pay), Stripe, Adyen, Block, Klarna, Affirm,
Zelle, crypto and real-time payment systems [Fact: 10-K FY2025 Item 1, Competition].

### 2.2 Peers

| Metric (5y avg unless stated) | V | MA | PYPL | XYZ (Block) |
|---|---|---|---|---|
| Operating margin | 63% | 55% | 16% | 1% |
| ROE (start-of-year equity) | 51% | 190%* | 20% | 2% |
| $ per $1 retained, per share | 21% ✅ | 21–23% ✅ | 9–11% ❌ | 38%† |
| SBC / revenue | 2% | 2% | 3% (SBC = 21% of net income) | 5% |
| Diluted shares, 5 years | −14% | −12% | −28% (1,186M 2021 → 858M Q3 2026) | +29% |
| P/E trailing | 34× | 34× | 10× | ~35× |
| EV / owner earnings | 37× | 41× | 14× | n/a |

\* MA equity is tiny after buybacks. † Block's per-share test runs off a near-zero base. Sources: `../_industry.md`,
`../V/research.md`, `../MA/research.md`, this file.

PayPal is in between: far better than Block and the processors (FIS, GPN, Fiserv are in the too hard pile), far worse than
the networks. It is a **toll-taker on top of a toll road** — it pays Visa and Mastercard on most transactions.

### 2.3 Moat — what is left [Inference unless marked]

**What still works:** brand and trust (buyer protection), ~440M accounts, ~$1.8T volume, real two-sided data, Venmo's network
in the US, and a strong position in cross-border selling (eBay heritage, marketplaces).

**What is eroding:**
- **Mobile checkout moved to the phone maker.** Apple Pay is one tap with Face ID on iPhone; the PayPal button often needs a
  login or redirect. Shopify's Shop Pay owns checkout on Shopify stores. Card networks' click-to-pay and saved cards in
  Chrome/Safari remove the "no need to retype my card" advantage that made PayPal valuable.
- **Merchants are being paid to keep the button:** "higher co-marketing campaigns and incentives with large merchants"
  reduce PayPal-branded revenue in 2026 [Fact: 10-Q]. Like Mastercard's rising incentives, but worse: PayPal's revenue is
  falling where it pays.
- **Active accounts flat:** ~426M (2023) → 434M (2024) → 439M (2025) → 440M (Q3 2026) [Fact: releases, 10-K FY2025 (+1.1% in 2025); 2023 Reference]. The
  number per user is rising (transactions per account +6%), so loyal users stay; new ones don't come.
- **Braintree** growth is in a commodity business where Stripe and Adyen set prices; PayPal itself said it shifted to
  "profitable growth" there in 2025, i.e. walked away from volume [Fact: 10-K FY2025 MD&A].

**Net: a moat that is narrowing.** Not gone — a 20% ROE and $4B of owner earnings are real — but the direction is down and we
cannot judge how far.

### 2.4 Bad years

- **2022:** net income −42% ($4.2B → $2.4B) on strategic investment losses, restructuring and a credit loss build; operating
  margin 13.9% [Fact: XBRL]. Stock fell from $310 (July 2021 high) to ~$70 (end 2022) [Fact: Yahoo prices] as pandemic
  e-commerce growth reversed and the "fake accounts" episode (below) came out.
- **2026:** GAAP EPS guided down ~6% to ~$5.07 (from $5.41) during the turnaround [Fact: Q3 2026 release]. Non-GAAP EPS is
  guided up to ~$5.60 — a $570M gap of adjustments in 2026 vs $135M guided in February [Fact: Q3 2026 release vs 4Q'25
  release]. Watch that gap.

## 3. Management and capital allocation

### 3.1 People and ownership

- **CEO Enrique Lores** since 1 March 2026 (HP Inc. CEO 2019–2026, 30 years at HP; was PayPal's board chair) [Fact: 8-K
  2026-02-03]. Pay package: salary $1.45M, target bonus 200%, $20M make-whole RSUs, $16.5M RSUs + $16.5M target PSUs for 2026
  [Fact: same 8-K]. He received ~587k shares of awards in May 2026 [Reference: Webull insider data] — no open-market buying.
- **Chair David Dorman** (independent) since February 2026. Board adds Alyssa Henry (ex-Block/Square CEO) March 2026 [Fact:
  8-K 2026-03-25].
- **Turnover:** CEO Chriss out (Feb 2026), EVPs for Consumer and Small Business out (June 2026) [Fact: 8-K 2026-04-30], CFO/COO
  Jamie Miller out 2 Feb 2027, replaced by Claire Bramley (ex-Xero, Teradata, HP) with a $5M sign-on bonus [Fact: 8-K
  2026-11-20]. A new CEO bringing his own team is normal; it also means nobody running PayPal today has a record there.
- Largest holders are index funds (Vanguard ~9–10%, BlackRock ~7–8%) [Fact: DEF 14A 2026]. Directors and officers own well
  under 1% [Inference from DEF 14A]. Professional managers, not owners.
- **Stripe and Advent** made a takeover approach at ~$60.50/share in mid-2026 that PayPal rejected and the bidders dropped in
  August 2026 [Reference: SiliconANGLE 2026-07-28, Axios 2026-08-28; TODO: not in PayPal's filings]. A private buyer valued
  it ~12% above today's price; the board thought it was worth more.

### 3.2 Honesty: guidance vs results

- **Feb 2024–Feb 2026 (Chriss era):** management set medium-term (2027) targets and talked up branded checkout growth. In
  February 2026 the board replaced the CEO citing branded checkout execution; the 2026 outlook was GAAP EPS down mid-single
  digits. Two securities class actions (consolidated as *In re PayPal Branded Checkout Securities Litigation*) allege PayPal
  hid "impediments to its branded checkout growth strategy that impaired the Company's ability to meet its 2027 financial
  targets"; derivative suits follow [Fact: 10-Q Q3 2026 Note 13]. These are allegations, not findings. [Inference] At best,
  management promised more than it could deliver.
- **2021–2022 (Schulman era):** a 2022 securities suit says PayPal's incentive campaigns created ~4.5M illegitimate accounts
  that inflated its "net new actives" metric; dismissed in January 2025, re-filed March 2025, still pending [Fact: 10-K FY2025
  Note 13; the 4.5M figure is Reference: PayPal's Feb 2022 earnings call]. PayPal stopped guiding on net new accounts.
- **2026 under Lores:** guidance was beaten and raised twice (non-GAAP EPS ~$5.38 → ~$5.60); GAAP EPS guidance kept at ~$5.07
  [Fact: Q3 2026 release]. Too early to judge.
- **Regulators:** open FTC investigations (merchants that submit charges for others, 2022; merchant onboarding and fraud,
  2025; **new in September 2026: fees and purchase protection on its financial products**), CFPB investigations (Regulation E
  error resolution; PayPal Credit and backup funding in the wallet), German cartel office (anti-surcharging and parity terms).
  No accruals material [Fact: 10-Q Q3 2026 Note 13]. Clean audit opinions (PwC), no restatement found. [Fact: 10-K FY2025]

**Our read [Inference]:** not a fraud and not a "dishonest management" case like Corpay. But two separate securities suits in
four years over flattering metrics, three CEOs in three years and three live consumer-protection investigations make
management's words hard to lean on. On its own this would be a warning, not Too hard.

### 3.3 Capital allocation 2016–2025 (10 years, USD m) [Fact: SEC XBRL cash flow statements]

| | Total |
|---|---|
| Net income | 32,128 |
| Operating cash flow | 51,778 (1.6× net income; includes BNPL loan timing) |
| Capex | 7,501 |
| Acquisitions | 8,908 |
| Share repurchases (gross) | 33,240 |
| Dividends | 130 (first dividend Q4 2025, $0.14/quarter) |
| Debt, end 2018 → end 2025 → Sep 2026 | ~$0 → $11.6B → $13.5B |

- **Buybacks:** ~$6B a year since 2024. Diluted shares 1,186M (2021) → 968M (2025) → 858M (Q3 2026): −28% in under five years
  [Fact]. Average price paid [Inference from releases]: 2025 ~$70 (86M shares, $6.0B); TTM ~$51 (117M shares, $6.0B). But
  2016–2022 buybacks were at $60–$300, far above today's price — ~$14B spent in 2018–2022 when the stock traded at ~34–66× earnings
  [Inference]. A third of the buybacks were needed just to offset SBC ($1.0–1.5B a year).
- **Acquisitions** ($8.9B) bought growth that mostly did not stick (Honey shrinking; Paidy a small Japan BNPL). [Inference]
- **Debt** rose from nothing to $13.5B while cash and investments stayed ~$13B: borrowing helps fund buybacks [Inference].
  Still investment grade and net cash-neutral.

### 3.4 Pay, SBC, insiders

- SBC $1.0B (2025) = 3% of revenue but **19% of net income**; $1.2–1.5B a year in 2020–2024 [Fact: XBRL]. We deduct it.
- CEO pay (Summary Compensation Table): Chriss $41.9M (2023, sign-on), $6.7M (2024), $25.2M (2025); CFO Miller $11.9M, $13.0M,
  $14.0M [Fact: DEF 14A 2026]. Rich for a company whose stock fell ~80% from its high.
- Insider trades 2025–2026: only sales (mostly tax withholding on vested awards) and grants; no open-market purchases by any
  officer or director [Reference: Webull insider data]. Nobody inside is buying at 10× earnings — a mild negative signal.

## 4. Financials and owner earnings

### 4.1 Summary (USD m; from `valuation.md` and SEC XBRL)

| Year | Revenue | Net income | CFO | D&A | Capex | SBC | Acquisitions | Owner earnings | Equity (end) | ROE (start eq.) | Diluted shares (m) | Diluted EPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016 | 10,842 | 1,401 | 3,158 | 724 | 669 | 438 | 19 | 1,053 | 14,712 | 10.2% | 1,218 | 1.15 |
| 2017 | 13,094 | 1,795 | 2,531 | 805 | 667 | 733 | 323 | 860 | 15,994 | 12.2% | 1,221 | 1.47 |
| 2018 | 15,451 | 2,057 | 5,480 | 776 | 823 | 853 | 2,124 | −873 | 15,386 | 12.9% | 1,203 | 1.71 |
| 2019 | 17,772 | 2,459 | 4,071 | 912 | 704 | 1,021 | 70 | 1,341 | 16,885 | 16.0% | 1,188 | 2.07 |
| 2020 | 21,454 | 4,202 | 6,219 | 1,189 | 866 | 1,376 | 3,609 | −2,117 | 20,019 | 24.9% | 1,187 | 3.54 |
| 2021 | 25,371 | 4,169 | 5,797 | 1,265 | 908 | 1,376 | 2,763 | 184 | 21,727 | 20.8% | 1,186 | 3.52 |
| 2022 | 27,518 | 2,419 | 5,813 | 1,317 | 706 | 1,261 | 0 | 1,596 | 20,274 | 11.1% | 1,158 | 2.09 |
| 2023 | 29,771 | 4,246 | 4,843 | 1,072 | 623 | 1,475 | 0 | 2,773 | 21,051 | 20.9% | 1,107 | 3.84 |
| 2024 | 31,797 | 4,147 | 7,450 | 1,032 | 683 | 1,230 | 0 | 3,297 | 20,417 | 19.7% | 1,039 | 3.99 |
| 2025 | 33,172 | 5,233 | 6,416 | 963 | 852 | 1,002 | 0 | 4,247 | 20,256 | 25.6% | 968 | 5.41 |
| TTM Q3 2026 | 34,295 | 4,727 | 7,093 | 969 | 794 | 977 | 122 | 3,913 | 19,483 | 23.3%† | ~858 | 5.24 |

Owner earnings = net income + D&A − maintenance capex (0.85× D&A) − SBC − acquisitions (that year) − after-tax gains on
strategic investments (+ losses). 2020's $1.9B gain on strategic stakes (MercadoLibre etc.) is removed. † TTM profit ÷
equity at 31 Dec 2025.

Growth [Inference]: revenue +12% a year 2016–2025 but only +4–5% a year since 2023; diluted EPS +18% a year 2016–2025
($1.15 → $5.41), of which share-count shrinkage supplies ~2–3 points a year recently. Owner earnings rose from ~$1.6B (2022)
to ~$4.2B (2025) mainly because SBC, acquisitions and strategic-investment losses stopped, not because the business grew.

**ROE (start-of-year equity):** 5-year average 20.1%, 10-year 17.4% (2016–2025). Above our 15% warning, but equity includes $11.0B of
goodwill (from the eBay spin-off era and the 2018–2021 acquisitions). On tangible equity (~$8B) returns are ~55% [Inference]
— the core still earns well on the capital it uses; it just isn't growing.

**Retained earnings test:**
- Company basis (repo rule): PayPal paid out 136% of 2021–TTM net income (buybacks + dividend) → **n/a**, nothing retained.
- Per-share basis (fair test for a heavy buyer): (TTM EPS $5.24 − 2021 EPS $3.52) ÷ sum of (EPS − DPS) 2021–2025 ($18.71) =
  **$0.09 per $1 kept** ❌ (hurdle $0.20). Other start years: 2019 → TTM $0.13, 2016 → TTM $0.14. **Fails on every start
  year.** Even with shares down 28%, the money PayPal "kept" for owners (and spent on its own stock at $60–$300) earned far
  less than our hurdle. [Inference; EPS from SEC XBRL, DPS $0.14 in 2025 and $0.56 TTM]

### 4.2 Earnings quality, one-offs, GAAP vs adjusted

- **Non-GAAP is getting further from GAAP:** 2026 adjustments ~$570M (guided ~$135M in February) [Fact: releases]. TODO: need
  the line-by-line reconciliation (restructuring, strategic investments, acquired-intangible amortisation). We use GAAP and
  deduct SBC.
- **Restructuring every year:** $331M (2025), $438M (2024), $152M in Q3 2026 alone plus losses on loans held for sale
  ($206M 9M 2026) [Fact: 10-K, 10-Q]. Treated as a recurring cost.
- **Strategic investments** ($1.7B of mostly private stakes) swing net income by ±$0.2–1.9B; removed from owner earnings and
  counted at 50% of book as a separate asset [Guess on the 50%].
- **Interest on customer balances** (~$1.2–1.3B a year) is real but rate-dependent; at near-zero rates (2020–21) it was
  minimal. A return to low rates could cut ~$1B pre-tax, ~20% of operating income [Inference].
- **Credit:** loans $9.3B (net + held for sale) at Q3 2026; credit losses $383M in 2025 with a $55M reserve build [Fact]. Small
  versus equity, but a consumer lender's risk in a recession.
- CFO/NI 1.6× over 10 years, but CFO is distorted by BNPL loans classified as held for sale (they run through operating cash
  flow) [Fact: release "adjusted free cash flow" definition]. We don't use CFO in the valuation.

### 4.3 Balance sheet (30 Sep 2026) [Fact: 10-Q Q3 2026]

- Cash, cash equivalents and investments $13.3B (53% held abroad), excluding $38.4B of customer funds and $1.7B of strategic
  investments. Debt $13.5B (notes $12.7B principal; $2.5B due within a year; $2B issued May 2026 at 4.55–5.55%). Leases $0.8B.
- Net corporate cash ≈ 0. We treat ~$3.4B of the cash as needed by regulated subsidiaries [Guess], so EV includes ~$3.4B of net
  claims.
- Can it survive two bad years without outside capital? Yes: owner earnings ~$3.5–4B a year against $2.5B of debt due within a
  year; buybacks ($6B) can stop. Investment grade. The risk to owners is erosion, not bankruptcy.

## 5. Invert: what makes this investment fail?

1. **Branded checkout keeps losing share.** Apple Pay, Shop Pay, click-to-pay and AI shopping agents (which will pick a
   stored credential, not necessarily PayPal) shrink the high-margin button. Each 1 point of share lost in branded checkout
   costs far more profit than 1 point of Braintree volume gained. [Inference]
2. **Paying merchants to stay.** More incentives and co-marketing to big merchants → falling take rate on flat volume. Already
   visible in 2026. [Fact: 10-Q]
3. **Rates fall.** Interest on customer balances (~$1.3B) shrinks with Fed cuts. [Inference]
4. **Credit and fraud in a recession.** $9B of consumer and merchant loans, buyer protection on ~$1.9T of volume. 2025 fraud
   losses already rose 20%. [Fact: 10-K MD&A]
5. **Turnaround costs eat the savings.** $1.5B gross savings "significantly" reinvested; GAAP EPS down in 2026. A new CEO from
   hardware may buy growth (the Honey/Paidy pattern). [Inference]
6. **Regulation.** Three FTC and two CFPB investigations open; EU and German rules on surcharging and parity; possible fines or
   product changes. [Fact: 10-Q Note 13]
7. **Value trap math.** If owner earnings fall 2% a year and the multiple stays ~10×, buybacks alone can't save the return:
   bear-case intrinsic value ~$30. [tool]

Bad case [Guess]: owner earnings fall from $3.6B to ~$3.2B and shrink ~2% a year → intrinsic ~$30/share; a holder at $54 loses
~45%.

### Red flags checked (`methodology/04_red_flags.md`)

- [x] Management turnover (CEO, two business heads, CFO within 12 months) — **warning**.
- [x] Securities class actions over growth statements (2022 and 2026) — **warning**, allegations only.
- [x] Retained earnings test fails — **warning** (rule 5).
- [x] Goodwill 55% of equity, $8.9B of acquisitions with weak results (Honey) — **warning**.
- [x] No restatement, no material weakness, clean audit opinion (PwC), no SEC enforcement found. [Fact: 10-K FY2025]
- No single ★ red flag; the Too hard call rests on **predictability (rule 2)** plus the failed retained test, not on fraud.

## 6. Valuation (reference only — status is Too hard)

From `valuation.md` (tool output) and runs of the same tool.

- **Normalised owner earnings: $3,570M** [Inference]: average of FY2025 ($4,247M), TTM ($3,913M) and FY2026 implied by
  guidance (~$3,755M: GAAP EPS ~$5.07 × ~875M shares, plus strategic losses, D&A, minus maintenance capex and SBC) =
  $3,972M, minus **$400M** a year for acquisitions [Guess: about half the 10-year average of $0.9B; none 2022–2025 but a new
  CEO may buy]. Per share ~$4.25.
- **EV now:** $54.24 (Webull close 2026-12-17) × 840M diluted shares = $45.6B market cap + $14.2B debt and leases − $9.9B
  excess cash − $0.9B strategic stakes (50%) = **$49.0B → EV/OE 13.7×, OE yield 7.3%.** Trailing P/E 10.4×.
- History of the multiple [Inference from Yahoo month-end prices ÷ diluted EPS]: P/E at year end ~50× (2017–2019), 66× (2020),
  54× (2021), 34× (2022), 16× (2023), 21× (2024), 11× (2025), now 10×. The market has re-rated PayPal from growth stock to
  ex-growth.
- **Assumptions:** owner earnings growth 3% years 1–5, 2% years 6–10, 2% terminal [Guess: TM$ ex-interest +3% in Q3 2026,
  branded checkout ~flat, interest income falling, cost savings partly kept]; discount rate 10%; payout 95%; exit EV/OE 10×
  [Guess: today's multiple — no re-rating for a shrinking moat]; risk high → 40% margin of safety.
- **Intrinsic value: $68/share** (base). After 40% margin: $41. **Highest price for 20% a year: $38.** Reference buy price
  **$38** (the lower).
> **Redone 2026-12-17:** the owner-earnings formula used to subtract staff share pay (SBC) a second time, although GAAP net
> income already includes it. Fixed in `tools/valuation.py`; normalised owner earnings rose from $3.57B to $4.56B (+28%: PayPal's share pay is large, ~$1B a year). The decision (Too hard) does not change: it rests on the business, not the price. Sensitivity tables further down in this section are from
> the old run and too low; `valuation.md` has the new ones.

- Expected return at $54.24 (5 years, tool): **~4.7% a year.**

| Case | Owner earnings / growth (1–5, 6–10, terminal) | Intrinsic value per share |
|---|---|---|
| Bear | $3.2B, −2% / −1% / 0% | $30 |
| **Base** | **$3.57B, 3% / 2% / 2%** | **$52** |
| Bull (checkout stabilises, savings kept) | $4.0B, 6% / 4.5% / 3% | $79 |

Highest price for 20% a year (tool sensitivity): 3% growth and exit 13× → $35; 5% growth and 13× → $38; 7% growth and 16× →
$49. Only a bull case with a higher exit multiple gets near today's price. The range ($30–$79) is too wide to act on — which
is the Too hard argument in numbers.

## 7. Decision and what would change it

- **Decision: Too hard** (reason group: *unpredictable cash flow* / *technology disruption*). Added to
  `portfolio/too_hard.md` and `portfolio/decision_log.md`. Not on the buy-price dashboard.
- **Why not "Watch at $29":** a margin of safety protects against being wrong about the numbers, not about the direction of
  the business. We can't tell whether 2031 owner earnings are $2.5B or $5B. Murphy's rules put that in the too hard pile
  (rule 2), and the failed retained test (rule 5) says the buybacks so far have not created enough value.
- **What would make us look again:** (1) branded checkout volume growing ≥5% for four straight quarters with a stable take
  rate; (2) transaction margin dollars ex-interest growing ≥6%; (3) GAAP and non-GAAP EPS gap back under ~$150M; (4) the new
  team (Lores, Bramley) in place for 2+ years with guidance met; (5) securities suits and FTC/CFPB matters resolved without
  product changes. If that happens, re-run the valuation — a price near $29–35 would then be worth a deep look.
- **Watch each quarter anyway (cheap to do):** branded checkout growth, take rate, active accounts, interest on customer
  balances, buyback price vs value, any acquisition.

## Sources read

| Document | Year | Link / file | Notes |
|---|---|---|---|
| Form 10-K FY2025 | filed 2026-02-03 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000024/pypl-20251231.htm) | Item 1 (products, competition, employees), 1A, 3, 7 (revenue, transaction expense, losses), Note 2, Note 13 |
| Form 10-Q Q3 2026 | filed 2026-10-27 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000088/pypl-20260930.htm) | MD&A (revenue drivers by brand, key metrics), restructuring, liquidity, buybacks, Note 13 legal |
| 3Q'26 earnings release (8-K ex. 99.1) | 2026-10-27 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000086/pypl3q-26earningsrelease.htm) | TM$, guidance, cash and debt |
| 4Q'25 earnings release (8-K ex. 99.1) | 2026-02-03 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000021/pypl4q-25earningsrelease.htm) | FY2025 TM$, "execution… particularly in branded checkout", 2026 guidance |
| 8-K CEO change | 2026-02-03 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000119312526035860/d68718d8k.htm) | Chriss out, Lores in, pay |
| 8-K board | 2026-03-25 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000059/pypl-20260320.htm) | Henry joins, McGovern leaves |
| 8-K executive departures | 2026-04-30 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000119312526197533/d128781d8k.htm) | Gill, Scotti leave |
| 8-K notes offering | 2026-05-15 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000119312526226653/d930458d8k.htm) | $2B notes |
| 8-K CFO change | 2026-11-20 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000119312526469335/d196713d8k.htm) | Bramley replaces Miller |
| Proxy statement (DEF 14A) | filed 2026-04-07 | [SEC](https://www.sec.gov/Archives/edgar/data/1633917/000119312526145721/d59508ddef14a.htm) | Pay table, ownership, CEO departure terms |
| SEC XBRL companyfacts | pulled 2026-12-17 | data.sec.gov CIK 1633917 | 2014–Q3 2026 history |
| Webull | 2026-12-17 | connector | Price, insider trades |
| Yahoo Finance chart | 2026-12-17 | query1.finance.yahoo.com | Monthly prices 2017–2026 |
| SiliconANGLE: PayPal Q2 2026, Stripe bid | 2026-07-28 | [link](https://siliconangle.com/2026/07/28/paypal-tops-q2-estimates-raises-full-year-forecast-amid-stripe-takeover-bid/) | [Reference] |
| Axios: Stripe and Advent end PayPal pursuit | 2026-08-28 | [link](https://www.axios.com/2026/08/28/stripe-advent-end-paypal-pursuit) | [Reference] |
| BigGo Finance: PayPal Q3 2026 call summary | 2026-10-27 | [link](https://finance.biggo.com/news/US_PYPL_2026-10-27) | "branded checkout stagnation" [Reference] |
