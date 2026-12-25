# Inside-bar breakouts: the quiet candle that didn't pay (PF 0.87)

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

**Pattern:** Inside-bar breakout  
**Verdict:** ❌ Failed: it earned about $0.87 for every $1.00 it lost

## The hook
"The market is coiling like a spring. Trade the break."

The inside bar is one of the first patterns many price-action traders learn. It takes two candles, it needs no indicator, and the entry and the stop seem to draw themselves. It also feels logical: price goes quiet, then it moves.

We tested whether that move pays.

## The idea in plain words
- **The inside bar:** a candle whose high and low both sit inside the range of the candle before it.
- **The story:** the smaller range shows a pause. Buyers and sellers are waiting, and pressure builds up.
- **The trade:** when price leaves the range, follow it in that direction.

There are two claims hidden in there. The first is that a quiet candle is followed by a bigger move. The second is that **the side that breaks first is the side that keeps going**. A breakout trader needs the second one. A big move does not help if price breaks up, takes you in, and then falls.

## How we tested it
- **Period:** 2021–2026
- **Costs:** included
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even; below 1.00 loses money.

## What happened

| Measure | Result (backtest, after costs) |
|---|---|
| Profit factor | **0.87** |
| Break-even level | 1.00 |

With the same losing trades, the winning trades would have needed to bring in about **15% more** just to reach zero (1.00 ÷ 0.87 ≈ 1.15). And zero is not the goal: a rule needs a margin above it to survive worse fills and bad periods.

## Why the pattern can still look convincing
These are our explanations, not something the test proves:

- **Inside bars are common.** With so many on every chart, it is easy to find great examples. It is just as easy to scroll past the ones that failed.
- **Quiet does not tell you direction.** A small candle may say something about how much price is moving. It says little about which way it goes next.
- **Small candles make costs bigger.** If the stop is based on a narrow range, the spread takes a larger share of every trade.

## A quick example of the cost problem
This is simple arithmetic, not data from the test. Say the spread is 1 point:

| Stop distance | Spread as a share of your risk |
|---|---|
| 20 points | 5% |
| 10 points | 10% |
| 5 points | 20% |

The tight stop is often sold as the pattern's advantage. It also means you pay more, relative to your risk, each time you enter.

## Caveats
- This is our version of the idea. Traders use different timeframes, trend filters, entries and exits, and another version could behave differently. That has to be shown, not assumed.
- It tests a fixed rule, not a trader who picks setups by judgement.
- We report the profit factor only. The breakdown by market and timeframe, the trade count and the drawdown are not part of this write-up, so please don't read it as a full risk picture.
- A losing rule does not become a winner when you reverse it. The reversed trade pays the spread too, and it needs its own test.

## The lesson for you
1. **Separate "it will move" from "it will move my way".** Many setups only suggest the first. You get paid for the second.
2. **Count every inside bar, not the pretty ones.** Take one market and one timeframe, write the rule down, and log each signal in order, including the ones you would rather skip.
3. **Check the spread against your stop before you enter.** If it is a large share of your risk, the setup has to be much better than average just to break even.

On a prop-firm challenge, a frequent pattern with a PF below 1.00 is a slow leak: no single trade looks like the problem, but more trades bring you closer to the loss limit.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
