"""Backtest of Demand Zone Pullback (strategies/pullback/demand-zone-pullback). Shorts are mirrored longs.
python3 demand_pullback.py DATA_DIR OLD_GOLD_DIR [--check]

USER'S RULES: 1-hour MSS up; 15-minute demand zone; its 50% in the discount half of the move; limit at that 50%
with no 1-minute entry; stop 3-5 pips below the zone. Target 1:3 is carried over from Pivot 50.
WHERE THE USER GAVE NO NUMBER, fixed before the first run:
  1-hour MSS : version 2 definition in backtest.py.
  Push       : a bullish 15-minute candle with a body of at least 1.5 x ATR(20) that closes above every high since the turn low.
  Zone       : the last bearish 15-minute candle before the push, after the turn low. If it is inside an earlier bearish candle
               of the previous 4, use that one (the user's own zone needs this).
  Discount   : 50% of the zone below the middle of the move, from the turn low to the highest high so far.
  Untouched  : price has not been back to the zone's 50% since the push closed.
  Order      : from the close of the MSS candle to the end of that session (the user's cancel rule from Pivot 50). Checked on each
               15-minute close; with several zones, the nearest to price. One trade per MSS. Void if the turn low breaks.
  Stop buffer 5 pips, stop at least 3 pips from entry, cost 0.8 pips, exits and random comparison as in backtest.py.
PASS: gold + EUR/USD 2018-2026 net and edge over random above 0, both z >= 1.96, net above 0 in the first 60% and last 40%,
  and net above 0 on gold 2009-2017, GBP/USD, USD/JPY, AUD/USD pooled.
VARIATIONS are printed for information and decide nothing."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B

BASE = dict(PUSH=1.5, BUF=5, LIFE="session", DISC=1, SWEPT=0, INSIDE=4)
VAR = {"as tested": {}, "push 1 x ATR": dict(PUSH=1.), "push 2 x ATR": dict(PUSH=2.), "stop buffer 3 pips": dict(BUF=3), "stop buffer 10 pips": dict(BUF=10), "order alive 1 day": dict(LIFE=1380),
       "order alive 5 days": dict(LIFE=7200), "no discount filter": dict(DISC=0), "with a liquidity sweep": dict(SWEPT=1), "inside candles not skipped": dict(INSIDE=0)}


def signals(M, sign, P):
    m = B.S(M.d, sign); H, q = B.S(M.tf["1h"][0], sign), B.S(M.tf["15min"][0], sign); He, Hs = M.tf["1h"][1:]; qe, qs = M.tf["15min"][1:]; sw = B.daylows(H)
    atr = pd.Series(q.h - q.l).rolling(20).mean().to_numpy(); out = []
    for j, L in B.shifts(H, B.K1H):
        s = He[j]
        if s >= m.n or P["SWEPT"] and B.level(H, sw, j, L) < 0: continue
        e = M.cancel(s) if P["LIFE"] == "session" else min(s + P["LIFE"], m.n); a = int(np.searchsorted(qs, Hs[L])); a += int(np.argmin(q.l[a:np.searchsorted(qs, He[L])])); low = q.l[a]; top = q.h[a]; zones = []; b = a + 1; done = False
        while b < q.n and not done and qs[b] < e:
            # minutes of bar b: the order was set on the close of bar b-1
            if qs[b] >= s:
                z = [x for x in zones if not P["DISC"] or x[0] < (low + top) / 2]
                x = np.flatnonzero(m.l[qs[b]:min(qe[b], e)] < low); dead = qs[b] + x[0] if len(x) else m.n
                if z:
                    mid, zl = max(z); stop = zl - P["BUF"] * M.pip; x = np.flatnonzero(m.l[qs[b]:min(qe[b], e)] <= mid)
                    if len(x):
                        f = qs[b] + x[0]; done = True
                        if mid - stop >= B.MINSTOP * M.pip: out.append(dict(sign=sign, place=qs[b], fill=f, px=min(mid, m.o[f]), lim=mid, stop=stop, top=top, mss=j, low=low))
                        break
                if dead < m.n: break
            zones = [x for x in zones if q.l[b] > x[0]]
            if q.c[b] - q.o[b] >= P["PUSH"] * atr[b] and q.c[b] > top:
                k = b - 1
                while k >= a and q.c[k] >= q.o[k]: k -= 1
                if k >= a:
                    for i in range(k - 1, max(a, k - P["INSIDE"]) - 1, -1):
                        if q.c[i] < q.o[i] and q.h[i] >= q.h[k] and q.l[i] <= q.l[k]: k = i
                    zones.append(((q.h[k] + q.l[k]) / 2, q.l[k]))
            top = max(top, q.h[b]); b += 1
    return m, out


def trades(M, P, rng, draws=20):
    sig, side = [], {}
    for g in (1, -1): side[g], v = signals(M, g, P); sig += v
    sig.sort(key=lambda r: r["fill"]); free = -1; rows, rnd = [], []
    for r in sig:
        t = r["fill"]
        if t <= free: continue
        m, risk = side[r["sign"]], r["px"] - r["stop"]; R, _, free, _ = B.walk(m, t, r["px"], r["stop"], 0); c = B.COST * M.pip / risk; n = len(rows)
        rows.append(dict(sym=M.sym, time=M.ny[t], day=M.day[t], year=M.year[t], sign=r["sign"], hour=M.hour[t], entry=r["sign"] * r["px"], stop=r["sign"] * r["stop"], pips=risk / M.pip, through=(r["lim"] - m.l[t]) / M.pip, exit=M.ny[free], all3=R, gross=R, cost=c, net=R - c, net3=R - c))
        a, z = np.searchsorted(M.ks, [M.key[t], M.key[t] + 1]); w = risk / M.atr[t]
        for g in M.order[rng.integers(a, z, draws)]:
            if M.atr[g] > 0 and w > 0: rk = w * M.atr[g]; p = m.o[g]; rnd.append((M.sym, n, M.day[g], r["sign"], B.walk(m, g, p, p - rk, 0, False)[0]))
    return pd.DataFrame(rows), pd.DataFrame(rnd, columns=["sym", "n", "day", "sign", "R"])


def one(a):
    D, sym, nm = a; M = B.Market(D, sym); T, Q = [], []
    for v, x in VAR.items():
        t, q = trades(M, {**BASE, **x}, np.random.default_rng(11), 20 if v == "as tested" else 5); t["var"] = q["var"] = v; t["mk"] = q["mk"] = nm; T.append(t); Q.append(q)
    return pd.concat(T), pd.concat(Q)


if __name__ == "__main__":
    D, O = sys.argv[1:3]
    if "--check" in sys.argv:
        M = B.Market(D, "XAUUSD"); m, v = signals(M, 1, BASE); r = [(str(M.ny[x["fill"]])[:16], round(x["lim"], 2), round(x["stop"], 2)) for x in v if str(M.ny[x["fill"]])[:10] == "2026-07-29"]; print(r)
        assert r == [("2026-07-29 16:21", 4043.71, 4036.58)] or r == [("2026-07-29 16:21", 4043.72, 4036.58)]; print("user's example found")
        import tempfile; td = tempfile.mkdtemp(); M.d.iloc[:len(M.d) // 3].to_pickle(f"{td}/XAUUSD_1m.pkl"); M2 = B.Market(td, "XAUUSD"); c = len(M2.utc) - 20000
        for g in (1, -1): k = lambda X: {(x["fill"], round(x["lim"], 4), round(x["stop"], 4)) for x in signals(X, g, BASE)[1] if x["fill"] < c}; assert k(M) == k(M2) and k(M); print("no look-ahead, side", g, len(k(M)))
        sys.exit()
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, [(D, "XAUUSD", "gold"), (D, "EURUSD", "eurusd"), (O, "XAUUSD", "old gold"), (D, "GBPUSD", "GBP+JPY+AUD"), (D, "USDJPY", "GBP+JPY+AUD"), (D, "AUDUSD", "GBP+JPY+AUD")]))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); pd.set_option("display.width", 220, "display.max_columns", 30); A, main = T[T["var"] == "as tested"], ["gold", "eurusd"]; q0 = Q[Q["var"] == "as tested"]
    lo, hi = A[A.mk.isin(main)].time.min(), A[A.mk.isin(main)].time.max(); cut = lo + B.SPLIT * (hi - lo); mid = pd.Timestamp("2013-01-01", tz="America/New_York"); rows = []
    for g, mk, sg in (("GOLD + EURUSD", main, 0), ("  longs", main, 1), ("  shorts", main, -1), ("gold", ["gold"], 0), ("gold longs", ["gold"], 1), ("gold shorts", ["gold"], -1), ("eurusd", ["eurusd"], 0), ("old gold", ["old gold"], 0), ("GBP+JPY+AUD", ["GBP+JPY+AUD"], 0), ("other data", ["old gold", "GBP+JPY+AUD"], 0), ("EVERYTHING", list(A.mk.unique()), 0)):
        f = lambda x: x[x.mk.isin(mk) & ((x.sign == sg) | (sg == 0))]; rows.append(B.line(g, f(A), f(q0), mid if "old gold" in mk and len(mk) == 1 else cut))
    t = A[A.mk.isin(main) & (A.through >= 1)]; rows.append(dict(group="main, fills 1+ pip through", trades=len(t), win=(t.all3 >= 2.99).mean(), gross=t.gross.mean(), net=t.net.mean()))
    p, z = rows[0], rows[9]; print("DEMAND ZONE PULLBACK:", "PASS" if min(p["z_net"], p["z_edge"]) >= 1.96 and min(p["first60"], p["last40"], z["net"]) > 0 else "NOT PASSED"); print(pd.DataFrame(rows).drop(columns="net_all_at_3").round(3).to_string(index=False))
    x = A[A.mk.isin(main)].sort_values("time").net; run = (x < 0).astype(int); print("longest losing run", int(run.groupby((run == 0).cumsum()).sum().max()), " worst drawdown in R", round((x.cumsum().cummax() - x.cumsum()).max(), 1), " total R", round(x.sum(), 1)); rows = []
    for v in VAR:
        t, k = T[T["var"] == v], Q[Q["var"] == v]; a, b = t[t.mk.isin(main)], t[~t.mk.isin(main)]; mu, se = B.cm(a.net, a.day); rows.append(dict(variation=v, trades=len(a), win=(a.all3 >= 2.99).mean(), net=mu, z=mu / se, edge=a.gross.mean() - k[k.mk.isin(main)].R.mean(), other_trades=len(b), other_net=b.net.mean()))
    print("\nVariations, gold + EUR/USD, then the other data"); print(pd.DataFrame(rows).round(3).to_string(index=False)); A.to_pickle(sys.argv[3] if len(sys.argv) > 3 else "/dev/null")
