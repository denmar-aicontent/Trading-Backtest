# Bullish order block

- **Direction:** bullish
- **Type:** reversal
- **Also called:** demand zone. ICT term, defined in [research/ict](../../research/ict/README.md).

## How to recognise it

Features that must be visible on the chart:

1. A red candle that is the last one before a strong move up.
2. The strong move: large green candles that break a recent swing high.
3. A box drawn over that red candle, high to low, extended to the right.
4. Price comes back down to the box.

Stronger in ICT teaching [P] if price first swept an old low, and if this is the first return to the box.

## What sets it apart

| Similar pattern | Difference |
|---|---|
| Fair value gap | A gap between candles 1 and 3, not a candle |
| Breaker block | An order block that failed after a sweep and now works the other way |
| Double bottom | Two lows at a similar level, traded on the neckline break, not on the return to a zone |

## Trade rules

Rules given by the user. The 1:3 target is from their earlier test request and example 1.

- **Setup:** a market structure shift (MSS) up. Mark the pivot candle, high to low
- **Pivot candle (user's fixed rule, 2027-01-01):** MSS up = the last **bearish** candle before price turned up. MSS down = the last **bullish** candle before price turned down. Ignore small opposite candles inside the move. Use it even if another candle made the lower low or higher high
- **Entry, in three steps (user's fixed rule, 2027-01-01):**
  1. **1-hour:** wait for price to touch the 50% level of the pivot candle. Do not buy yet
  2. **15-minute:** wait for an MSS in the trade direction: a candle **closes** above the **nearest** swing high (MSS down: below the nearest swing low)
  3. **1-minute:** limit order at the 50% level of the last bearish candle before the **first** push that breaks the previous 1-minute high (MSS down: last bullish candle before the first push that breaks the previous 1-minute low). A wick break counts, as in example 1. Claude's working definition of that high: a high with 3 lower highs on each side. This differs from the 1-hour pivot rule
- **Stop (user's fixed rule, 2027-01-01):** 3-5 pips below the **15-minute low** that formed before the 15-minute MSS, not the 1-hour sweep low. For an MSS down, 3-5 pips above the 15-minute high (mirrored). On gold 1 pip = $0.10 of price (user: 0.01 lot is $0.10 per pip), so 3-5 pips is $0.30-$0.50
- **Target:** 1:3
- **Invalid if:** not stated. Also not stated: how long the limit order stays open, and whether sessions matter

**Test verdict [T]:** order blocks alone are not reliable ([results](../../research/ict/README.md)). This version, MSS plus the pivot candle's 50% on 1-hour, has **not been tested yet**.

## Examples

Result: win / loss / break-even / open / unknown. Named by: me / Claude.

| # | Date | Symbol | Timeframe | Direction | Result | R | Named by | Image | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-07-01 | XAUUSD | 1h | Long | open | | Claude | [chart](images/2026-07-01_XAUUSD_1h_01.png), [pivot candle](images/2026-07-01_XAUUSD_1h_02.png), [15m MSS](images/2026-07-01_XAUUSD_15m_01.png), [1m entry](images/2026-07-01_XAUUSD_1m_01.png) | Replay chart. Limit 3962.34, stop 3941.93, target 4023.58, planned 1:3, marked as a draft ("taslak"). Date found by matching the chart to price data; replay paused at 10:45 UTC. Box is the pivot candle the user marked: 29 June 22:00 New York (30 June 02:00 UTC), O 3968.98 H 3973.13 L 3952.02 C 3962.61, checked against price data. It follows a sweep of the 24 June low. MSS: the 30 June 06:00 UTC candle closed at 4029.26, above the 4022.14 swing high. First return reached the 50% level at 07:07 UTC on 1 July, low 3959.90, then bounced to 3994.20 by the pause (about +1.6R from the entry). Lower timeframes, New York time 1 July: the 03:45 15m candle closed at 3975.76, above the 3973.66 high. The user's 1m limit is 3969.15, the 50% level of the 03:43 candle. Price reached it at 04:11 (low 3969.04). Under the stop rule: 15m low 3959.90, so stop 3959.40 to 3959.60 and 1:3 target 3997.80 to 3998.40. |

## Observations

- Example 1 has two candidates for "last bearish candle": 22:00 New York, at the turn (used), and 01:00, a small red candle inside the move up, just before the MSS candle. The user confirmed: use the one before price turned, and ignore pauses inside the move.
- Example 1: the stop is $0.40 **above** the sweep low (3941.53), so a retest of that low would hit it. This was the first 1-hour plan; the 1-minute entry below replaced it.
- Example 1, 1m entry: after the 04:11 touch, price did not go below 3969.04 and reached 3994.20 by 06:45 New York time, when the first chart was paused.
- Example 1, 1m candle: 03:43 is a pause inside the move up from 03:33. The pivot rule (last bearish candle before price turned) would give 03:32, with a 50% level of 3963.60, which was not reached after the 15m MSS by 06:45. The user's rule for 1m is instead "the candle before the push". Three candles fit on this chart: 03:43 (50% 3969.15, used), 03:47 (3969.57) and 03:54 (3971.73). The user confirmed the first break: 03:44 went above the 03:27 high of 3970.84 by wick, closing at 3970.76.
- Example 1, 15m MSS: small. The close cleared 3973.66 but not the earlier highs at 3977.20 and 3978.74. The user confirmed the nearest swing high is the one that counts.
