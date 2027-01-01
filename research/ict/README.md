# ICT (Inner Circle Trader) concepts

**Verdict: none of the 11 setups tested made reliable money after costs.** Use ICT as a shared language for describing charts, not as proof that a trade will work.

Definitions are from [theinnercircletraders.com](https://www.theinnercircletraders.com/ict-trading-education/), an independent site not affiliated with ICT's creator, Michael Huddleston. They are tagged **[P]**, practitioner teaching. Verdicts are tagged **[T]**, tested here. Tags are explained in [the research index](../README.md).

## Results [T]

Average profit per trade in R at a 2:1 target. **Edge** = better than random entries, before costs. **Net** = after costs.

| Setup | EUR/USD edge / net | Gold edge / net | Bitcoin edge / net | Verdict |
|---|---|---|---|---|
| Inverse FVG | +0.04 / -0.06 | +0.05 / -0.01 | +0.08 / -0.12 | **Small edge, smaller than costs** |
| CISD | +0.05 / -0.09 | +0.06 / -0.02 | +0.10 / -0.16 | Not reliable; hint of an edge, unproven |
| Fair value gap | +0.07 / -0.34 | +0.03 / -0.23 | +0.05 / -0.73 | Not reliable; tight stops make costs huge |
| Breaker block | +0.09 / -0.12 | -0.03 / -0.16 | +0.04 / -0.41 | Not reliable; fails in gold |
| Order block | +0.05 / -0.15 | +0.01 / -0.14 | -0.02 / -0.47 | Not reliable |
| Turtle Soup | +0.03 / -0.17 | -0.01 / -0.14 | 0.00 / -0.33 | Not reliable |
| Structure shift | +0.02 / -0.03 | -0.01 / -0.04 | 0.00 / -0.07 | Not reliable |
| Judas swing | +0.03 / -0.03 | -0.01 / -0.03 | -0.07 / -0.18 | Not reliable |
| Optimal entry | -0.01 / -0.14 | +0.01 / -0.08 | -0.02 / -0.26 | Not reliable |
| Silver Bullet, 15-min | +0.14 / +0.10 | +0.21 / +0.12 | +0.20 / +0.03 | Not enough data (91-140 trades each) |
| Silver Bullet, 5-min | -0.06 / -0.22 | -0.07 / -0.15 | -0.10 / -0.41 | The good 15-min result did not repeat |
| 2022 model, 15-min | +0.08 / +0.01 | +0.03 / -0.02 | +0.12 / -0.01 | Not enough data (172-213 trades each) |
| 2022 model, 5-min | +0.01 / -0.12 | -0.03 / -0.13 | +0.06 / -0.26 | Not reliable (421-502 trades each) |

1:1 and 3:1 targets were tested too, and nothing passed there either. [Full results](tests/results.txt).

### Do the filters help?

| Filter | EUR/USD | Gold | Bitcoin |
|---|---|---|---|
| Kill zone hours | +0.02 | +0.02 | -0.02 |
| With the daily bias | 0.00 | -0.01 | 0.00 |
| Buy in discount, sell in premium | +0.02 | +0.02 | 0.00 |
| All three together | -0.01 | +0.02 | -0.03 |

Change in average R, before costs. **None is distinguishable from luck**, and stacking all three did not help. Kill zones do cover busier hours in forex and gold, but busier is not the same as more predictable.

### What to take from this

1. **Costs decide it.** Inverse FVG beat random entries in all three markets and in both time periods, but the gain is smaller than the spread and fees. At 2:1 it would break even only if a full round trip cost about 0.2 basis points on EUR/USD, 0.9 on gold or 3.6 on Bitcoin.
2. **Small stops are expensive.** Fair value gap entries lost mostly to costs, because the stop is so close.
3. **A good result on 100 trades can vanish.** Silver Bullet is the example.
4. **"Institutions hunt your stops" is a story, not a finding.** Stops do cluster near round numbers in forex [A] ([Osler](https://ideas.repec.org/a/bla/jfinan/v58y2003i5p1791-1819.html)), but fading sweeps of old highs and lows (Turtle Soup) did no better than random here.

## Your rules: MSS + FVG at 1:3 [T]

Fair value gap entry after a sweep and market structure shift, entered at the gap's 50% point, target 1:3. Two stops were compared: **3-5 pips beyond the gap**, or **beyond the first candle of the move that made the MSS**. A 1:3 target needs a 25% win rate to break even before costs.

Net profit per trade in R, after costs (number of trades):

| Chart | Stop | EUR/USD | Gold | Bitcoin |
|---|---|---|---|---|
| 5-min | 3-5 pips | -0.25 to -0.17 (2,404) | -0.35 to -0.26 (2,040) | -1.04 to -0.82 (3,066) |
| 5-min | First candle | -0.26 | -0.20 | -0.55 |
| 15-min | 3-5 pips | -0.07 to -0.04 (800) | -0.22 to -0.21 (694) | -0.73 to -0.62 (1,028) |
| 15-min | First candle | -0.07 | -0.02 | -0.26 |
| 1-hour | 3-5 pips | **+0.04 to +0.07** (190) | **+0.02 to +0.07** (157) | -0.55 to -0.51 (274) |
| 1-hour | First candle | **+0.07** | -0.12 | -0.23 |
| 4-hour | 3-5 pips | -0.07 to +0.02 (56) | -0.04 to +0.11 (58) | **+0.12 to +0.19** (67) |
| 4-hour | First candle | -0.03 | -0.03 | **+0.17** |

**Verdict: not reliable on 5- and 15-minute charts. Not enough data on 1-hour and 4-hour charts.**

- **Nothing passed.** The positive results are too small, on too few trades, to separate from luck. Confirming a gain of +0.07R at 1:3 takes roughly 2,400 trades [M]; the 1-hour chart gave 190 or fewer in forex and gold.
- **Neither stop is consistently better.** The first-candle stop is usually wider, so it costs less on fast charts, but it did worse on 1-hour gold.
- **Costs shrink on higher charts.** On EUR/USD with a 4-pip stop buffer, the typical cost fell from 0.17R on 5-minute to 0.09R on 1-hour.

Assumptions: one pip is 0.0001 on EUR/USD and $0.10 on gold. Bitcoin has no pip, so 0.01% of price was used. The "first candle" is the first of the unbroken run of same-colour candles that ends by breaking structure. Trades close after 96 candles if neither stop nor target is hit. [Script](tests/mss_fvg_test.py), [results](tests/mss_fvg_results.txt).

## With your cost: 0.8 pips round trip [T]

Everything above was rerun for EUR/USD (0.00008) and gold ($0.08, taking one pip as $0.10). **Still nothing passed.** What changed:

| Net per trade | EUR/USD before / now | Gold before / now |
|---|---|---|
| Inverse FVG, 2:1 | -0.06 / -0.05 | -0.01 / **+0.02** |
| CISD, 2:1 | -0.09 / -0.08 | -0.02 / **+0.03** |
| Fair value gap, 2:1 | -0.34 / -0.30 | -0.23 / -0.08 |
| MSS + FVG 1:3, 1-hour, 3-5 pip stop | +0.04 to +0.07 / +0.05 to +0.08 | +0.02 to +0.07 / **+0.10 to +0.14** |

- **EUR/USD barely moves**, because the first assumption was already about 0.9 pips.
- **Gold improves.** You confirmed 0.8 pips applies to gold too. That is $0.08 an ounce if your broker counts a gold pip as $0.10. If it counts $0.01, the cost would be lower still.
- **Gold inverse FVG** is now slightly positive in both periods, but its edge is too small to rule out luck (z 2.3, needs 3.3).
- **Gold MSS + FVG on 1-hour** rests on 157 trades, and most of the profit came from the last 40% of the period.

[Results](tests/results_0.8pips.txt).

## How it was tested

- **Data:** January 2018 to November 2026, 15-minute charts, with 1-minute prices deciding fills. EUR/USD and gold from HistData, Bitcoin from Binance. February-July 2023 is left out for EUR/USD and gold because hours are missing.
- **Costs, round trip (assumed):** 0.8 basis points EUR/USD, 1.2 gold, 10 Bitcoin. Swap and funding are not included.
- **Comparison:** ten random entries per signal, at the same hour and in the same year, with the same direction, stop and target.
- **To pass:** beat random by a margin luck should rarely produce across 99 tests (z of 3.3), and profit after costs in both the first 60% and last 40% of the period.
- **Rules fixed first**, in a commit made before the first run. The 1-minute fills and 5-minute charts were added afterwards: the first run counted unclear candles as losses, which was too harsh. The verdict was the same both ways.

**What this cannot tell you.** ICT is taught as a judgement-based method, and a program has to turn "strong move" into a fixed number. A skilled reader may choose better trades. The journal is the test for that: log every ICT trade, and compare after 100 or more.

**Not tested:** SMT divergence, Unicorn, CRT, previous day and week levels, opening gaps. Only MSS + FVG and plain FVG were tried above 15-minute charts.

## Concepts [P]

Mirror every rule for shorts. Numbers marked * are mine, because the site gives none.

### Structure

| Concept | How to spot it | Easily confused with |
|---|---|---|
| [Break of structure (BOS)](https://www.theinnercircletraders.com/understanding-break-of-structure-and-change-of-character/) | Price breaks the last swing point **with** the trend | CHoCH: same break, **against** the trend |
| [Change of character (CHoCH)](https://www.theinnercircletraders.com/understanding-break-of-structure-and-change-of-character/) | First break of a swing point against the trend | MSS: needs a strong move as well |
| [Market structure shift (MSS)](https://www.theinnercircletraders.com/ict-market-structure-shift/) | CHoCH + strong move, usually after a sweep | CISD |
| [CISD](https://www.theinnercircletraders.com/what-is-cisd-in-trading/) | A candle closes beyond the **open** of the last run of 3+* same-direction candles, and the next close holds | MSS breaks a **swing point**, not a candle open |
| [Displacement](https://www.theinnercircletraders.com/ict-displacement/) | Large bodies, small wicks; body at least 1.5x ATR* and 60%* of the candle | Steady trend of small candles |

### Liquidity

| Concept | How to spot it | Easily confused with |
|---|---|---|
| [Liquidity sweep](https://www.theinnercircletraders.com/ict-liquidity-sweep/) | Price breaks an old high or low, then quickly reverses. "Grab" means the same | A real breakout, which keeps going |
| [Turtle Soup](https://www.theinnercircletraders.com/ict-turtle-soup/) | Trading that sweep: enter on the close back inside, stop beyond the extreme | Judas swing: same move, tied to the London open |
| [Previous day/week high and low](https://www.theinnercircletraders.com/ict-pdh-pdl-pwh-pwl/) | PDH, PDL, PWH, PWL drawn as lines | |

### Entry zones

| Concept | How to spot it | Easily confused with |
|---|---|---|
| [Fair value gap (FVG)](https://www.theinnercircletraders.com/fvg-trading-ict/) | Three candles; the wicks of 1 and 3 do not overlap. Enter at the 50% point, stop beyond the far edge, [first touch best](https://www.theinnercircletraders.com/ict-valid-invalid-fvg/) | Order block: a candle, not a gap |
| [Inverse FVG](https://www.theinnercircletraders.com/inverse-fair-value-gap-ict-trading-strategy/) | A candle **closes** through the whole gap; the zone then works the other way | A gap that was only filled by a wick |
| [Order block](https://www.theinnercircletraders.com/ict-order-block/) | Last opposite candle before a strong move. Enter on return, stop beyond it | Breaker block |
| [Breaker block](https://www.theinnercircletraders.com/ict-breaker-block-trading/) | Order block that fails **after a sweep** and flips role | Mitigation block: fails **without** a sweep |
| [Unicorn](https://www.theinnercircletraders.com/ict-unicorn-model/) | Breaker block and FVG at the same price | Either one alone |
| [Optimal trade entry (OTE)](https://www.theinnercircletraders.com/what-is-ote-in-trading/) | 62-79% retracement of a strong move, ideally 70.5%; stop beyond its start | |
| [Premium / discount](https://www.theinnercircletraders.com/ict-premium-and-discount-zones/) | Above / below the middle of the current range. Sell premium, buy discount | |
| [Opening gaps (NDOG, NWOG)](https://www.theinnercircletraders.com/ict-ndog-nwog/) | Gap between the daily or weekly close and the next open | FVG |

### Models

| Concept | How to spot it |
|---|---|
| [Power of 3](https://www.theinnercircletraders.com/ict-power-of-3/) | Asian range, then a false move at London, then the real move in New York |
| [Judas swing](https://www.theinnercircletraders.com/ict-judas-swing/) | The false move in Power of 3. Wait for a close back inside the range, then a structure break |
| [Silver Bullet](https://www.theinnercircletraders.com/ict-silver-bullet/) | Sweep, strong move, FVG entry, inside one set hour |
| [2022 model](https://www.theinnercircletraders.com/ict-2022-model/) | Bias, sweep, structure shift, then FVG entry in a kill zone |
| [SMT divergence](https://www.theinnercircletraders.com/ict-smt-divergence/) | One of two linked markets makes a new extreme, the other does not |
| [Candle range theory (CRT)](https://www.theinnercircletraders.com/crt-trading-setup/) | One side of a larger candle is swept, then price targets the other side |
| [Daily bias](https://www.theinnercircletraders.com/daily-bias-framework/) | Direction of the last break of a confirmed daily swing, decided before the session |

### Times (New York)

| Window | Time |
|---|---|
| [Asian session](https://www.theinnercircletraders.com/ict-asian-session/) | 8pm-2am (its narrower kill zone: 8pm-midnight) |
| [London kill zone](https://www.theinnercircletraders.com/ict-trading-tools/kill-zone-timer/) | 2-5am |
| [New York kill zone](https://www.theinnercircletraders.com/ict-trading-tools/kill-zone-timer/) | 7-10am |
| [Silver Bullet](https://www.theinnercircletraders.com/ict-silver-bullet/) | 3-4am, 10-11am, 2-3pm |

The site writes "EST", but means New York local time all year.

### Risk rules

Its [risk page](https://www.theinnercircletraders.com/ict-risk-management/) is sound and agrees with [universal](../universal/README.md): risk at most 1% per trade and 3% in total, put stops where the idea is wrong, and size from the stop distance. Its 1:3 minimum target did not rescue any setup here.
