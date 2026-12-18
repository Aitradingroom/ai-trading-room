# Forex squeeze breakout: a classic idea, rejected

**Platform:** MetaTrader 5 (Expert Advisor) + TradingView  
**Verdict:** ❌ Rejected — no robust edge on EURUSD and GBPUSD after costs

## The hook
"When the market goes quiet, a big move is coming." The volatility squeeze is one of the most repeated ideas in trading: wait for price to compress into a tight range, then jump on the breakout and ride the expansion.

It sounds logical, and on a chart you can always find a squeeze that exploded. So we asked the boring question: **what happens if you trade every squeeze, on the two most popular forex pairs, for six years, with real costs?**

## The idea
Markets alternate between quiet (compression) and active (expansion) phases. A squeeze-breakout trader tries to catch the start of the active phase: find a period where the recent range is small compared with normal volatility, and enter when price closes outside that range.

## The rules (in plain words)
- **Range:** the high and low of the last **12 closed candles**.
- **Compression:** the range counts as a "squeeze" when it is smaller than **1.5 × ATR(14)** (we also tested looser multipliers, from 1.5 up to 4).
- **Entry:** when a candle closes beyond the range, enter at the next candle's open in the breakout direction.
- **Stop loss:** 1.5 × ATR. **Target:** 3R. **Time exit:** after 12 bars if neither is hit.
- **Risk:** 0.5% per trade. Spread and commission included.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Markets: **EURUSD and GBPUSD**, on M15 and H1 signals.
- Results are measured in **R** (1R = the amount risked on one trade).

## What happened
| Test | Result 2021 – 2026 |
|---|---|
| Original rule (1.5 × ATR), EURUSD M15 | only **8 trades** in six years |
| EURUSD M15, looser multipliers (up to 4) | **−49R** (527 trades) down to **−838R** |
| GBPUSD M15, looser multipliers | **−64R** down to **−852R** |
| H1 timeframe | roughly **break-even** over six years |
| GBPUSD H1 (2.5 ×) | **+65R**, but almost all of it in 2025–2026; 2021–2024 flat to strongly negative |

- **The strict rule barely trades.** A "true" squeeze on M15 EURUSD showed up 8 times in six years — useless as a system.
- **Loosen it and costs take over.** With more trades, each one pays about **0.1R** in spread and commission. A small or zero raw edge turns into hundreds of R of losses.
- **The one green number is a trap.** GBPUSD H1 made +65R, but nearly all of it came in the last two years. Picking that setting today would be fitting the curve to a lucky stretch.

## The lesson for you
- **A famous pattern is not an edge.** Everyone knows the squeeze; if it worked mechanically on the most liquid pairs, it would be arbitraged away.
- **Count your costs in R.** 0.1R per trade sounds small. Over 500+ trades it is 50R+ — more than most raw edges on short timeframes.
- **Check both halves.** A result that only works in one period is not a result. Split your test and see if the edge shows up in each part.
- **Too few trades means no proof.** Eight trades in six years tells you nothing either way.

## Files
Write-up only. Breakout-type logic is close to the family our robots belong to, so we keep the code private and share the rules and the results.

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
