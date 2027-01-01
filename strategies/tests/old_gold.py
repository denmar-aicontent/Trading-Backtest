"""Fair test of the gold-long lead on gold from 2009 to 2017, never used before.
python3 old_gold.py DATA_DIR    (DATA_DIR holds the older XAUUSD_1m.pkl)
Fixed before the first run. Same rules and code as backtest.py, 0.8 pips cost, gold longs only.
  PASS     : net average above 0 and edge over random gold longs, both with z >= 1.96 (5% shared by two
             strategies, one-sided).
  SUPPORTED: net and edge above 0, but not by enough to pass.
  REJECTED : net average or edge at or below 0.
Shorts are printed for information and decide nothing.
VERSION 2, fixed before its first run: ALL GOLD (longs and shorts) is the confirmation row. It must have net and edge above 0
to support a version 2 result from backtest.py. This data was already seen with version 1, so it is no longer fully fresh."""
import sys
import numpy as np, pandas as pd, backtest as B

M = B.Market(sys.argv[1], "XAUUSD"); T, Q, c = B.trades(M, np.random.default_rng(11), 50); T = T.reset_index(drop=True); mid = pd.Timestamp("2013-01-01", tz="America/New_York")
print("signals / filled:", c, " first60/last40 columns here mean 2009-2012 and 2013-2017")
for k in ("Pivot 50 Reversal", "Session Retest Continuation"):
    rows = []
    for nm, sg in (("GOLD LONGS", 1), ("gold shorts", -1), ("ALL GOLD", 0)):
        t = T[(T.strategy == k) & ((T.sign == sg) | (sg == 0))]; rows.append(B.line(nm, t, Q[(Q.strategy == k) & Q.n.isin(t.index)], mid))
    p = rows[0]; v = "REJECTED" if min(p["net"], p["edge"]) <= 0 else "PASS" if min(p["z_net"], p["z_edge"]) >= 1.96 else "SUPPORTED, not passed"
    print(f"\n{k}: {v}"); print(pd.DataFrame(rows).round(3).to_string(index=False)); t = T[(T.strategy == k) & (T.sign == 1)]
    print(t.groupby("year").net.agg(["size", "sum"]).round(1).T.to_string())
