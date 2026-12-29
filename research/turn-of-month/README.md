# The turn-of-month effect: PF 1.38, but only $4,647 in six years

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Question:** Can you make money by holding only around the end and start of each month?  
**Verdict:** ⚠️ Positive, but small. Profit factor 1.38, and a total of **+$4,647** over six years

## The hook
Most posts in this library end with "it lost money". This one didn't.

We tested one of the oldest calendar effects in the stock market, with costs included, and it came out positive. A profit factor of 1.38 would look good in any screenshot.

Then we looked at the other number: $4,647 in six years. This post is about the distance between those two numbers.

## The idea and where it came from
Stock returns have tended to bunch up around the change of month: the last trading day or so of the old month and the first few of the new one. Researchers have written about it for decades, for example **Ariel (1987)**, **Lakonishok & Smidt (1988)** and **McConnell & Xu (2008)**.

A popular explanation is money flow: salaries, pension contributions and fund rebalancing arrive around the same dates. It sounds reasonable, but the cause is still debated.

## The rules in plain words
- **Buy** around the end of the month.
- **Hold** into the first trading days of the new month.
- **Sell**, then stay out until the next month end.

There is no indicator and no chart pattern. The calendar is the whole signal.

## How we tested it
- **Period:** 2021–2026
- **Costs:** included
- **Main measures:** net profit and profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even.

## What happened

| Measure (backtest, after costs) | Result |
|---|---|
| Profit factor | **1.38** |
| Net profit, whole period | **+$4,647** |
| Verdict | Positive, but small |

## What the two numbers mean together
This is simple arithmetic on the results above, not extra test data:

| | About |
|---|---|
| Average per year (÷ 6) | $775 |
| Average per month (÷ 72) | $65 |
| Total of the losing trades | $12,200 |
| Total of the winning trades | $16,900 |

So the test lost about $12,200 on its bad trades to end $4,647 ahead. The $65 a month is only an average. Real months would be a mix of wins and losses.

## Why a good PF can still be a small result
**PF measures quality, not size.** It tells you how much the winners made for each dollar the losers lost. It says nothing about how often you trade.

This idea can trade only when the month changes: 12 times a year, or about 72 times per market in six years. You can't speed it up.

That creates two problems:

1. **Little income.** A small number of trades needs either a big edge or a big position to add up.
2. **Little evidence.** Around 72 month changes is a small sample. A few good or bad months can move the PF a lot, so 1.38 is much less certain than the same figure from a thousand trades.

The tempting answer is to trade it bigger. But a bigger position multiplies the losses and the drawdown as well as the profit. It doesn't improve the edge.

## Caveats
- We report the profit factor and net profit only. The market, position size, account size, trade count, drawdown and yearly results are not part of this write-up.
- Without the account size, $4,647 can't be turned into a percentage return. Without the drawdown, we can't say how rough the ride was.
- We did not compare it here with simply buying and holding. A long-only rule can look good just because the market was rising.
- The effect is widely known, and a well-known effect can fade.
- The position is held overnight for several days, so swap and gaps matter. Your broker's costs may differ from ours.

## The lesson for you
1. **Always ask for the second number.** When someone shows you a profit factor, ask for the net profit, the number of trades and the drawdown.
2. **Check how often a strategy can trade.** With 12 chances a year, it can take years to learn whether it still works.
3. **Don't fix a small edge with big size.** If the result only looks interesting with high leverage, the leverage is what you are looking at.
4. **"Positive but small" is a real answer.** It isn't a failure, and it isn't an income.

For a prop-firm challenge, this is a poor fit on its own: there are few trades, they are held overnight, and a profit target pushes you to oversize them.

Related: in [post #10](../../strategies/index-system/) we combined the turn of the month with a second index effect. The curve was smoother, but still not worth trading after costs.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
