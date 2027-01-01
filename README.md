# Trading-Backtest

My trading journal: every strategy and chart pattern I use, with each example and its result logged inside.

## Strategies

| Type | Strategy | Direction | Trades | Wins | Losses | Break-even | Win rate | Avg R |
|---|---|---|---|---|---|---|---|---|
| Reversal | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | [Bullish](strategies/reversal/pivot-50-reversal/bullish/README.md) | 1 (open) | 0 | 0 | 0 | - | - |
| Reversal | [Pivot 50 Reversal](strategies/reversal/pivot-50-reversal/README.md) | [Bearish](strategies/reversal/pivot-50-reversal/bearish/README.md) | 0 | 0 | 0 | 0 | - | - |
| [Continuation](strategies/continuation/README.md) | _None yet_ | | | | | | | |
| [Pullback](strategies/pullback/README.md) | _None yet_ | | | | | | | |

**Pivot 50 Reversal:** after a 1-hour structure shift, price returns to the 50% of the candle where it turned. The 15-minute chart confirms, and the 1-minute gives the entry.

## Chart patterns

| Pattern | Direction | How to recognise it | Examples | Wins | Losses | Break-even | Win rate | Avg R |
|---|---|---|---|---|---|---|---|---|
| _No patterns logged yet_ | | | | | | | | |

Win rate = wins ÷ (wins + losses). Open trades and examples with no known result count as examples only. Avg R uses only trades with a recorded R.

## Easily confused

| This | Looks like | How to tell them apart |
|---|---|---|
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
