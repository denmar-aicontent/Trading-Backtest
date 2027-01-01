"""Test which market behaviours hold across forex, gold and crypto.

Usage: python3 -I market_tests.py DATA_DIR
DATA_DIR holds Yahoo Finance v8 chart JSON, named <symbol>.json (daily)
and h_<symbol>.json (hourly). Signals use data up to the prior close only.
"""
import json, sys
import numpy as np, pandas as pd

D = sys.argv[1]
SYMS = ["EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "GC=F", "BTC-USD", "ETH-USD"]
COST = {"EURUSD=X": 1, "GBPUSD=X": 1.5, "USDJPY=X": 1.5, "AUDUSD=X": 1.5,
        "GC=F": 2, "BTC-USD": 10, "ETH-USD": 10}  # assumed cost per side, basis points

def load(name):
    r = json.load(open(f"{D}/{name}.json"))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    df = pd.DataFrame({k: q[k] for k in ("open", "high", "low", "close")},
                      index=pd.to_datetime(r["timestamp"], unit="s", utc=True)).astype(float)
    return df.dropna()

def daily(s):
    d = load(s)
    if not s.endswith("-USD"):
        d = d[d.index.tz_convert("Europe/London").dayofweek < 5]
    r = d.close.pct_change()
    # Single-print errors: a >4% move in FX that reverses the next day
    if "=X" in s:
        bad = (r.abs() > .04) & ((r + r.shift(-1)).abs() < .3 * r.abs())
        print(f"{s}: removed {bad.sum()} suspected bad prints")
        d = d[~bad]
    return d

def stats(r, ann):
    r = r.dropna(); eq = (1 + r).cumprod()
    return dict(CAGR=eq.iloc[-1] ** (ann / len(r)) - 1, vol=r.std() * ann ** .5,
                sharpe=r.mean() / r.std() * ann ** .5, maxDD=(eq / eq.cummax() - 1).min())

def main():
    px = {s: daily(s) for s in SYMS}
    desc, trend, brk, stops = [], [], [], []
    for s, d in px.items():
        ann = 365 if s.endswith("-USD") else 252
        r = d.close.pct_change().dropna()
        z = (r - r.mean()) / r.std()
        desc.append(dict(sym=s, start=str(d.index[0].date()), end=str(d.index[-1].date()), days=len(r),
            annvol=r.std() * ann ** .5, annvol_last1y=r[-ann:].std() * ann ** .5,
            kurt=r.kurt(), skew=r.skew(), worst=r.min(), best=r.max(),
            over4sd_per_10k=(z.abs() > 4).mean() * 1e4,
            ac1_ret=r.autocorr(1),
            ac_abs_1to20=np.mean([r.abs().autocorr(k) for k in range(1, 21)]),
            maxDD=(d.close / d.close.cummax() - 1).min()))
        c = COST[s] / 1e4
        for name, sig in {
            "TSMOM 12m": np.sign(d.close.pct_change(ann)),
            "TSMOM 3m": np.sign(d.close.pct_change(ann // 4)),
            "TSMOM 1m": np.sign(d.close.pct_change(ann // 12)),
            "SMA 50/200": np.sign(d.close.rolling(50).mean() - d.close.rolling(200).mean()),
        }.items():
            pos = sig.shift(1); start = d.index[ann + 1]
            net = (pos * d.close.pct_change() - pos.diff().abs() * c)[start:]
            gross = (pos * d.close.pct_change())[start:]
            st = stats(net, ann); h = len(net.dropna()) // 2
            trend.append(dict(sym=s, rule=name, **st, gross_sharpe=stats(gross, ann)["sharpe"],
                half1=stats(net.dropna()[:h], ann)["sharpe"], half2=stats(net.dropna()[h:], ann)["sharpe"],
                hold_sharpe=stats(d.close.pct_change()[start:], ann)["sharpe"]))
        # Breakout of the prior 20-day high/low: 10-day move in breakout direction
        hi, lo = d.close.rolling(20).max().shift(1), d.close.rolling(20).min().shift(1)
        fwd = d.close.shift(-10) / d.close - 1
        up, dn = (d.close > hi) & (d.close.shift(1) <= hi.shift(1)), (d.close < lo) & (d.close.shift(1) >= lo.shift(1))
        atr = (d.high - d.low).rolling(14).mean() / d.close
        brk.append(dict(sym=s, n_up=int(up.sum()), up_win=(fwd[up] > 0).mean(), up_avg=fwd[up].mean(),
            any_day_win=(fwd.dropna() > 0).mean(), any_day_avg=fwd.mean(),
            n_dn=int(dn.sum()), dn_win=(fwd[dn] < 0).mean(), dn_avg=-fwd[dn].mean(), avg_range=atr.mean(), range_last1y=atr[-ann:].mean()))
    pd.set_option("display.width", 250, "display.max_columns", 40)
    for n, t in (("DESCRIPTIVE", desc), ("TREND RULES, NET OF ASSUMED COST", trend), ("20-DAY BREAKOUTS", brk)):
        print(f"\n== {n}"); print(pd.DataFrame(t).round(3).to_string(index=False))

    R = pd.DataFrame({s: (d.close.groupby(d.index.date).last()) for s, d in px.items()})
    R = R.dropna().pct_change().dropna()
    print("\n== DAILY RETURN CORRELATION, last 500 shared days"); print(R[-500:].corr().round(2).to_string())

    print("\n== HOURLY: mean high-low range by hour UTC, % of price (last ~2 years)")
    hh = {}
    for s in ("EURUSD=X", "GC=F", "BTC-USD"):
        h = load("h_" + s); rg = (h.high - h.low) / h.close * 100
        hh[s] = rg.groupby(h.index.hour).mean()
        if s == "BTC-USD":
            we = h.index.dayofweek >= 5
            print(f"BTC weekend hourly range {rg[we].mean():.3f} vs weekday {rg[~we].mean():.3f}")
    print(pd.DataFrame(hh).round(3).to_string())

    print("\n== POSITION SIZING: 10,000 runs of 200 trades, 45% win rate, +1.5R/-1R (expectancy +0.125R)")
    rng = np.random.default_rng(1)
    w = rng.random((10000, 200)) < .45
    for f in (.005, .01, .02, .05, .10, .20):
        eq = np.cumprod(np.where(w, 1 + 1.5 * f, 1 - f), axis=1)
        dd = 1 - (eq / np.maximum(1, np.maximum.accumulate(eq, axis=1))).min(axis=1)
        print(f"risk {f:5.1%}: median end x{np.median(eq[:, -1]):.2f}, lost money {np.mean(eq[:, -1] < 1):.0%}, "
              f"median maxDD {np.median(dd):.0%}, chance of 50% DD {np.mean(dd >= .5):.0%}")
    L = [max((len(x) for x in "".join("L" if not v else " " for v in row).split()), default=0) for row in w[:3000]]
    print("longest losing streak in 200 trades: median", np.median(L), "95th pct", np.percentile(L, 95))

main()
