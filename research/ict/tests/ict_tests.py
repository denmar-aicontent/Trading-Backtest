"""Do ICT setups beat random entries?  15-minute bars, EUR/USD, gold, Bitcoin.

Usage:  python3 ict_tests.py --selftest
        python3 ict_tests.py DATA_DIR SYMBOL           15-minute fills (first run)
        python3 ict_tests.py DATA_DIR SYMBOL --fine    same signals, 1-minute fills
        python3 ict_tests.py DATA_DIR SYMBOL --five    5-minute charts, 1-minute fills,
                                                       Silver Bullet and 2022 model only
SYMBOL is EURUSD, XAUUSD or BTCUSD. DATA_DIR comes from prepare_data.py.

ALL NUMBERS BELOW WERE FIXED BEFORE THE FIRST RUN ON REAL PRICES (see git history).
--fine and --five were added after it: a 15-minute candle cannot show whether stop or
target came first, and counting every tie as a loss pulled even random entries below zero.
"""
import os
import sys
import numpy as np, pandas as pd

ATR_N = 20          # average true range length, bars
DISP_BODY = 1.5     # "strong move": body at least 1.5 x prior ATR ...
DISP_FRAC = 0.6     # ... and at least 60% of the candle's range
SWING = 10          # "old high/low": highest/lowest for 10 bars either side
SWING_S = 3         # short-term swing used to confirm a reversal
LOOK = 96           # a setup's ingredients must occur within 96 bars (24h)
WAIT = 48           # a limit order is cancelled after 48 bars (12h)
HOLD = 96           # a trade is closed after 96 bars (24h)
BUF = 0.1           # stop sits 0.1 ATR beyond the level
MIN_STOP = 0.25     # skip trades with a stop tighter than 0.25 ATR
TARGETS = (1, 2, 3) # reward:risk
DRAWS = 10          # random entries per signal
COST_BP = {"EURUSD": 0.8, "XAUUSD": 1.2, "BTCUSD": 10, "XAGUSD": 10, "ETHUSD": 10}  # round trip, assumed
PIP_SIZE = {"EURUSD": 1e-4, "GBPUSD": 1e-4, "AUDUSD": 1e-4, "USDJPY": 0.01, "XAUUSD": 0.10}
PIPS = float(os.environ.get("PIPS", 0))  # PIPS=0.8 charges that many pips round trip where a pip size is listed


def cost_px(sym, price):
    """Round-trip cost in price units."""
    return PIPS * PIP_SIZE[sym] if PIPS and sym in PIP_SIZE else COST_BP[sym] / 1e4 * price

SPLIT = 0.6         # first 60% of time = look, last 40% = final check
Z_PASS = 3.3        # one-sided 5% after allowing for 11 setups x 3 targets x 3 markets


class Bars:
    def __init__(s, df):
        s.df = df
        s.o, s.h, s.l, s.c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        s.n = len(df)
        pc = np.r_[s.o[0], s.c[:-1]]
        tr = np.maximum(s.h, pc) - np.minimum(s.l, pc)
        s.atr = pd.Series(tr).rolling(ATR_N).mean().shift(1).to_numpy()  # prior bars only
        ny = df.index.tz_convert("America/New_York")
        s.hour, s.year = ny.hour.to_numpy(), ny.year.to_numpy()
        s.day = (ny + pd.Timedelta(hours=6)).normalize().tz_localize(None)  # 18:00 NY starts the day
        s.dayid = pd.factorize(s.day)[0]
        body, rng = s.c - s.o, s.h - s.l
        with np.errstate(invalid="ignore"):
            big = (np.abs(body) >= DISP_BODY * s.atr) & (np.abs(body) >= DISP_FRAC * rng)
        s.disp = np.where(big, np.sign(body), 0).astype(int)

    def flip(s):
        """Mirror the market, so every detector only has to look for longs."""
        m = object.__new__(Bars); m.__dict__ = dict(s.__dict__)
        m.o, m.c, m.h, m.l, m.disp = -s.o, -s.c, -s.l, -s.h, -s.disp
        return m


def swings(x, k, high):
    """Positions of swing points; each is only known k bars later."""
    s = pd.Series(x); w = 2 * k + 1
    e = s.rolling(w, center=True).max() if high else s.rolling(w, center=True).min()
    p = np.flatnonzero(x == e.to_numpy())
    return p[np.r_[True, np.diff(p) > k]] if len(p) else p


def last_known(p, k, n):
    """For every bar: position of the latest swing already confirmed, or -1."""
    a = np.full(n, -1); q = p[p + k < n]; a[q + k] = q
    return np.maximum.accumulate(a)


# ---- Detectors. Each returns rows (signal bar, limit price or nan for market, stop).
# ---- All are written for longs; shorts use the mirrored market.

def sweeps(b):
    """Old low is broken: (break bar, level). First break only."""
    out = []
    for p in swings(b.l, SWING, False):
        s, e = p + SWING + 1, min(p + SWING + 1 + 2 * LOOK, b.n)
        hit = np.flatnonzero(b.l[s:e] < b.l[p])
        if len(hit): out.append((s + hit[0], b.l[p]))
    return sorted(out)

def fvg_list(b):
    i = np.arange(2, b.n)
    i = i[(b.disp[i - 1] == 1) & (b.l[i] > b.h[i - 2])]
    return [(k, b.h[k - 2], b.l[k]) for k in i]      # bar, bottom, top

def fvg(b):
    return [(i, (lo + hi) / 2, lo - BUF * b.atr[i]) for i, lo, hi in fvg_list(b)]

def ifvg(b):
    out = []
    for i, lo, hi in fvg_list(b.flip()):             # bearish gap in real prices
        bot, top = -hi, -lo
        up = np.flatnonzero(b.c[i + 1:i + 1 + LOOK] > top)
        if len(up):
            j = i + 1 + up[0]
            out.append((j, (bot + top) / 2, b.l[max(0, j - 10):j + 1].min() - BUF * b.atr[j]))
    return out

def ob_list(b):
    out = []
    for i in np.flatnonzero(b.disp == 1):
        for k in range(i - 1, max(i - 6, -1), -1):
            if b.c[k] < b.o[k]: out.append((i, b.l[k], b.h[k])); break
    return out

def order_block(b):
    return [(i, hi, lo - BUF * b.atr[i]) for i, lo, hi in ob_list(b) if b.c[i] > hi]

def breaker(b):
    """Bearish order block; an old low is swept; then a close above the block."""
    out = []; lk = last_known(swings(b.l, SWING, False), SWING, b.n)
    for i, lo, hi in ob_list(b.flip()):
        bot, top = -hi, -lo
        if lk[i] < 0: continue
        up = np.flatnonzero(b.c[i + 1:i + 1 + LOOK] > top)
        if not len(up): continue
        j = i + 1 + up[0]
        if b.l[i:j + 1].min() < b.l[lk[i]]: out.append((j, top, bot - BUF * b.atr[j]))
    return out

def turtle(b):
    out = []
    for s, lev in sweeps(b):
        back = np.flatnonzero(b.c[s:s + 5] > lev)
        if len(back):
            t = s + back[0]; out.append((t, np.nan, b.l[s:t + 1].min() - BUF * b.atr[t]))
    return out

def judas(b):
    """Asian low (20:00-02:00 NY) taken 02:00-05:00, then a close back inside
    and above the last short-term high, by 10:00."""
    out = []; sh = last_known(swings(b.h, SWING_S, True), SWING_S, b.n)
    starts = np.flatnonzero(np.r_[True, np.diff(b.dayid) != 0]); ends = np.r_[starts[1:], b.n]
    for a, z in zip(starts, ends):
        H = b.hour[a:z]; asia = np.flatnonzero((H >= 20) | (H < 2))
        lon = np.flatnonzero((H >= 2) & (H < 5)); end = np.flatnonzero((H >= 2) & (H < 10))
        if len(asia) < 12 or not len(lon): continue
        low = b.l[a + asia].min(); brk = lon[b.l[a + lon] < low]
        if not len(brk): continue
        for t in range(a + brk[0], a + end[-1] + 1):
            if b.c[t] > low and sh[t] >= 0 and b.c[t] > b.h[sh[t]]:
                out.append((t, np.nan, b.l[a + brk[0]:t + 1].min() - BUF * b.atr[t])); break
    return out

def mss_list(b):
    out = []; sh = last_known(swings(b.h, SWING_S, True), SWING_S, b.n); seen = set()
    for s, lev in sweeps(b):
        for t in range(s, min(s + 20, b.n)):
            if b.disp[t] == 1 and sh[t] >= 0 and b.c[t] > b.h[sh[t]]:
                if t not in seen: seen.add(t); out.append((t, b.l[s:t + 1].min()))
                break
    return out

def mss(b):
    return [(t, np.nan, lo - BUF * b.atr[t]) for t, lo in mss_list(b)]

def ote(b):
    out = []
    for p in swings(b.h, SWING_S, True):
        i = p + SWING_S
        if p < 20 or i >= b.n: continue
        q = p - 20 + int(np.argmin(b.l[p - 20:p + 1])); leg = b.h[p] - b.l[q]
        if not leg >= 3 * b.atr[i] or not (b.disp[q:p + 1] == 1).any(): continue
        L = b.h[p] - 0.705 * leg
        if b.l[p:i + 1].min() > L: out.append((i, L, b.l[q] - BUF * b.atr[i]))
    return out

def cisd(b):
    out = []; dn = b.c < b.o; run = 0
    for i in range(1, b.n - 1):
        run = run + 1 if dn[i - 1] else 0
        if run >= 3 and b.c[i] > b.o[i - run] and \
           b.c[i] - b.o[i] >= np.mean(b.o[i - run:i] - b.c[i - run:i]) and b.c[i + 1] > b.o[i - run]:
            out.append((i + 1, np.nan, b.l[i:i + 2].min() - BUF * b.atr[i + 1]))
    return out

def _sweep_gap(b, hours, bias, lookback):
    sw = sweeps(b); sb = np.array([s for s, _ in sw]); out = []
    for i, lo, hi in fvg_list(b):
        if b.hour[i] not in hours or bias[i] != 1: continue
        k = np.searchsorted(sb, i, "right") - 1
        if k >= 0 and i - sb[k] <= lookback:
            out.append((i, (lo + hi) / 2, b.l[sb[k]:i + 1].min() - BUF * b.atr[i]))
    return out

def silver_bullet(b, bias):
    """Sweep, then a gap formed in 03-04, 10-11 or 14-15 NY, with the daily bias."""
    return _sweep_gap(b, (3, 10, 14), bias, 8)

def model_2022(b, bias):
    """Sweep > structure shift with a strong move > its gap, in a kill zone, with bias."""
    gaps = {i: (lo, hi) for i, lo, hi in fvg_list(b)}; out = []
    for t, lo in mss_list(b):
        i = t + 1
        if i in gaps and b.hour[i] in KZ and bias[i] == 1:
            out.append((i, sum(gaps[i]) / 2, min(lo, b.l[i]) - BUF * b.atr[i]))
    return out

KZ = (2, 3, 4, 7, 8, 9)
SETUPS = dict([("Fair value gap", fvg), ("Inverse FVG", ifvg), ("Order block", order_block),
               ("Breaker block", breaker), ("Turtle Soup", turtle), ("Judas swing", judas),
               ("Structure shift", mss), ("Optimal entry", ote), ("CISD", cisd),
               ("Silver Bullet", silver_bullet), ("2022 model", model_2022)])


def daily_bias(b):
    """+1/-1: direction of the last daily close beyond a confirmed daily swing (2 days
    either side). Uses finished days only."""
    g = b.df.groupby(b.dayid); H, L, C = g.high.max().to_numpy(), g.low.min().to_numpy(), g.close.last().to_numpy()
    n = len(C); sh, sl = last_known(swings(H, 2, True), 2, n), last_known(swings(L, 2, False), 2, n)
    d = np.zeros(n, int)
    for i in range(1, n):
        d[i] = d[i - 1]
        if sh[i] >= 0 and C[i] > H[sh[i]]: d[i] = 1
        elif sl[i] >= 0 and C[i] < L[sl[i]]: d[i] = -1
    return np.r_[0, d[:-1]][b.dayid]


def simulate(b, i, d, lim, stop, rr, fine=None):
    """Outcome in R before costs, and the risk in price. nan = no trade.
    fine: optional 1-minute Bars used to decide fills, stops and targets."""
    N = len(i); f, m = (b, 1) if fine is None else (fine, round((b.df.index[1:] - b.df.index[:-1]).min().total_seconds() / 60))
    first = np.arange(b.n) + 1 if fine is None else fine.df.index.searchsorted(b.df.index + pd.Timedelta(minutes=m))
    P, risk = np.full((N, len(rr)), np.nan), np.full(N, np.nan); step = N if fine is None else 4000
    for a in range(0, N, max(step, 1)):
        k = slice(a, a + step)
        P[k], risk[k] = _simulate(b, f, first, WAIT * m, HOLD * m, i[k], d[k], lim[k], stop[k], rr)
    return P, risk


def _simulate(b, f, first, wait, hold, i, d, lim, stop, rr):
    i, d = np.asarray(i, int), np.asarray(d, int); N = len(i)
    P = np.full((N, len(rr)), np.nan); price = np.full(N, np.nan); e = first[i].copy()
    ok = e + wait + hold + 1 < f.n; mk = np.isnan(lim); price[ok & mk] = f.o[e[ok & mk]]
    k = np.flatnonzero(ok & ~mk)
    if len(k):
        w = e[k][:, None] + np.arange(wait); dk = d[k][:, None]
        touch = np.where(dk == 1, f.l[w] <= lim[k][:, None], f.h[w] >= lim[k][:, None])
        y = touch.any(1); e[k] += touch.argmax(1); price[k[y]] = lim[k[y]]
    risk = d * (price - stop)
    with np.errstate(invalid="ignore"):
        k = np.flatnonzero(ok & ~np.isnan(price) & (risk >= MIN_STOP * b.atr[i]))
    if not len(k): return P, np.full(N, np.nan)
    w = e[k][:, None] + np.arange(hold); dk = d[k][:, None]
    lo = np.where(dk == 1, f.l[w], -f.h[w]); hi = np.where(dk == 1, f.h[w], -f.l[w])
    en, st, rk = d[k] * price[k], d[k] * stop[k], risk[k]
    sh = lo <= st[:, None]; s = np.where(sh.any(1), sh.argmax(1), hold)
    r = np.arange(len(k)); op = d[k] * f.o[w[r, np.minimum(s, hold - 1)]]
    gap = np.where(s > 0, np.minimum(op, st), st)                  # gap through the stop: worse fill
    for m, R in enumerate(rr):
        th = hi >= (en + R * rk)[:, None]; th[:, 0] &= mk[k]       # target cannot count on a limit's fill bar
        t = np.where(th.any(1), th.argmax(1), hold)
        last = (d[k] * f.c[w[:, -1]] - en) / rk
        P[k, m] = np.where((s < hold) & (s <= t), (gap - en) / rk, np.where(t < hold, R, last))
    rk2 = np.full(N, np.nan); rk2[k] = rk
    return P, rk2


def cmean(x, g):
    """Mean and its standard error, treating all trades of one day as one observation."""
    x, g = np.asarray(x), np.asarray(g); m = x.mean(); s = pd.Series(x - m).groupby(g).sum()
    return m, np.sqrt((s ** 2).sum()) / len(x)


def signals(b, name):
    bias = daily_bias(b); rows = []
    for d, m in ((1, b), (-1, b.flip())):
        f = SETUPS[name]; r = f(m, d * bias) if name in ("Silver Bullet", "2022 model") else f(m)
        rows += [(i, d, d * L, d * st) for i, L, st in r if i > ATR_N + 1]
    rows.sort(); a = np.array(rows, float).reshape(-1, 4)
    return a[:, 0].astype(int), a[:, 1].astype(int), a[:, 2], a[:, 3]


def control(b, i, d, lim, stop, rng):
    """Random bars, same NY hour and year, same direction, same distances in ATR."""
    key = b.year * 100 + b.hour; order = np.argsort(key, kind="stable"); ks = key[order]
    a, z = np.searchsorted(ks, key[i], "left"), np.searchsorted(ks, key[i], "right")
    i, d, a, z = (np.repeat(v, DRAWS) for v in (i, d, a, z)); lim, stop = np.repeat(lim, DRAWS), np.repeat(stop, DRAWS)
    j = np.maximum(order[a + (rng.random(len(i)) * (z - a)).astype(int)], ATR_N + 2)
    sc = b.atr[j] / b.atr[i]
    return j, d, b.c[j] + (lim - b.c[i]) * sc, b.c[j] + (stop - b.c[i]) * sc


def run(b, sym, fine=None, only=None):
    rng = np.random.default_rng(7); cut = b.df.index[0] + SPLIT * (b.df.index[-1] - b.df.index[0])
    late = np.asarray(b.df.index >= cut); bias = daily_bias(b)
    sh, sl = last_known(swings(b.h, SWING, True), SWING, b.n), last_known(swings(b.l, SWING, False), SWING, b.n)
    mid = np.where((sh >= 0) & (sl >= 0), (b.h[sh] + b.l[sl]) / 2, np.nan)
    print(f"{sym}: {b.n} bars, {b.df.index[0].date()} to {b.df.index[-1].date()}, final check from {cut.date()}")
    print("R per trade. gross/net = before/after cost. rand = random entries, gross. edge = gross - rand.")
    res, filt, allrand = [], [], []
    for name in only or SETUPS:
        i, d, lim, stop = signals(b, name)
        P, rk = simulate(b, i, d, lim, stop, TARGETS, fine)
        ci = control(b, i, d, lim, stop, rng); Q, _ = simulate(b, *ci, TARGETS, fine)
        ok, okq = ~np.isnan(P[:, 0]), ~np.isnan(Q[:, 0]); cost = cost_px(sym, b.c[i]) / rk
        for m, R in enumerate(TARGETS):
            row = dict(setup=name, target=f"{R}:1", trades=int(ok.sum()))
            g, se = cmean(P[ok, m], b.dayid[i[ok]]); q, sq = cmean(Q[okq, m], b.dayid[ci[0][okq]])
            row |= dict(win=(P[ok, m] > 0).mean(), rand_win=(Q[okq, m] > 0).mean(), gross=g, rand=q, edge=g - q,
                        z=(g - q) / np.hypot(se, sq), net=(P[ok, m] - cost[ok]).mean())
            for tag, s, sc in (("look", ok & ~late[i], okq & ~late[ci[0]]), ("final", ok & late[i], okq & late[ci[0]])):
                row[f"edge_{tag}"] = P[s, m].mean() - Q[sc, m].mean(); row[f"net_{tag}"] = (P[s, m] - cost[s]).mean()
            row["PASS"] = "PASS" if (row["z"] >= Z_PASS and min(row["net_look"], row["net_final"],
                                     row["edge_look"], row["edge_final"]) > 0) else "-"
            res.append(row)
        px = np.where(np.isnan(lim), b.c[i], lim)
        filt.append(pd.DataFrame(dict(setup=name, r=P[:, 1], net=P[:, 1] - cost, day=b.dayid[i], kz=np.isin(b.hour[i], KZ),
                                      bias=bias[i] == d, pd=d * (mid[i] - px) > 0))[ok])
        allrand.append(Q[okq])
    pd.set_option("display.width", 250, "display.max_columns", 40)
    print(pd.DataFrame(res).round(3).to_string(index=False))
    a = np.vstack(allrand); print("All random entries, gross R at 1:1, 2:1, 3:1:", a.mean(0).round(3))
    if only: return
    f = pd.concat([x for x, n in zip(filt, SETUPS) if n not in ("Silver Bullet", "2022 model")])
    print("\nFilters, nine unfiltered setups pooled, 2:1 target (z = with vs without)")
    f["all3"] = f.kz & f.bias & f["pd"]
    for c, lab in (("kz", "Kill zone hours"), ("bias", "With daily bias"), ("pd", "Discount buy / premium sell"), ("all3", "All three together")):
        y, n = f[f[c]], f[~f[c]]; (a1, s1), (a2, s2) = cmean(y.r, y.day), cmean(n.r, n.day)
        print(f"  {lab:28s} with {a1:+.3f} (n={len(y)}, net {y.net.mean():+.3f})  without {a2:+.3f} (n={len(n)})  z={(a1 - a2) / np.hypot(s1, s2):+.1f}")
    fl = pd.DataFrame(res); print("\nPasses:", fl.loc[fl.PASS == "PASS", ["setup", "target"]].values.tolist() or "none")


def selftest():
    def mk(rows, start="2024-01-10 12:00"):
        ix = pd.date_range(start, periods=len(rows), freq="15min", tz="UTC")
        return Bars(pd.DataFrame(rows, index=ix, columns=["open", "high", "low", "close"], dtype=float))
    flat = [(100, 100.5, 99.5, 100)] * 30
    b = mk(flat + [(100, 103, 100, 103), (103, 104, 102, 103.5)] + [(103, 103.5, 102.5, 103)] * 200)
    assert fvg_list(b) == [(31, 100.5, 102.0)], fvg_list(b)
    assert [x[:2] for x in fvg(b)] == [(31, 101.25)]
    b = mk(flat + [(100.3, 100.4, 99.6, 99.8), (100, 103, 100, 103)] + [(103, 103.5, 102.5, 103)] * 200)
    assert ob_list(b) == [(31, 99.6, 100.4)]
    m = mk([tuple(-np.array(r)[[0, 2, 1, 3]]) for r in flat] + [(-100, -100, -103, -103), (-103, -102, -104, -103.5)] + [(-103, -102.5, -103.5, -103)] * 200)
    assert fvg_list(m.flip()) == [(31, 100.5, 102.0)]               # mirrored short = long
    dip = [(100, 100.5, 98, 100)]                                    # swing low at 98
    b = mk(flat + dip + flat + [(100, 100.2, 97, 97.5), (97.5, 99, 97.2, 98.5)] + flat * 6)
    # (the flat stretches also hold tied lows, so look for the one that matters)
    assert (61, 98.0) in sweeps(b) and any(x[0] == 62 and x[2] < 97 for x in turtle(b))
    run3 = [(100, 100.1, 99, 99.2), (99.2, 99.3, 98.4, 98.6), (98.6, 98.7, 97.9, 98), (98, 100.9, 97.8, 100.8), (100.8, 101, 100.5, 100.9)]
    b = mk([(100, 100.5, 99.5, 100.1)] * 30 + run3 + [(101, 101.5, 100.5, 101.2)] * 200)
    assert cisd(b)[0][0] == 34, cisd(b)
    # Simulation: known win, loss, same-bar tie = loss, gap through the stop, unfilled limit
    tail = [(100, 100.5, 99.5, 100)] * 200; nan = np.array([np.nan]); one = lambda b, L, st: simulate(b, [29], [1], L, np.array([st]), (2,))[0][0, 0]
    assert one(mk(flat + [(100, 103, 99.5, 102)] + tail), nan, 99.0) == 2
    assert one(mk(flat + [(100, 100.5, 98, 99)] + tail), nan, 99.0) == -1
    assert one(mk(flat + [(100, 103, 98, 99)] + tail), nan, 99.0) == -1
    assert one(mk(flat + [(100, 100.5, 99.5, 100), (97, 97.5, 96, 97)] + tail), nan, 99.0) == -3
    assert np.isnan(one(mk(flat + tail), np.array([95.0]), 94.0))
    # 1-minute fills: target first, then stop, inside one 15-minute candle = win
    b = mk(flat + [(100, 103, 98, 99)] + tail); ix = pd.date_range(b.df.index[0], periods=b.n * 15, freq="1min")
    m1 = np.tile([100, 100.2, 99.8, 100.0], (b.n * 15, 1)); m1[453] = (100, 103, 100, 102); m1[458] = (100, 100, 98, 99)
    g = lambda: simulate(b, [29], [1], nan, np.array([99.0]), (2,), Bars(pd.DataFrame(m1, index=ix, columns=["open", "high", "low", "close"])))[0][0, 0]
    assert g() == 2
    m1[451] = (100, 100, 98, 99); assert g() == -1
    # Nothing may change when the future changes
    rng = np.random.default_rng(3); c = 100 + np.cumsum(rng.standard_t(3, 6000)) * .05; o = np.r_[100, c[:-1]]
    rows = np.c_[o, np.maximum(o, c) + rng.random(6000) * .05, np.minimum(o, c) - rng.random(6000) * .05, c]
    A, B = mk(rows), mk(rows[:4000])
    for n in SETUPS:
        x, y = signals(A, n), signals(B, n); k, j = x[0] < 3990, y[0] < 3990
        assert k.sum() == j.sum() and all(np.allclose(u[k], v[j], equal_nan=True) for u, v in zip(x, y)), n
        print(f"  {n:16s} {len(x[0])} signals on random data, no look-ahead")
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1] == "--selftest": selftest()
    else:
        D, sym = sys.argv[1:3]; fine = Bars(pd.read_pickle(f"{D}/{sym}_1m.pkl")) if len(sys.argv) > 3 else None
        if "--five" in sys.argv:
            q = fine.df.resample("5min").agg(dict(open="first", high="max", low="min", close="last")).dropna()
            run(Bars(q), sym, fine, ("Silver Bullet", "2022 model"))
        else: run(Bars(pd.read_pickle(f"{D}/{sym}.pkl")), sym, fine)
