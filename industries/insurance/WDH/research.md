# WDH — Waterdrop Inc.

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Reference prices below that rest on it are history; the verdict has not been reviewed again. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | insurance (really an online insurance broker in China, plus medical crowdfunding) |
| Exchange | NYSE, ADS (1 ADS = 10 ordinary shares) |
| Updated | 2026-12-24 |
| Status | **Too hard** — earnings five years out can't be estimated in a useful range; profit is not arriving as cash |
| Intrinsic value (USD/ADS) | Reference only: **$1.63** base case (range $0.53 bear – $3.35 bull, section 6) |
| Buy price (USD/ADS) | Reference only: **$0.77** (price on 2026-12-23: $1.00). The earlier $1.04 is withdrawn |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity | 9.7% average 2022–2025 (15.3%, 3.5%, 8.0%, 11.9%). Below our 15% line; losses every year 2018–2021 |
| $ earned per $1 retained | **Fails**: profit was lower in 2025 (RMB569m) than in 2022 (RMB608m) although about RMB284m was kept in between |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not
> verified · **[Guess]** an assumption we chose. Fiscal year = calendar year. TTM = 12 months to 30 Sep 2026. The company reports
> in yuan, so business figures here are in **RMB millions**; valuation is in USD millions at RMB6.7045 per dollar (Q3 2026
> release). This study replaces the quick study of 2026-12-22 and corrects `third_look.md` (see section 7).

## 0. Thesis summary

- **How it makes money:** Waterdrop sells health and life insurance online for 103 Chinese insurers and takes a commission. It
  bears no insurance risk. Since late 2025 a second line, "technical service" fees from insurers and brokers, has exploded from
  almost nothing to 37% of revenue. It also runs China's well-known medical crowdfunding site, which loses money.
- **Why it looks cheap:** the market value is about $359M. Cash and debt investments are $414M, or $357M after loans. It earned
  about $80M in the last 12 months (P/E 4.6), pays a 6% dividend and has bought back shares.
- **Why we still pass:**
  1. The growth is bought. Marketing cost almost tripled in 9M 2026 (RMB1,827M vs 614M) while operating profit grew 15%.
  2. The cash is not coming in. Operating cash flow was 43% of profit in 2025, and cash net of loans fell by RMB809M in 9M 2026.
  3. The company does not say who pays the technical service fees, on what terms, or why they jumped in one quarter.
  4. Regulators are acting against exactly this model: cheap lead-in offers, paid traffic, and commissions booked as service fees.
- **Management:** pays money out, which is good, and the filings are clean. But the founder has 72% of the votes, there is no
  annual meeting, and the head of finance and the audit committee chair both resigned in July 2026.
- **Valuation:** our bear and bull cases are $0.53 and $3.35, more than six times apart. That is what "too hard" means. If forced, we would
  pay no more than **$0.77**.

## 1. How the business makes money

### 1.1 The three businesses [Fact: 20-F FY2025 Items 4 and 5; Q3 2026 release]

- **Insurance (about 90% of revenue).** Short-term health policies (one-year "million-yuan medical" cover) and long-term critical
  illness, life and annuity policies. 38.9M people had bought insurance through it by end-2025; 2,379 products. Sold through its
  app, WeChat and a phone sales team.
- **Medical crowdfunding (5–7%).** Patients raise money for treatment; about 503M donors have given RMB75.7bn to 3.89M patients. It
  charges patients a service fee, which it raised in steps from zero to about 8% [Reference: 163.com, Dec 2026].
- **Digital clinical trials (3%).** Finds patients for drug trials for 357 drug companies and research firms; paid per patient.

### 1.2 Revenue by type (RMB m) [Fact: 20-F FY2025 revenue note; Q3 2026 release]

| | 2023 | 2024 | 2025 | Q3 2025 | Q3 2026 |
|---|---|---|---|---|---|
| Commission, short-term policies | 1,382 | 1,309 | 1,179 | | |
| Commission, long-term policies | 823 | 1,013 | 1,391 | | |
| **Commissions together** | **2,205** | **2,322** | **2,570** | **673** | **730** |
| **Technical service fees** | **136** | **41** | **1,006** | **196** | **502** |
| Crowdfunding fees | 163 | 268 | 262 | 66 | 64 |
| Clinical trials | 100 | 91 | 118 | 32 | 44 |
| **Total (with other)** | **2,631** | **2,772** | **3,978** | **975** | **1,369** |

Technical service fees explain 80% of all revenue growth in 2025 (RMB965M of 1,206M) [Inference]. Commissions grew 11% in 2025
and 8% in Q3 2026. The core business is a slow grower; the new line is the whole growth story.

### 1.3 The key puzzle: what are the technical service fees?

- [Fact] The 20-F describes them as analytics and recommendation, risk assessment, customer system services and **marketing
  services** for insurers, brokers and agencies, and in another passage lists **user referral** among them. Its own risk section
  warns about "collection risk" and "the continued legality and commercial acceptability of the service scope and delivery model".
- [Fact] First-year premiums tripled in 2025 (RMB7.5bn to RMB23.0bn), yet short-term commission **fell** 10%. Insurance revenue per
  yuan of first-year premium halved from about 32% to 16% [Inference].
- [Inference] The likely reading: insurers now pay part of what used to be commission as a service fee, much as competitor
  Yuanbao does (67% of its 2025 revenue is "system services"). That can be a normal industry practice, but it is
  also the practice regulators say they are watching.
- [Reference] Chinese press raises the same "relabelled commission" question and says the company has not answered it: 21jingji
  2026-12-12, 163.com Dec 2026, Barron's China 2026-03-30.
- TODO: need the paying customers, pricing and renewal terms. The company does not disclose them.

### 1.4 Costs and margins (RMB m) [Fact: 20-F FY2021–FY2025; 2026 releases]

| | 2021 | 2022 | 2023 | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---|---|---|---|---|---|---|
| Revenue | 3,206 | 2,802 | 2,631 | 2,772 | 3,978 | 2,567 | 4,059 |
| Sales and marketing | 3,105 | 624 | 740 | 695 | 1,121 | 614 | 1,827 |
| as % of revenue | 97% | 22% | 28% | 25% | 28% | 24% | **45%** |
| Operating profit | −1,863 | 478 | −7 | 178 | 371 | 287 | 329 |
| Operating margin | −58% | 17.1% | −0.3% | 6.4% | 9.3% | 11.2% | **8.1%** |

In 9M 2026 Waterdrop added RMB1,493M of revenue, spent RMB1,213M more on marketing and added only RMB42M of operating profit: 3
cents of extra profit per extra yuan of revenue [Inference]. Q3 2026 operating profit rose RMB24M, and RMB19M of that came from
a smaller allowance for bad debts.

Profit by part (operating, RMB m, before share pay) [Fact: 20-F segment note]: insurance 528 / 477 / 645 in 2023 / 24 / 25;
crowdfunding −246 / −95 / −131; clinical trials and other −155 / −97 / −92. Crowdfunding lost another 106 in 9M 2026. It still
sends some customers to insurance [Fact: 20-F FY2025], but how many is not disclosed. So holders pay about $20M a year for a brand, a
social mission and an unknown number of leads [Inference].

### 1.5 Capital needs

Capex is small (RMB30–47M a year; 2024 had a RMB218M office purchase). The real capital need is **waiting to be paid**:
receivables and contract assets rose from RMB1,423M (2024) to RMB2,362M (2025) and RMB2,969M (Q3 2026) [Fact].

## 2. Industry and competitive position

### 2.1 Peers (RMB m, FY2025) [Fact: 20-F FY2025 of each company]

| | WDH | YB (Yuanbao) | HUIZ (Huize) |
|---|---|---|---|
| Revenue | 3,978 | 4,373 | 1,582 |
| Growth 2025 | +43% | +33% | +27% |
| Net profit | 569 | 1,308 | 3.5 |
| Net margin | 14% | **30%** | 0.2% |
| Operating cash flow ÷ net profit | **43%** | **114%** | n/m (18 vs 3.5) |
| Marketing (selling) cost ÷ revenue | 28% (45% in 9M 2026) | 51% | 14% (channel costs are in cost of revenue) |
| Service fees ÷ revenue | 25% (37% in Q3 2026) | 67% | small |
| ROE, start-of-year equity | 11.9% | n/m (negative equity before the 2025 IPO) | 1% |
| Latest quarter (Q3 2026) | revenue +40%, profit −6% | revenue +24%, profit +21%, cash 128% of profit | only premiums disclosed (+11% in 9M) |
| P/E TTM, 23 Dec 2026 (Webull) | 4.6 | 2.6 | 5.2 |

**Yuanbao is better run and also cheaper.** It gets paid quickly, has no crowdfunding losses and turns 30% of sales into
profit. It depends even more on service fees (67%), and its own deep dive today also ended in Too hard for that reason (`../YB/research.md`). We found no reason to own Waterdrop
instead [Inference].

### 2.2 Moat: thin

- The name is famous and the data on users is large. But customers are increasingly bought: its crowdfunding site
  brought 46.5% of marketplace first-year premiums in 2018 and only 13.0% in 2020, while outside paid channels went from 1.9% to 44.9% [Fact:
  prospectus, May 2021]. It no longer publishes the split; 2026 marketing spend says the paid share is high [Inference].
- Insurers can sell through any broker, and buyers can compare. Price is set by the traffic platforms (such as Douyin and
  Tencent), which take most of the extra revenue.
- The insurance segment's margin has slid from 22.6% (2023) to 18.0% (2025) and 14.4% (9M 2026) [Fact/Inference]. A moat would show the opposite.

### 2.3 Bad years: we have seen this film

In 2020 and 2021 first-year premiums were RMB14–16bn on bought traffic, and the company lost RMB2.4bn at the operating level in the two
years. It then cut marketing by 80% and became profitable. In 2025 premiums went back above that level, again on bought traffic.
This time it is profitable, which is a real improvement: management says new users repay their cost within a year [Reference:
Q3 2026 call]. But it no longer reports total first-year premiums, so nobody outside can check.

### 2.4 Regulation: the main external risk

- [Fact: 20-F] Actual commission must match the rate insurers file ("consistency of reporting and actual"). This may cut commission
  rates. The company says third-party traffic channels may be judged non-compliant. It has been fined before, for unregistered
  staff and disclosure failures among others.
- **The ban on disguised commissions.** On 30 September 2025 the regulator told property insurers not to pay commissions indirectly through
  "publicity fees, technical support fees, loss prevention fees" [Fact: Yuanbao 20-F FY2025]. Its action plan of 19 August 2026 repeats the ban, names
  **technical service fees**, and targets unreasonable platform traffic fees
  ([document, Shanghai financial bureau](https://jrj.sh.gov.cn/YWTBZCCX166/20260824/ac3c4c34d28847c4b0970fe23067e042.html)). New expense-booking rules start on
  1 January 2027 [Reference: 21jingji 2026-11-17, see `../YB/research.md`]. Waterdrop's fee line **tripled in the very quarter after the first
  notice** (RMB196M in Q3 2025, RMB640M in Q4). That doesn't prove the fees are disguised commission, but it is the question to answer. We did
  not find the September 2025 notice mentioned in Waterdrop's own 20-F.
- [Reference: Eastmoney 2026-09-26] New rules on online marketing of financial products took effect on 30 Sep 2026: no "free"
  bait, no silent deductions. Platforms without an insurance licence may not sell insurance disguised as "technical service fees".
  Waterdrop itself holds a brokerage licence, so this may hit its traffic partners first [Inference].
- [Reference: Xinhua 2026-09-16] A draft for online insurance would also ban free gift policies used as bait, silent renewals and
  layered outsourcing of marketing. Management calls its model "broadly consistent" with the draft and gave no number for the
  impact [Reference: Q3 2026 call].
- [Reference: Beijing Business Today via Sina, 2026-11-26] The regulator's notice to insurers on improper sales names low-price bait, hidden
  deductions, "black box" ads on traffic platforms, **and use of medical crowdfunding platforms to sign up vulnerable people**. We
  found no action naming Waterdrop. Complaint sites list over 2,800 complaints about its insurance arm [Reference: 163.com].

## 3. Management and how it treats shareholders

### 3.1 People and control

- **Peng Shen**, 38, founder, chairman and CEO (early Meituan employee). Owns 22.3% of the shares and holds **72.1% of the votes** through nine-vote
  shares. Tencent had about 23%, Boyu 13%, Swiss Re 6% [Fact: 20-F FY2025; holdings of others from older filings].
- "Controlled company": most directors need not be independent and it does not hold annual meetings [Fact: 20-F].
- Cash pay for **all** executives together was RMB4.8M in 2025, very modest. Share pay fell from RMB134M (2023) to RMB52M (2025) [Fact].
- **Yellow flag:** the audit committee chair left on 1 July 2026 and the head of finance on 31 July 2026, both for "personal reasons".
  The new head of finance (Linhua Pang, inside since 2021) started on 1 December 2026 [Fact: 6-Ks]. Each alone is ordinary; together, in the year receivables jumped,
  they deserve attention [Inference].
- Dealings with related parties are small and only with Tencent (cloud, payments). Auditor Deloitte Beijing, clean opinion. Internal
  controls judged effective by management, but not yet checked by the auditor [Fact: 20-F].

### 3.2 Where the money went, 2022–2025 (RMB m) [Fact: 20-F cash flow statements]

| | 2022 | 2023 | 2024 | 2025 | Total |
|---|---|---|---|---|---|
| Net profit to holders | 608 | 167 | 368 | 569 | 1,712 |
| Dividends | 0 | 0 | 159 | 130 | 289 |
| Buybacks | 67 | 526 | 107 | 91 | 791 |
| **Returned to holders** | **67** | **526** | **266** | **222** | **1,080 (63%)** |
| Kept | 541 | −359 | 102 | 347 | 632 |

- **Returning money: good.** 63% of profit over four years went back. The dividend is $0.03 per ADS twice a year, about 6% at $1.00.
- **Buybacks: mixed.** 65.8M ADS for $124.2M by 30 November 2026, an average of **$1.89** against $1.00 today, so about 47% under water. The
  biggest year was 2023. When the price fell to $1 the pace slowed to about $6M in nine months, although the board allows $50M a year.
  With more cash than market value, that is a missed chance or a sign the cash is needed [Inference].
- **Money kept: poor.** Profit was RMB608M in 2022, 569M in 2025 and 535M in the last 12 months. It **fails our 20-cent test**.
- **Deals:** Shenlanbao, 60% bought in 2023 for RMB216M, missed both profit targets; the last 40% cost only RMB7M in 2025, and there
  was a RMB20–24M write-down in 2024 [Fact]. An office building for over RMB213M in 2024 [Fact]. Small stakes in private companies are growing. Not alarming, not skilful.
- **IPO holders:** $12.00 in May 2021, $1.00 now, −92% before dividends.

### 3.3 Honesty

2026 guidance has been met or raised: revenue growth "approaching 40%" and operating profit growth above 15% [Reference: Q3 call].
But the company stopped giving total first-year premiums, publishes no cash flow in quarterly results, and did not discuss receivables or cash
flow in its Q3 remarks. Good news is loud, bad news you must dig for [Inference].

## 4. Financials and owner earnings

### 4.1 Profit against cash (RMB m) [Fact: 20-F; Q3 2026 release]

| | 2022 | 2023 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|---|
| Net profit to holders | 608 | 167 | 368 | 569 | 373 |
| Operating cash flow | 766 | 407 | 437 | 244 | not published |
| Cash ÷ profit | 126% | 244% | 119% | **43%** | n/a |
| Receivables + contract assets, end | 1,230 | 1,400 | 1,423 | 2,362 | 2,969 |
| Cash and debt investments, end | | | 3,670 | 3,249 | 2,774 |
| Bank loans, end | | | 198 | 47 | 381 |
| **Cash net of loans** | | | **3,472** | **3,202** | **2,393** |

Net cash fell RMB809M in nine months of 2026. The May dividend (about RMB73M), buybacks (about RMB35M), currency (up to RMB101M) and
new stakes (about RMB128M) explain at most about RMB340M. A further RMB273M sits in new "other non-current assets" that the release does
not explain. So operations probably **used** between RMB200M and RMB470M of cash while reporting RMB373M of profit [Inference].

Q3 alone was better: receivables fell by RMB500M from June and net cash rose by RMB217M. The money can come in. One good
quarter is not enough. To be fair, over 2022–2025 operating cash was 108% of profit; the problem starts in late 2025, together with
the technical service line.

### 4.2 Quality of reported profit

- Almost no tax: a credit of RMB22M in 2025, thanks to old losses (RMB2.2bn still unused). A normal rate would take 15–25% [Inference].
- Interest income was RMB136M in 2025, **about a quarter of net profit**. It falls as the cash falls.
- So of RMB569M reported, the business itself earned about RMB297M after a normal 20% tax (371 × 0.8) [Inference].

### 4.3 Owner earnings

**RMB200M = $29.8M a year** [Guess]. Two routes agree: average operating profit 2022–2025 (RMB255M) less 20% tax is RMB204M;
2025 operating cash less capex and a licence purchase is RMB197M. Interest is left out because the cash is counted separately.

## 5. Invert: how could we lose money for good?

1. **Rules cut the fee.** Technical service income is 37% of revenue. If regulators treat it as commission, or insurers stop paying, most
   of the insurance profit could vanish while marketing contracts continue.
2. **Receivables go bad.** Three customers were 40% of receivables and contract assets at end-2025. RMB2,969M is owed against RMB47M of
   allowances (end-2025); a 10% loss equals about a year of operating profit after tax.
3. **The traffic race returns.** Ad prices rise and margin goes back to 2020–2021 levels.
4. **The cash never reaches us.** The founder controls 72% of votes. Cash funds growth, stakes or buildings instead of holders.
   Net cash has already fallen from RMB3,472M to RMB2,393M in 21 months.
5. **Structure.** We would own a Cayman company with contracts over the Chinese licence holders, not the licence holders themselves. Chinese units have never paid a
   dividend up, and 5–10% tax would apply.
6. **Listing.** At $1.00 the ADS sits on the NYSE minimum (30-day average close about $1.007). A slip would probably mean changing the ADS
   ratio, or worse, a buyout by the founder near today's price.
7. **US tax.** The company believes it was a **passive foreign investment company (PFIC)** in 2025 and probably will be in 2026 [Fact: 20-F].
   A US taxpayer would face heavy tax on gains and extra yearly forms. Check with a tax adviser before owning any.

### Red flags (`methodology/04_red_flags.md`)

| Flag | Result |
|---|---|
| Cash flow far below profit several years in a row | ⚠️ One full year (2025) plus probably 9M 2026. A bad FY2026 makes it a full red flag |
| Receivables growing faster than sales | ❌ 2025: receivables and contract assets +66%, sales +43% |
| Finance head / auditor changes | ⚠️ Finance head and audit chair left in July 2026; auditor unchanged |
| Related-party dealings | ✅ Small, falling |
| Dilution | ✅ Share count falling 2–3% a year, though about 170M ordinary shares of options and stock units are outstanding |
| Customer money | ⚠️ Premiums owed to insurers RMB675M against RMB540M of restricted cash. TODO: need where the other RMB136M sits |
| Fraud, restatement, going concern | ✅ None found |

### Pabrai checklist (short)

| | | |
|---|---|---|
| A. Leverage | ✅ | Net cash; loans small but rising |
| B. Moat | ❌ | Bought traffic; insurance margin falling |
| C. Honest, able, aligned managers | ⚠️ | Founder owns 22%, low pay; absolute control, thin disclosure |
| D. Simple, "tails I don't lose much" | ❌ | The bear case is half today's price |
| E. Price | ⚠️ | Cheap on paper, not after counting trapped and shrinking cash |

## 6. Valuation (reference only)

At $1.00 and 364.9M diluted ADS: market value $365M. We count $268M of the $414M cash pile: we hold back $102M (10% of yearly
revenue, plus the customer premium gap) and take 25% off long-term investments. After debt, leases and minority owners, EV is $173M or **5.8× owner
earnings**.

| | Bear | Base | Bull |
|---|---|---|---|
| Owner earnings today | $15M | $30M | $46M (TTM operating profit less 25% tax) |
| Growth years 1–5 | −5% | 3% | 8% |
| Sale multiple in year 5 | 5× | 8× | 10× |
| Cash counted | half | base | nearly all |
| Intrinsic value (10%) | $0.53 | **$1.63** | $3.35 |
| After 40% margin of safety | $0.32 | **$0.98** | $2.01 |
| Top price for 20% a year, tool (cash treated as paid out at once) | $0.34 | $0.96 | $1.85 |
| **Top price for 20% a year, cash stays inside** | $0.26 | **$0.77** | $1.50 |
| Yearly return at $1.00, cash stays inside | −13% | **about 13%** | 31% |

The last two rows matter. The standard method credits us with the whole cash pile on day one. Here a controlling founder pays out about
$30M a year ($15M in the bear case) and the rest sits inside until we sell, so $1 of cash doesn't earn 20% a year. That lowers the reference buy price from $0.96
to **$0.77**. We entered it by hand in `valuation.yaml`.

## 7. Decision

**Too hard.** Rule 2: we can't say what Waterdrop will earn in 2031 within a useful range, because the line that carries all its growth
is one year old at this size, unexplained, and in regulators' sights. It also fails the kept-money test and averages under 10% on equity. The other
Chinese online seller we studied, Yuanbao, is also Too hard because of the same fee rules.

**Corrections to `third_look.md`:**
- It said only 3% of the cash (RMB89M) sat at the listed parent. The parent also held about RMB2.28bn of investments at end-2025, so most of the cash
  was then **outside** China's operating companies [Fact: 20-F Schedule 1]. Good for holders, though long-term investments have since dropped from
  RMB2,284M to RMB1,359M.
- It left RMB1,359M of long-term investments out of the valuation. We count the debt part, at a discount.
- It used higher owner earnings ($37.8M) and treated the cash as if paid out at once. Net effect: buy price $1.04 → $0.77.

**Look again when** (all three, most likely after the FY2026 annual report in April 2027):
1. FY2026 operating cash flow is at least 80% of net profit, with receivables and contract assets below RMB2.6bn.
2. The final online insurance rules are out, and technical service income holds for two quarters after the new expense rules of 1 January 2027.
3. The company explains who pays these fees, or publishes total first-year premiums again.

## Sources read

SEC filings: 20-Fs FY2021–FY2025; prospectus May 2021; results 6-Ks to Q3 2026 (2 Dec 2026); 6-Ks on board and finance changes 2026; 13D/13G;
SEC comment letters 2021 and 2023. Peers: Yuanbao 20-F FY2025 and Q3 2026 release (17 Dec 2026); Huize 20-F FY2025 and nine-month metrics (17 Nov
2026). Reference:
[Q3 2026 call transcript](https://www.fool.com/earnings/call-transcripts/2026/12/02/waterdrop-wdh-q3-2026-earnings-call-transcript/),
[MarketBeat call summary](https://www.marketbeat.com/instant-alerts/transcript-waterdrop-q3-earnings-call-highlights-2026-12-02/),
[21jingji](https://m.21jingji.com/article/20261212/herald/7bee9223798c6cb885e643bf6fffdda4.html),
[163.com](https://www.163.com/dy/article/LDPKVIDV05198V6E.html),
[Barron's China via Sina](https://finance.sina.com.cn/wm/2026-03-30/doc-inhsueew9709597.shtml),
[Eastmoney on the September rules](https://finance.eastmoney.com/a/202609263884358796.html),
[Xinhua on the draft](https://www.news.cn/20260916/6ca21337c30a41f48c4e65128e169461/c.html),
[Sina on the November notice](https://finance.sina.com.cn/jjxw/2026-11-26/doc-inkaapnv8890440.shtml).
