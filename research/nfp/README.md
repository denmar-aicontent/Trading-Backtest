# US jobs report (NFP) Fridays

The user's idea (2027-01-02): when the US jobs number beats the forecast (green on Forex Factory), price goes down. When it misses, price goes up. "Price" is gold, EUR/USD, GBP/USD and AUD/USD. USD/JPY does the opposite.

**Verdict [T]: the direction is right most of the time, but it could not be traded after the release.** 215 reports, 2009-2026. The rules were fixed before the run.

## Is the direction right?

Share of reports where price went the expected way after the payrolls number, from just before the release (08:30 New York time):

| Market | First minute | By 09:30 | By 16:55 | Reports |
|---|---|---|---|---|
| Gold | 82% | 68% | 66% | 199 |
| EUR/USD | 74% | 66% | 63% | 206 |
| GBP/USD | 72% | 66% | 61% | 206 |
| AUD/USD | 67% | 59% | 63% | 206 |
| USD/JPY, reversed | 81% | 73% | 67% | 206 |

- All are well above 50% (z 2.6 to 9.0). First Fridays alone give the same answer: gold 69% and EUR/USD 66% by 09:30.
- It held in both halves of the data, 2009-2017 and 2018-2026.
- **It is not always true.** By 09:30 about 1 report in 3 had gone the other way.

## Which number matters?

| Number | Gold by 09:30 | EUR/USD by 09:30 |
|---|---|---|
| Payrolls | 68% | 66% |
| Payrolls, 50K or more from the forecast | 69% | 77% |
| Payrolls, less than 50K from it | 66% | 53% |
| Unemployment rate | 50% | 54% |
| Hourly earnings | 65% | 60% |
| Payrolls and unemployment agree | 69% | 77% |
| All three agree (about 25 reports) | 83% | 84% |

- **Unemployment alone says nothing.** For unemployment, green means **below** forecast.
- Gold reacted more reliably to bad numbers (up 79% of the time) than to good ones (down 59%).

## Can it be traded?

Entering at 08:31, after the number is out:

| Payrolls direction | Gold | Four currency pairs |
|---|---|---|
| Reached 1:3 before the stop | 12% | 11% |
| Average, 0.8 pips cost | -0.08R | -0.10R |
| Average, 5 pips cost | -0.20R | -0.34R |

- **No.** The move happens in the first minute: typically 47 pips on gold and 20 on EUR/USD. After that, holding to 09:30 or 16:55 made nothing reliable after cost.
- When all three numbers agreed, gold made +0.27R, but on 24 trades, which is within luck.
- Of the 163 times gold first moved the expected way, 49 were on the wrong side by 16:55.
- The stop was 5 pips beyond the other side of the 08:28-08:30 candles. The 5-pip cost is an assumption for wide spreads at the release. Real slippage can be worse.

**Blocking new trades from 08:15 to 08:45 on these days** did not clearly improve the strategies, but it avoids rare losses far beyond the stop ([test](../../strategies/tests/README.md)).

## The user's example: 6 November 2026

Payrolls 165K against 65K, unemployment 4.1% against 4.2%, earnings 0.4% against 0.3%: all three better for the dollar.

| | First minute | By 09:30 | By 16:55 |
|---|---|---|---|
| Gold | down $1.54 | **down $29.12** | up $9.92 |
| EUR/USD | down 13.5 pips | down 29.5 pips | down 26 pips |

The idea was right for the first hour. Gold then turned and closed higher.

## Data

- **Forex Factory blocks automated reading**, so it was not read directly. [releases.csv](tests/releases.csv) uses:
  - 2009 to April 2025: a [public archive of the Forex Factory calendar](https://huggingface.co/datasets/Ehsanrs2/Forex_Factory_Calendar).
  - May to December 2025, seven reports: forecasts quoted in the news on the day, mostly LSEG by [Fox Business](https://www.foxbusiness.com/economy/us-jobs-report-august-2025). The earnings forecast is missing for five of them.
  - 2026: [FXEmpire](https://www.fxempire.com/tools/economic-calendar/united-states/non-farm-payrolls). Its 6 November forecasts match the user's Forex Factory screenshot.
- All 215 dates match [MetaTrader's calendar](https://www.mql5.com/en/economic-calendar/united-states/nonfarm-payrolls). Its older payroll actuals are mostly revised figures, so first-published numbers were used.
- 38 of the 215 reports were not on a first Friday, because of holidays, calendar quirks and shutdowns.
- No price data for February to July 2023 or 4 December 2026. Gold also misses early 2009 and a few Good Fridays.
- Only the US jobs numbers were tested, not every other news item on those Fridays. Canada often publishes its jobs report at the same minute.

[Every report with its moves](tests/nfp_moves.csv) · [output](tests/nfp_results.txt) · [test](tests/nfp_test.py) · [how the list was built](tests/build_releases.py)
