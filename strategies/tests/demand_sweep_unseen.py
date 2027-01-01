"""Demand Zone Pullback with a required liquidity sweep, on currency data from before 2018 that was never used here.
python3 demand_sweep_unseen.py DATA_DIR      EUR/USD, GBP/USD, USD/JPY, AUD/USD 2009-2017, prepared with prepare_data.py

Fixed before the data was downloaded. Rules are demand_pullback.py with SWEPT=1 and nothing else changed. Run once.
  PASS      : pooled net average and edge over random both above 0 with z >= 1.96.
  SUPPORTED : both above 0, but not by enough to pass.
  REJECTED  : net average or edge at or below 0.
The version without a sweep is printed for comparison and decides nothing."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B, demand_pullback as P
PAIRS = ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD")


def one(a):
    M = B.Market(*a); o = []
    for s in (1, 0):
        t, q = P.trades(M, {**P.BASE, "SWEPT": s}, np.random.default_rng(11), 50); t["swept"] = q["swept"] = s; o.append((t, q))
    return [pd.concat([x[i] for x in o]) for i in (0, 1)]


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, [(sys.argv[1], s) for s in PAIRS]))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); pd.set_option("display.width", 220, "display.max_columns", 30); cut = pd.Timestamp("2013-07-01", tz="America/New_York")
    print(f"{T.time.min().date()} to {T.time.max().date()}. first60/last40 columns here mean before and after July 2013")
    for s, nm in ((1, "WITH A SWEEP"), (0, "no sweep needed")):
        t, q = T[T.swept == s], Q[Q.swept == s]; rows = [B.line("ALL FOUR", t, q, cut)] + [B.line(g, t[t.sign == x], q[q.sign == x], cut) for g, x in (("longs", 1), ("shorts", -1))] + [B.line(p, t[t.sym == p], q[q.sym == p], cut) for p in PAIRS]
        p = rows[0]; v = "REJECTED" if min(p["net"], p["edge"]) <= 0 else "PASS" if min(p["z_net"], p["z_edge"]) >= 1.96 else "SUPPORTED, not passed"
        print(f"\n{nm}" + (f": {v}" if s else " (information)")); print(pd.DataFrame(rows).drop(columns="net_all_at_3").round(3).to_string(index=False)); u = t[t.through >= 1]; print("fills 1+ pip through:", len(u), "net", round(u.net.mean(), 3))
