# Fading the Asia-range sweep on forex: PF 0.74

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Market:** Forex  
**Verdict:** ❌ Failed: it earned about $0.74 for every $1.00 it lost

## The hook
"Asia builds the range. London grabs the liquidity. Then the real move starts."

If you follow smart-money or ICT-style content, you have seen this chart: price pokes above the Asian high, stops out the early buyers, then reverses and falls all day. The advice that follows is to wait for the sweep and trade against it.

It is a good story, and you can find a perfect example in almost any week. So we tested what happens when you take the trade as a rule, not only on the days that look good afterwards.

## The idea in plain words
- **The range:** forex is often quieter during the Asian session, so the session leaves a visible high and low.
- **The sweep:** later, price moves beyond one of those levels. The story says stop orders sitting there get triggered.
- **The reversal:** if the move was only a hunt for stops, price should turn back into the range. The strategy trades in that direction, against the sweep.

The whole idea depends on one claim: that a break of the Asian range is **false often enough, and reverses far enough**, to pay for the times the break is real.

## How we tested it
- **Market:** forex
- **Period:** 2021–2026
- **Costs:** included
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even; below 1.00 loses money.

## What happened

| Measure | Result (backtest, after costs) |
|---|---|
| Profit factor | **0.74** |
| Break-even level | 1.00 |

This was not a near miss. With the same losing trades, the winning trades would have needed to bring in about **35% more** just to reach zero (1.00 ÷ 0.74 ≈ 1.35).

## Why the chart looks better than the test
These are our explanations, not something the test proves:

- **You only call it a sweep afterwards.** When price breaks the Asian high, a sweep and a real breakout look the same. The label "sweep" is added once price has reversed. A rule has to act before that.
- **The failed ones are easy to forget.** Days when price broke the range and kept going rarely become a lesson video. In a backtest they count like every other day.
- **Costs weigh more on small targets.** If the range is narrow, the spread is a bigger share of each trade.

## "So should I just do the opposite?"
It is a fair question, and the answer is **not automatically**. Costs hurt both sides: if a rule loses partly because of the spread, the reversed rule pays that spread too. Stops and targets also do not mirror neatly. The opposite of a losing strategy is a new strategy, and it needs its own test.

## Caveats
- This is our version of the idea. Traders define the range, the sweep and the entry in different ways, and another definition could behave differently. That has to be shown, not assumed.
- The result is for forex only. It says nothing about gold, indices or crypto.
- It tests a fixed rule, not a trader who adds personal judgement to each setup.
- We report the profit factor only. Trade count, drawdown and results per pair or per year are not part of this write-up, so please don't read it as a full risk picture.

## The lesson for you
1. **Define the setup before the outcome.** Write down what counts as a sweep using only what you can see at the moment of entry. If you need the reversal to recognise it, it is not an entry rule.
2. **Log every break of the range, not only the ones that reversed.** The days you would rather skip are the ones that decide the result.
3. **Work out your own profit factor after costs.** Add up the wins, divide by the losses. If it is below 1.00, a better story will not fix it.

On a prop-firm challenge, a rule like this works against you twice: you pay for the attempt, and each losing series brings you closer to the loss limit.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
