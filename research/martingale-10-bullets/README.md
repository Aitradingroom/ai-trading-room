# Martingale "10 bullets" on $100: 47 hits, 146 blow-ups

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Question:** Can a few big martingale wins pay for all the small accounts that blow up?  
**Verdict:** ❌ Not in this test. 47 attempts hit the target, 146 were blown, and the net result was **-$452**

## The hook
"I only risk $100. If it blows up, so what? One good run pays for all of them."

This is one of the more honest-sounding arguments for martingale. It doesn't promise a smooth curve. It accepts the blow-up and says the wins are big enough to cover it.

That is a claim you can count. So we counted.

## The idea in plain words
- **Martingale:** after a losing trade, you increase the size of the next one, so that one win recovers the losses before it.
- **"Bullets":** you treat your money as a set of small shots. Each shot ends in one of two ways: it reaches its profit target, or it is blown.
- **The hope:** most bullets miss, but the few that hit pay for the rest.

The second and third points are not foolish. Many sound methods lose more often than they win. The question is always the same: **are the hits big enough for how rare they are?**

## How we tested it
- **Starting point:** $100
- **Period:** 2021–2026
- **Costs:** included
- **What we counted:** how many attempts hit the target, how many were blown, and the net result

## What happened

| Measure (backtest, after costs) | Result |
|---|---|
| Attempts that hit the target | 47 |
| Attempts blown | **146** |
| Total | 193 |
| Hit rate | about 24% |
| Net result | **-$452** |

About three out of four attempts ended in a blow-up. The hits did pay back a good part of the damage, but not all of it.

## The number that decides it
This is simple arithmetic from the counts above:

146 blown ÷ 47 hits ≈ **3.1**

For every hit, about 3.1 attempts were blown. So if every blown attempt costs the same amount, an average hit has to bring in more than 3.1 times that amount just to reach zero. In this test the hits fell short.

## Why it can look like it works
Also arithmetic, not extra test data. If each attempt has about a 24% chance to hit, and attempts are independent of each other:

| Blown in a row | Chance |
|---|---|
| 3 | about 43% |
| 5 | about 25% |
| 10 | about 6% |

Turn the last row around: about 94% of people who fire ten bullets will see **at least one hit**. That hit makes a great screenshot. It says nothing about whether the ten bullets together made money.

## Why doubling runs out so fast
Here is a textbook example, not the exact settings of our test. Start with a $1 risk and double after every loss:

| Losses in a row | Next trade's risk | Total already lost |
|---|---|---|
| 3 | $8 | $7 |
| 5 | $32 | $31 |
| 6 | $64 | $63 |

After six losses, $37 of the $100 is left and the next step needs $64. The account can't place it. Six losses in a row is unusual for one series of trades, but over hundreds of trades it is a normal thing to meet.

Doubling also doesn't improve the trades themselves. If the entries have no edge, larger size only makes the same losing trades larger.

## Caveats
- This is one version of the idea. Other targets, step sizes or entries would give other counts.
- We report the counts and the net result only. The entry rules, the market, the target size and the yearly results are not part of this write-up.
- 47 hits is not a large sample. A few more or fewer would change the net result, so don't read -$452 as a precise forecast.
- The table of blow-ups in a row assumes independent attempts. Real markets have trends and quiet periods, so real streaks can be longer or shorter.

## The lesson for you
1. **Count every bullet.** Keep one list with every attempt, including the blown ones. Add it up before you judge the method.
2. **Know your break-even ratio.** Divide your losses by your wins. Your average win has to be larger than that many average losses. This check takes one minute and works for any strategy.
3. **Keep the good part of the idea.** Limiting what one attempt can cost you is sensible. You can have that without martingale: risk the same small share of the account on each trade. At 1% risk, six losses in a row cost about 6% of the account, and you are still there for the seventh trade.
4. **Work on the entry first.** Position size can protect an edge, but it can't create one.

Related: [the "Shadow" grid robot](../../strategies/shadow-grid/) shows another system that wins often until the loss it was hiding arrives, and [the no-stop-loss test](../no-stop-loss/) shows what an open-ended loss does to drawdown.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
