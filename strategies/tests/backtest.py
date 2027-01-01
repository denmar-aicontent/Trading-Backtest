"""Backtest of the user's two strategies on 1-minute prices.

  python3 backtest.py DATA_DIR --check     must reproduce the user's two trades of 1 July 2026
  python3 backtest.py DATA_DIR             full run
DATA_DIR comes from research/ict/tests/prepare_data.py. Shorts are mirrored longs.

USER'S RULES: see the two strategy pages. WHERE THE USER GAVE NO NUMBER, fixed before the first run:
  1-hour and 15-minute swing: 2 lower highs each side. 1-minute swing: 3 each side.
  VERSION 2 (user's corrections after reviewing a 2025 loser, fixed before the first version 2 run):
    1-hour MSS down: a close below the last swing low before the highest high of the move up. MSS up is the
    mirror. (Version 1 used the latest swing, even a minor one inside a range.)
    Scratch, Pivot 50 only: once a 1-hour candle has closed away from the 50% level, any later touch of it
    (wick counts) up to the close of the MSS candle voids the setup. The first close away is needed because
    the pivot candle itself usually closes beyond its own 50%.
    Side test only (GONE = 1): cancel the order if price reaches 1:3 before the fill. Not a user rule yet.
  VERSION 3 (user made it required after seeing sweep_test.py, so these results are not a fresh test):
    Pivot 50 needs a liquidity sweep. The turn breaks a low that is lower than the 23 one-hour candles on each
    side, at most 460 candles old, first broken within the 23 candles up to the turn low, and the MSS candle
    closes back above it. Mirrored for shorts. Session Retest is unchanged.
  A 1-hour MSS setup stays alive
    for 7,200 traded minutes (about 5 days) or until the low of the turn is broken. First touch only.
  15-minute MSS must come within 32 candles of the touch.
  "First push" is counted from the last minute price traded at the level (50% level or session high).
  Session high "taken out" = a 1-hour close above it, while a bullish 1-hour MSS is still alive.
  Session times are New York time all year. Stop buffer 5 pips. Stop at least 3 pips from entry.
  Second half with no session high at 3R or more in the last 5 trading days: close all at 1:3.
  One open trade per market and strategy. Closed at market after 14,400 traded minutes.
  Stop and target inside the same minute = stop. The target cannot count in the minute of the fill.
COST: 0.8 pips round trip.
RANDOM COMPARISON: 20 market entries per trade, same direction, year and hour, same stop size relative
  to the 1-hour ATR, same exit in R.
PASS, per strategy, gold + EUR/USD pooled: net average above 0 with z >= 2.24, edge over random with
  z >= 2.24 (5% shared by two strategies), and net average above 0 in both the first 60% and last 40%.
  GBP/USD, USD/JPY and AUD/USD are a second look and do not decide the verdict.
"""
import sys
import numpy as np, pandas as pd

PIP = {"XAUUSD": .10, "EURUSD": 1e-4, "GBPUSD": 1e-4, "AUDUSD": 1e-4, "USDJPY": .01}
MAIN, EXTRA = ("XAUUSD", "EURUSD"), ("GBPUSD", "USDJPY", "AUDUSD")
COST, ALIVE, M15, HOLD, MINSTOP, DRAWS, ZPASS, SPLIT = .8, 7200, 32, 14400, 3, 20, 2.24, .6
K1H, K15, K1M, BUF, SWEEP = 2, 2, 3, 5, 0        # changed only by sensitivity.py
STRICT, SCRATCH, GONE, LIQ = 1, 1, 0, 1          # version 3; LIQ = 0 gives version 2, STRICT = SCRATCH = LIQ = 0 version 1
LDAY, LOLD = 23, 460                             # liquidity sweep: one trading day each side, at most 20 days old
SESS = {"Sydney": (18, 26), "Asia": (19, 28), "London": (27, 36), "New York": (32, 41)}   # hours from midnight of the day it starts


class S:
    """OHLC arrays; m = minute index of the first minute after each bar."""
    def __init__(s, d, sign, end=None):
        s.o, s.c = sign * d.open.to_numpy(), sign * d.close.to_numpy()
        h, l = d.high.to_numpy(), d.low.to_numpy(); s.h, s.l = (h, l) if sign == 1 else (-l, -h)
        s.end, s.n = end, len(d)


def swings(x, k):
    """last[j] = latest i with x[i] above its k neighbours each side and known before bar j, else -1."""
    n = len(x); ok = np.ones(n, bool); ok[:k] = ok[n - k:] = False
    for q in range(1, k + 1): ok[q:] &= x[q:] > x[:-q]; ok[:-q] &= x[:-q] > x[q:]
    i = np.where(ok, np.arange(n), -1); return np.r_[np.full(k + 1, -1), np.maximum.accumulate(i)[:n - k - 1]]


class Market:
    def __init__(s, D, sym):
        d = pd.read_pickle(f"{D}/{sym}_1m.pkl"); d = d[~d.index.duplicated()]; s.sym, s.pip = sym, PIP[sym]
        s.utc = d.index.as_unit("ns").asi8; ny = d.index.tz_convert("America/New_York"); s.ny = ny
        s.hour = ny.hour.to_numpy(); s.year = ny.year.to_numpy(); s.mod = s.hour * 60 + ny.minute.to_numpy()
        day = (ny.tz_localize(None) + pd.Timedelta(hours=6)).normalize(); s.day = day.as_unit("ns").asi8 // 86400_000_000_000
        s.rel = (s.mod + np.where(s.hour < 18, 1440, 0)) / 60; s.d = d
        a = dict(open="first", high="max", low="min", close="last"); s.tf = {}
        for r in ("15min", "1h"):
            b = d.resample(r).agg(a).dropna(); s.tf[r] = (b, s.utc.searchsorted((b.index + pd.Timedelta(r)).as_unit("ns").asi8), s.utc.searchsorted(b.index.as_unit("ns").asi8))
        b = s.tf["1h"][0]; pc = b.close.shift()
        tr = pd.concat([b.high - b.low, (b.high - pc).abs(), (b.low - pc).abs()], axis=1).max(axis=1).rolling(20).mean().to_numpy()
        k = np.searchsorted(s.tf["1h"][1], np.arange(len(d)), "right") - 1; s.atr = np.where(k >= 0, tr[k], np.nan)
        s.key = s.year * 100 + s.hour; s.order = np.argsort(s.key, kind="stable"); s.ks = s.key[s.order]
        # session extremes: (day, name) -> (first minute after it ends, high, low)
        s.sess = {}
        for nm, (x, y) in SESS.items():
            k = np.flatnonzero((s.rel >= x) & (s.rel < y)); g = pd.DataFrame(dict(d=s.day[k], i=k, h=d.high.to_numpy()[k], l=d.low.to_numpy()[k])).groupby("d").agg(i=("i", "max"), h=("h", "max"), l=("l", "min"))
            for q in g.itertuples(): s.sess[(q.Index, nm)] = (q.i + 1, q.h, q.l)

    def cancel(s, p):
        """Minute index at which an order placed at p is cancelled."""
        r = s.rel[p]; e = 26 if r < 19 else 28 if r < 27 else 36 if r < 32 else 41
        q = p
        while q < len(s.rel) and s.day[q] == s.day[p] and s.rel[q] < e: q += 60
        q = max(p, min(q, len(s.rel)) - 60)
        while q < len(s.rel) and s.day[q] == s.day[p] and s.rel[q] < e: q += 1
        return q


def entry(M, m, w1, start, ready, stop_low, level, out, tag):
    """1-minute model. start: first minute after the last trade at the level; ready: first minute after the 15m close."""
    if ready >= m.n: return
    end = M.cancel(ready); j = start
    while j < end:
        if j >= ready and m.l[j] < stop_low: return
        i = w1[j]
        if i >= 0 and m.h[j] > m.h[i]: break
        j += 1
    else: return
    b = j - 1
    while b > j - 60 and m.c[b] >= m.o[b]: b -= 1
    if m.c[b] >= m.o[b]: return
    lim = (m.h[b] + m.l[b]) / 2; stop = stop_low - BUF * M.pip; p = max(ready, j + 1)
    if p >= m.n or lim - stop < MINSTOP * M.pip: return
    e = M.cancel(p); k = np.flatnonzero(m.l[p:e] <= lim)
    if GONE and len(k) and m.h[start:p + k[0]].max() >= lim + 3 * (lim - stop): k = k[:0]
    out.append(dict(place=p, fill=p + k[0] if len(k) else -1, lim=lim, px=min(lim, m.o[p]) if len(k) and k[0] == 0 else lim, stop=stop, level=level, **tag))


def shifts(H, k):
    """Version 2 1-hour MSS up: (bar, turn low bar). The level is the last swing high before the lowest low."""
    n = H.n; up, dn = swings(H.h, k), swings(-H.l, k); sh, sl = np.r_[up[k + 1:], [-1] * (k + 1)], np.r_[dn[k + 1:], [-1] * (k + 1)]   # latest swing at or before each bar
    def prot(a, x, j):
        i = a[x - 1] if x else -1
        while i >= 0 and i + k >= j: i = a[i - 1] if i else -1
        return i
    state, ext, out = -1, 0, []
    for j in range(1, n):
        if state == -1:
            i = prot(sh, ext, j)
            if i >= 0 and H.c[j] > H.h[i] and H.l[j] >= H.l[ext]: out.append((j, ext)); state = 1; ext = ext + int(np.argmax(H.h[ext:j + 1]))
            elif H.l[j] < H.l[ext]: ext = j
        else:
            i = prot(sl, ext, j)
            if i >= 0 and H.c[j] < H.l[i] and H.h[j] <= H.h[ext]: state = -1; ext = ext + int(np.argmin(H.l[ext:j + 1]))
            elif H.h[j] > H.h[ext]: ext = j
    return out


def level(H, sw, j, L):
    """Bar of the swept old low for the MSS at bar j with turn low at bar L, or -1. sw: bars of day-scale lows."""
    for i in sw[(sw >= L - LOLD) & (sw + LDAY < L)][::-1]:
        x = np.flatnonzero(H.l[i + 1:L + 1] < H.l[i])
        if len(x) and i + 1 + x[0] > L - LDAY and H.c[j] > H.l[i]: return i
    return -1


def daylows(H): a = swings(-H.l, LDAY); return np.unique(a[a >= 0])


def signals(M, sign):
    m = S(M.d, sign); w1 = swings(m.h, K1M); H, q = S(M.tf["1h"][0], sign), S(M.tf["15min"][0], sign); He, Hs = M.tf["1h"][1:]; qe, qs = M.tf["15min"][1:]
    hh, hl, qh = swings(H.h, K1H), swings(-H.l, K1H), swings(q.h, K15); pivot, retest = [], []
    # 1-hour structure shifts
    state, mss = 0, []
    sw = daylows(H)
    for j, L in shifts(H, K1H) if STRICT else ():
        k = L; q0 = level(H, sw, j, L)
        if H.c[L] < H.o[L]:
            while k + 1 < j and H.c[k + 1] < H.o[k + 1]: k += 1
        else:
            while k > L - 10 and k > 0 and H.c[k] >= H.o[k]: k -= 1
        if SWEEP and L > SWEEP and H.l[L] > H.l[L - SWEEP:L].min(): continue
        if H.c[k] < H.o[k]:
            v = (H.h[k] + H.l[k]) / 2; x = np.flatnonzero(H.c[k + 1:j + 1] > v); mss.append((j, H.l[L], v if not (SCRATCH and len(x) and (H.l[k + 2 + x[0]:j + 1] <= v).any()) and (q0 >= 0 or not LIQ) else None, q0))
    for j in range(0 if STRICT else H.n):
        if hh[j] >= 0 and state != 1 and H.c[j] > H.h[hh[j]]:
            state = 1; a = hh[j] + 1; L = a + int(np.argmin(H.l[a:j + 1])); k = L
            if H.c[L] < H.o[L]:
                while k + 1 < j and H.c[k + 1] < H.o[k + 1]: k += 1
            else:
                while k > L - 10 and k > 0 and H.c[k] >= H.o[k]: k -= 1
            if SWEEP and L > SWEEP and H.l[L] > H.l[L - SWEEP:L].min(): continue
            if H.c[k] < H.o[k]: mss.append((j, H.l[L], (H.h[k] + H.l[k]) / 2, -1))
        elif hl[j] >= 0 and state != -1 and H.c[j] < H.l[hl[j]]: state = -1
    alive = np.zeros(m.n, bool)
    for j, low, mid, liq in mss:
        s, e = He[j], min(He[j] + ALIVE, m.n)
        if s >= m.n: continue
        x = np.flatnonzero(m.l[s:e] < low); dead = s + x[0] if len(x) else e; alive[s:dead] = True
        if mid is None: continue
        x = np.flatnonzero(m.l[s:dead] <= mid)
        if not len(x): continue
        t = s + x[0]; b0 = int(np.searchsorted(qe, t, "right"))
        for b in range(b0, min(b0 + M15, q.n)):
            if qe[b] > dead: break
            i = qh[b]
            if i >= 0 and q.c[b] > q.h[i] and q.c[b - 1] <= q.h[i]:
                z = t + np.flatnonzero(m.l[t:qe[b]] <= mid)[-1] + 1
                entry(M, m, w1, z, qe[b], min(q.l[b0:b + 1].min(), m.l[t:qe[b]].min()), mid, pivot, dict(sign=sign, liq=liq)); break
    # session levels taken out, then retested
    used = set()
    for (day, nm), (done, hi, lo) in sorted(M.sess.items(), key=lambda x: x[1][0]):
        lev = hi if sign == 1 else -lo; b = int(np.searchsorted(Hs, done))
        while b < H.n and Hs[b] < m.n and M.day[Hs[b]] == day and not H.c[b] > lev: b += 1
        if b >= H.n or Hs[b] >= m.n or M.day[Hs[b]] != day: continue
        r = int(np.searchsorted(qs, He[b]))
        while r < q.n and qs[r] < m.n and M.day[qs[r]] == day and q.l[r] > lev: r += 1
        if r >= q.n or qs[r] >= m.n or M.day[qs[r]] != day or q.c[r] <= lev or not alive[qe[r] - 1] or r in used: continue
        used.add(r); z = qs[r] + np.flatnonzero(m.l[qs[r]:qe[r]] <= lev)[-1] + 1
        entry(M, m, w1, z, qe[r], q.l[r], lev, retest, dict(sign=sign))
    return m, pivot, retest


def second(M, sign, t, px, risk):
    """Nearest earlier session extreme at 3R or more, in R; 0 if none."""
    d = M.day[t]; best = 0
    for (x, nm) in [(x, nm) for x in range(d - 7, d + 1) for nm in SESS]:
        v = M.sess.get((x, nm))
        if v and v[0] <= t:
            r = ((v[1] if sign == 1 else -v[2]) - px) / risk
            if r >= 3 and (not best or r < best): best = r
    return best


def walk(m, t, px, stop, R2, limit=True):
    """(R all at 1:3, R half and half, exit minute of each, best R before the stop)"""
    risk = px - stop; e = min(t + HOLD, m.n); l, h = m.l[t:e], m.h[t:e]
    x = np.flatnonzero(l <= stop); s = x[0] if len(x) else len(l)
    y = np.flatnonzero(h[1:] >= px + 3 * risk) + 1 if limit else np.flatnonzero(h >= px + 3 * risk); a = y[0] if len(y) else len(l)
    sr = (min(stop, m.o[t + s]) - px) / risk if s < len(l) and (s > 0 or not limit) else -1.; last = (m.c[e - 1] - px) / risk
    if s <= a and s < len(l): return sr, sr, t + s, t + s
    if a == len(l): return last, last, e - 1, e - 1
    if not R2: return 3., 3., t + a, t + a
    if h[a] >= px + R2 * risk: return 3., (3 + R2) / 2, t + a, t + a
    l2, h2 = l[a + 1:], h[a + 1:]; x = np.flatnonzero(l2 <= px); u = x[0] if len(x) else len(l2); y = np.flatnonzero(h2 >= px + R2 * risk); v = y[0] if len(y) else len(l2)
    r2, z = (0., u) if u <= v and u < len(l2) else (R2, v) if v < len(l2) else (last, len(l2) - 1)
    return 3., (3 + r2) / 2, t + a, t + a + 1 + z


def trades(M, rng, draws=DRAWS):
    sig = {"Pivot 50 Reversal": [], "Session Retest Continuation": []}; side = {}
    for sign in (1, -1):
        m, a, b = signals(M, sign); side[sign] = m
        for k, v in zip(sig, (a, b)): sig[k] += v
    rows, rnd, counts = [], [], {}
    for k, v in sig.items():
        v.sort(key=lambda r: r["place"]); free = -1; counts[k] = (len(v), sum(r["fill"] >= 0 for r in v))
        for r in v:
            t = r["fill"]
            if t < 0 or t <= free: continue
            m, risk = side[r["sign"]], r["px"] - r["stop"]; R2 = second(M, r["sign"], t, r["px"], risk) if k[0] == "S" else 0
            A, B, x1, x2 = walk(m, t, r["px"], r["stop"], R2); main = A if k[0] == "P" else B; free = x1 if k[0] == "P" else x2
            c = COST * M.pip / risk; n = len(rows)
            rows.append(dict(strategy=k, sym=M.sym, t=t, time=M.ny[t], day=M.day[t], year=M.year[t], sign=r["sign"], hour=M.hour[t], entry=r["sign"] * r["px"], stop=r["sign"] * r["stop"], pips=risk / M.pip,
                             through=(r["lim"] - m.l[t]) / M.pip, R2=R2, all3=A, gross=main, cost=c, net=main - c, net3=A - c))
            a, z = np.searchsorted(M.ks, [M.key[t], M.key[t] + 1]); w = risk / M.atr[t]
            for g in M.order[rng.integers(a, z, draws)]:
                if not M.atr[g] > 0: continue
                rk = w * M.atr[g]; p = m.o[g]; A, B, *_ = walk(m, g, p, p - rk, R2, False); rnd.append((k, M.sym, n, M.day[g], A if k[0] == "P" else B))
    return pd.DataFrame(rows), pd.DataFrame(rnd, columns=["strategy", "sym", "n", "day", "R"]), counts


def cm(x, g):
    """Mean and day-clustered standard error."""
    x = np.asarray(x, float); mu = x.mean(); s = pd.Series(x - mu).groupby(np.asarray(g)).sum(); return mu, np.sqrt((s ** 2).sum()) / len(x)


def line(name, T, Q, cut):
    if len(T) < 5: return dict(group=name, trades=len(T))
    e, s1 = cm(T.net, T.day); g, s2 = cm(T.gross, T.day); q, s3 = cm(Q.R, Q.day); a, b = T[T.time < cut], T[T.time >= cut]
    return dict(group=name, trades=len(T), win=(T.all3 >= 2.99).mean(), gross=g, random=q, edge=g - q, z_edge=(g - q) / np.hypot(s2, s3), cost=T.cost.median(), net=e, z_net=e / s1,
                net_all_at_3=T.net3.mean(), first60=a.net.mean(), last40=b.net.mean(), stop_pips=T.pips.median())


def check(D):
    M = Market(D, "XAUUSD"); m, a, b = signals(M, 1); f = lambda v: [(str(M.ny[r["place"]])[:16], str(M.ny[r["fill"]])[:16] if r["fill"] >= 0 else None, round(r["lim"], 2), round(r["stop"], 2)) for r in v if str(M.ny[r["place"]])[:10] == "2026-07-01"]
    print("Pivot 50:", f(a)); print("Session Retest:", f(b))
    assert any(abs(x[2] - 3969.15) < .02 and abs(x[3] - 3959.40) < .02 for x in f(a)) and any(abs(x[2] - 4023.0) < .02 and abs(x[3] - 4012.04) < .02 for x in f(b)); print("both user trades reproduced")
    h = M.tf["1h"][0]; n = h.index.tz_convert("America/New_York").strftime("%Y-%m-%d %H"); g = [(n[j], n[L]) for j, L in shifts(S(h, -1), K1H) if n[j][:10] == "2025-01-23"]; assert g == [("2025-01-23 07", "2025-01-22 05")]
    k = list(n).index("2025-01-22 05"); v = (h.high.iloc[k] + h.low.iloc[k]) / 2; a = h.iloc[k + 1:list(n).index("2025-01-23 07") + 1]; x = np.flatnonzero(a.close < v); assert abs(v - 2760.65) < .02 and n[k + 2 + x[0] + int(np.argmax(a.high.iloc[x[0] + 1:] >= v))] == "2025-01-22 08"
    assert not any("2025-01-22" <= str(M.ny[r["place"]]) < "2025-01-24" for r in signals(M, -1)[1]); print("user's 2025 example: MSS at 07:00, 50% at 2760.65, scratched by the 08:00 candle, no trade")
    # nothing may change when later prices are removed
    M2 = Market.__new__(Market); cut = len(M.utc) // 3; d = M.d.iloc[:cut]; import tempfile, os; td = tempfile.mkdtemp(); d.to_pickle(f"{td}/XAUUSD_1m.pkl"); M2.__init__(td, "XAUUSD")
    for x, y in zip(signals(M, -1)[1:], signals(M2, -1)[1:]):
        k = lambda v: {(r["place"], round(r["lim"], 4), round(r["stop"], 4)) for r in v if r["place"] < cut - 20000}; assert k(x) == k(y) and k(x)
    print("no look-ahead: signals unchanged when later data is removed")
    # exits on made-up bars
    mk = lambda r: S(pd.DataFrame(r, columns=["open", "high", "low", "close"], dtype=float), 1); base = [(10, 10.1, 9.9, 10)]
    assert walk(mk(base + [(10, 13.1, 9.9, 13)]), 0, 10, 9, 0)[0] == 3 and walk(mk(base + [(10, 13.1, 8.9, 13)]), 0, 10, 9, 0)[0] == -1
    assert walk(mk(base + [(10, 13.1, 10, 13), (13, 13, 9.9, 10)]), 0, 10, 9, 5)[1] == 1.5 and walk(mk(base + [(10, 13.1, 10, 13), (13, 15.1, 12, 15)]), 0, 10, 9, 5)[1] == 4
    assert walk(mk(base + [(8, 8, 8, 8)]), 0, 10, 9, 0)[0] == -2; print("exits ok")


def main(D):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: res = list(ex.map(one, [D] * 5, MAIN + EXTRA))
    T, Q = pd.concat([r[0] for r in res], ignore_index=True), pd.concat([r[1] for r in res], ignore_index=True); pd.set_option("display.width", 250, "display.max_columns", 40)
    lo, hi = T.time.min(), T.time.max(); cut = lo + SPLIT * (hi - lo); print(f"Trades {lo.date()} to {hi.date()}, last 40% from {cut.date()}. R per trade. win = reached 1:3 before the stop")
    print("signals / filled:", {s: r[2] for s, r in zip(MAIN + EXTRA, res)})
    for k in T.strategy.unique():
        t, q = T[T.strategy == k], Q[Q.strategy == k]; a, b = t.sym.isin(MAIN), q.sym.isin(MAIN); rows = [line("GOLD + EURUSD", t[a], q[b], cut)]
        rows += [line(s, t[t.sym == s], q[q.sym == s], cut) for s in MAIN]
        rnd = lambda f: q[b].merge(t[a][f(t[a])][["sym", "n_"]].rename(columns={"n_": "n"}), on=["sym", "n"])
        rows += [line(nm, t[a][f(t[a])], rnd(f), cut) for nm, f in (("  longs", lambda x: x.sign == 1), ("  shorts", lambda x: x.sign == -1), ("  Sydney/Asia 18-03", lambda x: (x.hour >= 18) | (x.hour < 3)), ("  London 03-08", lambda x: (x.hour >= 3) & (x.hour < 8)), ("  New York 08-17", lambda x: (x.hour >= 8) & (x.hour < 17)), ("  fills 1+ pip through", lambda x: x.through >= 1))]
        rows += [line("GBP+JPY+AUD", t[~a], q[~b], cut)] + [line(s, t[t.sym == s], q[q.sym == s], cut) for s in EXTRA]
        p = rows[0]; ok = p["z_net"] >= ZPASS and p["z_edge"] >= ZPASS and min(p["net"], p["first60"], p["last40"]) > 0
        print(f"\n{k}: {'PASS' if ok else 'NOT PASSED'}"); print(pd.DataFrame(rows).round(3).to_string(index=False))
        y = t[a].groupby(["year", "sym"]).net.agg(["size", "sum"]).unstack(); print(y.round(1).to_string())
        x = t[a].sort_values("time").net; run = (x < 0).astype(int); print("longest losing run", int(run.groupby((run == 0).cumsum()).sum().max()), " worst drawdown in R", round((x.cumsum().cummax() - x.cumsum()).max(), 1), " total R", round(x.sum(), 1))
    return T


def one(D, sym):
    M = Market(D, sym); T, Q, c = trades(M, np.random.default_rng(11)); T["n_"] = np.arange(len(T)); return T, Q, c


if __name__ == "__main__": check(sys.argv[1]) if "--check" in sys.argv else main(sys.argv[1]).to_pickle(sys.argv[2] if len(sys.argv) > 2 else "/dev/null")
