# Why "$5k → $3.5 million" backtests lie (the compounding trap)

**Type:** Education post  
**Verdict:** ⚠️ A compounded backtest curve is the least trustworthy number in a strategy report. Look at drawdown, worst month and the first year instead.

## The hook
You have seen the screenshots: *"$5,000 → $3.5 million in 5 years, fully automated."* A smooth curve that bends up like a hockey stick.

Here is the uncomfortable part: **we produced one of those screenshots ourselves.** Our own 5-market portfolio backtest from [post #14](../../strategies/portfolio-5/), at 1% risk per trade with compounding, turned **$5,000 into $3.52 million** on paper (2021–2026).

We did not post it as a headline, because that number is not real. This post explains why — so you can spot the same trap in anyone's backtest, including ours.

## The idea: what compounding does
Compounding means every trade risks a fixed *percentage* of the current balance. When the account grows, the position size grows with it. In a backtest this has no friction: the tester happily trades a $3 million account exactly like a $5,000 account, only with bigger numbers. Small edges, multiplied for six years, explode into absurd end balances.

The curve is mathematically correct. It is just describing a world that does not exist.

## Four reasons the $3.52 million is fiction
1. **Maximum lot size.** In the later years the positions hit the broker's cap (**100 lots**). From then on the account can't grow its size any more, so growth stalls — at high risk, the 2025–2026 returns actually fall. The "exponential" curve was already broken inside the backtest itself.
2. **Liquidity and slippage.** The backtest fills 100 lots at the quoted price, every time. Real markets don't. At that size you move the price, you get partial fills, and slippage on breakouts and news is much worse than the modelled spread.
3. **Selection bias.** The five markets were chosen **after** seeing which ones had worked in earlier tests (posts #11 and #13). Part of the result is the past being fitted, not an edge being found.
4. **A drawdown in percent hides real money.** At 2% risk the same portfolio had a **58% max drawdown** — more than half of the account gone at one point. On a seven-figure paper balance, 58% is a loss nobody would sit through. A percentage looks calm on a report; the money it represents does not.

## What we look at instead
When you judge any backtest — ours, a seller's, or an influencer's — skip the end balance and ask for these:
- **First-year return** — before compounding inflates everything, this is the most honest growth number.
- **Max drawdown** — the deepest fall from a peak. Choose risk by the drawdown you can survive.
- **Worst month** — what your worst 30 days would have felt like.
- **% of months positive** — how often you would have been happy vs. worried.
- **An out-of-sample period** — data the strategy never saw while it was being built.

In [post #14](../../strategies/portfolio-5/) you can see these side by side: at 0.5% risk the backtest's max drawdown was 25% and the worst month −12%; at 2% risk it was 58% and −36%. Same strategy, same markets — the only thing that changed was risk.

## How this changed our own reporting
This is why our robot results are reported differently: a fixed $25,000 start, max drawdown, prop-challenge **simulations** with a 6% loss floor, and an out-of-sample check — not a compounded end balance. See the [main page](../../#our-robots-for-rent).

## The lesson for you
- **A huge compounded curve tells you almost nothing.** It mostly measures how long the test ran and how much risk was used.
- **Check the limits:** max lot size, liquidity, slippage, and whether the markets were picked after the fact.
- **Judge a strategy by its pain, not its peak:** drawdown, worst month, first year, out-of-sample.

## Files
Write-up only. This post uses results from our robot portfolio, so no code, rules or settings are published.

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
