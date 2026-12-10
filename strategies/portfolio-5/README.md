# One account, five markets: London + New York ORB together, risk 0.5–2%

**Platform:** MetaTrader 5 (Expert Advisor)  
**Verdict:** ✅ Every risk level was positive in every year of the backtest — but the drawdowns grow fast with risk, and the compounded end balances are not realistic. Part of the AITR robots, so this post shares the results, not the code.

## The hook
In post #11 the New York opening range breakout worked on **US500 and NAS100**. In post #13 the London version held up best on the **DAX and the JPY crosses**. Each one on its own is a small edge with long losing streaks.

So the next question was obvious: **what happens if you run them together, on one account?** Five markets, two sessions, about **4 trades a day**. And then the question every trader asks next: **how much should I risk per trade?** We ran the same portfolio at 0.5%, 1%, 1.5% and 2%.

## The idea
Diversification is the only "free lunch" most traders get. Markets that open at different times and react to different news should not all lose on the same day. If the London and New York edges are both real, combining them should smooth the ride — more trades, more small edges added together, fewer long flat periods.

The portfolio:
- **London session:** GER40 (DAX), GBPJPY, EURJPY
- **New York session:** US500, NAS100

The method and settings are the ones from posts #11 and #13. They are part of our paid robots, so we don't publish the code, rules or parameters here — only the results.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), M5 chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- All five markets on **one account**, **$5,000** start, risk **compounded on balance**.
- **6,121 trades** in total (≈4 per day).

## What happened
| Risk/trade | Max DD | Worst month | Months up | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 YTD |
|---|---|---|---|---|---|---|---|---|---|
| 0.5% | 25% | −12% | 73% | +55% | +145% | +59% | +202% | +46% | +93% |
| 1% | 33.5% | −17% | 70% | +118% | +429% | +128% | +622% | +87% | +99% |
| 1.5% | 47% | −25% | 69% | +184% | +907% | +205% | +574% | +76% | +40% |
| 2% | 58% | −36% | 70% | +236% | +1686% | +246% | +283% | +62% | +32% |

How to read it:
- **0.5% risk** had the smallest pain: a 25% max drawdown, a worst month of −12%, and 73% of months positive.
- **Going from 0.5% to 2% more than doubled the drawdown** (25% → 58%) and tripled the worst month (−12% → −36%).
- **More risk did not always mean more return.** From 2024 on, 1.5% and 2% risk made *less* than 1% risk — 2026 YTD was +99% at 1% but only +32% at 2%. Bigger losses take longer to dig out of.

### Read this before getting excited
- **The compounded end balances run into millions. That is not realistic.** In the later years the test hit the broker's **maximum lot size**, and real liquidity and slippage at that size would be much worse.
- **The symbols were chosen after seeing results** (selection bias). We picked the markets that had worked in posts #11 and #13, so this portfolio is partly "fitted" to the past.
- **The first-year numbers are the more honest ones**, before compounding blows the account up to unrealistic sizes.
- This is a **backtest** on broker demo data with modelled spread — not live trading.

## The lesson for you
- **Choose risk by the drawdown you can survive, not by the end balance.** At 2% risk this backtest had a 58% drawdown and a −36% month. Almost nobody sits through that in real life — and no prop firm allows it.
- **There is a "too much" point.** Past a certain risk level, extra risk added pain but not profit. Our test peaked around 1% in the recent years.
- **Diversifying across sessions helped** — 70%+ positive months with ~4 trades a day — but it does not remove losing months.
- **Compounded backtests lie by default.** Big curves need realistic limits (max lot, liquidity, slippage). We wrote more about this in our upcoming education post on the compounding trap.

## Want to rent the robot?
The code and settings are not public — this portfolio is part of our robots (AI Trading Room Version 1–4). See the [main page](../../#our-robots-for-rent) for their backtest headline numbers.

**Want to rent the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
