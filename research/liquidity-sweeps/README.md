# Liquidity sweeps and Quasimodo: does the reclaim pay?

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Levels tested:** swing highs and lows, and the previous day's and week's high and low  
**Verdict:** ❌ Failed. Profit factor 0.88–1.00 with every filter we tried

## The hook
You know the picture. Price breaks an old high, takes out the stops above it, then snaps back below. "Smart money grabbed the liquidity", the video says, and the fall that follows looks obvious.

It is one of the most popular ideas in retail trading. We turned it into fixed rules and counted every case, not only the good-looking ones.

## The idea in plain words
These are general descriptions of a popular price-action idea. Traders define the details in different ways.

- **The level:** an obvious high or low, such as a recent swing point or yesterday's or last week's extreme.
- **The sweep:** price pushes past that level, where stop orders are thought to be waiting.
- **The reclaim:** price comes back to the other side of the level.
- **The trade:** go against the sweep. After a swept high, sell. After a swept low, buy.

**Quasimodo** is a related chart pattern: price makes a further high (or low), then breaks the structure that led to it, and the trader enters when price returns to the earlier shoulder level.

## How we tested it
- **Period:** 2021–2026
- **Costs:** included
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even.
- **Filters:** we also tried adding filters, to see if any of them rescued the idea.

## What happened

| Tested | PF after costs |
|---|---|
| Quasimodo and sweep-and-reclaim of swing, previous-day and previous-week levels, with any filter tried | **0.88–1.00** |

At best the result was break-even. At worst, every $1.00 of losing trades was matched by only $0.88 of winning trades.

A filter usually removes trades. That can make a chart of the results look calmer, but it did not lift this idea above 1.00.

## Why the chart examples look so convincing
- **The sweep is named afterwards.** At the moment price breaks a high, a sweep and a real breakout look the same.
- **Failed cases are rarely posted.** A break that keeps going is simply called a breakout.
- **There are many levels.** Swing points, daily and weekly extremes: after a turn, one of them is usually nearby.

## Caveats
- These are **our coded versions**. Discretionary traders use context that a fixed rule can't copy. Other definitions could behave differently; that has to be shown, not assumed.
- We report the profit factor range only. Trade counts, drawdowns, markets, timeframes and results per variant are not part of this write-up.
- Costs differ between brokers, and a backtest is not a live result.

## The lesson for you
1. **Define the sweep before you know the outcome.** If you need the reversal to recognise it, it is not an entry rule.
2. **Count every break of the level,** including the ones that kept going.
3. **Don't keep adding filters until it looks good.** Each try raises the chance of a lucky result. Our free [Luck Check](../../tools/luck-check/) tool is built for that question.
4. **Check PF after costs on a period you did not use to choose the settings.**

Related: [Fading the Asia-range sweep on forex: PF 0.74](../asia-sweep-fx/) tests a close cousin of this idea.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
