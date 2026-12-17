# ADBE — Adobe Inc.

| | |
|---|---|
| Industry | software |
| Exchange | Nasdaq |
| Updated | 2026-12-17 |
| Status | **Hold** (15 shares, cost ~$217.07, see `portfolio/holdings.md`) |
| Intrinsic value (USD/share) | $323 (this repo's tool, base case) · owner's range $121–$652, centred ~$289 (2026-09-22) |
| Buy price (USD/share) | **$186** (20%-a-year price; the 30% MOS price is $226) |
| Risk / margin of safety | medium / 30% |
| ROE on start-of-year equity (5y avg) | 43.5% (inflated by buybacks: Adobe returns more than it earns) |
| $ earned per $1 retained (5y) | Company basis n/a (paid out 135% of net income, FY2022–FY2026) · per share **$0.135, fails $0.20** (see §2a) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.

## Where the research lives

The full analysis is the owner's own file from the my-agent repo, copied unchanged to
[`data/my_agent_research_adbe.md`](data/my_agent_research_adbe.md) (2,605 lines; layers dated 2026-08-15 to 2026-10;
source commit `20d0cb4`, 2026-11-11). Start with its "What's new" box, §7e (ten-year cases), §7f (target) and the rebuilt
falsifiers at the end. This page adds only (1) a summary in this repo's format, (2) the **FY2026 results of 2026-12-09**, which
that file had scheduled as its next recheck, and (3) a valuation with this repo's tool.

## 0. Thesis summary (from the owner's file)

- **How it makes money:** subscriptions (~97% of revenue) for creative, document and marketing software. Gross margin ~89%.
- **Why it is a great business:** ROIC 57% (FY2025), negligible capital needs, buys back ~8% of shares a year from free cash.
- **Management:** new CEO Anil Chakravarthy from 2026-12-01; CFO still interim (Steve Day). Head of the creative unit resigned in Sep 2026.
- **Biggest risk:** AI tools and free rivals (Affinity at $0) erode creative pricing; AI inference costs are rented, so they hit gross margin permanently.
- **The case:** "the buyback compounding per-share owner earnings against a rising base, not growth." At ~10–12× owner earnings, zero growth forever is roughly the price.

## 1. FY2026 results (8-K Ex. 99.1, filed 2026-12-09, unaudited) — the scheduled recheck

[Fact] all figures from [`data/2026-12-09_8-K_ex99-1_Q4_FY2026.htm`](data/2026-12-09_8-K_ex99-1_Q4_FY2026.htm); Q4 flows = FY2026 minus the Q3 10-Q (EDGAR XBRL).

| | FY2025 | FY2026 | Change |
|---|---:|---:|---:|
| Revenue | 23,769 | 26,642 | +12.1% |
| Subscription revenue | 22,904 | 25,871 | +13.0% |
| Cost of subscription revenue | 2,027 | 2,440 | **+20.4%** |
| Gross margin | 89.3% | 88.9% | −0.4 pt |
| GAAP net income | 7,130 | 7,293 | +2.3% |
| Operating cash flow | 10,031 | 10,448 | +4.2% |
| Capex | 179 | 230 | |
| SBC | 1,942 | 2,102 | +8.2% |
| **Owner earnings (OCF − capex − SBC)** | 7,910 | **8,116** | +2.6% |
| Buybacks | 11,281 | 8,845 | 34.2M shares |
| Acquisitions, net of cash | 17 | 1,856 | |
| Ending ARR | | 28,100 | +9.5% |
| RPO | | 23,360 | |

**FY2027 guidance [Fact]:** revenue $27.9–28.1B (includes a 53rd week worth ~$520M), **ending ARR +~3%**, **Creativity
subscription revenue roughly flat**, Productivity high single digits, CXO low double digits, operating cash flow ~$11B,
diluted shares ~365M.

## 2. Falsifiers from the owner's file, checked against FY2026

| # | Falsifier | Status 2026-12-17 |
|---|---|---|
| 1 | Net new ARR declines YoY for 2 quarters | ⚠️ **Likely firing** [Inference]: FY2026 net new ARR ≈ $2.4B (28.10 − 28.10/1.095); guided FY2027 ≈ $0.8B (+3%). Check the Q4 call for the quarterly figure |
| 2 | Gross margin < 80% for 4 quarters | Not firing: 88.9%. But subscription cost +20.4% vs subscription revenue +13.0% — the compute squeeze continues |
| 3 | ARR/sub falls 6 quarters **and** freemium MAU growth < 20% | TODO: needs the Q4 call / datasheet |
| 4 | TTM free cash flow declines YoY | Not firing: FCF 10,218 vs 9,852 (+3.7%) |
| 5 | No Creative Cloud price increase by end FY2027 | Open. FY2027 guide of flat Creativity revenue suggests no price lift [Inference] |
| 6b | No permanent CFO by the Q1 FY2027 release | Open: still interim CFO on 2026-12-09 |
| 7 | Third >$500M acquisition within 12 months of Topaz, or ROIC < 40% while buying | ⚠️ Check: FY2026 acquisitions $1,856M; goodwill impairment $70M in FY2026 |
| 8 | FY2026 free cash flow < $9.0B | **Not firing**: $10.2B |
| 9 | Buyback < 6% of shares a year while < 12× FCF | Not firing: 34.2M shares ≈ 8.2% of 417M |

**Net read [Inference]:** the cash flow held (falsifiers 4, 8, 9 clean), but the growth leg weakened sharply: ARR growth
guided to ~3% and Creativity flat. The thesis said it does not rely on growth, so the question is whether owner earnings
per share keep rising with ~6–8% fewer shares a year while AI costs push on margins.

## 2a. Retained earnings test, year by year (added 2026-12-17)

**Short answer [Inference]:** Adobe kept none of its profit as a company. Over FY2022–FY2026 it earned $30.2B and spent
$40.6B buying back its own shares, so it paid out $1.35 for every $1 earned. Earnings still rose 51% (FY2021 $4.8B →
FY2026 $7.3B), so the growth came from the business itself (more subscribers, higher prices), not from reinvested profit.
That part is excellent. But seen per share, where the buybacks are the reinvestment, every $1 of earnings per share
added only **13.5 cents** of yearly EPS. That **fails the 20-cent rule**, because the shares were bought back at high prices.

**Company basis** (USD m; [Fact] net income and repurchases from 10-K cash flow statements via SEC XBRL, FY2026 from the
8-K of 2026-12-09; no dividends paid):

| Fiscal year | Net income | Dividends | Buybacks | Kept (net income − payouts) | Paid out as % of earnings |
|---|---:|---:|---:|---:|---:|
| FY2021 (start) | 4,822 | 0 | 3,950 | 872 | 82% |
| FY2022 | 4,756 | 0 | 6,550 | −1,794 | 138% |
| FY2023 | 5,428 | 0 | 4,400 | 1,028 | 81% |
| FY2024 | 5,560 | 0 | 9,500 | −3,940 | 171% |
| FY2025 | 7,130 | 0 | 11,281 | −4,151 | 158% |
| FY2026 | 7,293 | 0 | 8,845 | −1,552 | 121% |
| **FY2022–FY2026** | **30,167** | **0** | **40,576** | **−10,409** | **135%** |

- Earnings growth FY2021 → FY2026: **+$2,471M a year (+51%)**.
- Money kept FY2021–FY2025 (the years that could fund FY2026's earnings): **−$7,985M**. Less than nothing was kept, so the
  company-basis test can't be applied (you can't divide by a negative). The extra $10.4B came from cash and debt.
- Equity fell from $14,797M (FY2021) to $12,161M (FY2026) [Fact]. That is why ROE looks so high (see the table at the top).

**Per share basis** (USD; [Fact] diluted EPS and diluted shares from the same sources). With no dividends, all EPS is
"kept" on the owners' behalf and spent on buybacks:

| Fiscal year | Diluted EPS | Diluted shares (m) | EPS kept (no dividends) |
|---|---:|---:|---:|
| FY2021 (start) | 10.02 | 481.0 | 10.02 |
| FY2022 | 10.10 | 470.9 | 10.10 |
| FY2023 | 11.82 | 459.1 | 11.82 |
| FY2024 | 12.36 | 449.7 | 12.36 |
| FY2025 | 16.70 | 427.0 | 16.70 |
| FY2026 | 18.27 | 399 | 18.27 |

- EPS kept FY2021–FY2025: 10.02 + 10.10 + 11.82 + 12.36 + 16.70 = **$61.00**.
- EPS gain FY2021 → FY2026: 18.27 − 10.02 = **$8.25**.
- **$8.25 ÷ $61.00 = 13.5 cents per $1 kept → fails the 20-cent hurdle.** (Counting FY2022–FY2026 instead: 8.25 ÷ 69.25 = 11.9 cents.)
- Shares fell 17% (481M → 399M), but part of the buybacks only cancels stock given to staff (SBC $2.1B in FY2026).

**[Inference] What it means:** the business needs almost no capital, so the profit truly belongs to owners. Management chose
buybacks, mostly at share prices well above today's (TODO: average buyback price per year from the 10-Ks), and those returned about 13%, below our 20% bar. At today's
~11× earnings ($202 ÷ $18.27) buybacks earn far more per dollar. Not a red flag on its own, but the past record of
capital allocation is only average.

## 2b. Competitors: Canva, CapCut and AI tools (added 2026-12-17)

**Short answer [Inference]:** Adobe is losing share at the **low end and in new AI spending**, not (yet) with its
professional and enterprise base. Canva, CapCut and AI video/image tools are growing far faster than Adobe's creative
business and win most *new* individual and small-business users. But most companies that pay for Canva also still pay for
Adobe, Adobe's enterprise retention is stable, and the free tools are now being squeezed by AI themselves (Canva's growth
stalled in 2026). Adobe's own numbers show the hit where it lands: individual sign-ups missed target and Creativity revenue
is guided flat for FY2027.

### Who the competitors are

| Competitor | Owner / listed? | Revenue or ARR (latest) | Growth | Users | Price |
|---|---|---|---|---|---|
| **Canva** (+ Affinity, free since Oct 2025) | Private (Australia); founders + VCs. IPO talked about "in the next couple of years" (Nov 2025) but now uncertain | $4B ARR end 2025 (company) [Reference: TechCrunch]; ~$4B Oct 2026, ~flat in 2026 (Sacra estimate) [Reference] | ~40%/yr 2024–25; 2026 forecast cut, ~0% YTD (estimate) | 265M monthly users, 31M paid (2025) | Free; Pro $180/yr; Business $250/user/yr |
| **CapCut** (+ Dreamina, Jimeng) | Private: part of **ByteDance** (TikTok's owner) | CapCut + Chinese version "nearly $1.5B" a year (Dec 2024 report); global in-app spending passed **$1B in 2025** (Sensor Tower) [Reference] | In-app revenue +78% in Jan–Aug 2025 (Appfigures) | 800M+ monthly users (Dec 2024, older figure) | Free; Pro by subscription (price varies by country; TODO: need US list price) |
| **Figma** (incl. Figma Weave, AI) | **Public, NYSE: FIG** | Q3 2026 revenue $391M; FY2026 guide ~$1.50B [Fact: Figma Q3 2026 release] | +43% Q3 2026; net dollar retention 131% | 16,566 customers >$10K ARR | Seat-based |
| **Higgsfield** (AI video) | Private; $5.4B valuation (Aug 2026) | Run rate $1.5B (early Nov 2026, company claim, unaudited) [Reference] | $1B Sep → $1.5B Nov 2026 | 40M+ users | Credits / subscription |
| **Runway** (AI video) | Private; $5.3B valuation (Feb 2026). Adobe is also a Runway *customer* | $200M ARR (Sep 2026), aims $350M by end 2026 [Reference] | Doubled in ~5 months | — | Subscription + API |
| **Midjourney** (AI images) | Private, founder-owned, no outside money, profitable | Not disclosed; ~$200M (2023), ~$300M claimed for 2024 in a lawsuit [Reference] | — | — | $10–$120/month, no free tier |
| **OpenAI** (ChatGPT Images 2) | Private | Not split out | — | Inside ChatGPT, free tier included | Free / ChatGPT plans. Sora app closed Apr 2026 |
| **Google** (Nano Banana, Flow, Veo) | Alphabet (public) | Not split out | — | 50B+ Nano Banana images made (May 2026) | Free / Gemini plans. Also sold *inside* Adobe Firefly |

For scale: Adobe FY2026 revenue $26.6B, ARR $28.1B [Fact: 8-K 2026-12-09]; Creativity subscription revenue $3.01B in Q4
(+6%), "AI-first" revenue ~$450M in FY2026, guided >$850M in FY2027 [Reference: Futurum, PPC Land summaries of the Q4 call].

### Evidence on whether customers are moving

1. **Adobe's own words (Q4 FY2026 call, 9 Dec 2026)** [Reference, call summaries; TODO: check against the transcript]:
   "individual customer acquisition and size of enterprise expansions fell short of our target"; "In some areas, AI is a
   headwind for us"; individuals "now discover and engage with brands like us through AI-first channels." Net new ARR in Q4
   ≈ $0.60B vs ≈ $0.92B a year earlier (PPC Land's calculation). Adobe will now report ARR less often.
2. **Where it does *not* show:** enterprise net dollar retention 108%; "retention rates are stable in the enterprise and
   the SMB businesses" (CFO Day). Total revenue still +12% in FY2026 [Fact].
3. **Company card data (Ramp, Nov 2026)** [Reference]: of US businesses that bought any content-creation tool in the last 12
   months, **88% bought Canva**; **CapCut is the fastest-growing** vendor in the category (15%). For AI image/video, **44%
   of buyers paid Higgsfield**, up from 7% a year earlier. Adobe is not listed in that Ramp category, so no direct split.
4. **Overlap (Cledara, Oct 2026)** [Reference]: 75% of companies paying for Canva *also* pay for Adobe; 45% of Adobe payers
   also pay for Canva. Adobe's share of software purchases slipped 1.97% → 1.92% in a year. This reads as **adding
   Canva next to Adobe**, not replacing it, for most businesses.
5. **The cheap tools are hurt by AI too:** Canva's 2026 growth forecast was cut and its valuation marked down from $42B to
   ~$35B, with OpenAI's image and design tools named as a reason (Inc., Aug 2026) [Reference].

### Verdict by customer group [Inference]

| Customer group | Losing share? | Why we think so |
|---|---|---|
| Large companies and agencies (over 2/3 of Adobe's book) | **Not much yet** | Retention stable, NDR 108%, indemnified Firefly and file formats keep them. Risk is *smaller* expansions, not leaving |
| Professional designers, photographers, video editors | **Slowly, at the edges** | Affinity free, Figma owns UI design, DaVinci/CapCut for video. Creativity revenue guided flat |
| Students, hobbyists, social-media creators, small businesses | **Yes, clearly** | Canva and CapCut are free and "good enough"; Adobe's individual sign-ups missed; Adobe answers with free Express/Firefly (140M free users) but conversion is slow |
| New AI image/video spending | **Mostly going elsewhere** | Higgsfield alone claims a $1.5B run rate in under two years vs Adobe's ~$450M AI-first revenue; AI labs give generation away inside ChatGPT/Gemini |

**What this means for the Hold [Inference]:** the thesis never needed creative growth (see §0); it needs owner earnings
per share to keep rising through buybacks. Share loss at the low end fits that, as long as the professional and enterprise
core holds. The thing to watch is the enterprise line: if NDR falls below ~100% or the "stable retention" wording changes,
the loss has reached Adobe's core and the thesis breaks.

Sources (all accessed 2026-12-17): [TechCrunch, Canva $4B, 18 Feb 2026](https://techcrunch.com/2026/02/18/canva-gets-to-4b-in-revenue-as-llm-referral-traffic-rises/) ·
[Sacra, Canva 0% YTD ARR growth, 17 Nov 2026](https://sacra.com/research/canva-at-0-ytd-arr-growth/) ·
[Inc., Canva valuation down, 18 Aug 2026](https://inc.com/jennifer-conrad/canvas-valuation-is-down-can-it-reverse-the-slide/91393121) ·
[Piktochart, Canva pricing 2026](https://piktochart.com/blog/canva-pricing-2026-costs-raised/) ·
[KrASIA, ByteDance creative tools / CapCut, 2 Dec 2026](https://kr-asia.com/bytedance-taps-tiktoks-fiona-zhi-to-lead-the-business-behind-capcut) ·
[Appfigures, CapCut revenue, Sep 2025](https://appfigures.com/resources/insights/20250905?f=3) ·
[Figma Q3 2026 results](https://investingnews.com/figma-announces-third-quarter-2026-financial-results/) ·
[Dealroom, Higgsfield run rate](https://dealroom.co/news/171523-higgsfield-says-its-run-rate-hit-1-35b-in-october-and-is-on-track-for-2b/) ·
[Tech Times, Runway $200M ARR, 8 Sep 2026](https://www.techtimes.com/articles/326994/20260908/runway-ai-hits-200m-arr-enterprise-video-adoption-triples-existing-spend.htm) ·
[Value Add VC, Midjourney](https://valueaddvc.com/blog/how-does-midjourney-make-money-500m-arr-zero-funding-and-the-ai-image-business-model-explained) ·
[Playtech, Sora closed / ChatGPT Images 2](https://playtech.ro/2026/openai-schimba-macazul-cu-chatgpt-images-2-de-ce-a-inchis-sora-si-a-pariat-pe-imagini-care-chiar-produc-valoare/) ·
[Fast Company, Google creative AI, 19 May 2026](https://www.fastcompany.com/91544302/inside-googles-quest-to-build-ai-products-for-creatives) ·
[PPC Land, Adobe Q4 call](https://ppc.land/adobes-recurring-revenue-growth-to-slow-to-3-as-ai-reroutes-its-buyers/) ·
[Futurum, Adobe Q4 FY2026](https://futurumgroup.com/insights/adobe-q4-fy-2026-ai-adoption-rises-as-monetization-challenges-persist/) ·
[StockStory, Adobe Q4](https://stockstory.org/us/stocks/nasdaq/adbe/news/earnings-call/adobe-q4-2026-deep-dive-ai-first-products-drive-growth-as-customer-acquisition-softens) ·
[Ramp, content creation category](https://ramp.com/vendors/categories/content-creation) · [Ramp, Canva](https://ramp.com/vendors/canva) ·
[Cledara, Canva vs Adobe](https://data.cledara.com/compare/canva-vs-adobe). The owner's earlier competitive map is in
`data/my_agent_research_adbe.md` §4d-v.

## 2c. How big is the hidden loss of individual customers? (added 2026-12-17)

**Short answer [Inference]:** Adobe does not report individuals separately, so this is an estimate. Our central case:
individual creative revenue (about $5–6B a year) was **roughly flat in late FY2026 only because of price rises**, which
means the **number of paying individuals was probably falling around 5% a year**. In FY2027 the price help stops, and
Adobe's own "Creativity roughly flat" guide implies **individual creative revenue falls about 10% (~$0.5B), range
7–15% ($0.4–0.8B)**. Business growth covers it for the company as a whole (total revenue +12%), and covered it inside
Creativity in FY2026, but in FY2027 business growth in Creativity only just fills the hole. That is why Creativity stops
growing.

**What Adobe has disclosed [Reference: Q4 FY2026 call, 9 Dec 2026, via transcript summary; TODO: check against Adobe's PDF transcript]:**

| Fact | Figure |
|---|---|
| Creativity subscription revenue FY2026 | $11.89B, +9% (+8% constant currency) |
| Creativity, Q4 FY2026 | $3.01B, +6% (+5% constant currency) |
| Creativity guide FY2027 | "roughly flat" (and FY2027 has a 53rd week, so underlying is slightly worse) |
| Share of Creativity from businesses and enterprises | "over half" |
| Businesses across all of Adobe | over two-thirds of the book, growing double digits; enterprise net dollar retention 108% |
| Pricing | "broad-based pricing impact in both FY25 and FY26"; none assumed in FY27 (CFO Day). Creative Cloud Pro list price +16.7% from Jun 2025 (owner's file §4d-iv) |
| Individuals | "Individual customer acquisition fell short of our target due to changes in top-of-funnel traffic and weaker conversion" |
| Retention | "stable in the enterprise and SMB businesses" — **no such statement for individuals** |

(The older split the coordinator cited, Creative & Marketing Professionals $18.28B and Business Professionals & Consumers
$7.49B, mixes freelancers into the larger group and includes Semrush, so it hides the individual trend. The new
Creativity line is the cleaner one to use.)

**The arithmetic [Inference]:** Creativity growth = business share × business growth + individual share × individual
growth. Solving for individuals:

| Business share of Creativity | Business growth in Creativity | Individuals, Q4 FY2026 (Creativity +5% cc) | Individuals, FY2027 (Creativity 0%) |
|---|---:|---:|---:|
| 52% | 6% | +4% | −7% |
| **55%** | **8%** | **+1%** | **−10%** |
| 55% | 10% | −1% | −12% |
| 60% | 11% | −4% | −16% |

- Individual creative revenue ≈ 40–48% × $11.89B = **$4.8–5.7B** a year.
- In Q4 FY2026 individual revenue was roughly flat (−4% to +4%). Price rises in FY2025–26 lifted revenue per individual by
  perhaps 5–10% [Guess: the +16.7% list rise applied to the top plan only, cheaper plans and discounts offset part]. So the
  **count of paying individuals fell roughly 4–12%** in the year, central guess ~5%.
- FY2027 with no price rise: individual revenue **−7% to −15%, about −$0.4B to −$0.8B**, central −10% (−$0.5B).

**Third-party checks [Reference]:** Canva's 31M paying users and CapCut's $1B+ app spending (§2b) show where the
low-end money goes; Ramp shows CapCut as the fastest-growing content-creation vendor. None of these measure Adobe's
individual base directly. TODO: need Adobe's individual subscriber count (not disclosed since ARR per subscription was
withdrawn) or app-store spend on Adobe's mobile apps.

**What would prove this wrong:** Creativity growing again in FY2027 without a price rise, or Adobe saying individual
retention is stable. **What would make it worse:** business growth in Creativity slowing below ~6%, because then the
individual losses show straight through (enterprise NDR below ~100% is the watch item in §4).

## 3. Valuation

**Owner's trigger, recomputed on FY2026:** 12 × owner earnings 8,116 − net debt 145 (debt 6,092 − cash and investments 5,947)
÷ 388M shares = **$250.6** (was $257.03 on TTM Q3). Spot $202.45 (2026-12-17 close) is ~19% below it, at **9.8× EV / owner earnings**.

**This repo's tool** (`valuation.md`): growth 4% [Guess, from FY2027 guide], exit 12× (the owner's trigger multiple),
95% of owner earnings returned, discount 10%, MOS 30%:

| | Per share |
|---|---:|
| Intrinsic value | $323 |
| After 30% margin of safety | $226 |
| Highest price for 20% a year | **$186** |
| **Buy price** | **$186** |
| Expected return at $202.45 | ~17.6% a year |

At 0% growth the 20%-a-year price is $157; at 8% it is $219 (sensitivity table in `valuation.md`). The owner's own floor
(BEAR case) was $176.

Method note: the NI-based owner earnings rows in `valuation.md` (≈$5.9B FY2026) are lower than the owner's OCF-based
$8.1B, mostly because OCF includes the yearly rise in deferred revenue (customers paying ahead). The valuation uses the
owner's OCF-based figure; the NI-based view is the conservative check.

## 4. Open items

- Watch item (§2b): enterprise net dollar retention (108% in Q4 FY2026) and the "stable retention" wording each quarter; below ~100% means competitors have reached Adobe's core.
- TODO: read the Q4 FY2026 call for net new ARR, freemium MAU and ARR per subscription (falsifiers 1 and 3).
- TODO: which acquisitions make up FY2026's $1,856M (Semrush? Topaz?) and the $70M goodwill impairment (10-K, Jan 2027).
- TODO: FY2026 10-K (Jan 2027) to replace the unaudited figures; FY2020 one-off tax benefit amount.
- Concentration: ADBE and GCT together were ~72% of equities in the owner's file (2026-09-01).
