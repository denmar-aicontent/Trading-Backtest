# Demand Zone Pullback

- **Type:** pullback
- **Status:** rules set, **backtested: not passed**
- **Trades:** [bullish](bullish/README.md) · [bearish](bearish/README.md)

After a 1-hour structure shift, price pulls back sharply into a 15-minute demand zone in the cheaper half of the move. The entry is a limit order at the middle of that zone, with no 1-minute confirmation.

## Rules

The bullish side was described by the user on 2027-01-01. The bearish side is its mirror image, not confirmed yet. The name is Claude's.

| Step | Bullish | Bearish |
|---|---|---|
| **1. 1-hour** | MSS up, as in [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | MSS down |
| **2. 15-minute zone** | Demand: the last bearish candle before the strong push up | Supply: the last bullish candle before the strong push down |
| **3. Discount** | The zone's 50% is below the 0.5 Fibonacci of the move | The zone's 50% is above the 0.5 Fibonacci of the move |
| **4. Entry** | Buy limit at the zone's 50%. No lower timeframe | Sell limit at the zone's 50%. No lower timeframe |
| **5. Stop** | 3-5 pips below the zone | 3-5 pips above the zone |
| **6. Target** | 1:3, carried over from Pivot 50 | 1:3 |
| **7. Cancel** | Not filled by the end of the session, carried over from Pivot 50 | Same |

### Claude's working definitions

- **Strong push:** a 15-minute candle with a body of at least 1.5 times the average range of 20 candles, closing beyond the whole move so far.
- **Inside candles are skipped:** if the last bearish candle sits inside a slightly earlier bearish one, use the earlier one. The user's own zone needs this.
- **Untouched:** price has not been back to the zone's 50% since the push.
- **Fibonacci:** from the lowest low to the highest high of the move. The level that matters is the **zone's 50%**, not the 0.618 line.

### Not decided yet

- Whether 1:3 and the end-of-session cancel rule are right for this entry

## What sets it apart

| Similar idea | Difference |
|---|---|
| [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | Waits for the 1-hour candle where price turned, then needs 15-minute and 1-minute confirmation. This enters higher up, straight at a 15-minute zone |
| [Session Retest Continuation](../../continuation/session-retest-continuation/README.md) | Enters at a broken session high, not at a candle zone |
| [BOS FVG Continuation](../../continuation/bos-fvg-continuation/README.md) | Enters at a 1-minute gap, not a 15-minute candle |
| Order block and optimal trade entry [P] | The zone is an order block, and the discount filter is close to optimal trade entry. Tested separately, neither was reliable ([results](../../../research/ict/README.md)) |

## Evidence [T]

**Not passed: about break-even on gold and EUR/USD, a small loss elsewhere.** 1-minute prices, 0.8 pips cost, rules saved before the run.

| | Trades | Reached 1:3 | Average after cost |
|---|---|---|---|
| **Gold + EUR/USD, 2018-2026** | 226 | 27.0% | **+0.01R** |
| Gold | 98 | 27.6% | +0.05R |
| EUR/USD | 128 | 26.6% | -0.03R |
| Gold 2009-2017 | 165 | 25.5% | -0.05R |
| GBP/USD, USD/JPY, AUD/USD | 385 | 25.2% | -0.08R |
| **Everything** | 776 | 25.8% | **-0.05R** |

- **No better than random entries** by more than luck (+0.11R before cost on gold and EUR/USD, z 0.9).
- **The discount rule mattered.** Without it: -0.19R over 609 trades on gold and EUR/USD, -0.15R over 1,837 on everything.
- **Barely touched fills flatter the result.** Trades where price went at least 1 pip past the entry averaged -0.12R (139 trades).
- **Lead, then rejected (below):** with a liquidity sweep, +0.10R over 203 trades on everything (z 0.8). It was one of nine variations, and results ran from -0.44R (GBP/USD) to +0.61R (AUD/USD).

### With a required sweep, on unseen data: rejected

EUR/USD, GBP/USD, USD/JPY and AUD/USD from 2009 to 2017 had never been used here. The rules and pass mark were saved before the data was downloaded, and it was run once.

| Average after cost | With a sweep | No sweep needed |
|---|---|---|
| Where the lead was found | +0.10R (203) | -0.05R (776) |
| **Unseen data** | **-0.14R (118)** | **-0.16R (496)** |
| Both together | +0.01R (321) | -0.09R (1,272) |

On the unseen data 23.7% reached 1:3, slightly worse than random entries. Both halves of the period lost 0.14R. So a sweep is **not** added to the rules. Longs made +0.11R (56 trades), but shorts lost 0.36R (62), and picking longs afterwards would repeat the mistake.

[Unseen-data output](../../tests/demand_sweep_unseen_results.txt) · [unseen-data test](../../tests/demand_sweep_unseen.py) · [output](../../tests/demand_pullback_results.txt) · [test](../../tests/demand_pullback.py)
