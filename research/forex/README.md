# Forex

Read [universal](../universal/README.md) first. Tags are explained in [the research index](../README.md).

## The market

- About **$9.5 trillion a day** in April 2025 [A] ([BIS Quarterly Review](https://www.bis.org/publications/qr-202512/global-fx-markets-when-hedging-takes-centre-stage)). The often-quoted $9.6 trillion was the preliminary figure.
- Spot is only about 31% of that, or $3 trillion [A] ([BIS](https://www.bis.org/statistics/rpfx25_fx.htm)).
- The US dollar is on one side of **89%** of trades; euro 28.9%, yen 16.8%. Shares add to 200% because each trade has two currencies [A] ([BIS](https://www.bis.org/statistics/rpfx25_fx.htm)).
- Largest pairs: EUR/USD about 21%, USD/JPY about 14%. These two came from a copy of the BIS table, not the original [C].
- It is over-the-counter, so there is no single price or true total volume. "Volume" on a retail chart is usually your broker's tick count [K].

*Use it:* most forex trades are really a view on the dollar.

## Basics

- **Pip:** fourth decimal for most pairs, second for yen pairs [B] ([FXCM](https://www.fxcm.com/eu/help/fx-trading-forex-product-guide/)).
- **Standard lot:** 100,000 of the base currency. On EUR/USD one pip is $10; mini lot $1; micro lot $0.10 [M].
- **Swap/rollover:** interest paid or received for holding overnight, usually at 5pm New York, commonly tripled on Wednesday to cover the weekend. Broker markup can turn a credit into a charge [B] ([Pepperstone](https://pepperstone.com/en-eu/learn-to-trade/trading-guides/what-are-swaps-how-to-calculate-swaps/)).

## What moves currencies

1. **Interest-rate expectations.** What matters is the change in expectations, not the level [K].
2. **Data surprises.** Prices jump on the gap between actual and forecast, and bad news hits harder than good [A] ([Andersen et al.](https://www.nber.org/papers/w8959)).
3. **Risk appetite.** When fear rises, carry trades unwind, often lifting the yen [A] ([Brunnermeier et al.](https://www.nber.org/papers/w14473)).
4. **Intervention.** Central banks sometimes trade directly [K].

## Carry trade

Borrow a low-rate currency, hold a high-rate one. It earns steadily, then can **crash**: high rate gaps predict negative skew, caused by sudden unwinding when funding dries up [A] ([Brunnermeier et al.](https://www.nber.org/papers/w14473)).

*Use it:* a long record of small gains in a carry pair hides the real risk.

## When to trade

- Activity and volatility peak when sessions overlap [A] ([Ito & Hashimoto](https://www.nber.org/papers/w12413.pdf)).
- EUR/USD hourly range was widest from 12:00 to 16:00 UTC (0.15-0.17%) and narrowest around 22:00 to 04:00 UTC (about 0.06%) [T].
- Around **5pm New York**, spreads are widest and volume lowest [A] ([Krohn, Mueller & Whelan](https://benny.aeaweb.org/conference/2020/preliminary/paper/2dedYfDH)).
- Clock changes shift sessions by an hour, on different dates in the US and Europe.

## Support, resistance and round numbers

The best evidence for chart levels found in this research:
- Published support and resistance levels predicted intraday pauses in trend better than random levels, for at least five business days [A] ([Osler 2000](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.html)).
- Take-profit orders cluster **at** round numbers; stop-losses cluster **just beyond** them [A] ([Osler 2003](https://ideas.repec.org/a/bla/jfinan/v58y2003i5p1791-1819.html)).
- Moves speed up when they reach stop clusters [A] ([Osler, stop cascades](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr150.html)).

*Inference, not a finding:* a stop just past 1.1000 sits with everyone else's, and a target slightly before a round number may fill more often. The data is old, so test it in the journal.

## Do signals work?

- Reviews found technical rules were profitable for long periods [A] ([Neely & Weller](https://fraser.stlouisfed.org/docs/publications/frbsl_wp/2011-001.pdf)), but many studies suffer from data snooping and poor cost estimates [A] ([Park & Irwin](https://farmdoc.illinois.edu/publications/the-profitability-of-technical-analysis-a-review)).
- Ranking currencies by momentum earned up to 10% a year before costs; costs removed part of it [A] ([Menkhoff et al.](https://openaccess.city.ac.uk/3296)). That is a basket, not one pair.
- On four single pairs, simple trend rules and breakouts gave **no dependable edge** [T].

## Typical movement [T]

| Pair | Annual volatility | Last year | Average daily range, last year |
|---|---|---|---|
| EUR/USD | 9.0% | 5.8% | 0.5% |
| GBP/USD | 9.2% | 6.4% | 0.5% |
| USD/JPY | 9.7% | 7.4% | 0.5% |
| AUD/USD | 12.2% | 8.8% | 0.7% |

The past year was unusually calm. Since volatility clusters but also changes regime, stops tuned to 2026 may be too tight later.

## Leverage and safety

- US minimum deposit: 2% for major pairs (50:1), 5% for others (20:1) [A] ([17 CFR Part 5](https://www.ecfr.gov/current/title-17/chapter-I/part-5)).
- EU 2018 retail rules: 30:1 major pairs, 20:1 other pairs, close-out at 50% margin, negative balance protection [A] ([ESMA](https://www.esma.europa.eu/node/85445)). Check your own regulator for current rules.
- Check any US-facing broker in NFA BASIC; most frauds involve unregistered dealers [A] ([CFTC](https://www.cftc.gov/check)).
