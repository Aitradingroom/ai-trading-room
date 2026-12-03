# Turn-of-the-month + IBS on an index basket

**Platform:** MetaTrader 5 (Expert Advisor)  
**Verdict:** ⚠️ Weak — two documented edges together gave a smoother curve, but still not worth trading after costs

## The hook
In [post #4](../ibs-mean-reversion/) we found that IBS mean reversion on stock indices is a real edge, but a small one that costs almost eat. A natural next thought: if one weak edge is not enough, what about **two weak edges that don't depend on each other**, traded together on a basket of indices?

That is what this system does. It glues the IBS pullback rule to one of the best-known calendar effects in equities — the **turn of the month** — and sizes every position by volatility so no single index dominates.

The result: the combination did what diversification is supposed to do and **smoothed the curve**. It did *not* turn two weak edges into one worth trading once costs were included.

## The idea and where it came from
Two separate, well-documented stock-index effects:

- **A) Turn of the month.** Stock returns tend to cluster around the end and the very start of each month. This was documented by **McConnell & Xu (2008)**, among others; a common explanation is the regular flow of salaries, pension contributions and fund rebalancing at month end.
- **B) IBS mean reversion.** Buy an index after it closes near the low of its daily range during a pullback, and sell into the bounce — the same rule as in [post #4](../ibs-mean-reversion/).

Because one effect is about the *calendar* and the other about *price action*, they should trigger at different times. On paper, that is exactly what you want when combining strategies.

## The rules in plain words
Everything runs on the **daily** bar, long only. The EA acts once per day, a short delay after the daily bar opens.

**A) Turn of the month**
- Buy each index on the **last trading day of the month**.
- Hold it through the **first few trading days of the new month**, then close.
- A safety exit closes the position if it has been held too long.

**B) IBS pullback**
- Buy when the last day closed in the **bottom part of its own range** (low IBS) *and* price is well below its recent high (a pullback band based on the average daily range).
- Sell when a day closes **above the previous day's high** — the bounce.

**Position size: volatility targeting**
- Each position is sized so that a calmer index gets a larger position and a wilder index a smaller one (target volatility ÷ recent annualised volatility).
- Each position is capped, and the **whole basket** has a cap on total exposure — a lesson taken straight from post #4, where the uncapped basket had a −40% month.
- The two components are tracked separately, so the EA can report which part made or lost money.

The default basket is nine stock indices: US500, US30, NAS100, UK100, GER40, FRA40, EU50, JP225 and HK50. Each component can be switched on or off.

## How it was tested
- MetaTrader 5 Strategy Tester on a retail broker's index CFD data, one EA trading the whole basket.
- At the end of a run the EA prints its own report: how many months were positive and negative, the worst and best month, the result before and after 2016, the return per year and the profit per component (IBS vs turn of the month).

## What happened
Combining the two weak edges **smoothed the equity curve** — the diversification did its job — but the result was **still not worth trading after costs.** Two small edges added together stayed small.

## The lesson for you
- **Diversification smooths, it doesn't create.** Mixing strategies can lower the bumps in a curve, but if each piece has only a thin edge after costs, the mix will too.
- **Calendar effects and pullback rules are well known.** That is why they are easy to find in research — and also why so little of the edge is left for a retail trader paying spreads and overnight financing on CFDs.
- **Cap the basket.** Volatility sizing and a total exposure cap are what keep a multi-index system from repeating the −40% month we saw in post #4.
- **"Weak" is an honest verdict.** Not every idea is a disaster or a goldmine; many just don't pay enough to be worth the risk and the effort.

## Files
- [`Index_System.mq5`](Index_System.mq5) — the MT5 EA: multi-index basket, turn-of-the-month and IBS components (each can be switched on/off), volatility-targeted sizing with per-position and basket caps, monthly/yearly and per-component report
- Related: [IBS mean reversion on stock indices (post #4)](../ibs-mean-reversion/)

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results, past performance does not predict future returns, and trading leveraged products can lose more than you deposit.
