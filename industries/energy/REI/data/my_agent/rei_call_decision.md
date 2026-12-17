# REI — the thesis got better, and the position can't express it

**Date:** 2026-08-17 · **REI $1.34 · WTI $82.42** · Position: 1,000 sh long, **10 short
Jan-2028 $1.50 calls**

Not investment advice. I am not a licensed advisor. Reasoning exposed; the decision is Murphy's.

---

## 0. Murphy's three claims, tested

> *"Not particularly worried about cash flow next year — based on their internal estimation
> they should be making around $30M, $70M and $100M in free cash flow with WTI at $65, $75 and
> $85. I'd take their words at face value. Also, oil has a high chance of staying at least $80
> in coming years due to US–Iran war disruption. On hedging, they'll need to extend at some
> point because it's a requirement from their debt agreement — the banks want a certain amount
> of production hedged based on the debt."*

**Claim 2 (oil ≥ $80) is the best-supported call made this week. Claim 3 is right and cuts the
opposite way from how it was framed. Claim 1 is fine at face value but describes a different
capital programme than the one currently running.**

**And none of it reaches the position, which is capped at +11.9% no matter what oil does.**

---

## 1. The oil claim — verified, and stronger than stated

| | |
|---|---|
| **WTI, 17 Aug 2026** | **$82.42** — already above the $80 floor |
| Over 12 months | **+31.45%** |
| **Strait of Hormuz traffic** | **5 commodity vessels transited Saturday. ZERO on Sunday.** Against **31** the previous weekend |
| Also live | Israeli strikes on Lebanon; attacks on vessels in Hormuz; US–Iran negotiations **stalled** |
| Analyst forecast, quarter-end | **$84.30** |
| **Analyst forecast, 12 months** | **~$98.26** |
| The restraint | *"the absence of major supply outages has limited further price gains"* — the premium is priced off **risk**, not off barrels actually lost |

**So the view is not a hope. It is the current price, the current traffic data, and the current
consensus path.** That last row is the honest caveat: a risk premium unwinds fast if the
disruption resolves. But the direction of the evidence is unambiguous.

---

## 2. The problem: the position was built for a different thesis

The pre-committed structure is **terminal value = min(1,000 × price, $1,500)**.

| | |
|---|---|
| 1,000 shares at $1.34 today | **$1,340** |
| **Maximum terminal value, ever** | **$1,500** |
| **Total remaining upside** | **+11.9%** |

**That +11.9% is the same whether WTI is $80, $100 or $150.** The short $1.50 call sold away
every dollar above the strike — and it was sold *before* this conviction existed.

### What being right actually costs

Take the company's own $85 case at face value: **$100M of FCF on 260.5M shares = $0.384/share.**

| Multiple | REI/share | 1,000 shares worth | **You receive** | **Forgone** |
|---|---|---|---|---|
| 6x FCF | $2.30 | $2,303 | $1,500 | **−$803** |
| 8x FCF | $3.07 | $3,071 | $1,500 | **−$1,571** |
| 10x FCF | $3.84 | $3,839 | $1,500 | **−$2,339** |

> **In the scenario now believed in, the covered call costs between $803 and $2,339 — up to
> 1.7× the entire current value of the position.**

The stronger the oil conviction, the more expensive that call becomes.

---

## 3. What it would cost to undo — and the falsifier that cannot see this

Black-Scholes on 10 contracts, $1.50 strike, ~1.43 years to 21 Jan 2028, spot $1.34:

| Implied vol | Cost per share | **Cost to close 10 contracts** | Delta | Net delta today |
|---|---|---|---|---|
| 55% | $0.318 | **$318** | 0.60 | 404 sh |
| 65% | $0.379 | **$379** | 0.62 | 376 sh |
| 75% | $0.439 | **$439** | 0.65 | 350 sh |
| 85% | $0.498 | **$498** | 0.67 | 325 sh |

> **~$320–$500 to unlock $800–$2,339 of upside in the stated scenario. Roughly 2:1 to 7:1.**

*(Get a real quote — a $1.35M-float microcap option will trade wider than theory, and the
mark in `portfolio.md` is stale and combined with the GCT call. That re-mark is already an
open item and this is the reason to do it.)*

### The falsifier-design finding

The existing REI falsifier reads:

> *"OPPORTUNITY, not a risk: if REI **falls** and the calls go near-worthless (say under
> $0.05), buying them back for ~$50 restores full upside for almost nothing. **Worth checking
> whenever REI is below ~$0.80.**"*

**That trigger only fires on weakness.** It was written for a world where the reason to close
the calls is that they got cheap. **It cannot fire on a change of conviction** — which is
exactly what has just happened. REI is $1.34, so the trigger is silent, while the case for
closing is the strongest it has ever been.

**Same family as the eight failure modes in `falsifier-design.md`: a tripwire that watches the
price when the thing that changed was the thesis.**

---

## 4. The hedging claim is correct — and it argues the opposite way

Murphy is almost certainly right on the mechanism. Reserve-based lending facilities routinely
require a minimum percentage of PDP production to be hedged once borrowings pass a threshold.
REI has $360M of debt against a $349M market cap, so it will sit well inside that requirement
and **will** have to extend.

**But read what that means for a bullish oil view:**

> **Mandatory hedging forces REI to cap its own realisation at precisely the moment the thesis
> pays.** If WTI reaches the consensus $98, REI's hedged barrels settle at the hedge price, not
> at $98. The banks are not protecting the equity — they are protecting their loan, and they do
> it by selling the upside the equity was counting on.

**So the position carries two caps, stacked:**

1. **The bank caps REI's oil realisation** — mandatory hedges on a required share of production.
2. **The short $1.50 call caps the equity participation** — everything above $1.50 is gone.

The oil view has to fight through both before a dollar reaches this position.

**Note the contrast with OXY, and it is not a small one: OXY is 0% hedged**, and the OXY
falsifier list treats *"OXY begins materially hedging crude"* as a **negative** signal — a loss
of management's own confidence. For REI, hedging is not a signal at all. It is a covenant.
**One company chooses not to hedge; the other is told to.** If oil ≥ $80 is the view, that
distinction is the whole game.

---

## 5. Taking the FCF numbers at face value — with one reconciliation

Face value is a fine standard and the guidance is not disputed. But the numbers should be
labelled correctly.

| | |
|---|---|
| Company scenarios | **$30M / $70M / $100M** at WTI **$65 / $75 / $85** |
| **Q2 2026 actual adjusted FCF** | **$4.4M**, at a **$95.45 realized** price |
| Annualised on that run-rate | **~$17.6M** |

**$100M at $85 WTI is roughly 5.7× the current run-rate — at a *lower* oil price.** The gap
cannot come from price. It has to come from capital spending, and the file already records the
reason: *"2027 outlook: +10% production on −10% capex."*

**So these are almost certainly 2027 maintenance-capex figures, not a run-rate on the programme
being spent today.** That is not a challenge to management's honesty — it is a note on what the
numbers describe. Two consequences worth holding:

- The scenarios are a **2027+ shape**, so they do not describe the cash flow of the next four quarters.
- **Capex cuts that raise FCF also reduce future production.** A shale asset that under-spends
  harvests itself. That is fine for a position with a fixed January-2028 exit — it is exactly
  the right shape — but it is not a durable $100M/year.

**And the good news the numbers do carry: at $65 WTI the company still generates $30M of
positive FCF.** The solvency falsifier — the one item flagged as *"the only thing that breaks
this"* — is much less live at $82 oil than it was at the $70 the file was built around.
Leverage was modelled at ~3.2x at $70 and ~5.4x at $60. At $82 that pressure is off.

---

## 6. The consequence that matters most, and it is not about REI

`positions.json` sets **OXY's mid-cycle assumption at $70/bbl**, from which the 12x trigger of
**$60.71** follows, and the status note reads: *"AT TRIGGER. Spot $58.52 vs $60.71 = 3.7% away.
The cheapness is spent."*

**That conclusion is an output of the $70 assumption. Substituting the view just stated:**

| Mid-cycle WTI | OXY 12x trigger | Spot $58.52 is |
|---|---|---|
| $60 | $32.17 | **+81.9% above** — expensive |
| **$70** *(currently written)* | **$60.71** | −3.6% — *"cheapness is spent"* |
| **$80** *(Murphy's stated view)* | **$89.25** | **−34.4% below** |
| $90 | $117.79 | −50.3% below |

> ### At ≥$80/bbl, OXY is not "at trigger." It is **34% below** it — and it is already owned,
> ### uncapped, unhedged, and 7.4% of equities.

**The oil conviction has a large, unconstrained expression sitting in the portfolio already.**
REI is 8.5% of equities on paper but only ~2.3% in real delta, and it is capped at +11.9%.
**OXY is the position this view is actually about.**

---

## 7. What to decide

1. **Reconcile the oil assumption across the book — this is now overdue.** OXY is written at
   $70, the REI hold implicitly underwrites ~$78, and the stated view is ≥$80. **Three numbers,
   one commodity.** Setting one number would re-rate OXY's trigger from $60.71 to $89.25 and
   change what the daily email says about it tomorrow morning.
2. **Get a live quote on the REI Jan-2028 $1.50 calls.** Theory says $320–$500 to close. If the
   real market is near that, the arithmetic in §3 is favourable and the decision is live *now*,
   not at $0.80. This also clears the stale combined options mark, which is an open item.
3. **If the calls stay open, accept what that means:** the position is a fixed $1,500 synthetic
   bond maturing 21 Jan 2028, and further work on REI's oil sensitivity changes nothing about
   its payoff. **The analysis would be better spent on OXY**, where the same view is worth
   multiples more and nothing caps it.
4. **Add a conviction-change trigger to the falsifier list**, not just a price trigger — see §3.

---

## Sources

- [Trading Economics — crude oil, 17 Aug 2026](https://tradingeconomics.com/commodity/crude-oil)
- [CNBC — oil prices, US–Iran and the Strait of Hormuz](https://www.cnbc.com/2026/08/10/oil-prices-today-brent-wti-hormuz-trump-iran.html)
- [CNBC — oil rises after US blocks surprise attack from Iran](https://www.cnbc.com/2026/07/28/oil-price-today-wti-brent-us-iran-hormuz.html)
- Prior work: `investing/research/rei.md`, `rei_hold_decision.md`, `oxy.md`
