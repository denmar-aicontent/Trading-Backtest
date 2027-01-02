"""Rule tested: on US jobs report days nothing is opened from 08:15 to 08:45 New York time (release at 08:30).
python3 news_rule_test.py DATA_DIR OLD_GOLD_DIR OLD_FX_DIR

FIXED BEFORE THE RUN. Current rules and sessions of sessions_test.py, all markets, 2009-2026. Days come from research/nfp/tests/releases.csv.
  Blocked : trades filled from 08:15 to 08:44 on a jobs report day, whether the order was new or already waiting.
  Compared: trades of the same strategies filled in the same half hour on other days.
  SUPPORTED if, with Pivot 50, Session Retest and BOS FVG pooled, the blocked trades lose after cost and do worse than the comparison with
  z >= 1.96 (errors grouped by day). Pivot 50 alone is shown but will be too small to judge.
  Random check: both directions at every minute of the window, stop 15 pips (gold 30), target 1:3, jobs days against the same number of other
  days. Cost 0.8 pips, and 5 pips on jobs days as an assumption for wide spreads. Slip = how far beyond the stop the exit was, from 1-minute
  opens, so real slippage can be larger.
  Also for information: trades opened before 08:15 and still open at 08:30."""
import sys, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B, sessions_test as X

DAYS = set(pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../research/nfp/tests/releases.csv")).date)


def one(a):
    D, sym, nm = a; T, _ = X.one(a); T = T[T.g != X.GROUPS[3]].copy(); M = B.Market(D, sym); side = {g: B.S(M.d, g) for g in (1, -1)}; pos = M.utc.searchsorted(pd.DatetimeIndex(pd.to_datetime(T.time, utc=True)).as_unit("ns").asi8)
    T["date"] = [str(x)[:10] for x in T.time]; T["job"] = T.date.isin(DAYS); clock = np.asarray(M.ny.hour * 60 + M.ny.minute); T["min"] = clock[pos]; op = []
    for p, r in zip(pos, T.itertuples()):                                    # still open at 08:30?
        q = p + 510 - r.min; m = side[r.sign]; e, s = r.sign * r.entry, r.sign * r.stop; op.append(bool(120 <= r.min < 495 and q < m.n and clock[q] == 510 and not (m.l[p:q] <= s).any() and not (m.h[p + 1:q] >= e + 3 * (e - s)).any()))
    T["open830"] = op; w = np.flatnonzero((clock >= 495) & (clock < 525)); dt = pd.Series(M.ny[w].strftime("%Y-%m-%d")); wd = M.ny[w].dayofweek < 5; job = dt.isin(DAYS).to_numpy(); rng = np.random.default_rng(3); oth = rng.choice(dt[~job & wd].unique(), dt[job].nunique(), replace=False); rows = []; st = (30 if sym == "XAUUSD" else 15) * M.pip
    for sel, j in ((job, 1), (dt.isin(oth).to_numpy(), 0)):
        for i, d in zip(w[sel], dt[sel]):
            for g, m in side.items(): R = B.walk(m, i, m.o[i], m.o[i] - st, 0, False)[0]; rows.append((nm, j, d, clock[i] >= 510, R, max(0., -1 - R) * st / M.pip, st / M.pip))
    return T, pd.DataFrame(rows, columns=["mk", "job", "day", "after", "R", "slip", "stop"])


if __name__ == "__main__":
    D, O, F = [x for x in sys.argv[1:] if x[0] != "-"][:3]; J = [(D, "XAUUSD", "gold"), (D, "EURUSD", "currencies"), (O, "XAUUSD", "gold"), (D, "GBPUSD", "currencies"), (D, "USDJPY", "currencies"), (D, "AUDUSD", "currencies")] + [(F, s, "currencies") for s in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD")]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); w = T["min"].between(495, 524); rows = []; cm = lambda x: B.cm(x.net, x.date) if len(x) > 1 else (x.net.mean(), np.nan)
    for g, f in [("ALL THREE", T.g.notna())] + [(g, T.g == g) for g in X.GROUPS[:3]]:
        a, b = T[f & w & T.job], T[f & w & ~T.job]; (m, s), (n, u) = cm(a), cm(b); rows.append({"strategy": g, "blocked": len(a), "win": (a.all3 >= 2.99).mean(), "net": m, "same time, other days": len(b), "win ": (b.all3 >= 2.99).mean(), "net ": n, "difference": m - n, "z": (m - n) / np.hypot(s, u), "all trades": T[f].net.mean(), "with the rule": T[f & ~(w & T.job)].net.mean(), "worst R": a.net.min()})
    p = rows[0]; print("RULE:", "SUPPORTED" if p["net"] < 0 and p["z"] <= -1.96 else "NOT SUPPORTED by this test"); print(pd.DataFrame(rows).round(3).to_string(index=False)); a = T[w & T.job & (T.g == X.GROUPS[0])]; print("\nPivot 50 trades blocked:\n", a[["time", "sym", "sign", "pips", "net"]].round(2).to_string(index=False))
    print("\nFilled before 08:15 and open at 08:30"); k = T[T.open830]; print(k.groupby(["g", "job"]).net.agg(["size", "mean", "min"]).round(3).to_string()); k0, k1 = cm(k[~k.job]), cm(k[k.job]); print("pooled: jobs days", np.round(k1, 3), "other days", np.round(k0, 3))
    print("\nRandom trades, both directions"); Q["net"] = Q.R - .8 / Q.stop; Q["net5"] = np.where(Q.job == 1, Q.R - 5 / Q.stop, np.nan); Q["slipped"] = (Q.slip > 1).where(Q.R < 0)
    print(Q.groupby(["mk", "after", "job"]).agg(trades=("R", "size"), win=("R", lambda x: (x >= 2.99).mean()), gross=("R", "mean"), net=("net", "mean"), net_5_pips=("net5", "mean"), losers_slipped_over_1_pip=("slipped", "mean"), worst=("R", "min")).round(3).to_string())
    for m in ("gold", "currencies"): v = [B.cm(Q[(Q.mk == m) & (Q.job == j)].R, Q[(Q.mk == m) & (Q.job == j)].day) for j in (1, 0)]; print(m, "gross difference, jobs - other days:", round(v[0][0] - v[1][0], 3), "z", round((v[0][0] - v[1][0]) / np.hypot(v[0][1], v[1][1]), 2), "| worst slip in pips", Q[(Q.mk == m) & (Q.job == 1)].slip.max().round(1))
