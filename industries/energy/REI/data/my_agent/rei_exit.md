# REI — exit mechanics

*Prepared 2026-08-14. This is mechanics and arithmetic, not a recommendation to trade.
The decision is Murphy's; a licensed professional should review the tax points.*

---

## The binding constraint, first

**You cannot simply sell the 1,000 shares.** They are collateral for 10 short calls
(REI 1/21/28 $1.50 C). Selling the stock alone leaves you **naked short 10 calls** — Schwab
will most likely reject the order outright, and if it didn't, you'd be holding uncapped
upside risk on a stock you'd decided to leave.

**Any exit is a two-leg trade.** The stock leg is free and instant. The option leg is the
entire problem.

| | Stock leg | Option leg |
|---|---|---|
| Size | 1,000 sh = $1,340 | 10 contracts |
| Liquidity | ~1.86M shares/day — **your order is 0.05% of a day** | LEAPs on a $1.34 stock, 17 months out. **Thin** |
| Cost to trade | $0 commission, no meaningful spread | $6.50 commission — **and the bid/ask, which is the real cost** |
| Verdict | Frictionless | **This is where the money leaks** |

**No dividend on REI**, so there is **no early-assignment risk**. Nobody can force the calls
on you before January 2028. There is no clock on this decision.

---

## The number that should change how you think about it

The position shows as **8.5% of equities**. Its actual economic exposure is nothing like that.

```
long 1,000 shares                      delta  +1,000
short 10 calls (delta ≈ 0.67 at 81% IV) delta    −666
                                       ─────────────
NET DELTA                                      +334
```

**Your real exposure to REI's share price is about 334 shares — roughly $448, or 2.3% of the
book.** The covered call has already neutralised about two-thirds of this position.

That matters for the exit, because **you would be paying an illiquid option spread to remove
exposure that is largely already gone.** It doesn't argue against exiting. It argues that
there is no reason to rush or to pay up.

---

## The arithmetic

**Position basis:** 1,000 sh at $1.08 = $1,080, less $410 of premium received = **$670 net
cash invested.**

**Full unwind at today's marks** — sell 1,000 sh at $1.34 ($1,340), buy back 10 calls at
~$0.476 ($476):

> **Net proceeds ≈ $864. Realised gain ≈ +$194 (+28.9%) on the $670 invested.**

⚠️ The $475 call mark is from **2026-08-12** and the stock has moved since. **Pull a live
quote before entering anything.** A Black-Scholes cross-check puts that mark at ~81% implied
volatility, which is plausible for a levered small-cap E&P but is an estimate, not a quote.

**What the fill price on the option does to the outcome:**

| Fill on the calls | Cost | Net out | Realised gain |
|---:|---:|---:|---:|
| $0.38 | $380 | $960 | **+$290** |
| $0.42 | $420 | $920 | +$250 |
| $0.475 | $475 | $865 | +$195 |
| $0.52 | $520 | $820 | +$150 |
| $0.58 | $580 | $760 | +$90 |

**Every $0.05 of slippage on the option costs $50 — 7.5% of your net capital in this
position.** On a $670 position, patience on the limit price is worth more than anything else
in this document.

---

## The routes

### 1. Combined unwind — one net order *(cleanest)*

Sell 1,000 REI **and** buy to close 10 REI Jan-2028 $1.50 calls as a **single multi-leg
order with a net credit limit**. Schwab supports covered-stock/unwind orders; confirm the
exact ticket type with them.

- **Pro:** never naked, no leg risk, one price to control.
- **Con:** a combo order on an illiquid option may sit unfilled longer than two separate ones.
- **How to price it:** set the net credit at (stock bid) − (option mid), then work it. Do not
  send it as a market order.

### 2. Sequential — close the calls first, then sell the stock

- **Buy to close 10 calls** with a limit order at or near the mid. Wait for it. Then **sell
  1,000 shares** at market — that leg is genuinely liquid.
- **Pro:** you control the hard leg on its own and can be patient with it. The stock leg
  executes instantly whenever you want.
- **Con:** between the two fills you are long 1,000 unhedged shares. That is $1,340 of
  exposure for minutes — trivial.
- **Never do it the other way round.** Selling the stock first leaves you naked short.

### 3. Partial — sell 500 shares, close 5 calls

Halves the position and halves the spread paid. Keeps optionality on the oil price while
reducing the line. Works if the goal is sizing rather than a clean exit.

### 4. Do nothing and let it run to January 2028

Not an exit, but it is the honest comparison and it deserves numbers, because **you already
own the outcome.**

Terminal value if held = **min(1,000 × price, $1,500)** — the $1.50 strike is the cap.

| REI at expiry | Terminal value | vs $670 invested | **vs exiting now at $864** |
|---:|---:|---:|---:|
| $0.35 | $350 | −$320 | **−$514** |
| $0.50 | $500 | −$170 | −$364 |
| $0.67 | $670 | breakeven | −$194 |
| **$0.86** | $864 | +$194 | **breakeven vs exiting** |
| $1.00 | $1,000 | +$330 | +$136 |
| $1.34 | $1,340 | +$670 | +$476 |
| $1.50+ | $1,500 | +$830 | +$636 |

**Exiting now at ~$864 is equivalent to REI trading at $0.86 in January 2028.** Above that,
holding wins. Below it, exiting wins.

---

## The decision runs off one number you already set

From [research/rei.md](rei.md), at 4.0x EV/EBITDA less $359M of net debt:

| Sustained WTI | REI fair value | Terminal if held | **vs exiting now** |
|---:|---:|---:|---|
| **$70** | **$0.35** | $350 | **exiting is better by ~$514** |
| $75 | $0.70 | $700 | exiting is better by ~$164 |
| $80 | $1.06 | $1,060 | holding is better by ~$196 |
| $85 | $1.42 | $1,420 | holding is better by ~$556 |
| $90 | $1.77 | $1,500 | holding is better by ~$636 |

**You set mid-cycle WTI at $70 this afternoon for OXY. On that same assumption, exiting REI
now is worth roughly $514 more than holding to expiry.** The crossover is around **$78 WTI**.

That is the useful discipline here: **the REI exit and the OXY trigger run off the same
number.** If $70 is the assumption, it should govern both, or neither.

---

## Tax — for the CPA, not for me to settle

This is a taxable Schwab individual account. Four items:

1. **Holding period is unrecorded.** `portfolio.md` lists purchase dates under "Not yet
   known." Whether the ~$260 stock gain is short- or long-term depends on it. **Pull the trade
   date from Schwab's Gain/Loss screen before filing anything.**

2. **⚠️ The LEAP may have suspended the holding period.** Under the qualified-covered-call
   rules (IRC §1092 / §1233), a written call generally must have **not more than 12 months**
   to expiration to qualify. **This one was written with well over 12 months to run**, so it
   may not be a qualified covered call — in which case the straddle rules can **suspend the
   stock's holding period** for as long as the call was open. That could convert what looks
   like a long-term gain into a short-term one. **This is genuinely technical and I am not a
   CPA. Flag it explicitly.**

3. **The option leg produces a short-term capital loss** of roughly $65 (received $410, pay
   ~$475). Gain or loss on closing a written equity option is short-term regardless of how
   long it was open.

4. **Realised results this year so far:** **−$64.68 on PDD** (2026-08-14) plus whatever REI
   produces. Capital losses offset capital gains first, then up to $3,000 of ordinary income.
   Whether that is worth anything this year depends on the salon's numbers — which is a
   `salon/Finance.xlsx` question, not a portfolio one.

---

## Practical checklist

1. **Pull a live option quote** — bid, ask, and open interest on REI Jan-2028 $1.50 calls.
   If open interest is very low, expect to work the order.
2. **Decide the route** — combined unwind, or close-calls-then-sell-stock. Never stock first.
3. **Use limit orders on the option leg. Never market.** $0.05 of slippage is 7.5% of the
   net capital here.
4. **Be patient.** No dividend means no early assignment, and 17 months of runway. Nothing
   forces this today.
5. **Record the trade date and cost basis** for the CPA, and note the qualified-covered-call
   question alongside it.
6. **Update** `portfolio.md`, `positions.json` and the review log afterwards — including the
   realised figure and the year-to-date loss stack.

**Then the $864 joins the $3,702.60 already sitting in cash**, taking the unallocated balance
to roughly **$4,567 — about 24% of the book.** That is a separate decision, and it does not
have to be made at the same time as this one.

*This is analysis, not advice. The decision is Murphy's.*
