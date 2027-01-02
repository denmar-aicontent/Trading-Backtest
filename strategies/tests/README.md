# Backtest results

This page covers Pivot 50 Reversal and Session Retest Continuation. Demand Zone Pullback has its results on [its own page](../pullback/demand-zone-pullback/README.md).

Run 2027-01-01 on 1-minute prices with 0.8 pips cost. Rules and pass mark were saved before each run. All results are **[T]**, tested here.

**Neither strategy has passed. Version 3 is the current one.**

| Average after cost, gold + EUR/USD 2018-2026 | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| Version 1: first rules | -0.07R (567) | -0.10R (1,839) |
| Version 2: corrected MSS and scratch rule | -0.07R (150) | -0.14R (1,482) |
| **Version 3: liquidity sweep required for Pivot 50** | **+0.03R (48)** | unchanged |

## News rule: nothing opened 08:15-08:45 on US jobs report days

Rule and pass mark fixed before the run. All markets, 2009-2026, after cost.

| Trades filled 08:15-08:45 | Jobs days (blocked) | Other days |
|---|---|---|
| **All three strategies** | **-0.19R (45)** | -0.08R (611) |
| Pivot 50 | -1.05R (2) | +0.27R (6) |
| Session Retest | +0.22R (24) | -0.12R (468) |
| BOS FVG | -0.62R (19) | +0.05R (137) |

- **Not supported on average results:** the blocked trades were worse, but well within luck (z -0.4).
- **Pivot 50 is almost untouched.** The rule blocks 2 of 49 trades, both losses: +0.09R becomes +0.14R. Two trades prove nothing.
- **The danger is the jump past the stop.** In random trades opened at 08:15-08:29 on jobs days, 7% of the losers closed more than 1 pip beyond the stop, against under 1% on other days. The worst lost 7.7R, on gold, with a 30-pip stop.
- **Wide spreads hurt.** If the cost is 5 pips instead of 0.8 (an assumption), random currency trades in this window lose about 0.33R each and gold about 0.11R.
- 1-minute prices hide part of the slippage, so real fills can be worse.
- The rule does not protect a trade opened earlier that is still running at 08:30.
- **Decision:** the user left the rule out (2027-01-02). Trades on jobs report days are marked in the log instead.

[Output](news_rule_results.txt) · [test](news_rule_test.py)

## The user's sessions: Asia, London, New York

Current rules since 2027-01-01. Asia 20:00-00:00, London 02:00-05:00, New York 07:00-10:00 in summer time (UTC-4) and 08:00-11:00 in winter time (UTC-5). Sydney removed. **Asia is only marked, with no orders**, decided by the user after seeing the table below. All markets, 2009-2026, after cost.

| Current rules | Trades | Reached 1:3 | Average after cost |
|---|---|---|---|
| **Pivot 50, four criteria** | **49** | **28.6%** | **+0.09R** |
| BOS FVG, the user's rules | 1,554 | 22.3% | -0.17R |
| BOS FVG, direct entry | 439 | 26.0% | -0.02R |
| Session Retest | 3,947 | 24.2% | -0.12R |

With orders in Asia as well, before that decision:

| Strategy | All | Asia | London | New York |
|---|---|---|---|---|
| **Pivot 50, four criteria** | **-0.18R (69)** | -0.85R (20) | -0.16R (18) | +0.24R (31) |
| BOS FVG, the user's rules | -0.14R (2,204) | -0.07R (654) | -0.14R (724) | -0.20R (826) |
| BOS FVG, direct entry | -0.02R (612) | -0.05R (174) | +0.05R (156) | -0.05R (282) |
| Session Retest | -0.12R (3,947) | no trades | -0.13R (1,712) | -0.11R (2,235) |

- **None passed.**
- **Asia is the weak spot for Pivot 50:** 1 of 20 trades reached 1:3. An earlier test also showed heavy losses at those hours, but on mostly the same trades, so it is not separate proof.
- **Without Asia, Pivot 50 made +0.09R (49 trades),** within luck: +0.28R in 2009-2017 and -0.05R in 2018-2026. Asia was dropped after its loss was seen, so this number flatters the strategy. Only new trades can confirm it.
- **The result is fragile.** New York made +0.24R with these hours, +0.23R at 08:00-11:00 all year, and +0.49R at 08:00-11:00 in summer and 07:00-10:00 in winter. All rest on the same 31 or so trades, so do not pick hours from them.
- Session Retest has no Asia trades, because no session has finished earlier in the same trading day.
- The New York hours were corrected by the user after a first run. All versions are in the output.

[Output](sessions_results.txt) · [test](sessions_test.py)

## BOS FVG Continuation (earlier killzones)

Rules fixed before the run. Gold, EUR/USD, GBP/USD, USD/JPY and AUD/USD, 2009-2026, after the 0.8-pip cost.

| Version | Trades | Reached 1:3 | Average after cost |
|---|---|---|---|
| **The user's rules** | **1,496** | **22.4%** | **-0.17R** |
| Only after a sweep | 1,083 | 23.2% | -0.14R |
| Only after a touch and bounce | 415 | 20.5% | -0.25R |
| The user's rules, no killzone | 4,626 | 24.5% | -0.09R |
| Direct entry as on trade 1, killzone | 429 | 27.0% | +0.03R |
| Direct entry as on trade 1, no killzone | 2,350 | 26.2% | -0.01R |

- **Not passed, and the loss is not bad luck** (z -3.8). It lost -0.17R in both 2009-2017 and 2018-2026.
- **Worse than random entries** by 0.14R (z -3.2), before cost. A likely reason: when price falls all the way back to where the break started, the break has often failed.
- **Gold lost less:** -0.08R over 306 trades, within luck of zero.
- **No setting rescued it:** bounce strength, a 3-pip stop, more old highs, or aiming for the recent high (-0.14R).
- **Direct entry is about break-even, not an edge.** Its stop here is below the low of the move, not the 8.4 pips of trade 1.
- **Longest losing run:** 21 trades.
- The killzone did not help here, unlike in the small Pivot 50 test below.
- Exits and entries were checked with separate code on all 155 EUR/USD trades from 2018-2026: no mismatch.

[Output](bos_fvg_results.txt) · [test](bos_fvg.py)

## The user's four entry criteria (earlier killzones, 02:00-05:00 and 07:00-10:00)

Bias alignment, high-probability zone in discount or premium, liquidity sweep with a market shift, and killzone only. All markets, 2009-2026.

| Pivot 50 | Trades | Reached 1:3 | Average after cost |
|---|---|---|---|
| Version 3 | 238 | 26.5% | 0.00R |
| + discount / premium | 230 | 26.5% | 0.00R |
| + killzone | 51 | 33.3% | +0.28R |
| **All four criteria** | **48** | **33.3%** | **+0.28R** |

- **Not passed.** The likely range for the true average is about -0.2R to +0.8R, so a losing strategy still fits these numbers.
- **The killzone did all the work.** Bias and sweep were already in version 3, and discount removed only 8 trades.
- **Positive in both periods:** +0.47R in 2009-2017 and +0.13R in 2018-2026. New York made +0.49R (31), London lost 0.11R (17). Too few to choose between them.
- **About 3 trades a year** across five markets.
- **All of this data had been used before**, so only new trades can confirm it. In earlier tests of other setups, killzones made no reliable difference ([results](../../research/ict/README.md)).
- A stricter bias rule, no opposite 1-hour shift since the MSS, rejects journal trade 1 and did not help (-0.02R, 104 trades).

[Output](criteria_results.txt) · [test](criteria_test.py)

## Version 3: Pivot 50 with a required sweep

The user made the sweep a required rule on 2027-01-01, after seeing the sweep test below. So these are the same trades, **not a fresh test**.

- **Not passed.** All markets and years: 156 trades, -0.01R on average, about break-even.
- Gold 2018-2026 +0.42R (22 trades), EUR/USD -0.31R (26), gold 2009-2017 -0.03R (20), three other pairs -0.02R (88).
- About 5 trades a year on gold and EUR/USD together, so history on those two alone cannot settle it.
- Longest losing run on gold and EUR/USD: 8. Worst drawdown: 12R.
- Sydney and Asia fills lost 0.81R on average (16 trades). This was noticed afterwards among many groups, so it is not a rule. Journal trade 1 filled in London.

### On unseen data: supported, not passed

EUR/USD, GBP/USD, USD/JPY and AUD/USD from 2009 to 2017. Pivot 50 had never been run on this data. Rules and pass mark were saved first, and it was run once.

| Pivot 50, average after cost | With a sweep | Without a sweep |
|---|---|---|
| Data the rule was made on | -0.01R (156) | -0.21R (294) |
| **Unseen data** | **+0.02R (82)** | **-0.22R (193)** |
| Both together | 0.00R (238) | -0.21R (487) |

- **The sweep rule repeated:** about 0.2R better both times. The gap is still not beyond luck (z 1.6 on everything).
- **No profit shown:** Pivot 50 breaks even after cost. 26.8% reached 1:3 on the unseen data.
- **Uneven:** -0.32R before July 2013 and +0.42R after. GBP/USD made +0.55R (20 trades), AUD/USD lost 0.25R (25).
- **A small edge cannot be ruled in or out.** Showing +0.10R a trade reliably would take over 1,000 trades.
- Session Retest lost again on this data: -0.14R over 2,843 trades.

[Unseen-data output](pivot_unseen_results.txt) · [test](pivot_unseen.py)

[Full output](results.txt)

## Version 2: the user's corrected rules

[Full output](results_v2.txt)

Reviewing a losing gold short from 23 January 2025, the user pointed out two faults in version 1:

1. **1-hour MSS.** Version 1 accepted any small low inside a range. Version 2 needs a close below the last swing low before the **highest high** (mirrored for longs).
2. **Scratch rule (Pivot 50).** If price comes back to the pivot's 50% before the 1-hour MSS, there is no trade.

That trade no longer exists in version 2, and both journal trades are still found exactly.

| Gold + EUR/USD, 2018-2026 | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| Trades (version 1) | 150 (567) | 1,482 (1,839) |
| Reached 1:3 before the stop | 24.7% | 24.3% |
| **Average after cost** (version 1) | **-0.07R** (-0.07R) | **-0.14R** (-0.10R) |
| Against random entries, before cost | 0.08R better, within luck | 0.05R worse |
| First 60% / last 40% | +0.05 / -0.25R | -0.15 / -0.11R |
| Longest losing run | 21 | 23 |
| Gold 2009-2017 | -0.34R (68) | -0.05R (726) |
| GBP/USD, USD/JPY, AUD/USD | -0.12R (231) | -0.15R (2,144) |

- **Pivot 50, all markets and years together:** -0.14R over 449 trades.
- **The scratch rule pointed the right way on gold and EUR/USD:** -0.07R with it, -0.12R without. That gap is within luck.
- **Cancelling the order when price reaches 1:3 first** (side test, not a user rule yet): -0.09R and -0.15R, no help.
- **Some variations of Pivot 50 were positive**, such as wider 15-minute swings (+0.16R, 105 trades). With 13 variations and so few trades, that is expected by luck.
- **Pivot 50 now has few trades**, about 17 a year on gold and EUR/USD. A small edge could hide in that, but nothing here shows one.

## Liquidity sweep before the 1-hour MSS

The user's idea: price takes an old low where liquidity has built up, then tends to go the other way. Definition, fixed before the run: the turn breaks a low that stood out for a full trading day on each side, and the MSS candle closes back above it (mirrored for shorts). On the journal trade this finds the 24 June low of 3958.70.

| Pivot 50, average after cost | With a sweep | Without |
|---|---|---|
| Gold + EUR/USD, 2018-2026 | **+0.03R** (48) | -0.12R (102) |
| Gold only | +0.42R (22) | -0.33R (45) |
| EUR/USD only | -0.31R (26) | +0.05R (57) |
| Gold 2009-2017, GBP/USD, USD/JPY, AUD/USD | -0.02R (108) | -0.26R (192) |
| **Everything** | **-0.01R** (156) | **-0.21R** (294) |

- **Not passed.** Trades with a sweep did better, about break-even instead of a loss, but the gap is still within luck and EUR/USD showed the opposite.
- **Session Retest Continuation:** no clear help, -0.12R with a sweep and -0.17R without on gold and EUR/USD, and the reverse on the other data.
- **Price did not go further after a sweep.** Over the next trading day it went the way of the MSS 50.3% of the time with a sweep (2,433 cases) and 50.2% without (5,099).

[Output](sweep_results.txt) · [test](sweep_test.py)

## Version 1

Kept for the record ([full output](results_v1.txt)).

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

### By market and direction

Net average per trade in R (number of trades):

| | Pivot 50 Reversal | Session Retest Continuation |
|---|---|---|
| **Gold longs** | **+0.19 (144)** | **+0.09 (506)** |
| Gold shorts | -0.25 (132) | -0.18 (401) |
| EUR/USD longs | -0.14 (162) | -0.16 (472) |
| EUR/USD shorts | -0.08 (129) | -0.18 (460) |
| GBP/USD, USD/JPY, AUD/USD | -0.14 (855) | -0.15 (2,570) |

**Gold longs were the only lead, and it then failed on older gold (below).** They were positive in both parts of the period for both strategies, and beat random gold longs by 0.19R and 0.14R before cost. That was within luck (z 1.3 and 1.5), and the group was picked after seeing the results. Every trade in the journal so far is a gold long.

### Gold longs on older data: rejected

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

### Other findings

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

[trades_to_review.xlsx](trades_to_review.xlsx) lists all 3,401 losing trades and the 1,107 winners under the version 3 rules, with the swept level for Pivot 50 for comparison, with New York times and prices, for replay on a chart. Made by [export_trades.py](export_trades.py).

On gold and EUR/USD, 34% of losing trades were 1R or more in profit first, and 11% were 2R or more. Coin-flip entries would give 33% and 11% as well, so the losers show no sign of a stop or target problem.

[Full results](results.txt) · [backtest](backtest.py) · [sensitivity](sensitivity.py) · [gold longs](gold_longs.py) · [older gold](old_gold.py)
