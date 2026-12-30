# Four famous scalping setups on 1- and 5-minute charts: all lost after costs

> **Backtest research, 2021–2026.** Profit factors below are before costs; the verdict is after costs. Research and education only, not financial advice.

**Question:** Do well-known price-action setups make money on 1- and 5-minute charts?  
**Verdict:** ❌ Failed. All four lost money after costs across the 11 markets we tested

## The hook
Scalping has an attractive promise: small stops, lots of trades, and no waiting. The setups also come from respected names, with books behind them, not from an anonymous video.

So we took four of the best known and ran them on fast charts. Before costs, only one of them stayed above break-even. After costs, none did.

## The four setups in plain words
These are short summaries of the general ideas:

| Setup | Linked to | The idea |
|---|---|---|
| **Holy Grail** | Linda Raschke | In a strong trend, wait for a pullback to a moving average, then rejoin the trend |
| **H2 / L2** | Al Brooks | In a trend, take the *second* attempt to end the pullback, not the first |
| **Turtle Soup** | Linda Raschke and Larry Connors | Price breaks a recent high or low, fails, and comes back. Trade against the breakout |
| **Block break** | Bob Volman's style | Price builds a tight cluster of candles. Trade the move out of it |

Two of them follow a trend, one fades a failed breakout, and one trades a breakout. They are quite different ideas, so this isn't one idea tested four times.

## How we tested it
- **Period:** 2021–2026
- **Charts:** 1-minute and 5-minute
- **Markets:** 11
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even.
- **Two looks:** first before costs, to see if the signal has any edge at all, then after costs.

## What happened

| Setup | PF before costs | After costs |
|---|---|---|
| Holy Grail | **0.56–0.87** | Lost |
| H2 / L2 | **0.86–1.02** | Lost |
| Block break | **0.91–0.99** | Lost |
| Turtle Soup | **1.03–1.06** | Lost |

There are two different kinds of failure here:

- **No edge to begin with.** Holy Grail and the block break were below 1.00 before paying any costs. A cheaper broker can't fix that. H2 / L2 was around break-even at its best.
- **An edge too small to keep.** Turtle Soup was slightly positive before costs. Then the costs took more than it made.

## Why a PF of 1.06 isn't enough
This is simple arithmetic, not data from the test. Imagine a setup that wins half the time, risks 1R per trade and has a PF of 1.06 before costs. It makes about **0.03R per trade**.

Now add a 1-point cost per trade:

| Stop distance | Cost per trade | Left from the 0.03R edge |
|---|---|---|
| 5 points | 0.20R | −0.17R |
| 10 points | 0.10R | −0.07R |
| 20 points | 0.05R | −0.02R |
| 50 points | 0.02R | +0.01R |

In this example, the stop has to be more than 33 times the cost just to break even. Scalping does the opposite: it uses small stops, and it pays the cost many times a day.

## Did anything intraday hold up?
One idea did: the academic **"noise-area" momentum** method, on NAS100. In general terms, it estimates how far price normally moves from the open by that time of day, and only follows moves that go beyond it.

| Noise-area momentum, NAS100 (backtest) | Result |
|---|---|
| Trades | About 2 per day |
| Return | About +6% per year at 1x (no added leverage) |
| Both halves of the test period | Positive |

It is still research, not something we recommend trading. One market and one backtest are not enough, and +6% a year is far from what scalping videos promise. We also don't report its drawdown here, so this isn't a full risk picture.

## Caveats
- These are **our coded versions**. The authors teach context, discretion and trade management that a fixed rule can't copy. We tested the rules, not the authors or their own trading.
- Some of these ideas were not designed for 1-minute charts. Turtle Soup, for example, was originally described on daily charts. Our result says nothing about slower timeframes.
- We give ranges and an overall verdict. The PF after costs, the results per market, the trade counts and the drawdowns are not part of this write-up.
- Costs differ between brokers. Lower costs would help Turtle Soup most, but we haven't shown that they would make it profitable.

## The lesson for you
1. **Test before costs, then after.** If a setup loses before costs, drop it. If it only loses after costs, you know what the problem is.
2. **Write your cost in R.** Divide the spread plus commission by your stop distance. If that is 0.10R, your setup must earn more than 0.10R per trade before you make anything.
3. **More trades don't fix a negative average.** They only get you to the result faster.
4. **A famous name is a reason to test an idea, not a reason to skip the test.**

On a prop-firm challenge, this matters even more. Many small losing trades in one day can reach the daily loss limit without a single big mistake.

Related: [VWAP + EMA combos](../vwap-ema-combos/) and [inside-bar breakouts](../inside-bar-breakouts/) are two more popular ideas that did not pay in our tests.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
