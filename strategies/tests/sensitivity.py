"""Do the numbers Claude had to choose change the verdict? Written AFTER the main result was seen, so a
good line here is a lead to test on new data, never proof.   python3 sensitivity.py DATA_DIR"""
import sys
import numpy as np, pandas as pd, backtest as B

BASE = dict(K1H=2, K15=2, K1M=3, BUF=5, SWEEP=0, MINSTOP=3, ALIVE=7200, STRICT=1, SCRATCH=1, GONE=0, LIQ=1)
VAR = {"as tested": {}, "version 1 rules": dict(STRICT=0, SCRATCH=0, LIQ=0), "version 2 rules (no sweep needed)": dict(LIQ=0), "without the scratch rule": dict(SCRATCH=0), "cancel if 1:3 is reached first": dict(GONE=1), "1h swing 3 candles": dict(K1H=3), "1h swing 5 candles": dict(K1H=5), "15m swing 3 candles": dict(K15=3), "15m swing 1 candle": dict(K15=1), "1m swing 2 candles": dict(K1M=2),
       "1m swing 5 candles": dict(K1M=5), "stop buffer 3 pips": dict(BUF=3), "stop buffer 10 pips": dict(BUF=10), "turn must sweep a 48h low/high": dict(SWEEP=48), "setup alive 1 day": dict(ALIVE=1440)}

if __name__ == "__main__":
    M = {s: B.Market(sys.argv[1], s) for s in B.MAIN}; rows = []
    for name, v in VAR.items():
        for k, x in {**BASE, **v}.items(): setattr(B, k, x)
        T = pd.concat([B.trades(m, np.random.default_rng(1), 1)[0] for m in M.values()], ignore_index=True)
        for st, t in T.groupby("strategy"):
            mu, se = B.cm(t.net, t.day); g = t.groupby("sym").net.mean()
            rows.append(dict(strategy=st, change=name, trades=len(t), win=(t.all3 >= 2.99).mean(), gross=t.gross.mean(), net=mu, z=mu / se, gold=g["XAUUSD"], eurusd=g["EURUSD"]))
    print(pd.DataFrame(rows).sort_values(["strategy"], kind="stable").round(3).to_string(index=False))
