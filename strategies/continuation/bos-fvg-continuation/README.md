# BOS FVG Continuation

- **Type:** continuation
- **Status:** rules being set, **not backtested**
- **Trades:** [bullish](bullish/README.md) · [bearish](bearish/README.md)

In an uptrend, price pauses, then a 1-hour candle closes above the old swing high. The 15-minute chart breaks structure the same way, and the entry is a 1-minute fair value gap on the pullback.

## Rules

Taken from the user's first trade and their review of it (2027-01-01). The name and the type are Claude's. The bearish side is a mirror image, not confirmed.

| Step | Bullish | Bearish |
|---|---|---|
| **1. 1-hour** | After a rise and a pause, a candle **closes** above the old swing high | After a fall and a pause, a candle **closes** below the old swing low |
| **2. 15-minute** | Break of structure (BOS) up | Break of structure down |
| **3. Wait** | A demand zone and an unswept low are still below. Wait until price **either** sweeps the low **or** touches the zone and bounces aggressively | A supply zone and an unswept high are still above. Wait until price sweeps the high, or touches the zone and drops aggressively |
| **4. Entry** | Buy limit at the 50% of the **new** 1-minute fair value gap (FVG) | Sell limit at the 50% of the new 1-minute gap |
| **5. Stop** | 3-5 pips below the sweep low, or the bounce low if price only touched the zone | 3-5 pips above the sweep high, or the high of the drop |
| **6. Target** | 1:3 | 1:3 |
| **7. Killzone** | 02:00-05:00 or 07:00-10:00 New York. Cancel at its end if not filled | Same |

**Step 3 always applies.** The move that breaks structure starts from a low, and that low is always below the gap. Entering at the first gap between the 0.618 and 0.786 Fibonacci, as on trade 1, is therefore no longer part of the rules.

The user accepted these suggestions on 2027-01-01:

- **Aggressive:** a 1-minute candle closing in the trade's direction, with a body at least 1.5 times the average range of the last 20 candles.
- **New gap:** any new gap after the low, with no Fibonacci limit.

## What sets it apart

| Similar idea | Difference |
|---|---|
| [Session Retest Continuation](../session-retest-continuation/README.md) | Enters back at a broken **session** high. This breaks an older 1-hour **swing** high and enters at a 1-minute gap |
| [Demand Zone Pullback](../../pullback/demand-zone-pullback/README.md) | Enters at a 15-minute **candle**, after a 1-hour MSS. This enters at a 1-minute **gap**, after a break in the direction of the trend |
| [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | Trades a turn after a sweep. This trades a trend that carries on |

## Evidence

This strategy is **not tested**. The nearest tests here [T] are a warning about small stops: plain fair value gaps on gold lost 0.23R a trade on 15-minute charts at 2:1, mostly because costs are large next to a small stop, and a structure shift plus a gap at 1:3 lost on 5-minute and 15-minute charts ([results](../../../research/ict/README.md)).
