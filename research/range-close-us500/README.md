# The viral "15-minute range close" on US500: 1,464 trades later

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Market:** US500 (S&P 500 CFD)  
**Verdict:** ❌ Not tradable: almost break-even overall, and losing in 2024–2026

## The hook
You have probably seen a version of this clip: mark a 15-minute range on the chart, wait for a candle to **close** outside it, and follow the move. One box, one rule, and a chart where it works perfectly.

It is easy to see why it spreads. It is simple, it feels disciplined, and waiting for a close sounds like proof that the breakout is real. So we tested the claim on US500 and counted every trade, not just the ones that look good in a video.

## The idea in plain words
- A short range shows where buyers and sellers are balanced for the moment.
- A close outside the range, rather than a quick poke through it, is meant to filter out false breaks.
- If the filter works, the trades that remain should follow through often enough to pay for the ones that fail.

That last point is the part a backtest can check.

## How we tested it
- **Market:** US500
- **Period:** 2021–2026
- **Costs:** included
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even; below 1.00 loses money.

## What happened

| Measure | Result (backtest, after costs) |
|---|---|
| Trades | **1,464** |
| Profit factor, full period | **1.03** |
| 2024–2026 | **Losing** |

A PF of 1.03 means the rule made about **$1.03 for every $1.00 it lost**. Technically that is a profit. In practice it leaves almost no room for error: if the winning trades had brought in just 3% less, the whole result would have been gone.

The timing matters even more. The rule **lost money in 2024–2026**, so the small overall profit came entirely from the earlier part of the test. Someone who found the idea recently and started trading it would have met the losing part.

## Why a video can still make it look great
- **A chart shows one trade; a test shows all of them.** With 1,464 trades there are plenty of beautiful examples to choose from, even when the total is close to zero.
- **"Profitable" hides the size of the edge.** PF 1.03 and a strong strategy can both be called profitable.
- **One total hides the trend.** A single number for the full period would not have told you that the recent years were negative.

## Caveats
- This is one version of the idea, on one market, over one period. Other versions or markets could behave differently, but that has to be tested, not assumed.
- It is a backtest. Real spreads and slippage can be worse than modelled, and an edge this thin would feel it first.
- We report the summary numbers only. Drawdown and year-by-year figures are not part of this write-up, so please don't read the result as a full risk picture.

## The lesson for you
Before you trade a rule from a video, ask three questions:

1. **How many trades?** A handful of screenshots is not a sample.
2. **What is the profit factor after costs?** Close to 1.00 means there is little or nothing to trade.
3. **How did the most recent years do?** If the profit is all in the past, be very careful.

For prop-firm challenges this matters even more. You pay for the attempt and have a loss limit, so a near-zero edge leaves the outcome mostly to luck.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
