# VWAP + EMA combos: 108 variants, none profitable in both halves

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Verdict:** ❌ Failed: 0 of 108 variants made money in both halves of the test

## The hook
"VWAP tells you who is in control. The EMA tells you the trend. When both agree, you enter."

It is one of the most repeated intraday recipes online, and it sounds sensible: two tools, two confirmations, fewer bad trades. In [post #3](../../strategies/vwap-intraday/) we tested popular VWAP rules on their own, and they did not hold up on new data. The usual reply to a result like that is: "you need to **combine** it with an EMA."

So we tested the combination. Not one version of it, but **108**.

## The idea in plain words
- **VWAP** (volume-weighted average price) is the average price of the session, weighted by volume. Price above it is read as buyers in control, price below it as sellers in control.
- **EMA** (exponential moving average) follows recent price and is used as a trend filter.
- **The combo** trades only when the two agree. The hope is that the second tool removes the bad trades of the first.

On CFD charts, "volume" means tick volume: how often the price changed, not how many contracts traded.

## How we tested it
- **Period:** 2021–2026, trading costs included.
- **Variants:** 108 versions of the VWAP + EMA idea.
- **The pass mark:** split the test period into two halves. A variant passes only if it is profitable in **both**.

Why two halves? When you try 108 versions of anything, some can look good by luck. Asking for a profit in two separate periods is a simple way to catch that. It is a low bar, too: it does not ask for a *good* profit, only for a profit twice.

## What happened

| Measure | Result (backtest, after costs) |
|---|---|
| Variants tested | **108** |
| Profitable in both halves | **0** |

Not one version passed.

To see how weak that is, imagine 108 separate coin-flip strategies with no edge and no costs, each with a 50% chance of a profitable half. About a quarter of them, **27**, would pass both halves by pure luck. This is only an illustration, not part of our test: real variants resemble each other, so they are not 108 independent tries, and real trades pay costs. But it shows that passing this check is not a lot to ask.

## Why a second indicator may not help
These are our explanations, not something the test proves:

- **Both tools read the same price.** VWAP and an EMA are both averages of past prices. When they agree, that is often one piece of information shown twice, not two independent confirmations.
- **A filter cannot create an edge.** It can only choose among the trades the basic idea gives it. If the good and bad trades look the same to the filter, it removes both.
- **Costs stay.** Every intraday trade pays the spread, however many confirmations it had.

## Caveats
- We tested 108 variants, not every possible one. Another market, timeframe or exit could behave differently, but that has to be shown, not assumed.
- "Not profitable in both halves" does not mean every variant lost money over the whole period. It means none was consistent enough to pass.
- We report the summary result only. Profit factor, drawdown and trade counts per variant are not part of this write-up.
- The test used CFD data. It says nothing about VWAP built from real exchange volume, or VWAP used as a benchmark for executing large orders.

## The lesson for you
1. **Ask how many versions were tried.** One great backtest means little if it is the best of 108.
2. **Split your test in two.** If a setting works in only one half, treat it as luck until proven otherwise.
3. **Test the basic idea before adding filters.** If it has no edge alone, another indicator usually gives you a cleaner-looking chart, not a better strategy.

If you are preparing for a prop-firm challenge, do this check before you pay for the attempt. It costs nothing, and it can stop you from risking a fee on a setting that only worked in one part of the past.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
