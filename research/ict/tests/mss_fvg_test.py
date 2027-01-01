"""User's rules: fair value gap entry after a market structure shift, target 1:3.

Usage: python3 mss_fvg_test.py DATA_DIR SYMBOL      (python3 mss_fvg_test.py --selftest)

Stop A: 3, 4 or 5 pips below the gap (above it for shorts).
Stop B: low of the first candle of the move that creates the structure shift, meaning the
        unbroken run of same-colour candles that ends with the candle breaking structure.
Entry : limit at the 50% point of the gap. Structure shift, sweep, swing, waiting and
        holding rules are the ones fixed in ict_tests.py.
Pip   : EUR/USD 0.0001, gold 0.10. Bitcoin has no pip, so 0.01% of price is used.
Fixed before the first run.
"""
import sys
import numpy as np, pandas as pd
import ict_tests as T

T.MIN_STOP = 0.02                       # keep the user's stop even when it is very tight
RR = (3,)
PIP = {"EURUSD": lambda p: 1e-4, "XAUUSD": lambda p: 0.10, "BTCUSD": lambda p: abs(p) * 1e-4}
FRAMES = {"5min": "1min", "15min": "1min", "1h": "5min", "4h": "15min"}  # chart: bars deciding fills


def mss_gaps(b):
    """(signal bar, gap bottom, gap top, low of first candle of the move)"""
    gaps = {i: (lo, hi) for i, lo, hi in T.fvg_list(b)}; out = []
    for t, _ in T.mss_list(b):
        if t + 1 >= b.n: continue
        a = t
        while a > 0 and b.c[a - 1] > b.o[a - 1]: a -= 1
        k = t + 1 if t + 1 in gaps else t if t in gaps else None   # gap made by the breaking candle, else the one before
        if k is not None: out.append((t + 1, *gaps[k], b.l[a]))
    return out


def signals(b, kind, pip):
    rows = []
    for d, m in ((1, b), (-1, b.flip())):
        if kind == "any": src = [(i, lo, hi, np.nan) for i, lo, hi in T.fvg_list(m)]
        else: src = mss_gaps(m)
        for i, lo, hi, first in src:
            st = first if kind == "candle" else lo - (4 if kind == "any" else kind) * pip(lo)
            if i > T.ATR_N + 1: rows.append((i, d, d * (lo + hi) / 2, d * st))
    rows.sort(); a = np.array(rows, float).reshape(-1, 4)
    return a[:, 0].astype(int), a[:, 1].astype(int), a[:, 2], a[:, 3]


def sim(b, f, tf, ff, i, d, lim, stop):
    r = int(pd.Timedelta(tf) / pd.Timedelta(ff)); first = f.df.index.searchsorted(b.df.index + pd.Timedelta(tf))
    P, K = [], []
    for a in range(0, len(i), 2000):
        k = slice(a, a + 2000); p, q = T._simulate(b, f, first, T.WAIT * r, T.HOLD * r, i[k], d[k], lim[k], stop[k], RR)
        P.append(p[:, 0]); K.append(q)
    return np.concatenate(P), np.concatenate(K)


def bars(m1, rule):
    if rule == "1min": return T.Bars(m1)
    return T.Bars(m1.resample(rule).agg(dict(open="first", high="max", low="min", close="last")).dropna())


def main(D, sym):
    m1 = pd.read_pickle(f"{D}/{sym}_1m.pkl"); cut = m1.index[0] + T.SPLIT * (m1.index[-1] - m1.index[0]); res = []
    for tf, ff in FRAMES.items():
        b, f = bars(m1, tf), bars(m1, ff); late = np.asarray(b.df.index >= cut); bias = T.daily_bias(b); rng = np.random.default_rng(7)
        for lab, kind in (("MSS+FVG, 3 pips", 3), ("MSS+FVG, 4 pips", 4), ("MSS+FVG, 5 pips", 5), ("MSS+FVG, first candle", "candle"), ("Any FVG, 4 pips", "any")):
            i, d, L, st = signals(b, kind, PIP[sym]); P, rk = sim(b, f, tf, ff, i, d, L, st)
            c = T.control(b, i, d, L, st, rng); Q, _ = sim(b, f, tf, ff, *c); ok, oq = ~np.isnan(P), ~np.isnan(Q)
            cost = T.COST_BP[sym] / 1e4 * b.c[i] / rk; net = P - cost
            g, s1 = T.cmean(P[ok], b.dayid[i[ok]]); q, s2 = T.cmean(Q[oq], b.dayid[c[0][oq]]); lc = late[c[0]]
            flt = ok & np.isin(b.hour[i], T.KZ) & (bias[i] == d)
            r = dict(chart=tf, setup=lab, trades=int(ok.sum()), hit3R=(P[ok] == 3).mean(), rand_hit=(Q[oq] == 3).mean(), gross=g, rand=q, edge=g - q,
                     z=(g - q) / np.hypot(s1, s2), cost=np.median(cost[ok]), net=net[ok].mean(), net_look=net[ok & ~late[i]].mean(), net_final=net[ok & late[i]].mean(),
                     edge_look=P[ok & ~late[i]].mean() - Q[oq & ~lc].mean(), edge_final=P[ok & late[i]].mean() - Q[oq & lc].mean(),
                     kz_bias_n=int(flt.sum()), kz_bias_net=net[flt].mean() if flt.any() else np.nan)
            r["PASS"] = "PASS" if r["z"] >= T.Z_PASS and min(r["net_look"], r["net_final"], r["edge_look"], r["edge_final"]) > 0 else "-"
            res.append(r)
    pd.set_option("display.width", 260, "display.max_columns", 40)
    print(f"{sym}, {m1.index[0].date()} to {m1.index[-1].date()}, target 3:1, R per trade; cost = median cost in R")
    print(pd.DataFrame(res).round(3).to_string(index=False))


def selftest():
    flat = [(100, 100.5, 99.5, 100)] * 30
    ix = lambda n: pd.date_range("2024-01-10", periods=n, freq="15min", tz="UTC")
    rows = flat + [(100, 100.6, 98, 100)] + flat + [(100, 100.1, 97, 97.5), (97.5, 98.5, 97.4, 98.4), (98.4, 101.5, 98.3, 101.4), (101.4, 102, 100, 101.8)] + [(101.8, 102, 101.5, 101.8)] * 60
    b = T.Bars(pd.DataFrame(rows, index=ix(len(rows)), columns=["open", "high", "low", "close"], dtype=float))
    # run starts at the 97.5>98.4 candle (low 97.4); gap is 98.5 to 100
    got = mss_gaps(b); assert (64, 98.5, 100.0, 97.4) in got, got
    i, d, L, st = signals(b, 4, lambda p: 0.1); k = np.flatnonzero((i == 64) & (d == 1))[0]
    assert np.isclose(L[k], 99.25) and np.isclose(st[k], 98.1); print("selftest ok")


if __name__ == "__main__":
    selftest() if sys.argv[1] == "--selftest" else main(*sys.argv[1:3])
