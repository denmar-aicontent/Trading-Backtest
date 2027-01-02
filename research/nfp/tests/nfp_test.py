"""The user's idea: on US jobs Fridays, a number better than forecast (green on Forex Factory) sends price down, a worse one sends it up.
python3 nfp_test.py DATA_DIR OLD_GOLD_DIR OLD_FX_DIR [--check]      releases.csv comes from build_releases.py

"Price" = gold, EUR/USD, GBP/USD, AUD/USD. USD/JPY is turned round, because there a strong dollar sends price up.
FIXED BEFORE THE FIRST RUN
  Better for the dollar: payrolls above forecast, unemployment below forecast, hourly earnings above forecast. Equal to forecast = left out.
  Start price : last price before 08:28 New York time, so an early jump is counted in the move.
  Main question: is price at 09:30 on the side the user expects, after the payrolls number? Also at 08:31, 08:35, 08:45 and 16:55.
  TRUE for a market if the hit rate is above 50% with z >= 1.96.
  Every report is used, also the delayed ones not on a first Friday; first Fridays alone are shown too.
  TRADING IT: enter at the first price of 08:31, after the number is out, in the expected direction. Nobody can enter at the start price.
    a) hold to 09:30, b) hold to 16:55, c) stop 5 pips beyond the other side of the 08:28-08:30 candles, target 1:3, closed at 16:55.
    Cost 0.8 pips (the user's normal cost) and 5 pips (spreads widen at the release; the figure is an assumption).
    It works if the net average is above 0 with z >= 1.96 for gold or for the four currency pairs pooled (errors grouped by day), at 5 pips."""
import sys, os
import numpy as np, pandas as pd

PIP = {"XAUUSD": .1, "EURUSD": 1e-4, "GBPUSD": 1e-4, "AUDUSD": 1e-4, "USDJPY": .01}; AT = {"08:31": 1, "08:35": 5, "08:45": 15, "09:30": 60, "16:55": 505}


def load(D, O, F):
    t = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "releases.csv")); s = lambda a, b, g: g * np.sign((t[a] - t[b]).round(6)); t["NFP"], t["UR"], t["AHE"] = s("nfp", "nfp_f", 1), s("ur", "ur_f", -1), s("ahe", "ahe_f", 1); rows = []
    z0 = pd.to_datetime(t.date + " 08:30").dt.tz_localize("America/New_York").dt.tz_convert("UTC").dt.as_unit("ns").astype("int64").to_numpy(); M = 60 * 10 ** 9
    for p, pip in PIP.items():
        x = pd.concat([pd.read_pickle(f"{q}/{p}_1m.pkl") for q in (O if p == "XAUUSD" else F, D)]); x = x[~x.index.duplicated()].sort_index(); i = x.index.as_unit("ns").asi8; o, h, l, c = (x[k].to_numpy() for k in ("open", "high", "low", "close")); g = 1 if p == "USDJPY" else -1
        for n, z in enumerate(z0):
            at = lambda m: np.searchsorted(i, z + m * M)                     # first minute at or after 08:30 + m
            a = at(-2) - 1; e = at(1); r = dict(n=n, sym=p)
            if a < 0 or i[a] < z - 30 * M or e >= len(i) or i[e] > z + 4 * M or at(1) - at(0) < 1: continue
            for k, m in AT.items(): j = at(m) - 1; r[k] = g * (c[j] - c[a]) / pip if i[j] >= z + (m - 20 if m > 20 else 0) * M else np.nan      # + = the dollar got stronger
            r["in60"], r["in505"] = (g * (c[at(m) - 1] - o[e]) / pip for m in (60, 505)); r["hi"], r["lo"] = h[at(-2):e].max(), l[at(-2):e].min(); r["entry"] = o[e]
            for d in (1, -1):                                               # d = 1: trade a stronger dollar
                up = d * g; st = (r["lo"] - 5 * pip) if up == 1 else (r["hi"] + 5 * pip); k = abs(o[e] - st); R = None
                for j in range(e, at(505)):
                    if (l[j] <= st if up == 1 else h[j] >= st): R = -max(1, up * (o[e] - o[j]) / k) if j > e else -1.; break
                    if j > e and up * ((h[j] if up == 1 else l[j]) - o[e]) >= 3 * k: R = 3.; break
                r[f"R{d}"] = up * (c[at(505) - 1] - o[e]) / k if R is None else R; r[f"k{d}"] = k / pip
            rows.append(r)
    return t, pd.DataFrame(rows).merge(t.reset_index(names="n"), on="n")


def hit(v): v = v.dropna(); v = v[v != 0]; n = len(v); p = (v > 0).mean() if n else np.nan; return n, p, (p - .5) / np.sqrt(.25 / n) if n else np.nan


def mean(x, d): x = pd.Series(np.asarray(x, float)); m = x.mean(); s = (x - m).groupby(np.asarray(d)).sum(); return m, m / (np.sqrt((s ** 2).sum()) / len(x))


if __name__ == "__main__":
    t, X = load(*sys.argv[1:4]); pd.set_option("display.width", 200, "display.max_columns", 30, "display.max_rows", 300)
    if "--check" in sys.argv:
        x = X[X.date == "2026-11-06"]; print("6 Nov 2026 signals:", t[t.date == "2026-11-06"][["NFP", "UR", "AHE"]].values.tolist()); print(X.groupby("sym").n.count().to_dict()); d = pd.read_pickle(f"{sys.argv[1]}/XAUUSD_1m.pkl"); w = d.loc[pd.Timestamp("2025-08-01 08:26", tz="America/New_York"):pd.Timestamp("2025-08-01 08:31", tz="America/New_York")]
        r = X[(X.date == "2025-08-01") & (X.sym == "XAUUSD")].iloc[0]; assert abs(r["08:31"] + (w.close.iloc[4] - w.close.iloc[1]) / .1) < 1e-6 and r.entry == w.open.iloc[5] and r.NFP == -1; print("start, 08:31 price and entry match by hand on 1 Aug 2025"); sys.exit()
    MK = {"gold": ["XAUUSD"], "EUR/USD": ["EURUSD"], "GBP/USD": ["GBPUSD"], "AUD/USD": ["AUDUSD"], "USD/JPY (reversed)": ["USDJPY"]}; rows = []
    for m, s in MK.items():
        x = X[X.sym.isin(s) & (X.NFP != 0)]; r = dict(market=m)
        for k in AT: n, p, z = hit(x[k] * x.NFP); r[k] = p; r["z " + k] = z if k in ("08:31", "09:30") else None
        rows.append({**r, "reports": len(x), "first Fridays 09:30": hit((x["09:30"] * x.NFP)[x.first_friday])[1]})
    print("1. PAYROLLS: share of reports where price went the way the user expects"); print(pd.DataFrame(rows).dropna(axis=1, how="all").round(3).to_string(index=False)); rows = []
    big = (t.nfp - t.nfp_f).abs(); X["big"] = big.loc[X.n].to_numpy() >= 50; X["sum"] = X.NFP + X.UR + X.AHE.fillna(0)
    for nm, f, s in (("payrolls", lambda x: x.NFP != 0, "NFP"), ("  missed or beat by 50K or more", lambda x: (x.NFP != 0) & x.big, "NFP"), ("  by less than 50K", lambda x: (x.NFP != 0) & ~x.big, "NFP"), ("  better than forecast (price down)", lambda x: x.NFP == 1, "NFP"), ("  worse than forecast (price up)", lambda x: x.NFP == -1, "NFP"), ("unemployment", lambda x: x.UR != 0, "UR"), ("hourly earnings", lambda x: x.AHE.abs() == 1, "AHE"), ("payrolls and unemployment agree", lambda x: (x.NFP == x.UR) & (x.NFP != 0), "NFP"), ("payrolls and unemployment disagree, by payrolls", lambda x: x.NFP * x.UR == -1, "NFP"), ("all three agree", lambda x: x["sum"].abs() == 3, "NFP"), ("2009-2017, payrolls", lambda x: (x.NFP != 0) & (x.date < "2018"), "NFP"), ("2018-2026, payrolls", lambda x: (x.NFP != 0) & (x.date >= "2018"), "NFP")):
        r = dict(number=nm)
        for m in ("XAUUSD", "EURUSD"): x = X[(X.sym == m) & f(X)]; r[m[:3] + " n"] = len(x); [r.update({f"{m[:3]} {k}": hit(x[k] * x[s])[1]}) for k in ("08:31", "09:30", "16:55")]; r[m[:3] + " z 09:30"] = hit(x["09:30"] * x[s])[2]
        rows.append(r)
    print("\n2. WHICH NUMBER MATTERS, gold and EUR/USD"); print(pd.DataFrame(rows).round(3).to_string(index=False)); rows = []
    for nm, f, s in (("payrolls", lambda x: x.NFP != 0, "NFP"), ("payrolls and unemployment agree", lambda x: (x.NFP == x.UR) & (x.NFP != 0), "NFP"), ("all three agree", lambda x: x["sum"].abs() == 3, "NFP"), ("payrolls by 50K or more", lambda x: (x.NFP != 0) & x.big, "NFP")):
        for m, sy in (("gold", ["XAUUSD"]), ("four currency pairs", ["EURUSD", "GBPUSD", "AUDUSD", "USDJPY"])):
            x = X[X.sym.isin(sy) & f(X)]; g = x[s]; r = dict(signal=nm, market=m, trades=len(x)); R = np.where(g == 1, x.R1, x["R-1"]); k = np.where(g == 1, x.k1, x["k-1"])
            for c, v in (("to 09:30", x.in60 * g), ("to 16:55", x.in505 * g)): r[c + " pips"] = v.mean(); r[c + " z at 5"] = mean(v - 5, x.date)[1]
            r.update({"1:3 win": (R == 3).mean(), "1:3 R at 0.8": mean(R - .8 / k, x.date)[0], "1:3 R at 5": mean(R - 5 / k, x.date)[0], "z at 5": mean(R - 5 / k, x.date)[1], "stop pips": np.median(k)}); rows.append(r)
    print("\n3. TRADING IT from 08:31"); print(pd.DataFrame(rows).round(2).to_string(index=False)); g = X[X.sym == "XAUUSD"]; x = g[(g.NFP != 0)]; a = x["08:31"] * x.NFP; b = x["16:55"] * x.NFP; print("\nGold: first minute as expected", (a > 0).sum(), "times; of those, on the wrong side by 16:55:", ((a > 0) & (b < 0)).sum()); print("median first-minute move in pips:", X.groupby("sym")["08:31"].apply(lambda v: v.abs().median()).round(0).to_dict())
    w = X[X.sym.isin(["XAUUSD", "EURUSD"])].pivot(index="date", columns="sym", values=["08:31", "09:30", "16:55"]) * -1; w.columns = [f"{b} {a}" for a, b in w.columns]; L = t[["date", "first_friday", "nfp", "nfp_f", "ur", "ur_f", "ahe", "ahe_f", "NFP", "UR", "AHE"]].merge(w.round(1).reset_index(), on="date", how="left"); L.to_csv("nfp_moves.csv", index=False); print("\n4. LATEST REPORTS. NFP, UR, AHE: 1 = better for the dollar. Moves in pips from the start price, - = down"); print(L.tail(13).drop(columns=["first_friday"]).to_string(index=False))
