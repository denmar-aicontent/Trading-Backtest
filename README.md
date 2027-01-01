# Trading-Backtest

Testing all patterns I see in the chart. This is my trading journal: one folder per pattern, with every chart example and its result logged inside.

## Pattern summary

| Pattern | Direction | How to recognise it | Examples | Wins | Losses | Break-even | Win rate | Avg R |
|---|---|---|---|---|---|---|---|---|
| [Bullish order block](patterns/bullish-order-block/README.md) | Bullish | Last red candle before a strong move up; price returns to it | 1 | 0 | 0 | 0 | - | - |

Win rate = wins ÷ (wins + losses). Open trades and examples with no known result count as examples only. Avg R uses only trades with a recorded R.

## Easily confused patterns

| Pattern A | Pattern B | How to tell them apart |
|---|---|---|
| [Bullish order block](patterns/bullish-order-block/README.md) | Fair value gap (not logged yet) | Order block is a candle; a fair value gap is the space between candles |

## Research

Background knowledge with graded sources: [index](research/README.md) · [universal](research/universal/README.md) · [forex](research/forex/README.md) · [gold](research/gold/README.md) · [crypto](research/crypto/README.md) · [ICT concepts, tested](research/ict/README.md) · [pattern search](research/pattern-search/README.md)

## Layout

```
research/                  knowledge base, one folder per market plus universal
patterns/
  _template/README.md      copied for each new pattern
  <pattern-name>/
    README.md              rules, what sets it apart, trade log
    images/                YYYY-MM-DD_SYMBOL_TIMEFRAME_NN.png
```
