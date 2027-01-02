# Session Retest Continuation

- **Type:** continuation (the user's choice)
- **Status:** rules set, **backtested: not passed**
- **Trades:** [bullish](bullish/README.md) · [bearish](bearish/README.md)

After a 1-hour structure shift, price takes out a session high, dips back to it, and carries on. The entry uses the same 1-minute model as [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md).

## Rules

The bullish side was described by the user on 2027-01-01. The bearish side is its mirror image, not confirmed yet.

| Step | Bullish | Bearish |
|---|---|---|
| **1. 1-hour** | MSS up, and price takes out an earlier session's high | MSS down, and price takes out an earlier session's low |
| **2. 15-minute** | One candle dips to that session high and the **same candle closes back above** it. A touch alone is not enough | One candle rises to that session low and the **same candle closes back below** it |
| **3. 1-minute entry** | Buy limit at the 50% of the last bearish candle before the first push that breaks the previous 1-minute high | Sell limit at the 50% of the last bullish candle before the first push that breaks the previous 1-minute low |
| **4. Stop** | 3-5 pips below the 15-minute low of the dip | 3-5 pips above the 15-minute high of the rise |
| **5. Target, first half** | 1:3, then move the stop to the entry | 1:3, then move the stop to the entry |
| **5b. Target, second half** | The next earlier session high that is at least 3R away | The next earlier session low that is at least 3R away |
| **6. Cancel** | Orders only in London or New York; Asia is only marked. Not filled by its end | Same |
| **No trade if** | The 15-minute candle that dips closes below the session high | The 15-minute candle that rises closes above the session low |

**1-hour MSS:** the same definition as Pivot 50 Reversal: a close beyond the swing just before the lowest low (or highest high). The Pivot 50 scratch rule is not applied here, because this strategy does not use the 50% level (Claude's reading).

**Which levels count:** the high or low of any finished session from the same trading day (user's rule). Since 2027-01-01 the sessions are Asia 20:00-00:00, London 02:00-05:00 and New York 07:00-10:00 in summer time or 08:00-11:00 in winter time. Sydney is not used. Trade 1 used the Sydney high, so it would not qualify now.

**Exit (user's rule, 2027-01-01):** half and half, used from trade 2 on. It needs at least 0.02 lot, because 0.01 lot cannot be split. Other exits are still compared in the [trade log](bullish/README.md).

The entry, stop and cancel rules are carried over from Pivot 50 Reversal, with the same definitions. The order is placed only after the 15-minute close.

### Not decided yet

- What to do with the second half when no session high (or low) is at least 3R away. Claude's suggestion: close everything at 1:3
- After a failed close, can the same level be used again later?

## What sets it apart

| Similar idea | Difference |
|---|---|
| [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | Enters near the turn, at the 1-hour pivot's 50%. This enters later, at a session high that has already broken |
| [BOS FVG Continuation](../bos-fvg-continuation/README.md) | Breaks an older swing high, not a session high, and enters at a 1-minute gap |
| Liquidity sweep reversal | There, price takes a high and **fails**. Here it takes the high, closes above it, and holds |

## Evidence [T]

**Not passed.** With the user's current sessions it lost 0.12R over 3,947 trades on all markets, 2009 to 2026. With the earlier sessions and the corrected 1-hour MSS: 1,482 trades on gold and EUR/USD, 2018 to 2026, 24.3% reached 1:3, average -0.14R after cost. On unseen currency data from 2009 to 2017 it lost 0.14R again, over 2,843 trades. The looser first version averaged -0.10R ([full results](../../tests/README.md)).

Earlier, a plain retest of a broken high in gold, in a trend, at 2:1 with 0.8 pips cost, averaged about -0.07R on 15-minute, +0.02R on 1-hour and +0.25R on 4-hour. None was proven ([results](../../../research/pattern-search/README.md)).
