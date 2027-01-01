"""Backtest of BOS FVG Continuation (strategies/continuation/bos-fvg-continuation). Shorts are mirrored longs.
python3 bos_fvg.py DATA_DIR OLD_GOLD_DIR OLD_FX_DIR [--check]

USER'S RULES: 1-hour close above the old swing high; 15-minute BOS up; while a demand zone or an unswept low is still below, wait until
price sweeps the low, or touches the zone and bounces aggressively; then a limit at the 50% of the new 1-minute fair value gap; stop 3-5
pips below the sweep or bounce low; target 1:3; orders in the killzones only, cancelled at the killzone end.
WHERE THE USER GAVE NO NUMBER, fixed before the first run:
  Old high   : higher than the 23 one-hour candles on each side, at most 460 candles old (as the sweep rule in backtest.py). First close above it.
  15m BOS    : first 15-minute close above the last swing high (2 each side), within 32 candles of the 1-hour close.
  Low below  : the lowest minute between that swing high and the BOS. It is always under the gap, so the waiting rule always applies.
  Demand zone: top = high of the last bearish 1-minute candle at or before that low; bottom = the low.
  Touch      : first trade at the top of the zone after the BOS candle closed, within 7,200 traded minutes.
  Sweep      : price trades below the low, and the candle that completes the new gap closes back above it.
  Aggressive : after the bounce low, a bullish 1-minute candle with a body of at least 1.5 x the average range of the 20 candles before it.
  New gap    : first three-candle gap of at least 1 pip after the lowest minute, complete within 120 minutes of the touch. No Fibonacci limit.
  Killzone   : 02:00-05:00 or 07:00-10:00 New York. The gap completes and the order fills inside the same one. One order per 1-hour break.
  Void       : price breaks the low of the pause (lowest low between the old high and the 1-hour break).
  Stop buffer 5 pips, stop at least 3 pips, cost 0.8 pips, one open trade per market, exits and random comparison as in backtest.py.
PASS: five markets 2009-2026 pooled, net and edge over random above 0, both z >= 1.96, and net above 0 in 2009-2017 and 2018-2026.
  All of this data was used for other strategies before, so a pass would still need new trades.
VARIATIONS are for information. "direct entry" is the user's original trade 1 entry: first gap between 0.618 and 0.786, no waiting, stop 5
pips below the low of the move."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B

KZ = ((120, 300), (420, 600)); BASE = dict(KZ=1, DIRECT=0, N=23, AGG=1.5, KIND="both", BUF=5)
VAR = {"as tested": {}, "no killzone (session end)": dict(KZ=0), "sweep only": dict(KIND="sweep"), "touch and bounce only": dict(KIND="touch"), "aggressive 1.0": dict(AGG=1.), "aggressive 2.0": dict(AGG=2.),
       "old high 11 candles": dict(N=11), "stop buffer 3 pips": dict(BUF=3), "direct entry, killzone": dict(DIRECT=1), "direct entry, no killzone": dict(DIRECT=1, KZ=0)}


def window(M, p, kz):
    """First minute after the order placed at p expires, or p if it may not be placed."""
    if not kz: return M.cancel(p)
    z = [b for a, b in KZ if a <= M.mod[p] < b]
    if not z: return p
    e = p
    while e < len(M.mod) and M.day[e] == M.day[p] and M.mod[p] <= M.mod[e] < z[0]: e += 1
    return e


def setups(M, m, sign, N):
    """(ready minute, minute of the low, low, zone top, pause low) per 1-hour break."""
    H, q = B.S(M.tf["1h"][0], sign), B.S(M.tf["15min"][0], sign); He = M.tf["1h"][1]; qe = M.tf["15min"][1]; qh = B.swings(q.h, B.K15); a = B.swings(H.h, N); out = []; seen = set()
    for i in np.unique(a[a >= 0]):
        x = np.flatnonzero(H.c[i + 1:i + 1 + B.LOLD] > H.h[i])
        if not len(x) or x[0] < N: continue
        j = i + 1 + x[0]
        if j in seen or He[j] >= m.n: continue
        seen.add(j); pause = H.l[i:j + 1].min(); b0 = int(np.searchsorted(qe, He[j], "right"))
        for b in range(b0, min(b0 + B.M15, q.n)):
            k = qh[b]
            if q.l[b] < pause: break
            if k >= 0 and q.c[b] > q.h[k] and q.c[b - 1] <= q.h[k]:
                g = qe[k] + int(np.argmin(m.l[qe[k]:qe[b]])); z = g
                while z > g - 60 and m.c[z] >= m.o[z]: z -= 1
                if m.c[z] < m.o[z] and qe[b] < m.n: out.append((qe[b], g, m.l[g], m.h[z], pause))
                break
    return out


def signals(M, sign, P):
    m = B.S(M.d, sign); rng = pd.Series(m.h - m.l).rolling(20).mean().shift().to_numpy(); out = []
    for ready, g, low, top, pause in setups(M, m, sign, P["N"]):
        if P["DIRECT"]:
            e = window(M, ready, P["KZ"]); hi = m.h[g:ready].max(); gaps = []
            for j in range(g + 2, ready):
                gaps = [v for v in gaps if m.l[j] > v]
                if m.l[j] - m.h[j - 2] >= M.pip: gaps.append((m.l[j] + m.h[j - 2]) / 2)
            for j in range(ready, e):
                r = hi - low; v = [x for x in gaps if low + .214 * r <= x <= low + .382 * r]
                if m.l[j] < low + .214 * r and not (v and m.l[j] <= max(v)): break
                if v and m.l[j] <= max(v): out.append(dict(sign=sign, kind="direct", place=ready, fill=j, lim=max(v), px=min(max(v), m.o[j]), stop=low - P["BUF"] * M.pip, high=hi)); break
                gaps = [x for x in gaps if m.l[j] > x]; hi = max(hi, m.h[j])
                if m.l[j] - m.h[j - 2] >= M.pip: gaps.append((m.l[j] + m.h[j - 2]) / 2)
            continue
        x = np.flatnonzero(m.l[ready:min(ready + B.ALIVE, m.n)] <= top)
        if not len(x): continue
        t = ready + x[0]; lb = t; strong = False
        for j in range(t, min(t + 120, m.n - 1)):
            if m.l[j] < pause: break
            if m.l[j] <= m.l[lb]: lb, strong = j, False
            strong |= m.c[j] - m.o[j] >= P["AGG"] * rng[j]; swept = m.l[lb] < low
            if not (j - 2 >= lb and m.l[j] - m.h[j - 2] >= M.pip) or not (m.c[j] > low if swept else strong): continue
            kind = "sweep" if swept else "touch"
            if P["KIND"] not in ("both", kind): break
            p = j + 1; e = window(M, p, P["KZ"]); lim = (m.l[j] + m.h[j - 2]) / 2; stop = m.l[lb] - P["BUF"] * M.pip
            if e > p and lim - stop >= B.MINSTOP * M.pip:
                f = np.flatnonzero(m.l[p:e] <= lim)
                out.append(dict(sign=sign, kind=kind, place=p, fill=p + f[0] if len(f) else -1, lim=lim, px=min(lim, m.o[p]) if len(f) and f[0] == 0 else lim, stop=stop, high=m.h[g:p].max()))
            break
    return m, out


def to_high(m, t, px, stop, tgt):
    e = min(t + B.HOLD, m.n); x = np.flatnonzero(m.l[t:e] <= stop); s = x[0] if len(x) else e - t; y = np.flatnonzero(m.h[t + 1:e] >= tgt) + 1; a = y[0] if len(y) else e - t; risk = px - stop
    return (tgt - px) / risk if a < s else (min(stop, m.o[t + s]) - px) / risk if 0 < s < e - t else -1. if s == 0 else (m.c[e - 1] - px) / risk


def trades(M, P, rng, draws=20):
    sig, side = [], {}
    for g in (1, -1): side[g], v = signals(M, g, P); sig += v
    n0 = len(sig); sig = sorted((r for r in sig if r["fill"] >= 0), key=lambda r: r["fill"]); free = -1; rows, rnd = [], []
    for r in sig:
        t = r["fill"]
        if t <= free: continue
        m, risk = side[r["sign"]], r["px"] - r["stop"]; R, _, free, _ = B.walk(m, t, r["px"], r["stop"], 0); c = B.COST * M.pip / risk; n = len(rows); hr = (r["high"] - r["px"]) / risk
        rows.append(dict(sym=M.sym, kind=r["kind"], time=M.ny[t], day=M.day[t], year=M.year[t], sign=r["sign"], hour=M.hour[t], entry=r["sign"] * r["px"], stop=r["sign"] * r["stop"], pips=risk / M.pip, through=(r["lim"] - m.l[t]) / M.pip, all3=R, gross=R, cost=c, net=R - c, net3=R - c, highR=hr, nethigh=to_high(m, t, r["px"], r["stop"], r["high"]) - c if hr > 0 else np.nan))
        a, z = np.searchsorted(M.ks, [M.key[t], M.key[t] + 1]); w = risk / M.atr[t]
        for g in M.order[rng.integers(a, z, draws)]:
            if M.atr[g] > 0 and w > 0: rk = w * M.atr[g]; p = m.o[g]; rnd.append((M.sym, r["kind"], M.day[g], r["sign"], B.walk(m, g, p, p - rk, 0, False)[0]))
    return pd.DataFrame(rows), pd.DataFrame(rnd, columns=["sym", "kind", "day", "sign", "R"]), (n0, len(sig))


def one(a):
    D, sym, nm = a; M = B.Market(D, sym); T, Q, C = [], [], {}
    for v, x in VAR.items():
        t, q, C[v] = trades(M, {**BASE, **x}, np.random.default_rng(11), 50 if v == "as tested" else 15)
        for y in (t, q): y["var"] = v; y["mk"] = nm
        T.append(t); Q.append(q)
    return pd.concat(T), pd.concat(Q), C


if __name__ == "__main__":
    D, O, F = sys.argv[1:4]
    if "--check" in sys.argv:
        M = B.Market(D, "XAUUSD"); at = lambda P: [(x["kind"], str(M.ny[x["place"]])[:16], str(M.ny[x["fill"]])[:16] if x["fill"] >= 0 else None, round(x["lim"], 2), round(x["stop"], 2)) for x in signals(M, 1, {**BASE, **P})[1] if str(M.ny[x["place"]])[:10] == "2026-08-07"]
        r = [x for x in setups(M, B.S(M.d, 1), 1, 23) if str(M.ny[x[0]])[:10] == "2026-08-07"]; print("setup:", [(str(M.ny[x[0]])[:16], str(M.ny[x[1]])[:16], *np.round(x[2:], 2).tolist()) for x in r]); d = at(dict(DIRECT=1, KZ=0)); print("direct:", d); print("waiting rule:", at({}))
        assert any(x[2] == "2026-08-07 06:14" and abs(x[3] - 4307.91) < .03 for x in d); print("user's trade 1 entry reproduced by the direct version")
        import tempfile; td = tempfile.mkdtemp(); M.d.iloc[:len(M.d) // 2].to_pickle(f"{td}/XAUUSD_1m.pkl"); M2 = B.Market(td, "XAUUSD"); c = len(M2.utc) - 20000
        for P in ({}, dict(DIRECT=1, KZ=0)):
            for g in (1, -1): k = lambda X: {(x["place"], x["fill"], round(x["lim"], 4), round(x["stop"], 4)) for x in signals(X, g, {**BASE, **P})[1] if x["place"] < c}; assert k(M) == k(M2) and k(M)
        v = [x for g in (1, -1) for x in signals(M, g, BASE)[1]]; assert all(any(a <= M.mod[x[k]] < b for a, b in KZ) for x in v for k in ("place", "fill") if x[k] >= 0); assert all(x["stop"] < x["px"] <= x["lim"] for x in v)
        print("no look-ahead; every order and fill is inside a killzone; orders on gold 2018-2026:", len(v)); sys.exit()
    J = [(D, "XAUUSD", "gold"), (D, "EURUSD", "currencies"), (O, "XAUUSD", "gold"), (D, "GBPUSD", "currencies"), (D, "USDJPY", "currencies"), (D, "AUDUSD", "currencies")] + [(F, s, "currencies") for s in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD")]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); pd.set_option("display.width", 220, "display.max_columns", 30); cut = pd.Timestamp("2018-01-01", tz="America/New_York"); A, q = T[T["var"] == "as tested"], Q[Q["var"] == "as tested"]; rows = []
    for g, f in (("ALL", lambda x: x.R.notna() if "R" in x else x.net.notna()), ("gold", lambda x: x.mk == "gold"), ("currencies", lambda x: x.mk == "currencies"), ("longs", lambda x: x.sign == 1), ("shorts", lambda x: x.sign == -1), ("after a sweep", lambda x: x.kind == "sweep"), ("after touch and bounce", lambda x: x.kind == "touch")): rows.append(B.line(g, A[f(A)], q[f(q)], cut))
    p = rows[0]; print("BOS FVG CONTINUATION:", "PASS" if min(p.get("z_net", 0), p.get("z_edge", 0)) >= 1.96 and min(p["first60"], p["last40"]) > 0 else "NOT PASSED", " (first60/last40 columns here mean 2009-2017 and 2018-2026)"); print("orders / filled:", tuple(sum(r[2]["as tested"][i] for r in R) for i in (0, 1)))
    print(pd.DataFrame(rows).drop(columns="net_all_at_3").round(3).to_string(index=False)); rows = []
    for v in VAR:
        t, k = T[T["var"] == v], Q[Q["var"] == v]; mu, se = B.cm(t.net, t.day); h = t.nethigh.dropna(); rows.append(dict(variation=v, trades=len(t), win=(t.all3 >= 2.99).mean(), net=mu, z=mu / se, edge=t.gross.mean() - k.R.mean(), net_to_recent_high=h.mean(), median_R_to_high=t.highR.median(), stop_pips=t.pips.median(), over_50_pips=(t.pips > 50).mean()))
    print("\nVariations, all data"); print(pd.DataFrame(rows).round(3).to_string(index=False)); print("\nfills at least 1 pip through the limit:", A[A.through >= 1].net.agg(["size", "mean"]).round(3).to_dict())
    print("London / New York killzone:", A.groupby(A.hour < 6).net.agg(["size", "mean"]).round(3).to_dict()); print("gold by period, stop over 50 pips:", A[A.mk == "gold"].groupby(A.year >= 2024).pips.agg(["size", "median", lambda x: (x > 50).sum()]).round(1).to_dict("index"))
    x = A.sort_values("time").net; run = (x < 0).astype(int); print("longest losing run", int(run.groupby((run == 0).cumsum()).sum().max()), " total R", round(x.sum(), 1)); print("trades per year:", A.groupby("year").size().to_dict()); A.to_pickle(sys.argv[4] if len(sys.argv) > 4 else "/dev/null")
