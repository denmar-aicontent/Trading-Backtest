# Crypto

Read [universal](../universal/README.md) first. Tags are explained in [the research index](../README.md).

## What makes it different

- Trades 24/7 with no market-wide close or trading halt [K].
- **Volatility is several times higher [T]:**

| | Annual volatility | Last year | Worst day | Largest fall from peak |
|---|---|---|---|---|
| Bitcoin | 66% | 50% | -37% | -83% |
| Ethereum | 84% | 62% | -42% | -94% |
| EUR/USD, for scale | 9% | 6% | -3.5% | -40% |

*Use it:* for equal risk, a Bitcoin position should be roughly one-seventh to one-eighth the size of a EUR/USD one.

- BTC and ETH moved together (+0.82). Holding both is close to one bet. Bitcoin's link to gold was weak (+0.15), so "digital gold" did not describe daily moves [T].

## Perpetual futures

- **Funding:** regular payments that hold the contract near spot. Positive means longs pay shorts [B] ([Kraken](https://www.kraken.com/learn/perpetual-futures-price-vs-spot)). Intervals differ by exchange; Coinbase applies it hourly [B] ([Coinbase](https://help.coinbase.com/en/coinbase/trading-and-funding/derivatives/pf-intro)).
- **Liquidation** uses the **mark price**, a fair-value estimate, not the last trade [B] ([Bitget](https://www.bitget.com/futures/introduction/futures-summarize)).
- **Distance to liquidation** is at most about 1 / leverage, less maintenance margin [M]: 10x is under 10%, 20x under 5%. Bitcoin's average daily range last year was 3.6% [T].
- **Auto-deleveraging:** in a crisis, an exchange can close your *winning* trade to cover others' losses [B].

*Use it:* your stop must sit well before liquidation. If it cannot, leverage is too high.

## Liquidation cascades

On 10-11 October 2025 about $19 billion of positions were liquidated after a tariff announcement. Bitcoin fell over 14%, funding had already climbed to nearly 30% a year, and profitable shorts were force-closed [B] ([FTI Consulting](https://www.fticonsulting.com/insights/articles/crypto-crash-october-2025-leverage-met-liquidity), [CoinGecko](https://www.coingecko.com/learn/october-10-crypto-crash-explained)). True losses are disputed.

*Use it:* very high funding means a crowded trade. It is a warning, not a timing signal.

## Weekends and hours

- Weekend share of Bitcoin volume fell to about 13-16% in 2024, from about a quarter in 2018-2021, raising the risk of sharp moves under stress [B] ([Kaiko via The Block](https://www.theblock.co/news/markets/2024-02-27-bitcoin-weekend-trading-279353)).
- Weekend hourly range averaged 0.42%, against 0.65% on weekdays [T]. Usually quieter, but thinner.
- Busiest at 14:00-16:00 UTC, around the US stock open [T].

## What drives returns

- **Momentum and attention** predicted returns; stock, currency and metal factors explained little [A] ([Liu & Tsyvinski](https://www.nber.org/papers/w24877)). The data ends around 2018.
- A trend factor survived costs in later work [A] ([Fieberg et al.](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)), **but** crypto momentum has severe crashes, which scaling by volatility reduced [A] ([2025 study](https://link.springer.com/article/10.1007/s11408-025-00474-9)). Another study found many momentum portfolios were liquidated or not significant after costs [A] ([AUT paper](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)).
- Bitcoin trend rules were positive but did not beat holding. **All four were weaker in the second half**, and the 50/200 crossover turned negative [T].
- **ETF flows** are now widely watched, but flows often follow price as well as push it [K].

### The halving "four-year cycle": not proven
Next halving is expected around April 2028 [C] ([SoFi](https://www.sofi.com/learn/content/what-is-bitcoin-halving/)). Only four have happened, and they overlap with other causes such as 2020 stimulus. Do not trade it as a rule.

## Trust and safety

- Fake volume averaged over **70%** of reported volume on unregulated exchanges studied [A] ([Cong et al.](https://nber.org/papers/w30783)). Volume signals are only as good as the exchange.
- About three-quarters of retail app users had probably lost money on Bitcoin by 2022, based on simulations [A] ([BIS](https://www.bis.org/publ/work1049.htm)).
- Fraud signs: guaranteed returns, fees to withdraw "profits", tips from social media or messaging apps [A] ([CFTC/SEC](https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/watch_out_for_digital_fraud.html)).
- Small coins are exposed to pump-and-dumps [A] ([CFTC](https://www.cftc.gov/LearnAndProtect/digitalassetfrauds)).
- Coins left on an exchange depend on that exchange surviving [K].

## Snapshot at 2027-01-01 (goes out of date)

- Bitcoin traded near $49,000 in late December 2026, after a low just under $41,000 on 5 December, about 68% below its October 2025 high [C] ([CoinStats](https://coinstats.app/ai/a/latest-news-for-bitcoin)).
- US spot Bitcoin ETFs were heading for their first year of net outflows [C] ([TechBullion](https://techbullion.com/crypto-markets-today-bitcoin-etf-first-yearly-outflow-29-december-2026/)).
