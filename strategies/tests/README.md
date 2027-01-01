# Backtest results

Run 2027-01-01 on 1-minute prices, January 2018 to November 2026, with 0.8 pips cost. Rules and pass mark were saved before the run. All results are **[T]**, tested here.

**Neither strategy passed. Coded as written, both lost money after costs and did no better than random entries.**

| Gold + EUR/USD | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| Trades | 567 | 1,839 |
| Reached 1:3 before the stop | 24.9% | 25.1% |
| Average per trade before cost | -0.01R | -0.02R |
| Random entries before cost | +0.02R | -0.01R |
| **Average per trade after cost** | **-0.07R** | **-0.10R** |
| First 60% / last 40% of the period | -0.06 / -0.09R | -0.13 / -0.06R |
| Longest losing run | 19 | 24 |
| Worst drawdown | 62R | 222R |

A 1:3 target needs 25% wins to break even before cost. Both strategies landed almost exactly there, which is what chance gives.

## By market and direction

Net average per trade in R (number of trades):

| | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| **Gold longs** | **+0.19 (144)** | **+0.09 (506)** |
| Gold shorts | -0.25 (132) | -0.18 (401) |
| EUR/USD longs | -0.14 (162) | -0.16 (472) |
| EUR/USD shorts | -0.08 (129) | -0.18 (460) |
| GBP/USD, USD/JPY, AUD/USD | -0.14 (855) | -0.15 (2,570) |

**Gold longs were the only lead, and it then failed on older gold (below).** They were positive in both parts of the period for both strategies, and beat random gold longs by 0.19R and 0.14R before cost. That was within luck (z 1.3 and 1.5), and the group was picked after seeing the results. Every trade in the journal so far is a gold long.

## Gold longs on older data: rejected

Gold from March 2009 to December 2017 had never been used. Rules and pass mark were saved first.

| Gold longs | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| 2018-2026, where the lead was found | +0.19R (144) | +0.09R (506) |
| **2009-2017, unseen** | **-0.09R (150)** | **-0.18R (434)** |
| Reached 1:3 in 2009-2017 | 24.0% | 22.8% |
| Against random gold longs, before cost | 0.03R worse | 0.06R worse |
| Both periods together | +0.05R (294) | -0.04R (940) |
| Result | **Rejected** | **Rejected** |

Both lost in the 2009-2012 and the 2013-2017 halves. Session Retest gold shorts made +0.05R (473) here, but lost 0.18R in 2018-2026, so that is not a lead either.

## Other findings

- **Half and half did not help:** -0.10R, against -0.09R when closing everything at 1:3.
- **Changing Claude's number choices did not help:** 10 variations of swing size, stop buffer, setup life and a required sweep all lost money ([results](results.txt)).
- **Costs hurt most on tight stops.** The typical EUR/USD stop was 8 to 11 pips, so 0.8 pips took about 0.08 to 0.10R per trade.

## How far to trust this

- The code finds both journal trades on its own, with the same entry and stop.
- It uses no future prices: signals do not change when later data is removed.
- HistData's clock follows New York up to 2018 and London from 2019. 18 days in 2018 were first one hour off; everything was rerun after the fix and no verdict changed.
- February-July 2023 is missing for all markets. Swap is not included. Order fills assume a touch is enough, which is slightly generous.
- Where the user gave no number, Claude chose one. They are listed at the top of [backtest.py](backtest.py).
- **The code takes every setup.** A person skips some, and that judgement is not tested here. The journal is where it can show.

## Trades to review

[trades_to_review.xlsx](trades_to_review.xlsx) lists all 5,305 losing trades and the 1,732 winners for comparison, with New York times and prices, for replay on a chart. Made by [export_trades.py](export_trades.py).

On gold and EUR/USD, 33% of losing trades were 1R or more in profit first, and 11% were 2R or more. Coin-flip entries would give 33% and 11% as well, so the losers show no sign of a stop or target problem.

[Full results](results.txt) · [backtest](backtest.py) · [sensitivity](sensitivity.py) · [gold longs](gold_longs.py) · [older gold](old_gold.py)
