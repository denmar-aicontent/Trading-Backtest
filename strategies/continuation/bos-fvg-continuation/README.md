# BOS FVG Continuation

- **Type:** continuation
- **Status:** rules being set, **not backtested**
- **Trades:** [bullish](bullish/README.md) · [bearish](bearish/README.md)

In an uptrend, price pauses, then a 1-hour candle closes above the old swing high. The 15-minute chart breaks structure the same way, and the entry is a 1-minute fair value gap on the pullback.

## Rules

Taken from the user's first trade and their review of it (2027-01-01). The name and the type are Claude's. The bearish side is a mirror image, not confirmed.

| Step | Bullish | Bearish |
|---|---|---|
| **1. 1-hour** | After a rise and a pause, a candle **closes** above the previous swing high | After a fall and a pause, a candle **closes** below the previous swing low |
| **2. 15-minute** | Break of structure (BOS) up | Break of structure down |
| **3. 1-minute zone** | A fair value gap (FVG) between the 0.618 and 0.786 Fibonacci of the move that broke structure | Same, mirrored |
| **Zone or liquidity still below** (user's rule, 2027-01-01) | Do not enter at the gap yet. Wait until price **either** sweeps the low **or** touches the demand zone and bounces aggressively | Wait until price either sweeps the high or touches the supply zone and drops aggressively |
| **After the sweep or bounce** (user's rule, 2027-01-01) | Buy limit at the 50% of the **new** 1-minute gap left by the move up. The old gap is no longer used | Sell limit at the 50% of the new 1-minute gap left by the move down |
| **4. Entry, nothing left below** | Buy limit at the gap's 50% | Sell limit at the gap's 50% |
| **5. Stop, after a sweep or bounce** (user's rule, 2027-01-01) | Below the sweep low, or the bounce low if price only touched the zone. 3-5 pips, as in the user's other strategies | Above the sweep high, or the high of the drop |
| **5. Stop, nothing left below** | Just below the gap (2.5 pips on trade 1), not confirmed as a rule | Just above the gap |
| **6. Target** | Just under the recent high on trade 1 | Just above the recent low |

### Not decided yet

- The stop when nothing is left below the gap
- The target: the recent high, 1:3, or something else
- Whether it is killzone only, and when to cancel the order
- Whether the new gap must also sit between the 0.618 and 0.786 Fibonacci, and of which move
- What counts as "aggressively". Claude's suggestion, not confirmed: a 1-minute candle closing in the trade's direction, with a body at least 1.5 times the average range of the last 20 candles

## What sets it apart

| Similar idea | Difference |
|---|---|
| [Session Retest Continuation](../session-retest-continuation/README.md) | Enters back at a broken **session** high. This breaks an older 1-hour **swing** high and enters at a 1-minute gap |
| [Demand Zone Pullback](../../pullback/demand-zone-pullback/README.md) | Enters at a 15-minute **candle**, after a 1-hour MSS. This enters at a 1-minute **gap**, after a break in the direction of the trend |
| [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | Trades a turn after a sweep. This trades a trend that carries on |

## Evidence

This strategy is **not tested**. The nearest tests here [T] are a warning about small stops: plain fair value gaps on gold lost 0.23R a trade on 15-minute charts at 2:1, mostly because costs are large next to a small stop, and a structure shift plus a gap at 1:3 lost on 5-minute and 15-minute charts ([results](../../../research/ict/README.md)).
