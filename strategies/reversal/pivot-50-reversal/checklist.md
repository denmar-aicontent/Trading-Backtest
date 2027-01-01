# Pivot 50 Reversal: entry checklist

Go through this before **every** trade, in order. One "no" means no trade. Full rules: [strategy page](README.md).

**Demo or replay only.** The backtest breaks even (0.00R over 238 trades), so there is no proven edge yet.

Copy the boxes into your notes for each setup. Times are New York.

## A. 1-hour chart: is there a setup?

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **1. Sweep** | Price took an old low that stood out for about a full day on each side | Price took an old high that stood out for about a full day on each side |
| ☐ | **2. MSS** | A 1-hour candle **closed** above the swing high just before the lowest low, and back above the swept low | A 1-hour candle **closed** below the swing low just before the highest high, and back below the swept high |
| ☐ | **3. Pivot** | Marked the last **bearish** candle before price turned up | Marked the last **bullish** candle before price turned down |
| ☐ | **4. 50% level** | (pivot high + pivot low) ÷ 2, using the wicks | Same |
| ☐ | **5. Not scratched** | Price left the 50% and did **not** come back to it before the MSS closed. A wick counts | Same |

## B. Wait for the 50%

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **6. First touch** | Price came back down to the 50%, for the first time since the MSS | Price came back up to the 50%, for the first time since the MSS |
| ☐ | **7. Still valid** | The lowest low of the turn has not been broken, and the MSS is under 5 trading days old | The highest high of the turn has not been broken, and the MSS is under 5 trading days old |

## C. 15-minute chart: confirmation

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **8. 15-minute MSS** | A candle **closed** above the nearest swing high, within 8 hours of the touch. Do not enter before the close | A candle **closed** below the nearest swing low, within 8 hours of the touch. Do not enter before the close |

## D. 1-minute chart: the order

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **9. Entry candle** | Last bearish candle before the **first** push that broke the previous 1-minute high | Last bullish candle before the **first** push that broke the previous 1-minute low |
| ☐ | **10. Entry** | Buy limit at that candle's 50% | Sell limit at that candle's 50% |
| ☐ | **11. Stop** | 5 pips below the 15-minute low made before the 15-minute MSS | 5 pips above the 15-minute high made before the 15-minute MSS |
| ☐ | **12. Target** | Entry + 3 × (entry − stop) | Entry − 3 × (stop − entry) |

## E. Before you click

| ☐ | Check |
|---|---|
| ☐ | **13. Lot size** = money at risk ÷ (stop in pips × $10). Example: $50 at risk, 97 pips = 0.05 lot. For gold and pairs ending in USD; USD/JPY differs |
| ☐ | **14. Cancel time** is set (table below) |
| ☐ | **15. No other Pivot 50 trade** is open in this market |
| ☐ | **16. Screenshots** of the 1h, 15m and 1m charts are saved **before** the result |

| Order placed | Cancel if not filled by |
|---|---|
| 18:00-19:00 | 02:00, Sydney end |
| 19:00-03:00 | 04:00, Asia end |
| 03:00-08:00 | 12:00, London end |
| 08:00-17:00 | 17:00, New York end |

Gold: 1 pip = $0.10 of price, so 5 pips = $0.50.

## After the order

- Do not move the stop or target. Pivot 50 is all out at 1:3 or at the stop.
- Log every setup, including skipped, unfilled and losing ones, with the swept level.
- If you skip a setup that passed every check, write why **before** you see the result.

## Worked example: trade 1, gold, 1 July 2026

| Check | What it was |
|---|---|
| 1. Sweep | 24 June low of 3958.70, taken on 29 June at 21:00 (3941.53) |
| 2. MSS | 30 June, 02:00 candle closed at 4029.26, above 4022.14 |
| 3-4. Pivot and 50% | 29 June, 22:00 candle, 3973.13-3952.02, 50% = 3962.57 |
| 5-7. Touch | First return on 1 July at 03:07, turn low not broken |
| 8. 15-minute MSS | 03:45 candle closed at 3975.76, above 3973.66 |
| 9-10. Entry | 03:43 candle, 50% = 3969.15. Placed 04:00, filled 04:11 |
| 11. Stop | 3959.90 − 0.50 = 3959.40 |
| 12. Target | 3969.15 + 3 × 9.75 = 3998.40, **hit** |
| 14. Cancel time | 12:00, London end |

## Where the numbers come from

The steps are the user's rules. The user gave no number for these, so they are the ones Claude used in the backtest: a full day on each side for the sweep (at most 20 trading days old, broken within a day of the turn), 5 trading days, 8 hours, and a 5-pip buffer from the user's 3-5. A 1-hour or 15-minute swing has 2 lower highs (or higher lows) on each side, and a 1-minute swing has 3. Skip stops under 3 pips.

**Still open:** money at risk per trade, and whether to cancel if price reaches the 1:3 target before the fill (the backtest does not).
