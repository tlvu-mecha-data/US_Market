# V — Visa Inc.

> **Current buy price: $170.50** (2026-12-29: fair value $243.58 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | payments (card networks) |
| Exchange | NYSE (class A) |
| Updated | 2026-12-17 |
| Status | **Watch** — wonderful business, price far above our buy price |
| Intrinsic value (USD/share) | **$244** base case (redone 2026-12-17; old range $207–$379 before the share-pay fix, section 6) |
| Buy price (USD/share) | **$171** (was $163 before the share-pay fix; price on 2026-12-16: $418.96) |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity (5y avg) | 50.5% (FY2022–FY2026); 41% 10y avg |
| $ earned per $1 retained (5y) | Company basis: n/a (paid out 102% of profit). Per share: **$0.21** ✅ |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not
> verified · **[Guess]** an assumption we chose. Fiscal year ends 30 September. Money in USD millions.

## 0. Thesis summary

- **How it makes money:** Visa runs the rules and the switch (VisaNet) between ~5 billion cards and the merchants that take
  them. It charges banks and processors a small fee on every dollar and every transaction (net take rate ~0.30% of payments
  volume), plus a richer fee on cross-border spending and a growing set of add-on services. It never lends money, so it
  carries no credit risk. [Fact: 10-K FY2026 Item 1 and Note 1]
- **Why it is great:** the two-sided network (shoppers carry Visa because merchants take it, and the reverse) is the strongest
  moat in the payments folder. 61–66% operating margin for 8 years, ROE on start-of-year equity 31% → 62%, profit turns into
  cash (CFO/NI 1.13 over 10 years), and per-share earnings grew 17% a year for 10 years while all profit was paid out.
- **Management:** competent, shareholder-friendly in what it does with cash (no debt-funded empire building, 20% fewer shares
  since FY2017). Pay is rich ($36.7M for the CEO in FY2026 plus a $50M performance option in November 2026) and insiders only
  sell. Honest in disclosure; nothing in the red-flag list.
- **Biggest risk:** regulation and courts, not competitors. The DOJ debit monopoly case (trial likely 2028), US routing laws
  (Credit Card Competition Act), the merchant interchange cases, and governments building free instant-payment rails abroad
  (Pix, UPI) can all lower what Visa earns per transaction. A second, quieter risk is price: at 37× owner earnings the
  market already pays for ~11–12% growth for a long time.
- **Valuation and buy price:** normalised owner earnings $22.3B; EV/OE 35.5× (OE yield 2.8%). Base-case intrinsic value $244,
  after a 30% margin of safety **$171**; highest price for 20% a year $200. **Buy price $171.** Price is ~2.6× that. At
  today's price we expect ~2% a year if the multiple falls to 22×, ~8% if it stays at 30×. Not a buy; keep on the dashboard.

## 1. How the business makes money

### 1.1 Products, customers, channels

Visa's clients are financial institutions (thousands worldwide; TODO: need exact count) plus processors, fintechs and big sellers. Banks issue Visa credit,
debit and prepaid cards; acquirers sign up merchants. Visa does **not** issue cards, set interest rates or lend. [Fact: 10-K
FY2026 Note 1]

Three business lines [Fact: 10-K FY2026 Item 1]:
1. **Consumer payments** — the card network: authorisation, clearing and settlement of card payments; tap to pay, tokens
   for online and in-app payments, Visa Pay to connect local wallets.
2. **Commercial and money movement (CMS)** — business cards, B2B payments, Visa Direct (push payments to cards and accounts).
3. **Value-added services (VAS)** — issuer processing (Visa DPS, Pismo, Prisma in Argentina), fraud and risk tools
   (Featurespace, BioCatch pending), open banking (Tink), consulting and marketing. VAS revenue **$14.2B in FY2026, +31%**
   ($8.8B in FY2024) [Fact: 10-K FY2026 MD&A], about 31% of net revenue.

Scale vs other networks, calendar 2025 [Fact: 10-K FY2026 Item 1, from the Nilson Report]:

| Network | Payments volume ($B) | Transactions (B) | Cards (M) |
|---|---|---|---|
| **Visa** | **14,567** | **336** | **5,142** |
| Mastercard | 8,812 | 223 | 3,377 |
| American Express | 1,888 | 13 | 153 |
| JCB | 342 | 7 | 178 |
| Diners/Discover | 257 | 4 | 72 |

Visa is ~1.65× Mastercard and ~8× American Express by volume.

### 1.2 Revenue by type and region

| Revenue line (USD m) | FY2024 | FY2025 | FY2026 | Driver | Source |
|---|---|---|---|---|---|
| Service revenue | 16,114 | 17,539 | 19,918 | Payments volume (prior quarter) | 10-K FY2026 MD&A |
| Data processing revenue | 17,714 | 19,993 | 23,374 | Processed transactions (281B, +9%) | " |
| International transaction revenue | 12,665 | 14,166 | 15,251 | Cross-border volume (+15% ex Europe) | " |
| Other revenue | 3,197 | 4,053 | 5,677 | Advisory, licensing, VAS | " |
| Client incentives (paid to banks/merchants) | (13,764) | (15,751) | (18,317) | Contracts to win and keep issuers | " |
| **Net revenue** | **35,926** | **40,000** | **45,903** | | " |
| of which U.S. | 14,780 | 15,633 | 17,423 | +11% in FY2026 | " |
| of which International | 21,146 | 24,367 | 28,480 | +17% in FY2026 | " |

Visa reports one segment. Operating margin (GAAP): FY2019 65.3%, FY2020 64.5%, FY2021 65.6%, FY2022 64.2%, FY2023 64.3%,
FY2024 65.7%, FY2025 60.0%, FY2026 61.2%. The last two years fell only because of litigation charges ($2.56B and $1.76B);
before them the margin was 66.4% and 65.1%. [Fact: SEC companyfacts; Inference for the ex-litigation figures]

### 1.3 Revenue drivers and cost structure

- **Volume** grows with nominal spending: payments volume +10% in the 12 months to June 2026 ($15.3T), +7% the year
  before; US +8%, international +12% [Fact: 10-K FY2026 MD&A]. Inflation helps because fees are a percent of value.
- **Price**: net revenue ÷ payments volume rose from 0.277% (FY2024) to 0.299% (FY2026) [Inference from 10-K figures]. Every
  revenue line in FY2026 cites "select pricing modifications" [Fact]. That is pricing power, and also what regulators and
  merchants attack.
- **Mix**: cross-border is the richest line (international transaction revenue = 33% of gross revenue before incentives) and
  the most cyclical (it collapsed in 2020).
- **Client incentives** are the main competitive cost: 28.5% of gross revenue in FY2026 (27.7% in FY2024) [Inference from
  10-K]. Big issuers (Chase, Citi, Capital One) play Visa against Mastercard at each contract renewal.
- **Costs are mostly fixed** (staff $7.9B, marketing $2.3B, D&A $1.4B): each extra transaction is almost pure profit. This is
  why the margin stays above 60%.

### 1.4 Capital needs

Almost none. Capex (data centres, technology) was $1.67B in FY2026 = 3.6% of net revenue, roughly 1.2× D&A. Working capital
moves with settlement timing (settlement receivable and payable roughly net out). Visa also spends $0.7–1.9B a year on
acquisitions (5-year average $0.9B) and agreed to buy BioCatch for $2.4B in August 2026. [Fact: 10-K FY2026 cash flow and
MD&A] We count acquisition spend as a cost in owner earnings (methodology 03).

## 2. Industry and competitive position

### 2.1 Industry structure (summary of `../_industry.md`)

Payments is a tailwind industry, but nearly all its profit lands at the two open networks (Visa, Mastercard). Issuers carry
the credit risk; processors fight on price. Regulation and government-built instant payment (RTP) rails are the main threats.
Visa itself lists RTP networks in over 100 countries (FedNow, Pix, UPI) as competitors that "may extend into additional
payment flows over time", and cross-border RTP links (PayNow–UPI) as competition for its cross-border business. [Fact: 10-K
FY2026 Item 1, Competition]

### 2.2 Peers (5-year averages, from `../_industry.md`)

| Metric | V | MA | AXP |
|---|---|---|---|
| Operating margin | 63% | 55% | (bank) |
| ROE (start-of-year equity) | 51% | 173%* | 35% |
| $ per $1 retained, per share | 21% | 23% | 30% |
| CFO / net income | 1.1 | 1.1 | 1.9 |
| SBC / revenue | 2% | 2% | 1% |
| Share count, 5 years | −14% | −10% | −14% |
| Net debt / operating income | 0.3× | 0.6× | (bank) |
| Payments volume growth FY2026 | +10% | n/a | n/a |
| P/E on last FY EPS (2026-12-17) | 34× | 34–39× | 17× |

\* Mastercard's equity is tiny because of buybacks; ROE there means "needs no capital".

Visa has the higher margin and the larger network; Mastercard grows ~1–2 points faster and leans more on services. They are
the same bet on the same moat with the same regulators.

### 2.3 Moat and the numbers that prove it

**The moat:** a two-sided network that took 50+ years to build, accepted in 200+ countries and on 5.1 billion cards. A new
network needs both merchants and cardholders at once; Discover tried for 40 years and stayed at ~2% of Visa's volume
[Fact: Nilson table above; Inference]. On top: the brand that consumers trust, the rulebook (who pays for fraud and disputes)
and switching costs for issuers (multi-year contracts, incentives, processing on VisaNet).

**Proof in the numbers [Fact: SEC data; Inference]:**
- Operating margin 61–66% every year FY2019–FY2026, including COVID (64.5% in FY2020).
- ROE on start-of-year equity rose from 31% (FY2018) to 62% (FY2026) while equity stayed at $33–39B. That is a business that
  grows without needing more capital.
- Return on all invested capital (equity + debt − cash, goodwill included): FY2026 after-tax operating income $23.6B ÷ $44.1B
  = **~54%**. Tangible equity is **negative** (−$12B: goodwill $20.8B and intangibles $27.4B exceed equity of $36.1B), so
  return on tangible capital is effectively unlimited. Most of the intangibles are the 2016 Visa Europe purchase.
- Take rate rising, not falling (0.277% → 0.299% in two years) even with incentives growing.

**Is the moat widening or narrowing? [Inference]**
- Widening: tokens (Visa runs the tokens behind Apple Pay and most online card-on-file payments), tap to pay, VAS growing
  31%, and "agentic commerce" needing trusted credentials. Stablecoin firms so far *join* Visa (225+ stablecoin-linked card
  programmes) rather than replace it [Fact: 10-K FY2026 Item 1].
- Narrowing, slowly, in some markets: in Brazil and India the central bank's free rail took small everyday payments from
  cards. The same could happen in Europe (the ECB's digital euro and the EPI/Wero wallet). The US has no such pressure yet
  (FedNow is small).
- Net: wide moat in the US and in cross-border; under pressure at the edges abroad.

### 2.4 Bad years

COVID FY2020: net revenue −5%, net income −10%, operating margin still 64.5%, dividend raised, buybacks continued
($8.1B). Recovered fully in FY2021. [Fact: SEC data] Visa is cyclical only through cross-border travel.

## 3. Management and capital allocation

### 3.1 People and ownership

- CEO Ryan McInerney (since February 2023; joined from JPMorgan in 2013, Visa president before). Chair John Lundgren
  (independent). CFO Chris Suh. [Fact: DEF 14A filed 2026-12-09]
- CEO owns 320,690 shares (~$134M at $419) plus 523,848 options exercisable within 60 days; all directors and officers
  together own <1% [Fact: DEF 14A, ownership as of 2026-12-01]. Professional managers, not owners, but meaningfully invested.
- Board: no dual-class control. Class B/C shares and preferred stock exist only for the 2008 IPO and 2016 Visa Europe
  litigation protection; they convert into class A and carry no control rights for insiders. 15% ownership cap per holder.

### 3.2 Honesty: guidance vs results

Visa gives annual guidance as growth ranges ("low-teens net revenue growth"); the proxy shows FY2026 adjusted net revenue
growth 14.0% vs a plan of 11.0%, and adjusted EPS growth 16.3% vs 10.6% [Fact: DEF 14A 2026, VIP scorecard]. Performance
share EPS targets for FY2024–FY2026 were beaten each year (EPS $9.98/$11.37/$13.15 vs targets $9.78/$11.17/$12.63).
TODO: need guidance vs actual for FY2020–FY2023 from earnings call transcripts.

The 10-K is plain about risks: it names RTP networks, agentic AI and closed-loop rivals as threats and lists every lawsuit.
A securities class action claiming Visa hid the DOJ issues was **dismissed without leave to amend** (June 2026) and the
derivative suits were voluntarily dropped (September 2026) [Fact: 10-K FY2026 Note 20].

### 3.3 Capital allocation FY2017–FY2026 (10 years, USD m) [Fact: SEC companyfacts, 10-K cash flow statements]

| | Total |
|---|---|
| Net income | 147,792 |
| Operating cash flow | 167,050 (1.13× net income) |
| Capex | 10,061 |
| Acquisitions (excl. Visa Europe in FY2016) | 5,804 |
| Dividends | 32,145 |
| Share repurchases (gross) | 118,650 |
| Debt, end FY2016 → end FY2026 | 15.9B → 22.1B (+6B in 10 years) |

- Diluted shares: 2,395m (FY2017) → 1,907m (FY2026 weighted), −20%, −2.5% a year, net of SBC [Fact: 10-K / Webull].
- Average buyback price FY2026 ~$336 (61m shares for $20.5B) and FY2025 ~$337 [Inference from 10-K]. That is ~30× earnings
  and above our conservative intrinsic value. Buybacks still raised per-share value because Visa grows fast, but they were
  done at full prices, not at a discount. [Inference]
- The big one: **Visa Europe (June 2016)**, ~€18.7B (cash, preferred stock and a deferred payment) [Reference: Visa press
  release 2015]. It reunited the network and removed a rival risk; no write-down since. We can't measure its return
  separately because Visa does not report Europe on its own. TODO: need Europe revenue to test it.
- Acquisitions since are small and in VAS (Tink 2022, Currencycloud 2021, Pismo 2024, Featurespace 2024, Prisma/Newpay 2026,
  BioCatch pending). No goodwill write-downs in the 10 years. [Fact: goodwill grew $15.1B → $20.8B steadily]

### 3.4 Pay, SBC, insiders

- CEO total pay $36.7M (FY2026), $31.6M (FY2025), $26.0M (FY2024) [Fact: DEF 14A]. Plus a **$50M performance stock option**
  granted 2026-11-18 that vests only if the stock reaches $500 / $550 / $600 for 30 days within 7 years, with service vesting
  in years 3–5 [Fact: 8-K 2026-11-23]. [Inference] Rich, but the option rewards share price, and the annual long-term award
  is 50% performance shares tied to 3-year EPS and relative TSR. The VIP bonus uses "VIP adjusted" growth figures — a minor
  flag (adjusted, not GAAP), though Visa's adjustments are mostly the covered litigation, which is reasonable.
- SBC $928M = 2.0% of net revenue, flat as a share of revenue; fully offset by buybacks. Not a flag.
- Insider trades: only sales, mostly of vested awards and option exercises (e.g. CFO, president of technology, chief people
  officer at $314–$429 in 2026); no open-market buying [Reference: Webull insider data]. Normal for a large company; not a
  red flag, not a vote of confidence either.

## 4. Financials and owner earnings

### 4.1 Summary (USD m; from `valuation.md` and SEC data)

| Year | Net revenue | Net income | CFO | D&A | Capex | SBC | Owner earnings | Equity (end) | ROE (start equity) | Diluted shares (m) | Diluted EPS | OE/share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FY2017 | 18,358 | 6,699 | 9,317 | 556 | 707 | 235 | 6,106 | 32,760 | 20.4% | 2,395 | 2.80 | 2.55 |
| FY2018 | 20,609 | 10,301 | 12,941 | 613 | 718 | 327 | 10,180 | 34,006 | 31.4% | 2,329 | 4.42 | 4.37 |
| FY2019 | 22,977 | 12,080 | 12,784 | 656 | 756 | 407 | 11,195 | 34,684 | 35.5% | 2,272 | 5.32 | 4.93 |
| FY2020 | 21,846 | 10,866 | 10,440 | 767 | 736 | 416 | 10,296 | 36,210 | 31.3% | 2,223 | 4.89 | 4.63 |
| FY2021 | 24,105 | 12,311 | 15,227 | 804 | 705 | 542 | 11,614 | 37,589 | 34.0% | 2,188 | 5.63 | 5.31 |
| FY2022 | 29,310 | 14,957 | 18,849 | 861 | 970 | 602 | 12,991 | 35,581 | 39.8% | 2,136 | 7.00 | 6.08 |
| FY2023 | 32,653 | 17,273 | 20,755 | 943 | 1,059 | 765 | 17,121 | 38,733 | 48.5% | 2,085 | 8.28 | 8.21 |
| FY2024 | 35,926 | 19,743 | 19,950 | 1,034 | 1,257 | 850 | 17,984 | 39,137 | 51.0% | 2,029 | 9.73 | 8.86 |
| FY2025 | 40,000 | 20,058 | 23,059 | 1,220 | 1,482 | 897 | 19,876 | 37,909 | 51.3% | 1,966 | 10.20 | 10.11 |
| FY2026 | 45,903 | 23,504 | 23,728 | 1,403 | 1,671 | 928 | 22,981 | 36,111 | 62.0% | 1,907 | 12.32 | 12.05 |

Owner earnings = net income + D&A − maintenance capex (1.1× D&A) − SBC + covered litigation after tax − acquisitions.

Growth, 10 years (FY2016 → FY2026): net revenue 11.8% a year, diluted EPS 17.4% a year ($2.48 → $12.32), OE per share
~17.6% a year. Last 5 years (FY2021 → FY2026): net revenue 13.7%, EPS 17.0%, OE per share 17.8%. [Inference from the table]

**ROE (Buffett's way, start-of-year equity):** 5-year average 50.5%, 10-year 41%, worst of the last 5 years 39.8%. The rise
is real (margin held, revenue doubled) but also flattered by buybacks keeping equity flat. Judged on all invested capital
(~54%) it is still exceptional. [Inference]

**Retained earnings test:**
- Company basis (repo rule): Visa paid out 102% of FY2021–FY2025 profit (dividends + net buybacks), so nothing was retained
  to test → **n/a**. Paying it all out is the right call for a business that needs no capital.
- Per-share basis (fair test for a heavy buyer): (EPS FY2026 $12.32 − FY2021 $5.63) ÷ sum of (EPS − DPS) FY2021–FY2025
  ($31.82) = **$0.21 per $1 kept** ✅ (hurdle $0.20). [Inference; EPS and DPS from Webull income statement, checked against
  10-K FY2026]. Note the "kept" money here went mainly into buybacks at 25–35× earnings, which is why the figure is only just
  above the hurdle while the business itself earns 50%+ on capital.

### 4.2 Earnings quality, one-offs, GAAP vs adjusted

- **Litigation is the main gap between GAAP and "adjusted".** Litigation provision: $462M (FY2024), $2,562M (FY2025),
  $1,764M (FY2026) [Fact: 10-K]. Of these, $1,602M (FY2026) and $2,210M (FY2025) are **covered** US interchange litigation.
  Under the 2008 US retrospective responsibility plan, Visa pays covered losses from an escrow account and recovers the cost
  by cutting the rate at which class B shares (held by the original member banks) convert into class A. In FY2026 Visa put
  $1.28B into escrow and the as-converted class B count fell by 4M shares (effective price $349) [Fact: 10-K Note 15]. So
  for class A owners a covered payment works like a buyback, not a cost. **We add back covered litigation after tax** and
  keep uncovered litigation ($162M FY2026, $352M FY2025) as a normal cost. [Inference; this matches Visa's own non-GAAP]
- Unresolved covered claims: ~$15.9B of interchange fees at issue as of 2026-10-01 [Fact: 10-K MD&A]. The class B-3 stock
  that absorbs them is worth ~90M as-converted shares × $419 ≈ $38B, so the cover looks sufficient. [Inference]
- The **DOJ debit case is NOT covered** by the plan. Any fine or settlement there hits class A owners directly.
- **Europe:** covered European losses are recovered through the series B/C preferred stock; they don't touch net income
  while the preferred's value exceeds the losses [Fact: 10-K Note 5]. The preferred converts fully by 2028.
- Other: FY2017 net income was depressed by a one-off deferred tax charge (tax $5.0B vs $2.5B the next year); clean energy
  tax credit purchases of $1.9B a year in FY2025–26 lower the cash tax bill [Fact: 10-K FY2026 cash flow note]. Equity
  investment gains/losses are small (±$0.1B).
- CFO/NI 1.13 over 10 years. No capitalised-cost games found (capex/revenue stable at 3–4%).

### 4.3 Balance sheet (30 Sep 2026) [Fact: 10-K FY2026]

- Cash $12.9B + investment securities $1.2B; restricted litigation escrow $0.6B; debt $22.1B (current $2.7B, long term
  $19.4B), all fixed-rate senior notes; leases $0.9B. **Net debt ~$8B ≈ 0.3× operating income.** Interest expense $758M vs
  operating income $28.1B (37× cover).
- Customer collateral $4.3B sits on both sides of the balance sheet (held for settlement risk).
- Settlement exposure: Visa guarantees settlement between issuers and acquirers. Exposure is large intraday but backed by
  collateral; new Brazilian central bank rules will raise required collateral [Fact: 10-K Item 1A]. [Inference] This is the
  one balance-sheet risk that could ever matter, and it never has.
- Could survive two bad years with no outside capital? Easily: even a 50% fall in profit leaves ~$11B a year of cash flow.

## 5. Invert: what makes this investment fail?

1. **Regulators cap or reroute US fees.** The Credit Card Competition Act (reintroduced January 2026 with President Trump's
   endorsement; stripped from the housing bill in March 2026) would force a second, non-Visa/Mastercard network on large
   banks' credit cards [Reference: Durbin press release 2026-01-13; PYMNTS 2026-03-13]. Durbin-style debit routing in 2011
   already did this for debit. Our guess: if passed, US credit service and processing revenue could fall 10–20% over some
   years, i.e. 4–8% of total net revenue. [Guess]
2. **DOJ wins the debit case.** Filed September 2024; motion to dismiss denied June 2025; still in discovery; trial likely in
   2028 [Reference: Payments Dive 2026-08-20]. A loss could ban Visa's debit volume-incentive contracts and lower US debit
   pricing. US debit volume is $3.5T a year [Fact: 10-K]. Plus private debit class actions copying the DOJ case.
3. **Instant payment rails abroad.** Pix and UPI took everyday payments from cards in two big markets within ~5 years. If
   Europe's digital euro or Wero, or cross-border RTP links, do the same, international growth (62% of revenue, and the
   faster half) slows. [Inference]
4. **Big tech or AI agents own the customer.** Apple, Google or AI shopping agents could steer which credential is used and
   demand a slice, or route to bank accounts. Visa names this risk itself [Fact: 10-K Item 1A]. So far they run on Visa tokens.
5. **Paying too much.** The surest way to lose money here is the price. At 37× owner earnings, if growth slows to ~7% and the
   multiple falls to 22× (still not cheap), five-year returns are about zero. Even with 9% growth and a 30× exit, ~8% a year.

Bad case owner earnings [Guess]: US fee regulation + DOJ loss + a recession: owner earnings fall ~20–25% from $21B to ~$16B
and grow ~5% after. Visa survives easily; the shareholder who paid 37× does not do well.

### Red flags checked (`methodology/04_red_flags.md`)

- [x] No serious (★) red flag found: clean audit opinions (KPMG), no restatements, no material weakness, CFO/NI > 1, no SEC
  enforcement. The securities class action over DOJ disclosure was dismissed without leave to amend (June 2026).
- Minor: rich CEO pay plus a mega-grant; bonuses on "adjusted" growth; insider selling only; buybacks done at high prices;
  goodwill + intangibles exceed equity (from Visa Europe).
- Business flag: an industry being reshaped by regulation (fees, routing) — the main risk, priced in our 30% margin of safety.

### Pabrai checklist (short)

| Area | Score | Why |
|---|---|---|
| A. Leverage | ✅ | Net debt 0.3× operating income, no reliance on credit markets |
| B. Moat | ✅ (⚠️ on policy) | Strongest network moat; policy change is the one thing that can dent it |
| B6. Normal earnings? | ⚠️ | FY2026 helped by World Cup/Olympics marketing and pricing; we used a 2-year average |
| C. Management | ⚠️ | Good capital allocation, honest disclosure; pay rich, insiders sell, small stakes |
| D. Simple, slow-changing | ✅ | Toll on spending; the core rail hasn't changed in 50 years |
| E. Price | ❌ | 37× owner earnings; no margin of safety today |

## 6. Valuation

From `valuation.md` (tool output) and our own sensitivity runs with the same tool.

- **Normalised owner earnings: $21,428M** = average of FY2025 ($19,876M) and FY2026 ($22,981M). We used 2 years, not 3:
  this business grows ~10% a year, so older years understate it, while FY2026 alone leans on a strong year.
  Per share: ~$11.46.
- **EV now:** price $418.96 (Webull close 2026-12-16) × 1,870M as-converted shares = $783B market cap + $23.0B debt and
  leases − $13.2B excess cash = **$793B → EV/OE 37.0×, OE yield 2.7%.**
- History of the multiple [Inference from Webull monthly prices (dividend-adjusted) ÷ diluted EPS]: P/E at fiscal year-end
  ~31× (FY2019), 39× (FY2020), 38× (FY2021), 25× (FY2022), 27× (FY2023), 28× (FY2024), 33× (FY2025), 29× (FY2026); now 34×.
  Lowest in 7 years: ~24× (October 2022, price ~$170). Mastercard 34–39×, AXP 17×.
- **Assumptions:** owner-earnings growth 9% years 1–5 [Guess: below the 10–12% revenue history, for regulation and pricing
  pressure], 6% years 6–10, 3% terminal, discount rate 10%, payout 95% (Visa returns everything), exit EV/OE 22× [Guess:
  below Visa's lowest P/E since 2019].
- **Intrinsic value: $244/share** (base case). After a 30% margin of safety: **$171**.
- **Highest price for 20% a year (5-year hold): $200.**
- **Buy price: $171/share** (the lower of the two). Price on 2026-12-16: $418.96, i.e. 146% above the buy price.
> **Redone 2026-12-17:** the owner-earnings formula used to subtract staff share pay (SBC) a second time, although GAAP net
> income already includes it. Fixed in `tools/valuation.py`; normalised owner earnings rose from $21.4B to $22.3B (+4%). Sensitivity tables further down in this section are from
> the old run and too low; `valuation.md` has the new ones.


How much the answer depends on our guesses (intrinsic value per share, same tool):

| Growth yrs 1–5 / 6–10 / terminal | Discount 10% | Discount 9% |
|---|---|---|
| 7% / 5% / 3% | $207 | — |
| 9% / 6% / 3% (base) | **$233** | $276 |
| 10% / 8% / 4% | $288 | $350 |
| 11% / 9% / 4% | — | $379 |

Even the generous case ($379) is below today's price: the market assumes Visa grows ~11–12% for a decade or more and that
investors accept ~8–9% returns.

Expected return a year if bought at $418.96 and held 5 years [tool, payout 95%]:

| OE growth \ exit EV/OE | 22× | 25× | 30× | 35× |
|---|---|---|---|---|
| 7% | −0.2% | 2.1% | 5.6% | 8.6% |
| 9% | 1.7% | 4.0% | 7.6% | 10.6% |
| 11% | 3.5% | 6.0% | 9.5% | 12.7% |

Price that gives other return targets (9% growth, 22× exit): 15% a year → $234; 12% → $265; 10% → $289. With a 30× exit:
15% → $304; 12% → $345.

**Comment for Murphy [Inference]:** Visa is the kind of business Buffett says to buy at a fair price, but our rules (30% margin
of safety on a conservative value *and* 20% a year) put the buy price near $163–192. Visa traded there only in the 2020 crash
(low ~$128 adjusted) and in late 2022 (~$170). The buy price is reachable only in a market panic or a regulatory scare. If you
want to own Visa at a lower hurdle (say 12–15% a year), the honest range is $235–305. That is a rule change for you to make,
not one we make here. Risk "low" (25% margin) would move the buy price only to $175.

## 7. Decision and what would change it

- **Decision: Watch, buy price $171** (was $163 before the share-pay fix). Wonderful business, wrong price. Keep on the dashboard. Compare with Mastercard when its
  deep dive is done and buy whichever falls further below its buy price.
- **Watch each quarter:** payments volume growth (US and international), cross-border growth, processed transactions, client
  incentives as % of gross revenue, net take rate, VAS growth, litigation accruals and escrow deposits, any DOJ trial date or
  settlement, CCCA votes, Pix/UPI-style rails in Europe, buyback price vs our value.
- **What would prove the thesis wrong (reject):** take rate falling for several years while incentives rise (moat eroding);
  US payments volume growing slower than US nominal consumer spending (share loss to bank rails or wallets); a DOJ remedy
  that breaks up debit contracts *and* a CCCA routing mandate together; dishonest disclosure in the litigation.
- **What would make it a buy sooner:** a price near $163–190, e.g. a market crash or a regulatory scare that does not change
  the long-term economics (as in 2022).

## Sources read

| Document | Year | Link / file | Notes |
|---|---|---|---|
| Form 10-K FY2026 | filed 2026-11-05 | [SEC](https://www.sec.gov/Archives/edgar/data/1403161/000140316126000134/v-20260930.htm) | Items 1, 1A, 7, 8; Notes 1, 5, 15, 20 |
| Form 10-K FY2024, FY2022, FY2020, FY2018 | 2018–2024 | [EDGAR filing index](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001403161&type=10-K) | Litigation provision split, FY2016 cash flows |
| Proxy statement (DEF 14A) | filed 2026-12-09 | [SEC](https://www.sec.gov/Archives/edgar/data/1403161/000130817926000453/v-20261209.htm) | Pay, incentive targets, ownership |
| Form 8-K (item 5.02) | filed 2026-11-23 | [SEC](https://www.sec.gov/Archives/edgar/data/1403161/000140316126000143/v-20261118.htm) | CEO $50M performance option |
| SEC XBRL companyfacts | pulled 2026-12-17 | data.sec.gov CIK 1403161 | 10-year history |
| Webull | 2026-12-17 | connector | Price, diluted EPS/shares, DPS, monthly prices, insider trades |
| Payments Dive: Visa, DOJ lawyers clash ahead of trial | 2026-08-20 | [link](https://www.paymentsdive.com/news/visa-doj-lawyers-clash-ahead-of-trial/828378/) | Trial likely 2028 [Reference] |
| Durbin–Marshall reintroduce CCCA | 2026-01-13 | [link](https://www.durbin.senate.gov/newsroom/press-releases/durbin-marshall-reintroduce-the-credit-card-competition-act) | [Reference] |
| PYMNTS: Senate passes housing bill without CCCA amendment | 2026-03 | [link](https://www.pymnts.com/credit-cards/2026/senate-passes-housing-bill-without-credit-card-competition-act-amendment/) | [Reference] |
