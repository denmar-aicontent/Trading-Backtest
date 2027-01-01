"""The user's four entry criteria on top of Pivot 50 version 3.
python3 criteria_test.py DATA_DIR OLD_GOLD_DIR OLD_FX_DIR [--check]

USER'S CRITERIA: 1) 1-hour and 15-minute bias agree; 2) entry at a high-probability zone, in discount for longs and premium
for shorts; 3) liquidity sweep, then a market shift; 4) killzone only.
HOW EACH IS CODED, fixed before the first run (shorts are mirrored):
  Bias     : the 1-hour MSS that started the setup is up and its turn low is unbroken, and the 15-minute MSS is up. Pivot 50
             already needs both, so this adds nothing new. A stricter reading, no opposite 1-hour MSS since, was tried in the
             check before any results: it rejects the user's own trade 1, because the pullback itself closed below a 1-hour
             low. It is printed as a comparison only.
  Zone     : the 1-hour pivot's 50%. Discount = entry below the middle of the 1-hour move, turn low to highest high so far.
             "Price will respect it" cannot be known in advance; the 15-minute MSS after the touch is the sign that it did.
  Sweep    : version 3 rule, unchanged.
  Killzone : London 02:00-05:00 or New York 07:00-10:00, New York time. The order is placed inside it and is cancelled when it
             ends, or at the session end if that is earlier.
PASS: all data pooled, net average and edge over random above 0, both z >= 1.96, and net above 0 in both halves of the years.
All of this data has been used before, so a pass would still need new trades. Each criterion alone is for information."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B

KZ = ((120, 300), (420, 600)); G = dict(bias=0, zone=0, kz=0); _entry = B.entry
VAR = {"Pivot 50 version 3": (), "+ strict bias (comparison)": ("bias",), "+ discount / premium": ("zone",), "+ killzone": ("kz",), "ALL FOUR CRITERIA": ("zone", "kz")}


def events(M, sign):
    C = M.__dict__.setdefault("events", {})
    if sign not in C:
        He = M.tf["1h"][1]; C[sign] = [(He[j], L) for j, L in B.shifts(B.S(M.tf["1h"][0], sign), B.K1H)]
    return C[sign]


def entry(M, m, w1, start, ready, stop_low, level, out, tag):
    n = len(out); _entry(M, m, w1, start, ready, stop_low, level, out, tag)
    if len(out) == n: return
    r = out[-1]; p = r["place"]; s = tag["sign"]; up, dn = [[e for e in events(M, g) if e[0] <= p] for g in (s, -s)]
    if G["bias"] and (not up or dn and dn[-1][0] > up[-1][0]): out.pop(); return
    if G["zone"]:
        a = M.tf["1h"][2][up[-1][1]]; x = m.l[a:p].min(), m.h[a:p].max()
        if not r["lim"] < sum(x) / 2: out.pop(); return
    if G["kz"]:
        z = [b for a, b in KZ if a <= M.mod[p] < b]
        if not z: out.pop(); return
        f = r["fill"]
        if f >= 0 and (M.day[f] != M.day[p] or not M.mod[p] <= M.mod[f] < z[0]): r["fill"] = -1


B.entry = entry


def one(a):
    D, sym, nm = a; M = B.Market(D, sym); o = []
    for v, on in VAR.items():
        G.update({k: int(k in on) for k in G}); t, q, _ = B.trades(M, np.random.default_rng(11), 50)
        for x in (t, q): x["var"] = v; x["mk"] = nm
        o.append((t[t.strategy.str[0] == "P"], q[q.strategy.str[0] == "P"]))
    return [pd.concat([x[i] for x in o]) for i in (0, 1)]


if __name__ == "__main__":
    D, O, F = sys.argv[1:4]
    if "--check" in sys.argv:
        G.update(bias=0, zone=1, kz=1); M = B.Market(D, "XAUUSD"); p = B.signals(M, 1)[1]; r = [(str(M.ny[x["place"]])[:16], str(M.ny[x["fill"]])[:16], round(x["lim"], 2), round(x["stop"], 2)) for x in p if str(M.ny[x["place"]])[:10] == "2026-07-01"]; print(r)
        assert r == [("2026-07-01 04:00", "2026-07-01 04:11", 3969.15, 3959.4)]; assert all(any(a <= M.mod[x[k]] < b for a, b in KZ) for x in p for k in ("place", "fill") if x[k] >= 0); print("trade 1 passes all four; every order and fill is inside a killzone")
        import tempfile; td = tempfile.mkdtemp(); M.d.iloc[:len(M.d) // 2].to_pickle(f"{td}/XAUUSD_1m.pkl"); M2 = B.Market(td, "XAUUSD"); c = len(M2.utc) - 20000
        for g in (1, -1): k = lambda X: {(x["place"], x["fill"], round(x["lim"], 4)) for x in B.signals(X, g)[1] if x["place"] < c}; assert k(M) == k(M2) and k(M)
        print("no look-ahead"); sys.exit()
    J = [(D, "XAUUSD", "gold"), (D, "EURUSD", "currencies"), (O, "XAUUSD", "gold"), (D, "GBPUSD", "currencies"), (D, "USDJPY", "currencies"), (D, "AUDUSD", "currencies")] + [(F, s, "currencies") for s in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD")]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); pd.set_option("display.width", 220, "display.max_columns", 30); cut = pd.Timestamp("2018-01-01", tz="America/New_York"); rows = []
    for v in VAR:
        for g, mk in (("all", ["gold", "currencies"]), ("gold", ["gold"]), ("currencies", ["currencies"])):
            if g != "all" and v not in ("Pivot 50 version 3", "ALL FOUR CRITERIA"): continue
            t, q = T[(T["var"] == v) & T.mk.isin(mk)], Q[(Q["var"] == v) & Q.mk.isin(mk)]; rows.append(B.line(f"{v}, {g}", t, q, cut))
    p = next(r for r in rows if r["group"] == "ALL FOUR CRITERIA, all"); print("ALL FOUR CRITERIA:", "PASS" if min(p.get("z_net", 0), p.get("z_edge", 0)) >= 1.96 and min(p["first60"], p["last40"]) > 0 else "NOT PASSED", " (first60/last40 columns here mean 2009-2017 and 2018-2026)")
    print(pd.DataFrame(rows).drop(columns="net_all_at_3").round(3).to_string(index=False)); t = T[T["var"] == "ALL FOUR CRITERIA"]; print("\ntrades per year, all five markets:", t.groupby("year").size().to_dict()); print("London / New York:", t.groupby(t.hour < 6).net.agg(["size", "mean"]).round(2).to_dict())
