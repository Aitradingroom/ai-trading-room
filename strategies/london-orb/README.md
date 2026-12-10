# London opening range breakout: EURUSD, GBPUSD, DAX and the JPY crosses

**Platform:** MetaTrader 5 (Expert Advisor)  
**Verdict:** ⚠️ A small but real edge on the major pairs, a better one on the DAX — and part of the AITR robots, so this post shares the story and the results, not the code

## The hook
In post #11 the **New York** opening range breakout worked on US indices. In post #12 the same idea **broke on forex** at New York time. So the obvious next question was: what if we trade forex at the session that actually belongs to it — **the London open**?

We rebuilt the breakout around London and tested it on EURUSD and GBPUSD, then carried the same settings, untouched, to the JPY crosses and two European indices. Five of six markets ended positive. One failed clearly.

## The idea
The opening range breakout (ORB) marks the high and low of the first part of a session and trades a decisive break of that range, betting that the opening push keeps going. The logic behind it is simple: a market tends to move most when its main trading centre opens. For EUR and GBP pairs — and for European stock indices — that centre is London.

## The rules
This strategy is part of our robots (AI Trading Room Version 1–4), so we don't publish its code, entry/exit rules or parameters — only the general idea and the backtest results.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), M5 chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Starting balance **$5,000**, **0.5% risk** per trade.
- GBPJPY, EURJPY, GER40 and UK100 used the **same settings without re-optimising**.

## What happened
**Full period, $5,000, 0.5% risk:**

| Symbol | Profit factor | Net | Max drawdown |
|---|---|---|---|
| EURUSD | 1.10 | +34.5% | 21.7% |
| GBPUSD | 1.08 | +33.3% | 13.0% |
| GBPJPY | 1.17 | +64% | 17.7% |
| EURJPY | 1.13 | +45% | 19.6% |
| GER40 (DAX) | 1.22 | +67.5% | 9.3% |
| UK100 (FTSE) | 0.88 | −27% | 33% ❌ fail |

## The lesson for you
- **The edge on the major pairs is small** — roughly **0.05R per trade**. Profit factors of 1.08–1.10 leave very little room for extra slippage or wider spreads in live trading.
- **Indices that open with the session behave best.** The DAX had the highest profit factor and the lowest drawdown of the group.
- **Not every London market works.** The FTSE used the same rules and lost 27% with a 33% drawdown. "Same session" is not enough on its own.
- **Robustness beats the best number.** Settings had to survive train *and* test on two pairs, with good neighbours — that's why we trust this more than a single optimised curve.
- **Backtests are not live results.** This is a test on broker demo data with modelled spread; real fills and changing markets can make results worse.

## Want to rent the robot?
The code and parameter files are not public — this strategy is part of our robots (AI Trading Room Version 1–4: AITR V1, V2, V3, V4 — see the [main page](../../#our-robots-for-rent)).

**Want to rent the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Nothing here is a signal service. Backtests are not live results, past performance does not predict future returns, and trading leveraged products can lose more than you deposit.
