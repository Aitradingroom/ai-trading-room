# Gold Parabolic SAR and the "92% prop pass" claim: failed

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Market:** Gold  
**Claim tested:** a Parabolic SAR strategy that passes prop-firm challenges 92% of the time  
**Verdict:** ❌ Failed. The claim did not hold up in our test

## The hook
"92% pass rate" is a clever number. It doesn't promise you profit, so it sounds modest. It promises the thing many traders want most: a funded account.

We tested the claim on gold and it failed. We kept only that verdict from the test, not a detailed results table, so we won't give you a pass rate or a profit factor of our own. What we can do is show you how to check a claim like this yourself. That works for any strategy, not only this one.

## The idea in plain words
The **Parabolic SAR** was published by J. Welles Wilder in 1978. SAR stands for "stop and reverse". It draws dots on the chart:

- **Dots below price:** the indicator says the trend is up.
- **Dots above price:** it says the trend is down.
- **Price touches the dots:** they jump to the other side. In the original method you close the trade and open the opposite one.

The dots move closer to price as a trend continues, so it works like a trailing stop. Gold is a popular choice because it can trend strongly. The known weakness is a sideways market, where the dots keep flipping and each flip can be another small loss plus another spread.

## How we tested it
- **Market:** gold
- **Period:** 2021–2026
- **Costs:** included
- **Question:** does the "92% prop pass" claim hold up?

## What happened

| | Result |
|---|---|
| Claimed pass rate | 92% |
| Our verdict (backtest, after costs) | **Failed** |

## What would a 92% pass rate need?
**The rest of this section is arithmetic, not data from our test.** Take a simple challenge: reach +8% before you hit −10%. Every trade wins or loses the same amount, and there is no daily loss limit or time limit.

**With no edge at all**, a strategy still passes quite often:

| Challenge | Pass rate with zero edge |
|---|---|
| Phase 1: +8% before −10% | 56% |
| Phase 2: +5% before −10% | 67% |
| Both phases | 37% |

So a pass rate means little until you compare it with this luck level. Passing one phase is close to a coin flip in this example, even with a strategy that has nothing.

**To reach 92% in phase 1**, you need a real edge:

| Risk per trade | Win rate needed | Profit factor needed, after costs |
|---|---|---|
| 1% | 55.9% | 1.27 |
| 0.5% | 53.0% | 1.13 |
| 0.25% | 51.5% | 1.06 |

Those numbers may look small, but they are after costs and they have to last. A daily loss limit makes the task harder.

**With a small negative edge**, lower risk makes things worse. At a profit factor of 0.95:

| Risk per trade | Pass rate, phase 1 |
|---|---|
| 1% | 44% |
| 0.5% | 34% |
| 0.25% | 17% |

Small risk helps when you have an edge. Without one, it only gives the costs more time to work.

## Four ways to get a "92%" that means nothing
These are general warnings. We are not saying that this particular claim was made in any of these ways.

1. **A small sample.** If 23 out of 25 attempts passed, that is 92%. The true rate could still plausibly be anywhere from about 75% to 98%.
2. **Overlapping attempts.** Start a "new" challenge every day of the same good month and you get about 20 passes. It is really one good month, counted 20 times.
3. **Settings chosen afterwards.** Try many settings, keep the best, and report its pass rate on the same data.
4. **Missing rules.** Leave out the daily loss limit, the second phase or the spread, and the pass rate goes up.

## Caveats
- We report the verdict only. The pass rate we measured, profit factor, trade count, drawdown, timeframe and settings are not part of this write-up. That makes this post weaker evidence than our posts with full numbers.
- This is our version of the idea. Other settings, timeframes or filters could behave differently. That has to be shown, not assumed.
- The tables use a simple model with equal wins and losses and independent trades. Real trades come in different sizes and in streaks.
- Prop-firm rules differ. Use your own firm's numbers.

## The lesson for you
1. **Ask "compared with what?"** Find the luck level first: for one phase, divide the loss limit by the loss limit plus the target. Here that is 10 ÷ (10 + 8) = 56%.
2. **Ask how many separate attempts there were.** Not how many start dates, but how many periods that don't overlap.
3. **Ask for the profit factor after costs.** If it is below 1.00, a high pass rate was luck or a missing rule.
4. **Passing isn't the finish line.** A funded account has a loss limit too. A strategy without an edge will usually find it.

Want to check your own results? Our free [Luck Check](../../tools/luck-check/) tool helps you see whether a backtest could be luck.

Related: [Martingale "10 bullets"](../martingale-10-bullets/) is another example of a hit rate that hides the real result.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
