# Session Retest Continuation

- **Type:** continuation (the user's choice)
- **Status:** rules being set, **not backtested yet**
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
| **5. Target** | 1:3 | 1:3 |
| **6. Cancel** | Not filled by the end of the session | Not filled by the end of the session |
| **No trade if** | The 15-minute candle that dips closes below the session high | The 15-minute candle that rises closes above the session low |

**Which levels count:** the high or low of any finished session from the same trading day (user's rule). The day starts at 18:00 New York time with Sydney.

Steps 3 to 6 are carried over from Pivot 50 Reversal, with the same definitions. The order is placed only after the 15-minute close.

### Not decided yet

- **Take profit:** 1:3 is still the rule. Two alternatives are being compared in the [trade log](bullish/README.md): the next session high at 3R or more, and the swing high
- After a failed close, can the same level be used again later?

## What sets it apart

| Similar idea | Difference |
|---|---|
| [Pivot 50 Reversal](../../reversal/pivot-50-reversal/README.md) | Enters near the turn, at the 1-hour pivot's 50%. This enters later, at a session high that has already broken |
| Liquidity sweep reversal | There, price takes a high and **fails**. Here it takes the high, closes above it, and holds |

## Evidence [T]

Not tested. The nearest thing tested here is a plain retest of a broken high in gold, in a trend, at 2:1 with 0.8 pips cost: about -0.07R on 15-minute, +0.02R on 1-hour and +0.25R on 4-hour. None was proven ([results](../../../research/pattern-search/README.md)).
