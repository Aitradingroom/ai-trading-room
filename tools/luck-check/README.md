# Luck Check: could your backtest be luck?

A small Python script. Give it your list of trades and **how many versions you tried**. It tells you how easily luck alone could produce the same result.

Plain Python 3.8 or newer. No installs, no account, and your trades never leave your computer.

## Use it
```bash
python luck_check.py trades.csv --column profit --tries 50
```
| Option | Meaning |
|---|---|
| `--column` | Column name or number (first = 0). Not needed if the file has one column |
| `--tries` | How many settings, filters or versions you tried before this one. Be honest: this matters most |
| `--cost` | Extra cost to take off every trade |

One row per trade, oldest first. Results can be in money or in R.

## Why the number of tries matters
`example_coin_flips.csv` holds pure coin flips. We made 200 random "strategies" with 150 trades each and kept the best one.

| | You say 1 try | You say 200 tries |
|---|---|---|
| Profit factor | 1.48 | 1.48 |
| Chance of this result with no edge | 0.8% | **80.7%** |
| Checks passed | 4 of 4 | 3 of 4, "unproven" |

It is the same file both times. If you hide your tries, even a coin looks like a strategy.

## The four checks
1. **Enough trades:** 100 or more.
2. **Luck:** we shift your trades to an average of zero, draw them again 5,000 times and count how often the result is as good as yours. Then we correct for the number of tries: `1 - (1 - p)^tries`.
3. **Both halves:** the first and the second half must both make money.
4. **Not a few lucky trades:** the total must stay positive without the best 5% of trades.

## What it cannot do
- It does not find look-ahead mistakes, wrong costs or bad price data.
- It treats trades as independent. If yours overlap or come in streaks, the real chance of luck is higher.
- The correction treats your tries as independent. If they were near copies of each other, it is stricter than needed.
- 4 of 4 is not a promise of profit. It means the next step is worth it: data the strategy has never seen.

Tests: `python test_luck_check.py`. MIT License.
