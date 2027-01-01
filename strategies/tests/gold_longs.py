"""Gold longs only, against random gold longs. Written AFTER the main result was seen: a lead, not proof.
python3 gold_longs.py DATA_DIR"""
import sys
import numpy as np, pandas as pd, backtest as B
M = B.Market(sys.argv[1], "XAUUSD"); T, Q, _ = B.trades(M, np.random.default_rng(11), 100); T = T.reset_index(drop=True)
lo, hi = T.time.min(), T.time.max(); cut = lo + B.SPLIT * (hi - lo); rows = []
for k, t in T[T.sign == 1].groupby("strategy"):
    q = Q[(Q.strategy == k) & Q.n.isin(t.index)]; rows.append(dict(strategy=k, **B.line("gold longs", t, q, cut)))
    print(k, t.groupby("year").net.agg(["size", "sum"]).round(1).T.to_string(), sep="\n")
print(pd.DataFrame(rows).round(3).to_string(index=False))
