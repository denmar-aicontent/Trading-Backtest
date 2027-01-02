"""The user's sessions of 2027-01-01, used as killzones and for session highs and lows. Sydney is removed.
python3 sessions_test.py DATA_DIR OLD_GOLD_DIR OLD_FX_DIR [--ny=SUMMER,WINTER] [--asia=trade] [--check]

  Current rule (the user, after seeing the Asia results): no orders in Asia, only its high and low are marked. --asia=trade is the version before.
  Asia 20:00-00:00, London 02:00-05:00, New York time. New York session: 07:00-10:00 when New York is on UTC-4 (summer) and
  08:00-11:00 on UTC-5 (winter), the user's correction. --ny=8,8 is the first run, before the correction. --ny=8,7 is the reverse,
  one fixed moment in UTC all year, for information. Orders are placed and filled inside one of them and
  cancelled at its end. Before: killzones 02:00-05:00 and 07:00-10:00, and full Sydney, Asia, London and New York sessions for highs and lows.
Everything else is unchanged from criteria_test.py, backtest.py and bos_fvg.py. Fixed before the run:
  Pivot 50       : discount / premium filter and sweep as in criteria_test.py.
  Session Retest : session highs and lows come from these three windows, and it is now killzone only.
  BOS FVG        : the user's rules as tested, and the direct entry for comparison.
  An order placed from 02:00 to 03:00 now lives to 05:00. In criteria_test.py it still ended at 04:00, the old Asia end.
PASS as before: all data pooled, net and edge over random above 0, both z >= 1.96, net above 0 in 2009-2017 and 2018-2026.
All of this data was used before, and results per session are for information: picking the best one afterwards would be fitting."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, backtest as B, criteria_test as C, bos_fvg as F

KZ = ((1200, 1440),) * ("--asia=trade" in sys.argv) + ((120, 300), (420, 600)); NAME = {"Asia": (20, 24), "London": (2, 5), "New York": (7, 11)}; NY = tuple(int(x) for x in next((a[5:] for a in sys.argv if a.startswith("--ny=")), "7,8").split(","))
C.KZ = F.KZ = KZ; B.SESS = {"Asia": (20, 24), "London": (26, 29), "New York": (31, 34)}; _cancel = B.Market.cancel
B.Market.cancel = lambda M, p: F.window(M, p, 1) if any(a <= M.mod[p] < b for a, b in KZ) else _cancel(M, p)
_init = B.Market.__init__


def init(M, D, sym):
    """Relabels the clock so that the New York session always reads 07:00-10:00. An 08:00 start: 08:00-11:00 reads as 07:00-10:00, and 07:00-08:00 as 10:00-11:00."""
    _init(M, D, sym); summer = np.array([x == 4 for x in -(M.ny.tz_localize(None) - M.ny.tz_convert("UTC").tz_localize(None)).total_seconds() / 3600]); late = np.where(summer, NY[0], NY[1]) == 8; x = M.mod.copy()
    M.mod = np.where(late & (x >= 480) & (x < 660), x - 60, np.where(late & (x >= 420) & (x < 480), x + 180, x)); k = np.flatnonzero((M.mod >= 420) & (M.mod < 600))
    for z in [z for z in M.sess if z[1] == "New York"]: del M.sess[z]
    for q in pd.DataFrame(dict(d=M.day[k], i=k, h=M.d.high.to_numpy()[k], l=M.d.low.to_numpy()[k])).groupby("d").agg(i=("i", "max"), h=("h", "max"), l=("l", "min")).itertuples(): M.sess[(q.Index, "New York")] = (q.i + 1, q.h, q.l)


B.Market.__init__ = init
GROUPS = ("Pivot 50", "Session Retest", "BOS FVG", "BOS FVG direct entry")


def one(a):
    D, sym, nm = a; M = B.Market(D, sym); T, Q = [], []
    def add(g, t, q): T.append(t.assign(g=g, mk=nm)); Q.append(q.assign(g=g, mk=nm))
    for g, zone, k in ((GROUPS[0], 1, "P"), (GROUPS[1], 0, "S")):
        C.G.update(bias=0, zone=zone, kz=1); t, q, _ = B.trades(M, np.random.default_rng(11), 50); add(g, t[t.strategy.str[0] == k], q[q.strategy.str[0] == k].assign(hour=lambda x: x.n.map(t.hour)))
    for g, d in ((GROUPS[2], 0), (GROUPS[3], 1)):
        t, q, _ = F.trades(M, {**F.BASE, "DIRECT": d}, np.random.default_rng(11), 50); add(g, t, q)
    return pd.concat(T), pd.concat(Q)


if __name__ == "__main__":
    D, O, X = sys.argv[1:4]
    if "--check" in sys.argv:
        C.G.update(bias=0, zone=1, kz=1); M = B.Market(D, "XAUUSD"); _, p, s = B.signals(M, 1); r = [(str(M.ny[x["place"]])[:16], str(M.ny[x["fill"]])[:16], round(x["lim"], 2), round(x["stop"], 2)) for x in p if str(M.ny[x["place"]])[:10] == "2026-07-01"]
        assert r == [("2026-07-01 04:00", "2026-07-01 04:11", 3969.15, 3959.4)]; print("Pivot 50 trade 1 still qualifies:", r[0][:2]); print("Session Retest orders on 1 July:", [(str(M.ny[x["place"]])[11:16], round(x["level"], 2)) for x in s if str(M.ny[x["place"]])[:10] == "2026-07-01"])
        b = F.signals(M, 1, F.BASE)[1]
        for x in p + s + b:
            z = [i for i, (a, e) in enumerate(KZ) if a <= M.mod[x["place"]] < e]; assert z; assert x["fill"] < 0 or M.day[x["fill"]] == M.day[x["place"]] and KZ[z[0]][0] <= M.mod[x["fill"]] < KZ[z[0]][1]
        print("every order and fill is inside one session:", len(p), len(s), len(b)); d = M.d; q = M.sess[(M.day[np.flatnonzero(M.ny >= pd.Timestamp("2026-07-01 03:00", tz="America/New_York"))[0]], "Asia")]; v = d[(M.ny >= pd.Timestamp("2026-06-30 20:00", tz="America/New_York")) & (M.ny < pd.Timestamp("2026-07-01 00:00", tz="America/New_York"))]; assert q[1:] == (v.high.max(), v.low.min()); print("Asia range is 20:00-00:00"); k = (M.mod >= 420) & (M.mod < 600); [print("New York session", m, sorted(set(M.hour[k & (M.ny.month == n)]))) for m, n in (("January", 1), ("July", 7))]
        import tempfile; td = tempfile.mkdtemp(); M.d.iloc[:len(M.d) // 2].to_pickle(f"{td}/XAUUSD_1m.pkl"); M2 = B.Market(td, "XAUUSD"); c = len(M2.utc) - 20000; k = lambda Y: [{(x["place"], x["fill"], round(x["lim"], 4)) for x in v if x["place"] < c} for v in (*B.signals(Y, 1)[1:], F.signals(Y, 1, F.BASE)[1])]; assert k(M) == k(M2); print("no look-ahead"); sys.exit()
    J = [(D, "XAUUSD", "gold"), (D, "EURUSD", "currencies"), (O, "XAUUSD", "gold"), (D, "GBPUSD", "currencies"), (D, "USDJPY", "currencies"), (D, "AUDUSD", "currencies")] + [(X, s, "currencies") for s in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD")]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
    T, Q = (pd.concat([r[i] for r in R], ignore_index=True) for i in (0, 1)); pd.set_option("display.width", 220, "display.max_columns", 30); cut = pd.Timestamp("2018-01-01", tz="America/New_York"); print("first60/last40 columns mean 2009-2017 and 2018-2026")
    for g in GROUPS:
        t, q = T[T.g == g], Q[Q.g == g]; rows = [B.line("ALL", t, q, cut)] + [B.line(m, t[t.mk == m], q[q.mk == m], cut) for m in ("gold", "currencies")]; p = rows[0]
        for n, (a, b) in NAME.items(): x = t[(t.hour >= a) & (t.hour < b)]; rows.append(dict(group=n, trades=len(x), win=(x.all3 >= 2.99).mean(), gross=x.gross.mean(), net=x.net.mean(), stop_pips=x.pips.median(), **(dict(z_net=x.net.mean() / B.cm(x.net, x.day)[1]) if len(x) > 4 else {})))
        print(f"\n{g}:", "PASS" if min(p.get("z_net", 0), p.get("z_edge", 0)) >= 1.96 and min(p["first60"], p["last40"]) > 0 else "NOT PASSED"); print(pd.DataFrame(rows).drop(columns="net_all_at_3").round(3).to_string(index=False))
    print("\nPivot 50 trades per year:", T[T.g == GROUPS[0]].groupby("year").size().to_dict()); print("Pivot 50 stops over 50 pips:", int((T[T.g == GROUPS[0]].pips > 50).sum()))
