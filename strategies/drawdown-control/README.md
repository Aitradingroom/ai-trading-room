# Can a filter cut drawdown? Five popular tricks tested on a 5-market portfolio

**Platform:** MetaTrader 5 (Strategy Tester)  
**Verdict:** ⚠️ Risk throttling helps a little — the most reliable drawdown control is simply a smaller risk per trade

## The hook
Every trader who has lived through a deep drawdown has heard the same advice: *"Cut your size when you're losing."* *"Stop trading after a bad day."* *"Only trade when your equity curve is above its average."* *"Don't stack correlated trades."*

These rules sound wise, and some prop-firm coaches sell them as the secret to passing challenges. So we did the boring thing: **we bolted five of them onto our 5-market portfolio and measured what they really do to profit and drawdown over six years.**

## The idea
The portfolio is the London + New York opening-range account from [post #14](../portfolio-5/). Its weak spot was drawdown: at a fixed 1% risk per trade the backtest's worst peak-to-valley fall was **36.7%** — far too deep for a prop-firm account or for most people's nerves.

The question: can a "drawdown filter" remove the pain without removing the profit?

## The five tricks (in plain words)
These are generic, widely shared money-management ideas, not the entry logic of any strategy:
1. **Drawdown throttle (10%)** — trade half size while the account is more than 10% below its peak.
2. **Two-step throttle (15% / 25%)** — half size below −15%, quarter size below −25%.
3. **Equity-curve filter** — trade half size while the balance is below the average of the last 20 trades.
4. **Correlation cap** — skip a second same-direction trade on the JPY crosses.
5. **Day-loss stop** — stop trading for the day after losing 2R.

We also tried combinations of them.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), M5 chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Fixed sizing at **1% risk per trade** (so each trick is compared on equal terms), plus a check with compounding.

## What happened
**Fixed sizing, 1% risk (backtest, profit / max drawdown):**

| Variant | Net profit | Max drawdown |
|---|---|---|
| Base (no filter) | $42.5k | 36.7% |
| **Two-step throttle 15% / 25%** | **$41.2k** | **25.5%** |
| Throttle at 10% | $38.8k | 25.8% |
| Day-loss stop 2R | $37.7k | 29.6% |
| Equity-curve filter | $31.1k | 30.0% |
| JPY correlation cap | $37.2k | 35.6% |

- **The best trick was the two-step throttle:** about 3% less profit for 11 points less drawdown. That is a genuinely good trade-off.
- **The equity-curve filter was the worst deal:** it cut profit by about a quarter and still left a 30% drawdown. It shrinks your size exactly when the strategy is about to recover.
- **The day-loss stop and the correlation cap** helped less than people think — the deep drawdowns came from long streaks of ordinary losing days, not from one disaster day or one pair.

**With compounding at 1%,** the 15/25 throttle only lowered the drawdown from **33.5% to 30.0%**, and cut growth a lot — the result looked very similar to simply trading **0.5% risk** from the start.

## The lesson for you
- **No filter turns a 37% drawdown into a 5% one.** The best one here still left a 25% drawdown.
- **Risk per trade is the real dial.** Halving your risk halves your drawdown roughly as much as any clever rule — and it's simpler, so there's less to overfit.
- **Beware the equity-curve filter.** It looks smart on a chart but tends to buy back size after the rebound has already happened.
- **Test your risk rules like you test your entries.** A rule that "feels safe" can quietly cost you a quarter of your profit.

This is why our rental robots are built around a small base risk first, with protection on top. Their own protection layer (position size shrinks as an account approaches a prop firm's loss floor) is separate and stays private — see the results in the main README.

## Files
Write-up only. This test ran on a portfolio closely related to our robots, so the code and settings stay private; we share the general ideas and the results.

**Want to rent the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
