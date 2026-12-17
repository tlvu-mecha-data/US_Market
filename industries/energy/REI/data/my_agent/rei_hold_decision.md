> ### ✅ **PREMISES RE-VERIFIED FROM FILINGS 2026-08-28** — [rei.md](rei.md) rebuilt from three
> 10-Ks, two 10-Qs, the 2026 DEF 14A and the May 2026 424B5.
>
> **The hold stands. One premise changed materially:** the "live risk of a second equity raise"
> named below **is no longer a risk — it happened.** 424B5 of 2026-05-14: **51,111,111 shares at
> $1.350** (over-allotment fully exercised), ~$69.0M gross, used to repay the revolver. **Share
> count 207,656,929 → 260,520,291, +25.5% in six months** — larger than this file assumed.
>
> **What that does to the hold:** it *helps* it. The raise cut the revolver $420M → $360M and
> **interest expense fell 28.7%** — and the hold only requires solvency to 2028-01-21, not
> success. **But the mechanism that caused it is unchanged** (capex above cash flow, H1 2026 FCF
> **−$11.0M**), so expect a third. Falsifier #2 is rewritten to watch for share count > 285M.
>
> ⚠️ **The November 2026 borrowing-base redetermination now falls inside the scheduled Q3 review**,
> which makes that review more substantive than "watching the paint dry."

---

# REI — decision record: hold to expiry

**Decided 2026-08-14 (Murphy).** Hold the 1,000 shares and the 10 short Jan-2028 $1.50 calls
through to **2028-01-21**. No unwind.

---

## What the decision is

**Terminal value = min(1,000 × price, $1,500).** The $1.50 strike is the cap; the $410
premium is already banked.

| | |
|---|---:|
| Net position value today | ~$864 |
| Original net cash invested | $670 |
| **Breakeven vs exiting today** | **REI $0.86 at expiry** |
| Max outcome | **$1,500** — reached at $1.50 and flat above it |
| Max return from here | **+73.6% over 1.44 yrs = ~47%/yr** |

**Return from here if held to expiry:**

| REI at expiry | Terminal | vs today's $864 | Annualised |
|---:|---:|---:|---:|
| $0.35 | $350 | −$514 | −46.6% |
| $0.70 | $700 | −$164 | −13.6% |
| **$0.86** | $860 | **breakeven** | −0.3% |
| $1.00 | $1,000 | +$136 | +10.7% |
| $1.34 | $1,340 | +$476 | +35.7% |
| **$1.50+** | **$1,500** | **+$636** | **+46.7%** |

## The one tension worth recording

The exit-vs-hold crossover is **~$78/bbl WTI**. Spot is **$81.81**.

**So this decision underwrites oil at roughly current levels — not the $70 mid-cycle set for
OXY the same afternoon.** At $70, exiting was worth ~$514 more.

Two different oil assumptions now sit in the book. That may be entirely defensible — REI's
2026 hedges at $71.47 protect the near term in a way OXY's 0% hedge book does not, and at
$448 of net exposure the friction of exiting plausibly outweighs the edge. **But the reason
should be written down, because in eighteen months the difference will look like an
inconsistency rather than a judgment.**

## What this position actually is

```
long 1,000 shares                 delta  +1,000
short 10 calls (delta ≈0.67)      delta    −666
                                  ─────────────
NET DELTA                                  +334
```

**~$448 of real exposure, ~2.3% of the book** — not the 8.5% the position table shows. The
covered call already neutralises two-thirds of it. **No dividend on REI, so no early
assignment: nothing can force this before 2028-01-21.**

## What is now worth monitoring — and what is not

A pre-committed hold makes most falsifiers irrelevant. The **12x trigger is retired** for this
position. Four things still matter:

1. **Solvency — the only thing that can break the commitment.** Debt **$360M exceeds the
   $349M market cap**. In a restructuring the terminal value is **zero**, and "hold to expiry"
   becomes "hold to zero." **Watch:** leverage above 3.0x last-quarter-annualised (1.7x now;
   ~3.2x at $70 WTI, ~5.4x at $60), or **any downward borrowing-base redetermination**.
2. **Any further equity issuance.** The May 2026 raise cut the per-share terminal value
   directly. A second one does it again, and is the likeliest way this goes wrong short of
   restructuring.
3. **Takeover, merger, or a going-private bid** — forces a decision regardless of the
   commitment, and changes the option treatment.
4. **The opportunity-cost test.** Above $1.50 the position becomes a **synthetic bond fixed at
   $1,500**. Annualised yield to expiry:

   | If REI is | Net position | Yield to $1,500 |
   |---:|---:|---:|
   | $1.55 | ~$1,210 | **~16%/yr** |
   | $1.70 | ~$1,280 | ~12%/yr |
   | $1.85 | ~$1,330 | ~9%/yr |
   | $2.20 | ~$1,420 | ~4%/yr |

   **When that yield falls below what cash or an alternative earns, the reason to hold has
   gone.** This is the single ongoing check.

**One standing opportunity, not a risk:** if REI falls and the calls go near-worthless (under
~$0.05), buying them back for ~$50 restores full upside on the shares for almost nothing.
Worth checking whenever REI trades below ~$0.80.

**Retired — monitor for the record, do not act on:** LOE and cash-cost thresholds, production
declines, the 2027 plan slipping, the 12x trigger. These informed a trade decision that has
now been pre-made.

## Review cadence

**Next review: November 2026 (Q3 results) — solvency and share count only.** Then quarterly on
the same two items. Full re-underwrite only if one of the four triggers above fires.

---

# Reaffirmed 2026-08-20 — "watch the paint dry"

**Murphy, 2026-08-20:** *"I will hold REI until Jan 2028 for the covered call. Let's watch the
paint dry."* **The 2026-08-14 decision stands, re-tested against everything found on 08-19/20**
([rei.md §7b–§7d](rei.md)). Nothing that emerged moves it, and one thing strengthens it.

## The distinction that matters, and it was not drawn clearly before

**§7c concluded there is no margin of safety at $1.43. That is an answer to "should I buy
this today," and it is the wrong question for a position already held under a LEAP.**

| Question | Threshold | Where it stands |
|---|---:|---|
| Is REI worth buying at $1.43? | needs value **> $1.43** | ✗ **No** — ~$0 at $85 oil, $1.26–2.06 at $95 |
| Does holding to expiry beat exiting today? | needs REI **> $0.86** at 2028-01-21 | ✓ **Yes, with ~40% of cushion** |

> **The hold breakeven is $0.86. Spot is $1.43. REI has to fall 40% over 17 months before
> the commitment costs anything versus unwinding now.**

**A perpetuity DCF returning ~$0 does not mean the stock trades at $0.** Small-cap E&P equities
carry option value on the commodity that a discounted-cash-flow model does not capture — which
is precisely why the market pays $1.43 for something §7c values near zero. **For a decision
that only needs $0.86, that gap is cushion, not a warning.** The hold is far more robust than
the valuation, and conflating the two would have argued for an unwind the arithmetic does not
support.

## What changed since 2026-08-14, against the four monitored items

| Item | 08-14 | Now | Read |
|---|---|---|---|
| **1. Solvency** | debt $360M **exceeded** the $349M market cap | market cap **$372.6M** now exceeds net debt **$362.7M**; liquidity **$226.1M**; leverage ~**1.95x** (net debt ÷ H1-annualised EBITDA of $185.6M) vs the 3.0x trip | **Improved, and the ordering reversed** |
| **2. Further issuance** | the likeliest way this goes wrong | **elevated** — FY2026 capex $158–178M against **$4.6M** of H1 adjusted FCF | **The live risk. Unchanged as #1 priority** |
| **3. Takeover** | — | nothing | — |
| **4. Opportunity cost** | — | REI $1.43 is **below** the $1.50 strike, so the synthetic-bond math has not engaged | Not yet applicable |

**Also new, and none of it changes the commitment:** the ~$84/bbl full-cycle breakeven
(§7c-iii); management's 2026 FCF model missed at *better* oil prices (§7d-i); a **$162.1M**
ceiling-test impairment (§7d-ii); **Warburg confirmed below 5%** (§7d-iii); **insiders hold
3.5%** (§7d-iii-b); **PEAK6 at 6.6%, filed as a broker-dealer** (§7d-iv).

**Warburg is a genuine positive for a hold specifically.** The forced seller that drove the
price from ~$2.50 to ~$0.76 is gone. That is a *sentiment* factor worth nothing to a DCF and
something real to a position whose only requirement is a price above $0.86 in 17 months.

## ✅ Closing the open item: why REI's oil assumption differs from OXY's $70

The 08-14 record flagged this and asked that the reason be written down *"because in eighteen
months the difference will look like an inconsistency rather than a judgment."* **Resolved:**

> **It is not a different oil view. It is a position too small and too encumbered to unwind.**

At a $70 mid-cycle REI's equity is ~$0.35 and exiting was worth ~$514 more. **But net delta is
+334 — roughly $448 of real exposure, ~2.3% of the book** — because the short calls already
neutralise two-thirds of the position. Against that, unwinding means a two-leg trade on an
illiquid sub-$2 stock plus an open **qualified-covered-call / straddle question** that could
suspend the holding period.

**The friction and tax complexity plausibly exceed the edge on $448.** So the same $70
mid-cycle applies to both names; REI's is simply not worth acting on. **One oil assumption in
the book, not two.**

## Operationally, what "watch the paint dry" means

**It does not mean stop looking.** It means the *decision* is pre-made, so only the four items
above can reopen it. Everything else — LOE, production, the 2027 plan, the breakeven — is
**recorded, not acted on.** That distinction is what makes a pre-commitment worth anything;
without it, "hold" quietly becomes "stopped paying attention."

**Cadence unchanged: November 2026 (Q3), solvency and share count only.** The 12x trigger
stays `null` in `positions.json`, which is now correct for a second reason — the position has
a pre-committed hold *and* an impaired denominator.

**The one thing that would make me raise my hand before November:** an equity raise
announcement, an 8-K on the borrowing base, or REI under ~$0.80 (which makes buying the calls
back for ~$50 worthwhile — the standing opportunity above).

---

## Still open

- **Purchase date** for the shares — needed for the CPA, and still listed as unknown.
- **⚠️ Qualified-covered-call question.** These rules generally require **≤12 months** to
  expiration; this LEAP had far more. It may therefore not be a qualified covered call, in
  which case the straddle rules could **suspend the stock's holding period**. Technical, and a
  CPA should settle it — but it is now a 2028 issue rather than a 2026 one.
- ~~Record why REI's oil assumption differs from OXY's $70, or align them.~~ **✅ Closed
  2026-08-20 — see the reaffirmation above. It was never a different oil view; the same $70
  mid-cycle applies and the position is simply too small (~$448 net exposure) and too
  encumbered to be worth unwinding.**

*This is analysis, not advice. The decision was Murphy's.*
