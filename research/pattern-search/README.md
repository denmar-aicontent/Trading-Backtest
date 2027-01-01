# Pattern search: reversal, continuation and pullback

**Verdict: no combination is proven.** The two best leads were then tested on five new markets, and **both failed**. All results are from tests here **[T]**; tags are explained in [the research index](../README.md).

I combined 15 chart locations with 6 candlesticks and trend or time filters, on 15-minute, 1-hour and 4-hour charts of EUR/USD, gold and Bitcoin (2018-2026).

| Stage | Data | Left standing |
|---|---|---|
| Search | First half | 11 of 1,996 (luck alone: about 12) |
| Check | Next quarter | **0** |
| Confirm | Last quarter | **0** |

The 11 finalists averaged **+0.24R** a trade in the search half and **-0.08R** on data they had not seen. That is what picking the best-looking backtest usually gives you.

## The two best leads failed on new markets

GBP/USD, USD/JPY, AUD/USD, silver and Ethereum were never used in the search. Rules and pass mark were saved before the run.

| | Trend pullback + engulfing | Double bottom / double top |
|---|---|---|
| Net per trade, original three markets | +0.20R | +0.20R |
| **Net per trade, five new markets** | **+0.03R** (708 trades) | **+0.03R** (640 trades) |
| Win rate, new markets | 37% | 37% |
| GBP/USD | +0.16 | +0.06 |
| USD/JPY | -0.07 | -0.10 |
| AUD/USD | +0.06 | -0.14 |
| Silver | -0.12 | +0.15 |
| Ethereum | +0.12 | +0.13 |
| Result | Not passed | Not passed |

Most of the profit disappeared, and what is left is within luck. In the newer half of the new-market data, both lost money or roughly broke even. Costs: 0.8 pips round trip on the currency pairs and EUR/USD and gold; 10 basis points assumed on crypto and silver. [Results](tests/unseen_results.txt).

## How they looked in the search

Neither passed the search either. Both stayed profitable after costs in all three periods with the markets combined, but the margin over ordinary entries was too small to rule out luck. I picked them out after seeing the results, which flatters them.

| | Trend pullback + engulfing | Double bottom / double top |
|---|---|---|
| Type | Pullback | Reversal |
| Chart | 1-hour | 4-hour |
| Trades, all data | 495 | 390 |
| Win rate at 2:1 (33% breaks even before costs) | 42% | 42% |
| Net per trade: search / check / confirm | +0.23 / +0.12 / +0.20R | +0.23 / +0.28 / +0.08R |
| Net by market: EUR/USD / gold / Bitcoin | +0.08 / +0.25 / +0.23R | +0.33 / +0.08 / +0.18R |
| Weak spot | EUR/USD and gold each lost in one period | Fading: weakest in the newest period. On 1-hour it made nothing |

### Rules: trend pullback + engulfing (long; mirror for short)

1. EMA 50 is above EMA 200, and price is above EMA 200.
2. Price dips to the EMA 20 within the last 3 candles and closes back above it.
3. A bullish engulfing candle forms: its body covers the previous red body and is at least half the ATR (20).
4. The engulfing candle opens between 7am and noon, New York time.
5. Enter at the next candle's open. Stop 0.1 ATR below the lowest of the last 3 candles. Target 2:1.

Without the engulfing candle the same pullback lost 0.08R a trade, so here the candlestick did the work.

### Rules: double bottom (mirror for double top)

1. Two swing lows within half an ATR of each other, 8 to 60 candles apart.
2. The peak between them (the neckline) is at least 1.5 ATR higher.
3. A candle closes above the neckline, before price breaks the lows.
4. Enter at the next open. Stop 0.1 ATR below the lowest of the last 3 candles, **not** below the whole pattern. Target 2:1.

## What did each part do?

Average net R per trade, all markets and years, location alone:

| Type | Location | 15-min | 1-hour | 4-hour |
|---|---|---|---|---|
| Reversal | Double bottom / top break | -0.15 | -0.01 | **+0.20** |
| Reversal | Inverse / normal head and shoulders | -0.22 | -0.07 | -0.19 |
| Reversal | Sweep of old low / high | -0.24 | -0.11 | -0.07 |
| Reversal | RSI divergence | -0.28 | -0.15 | -0.08 |
| Reversal | Support or resistance holds | -0.29 | -0.16 | -0.08 |
| Reversal | RSI below 30 / above 70 | -0.34 | -0.24 | -0.18 |
| Reversal | Outside Bollinger Band | -0.37 | -0.20 | -0.14 |
| Continuation | 20-candle breakout | -0.14 | -0.03 | **+0.10** |
| Continuation | Flag break | -0.18 | -0.04 | **+0.07** |
| Continuation | Squeeze break | -0.18 | -0.08 | +0.03 |
| Pullback | To EMA 20 | -0.34 | -0.12 | -0.01 |
| Pullback | To EMA 50 | -0.34 | -0.13 | -0.04 |
| Pullback | 50-79% retracement | -0.36 | -0.12 | -0.09 |
| Pullback | Into fair value gap | -0.23 | -0.06 | -0.04 |
| Pullback | Retest of broken level | -0.31 | -0.15 | -0.06 |

The 4-hour breakout and flag profits are mostly the market's own trend: they barely beat, or did not beat, other entries in the same direction.

Average R each candlestick **added** to a location, before costs:

| Candlestick | 15-min | 1-hour | 4-hour |
|---|---|---|---|
| Morning / evening star | +0.02 | +0.04 | +0.05 |
| Strong full-body candle | 0.00 | +0.05 | +0.05 |
| Engulfing | +0.01 | +0.01 | -0.03 |
| Tweezer | 0.00 | +0.02 | -0.02 |
| Pin bar | -0.04 | -0.03 | +0.01 |
| Inside-bar break | -0.04 | -0.02 | -0.01 |

## What to take from this

1. **Candlesticks are weak on their own.** At best they added about 0.05R, and pin bars and inside bars added nothing.
2. **Every location lost money on 15-minute charts** after costs. Slower charts did better.
3. **Buying just because RSI is under 30 was among the worst ideas**, and so was the mirror-image short.
4. **More confluence means fewer trades**, which makes a lucky result easier to mistake for a good one.

## Limits

- Costs are assumed: 0.8 basis points EUR/USD, 1.2 gold, 10 Bitcoin, round trip. Swap and funding are not included.
- Each setup was compared with other entries in the same hour, year and direction, using the same stop rule. Trades close after 96 candles at the latest.
- Every pattern had to be turned into fixed numbers. Your eye may pick better ones, which is what the journal can show.
- All eight markets have now been used for these two leads. Any further fair test needs new trades.
- This page's search tables use the first cost assumptions. With 0.8 pips on EUR/USD and gold the verdict is the same: no finalist passed the check ([results](tests/results_0.8pips.txt)).

[Search script](tests/pattern_search.py), [closer look](tests/leads.py), [new-market test](tests/unseen_markets.py), [full results](tests/results.txt).
