# RMD — ResMed Inc.

> **Current buy price: $152.03** (2026-12-29: fair value $217.18 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | medical_devices |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $223 (bear ~$167 if owner earnings $1.4B growing 4%; bull ~$274 at $1.7B growing 9% then 7%) |
| Old buy price, before 2026-12-29 (USD/share) | **$148** (the 20%-a-year price; price $237.10, Webull close 2026-12-17) |
| Risk / margin of safety | Medium / 30% (30% off intrinsic gives $156; the 20% return test is lower and sets the price) |
| ROE on start-of-year equity (5y avg) | 26.6% (FY2022–26: 27.0%, 26.7%, 24.7%, 28.8%, 25.5%); never below 16% in 10 years |
| $ earned per $1 retained | ~23 cents per share over FY2017→FY2026 (34 cents company total FY2021→26, flattered by FY2021's tax charge; ~20 cents from FY2020). Passes the 20c hurdle |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass, TODOs at the end. **Numbers:** scripts could not reach data.sec.gov or
> www.sec.gov from this session, so yearly figures are Webull's annual statements; FY2026 and Q1 FY2027 lines (revenue,
> segments, net income, EPS, shares, SBC, cash flow, cash, debt) were checked against ResMed's own 8-K earnings releases read
> on sec.gov and match. Fiscal year ends 30 June.

## 0. Thesis summary

- **How it makes money:** sells CPAP/APAP machines for obstructive sleep apnoea (devices $2,892m, 51% of FY2026 revenue), then
  masks, cushions and tubing replaced on a schedule (masks and other $2,085m, 37%), plus home-care software (Brightree,
  MEDIFOX DAN; $676m, 12%; MatrixCare sold Q1 FY2027). Most US patients get a new mask cushion monthly and mask quarterly under
  insurer resupply rules. [Fact: 8-K Q4 FY2026] [Inference on resupply]
- **Why it is good:** global leader in a two-player market; machines are cloud-connected (AirSense), which lets doctors and
  equipment suppliers prove the patient uses it (needed for insurers to keep paying) and drives resupply. Revenue +12%/yr for
  9 years, net margin 13% → 27%, ROE 25–29% for five years, little debt. [Fact: Webull, 8-K]
- **The big fear (GLP-1 drugs):** Zepbound and similar drugs cut weight and can ease sleep apnoea, so investors fear fewer
  patients. So far the opposite shows: devices +9% and masks +10% in Q1 FY2027, and ResMed's own data on 2.5m patients with
  both a CPAP and a GLP-1 prescription show an 11-point higher start rate and 3–6 points better resupply. That data is the
  company's, correlation only, not peer-reviewed. [Fact: 8-K Q1 FY2027] [Reference: MD+DI 2026-09-22]
- **Why only Watch:** at $237 it trades ~21x owner earnings (4.7% yield). Margins are at a record (non-GAAP gross 62.5%,
  operating ~36%) because Philips, the other big maker, has been largely out of US sleep devices since its 2021 recall. A
  Philips return or an insurer/Medicare price squeeze would bring margins back toward the 10-year average. Expected return at
  today's price ~8%/yr, far from 20%.

## 1. How the business makes money

### 1.1 Products, customers, channels
- Machines and masks are sold to home medical equipment suppliers (DMEs) who rent/sell to patients and bill Medicare and
  insurers; outside the US also to hospitals and national health systems. [Inference]
- Sleep apnoea is under-diagnosed (ResMed claims ~1bn people worldwide); new home sleep tests and wearables (it partners with
  sleep-tech brands) widen the funnel. [Reference]

### 1.2 Revenue mix (FY2026, USD m) [Fact: 8-K Q4 FY2026]

| Line | Revenue | Share |
|---|---|---|
| Devices (sleep + life support) | 2,892 | 51% |
| Masks and other | 2,085 | 37% |
| Residential Care Software | 676 | 12% |
| **Total** | **5,653** | +10% (8% constant currency) |

Q1 FY2027: revenue $1,415m (+6%, +7% core): sleep devices $716m (+9%), masks $540m (+10%), life support $4m (−84%, Astral
ventilator sales suspended for FY2027 after a field safety notice), software $155m (−7% after MatrixCare sale). [Fact: 8-K Q1 FY2027]

### 1.3 Drivers
- New patients diagnosed × start rate; then mask resupply over years (the annuity). Masks grow as fast as devices — a good sign
  that the patient base is growing, not just being replaced. [Inference]
- Price is set by Medicare/insurer fee schedules; Medicare competitive bidding for CPAP has come and gone before. [Inference]

### 1.4 Capital needs
- Light: capex $100–180m a year (2–3% of revenue), close to depreciation. Working capital jumped in FY2022–23 (chip shortage,
  inventory build when Philips left) and has since unwound. Cash from operations $1.81B vs net income $1.52B in FY2026. [Fact: Webull, 8-K]

## 2. Industry and competitive position

### 2.1 Industry
Home sleep and respiratory devices; part of medical_devices (see `../_industry.md`). Razor-and-blade economics through mask
resupply. Tailwind (ageing, obesity, under-diagnosis), with the GLP-1 question on top.

### 2.2 Peers
Philips (Respironics) is the only other global scale player; Fisher & Paykel Healthcare (masks), React Health, Chinese makers
(BMC, Yuwell) at the low end. RMD's ROE and margins are the best among the home-device makers in the industry peer table. [Reference until checked]

### 2.3 Moat
- **Installed base + connected devices:** tens of millions of cloud-connected machines; DMEs run their compliance and resupply
  on ResMed's AirView and Brightree software, which makes ResMed the default choice. [Inference]
- **Scale and brand with sleep doctors;** FDA clearance needed for new devices. [Inference]
- **Weak point:** it is a two-player market; when Philips sells again in the US (it agreed a consent decree in 2024 and must meet
  FDA conditions before selling new sleep devices there), price competition returns. [Reference; TODO: check Philips' status]

### 2.4 Bad years
FY2018 (US tax charge) and FY2021 (Australian tax settlement) are tax one-offs; operating profit rose every year for 10 years.
Worst ROE 16.1% (FY2018). The 2022–23 dip in margin came from chip and freight costs after Philips' recall. [Fact: Webull]

## 3. Management and capital allocation
- Mick Farrell CEO since 2013 (son of the founder Peter Farrell). Long record of steady growth. [Reference]
- Dividend raised every year (FY2027 quarterly $0.66, +10%). Buybacks were small until FY2025; now large: $700m in FY2026,
  $936m in Q1 FY2027, >$1.85B returned planned for FY2027. Share count 146m → 140.6m. [Fact: 8-K]
- Acquisitions are the weak spot: MatrixCare bought 2018 for ~$750m [Reference] and sold in 2026 for $451m net — a loss;
  Brightree (2016) and MEDIFOX DAN (2022, ~$1B) were also bought for software. Return on these deals is unclear. [Inference]
- Past issue: 2020 settlement (~$37.5m) with the US Department of Justice over payments to suppliers and doctors [Reference;
  TODO: confirm in 10-K]. Not a reason for too hard, but noted.

## 4. Financials and owner earnings

### 4.1 Summary (USD millions; fiscal years end June) [Fact: Webull; FY2026 checked against 8-K]

| FY | Revenue | Net income | Net margin | ROE (start equity) | EPS | DPS |
|---|---|---|---|---|---|---|
| 2018 | 2,340 | 316 | 13.5% | 16.1% | 2.19 | 1.40 |
| 2019 | 2,607 | 405 | 15.5% | 19.7% | 2.80 | 1.48 |
| 2020 | 2,957 | 622 | 21.0% | 30.0% | 4.27 | 1.56 |
| 2021 | 3,197 | 475 | 14.8% | 19.0% | 3.24 | 1.56 |
| 2022 | 3,578 | 779 | 21.8% | 27.0% | 5.30 | 1.68 |
| 2023 | 4,223 | 898 | 21.3% | 26.7% | 6.09 | 1.76 |
| 2024 | 4,685 | 1,021 | 21.8% | 24.7% | 6.92 | 1.92 |
| 2025 | 5,146 | 1,401 | 27.2% | 28.8% | 9.51 | 2.12 |
| 2026 | 5,653 | 1,523 | 26.9% | 25.5% | 10.43 | 2.40 |

### 4.2 Earnings quality
- Cash from operations ≈ 1.0x net income over five years. SBC is small ($104m, ~2% of revenue) and counted as a cost.
- Non-GAAP adds back amortisation of acquired intangibles ($77m) and restructuring/recall costs (~$75m in FY2026); these
  recur in some form every year, so we do not add them all back. [Inference]

### 4.3 Retained earnings test and returns
- Retained per share FY2018–26 ≈ $34.8 (EPS minus dividends); EPS rose $2.40 → $10.43 (+$8.03) → **~23 cents per $1**. Passes.
- Company total FY2021→26: 34 cents per $1 (flattered by FY2021's tax hit). From FY2020: ~20 cents. Pass, but much of the
  retained money went into software acquisitions that earn less than the core. [Inference]

### 4.4 Balance sheet
At 30 Sep 2026: cash $1,011m, debt $410m (net cash ~$600m); goodwill $2.9B of $8.2B assets. Very safe. [Fact: 8-K Q1 FY2027]

## 5. Red flags
- Astral ventilator field safety notice: sales suspended for FY2027 (~$75m revenue). Watch for an FDA recall classification
  or lawsuits. [Reference: Finsee Q1 FY2027 review]
- Earlier mask recalls (magnets, 2024) — handled with warnings. [Reference; TODO]
- None serious enough for the too hard pile.

## 6. Valuation
- **Owner earnings now:** FY2027 guide non-GAAP EPS $12.00–12.25 × ~142m shares ≈ $1,720m, on a record ~36% operating margin.
- **Normalised:** $5.8B revenue × ~27% net margin ≈ **$1,550m** (5-year average margin 24%, today ~29%), capex ≈ depreciation,
  SBC included; unlevered (net cash taken off EV). [Inference]
- EV $33.1B → **21.3x owner earnings, 4.7% yield**.
- Growth 7% for 5 years (revenue guide 5–7%, buybacks come on top through the 85% payout), 6% next 5, 3.5% after; 10% discount.
- Intrinsic value **$223**; 30% margin of safety → $156. Highest price for 20% a year (exit 18x in 5 years) → **$148**.
  Buy price = the lower = **$148**. Expected return at $237: ~8%/yr.
- Sensitivity: at 9% growth and a 21x exit the 20%-a-year price is $181; at 5% and 15x it is $119.

## 7. Decision
**Watch, buy price $148** (price $237.10, 38% below today). A wonderful, simple business whose GLP-1 risk looks overdone on
today's evidence, but the price already pays for record margins with no Philips. Its 52-week low was $179 (Webull), so
the gap is not unreachable; a GLP-1 scare or a Philips US relaunch could bring it into range.
- What would prove me wrong (on the downside): US device growth turning negative or mask resupply falling for 2+ quarters.
- Review on: Q2 FY2027 results (late Jan 2027), the FY2027 10-K (Aug 2027), and any Philips US relaunch news.

## TODO
- Read the FY2026 10-K: lease liability, SBC history, litigation note (DOJ 2020, recalls), customer concentration (largest DMEs).
- Check Philips' consent decree status and timing of a US relaunch.
- Confirm DPS for FY2020–21 (Webull shows 1.95/1.59; used $1.56 = 4 × $0.39).
