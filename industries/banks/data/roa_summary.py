"""Compare banks on long-term ROA (run from repo root, after roa_history.py; takes seconds, no downloads):
    python3 industries/banks/data/roa_summary.py
Reads roa_yearly.csv, data/watchlist.csv and each valuation.yaml. Writes roa_summary.csv and ../roa_comparison.md (tables).
Groups (our choice, set 2026-12-29 from the spread of the studied banks: middle bank 1.05-1.1%, best quarter above ~1.25%).
The middle year (median) is used, so one freak year (a sale gain, a 2020 provision) does not decide the group:
  Strong   middle year >= 1.25%, at least 1% in 8 of 10 years, worst year >= 0.70%
  Uneven   middle year >= 1.25% but fails one of the two steadiness tests
  Average  middle year >= 1.00% and at least 1% in half the years
  Weak     everything else
  Short    fewer than 8 yearly figures in 2016-2025: not judged
  n/c      not comparable: Argentine inflation accounts, or mostly a payments company
"""
from pathlib import Path
import pandas as pd, yaml
ROOT = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent
FOREIGN_USD = "HSBC UBS SAN BLX NTB VRSA".split()
NOT_COMPARABLE = "BMA BBAR SUPV GGAL KSPI GDOT".split()
OURS = "JPM BAC WFC PNC CFR FFIN FBNC BANR FBK".split()  # studies written by US_Market; the rest belong to Duet

y = pd.read_csv(D / "roa_yearly.csv")
w = pd.read_csv(ROOT / "data/watchlist.csv"); w = w[w.industry == "banks"].set_index("ticker")
ann = y[y.year != "YTD"].assign(year=lambda d: d.year.astype(int)); ytd = y[y.year == "YTD"].set_index("ticker")
rows = []
for t, s in w.iterrows():
    a = ann[ann.ticker == t].set_index("year").sort_index(); x = a[a.index.isin(range(2016, 2026))].roa
    r = dict(ticker=t, name=s["name"], status=s.status, owner="US_Market" if t in OURS else "Duet", years=len(x),
             buy_price=s.buy_price, price=s.price, price_date=s.price_date, expected_return=s.expected_return_at_price)
    if len(a):
        last = ytd.loc[t] if t in ytd.index else a.iloc[-1]
        early = a[a.index.isin(range(2010, 2016))].roa
        r |= dict(roa_avg=x.mean(), roa_mid=x.median(), roa_worst=x.min(), worst_year=x.idxmin() if len(x) else None,
                  years_1pct=int((x >= .01).sum()), roa_last3=x[x.index >= 2023].mean(), last_year=int(x.index.max()),
                  roa_2026_ytd=ytd.roa.get(t), roa_2010_15=early.mean() if len(early) >= 4 else None)
        foreign = last.currency != "USD" or t in FOREIGN_USD; b = last.assets_close / 1e9
        r |= dict(assets_bn=None if last.currency != "USD" else round(b, 1),
                  group="Foreign" if foreign else "US over $100B" if b >= 100 else "US $10-100B" if b >= 10 else "US under $10B")
        f = yaml.safe_load(open(ROOT / f"industries/banks/{t}/valuation.yaml")); m = f.get("market") or {}; f = f.get("financial") or {}
        if not foreign and f.get("bvps") and m.get("diluted_shares_m"):
            eps = f.get("eps_normalized") or f["bvps"] * f["sustainable_roe"]
            r["roa_in_valuation"] = eps * m["diluted_shares_m"] * 1e6 / last.assets_close
    else: r |= dict(group="No filed record")
    n = len(x)
    if t in NOT_COMPARABLE: c = "n/c"
    elif n < 8: c = "Short"
    elif r["roa_mid"] >= .0125: c = "Strong" if r["years_1pct"] >= .8 * n and r["roa_worst"] >= .007 else "Uneven"
    else: c = "Average" if r["roa_mid"] >= .01 and r["years_1pct"] >= .5 * n else "Weak"
    now = r.get("roa_2026_ytd"); now = now if pd.notna(now) else (a.roa.iloc[-1] if len(a) else None)
    r["slipping"] = bool(c in ("Strong", "Uneven", "Average") and now < .8 * r["roa_mid"])  # latest ROA over a fifth below its middle year
    rows.append(r | dict(roa_class=c))
o = pd.DataFrame(rows)
ok = ~o.roa_class.isin(["Short", "n/c"])
o["peer_rank"] = o[ok].groupby("group").roa_mid.rank(ascending=False, method="min")
o["peer_count"] = o.group.map(o[ok].groupby("group").size())
o["peer_mid"] = o.group.map(o[ok].groupby("group").roa_mid.median())
o = o.sort_values(["group", "roa_mid"], ascending=[True, False])
o.round(5).to_csv(D / "roa_summary.csv", index=False)

p = lambda v, d=2: "" if pd.isna(v) else f"{v * 100:.{d}f}%"
def table(d):
    out = ["| Rank | Ticker | Long-term ROA | Middle year | ROA, 10-yr avg | Worst year | Years at 1%+ | 2023-25 avg | 2026 so far | 2010-15 avg | Status | Buy price | Price | Study by |", "|" + "---|" * 14]
    for _, r in d.iterrows():
        worst = "" if pd.isna(r.roa_worst) else f"{p(r.roa_worst)} ({int(r.worst_year)})"
        rk = "" if pd.isna(r.peer_rank) else int(r.peer_rank); yrs = "" if pd.isna(r.years_1pct) else f"{int(r.years_1pct)} of {r.years}"
        m = lambda v: "" if pd.isna(v) else f"${v:,.2f}"
        out.append(f"| {rk} | {r.ticker} | {r.roa_class}{", slipping" if r.slipping else ""} | {p(r.roa_mid)} | {p(r.roa_avg)} | {worst} | {yrs} | {p(r.roa_last3)} | {p(r.roa_2026_ytd)} | {p(r.roa_2010_15)} | {str(r.status).replace('_', ' ')} | {m(r.buy_price)} | {m(r.price)} | {r.owner} |")
    return "\n".join(out)
f = D.parent / "roa_comparison.md"
if f.exists():
    head = f.read_text().split("<!-- TABLES -->")[0]
    f.write_text(head + "<!-- TABLES -->\n\n" + "\n\n".join(f"### {g}\n\n{table(d)}" for g, d in o.groupby("group")) + "\n")
if __name__ == "__main__":
    print(pd.crosstab(o.group, o.roa_class).to_string()); print(o[ok.reindex(o.index)].groupby("group").roa_mid.describe().round(4).to_string())
