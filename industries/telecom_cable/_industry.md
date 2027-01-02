# Industry: Telecom and cable

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Buy price is now fair value less the margin of safety, so buy prices here that rest on the old test are history. Current ones: `portfolio/watchlist.md`. <!-- buy-price-rule-2026-12-29 -->

Wind: headwind  <!-- tailwind | neutral | headwind. Read by tools/new_company.py -->
Updated: 2026-12-21 (Duet industry study). Plain-English doc: https://claude.ai/artifact/JMuzAhY9ch3maiFWAzvEnP
Valuation type: Operating (EV / owner earnings). Spectrum purchases and fiber/cable acquisitions are a real, recurring cost:
deduct a yearly allowance for them from owner earnings.

> **Verdict: headwind confirmed for cable, neutral at best for wireless.** Americans already have phones and home internet, so
> growth comes from taking customers from each other. Cable is losing broadband customers to fixed wireless (5G home internet)
> and fiber; wireless growth slowed and churn rose in 2026. Every company spends 13-21% of sales on its network and carries a lot
> of debt. The good news: the big three wireless carriers and Comcast throw off large free cash flow, and prices are low.
> Comcast is the only big name near a 20%-a-year buy price. No company passes all of Murphy's rules cleanly.
> Duet industry study, 2026-12-21 (queue row 71). Prices: Webull close on Dec 21, 2026. Labels: [Fact] company filings or
> Webull's financial data, [Inference] our reasoning, [Reference] news or third-party analysis, not checked in filings.
> SEC data could not be reached from Duet, so numbers are Webull annual figures plus company press releases; each deep dive
> checks its key lines against the 10-K.

## 1. Industry economics

**How the industry makes money.** Monthly subscriptions. Wireless carriers (T-Mobile, Verizon, AT&T) sell phone and data plans;
cable companies (Comcast, Charter) sell home internet, TV and now cheap mobile lines on Verizon's or T-Mobile's network.
Customers pay every month and rarely leave (phone churn about 0.9% a month [Fact, Verizon Q3 2026: 0.94%]), so revenue is very
steady. The catch: the network has to be rebuilt every few years (4G to 5G, copper to fiber), so capex runs 13-21% of revenue
[Fact, 2025: VZ $17.5B on $138B, T $20.8B on $126B, TMUS $12.5B on $88B, CMCSA $14.4B on $124B, CHTR $11.7B on $55B], and
spectrum must be bought at auctions or from other owners (AT&T paid about $23B for EchoStar spectrum, closed July 2026 [Fact,
AT&T release]).

**Supply and demand, cycles.** Demand is not cyclical; people keep paying for phone and internet in recessions. Supply is the
problem: the market is saturated (more phone lines than people), so one company's gain is another's loss. 2026 was a year of
heavier competition: Verizon added 406,000 postpaid phones in Q3 2026 after launching a new no-subsidy plan, while T-Mobile's
account churn rose to 1.09% from 0.97% [Reference, Light Reading on Q3 2026, partly Recon Analytics estimates].

**What decides cost and competitive advantage.**
- Scale and network quality: three national wireless networks. The would-be fourth (EchoStar/Boost) sold its spectrum to AT&T
  and SpaceX [Reference]. Fewer players should mean calmer pricing over time.
- Spectrum holdings: T-Mobile's mid-band lead (from Sprint) gave it the best 5G network and the fastest growth 2020-2025.
- Owning the wire to the home: fiber beats cable on speed and running cost; cable beats DSL. Bundling home internet with
  mobile ("convergence") lowers churn; all five big names now push bundles.
- Debt cost: interest takes a big share of operating profit at the big names, more at small ones.

**Regulation and policy.** The FCC controls spectrum and merger approvals; there is no price regulation on wireless or
broadband. Satellite-to-phone service (SpaceX with EchoStar's former spectrum, AST SpaceMobile) is a new competitor for rural
coverage over the next 10 years [Inference].

**Tailwind or headwind for 10 years.** Headwind. Evidence:
- Cable broadband is shrinking: Comcast lost 144,000 broadband customers in Q3 2026 (91,000 a year earlier), penetration fell to
  47.5% of homes passed from 49.3% [Reference, Comcast Q3 2026 analysis]; Charter (with Cox) lost 233,000 [Reference, Benzinga].
- Fixed wireless keeps taking share: T-Mobile has about 9.8 million 5G home internet customers; the three carriers added
  647,000 in Q3 2026 [Reference, Light Reading].
- Weak cable names are in distress: Optimum Communications (former Altice USA) trades at $0.45, Cable One at $3.15 (52-week
  high $128) [Fact, Webull Dec 21, 2026].
- Wireless is mature: revenue grows 1-4% a year; growth now means taking share.
- What helps: data use keeps rising, AI data centers need fiber links, and there are fewer competitors after EchoStar left.

## 2. Key metrics

Postpaid phone net adds and churn; broadband net adds and penetration; revenue per account; capex / revenue; free cash flow
(cash from operations minus capex) per share; spectrum and acquisition spending averaged over 10 years; net debt / EBITDA.

## 3. Peer table

Price Dec 21, 2026 close [Fact, Webull]. EPS and ROE are Webull FY2025 (ROE on average equity, not our start-of-year version).
FCF = cash from operations minus capex, FY2025 [Fact, Webull cash flow]. FCF yield = FCF / market value.

| Company | Price | EPS FY2025 | EPS TTM | P/E TTM | ROE 2025 | FCF 2025 | FCF yield | Dividend yield | Debt |
|---|---|---|---|---|---|---|---|---|---|
| T-Mobile (TMUS) | $168.55 | $9.72 | $10.38 | 16.2 | 18% | $15.4B | ~8% | 2.8% | high, ~$85B+ [Inference] |
| Verizon (VZ) | $50.18 | $4.06 | $3.92 | 12.8 | 17% | $19.7B ($21.5B+ guided 2026) | ~9.5% | 5.6% | net $130B, 2.6x EBITDA (Q1 2026) |
| AT&T (T) | $23.57 | $3.05 | $1.85 | 12.7 | 18% | $19.4B | ~12% | 4.7% | high, more after EchoStar |
| Comcast (CMCSA) | $26.23 | $5.39 | $3.15 | 8.3 | 22% | $19.2B (incl. Versant) | ~18-20% | 5.0% | $87B (Q3 2026) |
| Charter (CHTR) | $174.92 | $36.20 | $9.69 | 18.0 | 25% | $4.4B (Q3 2026 alone: $0.7B) | n/m | none | $110B + Cox's stake |
| America Movil (AMX, ADR) | $24.82 | $1.52 | $1.68 | 14.8 | 19% | n/a | n/a | 2.4% | high, in pesos |
| IDT (IDT, FY to July) | $77.71 (Dec 31) | $3.46 | $3.69 | 21.1 | 28% on start-of-year equity | $68M (FY26) | ~3.5% | 0.4% | none; $268M cash |
| Spok (SPOK) | $10.91 | $0.75 | $0.89 | 12.3 | 11% | $25M | ~11% | 11.5% | none; $30M cash |
| Calix (CALX) | $36.05 | $0.26 | $0.69 | 52.6 | 2% | ~$120M [Inference] | ~5% | none | none |
| TDS (TDS) | $35.19 | -$0.66 | $4.10 (gains) | n/m | -0.1% | negative | n/m | 0.5% | $678M (mostly Array) |

Notes: AT&T's TTM EPS is far below 2025, so 2025 likely held one-time gains [Inference]. Comcast's 2025 EPS includes one-offs and
Versant (cable networks), which was spun off on Jan 2, 2026 [Reference]. Charter closed its Cox deal in 2026 and Q3 adjusted EPS
was a loss [Reference, Benzinga], so its TTM figures are messy. AMX reports in Mexican pesos.

**Rough 20-cent test (EPS per share, 2020 to 2025; kept earnings = EPS minus dividends)** [Inference, rough; deep dives redo]:
- T-Mobile: EPS $2.65 to $9.72 on about $24 kept per share: about **29 cents**. Passes, but helped by Sprint merger savings that
  won't repeat.
- Verizon: EPS $4.30 to $4.06 on about $8 kept: **negative**. Fails.
- AT&T: EPS swung from -$0.75 to $3.05 through the WarnerMedia spin-off and write-offs; adjusted EPS is lower than in 2021. Fails.
- Comcast: $2.28 to $5.39 on about $12 kept: 27 cents on GAAP, about 7 cents on TTM EPS. Borderline to fail.
- Charter: $15.40 to $36.20 on about $156 kept (no dividend, all buybacks): about **13 cents**, and TTM EPS is lower. Fails.
- IDT (FY2022 to FY2026): $1.03 to $3.46 on about $10 kept: about **24 cents**, from a weak start year. On operating profit about 18, over ten years about 16. Borderline (full study 2027-01-02).
- Spok: pays out more than it earns, so nothing is kept; the test does not apply.

## 4. Verdict and picks for deep dives

Business quality, best first [Inference]: T-Mobile (best network and growth record, but slowing) > Verizon (turnaround, fiber
from Frontier) ≈ AT&T (fiber leader, heavy spectrum spending) > Comcast (cash machine, shrinking broadband) > Charter (same
problem with far more debt). Among small and mid names, IDT is the only one with growing profit and no debt.

Rough buy price = owner earnings per share (FCF minus a spectrum/deal allowance) divided by (20% minus growth). A first guess
only; each deep dive sets the real buy price.

1. **T-Mobile (TMUS):** best operator of the 2020s; 5G lead, fixed wireless leader, ROE 18%. Growth slowed in 2026 (account
   churn up, phone adds down about 27% by one estimate [Reference]). Owner earnings about $11/share after deals, growth ~4%.
   Rough buy about **$69** vs $168.55; expected ~10%/yr now.
2. **Verizon (VZ):** biggest wireless network; bought Frontier fiber (closed Jan 20, 2026). 2026 guide: FCF $21.5B or more,
   adjusted EPS $4.95-4.99 [Fact, Verizon 1Q26 release]. Owner earnings ~$4.70/share, growth ~1.5%. Rough buy about **$25** vs
   $50.18; expected ~11%/yr. Fails the 20-cent test.
3. **AT&T (T):** largest fiber footprint; bought Lumen's consumer fiber (closed Feb 2026) and EchoStar spectrum (~$23B, July
   2026) [Fact, AT&T releases]. Owner earnings ~$2.30/share after a spectrum allowance, growth ~2%. Rough buy about **$12.60**
   vs $23.57; expected ~11-12%/yr. Fails the 20-cent test.
4. **Comcast (CMCSA):** cheapest big name: FCF yield near 18% on a 2026 run rate of about $16.5B [Inference from Q3 FCF of
   $4.2B]; wireless lines and Peacock growing, broadband shrinking; buybacks paused ahead of a further split of NBCUniversal and
   Sky reported for mid-2027 [Reference, not checked]. Owner earnings ~$4.65/share, growth about -1%. Rough buy about **$22** vs
   $26.23 (needs ~16% fall); expected ~16-17%/yr. **Closest in the industry.**
5. **Charter (CHTR):** now includes Cox; 34.3M internet customers, losing 233,000 a quarter; debt about $110B (~4.5x EBITDA
   [Inference]); 2026 capex raised to ~$13B; Q3 FCF only $674M [Reference, Benzinga]. Rough buy about $80-100 vs $174.92, but
   likely **Too hard**; the deep dive decides.
6. **America Movil (AMX):** biggest carrier in Latin America (Mexico, Brazil, Colombia), P/E ~15, ROE 19% [Fact, Webull]. Rough
   buy about $10 vs $24.82 [Inference, rough]. Risks: peso and real, Slim family control, Mexican regulation.
7. **IDT (IDT):** small; prepaid calling (flat to shrinking) funds three growing units: NRS (point-of-sale for corner stores,
   revenue +24%), BOSS Money (remittances, +21%) and net2phone (business phones, +11%) [Fact, FY2026 release]. No debt, $272M
   cash. **Full study 2027-01-02: Watch, fair value $65.84, buy $46.09** vs $77.71; expected ~4%/yr. IDT owns only 80% of NRS after
   staff awards, and the Jonas family has 68% of votes. Best small/mid name here.
8. **Spok (SPOK):** hospital paging plus clinical messaging software; no debt; the $1.25 dividend (11.5% yield) is more than free
   cash flow; paging units fall ~7% a year (634,000 units), software bookings -28% in Q3 2026 [Fact, Q3 2026 release]. Rough buy
   about $5.40 vs $10.91 (expected ~8%/yr). A melting ice cube with a big dividend.
9. **Calix (CALX):** broadband equipment and software for small and rural internet providers; no debt; profit recovering from
   a 2024 loss; P/E 52. Rough buy about $17 vs $36.05 [Inference, rough]. Closer to tech hardware; included because the screen
   put it here and its customers are the fiber builders.
10. **TDS (TDS):** fiber builder (335,300 fiber connections) plus control of Array (towers, leftover spectrum, cash from selling
    spectrum to AT&T and Verizon). Telecom capex ~$750M vs EBITDA ~$300M in 2026 [Fact, Q3 2026 release]; buying back stock
    (~15M shares in 2026). A sum-of-parts special situation, not a compounder; the parts may be worth about 20% more than the
    price [Inference, rough]. No 20%-a-year buy price yet.

Closest to a buy price: Comcast (about 16% away). The wireless carriers need falls of about 45-60%; IDT about 41%.

## 5. Watch, not now

- Rogers (RCI), BCE, Telus (TU): Canadian carriers with high debt; BCE cut its dividend in 2025 [Reference].
- Chunghwa Telecom (CHT): excellent Taiwan incumbent with little debt, but P/E 31.
- Millicom (TIGO): Latin American cable and mobile; stock up sharply in 2026.
- Iridium: being bought by Rocket Lab (announced June 2026, about $8B) [Reference]; no longer an option.
- Array Digital Infrastructure (AD): the tower company left after spectrum sales, mostly owned by TDS. Study with TDS.

## 6. Too hard

Optimum Communications (OPTU, former Altice USA, $0.45), Cable One (CABO, $3.15), Lumen (LUMN), Cogent (CCOI, $4.12), Uniti
(UNIT), Liberty Global (LBTYA) and Liberty Latin America (LILA): heavy debt, losses or shrinking customers. Shentel (SHEN) and
ATN International (ATNI): losing money while building fiber. Globalstar (GSAT), AST SpaceMobile (ASTS), EchoStar (SATS), Gogo
(GOGO), Viasat (VSAT): satellite bets with losses or one big partner. Small foreign carriers (VEON, TEO, TKC, KYIV): currency and
country risk. Kyivstar (KYIV) had a full deep dive on December 25, 2026: reference $7.05 against $12.51, because almost no
money may leave Ukraine and sanctioned Russians still hold ~43% of it indirectly.

## Data and sources

Webull annual financial indicators and cash flows FY2020-FY2025 (IDT to FY2026), Webull snapshots at the Dec 21, 2026 close,
Charter balance sheet at Sept 30, 2026. Company releases: Verizon 1Q26 (Frontier close, debt, guidance), AT&T (EchoStar spectrum
close July 2026; Lumen fiber deal close Feb 2026), IDT FY2026, Spok Q3 2026, TDS Q3 2026. Third party: Light Reading on Q3 2026
carrier results (with Recon Analytics estimates), Benzinga on Charter Q3 2026, beancount.io on Comcast Q3 2026, Bloomberg Law
on Rocket Lab and Iridium.

## Lessons from deep dives

- 2026-12-25 (TIMB deep dive): Brazilian carriers have held back a yearly regulator fee (TFF/Fistel) since 2020 under a court order. TIM owes R$5.1bn, Vivo about R$7.5bn [Reference], and it sits in taxes payable, not in debt. Take it off the value. Also: spread the cost of airwaves over the years, use a normal tax, and turn reais into dollars with a falling real and the 2026 payout tax. TODO: redo VIV this way (its $6.84 comes from a short look); check AMX for Claro Brazil's share of the fee. TIM: buy $15.95 to $11.80.
