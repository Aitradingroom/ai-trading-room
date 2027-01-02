# Fading the high and low of big-volume candles: PF 0.5–0.96

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Levels tested:** the high and low of big-volume daily, H4 and weekly candles  
**Verdict:** ❌ Failed. Profit factor stayed below 1.00, from 0.50 to 0.96

## The hook
"Look at that volume. Big money was there. When price comes back to that candle, it will react."

The idea is easy to like. A candle with unusually heavy volume stands out on the chart, and its high and low give you two ready-made lines. It feels like support and resistance with evidence behind it.

We tested whether trading against the first contact with those lines pays.

## The idea in plain words
- **The candle:** a daily, H4 or weekly candle with big volume compared with normal.
- **The levels:** its high and its low.
- **The trade:** when price comes back and touches a level, trade against the move. Sell at the high, buy at the low.
- **The story behind it:** heavy activity happened there, so someone is expected to defend the price.

## How we tested it
- **Period:** 2021–2026
- **Costs:** included
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even; below 1.00 loses money.

## What happened

| Tested | PF after costs (backtest) |
|---|---|
| Fading a touch of the high or low of big-volume daily, H4 and weekly candles | **0.50–0.96** |

At the low end, winning trades brought in only $0.50 for every $1.00 lost. At the high end it was $0.96: closer, but still losing.

## Why the level can still look powerful
These are our explanations, not something the test proves:

- **Big candles are easy to remember.** A clean bounce from one makes a great screenshot. A level that price walked straight through rarely gets posted.
- **Heavy volume does not say who was right.** Every trade has a buyer and a seller. A busy candle tells you many trades happened, not which side will defend the price later.
- **"Volume" may not mean what you think.** Spot forex has no central exchange, and on many forex and CFD charts the volume shown is tick volume: a count of price updates, not of money traded.

## Caveats
- This is our version of the idea. A different definition of "big volume", a confirmation signal or another exit could behave differently. That has to be shown, not assumed.
- We report the profit factor range only. Markets, trade counts, drawdowns, exits and results per timeframe are not part of this write-up.
- Costs differ between brokers, and a backtest is not a live result.

## The lesson for you
1. **Write down "big volume" before you test it.** If you pick the candle by eye afterwards, you will pick the ones that worked.
2. **Count every touch,** including the ones that broke through.
3. **Check what your platform's volume really counts.**
4. **Do not treat a level as a reason on its own.** In this test, the touch alone did not cover costs and losses.

Related: [Volume tools on CFD tick volume: four famous rules, zero winners](../volume-tools/) and [Liquidity sweeps and Quasimodo](../liquidity-sweeps/).

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
