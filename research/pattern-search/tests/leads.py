"""Detector checks and a closer look at the best leads. Written AFTER seeing the search results, so it explains them, it does not prove them.
Usage: python3 leads.py DATA_DIR"""
import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import numpy as np, pandas as pd, pattern_search as p
T=p.T
# known-answer fixtures: piecewise-linear closes
def mk(pts,start=100.,tf='4h'):
    c=[start]*60
    for v,n in pts: c+=list(np.linspace(c[-1],v,n+1)[1:])
    c=np.array(c,float); o=np.r_[c[0],c[:-1]]
    return T.Bars(pd.DataFrame(np.c_[o,np.maximum(o,c)+.2,np.minimum(o,c)-.2,c],index=pd.date_range('2022-01-03',periods=len(c),freq=tf,tz='UTC'),columns=['open','high','low','close']))
def hits(b,n): return np.flatnonzero(p.locations(b)[n]).tolist()
print('double bottom (break expected after bar 108):',hits(mk([(90,15),(96,12),(90,12),(99,15),(99,20)]),'R: double bottom break'))
print('second low much lower (expect none):',hits(mk([(90,15),(96,12),(84,16),(99,20),(99,20)]),'R: double bottom break'))
print('inverse H&S:',hits(mk([(92,12),(96,10),(87,14),(96,14),(92,10),(100,16),(100,20)]),'R: inverse H&S break'))
up=[(100+i*.1,1) for i in range(1,251)]
print('bull flag after uptrend, bars total',60+250+12+8+12+10,':',hits(mk(up+[(140,12),(136,8),(146,12),(146,10)]),'C: bull flag break'))
D=sys.argv[1]; data={s:p.collect(D,s) for s in p.SYMS}
for key in [('1h','P: to EMA 20','engulfing','7am-12pm NY'),('1h','P: to EMA 20','any candle','7am-12pm NY'),('1h','P: to EMA 20','engulfing','none'),('1h','P: into fair value gap','strong candle','none'),('1h','R: sweep of old low','engulfing','7am-12pm NY'),('4h','R: double bottom break','any candle','none'),('1h','R: double bottom break','any candle','none'),('4h','C: 20-candle breakout','any candle','none')]:
    print('\n',key)
    al=[np.concatenate(x) for x in zip(*(data[s][key] for s in p.SYMS))]
    for sc,v in [('ALL',al)]+[(s,data[s][key]) for s in p.SYMS]:
        print(f'  {sc:7s}',' | '.join(f"{n}: n={r['n']} win={r['win']:.2f} edge={r['edge']:+.2f} z={r['z']:.1f} net={r['net']:+.2f}" for n,s_ in (('search',[0]),('check',[1]),('confirm',[2]),('all',[0,1,2])) for r in [dict(dict(win=np.nan,edge=np.nan),**p.stat(v,s_))]))
    print('   targets all data net 1:1,2:1,3:1',[round(p.stat(al,[0,1,2],t)['net'],3) for t in (0,1,2)])
