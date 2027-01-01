# Universal: what holds in every market

A point is listed as holding only if it is arithmetic, or was supported in forex, gold and crypto by tests or strong research. Tags are explained in [the research index](../README.md).

## The main lesson

**Risk is far more consistent across markets than direction.** Volatility, big-move risk and position-sizing maths behaved the same way in all seven markets tested. Simple entry signals did not.

## Holds across all three

### 1. Volatility comes in clusters
Busy days follow busy days; quiet follows quiet. Well documented [A] ([Cont's facts revisited](https://arxiv.org/pdf/2311.07738)) and present in all seven markets [T]: average autocorrelation of daily move size over 20 days was +0.10 to +0.21.

*Use it:* set stop distance and size from **recent** volatility, such as ATR, not a fixed number of pips or dollars. Scaling down after volatile periods improved risk-adjusted results in published factor portfolios [A] ([Moreira & Muir](https://www.nber.org/papers/w22208.pdf)).

### 2. Extreme moves happen much more than a bell curve predicts
Moves beyond 4 standard deviations occurred on about 37 to 62 days per 10,000 [T]. A normal distribution predicts about 0.6 [M].

*Use it:* a stop can fill far beyond its price. Never size so that one gap ends the account.

### 3. Yesterday's direction says almost nothing about today's
One-day return autocorrelation was between -0.06 and +0.02 everywhere [T].

*Use it:* "it has fallen three days, it must bounce" is not a reason to trade.

### 4. Position size decides survival, even with a real edge
10,000 simulated runs of 200 trades with a winning system: 45% win rate, +1.5R / -1R [T].

| Risk per trade | Median result | Runs that lost money | Median worst drawdown | Chance of a 50% drawdown |
|---|---|---|---|---|
| 0.5% | x1.13 | 9% | 6% | 0% |
| 1% | x1.26 | 9% | 12% | 0% |
| 2% | x1.55 | 11% | 22% | 1% |
| 5% | x2.38 | 14% | 49% | 48% |
| 10% | x2.69 | 26% | 78% | 99% |
| 20% | **x0.39** | 59% | 98% | 100% |

The same winning system loses at 20% risk. The typical run also had **8 losses in a row**, and 1 in 20 had 12 or more.

Betting on an overestimated edge leads to over-betting, and smaller fractions cut drawdown for a modest loss of growth [A] ([Risk-constrained Kelly](https://arxiv.org/pdf/1603.06183)).

### 5. The core formulas [M]

- **Size** = (account x risk %) / (entry-to-stop distance x value per point)
- **Break-even win rate** = 1 / (1 + reward:risk), before costs

| Reward:risk | 1:1 | 1.5:1 | 2:1 | 3:1 |
|---|---|---|---|---|
| Break-even win rate | 50% | 40% | 33% | 25% |

- **Expectancy in R** = win rate x average win - loss rate x average loss - costs
- **Recovery:** -20% needs +25%; -50% needs +100%; -80% needs +400%

### 6. Costs and overtrading hurt
- Across 60,000+ US households, the cost and frequency of trading, not stock choice, explained poor results [A] ([Barber & Odean](https://ideas.repec.org/a/bla/jfinan/v55y2000i2p773-806.html)).
- Costs lowered the result of every trend rule in every market tested [T].

*Use it:* record spread, commission, swap or funding in every backtest.

### 7. Most short-term traders lose
- Brazil futures: 97% of people who day traded for 300+ days lost money [A] ([Chague et al.](https://ideas.repec.org/p/fgv/eesptd/525.html)).
- Taiwan: under 1% could reliably profit after fees [A] ([Barber et al.](https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html)).
- EU retail CFD accounts: 74-89% lost money [A] ([ESMA](https://www.esma.europa.eu/node/84933)).
- Capping US retail forex leverage cut high-leverage traders' losses by about 40% [A] ([Heimer & Simsek](https://nber.org/papers/w24176)).

*Use it:* treat "I have an edge" as something the journal must prove.

### 8. People cut winners and hold losers
One of the most replicated findings on individual investors [A] ([Odean](https://faculty.haas.berkeley.edu/odean/papers/disposition/disposition.html)).

*Use it:* write stop and target before entry, and log every time you moved one.

### 9. Scheduled news causes jumps
Surprises against expectations move prices in sudden jumps in currencies, bonds and stocks [A] ([Andersen et al.](https://www.nber.org/papers/w8959)), and US releases move gold [A] ([Smales](https://espace.curtin.edu.au/bitstream/handle/20.500.11937/28039/227202_227202.pdf?sequence=2)). Crypto evidence here is press coverage only [C].

*Use it:* check the calendar for central bank decisions, inflation and jobs data. The **surprise** matters, not whether the number is good.

### 10. Activity peaks around the US morning
Average hourly range was highest between about 12:00 and 16:00 UTC in EUR/USD, gold and Bitcoin [T].

*Use it:* the same setup at a dead hour is a different trade. Log the time.

### 11. Backtests flatter you
The best of many tries looks good by luck [A] ([Deflated Sharpe Ratio](https://papers.ssrn.com/abstract=2460551)). Published stock signals also weakened after publication [A] ([McLean & Pontiff](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32)).

*Use it:* fix the rules first, count every variation tried, keep unseen data for a final test, and log losers too.

**How much a journal win rate means** (95% margin at a true 50%) [M]:

| Trades | 20 | 50 | 100 | 400 |
|---|---|---|---|---|
| Margin | ±22 points | ±14 | ±10 | ±5 |

A 60% win rate over 20 trades is not evidence of an edge.

## Partly true: use with care

### Trend following
- **For:** positive average returns in each decade since 1880 across a portfolio of 67 markets [A, AQR authors with a commercial interest] ([Hurst, Ooi & Pedersen](https://www.aqr.com/insights/research/journal-article/a-century-of-evidence-on-trend-following-investing)).
- **Against, one market at a time [T]:** four simple long/short trend rules, after assumed costs:

| Market | Sharpe range of the 4 rules | Just holding |
|---|---|---|
| EUR/USD, GBP/USD, USD/JPY, AUD/USD | -0.30 to +0.27 | -0.14 to +0.18 |
| Gold | -0.10 to +0.35 | **+0.64** |
| Bitcoin | +0.66 to +0.97 | **+1.05** |
| Ethereum | +0.23 to +0.94 | +0.72 |

Trend rules were close to nothing in single currency pairs and did not beat holding gold or Bitcoin. The published result comes from spreading across many markets; do not assume it applies to one chart.

### Breakouts
Ten days after closing beyond a 20-day high or low [T]:
- **Forex:** 47-54% went the breakout's way. A coin flip.
- **Gold:** upside breakouts matched any ordinary day; downside breakouts failed 61% of the time.
- **Crypto:** upside breakouts averaged +3.4% to +4.1%, against +1.5% to +1.7% on any day. Suggestive, not tested for significance.

*Use it:* a breakout alone is not an edge. The journal should test what you add to it.

### ICT setups
None of 11 tested setups passed in any market after costs [T] ([details](../ict/README.md)).

### Candlesticks as confluence
In a search of 15 locations, 6 candlesticks and trend or time filters, nothing was proven on unseen data, and the two best leads failed on five new markets [T] ([details](../pattern-search/README.md)).

### Chart patterns
Some carried information in US stocks from 1962 to 1996 [A] ([Lo, Mamaysky & Wang](https://www.nber.org/papers/w7613)). Information is not the same as profit after costs, and this was not forex, gold or crypto. Your own log is the evidence that counts.

### Candlesticks alone
No outperformance after costs in US stocks [A] ([UCLouvain](https://dial.uclouvain.be/pr/boreal/en/object/boreal%3A136070/datastream/PDF_02/view)); 68 patterns were of little use across 23 cryptocurrencies [A] ([IEEE](https://ieeexplore.ieee.org/document/9671826)). One forex study of two patterns did report profits [A] ([2020 study](https://ideas.repec.org/a/taf/oaefxx/v8y2020i1p1768648.html)). Treat as context, not a signal.

### Support, resistance and round numbers
Good evidence in forex ([details](../forex/README.md#support-resistance-and-round-numbers)). Plausible elsewhere, not confirmed here.

### Stop-losses
They cap a loss but are not free: they lower expected return if prices are random, and can add value when prices trend [A] ([Kaminski & Lo](https://dspace.mit.edu/handle/1721.1/40384)). Use them for survival, and place them where the idea is wrong.

## Checklist for any trade

1. Is the pattern defined in `patterns/`, and does this chart meet its rules?
2. Is volatility high or low against its recent norm? Size to match.
3. Where is the idea proven wrong? That is the stop.
4. Does reward:risk beat break-even at this pattern's **logged** win rate, after costs?
5. Is risk small enough to survive 12 straight losses?
6. Any major news before the likely exit?
7. Does it duplicate an open trade? EUR/USD and GBP/USD moved together (+0.81), as did BTC and ETH (+0.82) [T].
8. Log the result, win or lose.

## Test limits

Yahoo Finance daily data to 2027-01-01 (from 2001-2006 for forex and gold, 2014 for Bitcoin, 2017 for Ethereum) and about two years of hourly data. Costs are assumptions: 1-2 basis points per side for forex and gold, 10 for crypto. Swap, funding and futures-roll effects are not included, and nine suspected bad forex prints were removed. Bitcoin and Ethereum are survivors; most coins did worse.
