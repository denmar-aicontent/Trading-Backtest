# Pivot 50 Reversal

- **Type:** reversal
- **Status:** rules set, **backtested: not passed**
- **Before every trade:** [entry checklist](checklist.md)
- **Trades:** [bullish](bullish/README.md) · [bearish](bearish/README.md)

Price turns and shifts structure on the 1-hour chart, then comes back to the middle of the candle where it turned. The 15-minute chart confirms, and the 1-minute chart gives the entry.

## Rules

Set by the user on 2027-01-01.

| Step | Bullish (MSS up) | Bearish (MSS down) |
|---|---|---|
| **Before the MSS: sweep** | The turn **takes an old low** where liquidity has built up. No sweep, no trade | The turn **takes an old high** where liquidity has built up. No sweep, no trade |
| **1. 1-hour MSS** | A candle **closes** above the swing high that came just before the **lowest low** | A candle **closes** below the swing low that came just before the **highest high** |
| **1b. 1-hour pivot** | Mark the last **bearish** candle before price turned up | Mark the last **bullish** candle before price turned down |
| **2. Wait** | Price comes back down to that candle's 50% | Price comes back up to that candle's 50% |
| **3. 15-minute MSS** | A candle **closes** above the nearest swing high | A candle **closes** below the nearest swing low |
| **4. 1-minute entry** | Buy limit at the 50% of the last bearish candle before the **first** push that breaks the previous 1-minute high | Sell limit at the 50% of the last bullish candle before the **first** push that breaks the previous 1-minute low |
| **5. Stop** | 3-5 pips below the 15-minute low made before the MSS | 3-5 pips above the 15-minute high made before the MSS |
| **6. Target** | 1:3 | 1:3 |
| **No trade if** | Price comes back to the 50% **before** the 1-hour MSS. A wick counts | Price comes back to the 50% **before** the 1-hour MSS. A wick counts |
| **Killzone only** | Place the order between 02:00 and 05:00 (London) or 07:00 and 10:00 (New York) | Same |
| **Discount / premium** | Entry below the 0.5 Fibonacci of the 1-hour move | Entry above the 0.5 Fibonacci of the 1-hour move |
| **7. Cancel** | Order not filled by the end of the killzone | Order not filled by the end of the killzone |

### Details

- **MSS** = market structure shift.
- **Liquidity sweep:** required (user's rule, 2027-01-01). Claude's working definition of an old low: lower than every 1-hour candle for one trading day on each side, and at most 20 trading days old. It must be broken within a trading day of the turn, and the MSS candle must close back above it. Mirrored for shorts.
- **1-hour pivot:** ignore small opposite candles inside the move. Use the pivot even if another candle made the lower low or higher high.
- **Small lows or highs inside a range do not count** for the 1-hour MSS (user's correction, 2027-01-01).
- **Example of a scratched setup (gold, 22 January 2025):** pivot at 05:00, 50% at 2760.65. The 08:00 candle reached 2761.65 before any MSS, so there is no trade.
- **"Comes back"**, Claude's working definition: a 1-hour candle has first closed away from the 50%. The pivot candle itself usually closes beyond its own 50%.
- **1-minute break:** a wick counts. Claude's working definition of the previous high: 3 lower highs on each side (mirrored for lows).
- **Gold:** 1 pip = $0.10 of price, so 3-5 pips is $0.30-$0.50.
- **Cost:** 0.8 pips round trip.
- **Entry criteria:** bias alignment, high-probability zone, sweep and shift, killzone (user's rule, 2027-01-01). They are spelled out in the [checklist](checklist.md). The killzone hours are the usual ICT ones, not confirmed by the user yet.
- **Cancelling in an overlap** (before the killzone rule, and still used by Session Retest): an order placed while London and New York are both open lasts until New York ends, 17:00 (user's rule). Other overlaps follow the same idea, which is Claude's reading: use the session that opened most recently.
- **Sessions**, New York time in summer, read from the boxes on the user's charts:

| Session | Start | End |
|---|---|---|
| Sydney | 18:00 (first gold candle) | 02:00 |
| Asia | 19:00 | 04:00 |
| London | 03:00 | 12:00 |
| New York | 08:00 | 17:00 |

### Why the sweep was added

The user's read of trade 1: price came down, pulled back, **took an old low where liquidity had built up** (24 June, 3958.70), then made the MSS up. Write the swept level in the trade log.

Tested [T]: about break-even with a sweep (-0.01R, 156 trades) against -0.21R without (294), all markets. Better, but within luck ([results](../../tests/README.md)).

### Not decided yet

- The exact killzone hours
- One fixed stop buffer, instead of 3-5 pips
- Whether to cancel the order if price reaches the 1:3 target before it fills

## What sets it apart

The 1-hour pivot candle is what ICT calls an **order block** [P] ([definitions](../../../research/ict/README.md)).

| Similar idea | Difference |
|---|---|
| Plain order block | Buys the zone directly. This waits for the 15-minute MSS and enters on the 1-minute |
| Fair value gap | A gap between candles, not a candle |
| Breaker block | An order block that failed and now works the other way |
| MSS + fair value gap at 1:3 | Enters in a gap. Tested separately in [research/ict](../../../research/ict/README.md) |

## Evidence [T]

**Not passed.** With the four entry criteria, including killzones: +0.28R after cost over 48 trades, all markets, 2009 to 2026. That is within luck (z 1.1), and all of this data had been used before.

Without the killzone and discount rules: 0.00R after cost over 238 trades, all markets, 2009 to 2026.

On currency data that had never been used (2009 to 2017), it made +0.02R over 82 trades. The **sweep rule held up there**: setups without a sweep lost 0.22R, much like the 0.21R they lost where the rule was found. That supports skipping them, but it does not show a profit ([full results](../../tests/README.md)).
