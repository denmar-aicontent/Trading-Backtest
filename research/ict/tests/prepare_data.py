"""Build 15-minute bars for ict_tests.py.  Usage: python3 prepare_data.py DIR

DIR/hist/  HistData.com 1-minute ASCII zips, named EURUSD_*.zip and XAUUSD_*.zip
DIR/btc/   data.binance.vision BTCUSDT 15m monthly spot zips
Prices are not stored in this repository: download them from those sites.

HistData says its clock is fixed EST. Checked against Dukascopy and Yahoo it is
London time minus five hours, so it shifts with UK clock changes. Using the stated
clock would put every summer kill zone one hour off.
February-July 2023 has missing daytime hours in both files and is left out.
"""
import glob, io, sys, zipfile
import pandas as pd

D = sys.argv[1]
OHLC = ["open", "high", "low", "close"]

def rows(f, **k):
    z = zipfile.ZipFile(f); n = [x for x in z.namelist() if x.endswith(".csv")][0]
    return pd.read_csv(io.BytesIO(z.read(n)), header=None, low_memory=False, **k)

for s in ("EURUSD", "XAUUSD"):
    m = pd.concat([rows(f, sep=";") for f in glob.glob(f"{D}/hist/{s}_*.zip")])
    t = pd.DatetimeIndex(pd.to_datetime(m[0], format="%Y%m%d %H%M%S") + pd.Timedelta(hours=5))
    m.index = t.tz_localize("Europe/London", ambiguous="NaT", nonexistent="NaT").tz_convert("UTC")
    m = m[m.index.notna()].iloc[:, 1:5].set_axis(OHLC, axis=1)
    m = m[~m.index.duplicated()].sort_index()
    q = m.resample("15min").agg(dict(open="first", high="max", low="min", close="last")).dropna()
    q = q[(q.index < "2023-02-01") | (q.index >= "2023-08-01")]
    q.to_pickle(f"{D}/{s}.pkl"); print(s, len(q), q.index[0], q.index[-1])

x = pd.concat([rows(f).iloc[:, :5] for f in glob.glob(f"{D}/btc/*.zip")]).apply(pd.to_numeric, errors="coerce").dropna()
x.index = pd.to_datetime(x[0].where(x[0] < 1e14, x[0] / 1000), unit="ms", utc=True)  # newer files use microseconds
x = x.iloc[:, 1:].set_axis(OHLC, axis=1); x = x[~x.index.duplicated()].sort_index()
x.to_pickle(f"{D}/BTCUSD.pkl"); print("BTCUSD", len(x), x.index[0], x.index[-1])
