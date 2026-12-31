# Do good backtests survive? 621 of them, sent back to 2005

> **Backtest research, trading costs included.** Research and education only, not financial advice.

**Question:** If a strategy looked good from 2020 to 2026, did the same rule also work before?  
**Verdict:** ⚠️ Often, but not reliably. **404 of 621** still made money (65%). 217 lost.

![Share of tests that also made money in the older years, by profit factor](../../assets/backtests-that-survived.png)

## How we tested it
- One rule on one market and one timeframe is one test. We compared **6,608 tests**: 467 rules on 11 markets.
- Each test had at least 60 trades in both periods and at least 10 older years.
- "Good" means a profit factor (PF) of 1.2 or more in 2020–2026: at least 1.20 won for every 1 lost.
- The rules were not changed, and none was chosen by looking at the older years.
- Costs are taken off in both periods.

## What happened
| PF 2020–2026 | Tests | Also profitable in the older years |
|---|---|---|
| below 0.8 | 2,321 | 8% |
| 0.8 to 1.0 | 2,593 | 23% |
| 1.0 to 1.2 | 1,073 | 42% |
| 1.2 to 1.5 | 456 | 62% |
| 1.5 to 2.0 | 137 | 69% |
| 2.0 or more | 28 | 89% |

- A backtest is not worthless: the stronger it was, the more often the rule had also worked before.
- The typical good test fell from a PF of **1.33** to **1.09** in the older years. Plan with less than your backtest shows.
- Only **192 of the 621** kept a PF of 1.2 or more.

## What these numbers do not say
- Stock indices and gold rose in both periods. That helps rules that only buy.
- Costs in the older years are estimated from today's costs.
- Many of these tests are related (similar rules, linked markets), so they are not 621 independent proofs.
- The top group has only 28 tests.

## Check your own strategy
Keep some years aside and look at them once, at the end. Then run your trade list through our free [Luck Check](../../tools/luck-check/).

The full article is on our website: [Which profitable trading strategies survive 22 years?](https://www.aitradingroomlab.com/tests/profitable-strategies-22-years.html)
