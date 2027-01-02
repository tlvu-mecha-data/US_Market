# Local AI vs Claude: NVR, AYI, ALG, BLBD, INTU

Made 2027-01-01. Both read the same five annual reports (10-Ks). Claude's notes were saved before any local AI draft existed. Where the two disagreed, the report text decided. Claude did not re-check every line of the drafts. No valuation and no buy price.

## Verdict
- **Trust it for collecting facts.** The facts checked where the two differed were in the reports. It also found useful things Claude's notes left out.
- **Do not trust its verdict.** It said "Look deeper" for all five, including ALG, which fails both of our return tests. It cannot sort good from poor.
- **Do not trust its risk order, or its silence.** If a draft doesn't mention a problem, that does not mean there isn't one.

## Company by company

| | Local AI got right | Local AI missed or got wrong |
|---|---|---|
| **NVR** | Falling orders, backlog and margin; South East profit -48%; 2026 margin warning | Mortgage rates missing from its risk list; about $76M of lot deposit losses found but thrown out by our own checker |
| **AYI** | $51.3M tariff refunds flagged as one-off; Mexico; no recall insurance (not in Claude's notes) | Did not say last year's charges flatter the 34% profit jump; the write-up never says growth was mostly bought (QSC) |
| **ALG** | New CEO, acquisitions, sales by division, CEO change costs (not in Claude's notes) | Never mentions that it fails both return tests, though the table above its text says so; put engine emission rules first, ahead of weak demand; missed vegetation profit -59% |
| **BLBD** | The $159.7M one-time gain, the pension charge, rivals | Left out the falling order backlog (4,800 to 2,670 in two years) and that $248M of $326M sales growth came from Micro Bird. It had collected both facts, then dropped them |
| **INTU** | AI as the top risk; restructuring; stock pay; loan losses; the advertising order against Intuit was thrown out by a court (Claude's notes only said "older case") | Missed the two shareholder lawsuits of July and August 2026; missed that online paying customers grew only 3% while revenue per customer grew 15%; called retiring old shares a $27bn "capital return" (it is bookkeeping; buybacks were $5.4bn); called loans bought from a partner bank "related-party" without support |

## Two differences where both were right
- **AYI in Mexico:** 49% of products come from its own plants there, 52% including outside makers.
- **BLBD deal costs:** the report gives both $7.2M (old Blue Bird only) and $7.8M (total).

## Faults found, and what was fixed (code fixed 2027-01-01, drafts not yet rerun)
- **Dropped facts:** every fact collected but not used is now listed at the end of each draft, so BLBD's order backlog shows up.
- **Correct facts thrown out:** reports written in thousands confused the checker. On the saved facts, 48 thrown-out facts now pass (NVR 18, BLBD 14, ALG 10, INTU 6), including NVR's $76M of lot deposit losses.
- **Lawsuits:** code now searches the report for warning words such as "class action". It finds INTU's two shareholder lawsuits.
- **No more verdicts:** the local AI now lists questions to check instead of saying "look deeper". The result of our return tests is printed at the top. It sets the reading order only and never drops a company.
- **NVR's false alarm** about unknown numbers is gone.
- **BLBD buybacks:** the table shows $3M, but the report says $42.1M plus $2.7M tied to stock awards. Correction: this is not our code. Blue Bird labelled the $42.1M as preferred stock in its SEC data. The table still shows $3M, but the lines printed in the report now appear under it.

## Order for deep dives (research order, not a buy list)
1. **INTU**: strongest business of the five; the question is AI, plus the two lawsuits.
2. **NVR**: excellent returns, in a housing slowdown.
3. **AYI**: decent, but growth is mostly bought.
4. **BLBD**: wait for a normal year without the one-time gain.
5. **ALG**: skip for now; fails both return tests.

This is the same order as in Claude's own notes. The drafts gave no reason to change it.

## Time
89 minutes for all five, 11 to 24 minutes each. 491 facts kept, 93 thrown out.
