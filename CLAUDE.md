# Trading journal rules

The user sends chart images; file each one by strategy or by pattern.

## Strategies

- A trade taken with a strategy goes in `strategies/<reversal|continuation|pullback>/<strategy-name>/<bullish|bearish>/`, never in `patterns/`. A chart shape with no strategy goes in `patterns/`.
- Both directions share one rules page. Log each trade in the `README.md` of its direction, with images in that folder's `images/`.
- New strategy: copy `strategies/_template`. Type definitions are in `strategies/README.md`. The user's choice of type and name wins.
- After each change, update the counts in the type's `README.md` and the root `README.md`. Image names, accuracy rules and commit steps are the same as below.

## Filing an image

1. Read the existing `strategies/**/README.md` and `patterns/*/README.md` files first, then study the chart: preceding trend, swing highs/lows, trendlines, candles, breakout, and any drawings or labels.
2. Choose the pattern:
   - The user's name for a pattern always wins. If the chart seems to disagree, file it their way and tell them why.
   - If the user says it is different from an existing pattern, give it its own folder, even if it looks similar.
   - Otherwise, if it meets the recognition rules of an existing folder, add it there. Do not create a duplicate under another name.
   - Otherwise, copy `patterns/_template` to a new kebab-case folder.
   - If it is genuinely ambiguous, ask the user, naming the candidates.
   - Keep bullish and bearish versions with their own names separate (e.g. `bull-flag`, `bear-flag`).
3. Save the original image to `images/` as `YYYY-MM-DD_SYMBOL_TIMEFRAME_NN.ext`. Use `unknown` for any missing part; never overwrite an image.
4. Add a row to the pattern's Examples table, linking the image. An image with several patterns gets a row in each folder, all linking to one copy.
5. Fill in "What sets it apart" in both folders when two patterns could be confused.
6. Update the root `README.md`: pattern summary (linked to the folder) and easily confused patterns. Recount from the Examples tables.
7. Commit and push.

## Using the research

- Before analysing a chart or answering a trading question, read `research/universal/README.md` and the folder for that market (`research/forex`, `research/gold` or `research/crypto`).
- Evidence tags are defined in `research/README.md`. Keep them on anything added, with a link. Do not add broker marketing, signal sellers, influencer claims or unsourced win rates.
- `research/ict` holds ICT definitions and test verdicts. Use its terms when the user does, or when a chart clearly shows one, and give the verdict with it. Tag practitioner teaching [P] and keep it in that folder; only tested results may leave it.
- `research/pattern-search` holds tested reversal, continuation and pullback setups. None is proven; the two best leads failed on new markets. When a chart shows one, say so and log the result.
- The user's trading cost is 0.8 pips round trip on both EUR/USD and gold (stated by the user 2027-01-01; on gold 1 pip = $0.10 of price, so $0.08 an ounce; the user confirmed 0.01 lot is $0.10 per pip, which fits a 100 oz lot). Use `PIPS=0.8` in the test scripts.
- The user's strategy is **Pivot 50 Reversal** (`strategies/reversal/pivot-50-reversal`). Its rules: MSS up = last bearish candle before price turned up, MSS down = last bullish candle before price turned down; its 50% level is the zone to wait for. The 1-hour MSS needs a close beyond the swing low just before the highest high (or the swing high just before the lowest low); small lows or highs inside a range do not count. If price comes back to the 50% before that MSS (a wick counts), scratch the setup. A liquidity sweep is required: the turn takes an old low (high for shorts) before the MSS; no sweep, no trade. Log the swept level for every trade. Ignore small opposite candles inside the move. Entry is in three steps: touch of the 1-hour 50% level, then a 15-minute MSS (close beyond the nearest swing high, or low for shorts), then a 1-minute limit at the 50% of the last opposite candle before the first push that breaks the previous 1-minute high (low for shorts). Stop 3-5 pips beyond the 15-minute low before the MSS (or 15-minute high for shorts), not the 1-hour sweep low, target 1:3. Cancel the order if it has not filled by the end of the session. Always use it when reading their charts. That page is the full version.
- The user's entry criteria for Pivot 50 (2027-01-01): bias alignment (1-hour and 15-minute MSS the same way), high-probability zone in discount (premium for shorts), liquidity sweep plus MSS, and killzone only (sessions below; cancel at the killzone end, which replaces the session-end rule for Pivot 50). Backtest with the current sessions: +0.09R over 49 trades, within luck, not passed (London -0.16R over 18, New York +0.24R over 31).
- The user's sessions (2027-01-01), New York clock. Orders in London and New York only; Asia is only for marking its high and low (user's rule, 2027-01-02, after its orders lost 0.85R over 20 trades): Asia 20:00-00:00, London 02:00-05:00, New York 07:00-10:00 in summer time (UTC-4) and 08:00-11:00 in winter time (UTC-5). Sydney is not used. Use these for session highs and lows too.
- The user's demo account is $1,000 at 0.5% risk, so $5 a trade (2027-01-01). Give the lot size from the checklist table for every setup, rounded down. A stop over 50 pips is no trade at this size; never tighten the stop to fit. Mark each trade Demo or Replay, and log skipped setups in "Setups not taken".
- When the user sends a Pivot 50 setup, go through `strategies/reversal/pivot-50-reversal/checklist.md` line by line and say pass, fail or not visible for each check. Update the checklist when a rule changes.
- The user's second strategy is **Session Retest Continuation** (`strategies/continuation/session-retest-continuation`): after a 1-hour MSS, price takes out the high (or low) of any finished session from the same trading day, returns to it, and the same 15-minute candle that touches it closes back beyond it (if it closes on the wrong side, no trade), then uses the same 1-minute entry, stop and cancel rules. Exit for this strategy: half at 1:3, stop to entry, other half at the next earlier session high (or low) at least 3R away. Pivot 50 Reversal stays at 1:3. For every trade in either strategy, also fill in the take-profit comparison table: 1:3, next session high at 3R or more, and swing high, using only levels visible before entry.
- The user's third strategy is **Demand Zone Pullback** (`strategies/pullback/demand-zone-pullback`): after a 1-hour MSS, a limit at the 50% of the 15-minute demand zone (last bearish candle before the strong push, skipping inside candles), only if that 50% is below the 0.5 Fibonacci of the move; stop 3-5 pips below the zone, target 1:3, no lower timeframe entry. Mirrored for shorts. Backtested, not passed: +0.01R on gold and EUR/USD, -0.05R on everything, -0.16R on unseen 2009-2017 currency data. Requiring a sweep was tested there and rejected (-0.14R).
- The user's fourth strategy is **BOS FVG Continuation** (`strategies/continuation/bos-fvg-continuation`): 1-hour close beyond the old swing high, 15-minute BOS, then a limit at the 50% of a 1-minute fair value gap between the 0.618 and 0.786 Fibonacci. If a demand zone or unswept low still sits below the gap (supply or high above, for shorts), do not enter until price either sweeps it or touches the zone and bounces aggressively. Then enter with a limit at the 50% of the new 1-minute gap left by that move, stop 3-5 pips below the sweep low (or bounce low). Target 1:3, same killzones as Pivot 50. Aggressive = a 1-minute body of at least 1.5 x the average range of the last 20 candles. Backtest: lost clearly, -0.17R over 1,496 trades, worse than random; the direct entry of trade 1 broke even. The user keeps it in replay only, never demo: log the direct and the wait result for each setup, and review after 30.
- The first two strategies were backtested and **did not pass** (`strategies/tests/README.md`). Say so when giving a view on a new setup. Version 3 (current) has the user's corrected MSS, scratch rule and required sweep: Pivot 50 breaks even (0.00R, 238 trades), still not passed. On unseen 2009-2017 currency data it made +0.02R (82 trades) and setups without a sweep lost 0.22R, so the sweep rule is supported. Session Retest lost 0.14R there. Gold longs were a lead in version 1 and were rejected on 2009-2017 gold. Re-run that backtest if a rule changes.
- `research/nfp` tests the user's US jobs report idea (2027-01-02): a better number for the dollar sends gold and EUR/USD down, a worse one up. Right 82% (gold) in the first minute and 68% by 09:30, but entering at 08:31 lost money. Unemployment alone told nothing. The release is at 08:30 New York time, inside the New York killzone. The user decided against a no-trade rule around it (2027-01-02), so never fail a setup for it; just note "jobs report day" in the log.
- The user's charts show New York time; give times in New York time.
- A claim goes in `universal` only if it holds in forex, gold and crypto. Say so when the evidence is mixed.
- "Snapshot" sections are dated: re-check before using them.

## Accuracy

- Never invent a date, symbol, timeframe, price, result or trade rule. Record only what the chart shows or the user says; leave the rest blank or `unknown`.
- Log losses and failed patterns too, so the win rate is honest.
- If the image is visible in chat but not available as a file, say so and ask for it to be uploaded as a file; do not redraw it or link to a missing image.
