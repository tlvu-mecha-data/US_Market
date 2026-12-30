# Consumer finance: industry study

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: headwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21 (Duet). Plain-English doc: https://claude.ai/artifact/UEVGMvFtJb8B7AwVRkKSa2
Valuation type: Financial (P/B tied to through-the-cycle ROE, as for banks; `methodology/06_banks.md`). Pawn lenders can also be checked on EV/owner earnings.

Duet industry study, December 21, 2026. Covers lenders to people rather than businesses: credit card issuers, store-card lenders, car lenders, personal-loan lenders, private student loans and pawn shops. American Express was already studied under `payments`; Discover is now part of Capital One. Banks were studied separately (`banks`). Prices are Webull closes on Dec 21, 2026. Labels: [Fact] company filings or financial data, [Inference] our own reasoning, [Reference] news, not checked in filings. SEC data could not be reached from Duet, so the numbers are Webull's annual figures for 2016 to 2025; each deep dive checks its company's key lines against the company's own releases.

## The short answer

Consumer finance is a headwind industry today. Lending to people at high rates can earn 15-25% on equity for years (Synchrony, OneMain, Credit Acceptance, Sallie Mae), but every company here is a bet on the borrower's job and on its own underwriting, and losses jump in a recession. Two things weigh on the group in December 2026: a renewed push for a 10% cap on credit card interest rates (backed by President Trump on Nov 21, 2026, with Democrats taking control of Congress in January 2027) [Reference: Zacks, Journal Arta], and loss forecasts going up at several lenders (Credit Acceptance and Sallie Mae both reset their loss estimates in Q3 2026) [Fact: company releases]. The stocks have fallen hard: Capital One, Synchrony and Bread Financial are 12-17% lower in a month and 25-35% below their highs. On rough numbers, three are at or below a rough buy price: Synchrony, Sallie Mae and Regional Management. These rough prices assume normal returns hold, which a rate cap or a recession would break. The deep dives must test that.

## How the industry makes money

- [Inference] A lender borrows money (deposits, bonds or loan-backed securities), lends it to consumers at a higher rate, and keeps the spread after losses and costs. Card yields are 18-27% [Fact: Q3 2026, Capital One 17.7%, Synchrony 22.3%, Bread 26.8% per Journal Arta]; charge-offs eat 3-8% of loans a year in normal times and much more in a recession.
- [Inference] Funding is the main difference: Capital One, Synchrony, Ally, Bread and Sallie Mae own banks and take insured deposits (cheap and stable); OneMain, Credit Acceptance, Enova, World Acceptance and Regional Management fund with bonds and loan-backed securities (costlier, and markets can close in a panic).
- [Inference] Store cards (Synchrony, Bread) depend on retail partners; losing a big partner removes a big part of the book ([Reference] Synchrony lost the Walmart program to Capital One in 2019).
- [Inference] Accounting makes earnings jumpy: under CECL rules a lender books all expected lifetime losses when a loan is made, so fast growth lowers reported profit and a change in loss forecasts can create a loss in one quarter (Credit Acceptance lost $56.6m in Q3 2026 on a forecast change while its adjusted profit rose) [Fact: CACC Q3 2026 release].

## What makes a lasting advantage here

- Cheap, sticky funding (insured deposits) and the scale to collect data on millions of borrowers [Inference].
- Underwriting discipline through a cycle: the best show it by staying profitable in 2008-2009 and 2020. In 2020 every company in our table stayed profitable except EZCORP [Fact: Webull].
- Owning the customer: Capital One now owns a card network (Discover, bought in 2025 [Reference]), which saves network fees and earns them from others.
- [Inference] Few have a moat as strong as a card network or a dominant brand. Most compete on price and credit appetite, which is why returns swing with the cycle.

## The main risks

- Credit cycle: unemployment drives losses. A recession could wipe out a year or two of profit at subprime lenders [Inference].
- Rate caps and regulation: a 10% card rate cap would make most card lending unprofitable at today's loss rates (yields 18-27%) [Inference]. States and the CFPB also police fees and collections; Credit Acceptance settled a multi-state investigation and a New York lawsuit in 2026 [Fact: CACC Q3 2026 release].
- Funding: lenders without deposits depend on bond markets [Inference].
- Partner loss (store cards) and student loan policy (Sallie Mae gains from new federal limits on graduate and parent loans, but charge-offs rose as federal collections restarted) [Reference: IBTimes on SLM Q3 2026].

## Rough numbers for the main companies

Price is the Dec 21, 2026 close. BV = book value per share (Webull, latest quarter). ROE avg = Webull ROE, 2016-2025 average (on average equity). Normal ROE is our through-the-cycle guess [Inference].

| Company | Model | Price | BV | P/B | EPS 2025 | EPS TTM | P/E TTM | ROE avg 2016-25 | Normal ROE |
|---|---|---|---|---|---|---|---|---|---|
| Capital One (COF) | cards, cars, bank; Discover network | $170.37 | $182.29 | 0.93 | $4.03 | $16.94 | 10.1 | 9.2% | 10% |
| Synchrony (SYF) | store and co-brand cards, bank | $62.67 | $53.22 | 1.18 | $9.28 | $9.57 | 6.5 | 20.0% | 19% |
| Ally (ALLY) | car loans, online bank | $36.96 | $49.81 | 0.74 | $2.37 | $4.37 | 8.5 | 9.3% | 9% |
| FirstCash (FCFS) | pawn shops (US, Latin America), lease-to-own | $178.07 | $53.01 | 3.36 | $7.42 | $9.24 | 19.3 | 10.9% | 14% |
| OneMain (OMF) | personal loans, cards | $53.35 | $29.60 | 1.80 | $6.57 | $6.57 | 8.1 | 19.5% | 20% |
| Credit Acceptance (CACC) | subprime car loans via dealers | $454.08 | $137.05 | 3.31 | $36.38 | $30.63 | 14.8 | 28.2% | 22% |
| Enova (ENVA) | online loans to people and small firms | $169.45 | $63.47 | 2.67 | $11.52 | $14.50 | 11.7 | 21.7% | 18% |
| Nelnet (NNI) | student loans (run-off), servicing, bank | $110.08 | $106.96 | 1.03 | $11.58 | $7.41 | 14.9 | 10.0% | 10% |
| Bread Financial (BFH) | store and co-brand cards, bank | $85.14 | $90.45 | 0.94 | $10.88 | $12.67 | 6.7 | 24.9% (pre-2022 as Alliance Data) | 14% |
| Sallie Mae (SLM) | private student loans, bank | $15.21 | $12.34 | 1.23 | $3.46 | $2.75 | 5.5 | 25.8% | 20% |
| EZCORP (EZPW) | pawn shops (US, Latin America) | $23.38 | $19.43 | 1.20 | $2.07 (FY26) | $2.07 | 11.3 | 5.3% (FY2017-26) | 12% |
| World Acceptance (WRLD) | small installment loans | $125.65 | $77.11 | 1.63 | $6.88 (FY26) | $10.24 | 12.3 | 13.0% (FY2017-26) | 13% |
| Regional Management (RM) | personal installment loans | $28.97 | $41.51 | 0.70 | $4.45 | $4.94 | 5.9 | 14.2% | 12% |

[Fact: Webull] Notes: Capital One's 2025 EPS was cut by Discover deal costs and the loss reserve booked on Discover's loans [Inference on the cause]. Ally's ROE has been 5-7% since 2023. Sallie Mae cut its 2026 EPS guide to $1.95-2.05 and raised its charge-off guide in Q3 2026 [Reference: IBTimes]. Credit Acceptance's GAAP EPS is hit by forecast changes; its adjusted EPS was $13.01 in Q3 2026 alone [Fact: release].

## Rough retained-earnings check

[Inference] As with banks, the 20-cent test is hard for lenders: a firm earning 15-20% on equity and keeping half adds 15-20 cents per $1 kept at best, and buybacks above book value lower book per share. We read it as a warning, not a disqualifier, and lean on ROE through the cycle and on 2020 behaviour. Book value per share 2016 to 2025 [Fact: Webull]: Synchrony $17.37 to $48.32 (with heavy buybacks), OneMain $22.73 to $29.02 (pays out most profit), Credit Acceptance $59.05 to $142.66, Sallie Mae $5.47 to $12.31, Capital One $98.94 to $181.76, Ally $28.52 to $50.24. Each deep dive does the per-share test with dividends.

## Rough buy prices (first guess)

[Inference] Method as for banks: book value grows at normal ROE times the share kept; owners get the rest; exit at a P/B suited to the ROE after 5 years; buy price = lower of the price for 20% a year and intrinsic less a 35-40% margin of safety (subprime and non-bank lenders 40%).

| Company | Rough buy price | Price | Gap | Rough return a year at today's price |
|---|---|---|---|---|
| Synchrony (SYF) | ~$68 | $62.67 | below the buy price | ~22% |
| Sallie Mae (SLM) | ~$16.70 | $15.21 | below the buy price | ~23% |
| Regional Management (RM) | ~$28 | $28.97 | ~3% above | ~19% |
| Bread Financial (BFH) | ~$72 | $85.14 | ~16% above | ~15% |
| OneMain (OMF) | ~$41 | $53.35 | ~23% above | ~13% |
| Ally (ALLY) | ~$28 | $36.96 | ~25% above | ~14% |
| Capital One (COF) | ~$118 | $170.37 | ~30% above | ~12% |
| EZCORP (EZPW) | ~$16 | $23.38 | ~31% above | ~12% |
| Nelnet (NNI) | ~$70 | $110.08 | ~37% above | ~9% |
| World Acceptance (WRLD) | ~$66 | $125.65 | ~47% above | ~6% |
| Credit Acceptance (CACC) | ~$223 | $454.08 | ~51% above | ~6% |
| Enova (ENVA) | ~$82 | $169.45 | ~52% above | ~8% |
| FirstCash (FCFS) | ~$58 | $178.07 | ~67% above | ~5% |

[Inference] These cheap-looking prices are the market pricing in a rate cap, rising losses or both. A 10% card cap would hit Synchrony and Bread hardest (card yields 22-27%), Capital One less (cards ~75% of its net interest income in Q3 2026, per Journal Arta). Sallie Mae and the installment lenders are outside a card cap but are exposed to credit losses.

## The 10 picks for deep dives, in order

Biggest first, then small and mid-size. Each deep dive sets the real buy price and must test the rate cap and a recession.

1. Capital One (COF): the biggest card lender, now with its own network (Discover). Rough buy ~$118 vs $170.37.
2. Synchrony (SYF): biggest store-card lender, ~20% ROE for ten years, at a rough buy price; most exposed to a card rate cap.
3. Ally (ALLY): biggest independent car lender with a large online bank; ROE weak since 2023. Rough buy ~$28 vs $36.96.
4. OneMain (OMF): biggest personal-loan lender to near-prime borrowers, ~20% ROE, pays most of it out (yield ~7.9%). Rough buy ~$41.
5. Credit Acceptance (CACC): subprime car lending through dealers, high ROE, heavy buybacks, loss forecast reset in Q3 2026. Rough buy ~$223.
6. Enova (ENVA): online lender with fast growth and ~20% ROE. Rough buy ~$82.
7. Bread Financial (BFH): store cards, highest card yields, below book value. Rough buy ~$72.
8. Sallie Mae (SLM): private student loans, gains from federal loan limits, guidance cut in Q3 2026; below a rough buy price.
9. FirstCash (FCFS): largest pawn operator, steady through cycles, expensive (19x). Rough buy ~$58.
10. Regional Management (RM): small installment lender at 0.7x book, near a rough buy price.

Backups: EZCORP (EZPW), World Acceptance (WRLD).

## Deep dive results (Dec 21, 2026, all Watch)

| Company | Buy price | Close Dec 21 | Gap | Expected a year | Main point |
|---|---|---|---|---|---|
| Synchrony (SYF) (full study Dec 24) | $52.11 (was $59.15) | $63.49 (Dec 23) | 22% above | ~14% (no cap) | Buy price counts only if no harsh cap; $39 or less with a lasting 10-15% cap |
| Regional Management (RM) (full study Dec 24) | $24.98 (was $26.73) | $29.27 (Dec 24) | 17% above | ~16% | 0.77x tangible book; loans tripled in ten years, pre-tax profit +58%; losses ~12%, debt 4.6x equity; 2026 profit helped by partnership fees booked early |
| Sallie Mae (SLM) | $12.37 (full deep dive Dec 25; was $13.17) | $15.52 | 25% above | ~14% | 2026 guidance raised in April, cut by a third in October; 37% of 2025 profit was loan-sale gains; study's rough price counted preferred as book |
| Bread Financial (BFH) (full study Dec 25) | **Too hard**, reference $66.09 (was $73.87) | $87.59 (Dec 24) | 33% above | ~12% (no cap) | Even an 18% cap that counts late fees loses money; open $750M lawsuit over the 2021 spin-off, ~$20 a share |
| Ally (ALLY) | $28.93 (full deep dive Dec 25; was $32.29) | $38.25 | 32% above | ~13% | ROE 9.6% over ten years, 8.7% without the used-car boom; ~15% of car loans extended or changed; GM and Ford got conditional approval for their own banks |
| OneMain (OMF) (full study Dec 29) | $38.35 (was $54.21, $40.37 under the dropped 20% rule); fair value ~$59 | $54.33 (Dec 29) | 42% above | ~10% | Best of the direct personal lenders, but EPS flat since 2019, 2025 loans going bad faster, 13 states suing over add-on insurance |
| Enova (ENVA) | $118.28 | $169.45 | 43% above | ~11% | Fast growth, record profit, ~8% of loans written off a quarter |
| Capital One (COF) | $116.35 | $170.37 | 46% above | ~10% | Most exposed big bank to the card cap |
| Credit Acceptance (CACC) | $307.45 | $454.08 | 48% above | ~10% | Collection forecast cut in Q3 2026 |
| FirstCash (FCFS) | $78.72 | $178.07 | 126% above | ~6% | Good pawn business at ~19x earnings |
| Backup: EZCORP (EZPW) | $13.69 | $23.38 | 71% above | ~9% | Record pawn year after buying SMG; weak 2017-2023 record |
| **EZCORP, full study 2026-12-29** | $11.44 | $21.91 | 92% above | ~8% if gold stays | Replaces the rows above: average business, fair value $17.60; a third of FY2026 profit was gold sold for melting; about $1.44 a share at today\'s gold |
| Backup: World Acceptance (WRLD) | $63.11 | $125.65 | 99% above | ~3% | No growth, ~17.6% charge-offs, buyback-driven |
| Farmer Mac (AGM) (full study Dec 30) | $113.85 (was $146.60); fair value $175 | $169.66 (Dec 29) | 49% above | ~10% | Government-chartered farm lender: near-Treasury funding, 32x common equity, 0.56% on assets; weak farm loans 1.7% to 4.6% since 2023; lost almost all equity in 2008 on investments |

[Inference] None is a buy today. Synchrony and Regional Management are closest; for the card lenders, the 10% rate cap decides the case, so wait for Congress. Write-ups in each company folder.

## Watch, not now

PRAA and ECPG (debt buyers, a different business; later).

## Too hard

Nelnet (NNI: mix of a running-off student loan book, loan servicing, a bank and other ventures; the controlling family holds most votes [Reference]); SoFi (SOFI), Affirm (AFRM) and Upstart (UPST): no full credit cycle as profitable lenders yet [Inference]; Navient (NAVI): running off.

## Data and sources

Webull snapshot (prices, book value per share, EPS) and annual financial indicators 2016-2025 for COF, SYF, ALLY, CACC, OMF, SLM, ENVA, FCFS, BFH, WRLD, EZPW, RM, NNI (pulled Dec 21, 2026). Credit Acceptance Q3 2026 results release (finviz copy). Sallie Mae Q3 2026 coverage (IBTimes). Card rate cap: Zacks article (Trump's Nov 21, 2026 comments; Sanders-Hawley bill Feb 2025), Journal Arta (Dec 17, 2026; Q3 2026 card yields). Company lists: `industries/banks/_companies.md` (most lenders), `industries/retail/_companies.md` (FCFS, EZPW), `industries/payments/_companies.md` (AFRM).
