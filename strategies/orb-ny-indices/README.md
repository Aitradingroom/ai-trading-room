# New York opening range breakout on US500 + NAS100 (our best result so far)

**Platform:** MetaTrader 5 (Expert Advisor)  
**Verdict:** ✅ Our best result so far — and the core of the AITR robots, so this post shares the story and the results, not the code

## The hook
After a long run of honest failures — grids, VWAP rules, carry baskets, trend following eaten by swap — we finally found something that held up: a breakout of the **New York opening range** on two US stock indices, **US500 and NAS100**.

On $5,000 with 0.5% risk per trade, the backtest ended at **$64,224** between January 2021 and November 2026, and **every year was positive**.

## The idea
The opening range breakout (ORB) is one of the oldest intraday ideas: the first minutes after a market opens set a high and a low, and when price breaks out of that range with conviction, it often keeps going for the rest of the session.

Most versions of ORB that circulate online don't survive a real backtest (we tested several ourselves). What made the difference here was being very specific about **which event** we trade: the **New York cash open on US indices** — the moment when the biggest volume of the day arrives.

## The rules in general terms
We are not publishing the exact parameters, because this logic is part of our paid robots. In plain words:

- Mark the **opening range** of the first minutes after the New York cash open.
- Enter when a candle **closes beyond the range**, but only in the direction of the higher-timeframe trend.
- **Skip days** when the opening range is too small compared to the normal daily movement — those breakouts tend to be noise.
- Use a **small stop** just back inside the breakout edge and a **target several times larger** than the risk, so a few big winners pay for many small losses.
- Trade only in a **window after the open**, close everything before the end of the US session, and take **at most one trade per symbol per day**.
- **Reduce risk** in the months that were historically weaker in the test.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), M5 chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Starting balance $5,000, 0.5% risk per trade, both symbols traded together.
- **Walk-forward check:** all 36 parameter sets tested stayed profitable out of sample.

## What happened
**Base run ($5,000, 0.5% risk per trade):**
- End balance **$64,224**
- Profit factor **1.28**
- Max drawdown **21.3%**
- **69%** of months positive

**Year by year:**

| Year | Return |
|---|---|
| 2021 | +55% |
| 2022 | +62% |
| 2023 | +29% |
| 2024 | +108% |
| 2025 | +25% |
| 2026 (to 19 Nov) | +52% |

**More risk = more return, and much more pain:**
- 0.75% risk → about $185k, with a **30%** drawdown
- 1% risk → about $504k, with a **38%** drawdown

**Prop-firm style version** (0.075% risk on a $200k account): max drawdown **3.46%**, worst day **−0.60%**, about **7% per year**.

## The lesson for you
- **The edge is tied to one event.** It's the New York cash open on indices that makes this work. The same rules on other times and other markets did **not** work — we'll show that in the next post (the session lab).
- **Small stop, big target.** The win rate of a system like this is low; it lives on a few large winners. You need to be able to sit through losing streaks.
- **Compounding hides the risk.** The jump from $64k to $504k came only from raising risk — and drawdown rose from 21% to 38% with it. Choose risk by the drawdown you can survive, not by the end balance.
- **Backtests are not live results.** This is a test on broker demo data with modelled spread. Real fills, slippage and changing markets can make live results worse.

## Want the robot?
The code and parameter files are not public — this strategy is part of our paid robots (AITR Steady, AITR Prop Guardian, AITR ORB Growth).

**Want the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results, past performance does not predict future returns, and trading leveraged products can lose more than you deposit.
