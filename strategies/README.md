# Strategies

Each strategy goes in the folder for its type, with bullish and bearish trades kept apart.

| Type | What it means | Strategies |
|---|---|---|
| [Reversal](reversal/README.md) | The move before it ends, and price turns the other way | [Pivot 50 Reversal](reversal/pivot-50-reversal/README.md) |
| [Continuation](continuation/README.md) | The trend pauses or retests a broken level, then carries on the same way | [Session Retest Continuation](continuation/session-retest-continuation/README.md), [BOS FVG Continuation](continuation/bos-fvg-continuation/README.md) |
| [Pullback](pullback/README.md) | The trend dips back to a level, and the entry is taken at that level, with the trend | [Demand Zone Pullback](pullback/demand-zone-pullback/README.md) |

**Continuation or pullback?** Continuation enters **after a level has broken**, on the break or on a retest of it. Pullback enters on a dip inside the trend, with no fresh break.

```
strategies/
  _template/               copied for each new strategy
  reversal/ continuation/ pullback/
    <strategy-name>/
      README.md            rules for both directions
      bullish/             README.md (trade log) and images/
      bearish/             README.md (trade log) and images/
```
