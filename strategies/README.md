# Strategies

Each strategy goes in the folder for its type, with bullish and bearish trades kept apart.

| Type | What it means | Strategies |
|---|---|---|
| [Reversal](reversal/README.md) | The move before it ends, and price turns the other way | [Pivot 50 Reversal](reversal/pivot-50-reversal/README.md) |
| [Continuation](continuation/README.md) | The trend pauses, then breaks out the same way | None yet |
| [Pullback](pullback/README.md) | The trend dips back to a level, and the entry is taken at that level, with the trend | None yet |

**Continuation or pullback?** Continuation enters on the **break** out of a pause. Pullback enters on the **dip**, before any new high or low.

```
strategies/
  _template/               copied for each new strategy
  reversal/ continuation/ pullback/
    <strategy-name>/
      README.md            rules for both directions
      bullish/             README.md (trade log) and images/
      bearish/             README.md (trade log) and images/
```
