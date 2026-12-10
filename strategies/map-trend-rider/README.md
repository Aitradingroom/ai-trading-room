# MAP Trend Rider: trend following on round-number levels, 2005–2026

**Platform:** MetaTrader 5 (Expert Advisor) + TradingView  
**Verdict:** ❌ Failed — the long-run backtest from 2005 to 2026 lost money

## The hook
In [post #8](../../indicators/map-levels/) we showed **MAP Levels**, a map of round-number levels drawn with one fixed rule. A map is nice to look at, but the obvious next question is: can you *trade* it mechanically?

So we built the simplest trend-following system we could on top of that grid: when price breaks through a level in the direction of the trend, get on board, keep a tight stop, and let the stop climb the ladder level by level. No targets, no discretion.

Then we ran it over **21 years of data**. The chart says it all: some good years early on, a peak in 2014, and then a long, steady slide to well below where it started.

## The idea and where it came from
Two well-known ideas glued together:

- **Round numbers matter.** Traders watch "obvious" prices — 1.1000, 2000, 20,000 — and price often hesitates there. Breaking through one can be read as a sign of strength.
- **Trend following.** Only trade in the direction of the long-term trend, cut losers short, and let winners run with a trailing stop.

The MAP grid gives both pieces a fixed, objective structure: the levels define where to enter, where the stop goes and how the stop trails. MAP is Mohsen's own method, so the code and exact level formula are not published — this post shares the story and the result.

## How we tested it
- MetaTrader 5 Strategy Tester, one EA running a portfolio of symbols on a retail broker's data, daily signals, 1% risk per trade.
- One long backtest from **2005 to 2026** — the balance/equity chart below.

## What happened
The run **lost money over the full test.**

![MAP Trend Rider, MT5 balance/equity 2005–2026](MAP_MT5_equity_2005_2026.jpg)

Reading the chart:

- **2005–2014:** choppy but hopeful. The balance dipped, recovered, climbed into 2008, drifted sideways and then made its high around **late 2014**, when the big trends of that period paid off.
- **2015–2026:** the edge disappeared. From that peak the curve rolled over and **declined for more than a decade**, with only brief rallies (late 2019, 2022) that were quickly given back. It finished far below the starting balance — around a third of it.
- **Deposit load** (lower panel) stayed low the whole time, so this was not one blow-up. It was a long chain of small stop-outs that the occasional trend never paid back.

## The lesson for you
- **A good-looking map is not a strategy.** Levels can be a useful way to read a chart, but "price broke a round number" was not enough of an edge to trade mechanically on its own.
- **Look at the whole history.** Stop the test at 2014 and you would think you had found something. The next twelve years say the opposite. Always check the latest decade, not just the best stretch.
- **Tight stops + many breakouts = death by a thousand cuts.** Trend systems need the rare big winner to pay for all of the small losses — and here they didn't come often enough.
- **Same lesson as posts #6 and #7:** simple trend following on retail CFDs had a much harder time in recent years than in the 2000s and early 2010s.

## Files
- [`MAP_MT5_equity_2005_2026.jpg`](MAP_MT5_equity_2005_2026.jpg) — MT5 balance/equity backtest, 2005–2026
- Related: [MAP Levels (post #8)](../../indicators/map-levels/)

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
