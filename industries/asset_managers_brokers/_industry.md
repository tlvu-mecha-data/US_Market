# Industry: Asset managers, brokers and investment banks

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: neutral  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-24 (TROW full deep dive; the rest 2026-12-19)
Valuation type: Operating (EV / owner earnings) for fee businesses; Financial (P/B tied to ROE) for balance-sheet brokers and investment banks.

> **Verdict in one paragraph.** Fee-based money managers are capital-light (ROE 20-30%) but their revenue follows markets,
> and active managers keep losing money to index funds. Alternative managers (Blackstone, KKR, Apollo) grow faster but
> depend on performance fees and, in 2026, on private-credit sentiment. Balance-sheet firms (Schwab, Interactive Brokers,
> Morgan Stanley, Goldman) are bank-like: Schwab and IBKR earn much of their profit on client cash. The best businesses are
> **Interactive Brokers**, **BlackRock**, **Schwab** and **SEI**, but they are priced for it. The closest to our 20% target
> are the unloved active managers. **T. Rowe Price** was redone on 2026-12-24: ~9% a year expected, buy $69.61 (was $85).
> **Federated Hermes** is at ~14%, buy $48 (lean pass). Wind **neutral**: markets and
> savings grow over time; fee pressure and the shift to ETFs are permanent headwinds for active managers.

> Labels: **[Fact]** company filings or SEC data · **[Inference]** our own reasoning · **[Reference]** news or third party.
> Numbers: SEC EDGAR companyfacts pulled 2026-12-18/19 by `data/peer_metrics.py` (34 companies) and `data/latest_quarter.py`;
> prices Webull close 2026-12-18. Exchanges and data firms (CME, ICE, TW, MKTX...) are in `financial_data_exchanges`.

## 1. Industry economics

| Group | Companies | Economics |
|---|---|---|
| Traditional asset managers | BLK, TROW, BEN, IVZ, AMG, FHI, AB, APAM, VCTR, WT | Fees as a % of assets; margins 25-45%; active managers shrinking |
| Alternative managers | BX, KKR, APO, ARES, CG, TPG, BAM | Management fees + performance fees; GAAP profit noisy |
| Wealth / platforms | SCHW, IBKR, LPLA, RJF, SF, AMP, SEIC | Interest on client cash + advisory fees; rate-sensitive |
| Investment banks and advisers | GS, MS, JEF, EVR, HLI, PJT, LAZ, PIPR, MC | Deal and trading cycles; pay ~55-60% of revenue |

- Operating margin is not meaningful for GS and IBKR (interest-heavy revenue lines); shown blank above 100%.
- Retained earnings test: fee managers pay out most profit, so the test matters little; where it fails (BLK 5c company
  basis) it shows deals paid with shares.

## 2. Peer table

USD millions; FY = last fiscal year in SEC data. ROE on start-of-year equity (n/m when equity tiny or negative).
| Ticker | FY | Revenue | Net income | Op. margin last | Op. margin 10y | ROE 10y avg | ROE worst | Retained (company) | Retained per share 10y | Revenue growth 10y | SBC/revenue | Share count change 5y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MS | 2025 | 70,645 | 16,861 | 31% | 46% | 12% | 8% | 16c | 20c | 7% | 3% | -2% |
| GS | 2025 | 58,283 | 17,176 |  | 98% | 11% | 5% | 44c | 18c | 6% | 6% | -12% |
| APO | 2025 | 32,049 | 3,492 | 23% | 21% | 22% | -52% | 66c |  |  | 2% | 6% |
| BLK | 2025 | 24,216 | 5,553 | 29% | 46% | 14% | 12% | 5c |  |  | 5% | 6% |
| SCHW | 2025 | 23,921 | 8,852 | 48% | 50% | 15% | 10% | 61c | 20c | 14% | 1% | 26% |
| KKR | 2025 | 19,464 | 2,370 | 51% | 61% | 17% | -3% | 4c |  |  | 4% |  |
| AMP | 2025 | 18,911 | 3,563 | 24% | 21% | 46% | 18% | 111c | 17c | 4% | 1% | -22% |
| RJF | 2026 | 17,539 | 2,368 |  | 12% | 17% | 12% | 10c | 17c | 12% | 1% | -6% |
| LPLA | 2025 | 16,989 | 863 | 9% | 12% | 42% | 27% | 10c | 14c | 15% | 0% | -2% |
| BX | 2025 | 14,450 | 3,019 | 53% | 53% | 36% | 15% |  |  | 12% | 10% | 12% |
| JEF | 2025 | 10,824 | 631 | 8% | 19% | 6% | 1% | -12c | 15c | -1% | 1% | -23% |
| BEN | 2026 | 9,415 | 1,075 | 12% | 18% | 9% | 4% |  | -18c | 4% | 2% | 5% |
| TROW | 2025 | 7,315 | 2,087 | 30% | 39% | 27% | 17% | -24c | 11c | 6% | 3% | -5% |
| IVZ | 2025 | 6,377 | -726 | -11% | 14% | 6% | -5% |  | -114c | 2% | 1% | -2% |
| SF | 2025 | 6,348 | 684 | 27% | 19% | 12% | 3% | 8c | 15c | 10% | 3% | -4% |
| BAM | 2025 | 4,817 | 2,398 | 61% | 62% | 88% | 74% |  |  |  | 3% |  |
| CG | 2025 | 4,780 | 809 | 27% | 29% | 26% | -9% | 35c | 34c | 5% | 8% | 3% |
| ARES | 2025 | 4,756 | 527 | 27% | 28% | 23% | 4% |  |  | 19% | 16% |  |
| TPG | 2025 | 4,670 | 185 | 16% | 5% | 3% | 1% |  |  |  | 17% |  |
| EVR | 2025 | 3,880 | 592 | 21% | 24% | 37% | 17% | 14c | 21c | 12% | 17% | -1% |
| VIRT | 2025 | 3,632 | 468 | 34% | 30% | 25% | -6% |  |  | 16% | 3% | -30% |
| LAZ | 2025 | 3,186 | 237 | 10% | 17% | 38% | -14% |  | -119c | 3% |  | -6% |
| HLI | 2025 | 2,618 | 426 | 20% | 22% | 22% | 17% | 25c | 21c |  |  | -0% |
| IBKR | 2025 | 2,440 | 984 |  |  | 16% | 8% | 29c | 26c | 7% | 5% | 32% |
| SEIC | 2025 | 2,297 | 715 | 27% | 26% | 29% | 24% | 53c | 14c | 6% | 2% | -15% |
| AMG | 2025 | 2,074 | 717 | 57% | 47% | 17% | 0% | 94c | 11c |  |  | -29% |
| PIPR | 2025 | 1,904 | 281 | 20% | 13% | 11% | -8% |  | 55c | 11% | 7% | 19% |
| FHI | 2025 | 1,801 | 403 | 29% | 27% | 31% | 22% |  | 23c | 7% | 2% | -22% |
| PJT | 2025 | 1,714 | 180 | 20% | 17% | 96% | -112% |  |  | 15% | 14% |  |
| VCTR | 2025 | 1,306 | 330 | 37% | 37% | 24% | -2% | 29c | 27c | 18% | 2% | -10% |
| APAM | 2025 | 1,197 | 290 | 33% | 36% | 101% | 38% |  |  | 4% | 2% | 18% |
| WT | 2025 | 494 | 109 | 35% | 32% | 14% | -11% | 187c | 17c | 5% | 4% | -3% |

## 3. Deep dives (2026-12-19, lean)

| Ticker | Type | Intrinsic | Buy price | Price 2026-12-18 | Expected return at price | Margin | Note |
|---|---|---|---|---|---|---|---|
| TROW (redone 2026-12-24) | active manager | $104 | **$70** | $95.12 | 8.6% | 30% | Profit shrinks in normal markets; clients leave at 3.5% a year |
| FHI (redone 2026-12-25) | money funds | $60 | **$36** | $59.71 | 7.6% | 30% | Half of sales from money funds; near-zero rates would cost ~40-50% of operating profit |
| CNS (full study 2026-12-30) | property and preferred funds | $47 | **$33** | $63.47 | 8.1% | 30% | Clients stayed since 2021 and the fee held; costs grew faster than sales; one asset class |
| AMP (redone 2026-12-25) | advisers + funds + insurer | $578 | **$298** | $484.98 | 7.9% | 30% | Profit at a market high; big adviser teams leaving |
| HLI | adviser | $125 | **$87** | $128.20 | 9.5% | 30% | Restructuring leader |
| IBKR | broker | $41 | **$29** | $81.37 | 7.8% | 30% | Best business; 6x book |
| BX | alternatives | $87 | **$56** | $113.67 | 6.8% | 35% | OE an estimate |
| SEIC | platform | $90 | **$60** | $102.00 | 6.4% | 25% | Steady |
| SCHW | broker | $64 | **$45** | $92.78 | 5.4% | 30% | Cash-sweep earner |
| GS | investment bank | $592 | **$415** | $822.92 | 4.6% | 30% | Peak year TTM |
| MS | investment bank + wealth | $120 | **$84** | $168.21 | 4.4% | 30% | Peak year TTM |
| BLK | asset manager | $641 | **$442** | $1,106.31 | -0.9% | 25% | EV/OE 32x |

All Watch. **Watch not now:** KKR, ARES, CG, AMG, AB, APAM, VCTR, WT, EVR, PJT, LPLA, RJF, SF.
**Too hard:** VRTS (full deep dive 2026-12-25: client money down 26% in 23 months, owes almost its market value; reference $43 vs $102.81), APO (GAAP loss TTM, Athene insurance balance sheet), IVZ (loss year, impairments), BEN (falling margins,
Western Asset SEC probe 2024-25 [Reference]), TPG (ROE 3%), STEP (loss), JEF (low ROE, First Brands exposure 2025
[Reference]), LAZ, VIRT, GLXY (crypto).

## 4. Method notes

- BLK deal amortisation (~$0.5bn) and BX owner earnings (blend of GAAP and distributable earnings) are estimates (TODO).
- 2026-12-24 (TROW deep dive): split a fund manager's asset growth into markets, client flows and fee rate before choosing growth. Count seed money as zero, stakes at a discount, and take owed bonuses out of cash. TODO: redo BEN and IVZ this way (FHI done 2026-12-25).
- 2026-12-24 (GAIN deep dive): for a listed lending fund (BDC), check four things before the yield: loan income without one-time fees against the regular payout; sale results against the last year-end values; whether the fee set aside on paper gains is already out of asset value (it usually is); and any approval to sell shares below asset value. Use the 20-year return on asset value, since ten years can hinge on one sale.
- 2026-12-25 (SLRC deep dive): when a lending fund owns whole lenders, its asset value rests on them. Read their own accounts (exhibits 99 of the 10-K): value carried against their book, against their average profit, and what they paid the fund against what they earned. Also check loan income against total profit, because loan income leaves out losses (SLRC: $2.07 a share in ten years). A payout set near 1.75% of asset value a quarter is held up first by the manager's profit fee, so it is safer than its cover ratio looks, but not safe from bad loans.
- 2026-12-25 (XP deep dive): when a broker with its own bank shows a tax rate far below the law, value it on a normal tax and say where the gap comes from. Split its revenue into fees and income from financial instruments; if the second part is large and not broken down, raise the margin of safety. A dividend paid after the balance sheet date must come out of book.
- 2026-12-25 (OWL deep dive): for a manager of private loans, find the fees that come from funds savers can leave each quarter, and read those funds' own reports for requests, new sales and non-paying loans. Reported fee profit leaves out stock pay; count partners' units, unvested shares and shares promised to sellers. Owl moved from Watch $7.90 to Too hard (reference $5.03).
- 2026-12-25 (CG deep dive): fee profit of private-fund managers leaves out stock pay, and firms can lift it by paying staff in stock or in a bigger share of gains. Show fee profit after stock pay for every year, restate old gains at today's split with staff, and count either the yearly gains or the paper balance, never both. TODO: redo ARES, BX and TPG this way (KKR done 2026-12-29). Carlyle: buy $30.82 to $23.43.
- 2026-12-25 (FHI deep dive): for a manager of money-market funds, find the fees it gave back in 2009-15 and 2020-22, take only the part it carried itself (sellers carry about two thirds), and scale it per $100 to today's funds. Then take off a yearly charge for how often rates sit near zero. A good-rate year is not a normal year. FHI: buy $47.94 to $36.07.
- 2026-12-25 (VRTS deep dive): never value a fund manager on book when book is goodwill. For a holding company of managers, show client money by manager, list everything owed to sellers and partners it must buy out, and check what each purchase brings in now against what it brought at the start. Virtus: Watch $82.09 to Too hard (reference $42.99).
- 2026-12-25 (AMP deep dive): for an adviser network, show each year the number of advisers, how many stay, loans to advisers and managed money coming in as a share of the opening balance. Split profit into fees and interest on idle cash, and charge the average yearly cost of annuity guarantees that adjusted profit leaves out. Judge return on equity again with bought-back shares put back. TODO: redo LPLA, RJF and SF this way. Ameriprise: buy $383.45 to $298.28.
- 2026-12-25 (KBDC deep dive): some lending funds cap the manager's profit fee by past losses. That is fair, but it lifts loan income just when loans go bad. Compare the fee charged with the full rate and restate the payout cover (KBDC Q3 2026: $0.46 shown, ~$0.40 at the full fee). Strip fee waivers from the listing year, and look for a lender among the borrowers. KBDC: buy $9.43 to $8.25.
- 2026-12-25 (NCDL deep dive): for a lending fund that listed lately, restate the private years at today's fees before averaging them (NCDL: 8.1% became 6.4%). Track the share of loans the manager itself rates as weak, not only the ones that stopped paying, because reworked loans leave that list. NCDL: buy $8.75 to $7.24.
- 2026-12-25 (BCSF deep dive): when a lending fund owns joint ventures, add its share of their debt to its own (BCSF: 1.25x shown, about 2.1x in full), and check how much of the bottom layer (its shares in the venture) is left before losses reach its notes. Take a declared special payout out of asset value, and restate loan income for debt that was just refinanced. BCSF: buy $7.66 to $6.80.
- 2026-12-29 (KKR deep dive): when a manager owns an insurer, read the insurer's own accounts: net profit, money put in by the parent, dividends paid up. KKR showed $1.1B of insurance profit for 2025; Global Atlantic's accounts show a $1.2B net loss and $2.8B put in. Value the insurer apart at a discount, and check what the price is with the insurer at zero.
- 2026-12-30 (CNS full study): test a fund manager's edge by comparing its big funds with the cheapest index fund after fees over the same dates, not with the company's own count of funds ahead. Check too whether "net inflows" include reinvested payouts: set the payouts against them. And ask what the kept money earns when extra dividends stop.
