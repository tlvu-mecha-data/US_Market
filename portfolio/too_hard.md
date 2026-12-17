# Too hard

> "We have three baskets for investing: yes, no, and too tough to understand." — Charlie Munger

A company goes here when it is **hard to understand / cash flow is unpredictable**, **management is not trustworthy**, or it has
a **red flag** (`methodology/04_red_flags.md`). Write the reason and the evidence briefly so nobody researches it again from scratch.
Revisit only when something basic changes (new owner, new management, simpler business).

Reason groups: `hard to understand` · `unpredictable cash flow` · `management` · `accounting red flag` · `dilution` ·
`leverage` · `related parties` · `regulation / policy` · `technology disruption`.

Companies rejected automatically by the screen (low ROE, failed retained earnings test) are listed in `data/too_hard.csv`
by the screening code; move one here when a person has looked at it.

| Ticker | Industry | Date | Reason group | Reason and evidence (source) | What would make us look again |
|---|---|---|---|---|---|
| CPAY | payments | 2026-12-17 | management | FTC case: district court (2023) and appeals court (2026) found FleetCor (now Corpay) charged hidden fees and misled customers; CEO Ron Clarke held liable on all but one count; $100M settlement Sept 2026 (FTC press release 2026-09-17). Business numbers are excellent (ROE 25-34%). Details: `industries/payments/_industry.md`. | New CEO and two years of clean conduct |
| FISV | payments | 2026-12-17 | management | $6.45B goodwill impairment Q3 2026 (10-Q), revenue falling 2026, SEC and DOJ investigations into 2025 guidance, securities class action (2026). Details: `industries/payments/_industry.md`. | Investigations closed, organic growth back, two honest guidance years |
| GPN | payments | 2026-12-17 | leverage | Serial debt-funded acquirer (TSYS 2019, Worldpay 2026); ROE on start equity 0-7% since 2020 (SEC data); net loss $1.5B 9M 2026; net leverage 3.5x (Q1 2026 call). Details: `industries/payments/_industry.md`. | Leverage under 3x and ROE above 15% for 3 years |
| FIS | payments | 2026-12-17 | accounting red flag | $17.7B goodwill write-downs in 10 years (Worldpay), ROE -35% and -24% in 2022-2023 (SEC data); buying Issuer Solutions 2026. Details: `industries/payments/_industry.md`. | Several clean years after the Issuer Solutions deal |
| XYZ | payments | 2026-12-17 | dilution | 5y average ROE on start equity 2%, diluted shares +29% in 5 years, SBC 5% of revenue (SEC data); Cash App consumer-protection and AML settlements in 2025 [Reference]. Details: `industries/payments/_industry.md`. | ROE above 15% with falling share count |
| WU | payments | 2026-12-17 | technology disruption | Cash remittance losing share to digital; net income falling, retained earnings test negative (SEC data). Details: `industries/payments/_industry.md`. | Proof that digital share offsets the decline |
| AFRM | payments | 2026-12-17 | hard to understand | Consumer lender dependent on credit and funding markets; FY2026 profit mostly a one-off $1.44B tax benefit (10-K). Details: `industries/payments/_industry.md`. | Profitable through a credit downturn |
| CRCL | payments | 2026-12-17 | unpredictable cash flow | Profit = interest on stablecoin reserves, moves with Fed rates; SBC 21% of revenue FY2025 (SEC data). Details: `industries/payments/_industry.md`. | Revenue that does not depend on interest rates |
| FOUR | payments | 2026-12-17 | leverage | Debt-funded acquisitions, net margin ~3%, goodwill larger than equity (SEC data). Details: `industries/payments/_industry.md`. | Lower leverage and steady ROE |
| PAYO, MQ, FLYW, RPAY, LSAK, USIO | payments | 2026-12-17 | unpredictable cash flow | Small, barely profitable or loss-making, SBC up to 17% of revenue, share counts rising since listing (SEC data). Details: `industries/payments/_industry.md`. | Several years of real profit |
| AXP | payments | 2026-12-17 | regulation / policy | Wonderful business (ROE 36-38% on start equity, write-offs ~2%), but bank gate 1 fails: Fed and OCC anti-money-laundering cease-and-desist orders of 8 Oct 2026 are still open ($350M fine; 10-Q Q3 2026 Note 7), after a ~$230M DOJ/Fed settlement over small-business sales practices (8-K 2025-01-16). Full valuation kept: intrinsic $286, buy price $164 if cleared. Details: `industries/payments/AXP/research.md`. | Fed and OCC terminate the orders, no new enforcement → move to Watch at ~$164 |
| PYPL | payments | 2026-12-17 | unpredictable cash flow | Branded checkout (the profit core) flat in 2026 while PayPal-branded revenue fell ~$230M in 9M 2026 on merchant incentives (10-Q Q3 2026); growth shifting to low-margin Braintree; retained test $0.09 per $1 per share 2021–TTM (SEC data); CEO replaced Feb 2026, CFO leaves Feb 2027 (8-Ks); securities suits over 2027-target statements. Cheap (P/E 10×) but 2031 earnings range too wide ($30–$79/share). Details: `industries/payments/PYPL/research.md`. | Branded checkout +5% for four quarters with stable take rate; new team meets guidance two years |
| EEFT | payments | 2026-12-17 | unpredictable cash flow | Deep dive: profit fell from $347M (2019) to $280M (TTM Q3 2026) while revenue rose 60%; diluted EPS $6.31 → $6.14; per-share retained earnings test $0.02 per $1 since 2019 (SEC data). Remittances hit by US policy (Cross-Border op. income −28% 9M 2026, 10-Q), DCC by multi-currency cards and EU rules, ATMs by less cash. P/E 11× but ~18× owner earnings. Details: `industries/payments/EEFT/research.md`. | Two years of rising owner earnings per share with remittance profit stable, and price below ~$29 |
