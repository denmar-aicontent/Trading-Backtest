"""Search reversal, continuation and pullback setups, with candlesticks as a confluence.

Usage: python3 pattern_search.py DATA_DIR      (python3 pattern_search.py --selftest)
DATA_DIR comes from ../../ict/tests/prepare_data.py.

A combination = location x candlestick x filter x chart, traded on EUR/USD, gold, Bitcoin
and all three pooled. Long and short are mirror images and counted together.
Entry : next candle's open. Stop: 0.1 ATR beyond the extreme of the last 3 candles.
Target: 2:1 (1:1 and 3:1 are shown for finalists). Closed after 96 candles at the latest.
Repeat signals within 10 candles in the same direction are skipped.
Compared with every other candle in the same hour and year, same direction, same stop rule.

  Stage 1 SEARCH  first 50% of time: z >= 2.5, net profit, 60+ trades
  Stage 2 CHECK   next 25%: net profit and z >= 1.64
  Stage 3 CONFIRM last 25%: net profit and z >= 1.64
  PROVEN also needs stages 2+3 together to beat a limit raised for the number of finalists.
Everything here was fixed before the first run on real prices.
"""
import sys, pathlib
from statistics import NormalDist
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "ict" / "tests"))
import ict_tests as T

FRAMES = {"15min": "5min", "1h": "5min", "4h": "15min"}   # chart: bars that decide fills
RR, MAIN, COOL = (1, 2, 3), 1, 10
SYMS = ("EURUSD", "XAUUSD", "BTCUSD")


def roll(x, n, f): return getattr(pd.Series(x).rolling(n), f)().to_numpy()
def ema(x, n): return pd.Series(x).ewm(span=n, adjust=False, min_periods=n).mean().to_numpy()
def prev(x, k=1): return np.r_[np.full(k, np.nan), x[:-k]]
def recent(m, n=3): return roll(m.astype(float), n, "max") > 0


def candles(b):
    o, h, l, c, a = b.o, b.h, b.l, b.c, b.atr
    rng, body = h - l, c - o; o1, c1, l1, h1 = prev(o), prev(c), prev(l), prev(h); g = c > o
    low_wick = np.minimum(o, c) - l
    b2 = prev(o, 2) - prev(c, 2)
    return {
        "any candle": np.ones(b.n, bool),
        "engulfing": g & (c1 < o1) & (c >= o1) & (o <= c1) & (body > o1 - c1) & (body >= .5 * a),
        "pin bar": (low_wick >= 2 * np.abs(body)) & (low_wick >= .6 * rng) & (rng >= .7 * a),
        "morning star": g & (b2 >= .5 * a) & (np.abs(c1 - o1) <= .3 * b2) & (c > (prev(o, 2) + prev(c, 2)) / 2),
        "inside-bar break": (h1 <= prev(h, 2)) & (l1 >= prev(l, 2)) & (c > prev(h, 2)),
        "strong candle": (body >= .7 * rng) & (rng >= 1.2 * a),
        "tweezer": g & (c1 < o1) & (np.abs(l - l1) <= .1 * a) & (rng >= .5 * a),
    }


def locations(b):
    o, h, l, c, a, n = b.o, b.h, b.l, b.c, b.atr, b.n; out = {}
    e20, e50, e200 = ema(c, 20), ema(c, 50), ema(c, 200); up = (e50 > e200) & (c > e200)
    d = np.diff(c, prepend=c[0]); w = dict(alpha=1 / 14, adjust=False, min_periods=14)
    gain, loss = pd.Series(np.maximum(d, 0)).ewm(**w).mean().to_numpy(), pd.Series(np.maximum(-d, 0)).ewm(**w).mean().to_numpy()
    with np.errstate(divide="ignore", invalid="ignore"): rsi = 100 * gain / (gain + loss)
    K = 5; lows, highs = T.swings(l, K, False), T.swings(h, K, True); sl, sh = T.last_known(lows, K, n), T.last_known(highs, K, n)
    # --- reversal
    m = np.zeros(n, bool)
    for s, lev in T.sweeps(b):
        k = np.flatnonzero(c[s:s + 5] > lev)
        if len(k): m[s + k[0]] = True
    out["R: sweep of old low"] = recent(m)
    out["R: RSI below 30"] = recent(rsi < 30)
    out["R: below lower Bollinger"] = recent(l < roll(c, 20, "mean") - 2 * roll(c, 20, "std"))
    old = T.last_known(T.swings(l, T.SWING, False), T.SWING, n); lev = np.where(old >= 0, l[old], np.nan); age = np.arange(n) - old
    near = (np.abs(l - lev) <= .3 * a) & (age >= 15) & (age <= 200) & (c > lev)
    out["R: old low holds"] = recent(near)
    p1 = np.full(n, -1); pos = np.searchsorted(lows, sl); ok = (sl >= 0) & (pos > 0); p1[ok] = lows[pos[ok] - 1]
    ok = (p1 >= 0) & (np.arange(n) - sl <= 15)
    out["R: RSI divergence"] = ok & (l[sl] < l[p1]) & (rsi[sl] > rsi[p1] + 3)
    dbl, hs = np.zeros(n, bool), np.zeros(n, bool)
    for j in range(1, len(lows)):
        q, p = lows[j], lows[j - 1]; A = a[q]
        if 8 <= q - p <= 60 and abs(l[p] - l[q]) <= .5 * A:
            neck = h[p:q + 1].max()
            if neck - max(l[p], l[q]) >= 1.5 * A: _break(b, dbl, neck, min(l[p], l[q]), q + K, 40)
        if j > 1:
            r = lows[j - 2]
            if q - r <= 120 and l[p] < min(l[r], l[q]) - .5 * A and abs(l[r] - l[q]) <= A:
                _break(b, hs, max(h[r:p + 1].max(), h[p:q + 1].max()), l[p], q + K, 40)
    out["R: double bottom break"], out["R: inverse H&S break"] = dbl, hs
    # --- continuation
    hi20 = prev(roll(h, 20, "max")); out["C: 20-candle breakout"] = up & (c > hi20) & ~(prev(c) > prev(hi20))
    flag = np.zeros(n, bool)
    for p in highs:
        if p < 12 or p + K >= n or not up[p]: continue
        lo = l[p - 10:p + 1].min(); leg = h[p] - lo
        if leg >= 3 * a[p]: _break(b, flag, h[p], h[p] - .5 * leg, p + K, 15)
    out["C: bull flag break"] = flag
    width = roll(h, 10, "max") - roll(l, 10, "min"); tight = prev(width <= 2.5 * a) == 1
    out["C: squeeze break"] = up & tight & (c > prev(roll(h, 10, "max")))
    # --- pullback
    out["P: to EMA 20"] = up & recent((l <= e20) & (prev(l) > prev(e20))) & (c > e20)
    out["P: to EMA 50"] = up & recent((l <= e50) & (prev(l) > prev(e50))) & (c > e50)
    k = (sh > 0) & (sl >= 0); q = np.where(k & (sl < sh), sl, p1); leg = h[sh] - l[q]; ret = (h[sh] - roll(l, 3, "min")) / leg
    out["P: 50-79% retracement"] = up & k & (q >= 0) & (q < sh) & (leg >= 3 * a) & (ret >= .5) & (ret <= .79)
    rt = np.zeros(n, bool)
    for p in T.swings(h, T.SWING, True):
        s = p + T.SWING + 1; x = np.flatnonzero(c[s:s + 100] > h[p])
        if not len(x): continue
        s += x[0] + 3; y = np.flatnonzero(l[s:s + 40] <= h[p] + .2 * a[min(s, n - 1)])
        if len(y) and c[s + y[0]] > h[p] - .3 * a[s + y[0]]: rt[s + y[0]] = True
    out["P: retest of broken high"] = up & recent(rt)
    f = np.zeros(n, bool)
    for i, lo, hi in T.fvg_list(b):
        y = np.flatnonzero(l[i + 1:i + 49] <= hi)
        if len(y) and c[i + 1 + y[0]] > lo: f[i + 1 + y[0]] = True
    out["P: into fair value gap"] = up & recent(f)
    return out


def _break(b, m, level, invalid, start, within):
    """First close above level, unless price falls through invalid first."""
    c = b.c[start:start + within]; x = np.flatnonzero(c > level)
    if len(x) and not (b.l[start:start + x[0]] < invalid).any(): m[start + x[0]] = True


def outcomes(b, f, tf, ff, d):
    """Result of entering at every candle, and the risk."""
    m = b if d == 1 else b.flip(); i = np.arange(b.n); st = roll(m.l, 3, "min") - T.BUF * b.atr
    r = int(pd.Timedelta(tf) / pd.Timedelta(ff)); first = f.df.index.searchsorted(b.df.index + pd.Timedelta(tf))
    P, K = np.full((b.n, 3), np.nan), np.full(b.n, np.nan); nan = np.full(b.n, np.nan); D = np.full(b.n, d)
    for a in range(30, b.n, 3000):
        k = slice(a, a + 3000); P[k], K[k] = T._simulate(b, f, first, 1, T.HOLD * r, i[k], D[k], nan[k], d * st[k], RR)
    return P, K


def cooled(k):
    keep, last = [], -10 ** 9
    for x in k:
        if x - last >= COOL: keep.append(x); last = x
    return np.array(keep, int)


def collect(D, sym):
    m1 = pd.read_pickle(f"{D}/{sym}_1m.pkl"); span = m1.index[-1] - m1.index[0]; cuts = [m1.index[0] + x * span for x in (.5, .75)]; rows = []
    rs = lambda u: T.Bars(m1.resample(u).agg(dict(open="first", high="max", low="min", close="last")).dropna())
    for tf, ff in FRAMES.items():
        b, f = rs(tf), rs(ff); stage = np.searchsorted(np.array([c.value for c in cuts]), b.df.index.as_unit("ns").asi8, "right")
        week = (b.df.index.as_unit("ns").asi8 // (7 * 86400 * 10 ** 9)); bias = T.daily_bias(b); busy = (b.hour >= 7) & (b.hour < 12)
        for d in (1, -1):
            m = b if d == 1 else b.flip(); P, risk = outcomes(b, f, tf, ff, d); cost = T.COST_BP[sym] / 1e4 * b.c / risk
            base = pd.DataFrame(P).groupby([b.year, b.hour, stage]).transform("mean").to_numpy()
            C, L = candles(m), locations(m); flt = {"none": np.ones(b.n, bool), "daily trend": bias == d}
            if tf != "4h": flt["7am-12pm NY"] = busy
            for ln, lm in L.items():
                for cn, cm in C.items():
                    for fn, fm in flt.items():
                        k = cooled(np.flatnonzero(lm & cm & fm & ~np.isnan(P[:, 0])))
                        if len(k): rows.append(((tf, ln, cn, fn), P[k], base[k], cost[k], stage[k], week[k]))
    out = {}
    for key, *v in rows: out.setdefault(key, []).append(v)
    return {k: [np.concatenate(x) for x in zip(*v)] for k, v in out.items()}


def stat(v, s, t=MAIN):
    P, B, c, st, w = v; k = np.isin(st, s)
    if k.sum() < 10: return dict(n=int(k.sum()), win=np.nan, edge=np.nan, z=-9., net=-9.)
    e, se = T.cmean((P - B)[k, t], w[k]); return dict(n=int(k.sum()), win=(P[k, t] > 0).mean(), edge=e, z=e / se, net=(P[k, t] - c[k]).mean())


def main(D):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: data = dict(zip(SYMS, ex.map(collect, [D] * 3, SYMS)))
    keys = sorted(set().union(*data.values())); data["ALL"] = {k: [np.concatenate(x) for x in zip(*(data[s][k] for s in SYMS if k in data[s]))] for k in keys}
    rows, tested = [], 0
    for sc in ("ALL",) + SYMS:
        for k, v in data[sc].items():
            s1 = stat(v, [0]); tested += s1["n"] >= 60
            rows.append(dict(scope=sc, chart=k[0], location=k[1], candle=k[2], filter=k[3], v=v, **{f"{a}1": x for a, x in s1.items()}))
    R = pd.DataFrame(rows); F = R[(R.n1 >= 60) & (R.z1 >= 2.5) & (R.net1 > 0)].copy(); lim = NormalDist().inv_cdf(1 - .05 / max(len(F), 1))
    for tag, s in (("2", [1]), ("3", [2]), ("23", [1, 2])):
        x = pd.DataFrame([stat(v, s) for v in F.v], index=F.index); F[[f"{c}{tag}" for c in x]] = x
    F["check"] = (F.net2 > 0) & (F.z2 >= 1.64); F["confirm"] = F.check & (F.net3 > 0) & (F.z3 >= 1.64); F["PROVEN"] = F.confirm & (F.z23 >= lim)
    for t, n in ((0, "1:1"), (2, "3:1")): F[f"net23_{n}"] = [stat(v, [1, 2], t)["net"] for v in F.v]
    pd.set_option("display.width", 300, "display.max_columns", 60, "display.max_rows", 500)
    print(f"{len(keys)} combinations x 4 scopes; {tested} had 60+ trades in the search half.\nSearch half: {len(F)} finalists. Expected by luck alone (z >= 2.5, ignoring cost): about {tested * (1 - NormalDist().cdf(2.5)):.0f}")
    print(f"Passed check: {F.check.sum()}   passed confirm: {F.confirm.sum()}   PROVEN (z23 >= {lim:.2f}): {F.PROVEN.sum()}")
    print("\nFINALISTS. 1 = search, 2 = check, 3 = confirm, 23 = the unseen half. R per trade, 2:1 target")
    print(F.drop(columns=["v", "win2", "win3", "edge2", "edge3"]).sort_values("z23", ascending=False).round(3).to_string(index=False))
    print("\nUNSEEN-HALF CHECK OF THE SEARCH ITSELF: average net R of finalists, search half vs unseen half:", round(F.net1.mean(), 3), round(F.net23.replace(-9, np.nan).mean(), 3))
    U = R[(R.scope == "ALL") & (R.n1 >= 60)].copy(); x = pd.DataFrame([stat(v, [0, 1, 2]) for v in U.v], index=U.index); U[["n", "win", "edge", "z", "net"]] = x
    print("\nALL DATA, pooled, location alone"); print(U[(U.candle == "any candle") & (U["filter"] == "none")][["chart", "location", "n", "win", "edge", "z", "net"]].round(3).to_string(index=False))
    print("\nALL DATA, pooled: average edge that each candlestick ADDS to the same location (no filter)")
    b0 = U[(U.candle == "any candle") & (U["filter"] == "none")].set_index(["chart", "location"]).edge
    Y = U[(U.candle != "any candle") & (U["filter"] == "none")].copy(); Y["adds"] = Y.edge.to_numpy() - b0.reindex(pd.MultiIndex.from_frame(Y[["chart", "location"]])).to_numpy()
    print(Y.pivot_table(index="candle", columns="chart", values="adds").round(3).to_string())
    print("\nPer market, all data, net R by location alone")
    q = [dict(scope=s, chart=k[0], location=k[1], net=stat(v, [0, 1, 2])["net"]) for s in SYMS for k, v in data[s].items() if k[2:] == ("any candle", "none")]
    print(pd.DataFrame(q).pivot_table(index="location", columns=["scope", "chart"], values="net").round(2).to_string())


def selftest():
    rng = np.random.default_rng(5); c = 100 + np.cumsum(rng.standard_t(4, 9000)) * .05; o = np.r_[100, c[:-1]] + rng.normal(0, .01, 9000)
    X = np.c_[o, np.maximum(o, c) + rng.random(9000) * .06, np.minimum(o, c) - rng.random(9000) * .06, c]
    mk = lambda x: T.Bars(pd.DataFrame(x, index=pd.date_range("2022-01-03", periods=len(x), freq="15min", tz="UTC"), columns=["open", "high", "low", "close"]))
    A, B = mk(X), mk(X[:6000])
    for fn in (locations, candles):
        p, q = fn(A), fn(B)
        for k in p:
            assert (p[k][:5990] == q[k][:5990]).all(), ("look-ahead", k); print(f"  {k:28s} {int(p[k].sum())} signals on random data")
    f = [(10, 10.5, 9.5, 10)] * 30
    t = lambda last: candles(mk(np.array(f + last, float)))
    assert t([(10, 10.1, 9.2, 9.3), (9.2, 10.6, 9.1, 10.5)])["engulfing"][-1] and t([(10, 10.1, 8.9, 10.05)])["pin bar"][-1]
    assert t([(10, 10.1, 8.9, 9), (9, 9.1, 8.8, 9.05), (9.05, 9.9, 9, 9.8)])["morning star"][-1]
    assert t([(10, 10.6, 9.4, 10), (10, 10.3, 9.7, 10), (10, 11, 9.9, 10.8)])["inside-bar break"][-1]; print("selftest ok")


if __name__ == "__main__": selftest() if sys.argv[1] == "--selftest" else main(sys.argv[1])
