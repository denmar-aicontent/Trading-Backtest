# Trading-Backtest

My trading journal: every strategy and chart pattern I use, with each example and its result logged inside.

## Strategies

| Type | Strategy | Direction | Trades | Wins | Losses | Break-even | Win rate | Avg R |
|---|---|---|---|---|---|---|---|---|
| Reversal | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | [Bullish](strategies/reversal/pivot-50-reversal/bullish/README.md) | 1 | 1 | 0 | 0 | 100% | +3.0 |
| Reversal | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | [Bearish](strategies/reversal/pivot-50-reversal/bearish/README.md) | 0 | 0 | 0 | 0 | - | - |
| Continuation | [Session Retest Continuation](strategies/continuation/session-retest-continuation/README.md) | [Bullish](strategies/continuation/session-retest-continuation/bullish/README.md) | 1 | 1 | 0 | 0 | 100% | +3.0 |
| Continuation | [Session Retest Continuation](strategies/continuation/session-retest-continuation/README.md) | [Bearish](strategies/continuation/session-retest-continuation/bearish/README.md) | 0 | 0 | 0 | 0 | - | - |
| Continuation | [BOS FVG Continuation](strategies/continuation/bos-fvg-continuation/README.md) | [Bullish](strategies/continuation/bos-fvg-continuation/bullish/README.md) | 1 | 1 | 0 | 0 | 100% | +14.7 |
| Continuation | [BOS FVG Continuation](strategies/continuation/bos-fvg-continuation/README.md) | [Bearish](strategies/continuation/bos-fvg-continuation/bearish/README.md) | 0 | 0 | 0 | 0 | - | - |
| Pullback | [Demand Zone Pullback](strategies/pullback/demand-zone-pullback/README.md) | [Bullish](strategies/pullback/demand-zone-pullback/bullish/README.md) | 0 | 0 | 0 | 0 | - | - |
| Pullback | [Demand Zone Pullback](strategies/pullback/demand-zone-pullback/README.md) | [Bearish](strategies/pullback/demand-zone-pullback/bearish/README.md) | 0 | 0 | 0 | 0 | - | - |

**Pivot 50 Reversal:** after a 1-hour structure shift, price returns to the 50% of the candle where it turned. The 15-minute chart confirms, and the 1-minute gives the entry. Use the [entry checklist](strategies/reversal/pivot-50-reversal/checklist.md) before every trade.

**Session Retest Continuation:** after a 1-hour structure shift, price takes out a session high, dips back to it and carries on. Same 1-minute entry.

**BOS FVG Continuation:** in a trend, the 1-hour closes beyond the old swing high and the 15-minute breaks structure. After a sweep or a strong bounce, entry at the middle of the new 1-minute fair value gap. Backtested and lost (-0.17R over 1,496 trades).

One trade is far too few to judge a win rate. **No strategy has passed a backtest yet:** Pivot 50 breaks even (0.00R over 238 trades, all markets, 2009-2026). With the user's four entry criteria and current sessions it lost 0.18R over 69 trades, mostly in Asia; the earlier hours made +0.28R over 48. Both are within luck, and Session Retest lost 0.14R per trade on gold and EUR/USD. Demand Zone Pullback made +0.01R on gold and EUR/USD (226 trades), -0.05R on everything, and -0.16R on unseen currency data from 2009 to 2017 ([results](strategies/tests/README.md)).

## Chart patterns

| Pattern | Direction | How to recognise it | Examples | Wins | Losses | Break-even | Win rate | Avg R |
|---|---|---|---|---|---|---|---|---|
| _No patterns logged yet_ | | | | | | | | |

Win rate = wins ÷ (wins + losses). Open trades and examples with no known result count as examples only. Avg R uses only trades with a recorded R.

## Easily confused

| This | Looks like | How to tell them apart |
|---|---|---|
| [Session Retest Continuation](strategies/continuation/session-retest-continuation/README.md) | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | The reversal enters near the turn. The continuation enters later, at a session high that has already broken |
| [BOS FVG Continuation](strategies/continuation/bos-fvg-continuation/README.md) | [Session Retest Continuation](strategies/continuation/session-retest-continuation/README.md) | The retest enters back at a session high. This one enters at a 1-minute gap after an older swing high breaks |
| [BOS FVG Continuation](strategies/continuation/bos-fvg-continuation/README.md) | [Demand Zone Pullback](strategies/pullback/demand-zone-pullback/README.md) | The pullback uses a 15-minute candle as its zone. This one uses a 1-minute gap |
| [Demand Zone Pullback](strategies/pullback/demand-zone-pullback/README.md) | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | Pivot 50 waits for the 1-hour turning candle and confirms on lower timeframes. The pullback buys a 15-minute zone higher up with a plain limit order |
| [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | Plain order block | An order block is bought directly. This waits for a 15-minute shift and a 1-minute entry |
| [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | Fair value gap | The pivot is a candle. A fair value gap is the space between candles |

## Research

Background knowledge with graded sources: [index](research/README.md) · [universal](research/universal/README.md) · [forex](research/forex/README.md) · [gold](research/gold/README.md) · [crypto](research/crypto/README.md) · [ICT concepts, tested](research/ict/README.md) · [pattern search](research/pattern-search/README.md)

## Layout

```
strategies/                full trading plans with entry, stop and target
  reversal/ continuation/ pullback/
    <strategy-name>/       README.md (rules), bullish/ and bearish/ (trade logs and images)
patterns/                  chart shapes on their own, one folder per pattern
research/                  knowledge base and tests
```
