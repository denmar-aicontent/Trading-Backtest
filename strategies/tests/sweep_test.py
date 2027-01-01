"""Does a liquidity sweep before the 1-hour MSS improve the two strategies?
python3 sweep_test.py DATA_DIR OLD_GOLD_DIR [--check]        Same rules and code as backtest.py (version 2).

USER'S IDEA: price takes an old low where liquidity has built up, then tends to go the other way, hence the MSS up.
Fixed before the first run (the user gave no numbers; shorts are mirrored):
  Old low    : lower than the 23 one-hour candles on each side (one trading day), at most 460 candles old (20 days).
  Swept      : first broken within the 23 candles up to the lowest point of the turn.
  Taken back : the 1-hour MSS candle closes above that low.
PASS for Pivot 50 with a sweep, gold + EUR/USD 2018-2026: net above 0 and edge over random above 0, both z >= 1.96,
  net above 0 in the first 60% and last 40%, and net above 0 on the markets and years that did not build the idea
  (gold 2009-2017, GBP/USD, USD/JPY, AUD/USD pooled). Session Retest is shown for information.
Second question: after an MSS, does price go further when there was a sweep? Move over the next 23 candles, in
  20-candle ATRs, in the direction of the MSS."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B

DAY, OLD = 23, 460; MODE = ["all"]; _shifts = B.shifts


def level(H, sw, j, L):
    """Index of a swept old low for the MSS at bar j with turn low at bar L, or -1."""
    for i in sw[(sw >= L - OLD) & (sw + DAY < L)][::-1]:
        x = np.flatnonzero(H.l[i + 1:L + 1] < H.l[i])
        if len(x) and i + 1 + x[0] > L - DAY and H.c[j] > H.l[i]: return i
    return -1


def shifts(H, k):
    v = _shifts(H, k)
    if MODE[0] == "all": return v
    a = B.swings(-H.l, DAY); sw = np.unique(a[a >= 0]); return [(j, L) for j, L in v if (level(H, sw, j, L) >= 0) == (MODE[0] == "sweep")]


B.shifts = shifts


def one(a):
    D, sym, nm = a; M = B.Market(D, sym); T, Q, F = [], [], []
    for md in ("all", "sweep", "no sweep"):
        MODE[0] = md; t, q, _ = B.trades(M, np.random.default_rng(11), 20); t["mode"] = q["mode"] = md; t["mk"] = q["mk"] = nm; T.append(t); Q.append(q)
        if md != "all":
            d = M.tf["1h"][0]
            for g in (1, -1):
                H = B.S(d, g); pc = np.r_[np.nan, H.c[:-1]]; atr = pd.Series(np.fmax(H.h - H.l, np.fmax(abs(H.h - pc), abs(H.l - pc)))).rolling(20).mean().to_numpy()
                F += [(md, nm, g, d.index[j].date(), (H.c[j + DAY] - H.c[j]) / atr[j]) for j, L in shifts(H, B.K1H) if j + DAY < H.n and atr[j] > 0]
    return pd.concat(T), pd.concat(Q), pd.DataFrame(F, columns=["mode", "mk", "sign", "day", "move"])


if __name__ == "__main__":
    D, O = sys.argv[1:3]
    if "--check" in sys.argv:
        M = B.Market(D, "XAUUSD"); d = M.tf["1h"][0]; H = B.S(d, 1); n = d.index.tz_convert("America/New_York").strftime("%Y-%m-%d %H"); a = B.swings(-H.l, DAY); sw = np.unique(a[a >= 0])
        r = [(n[j], n[L], n[level(H, sw, j, L)], round(H.l[level(H, sw, j, L)], 2)) for j, L in _shifts(H, B.K1H) if n[j] == "2026-06-30 02"]; print(r); assert r[0][2] == "2026-06-24 14"
        MODE[0] = "sweep"; _, p, q = B.signals(M, 1); f = lambda v, e, x: any(abs(r["lim"] - e) < .02 and abs(r["stop"] - x) < .02 for r in v if str(M.ny[r["place"]])[:10] == "2026-07-01")
        assert f(p, 3969.15, 3959.40) and f(q, 4023.0, 4012.04); print("both user trades kept by the sweep filter")
        import tempfile; td = tempfile.mkdtemp(); M.d.iloc[:len(M.d) // 3].to_pickle(f"{td}/XAUUSD_1m.pkl"); M2 = B.Market(td, "XAUUSD"); c = len(M2.utc) - 20000
        for g in (1, -1):
            for x, y in zip(B.signals(M, g)[1:], B.signals(M2, g)[1:]): k = lambda v: {(r["place"], round(r["lim"], 4)) for r in v if r["place"] < c}; assert k(x) == k(y) and k(x)
        print("no look-ahead"); sys.exit()
    with ProcessPoolExecutor(3) as ex: R = list(ex.map(one, [(D, "XAUUSD", "gold"), (D, "EURUSD", "eurusd"), (O, "XAUUSD", "old gold"), (D, "GBPUSD", "others"), (D, "USDJPY", "others"), (D, "AUDUSD", "others")]))
    T, Q, F = (pd.concat([r[i] for r in R], ignore_index=True) for i in range(3)); pd.set_option("display.width", 220, "display.max_columns", 30); m = T.mk.isin(["gold", "eurusd"]); lo, hi = T[m].time.min(), T[m].time.max(); cut = lo + B.SPLIT * (hi - lo)
    for k in T.strategy.unique():
        rows = []
        for g, mk in (("GOLD + EURUSD", ["gold", "eurusd"]), ("gold", ["gold"]), ("eurusd", ["eurusd"]), ("old gold", ["old gold"]), ("GBP+JPY+AUD", ["others"]), ("not used for idea", ["old gold", "others"])):
            for md in ("sweep", "no sweep"):
                f = lambda x: x[(x.strategy == k) & (x["mode"] == md) & x.mk.isin(mk)]; t = f(T); r = B.line(f"{g}, {md}", t, f(Q), cut if "old" not in g and "not" not in g else pd.Timestamp("2013-01-01", tz="America/New_York")); rows.append(r)
        p, z = rows[0], rows[10]; ok = min(p["z_net"], p["z_edge"]) >= 1.96 and min(p["first60"], p["last40"], z["net"]) > 0
        print(f"\n{k}" + (f": {'PASS' if ok else 'NOT PASSED'}" if k[0] == "P" else " (information)")); print(pd.DataFrame(rows).drop(columns=["net_all_at_3"]).round(3).to_string(index=False))
    print("\nMove in the 23 candles after the 1-hour MSS, in ATRs, in its direction")
    for g, mk in (("gold + eurusd", ["gold", "eurusd"]), ("all", list(F.mk.unique()))):
        for md in ("sweep", "no sweep"): x = F[F.mk.isin(mk) & (F["mode"] == md)]; mu, se = B.cm(x.move, x.day); print(f"  {g:14s} {md:9s} n={len(x):5d} mean {mu:+.3f} (z {mu / se:+.2f}), went its way {(x.move > 0).mean():.1%}")
