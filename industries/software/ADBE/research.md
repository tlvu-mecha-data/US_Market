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

- TODO: read the Q4 FY2026 call for net new ARR, freemium MAU and ARR per subscription (falsifiers 1 and 3).
- TODO: which acquisitions make up FY2026's $1,856M (Semrush? Topaz?) and the $70M goodwill impairment (10-K, Jan 2027).
- TODO: FY2026 10-K (Jan 2027) to replace the unaudited figures; FY2020 one-off tax benefit amount.
- Concentration: ADBE and GCT together were ~72% of equities in the owner's file (2026-09-01).
