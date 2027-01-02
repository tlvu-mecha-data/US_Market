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

