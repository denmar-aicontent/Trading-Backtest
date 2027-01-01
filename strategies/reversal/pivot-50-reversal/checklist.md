# Pivot 50 Reversal: entry checklist

Go through this before **every** trade, in order. One "no" means no trade. Full rules: [strategy page](README.md).

**Demo or replay only.** With the sessions below the backtest lost 0.18R a trade over 69 trades, which is within luck of zero. Almost all of the loss came from Asia (-0.85R, 20 trades). London and New York together made +0.09R (49 trades), also within luck.

The four criteria are the user's (2027-01-01). Times are New York. Shorts are the mirror image.

## 1. Bias alignment

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **1h bias** | The latest setup on the 1-hour is an MSS **up**, and the lowest low of its turn is unbroken | An MSS **down**, and the highest high of its turn is unbroken |
| ☐ | **15m agrees** | The 15-minute also made an MSS **up** after price touched the zone (step 3) | The 15-minute also made an MSS **down** after price touched the zone |
| ☐ | **Same direction** | Buying only | Selling only |

A deep pullback may close below a small 1-hour low on the way. That alone does not cancel the bias: it happened on trade 1.

## 2. High-probability zone (POI)

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **Zone marked** | The last **bearish** 1-hour candle before price turned up, and its 50% (high + low, ÷ 2) | The last **bullish** 1-hour candle before price turned down, and its 50% |
| ☐ | **Discount / premium** | The entry is below the 0.5 Fibonacci of the 1-hour move | The entry is above the 0.5 Fibonacci of the 1-hour move |
| ☐ | **Not scratched** | Price did not come back to the 50% before the 1-hour MSS. A wick counts | Same |
| ☐ | **First touch** | First return to the 50% since the MSS, and the MSS is under 5 trading days old | Same |
| ☐ | **Zone respected** | Price touched it and the turn low held, shown by the 15-minute MSS | Price touched it and the turn high held, shown by the 15-minute MSS |

Nobody can know beforehand that a zone will hold. So wait for the reaction, and do not buy only because price arrived. Write down any other support, resistance or order block at the same price. It is a bonus and has not been tested.

## 3. Liquidity sweep and market shift

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **Sweep** | The turn took an old low that stood out for about a full day on each side | The turn took an old high that stood out for about a full day on each side |
| ☐ | **1h MSS** | A candle **closed** above the swing high just before the lowest low, and back above the swept low | A candle **closed** below the swing low just before the highest high, and back below the swept high |
| ☐ | **15m MSS** | After the touch, a candle **closed** above the nearest swing high, within 8 hours | After the touch, a candle **closed** below the nearest swing low, within 8 hours |

## 4. Killzone only

| ☐ | Killzone | Place the order | Cancel if not filled by |
|---|---|---|---|
| ☐ | **Asia** | 20:00-00:00 | 00:00 |
| ☐ | **London** | 02:00-05:00 | 05:00 |
| ☐ | **New York, summer time (UTC-4)** | 07:00-10:00 | 10:00 |
| ☐ | **New York, winter time (UTC-5)** | 08:00-11:00 | 11:00 |

If the setup confirms outside these hours, there is no trade. These are the user's hours (2027-01-01). Sydney is not used. In 2027, summer time runs from 14 March to 7 November.

## The order (1-minute chart)

| ☐ | Check | Long | Short |
|---|---|---|---|
| ☐ | **Entry** | Buy limit at the 50% of the last bearish candle before the **first** push that broke the previous 1-minute high | Sell limit at the 50% of the last bullish candle before the **first** push that broke the previous 1-minute low |
| ☐ | **Stop** | 5 pips below the 15-minute low made before the 15-minute MSS | 5 pips above the 15-minute high made before the 15-minute MSS |
| ☐ | **Target** | Entry + 3 × (entry − stop) | Entry − 3 × (stop − entry) |
| ☐ | **Lot size** | From the table below, always rounded **down**. Stop over 50 pips = no trade | Same |
| ☐ | **One at a time** | No other Pivot 50 trade open in this market | Same |
| ☐ | **Screenshots** | 1h, 15m and 1m charts saved **before** the result | Same |

Gold: 1 pip = $0.10 of price, so 5 pips = $0.50.

### Lot size: $1,000 demo, 0.5% risk = $5 a trade

Set by the user on 2027-01-01. For gold, EUR/USD, GBP/USD and AUD/USD, where 0.01 lot = $0.10 a pip:

| Stop in pips | Lot size | Most you lose, before cost |
|---|---|---|
| Up to 10 | 0.05 | $5.00 |
| 10.1-12.5 | 0.04 | $5.00 |
| 12.6-16.6 | 0.03 | $4.98 |
| 16.7-25 | 0.02 | $5.00 |
| 25.1-50 | 0.01 | $5.00 |
| **Over 50** | **No trade** | 0.01 lot would risk more than $5 |

- **Formula:** $5 ÷ (stop in pips × $10), rounded down to 0.01. For USD/JPY: $5 × price ÷ (stop in pips × 1,000).
- **Never tighten the stop** to make a trade fit. Skip it and log it as "stop too wide".
- **Gold is often too wide for this account.** 5 of the 9 gold setups since 2024 had stops over 50 pips (before the killzone rule), and so did trade 1, at 97.5 pips. Currency stops were all under 50.
- Recalculate the $5 when the balance changes by 10%.
- The user chose to keep $1,000 and skip wide gold stops (2027-01-01). Log those skips, so they can still be reviewed.

## After the order

- Do not move the stop or target. Pivot 50 is all out at 1:3 or at the stop.
- Keep the rules fixed until 30 trades are logged. Count demo and replay trades separately.
- Log every setup, including skipped, unfilled and losing ones, with the swept level.
- If you skip a setup that passed every check, write why **before** you see the result.

## Worked example: trade 1, gold, 1 July 2026

| Criterion | What it was |
|---|---|
| 1. Bias | 1-hour MSS up on 30 June, 15-minute MSS up on 1 July. Turn low of 3941.53 held |
| 2. Zone | 29 June, 22:00 candle, 3973.13-3952.02, 50% = 3962.57. First return on 1 July at 03:07 |
| 2. Discount | Entry 3969.15, below the middle of the move at 4002.37 (3941.53 to 4063.20) |
| 3. Sweep | 24 June low of 3958.70, taken on 29 June at 21:00 |
| 3. 1h MSS | 30 June, 02:00 candle closed at 4029.26, above 4022.14 |
| 3. 15m MSS | 1 July, 03:45 candle closed at 3975.76, above 3973.66 |
| 4. Killzone | Placed 04:00, filled 04:11: London |
| Lot size | 97.5-pip stop: **no trade** on a $1,000 account at 0.5% |
| Order | Entry 3969.15, stop 3959.90 − 0.50 = 3959.40, target 3998.40, **hit** |

## Where the numbers come from

The steps are the user's rules. The user gave no number for these, so they are the ones Claude used in the backtest: a full day on each side for the sweep (at most 20 trading days old, broken within a day of the turn), 5 trading days, 8 hours, and a 5-pip buffer from the user's 3-5. A 1-hour or 15-minute swing has 2 lower highs (or higher lows) on each side, and a 1-minute swing has 3. Skip stops under 3 pips.

**Still open:** whether to cancel if price reaches the 1:3 target before the fill (the backtest does not).
