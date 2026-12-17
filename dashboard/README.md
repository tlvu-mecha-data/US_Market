# Buy price watch dashboard

A single static page that shows each quality company's current price against its buy price.

```bash
python dashboard/build.py            # reads data/watchlist.csv, portfolio/too_hard.md (+ data/too_hard.csv if present)
python dashboard/build.py --sample   # fake rows, layout check only
open dashboard/index.html
```

The dashboard does not value companies. Buy prices come from the valuation engine
(per-company `valuation.yaml`, exported to `data/watchlist.csv`).

## Input columns (`data/watchlist.csv`)

| column | meaning |
|---|---|
| ticker, name, industry | identity |
| tailwind | yes/no; tailwind industries sort first |
| roe_avg_5y | 5-year average ROE on beginning-of-year equity (0.25 or 25%) |
| bvps, payout_ratio | book value per share, payout ratio |
| risk | low / medium / high |
| intrinsic_value | value per share from the engine |
| buy_price | price for the 20% target return with margin of safety. If empty, derived as `intrinsic_value × (1 − margin_of_safety)` and flagged "derived" |
| margin_of_safety | optional; defaults 25% low, 30% medium, 40% high risk (guess, change in `build.py`) |
| price, price_date | latest price and its date |
| status | watch / hold / too_hard / rejected |
| expected_return_at_price, retained_earnings_return | optional, shown with a check when ≥ 20% |
| notes, too_hard_reason | free text; the word "guess" in notes adds a guess badge |

Zones: **Buy zone** price ≤ buy price; **Near** within 10% above it; **Wait** otherwise.
