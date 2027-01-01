"""Fair test of the two "to watch" setups on five markets the search never used.

Usage: PIPS=0.8 python3 unseen_markets.py DATA_DIR
Fixed before the first run:
  Setups : exactly the two in the README, same rules, 2:1 target.
  Costs  : user's 0.8 pips round trip on GBP/USD, USD/JPY, AUD/USD. Silver and Ethereum
           are assumed at 10 basis points because 0.8 pips does not describe them.
  PASS   : all five pooled, edge over ordinary entries z >= 1.96 (5% shared by two
           one-sided tests) AND net profit after costs AND net profit in 3+ of 5 markets.
"""
import sys
import numpy as np, pandas as pd
import pattern_search as p

NEW = ("GBPUSD", "USDJPY", "AUDUSD", "XAGUSD", "ETHUSD")
LEADS = {"Trend pullback + engulfing, 1h": ("1h", "P: to EMA 20", "engulfing", "7am-12pm NY"),
         "Double bottom / top, 4h": ("4h", "R: double bottom break", "any candle", "none")}
S = [0, 1, 2]


if __name__ == "__main__":
    D = sys.argv[1]; data = {s: p.collect(D, s) for s in NEW}; print("PIPS =", p.T.PIPS)
    for name, k in LEADS.items():
        al = [np.concatenate(x) for x in zip(*(data[s][k] for s in NEW))]; rows = []
        for s, v in [("ALL FIVE", al)] + [(s, data[s][k]) for s in NEW]:
            r = p.stat(v, S); rows.append(dict(market=s, **r, net_1to1=p.stat(v, S, 0)["net"], net_3to1=p.stat(v, S, 2)["net"],
                                               **{f"net_{t}": p.stat(v, [i])["net"] for i, t in enumerate(("first_half", "next_quarter", "last_quarter"))}))
        t = pd.DataFrame(rows); a = t.iloc[0]
        ok = a.z >= 1.96 and a.net > 0 and (t.net[1:] > 0).sum() >= 3
        print(f"\n{name}: {'PASS' if ok else 'NOT PASSED'}"); print(t.round(3).to_string(index=False))
