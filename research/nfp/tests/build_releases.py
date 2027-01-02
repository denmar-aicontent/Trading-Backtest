"""Builds releases.csv: one row per US jobs report, 2009-2026, forecast and first-published actual.
python3 -I build_releases.py DIR   (DIR holds ff.csv, fx pages and MQL5 exports, see ../README.md for links)"""
import sys, re, json, pandas as pd
D = sys.argv[1]; num = lambda x: float(str(x).replace("K", "").replace("%", "").replace(",", "").replace("<", "")) if str(x) not in ("nan", "") else float("nan")
d = pd.read_csv(f"{D}/ff.csv"); d = d[d.Currency == "USD"]; d["date"] = d.DateTime.str[:10]; out = {}
for ev, k in (("Non-Farm Employment Change", "nfp"), ("Unemployment Rate", "ur"), ("Average Hourly Earnings m/m", "ahe")):
    for r in d[d.Event == ev].itertuples(): out.setdefault(r.date, dict(source="Forex Factory archive")).update({k: num(r.Actual), k + "_f": num(r.Forecast)})
# LSEG consensus quoted by Fox Business on the day (April: about 130K, Benzinga; earnings only where a source gave the forecast)
for dt, a, f, u, uf, h, hf in (("2025-05-02", 177, 130, 4.2, 4.2, .2, .3), ("2025-06-06", 139, 130, 4.2, 4.2, .4, .3), ("2025-07-03", 147, 110, 4.1, 4.3, .2, None), ("2025-08-01", 73, 110, 4.2, 4.2, .3, None), ("2025-09-05", 22, 75, 4.3, 4.3, .3, None), ("2025-11-20", 119, 50, 4.4, 4.3, .2, None), ("2025-12-16", 64, 50, 4.6, 4.4, .1, None)):
    out[dt] = dict(source="News reports", nfp=a, nfp_f=f, ur=u, ur_f=uf, ahe=h, ahe_f=hf)
for f, k in (("www.fxempire.com.html", "nfp"), ("fx_unemployment-rate.html", "ur"), ("fx_average-hourly-earnings.html", "ahe")):
    for x in json.loads(re.search(r'"prints":(\[.*?\])', open(f"{D}/{f}", errors="replace").read()).group(1)): out.setdefault(x["date"][:10], dict(source="FXEmpire")).update({k: num(x["actual"]), k + "_f": num(x["forecast"])})
t = pd.DataFrame.from_dict(out, orient="index").sort_index().rename_axis("date").reset_index(); t = t[t.date >= "2009"]; w = pd.to_datetime(t.date); t["first_friday"] = (w.dt.dayofweek == 4) & (w.dt.day <= 7); t = t[["date", "first_friday", "nfp", "nfp_f", "ur", "ur_f", "ahe", "ahe_f", "source"]]; t.to_csv("releases.csv", index=False)
print(len(t), "releases", t.date.min(), t.date.max(), "first Fridays", t.first_friday.sum(), "| missing values", t.isna().sum().to_dict())
m = pd.read_csv(f"{D}/www.mql5.com.html", sep="\t"); m["date"] = m.Date.str.replace(".", "-"); x = t.merge(m, on="date", how="left"); print("in MQL5:", x.ActualValue.notna().sum(), "| actual differs:", x[(x.ActualValue - x.nfp).abs() > 1][["date", "nfp", "ActualValue"]].values.tolist()); print("only in MQL5:", sorted(set(m.date[m.date >= "2009"]) - set(t.date)), "| dates not in MQL5:", sorted(set(t.date[t.date >= m.date.min()]) - set(m.date)))
u = pd.read_csv(f"{D}/m_unemployment-rate.tsv", sep="\t"); u["date"] = u.Date.str.replace(".", "-"); y = t.merge(u, on="date"); print("unemployment differs:", y[(y.ActualValue - y.ur).abs() > .05][["date", "ur", "ActualValue"]].values.tolist())
