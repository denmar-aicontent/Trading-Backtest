"""Every backtest trade as a spreadsheet, losers first, with the times needed to find it on a chart.
python3 export_trades.py DATA_DIR OLD_GOLD_DIR OUT.xlsx       Same rules as backtest.py; nothing is changed."""
import sys
import numpy as np, pandas as pd, backtest as B
from concurrent.futures import ProcessPoolExecutor
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

_entry = B.entry
def entry(M, m, w1, start, ready, stop_low, level, out, tag):
    n = len(out); _entry(M, m, w1, start, ready, stop_low, level, out, tag)
    if len(out) > n: out[-1].update(start=start, ready=ready)
B.entry = entry


def export(a):
    D, sym = a; M = B.Market(D, sym); T, _, _ = B.trades(M, np.random.default_rng(1), 1); ny = M.ny.tz_localize(None); H, He, Hs = M.tf["1h"]
    dp = 2 if sym == "XAUUSD" else 3 if sym == "USDJPY" else 5; sig, side = {}, {}
    for sign in (1, -1):
        side[sign], p, q = B.signals(M, sign)
        for k, v in (("Pivot 50 Reversal", p), ("Session Retest Continuation", q)):
            for r in sorted(v, key=lambda r: r["place"]): sig.setdefault((k, sign, r["fill"], round(sign * r["stop"], 6)), r)
    mid, bear = ((H.high + H.low) / 2).to_numpy(), (H.close < H.open).to_numpy(); bull = (H.close > H.open).to_numpy(); rows = []
    for t in T.itertuples():
        r = sig[(t.strategy, t.sign, t.t, round(t.stop, 6))]; m = side[t.sign]; px, st = t.sign * t.entry, t.sign * t.stop; risk = px - st; lev = t.sign * r["level"]; P = t.strategy[0] == "P"
        A, Bh, x1, x2 = B.walk(m, t.t, px, st, t.R2); x = x1 if P else x2; assert abs((A if P else Bh) - t.gross) < 1e-9
        if P:
            e = np.searchsorted(He, r["start"], "right"); k = np.flatnonzero((np.abs(mid[:e] - lev) < 1e-7) & (bear if t.sign == 1 else bull)[:e])[-1]; src, when = "1h pivot candle 50%", ny[Hs[k]]
        else:
            c = [(v[0], nm) for (d, nm), v in M.sess.items() if d == M.day[r["start"] - 1] and v[0] <= r["start"] and abs(v[1 if t.sign == 1 else 2] - lev) < 1e-7]
            when, src = max(c); src = f"{src} {'high' if t.sign == 1 else 'low'}"; when = ny[when - 1].ceil("h")
        # best move before the exit minute; the fill minute itself is left out because its order is unknown
        best = max(0., (m.h[t.t + 1:x].max() - px) / risk) if x > t.t + 1 else 0.
        z = np.arange(max(0, r["start"] - 61), r["place"]); z = z[(np.abs((m.h[z] + m.l[z]) / 2 - r["lim"]) < 1e-7) & (m.c[z] < m.o[z])]; cand = ny[z[-1]]
        rows.append([sym, t.strategy, "Long" if t.sign == 1 else "Short", src, when, round(lev, dp), ny[r["ready"] - 1].ceil("15min") if ny[r["ready"] - 1].minute % 15 else ny[r["ready"] - 1], cand, ny[r["place"]], ny[t.t], round(t.entry, dp), round(t.stop, dp), round(t.entry + 3 * (t.entry - t.stop), dp),
                     ny[x], round(t.pips, 1), int((M.utc[x] - M.utc[t.t]) // 60_000_000_000), round(best, 2), round(t.net, 2)] + ([ny[Hs[r["liq"]]], round(t.sign * B.S(H, t.sign).l[r["liq"]], dp)] if P else [None, None]))
    return rows

COLS = ["Market", "Strategy", "Direction", "Level used", "Level from (pivot candle opens / session ends)", "Level price", "15m candle confirms (close)", "1m entry candle", "1m order placed", "Filled", "Entry", "Stop", "1:3 target", "Exit", "Stop size (pips)", "Minutes in trade", "Best R before exit", "Result R after cost", "Swept low/high formed (Pivot 50)", "Swept level"]
WID = [10, 27, 10, 21, 22, 11, 18, 18, 18, 18, 11, 11, 11, 18, 10, 10, 10, 10, 18, 11, 14, 34]


def sheet(wb, name, rows, dropdown=True):
    w = wb.create_sheet(name); head = COLS + ["Take or skip?", "What went wrong"]; w.append(head)
    for r in rows: w.append([x.to_pydatetime() if isinstance(x, pd.Timestamp) else x for x in r])
    F = Font(name="Arial", size=10)
    for row in w.iter_rows(min_row=2, max_col=len(head)):
        dp = {"XAUUSD": "0.00", "USDJPY": "0.000"}.get(row[0].value, "0.00000")
        for i, c in enumerate(row):
            c.font = F
            if i in (4, 6, 7, 8, 9, 13, 18): c.number_format = "yyyy-mm-dd hh:mm"
            elif i in (5, 10, 11, 12, 19): c.number_format = dp
            elif i == 14: c.number_format = "0.0"
            elif i in (16, 17): c.number_format = "0.00"
            elif i >= 20: c.fill = PatternFill("solid", fgColor="FFF9DB")
    for i, c in enumerate(w[1]): c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3A5F"); c.alignment = Alignment(wrap_text=True, vertical="center"); w.column_dimensions[L(i + 1)].width = WID[i]
    w.row_dimensions[1].height = 48; w.freeze_panes = "D2"; w.auto_filter.ref = w.dimensions; return w


def main(D, OLD, out):
    with ProcessPoolExecutor(3) as ex: R = [r for x in ex.map(export, [(D, "XAUUSD"), (OLD, "XAUUSD"), (D, "EURUSD"), (D, "GBPUSD"), (D, "USDJPY"), (D, "AUDUSD")]) for r in x]
    o = {s: i for i, s in enumerate(("XAUUSD", "EURUSD", "GBPUSD", "USDJPY", "AUDUSD"))}; R.sort(key=lambda r: r[9], reverse=True); R.sort(key=lambda r: o[r[0]])
    lose, win = [r for r in R if r[17] < 0], [r for r in R if r[17] >= 0]
    wb = Workbook(); s = wb.active; s.title = "Summary"; F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
    sheet(wb, "Losing trades", lose); sheet(wb, "Winning trades", win); n = {"Losing trades": len(lose) + 1, "Winning trades": len(win) + 1}
    def put(c, v, f=None, font=None): s[c] = v; s[c].font = font or F(); s[c].number_format = f or "General"
    rg = lambda sh, col: f"'{sh}'!${col}$2:${col}${n[sh]}"
    put("A1", "Backtest trades to review", font=F(size=14, bold=True)); hd = ["Market", "Strategy", "Direction", "Losing", "Winning", "Win rate", "Total R after cost", "Average R"]
    def header(r, h):
        for i, v in enumerate(h): c = s.cell(r, i + 1, v); c.font = F(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3A5F"); c.alignment = Alignment(wrap_text=True)
    header(3, hd); r = 4
    for m in o:
        for k in ("Pivot 50 Reversal", "Session Retest Continuation"):
            for d in ("Long", "Short"):
                q = lambda sh: f"{rg(sh, 'A')},$A{r},{rg(sh, 'B')},$B{r},{rg(sh, 'C')},$C{r}"; put(f"A{r}", m); put(f"B{r}", k); put(f"C{r}", d)
                put(f"D{r}", f"=COUNTIFS({q('Losing trades')})", "#,##0"); put(f"E{r}", f"=COUNTIFS({q('Winning trades')})", "#,##0"); put(f"F{r}", f"=E{r}/(D{r}+E{r})", "0.0%")
                put(f"G{r}", f"=SUMIFS({rg('Losing trades', 'R')},{q('Losing trades')})+SUMIFS({rg('Winning trades', 'R')},{q('Winning trades')})", "0.0"); put(f"H{r}", f"=G{r}/(D{r}+E{r})", "0.00"); r += 1
    for c, v, f in (("A", "All", None), ("D", f"=SUM(D4:D{r-1})", "#,##0"), ("E", f"=SUM(E4:E{r-1})", "#,##0"), ("F", f"=E{r}/(D{r}+E{r})", "0.0%"), ("G", f"=SUM(G4:G{r-1})", "0.0"), ("H", f"=G{r}/(D{r}+E{r})", "0.00")): put(f"{c}{r}", v, f, F(bold=True))
    r += 2; header(r, ["How far losing trades went first", "", "", "Trades", "Share"]); a = r + 1; T = f"$D${a + 4}"
    for lab, lo, hi in (("Less than 0.5R in profit", -1, .5), ("0.5R to 1R", .5, 1), ("1R to 2R", 1, 2), ("2R to almost 3R", 2, 99)):
        r += 1; put(f"A{r}", lab); q = rg("Losing trades", "Q"); put(f"D{r}", f'=COUNTIFS({q},">={lo}",{q},"<{hi}")', "#,##0"); put(f"E{r}", f"=D{r}/{T}", "0.0%")
    r += 1; put(f"A{r}", "All losing trades", font=F(bold=True)); put(f"D{r}", f"=SUM(D{a}:D{r-1})", "#,##0", F(bold=True)); put(f"E{r}", f"=SUM(E{a}:E{r-1})", "0.0%", F(bold=True)); r += 2
    for v in ("How to read this", "All times are New York time, daylight saving included. Prices are from HistData and can differ slightly from your broker.", "Gold covers 2009-2026, the other markets 2018-2026. February-July 2023 is missing. Newest trades come first within each market.",
              "Rules: version 3: stricter 1-hour MSS, scratch rule, and a required liquidity sweep for Pivot 50. Check the Filled time as well as the 15-minute time: an order can wait hours.", "Fill in the two yellow columns yourself: 'Take or skip?' and 'What went wrong'. Example: Skip / Level touched too close to New York close.", "Level used: the 1-hour pivot candle's 50% for Pivot 50, or the session high or low for Session Retest.",
              "Best R before exit: the furthest the trade went in profit before it closed. The minutes of the fill and exit are left out.", "Result R includes 0.8 pips cost. Winners close at 1:3 for Pivot 50, and half and half for Session Retest.", "Compare the losers with the winners. Something you see in the losers only matters if the winners do not show it just as often."):
        put(f"A{r}", v, font=F(bold=v == "How to read this")); r += 1
    for c, x in zip("ABCDEFGH", (12, 28, 11, 10, 10, 10, 12, 10)): s.column_dimensions[c].width = x
    s.row_dimensions[3].height = 28; s.sheet_view.showGridLines = False; wb.save(out); print(len(lose), len(win))


if __name__ == "__main__": main(*sys.argv[1:])
