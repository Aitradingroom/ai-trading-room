# 5 strategies × 5 sessions: why the New York breakout broke on forex

**Platform:** MetaTrader 5 (Expert Advisor, research lab)  
**Verdict:** ❌ Mostly failed — and the one survivor is part of our robots, so this post shares the story and the results, not the code

## The hook
In the last post, the New York opening range breakout on US500 and NAS100 gave us our best result so far. The obvious next question: **does the same idea work on forex?**

So we built a "session lab" and tested **5 strategies across 5 trading sessions** on EURUSD and GBPUSD. The New York breakout on forex looked fantastic from 2021 to 2024 — **+97.5R on EURUSD** — and then lost **−36.6R** in 2025–2026. On GBPUSD it went from +3.7R to **−54.0R**.

## The idea
Most intraday "session" strategies you see online fall into a handful of families. Instead of testing one at a time, we tested them side by side, on the same data, with the same risk:

1. **Opening range breakout** — trade the break of the first minutes of a session.
2. **Opening range fade** — bet that the break fails and price returns into the range.
3. **Pre-session range breakout** — trade the break of the quiet hours before the session opens.
4. **Pre-session range fade** — bet against that break.
5. **First-period momentum** — follow the direction of the first part of the session.

Each one was run on five sessions (broker server time):
- London 10:00–18:00
- New York 15:00–23:00
- New York cash open 16:30–23:00
- London/New York overlap 15:00–19:00
- London morning 10:00–15:00

## The rules in general terms
Because the breakout family here overlaps with the logic of our paid robots, we are not publishing the code or exact parameters. In plain words, every combination followed the same frame:

- A fixed **0.5% risk** per trade and a target that is a **multiple of the risk**.
- **At most one trade per day**, and **flat at the end of the session** — nothing held overnight.
- Results measured in **R** (multiples of the amount risked), so markets and periods can be compared fairly.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), M5 chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Split into a **training period (2021–2024)** and an **unseen test period (2025–2026)**. A real edge should be positive in both.

## What happened
**Total R, train 2021–2024 / test 2025–2026:**

| Combination | EURUSD | GBPUSD |
|---|---|---|
| London opening range breakout | −1.5 / +15.2 | +15.3 / +26.5 |
| New York opening range breakout | +97.5 / **−36.6** | +3.7 / **−54.0** |

- **New York breakout on forex:** great in-sample, broken out of sample.
- **London breakout on GBPUSD** was the only combination positive in both periods on that pair.
- **Fades and pre-session-range trades** were negative almost everywhere.
- **Gold results were thrown out:** our R calculation had a bug for XAUUSD, so we don't report them.

## The lesson for you
- **A result that only works in one period is not an edge.** +97.5R in training means nothing if it turns into −36.6R on data the strategy has never seen. Always keep a test period you don't touch while building.
- **The session matters as much as the strategy.** On US indices, the New York open was the event. On forex, the **London open** mattered, not New York.
- **Popular "fade the breakout" ideas didn't hold up** in our test on these pairs.
- **Report your bugs.** We found an error in our gold calculation, so those numbers are not in this post.
- **Backtests are not live results.** Demo-feed data with modelled spread; real fills and slippage can be worse.

Next up: we take the London open seriously — London ORB on EURUSD, GBPUSD, DAX and the JPY crosses.

## Want the robot?
The code is not public — the breakout logic tested here is part of our paid robots (AITR Steady, AITR Prop Guardian, AITR ORB Growth).

**Want the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results, past performance does not predict future returns, and trading leveraged products can lose more than you deposit.
