# "Never use a stop loss": the same trades, with and without a stop

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Question:** Do you make more money if you remove the stop loss?  
**Verdict:** ❌ No. Without a stop, the same trades made less, and the worst drawdown went from 9.8% to 17.3%

## The hook
"Stop losses are how brokers take your money. Price hits your stop, then goes exactly where you said it would."

Every trader has lived this. You get stopped out, price turns, and the trade would have been a winner. After it happens a few times, removing the stop starts to sound smart.

So we took one set of trades and ran it twice: once with its stop loss, once without.

## The idea in plain words
The claim against stops has a true part. A stop does close some trades that would have recovered. Remove it, and those trades get the time to come back.

But the stop also closes trades that **never** come back, or that get much worse first. Remove it, and you keep those too. So the real question is which group weighs more.

## How we tested it
- **Same trades, two versions:** one with the stop loss, one without
- **Period:** 2021–2026
- **Costs:** included
- **What we compared:** net profit and maximum drawdown (the largest fall from a peak)

## What happened

| Measure (backtest, after costs) | With stop | Without stop |
|---|---|---|
| Net profit | **$9,912** | $9,117 |
| Maximum drawdown | **9.8%** | 17.3% |

- **Profit:** $795 lower without the stop, about 8% less.
- **Drawdown:** about 1.8 times as deep.

The no-stop version was still profitable, and that is what makes it dangerous. If you only looked at the final profit, you might call the two versions nearly equal. The drawdown shows what that profit cost.

Another way to see it: for each 1% of maximum drawdown, the version with a stop made about $1,010. The version without one made about $530.

## Why "it always comes back" feels true
These are our explanations, not something the test proves:

- **You remember the stop that was hit by a few points.** The stop that saved you from a much bigger loss is easy to forget, because you had already left the trade.
- **Removing the stop hides losses.** More trades end as small winners, so the history looks better. The few that don't recover carry the damage.
- **An open loss doesn't feel like a loss.** Your equity has already fallen, even if your balance hasn't.

## Why the deeper drawdown matters
This is simple arithmetic, not extra test data:

| Drawdown | Gain needed to get back to the peak |
|---|---|
| 9.8% | about 10.9% |
| 17.3% | about 20.9% |

Now think of a prop-firm challenge. Many have a maximum loss limit, and 10% is a common example. A 17.3% drawdown breaks that limit, and the account is closed before any recovery. Even 9.8% is far too close for comfort: the version with a stop is not "safe" at that size either.

## Caveats
- This is one set of trades. Another strategy could react differently, and some lose less from removing the stop than others.
- It does not say which stop distance is best. A stop that is too tight can hurt a strategy as well.
- The worst case without a stop may not be in the data. A backtest only shows the bad moves that happened in its period.
- A stop loss is not a guarantee. Price can gap past it, and you can be filled at a worse level.
- We report net profit and maximum drawdown only. The entry rules, the market, the trade count and the yearly results are not part of this write-up.

## The lesson for you
1. **Compare drawdown, not only profit.** Two results can end close together and carry very different risk.
2. **Test your own stop honestly.** Take your last 50 trades and write down what each would have done without the stop. Include the ones that kept going against you.
3. **If your stop is hit too often, look at its distance and your position size first.** A wider stop with a smaller position keeps the risk per trade the same. No stop leaves it open.

Related: [the "Shadow" grid robot](../../strategies/shadow-grid/) shows what no stop loss looks like when a system also keeps adding to losing trades.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
