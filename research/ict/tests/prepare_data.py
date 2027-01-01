"""Build 15-minute bars for ict_tests.py.  Usage: python3 prepare_data.py DIR

DIR/hist/  HistData.com 1-minute ASCII zips, named SYMBOL_*.zip: EURUSD, XAUUSD, and optionally
           GBPUSD, USDJPY, AUDUSD, XAGUSD
DIR/btc/   data.binance.vision BTCUSDT 15m monthly spot zips
DIR/btc1/  the same, 1m
DIR/eth/   ETHUSDT 5m (optional; saved as ETHUSD_1m.pkl, enough for 1h and 4h charts)
Writes <SYMBOL>.pkl (15-minute) and <SYMBOL>_1m.pkl.
Prices are not stored in this repository: download them from those sites.

HistData says its clock is fixed EST. Checked against Dukascopy and Yahoo it is
New York time up to 2018 and London time minus five hours from 2019. The two differ only in
the weeks when the US and UK have changed clocks on different dates: Sunday opens and the 08:30
New York news jump line up this way. Using the stated clock would put every summer kill zone one hour off.
February-July 2023 has missing daytime hours in both files and is left out.
"""
import glob, io, sys, zipfile
import pandas as pd

D = sys.argv[1]
OHLC = ["open", "high", "low", "close"]

def rows(f, **k):
    z = zipfile.ZipFile(f); n = [x for x in z.namelist() if x.endswith(".csv")][0]
    return pd.read_csv(io.BytesIO(z.read(n)), header=None, low_memory=False, **k)

for s in [x for x in ("EURUSD", "XAUUSD", "GBPUSD", "USDJPY", "AUDUSD", "XAGUSD") if glob.glob(f"{D}/hist/{x}_*.zip")]:
    m = pd.concat([rows(f, sep=";") for f in glob.glob(f"{D}/hist/{s}_*.zip")])
    t = pd.DatetimeIndex(pd.to_datetime(m[0], format="%Y%m%d %H%M%S")); q = dict(ambiguous="NaT", nonexistent="NaT")
    ny, uk = t.tz_localize("America/New_York", **q).tz_convert("UTC"), (t + pd.Timedelta(hours=5)).tz_localize("Europe/London", **q).tz_convert("UTC")
    m.index = ny.where(t < "2019-01-01", uk)
    m = m[m.index.notna()].iloc[:, 1:5].set_axis(OHLC, axis=1)
    m = m[~m.index.duplicated()].sort_index()
    k = (m.index < "2023-02-01") | (m.index >= "2023-08-01"); m[k].to_pickle(f"{D}/{s}_1m.pkl")
    q = m.resample("15min").agg(dict(open="first", high="max", low="min", close="last")).dropna()
    q = q[(q.index < "2023-02-01") | (q.index >= "2023-08-01")]
    q.to_pickle(f"{D}/{s}.pkl"); print(s, len(q), q.index[0], q.index[-1])

for sub, out in (("btc", "BTCUSD"), ("btc1", "BTCUSD_1m"), ("eth", "ETHUSD_1m")):  # eth holds 5m files
    if not glob.glob(f"{D}/{sub}/*.zip"): continue
    x = pd.concat([rows(f).iloc[:, :5] for f in glob.glob(f"{D}/{sub}/*.zip")]).apply(pd.to_numeric, errors="coerce").dropna()
    x.index = pd.to_datetime(x[0].where(x[0] < 1e14, x[0] / 1000), unit="ms", utc=True)  # newer files use microseconds
    x = x.iloc[:, 1:].set_axis(OHLC, axis=1); x = x[~x.index.duplicated()].sort_index()
    x.to_pickle(f"{D}/{out}.pkl"); print(out, len(x), x.index[0], x.index[-1])
