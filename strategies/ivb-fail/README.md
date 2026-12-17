# IVB: the viral "Initial Volatility Breakout" claim vs MT5

**Platform:** MetaTrader 5 (Expert Advisor)  
**Verdict:** ❌ Failed — no edge on US500, a weak edge on NAS100 with a drawdown nobody could sit through

## The hook
A reel went viral with a "smart" breakout system for the New York open: wait for the first 30 minutes, check that volatility is "just right", confirm the breakout with a volume surge, and ride it. Lots of filters, lots of confidence, a beautiful equity curve on screen.

Filters *sound* like quality control. So we rebuilt the system as shown in the video and ran it through almost six years of MT5 data on the two markets it was pitched for: **US500 and NAS100**.

## The idea and where it came from
The method is called **Initial Volatility Breakout (IVB)**. It is a version of the classic "initial balance" idea from index day trading: the range of the first part of the cash session often sets the tone for the day, and a strong break of that range can lead to a trend.

The video adds two filters on top:
- a **contraction filter** — only trade on days when the opening range is not unusually wide or unusually narrow compared with recent days, and
- a **volume filter** — the breakout candle must come with more volume than usual.

## The rules (as shown in the video)
- **Initial balance (IB):** high and low of **09:30–10:00 New York** time.
- **Contraction filter:** trade only if today's IB is between **0.3× and 1.1×** the average IB of the last **10 days**.
- **Volume filter:** the breakout candle's volume must be at least **1.2×** the recent average.
- **Entry:** a 5-minute candle closing above the IB high → buy; closing below the IB low → sell.
- **Stop loss:** 3.5 × ATR. **Target:** 5 × ATR.
- **Risk:** 2% per trade, maximum **2 trades per day**.

## How it was tested
- MetaTrader 5 Strategy Tester on broker demo data (Alpari-MT5-Demo feed), **M5** chart, "1 minute OHLC" modelling with the broker spread.
- Period: **1 January 2021 – 19 November 2026**.
- Start balance **$10,000**, rules exactly as in the video (no optimisation on our side).

## What happened
| Market | Trades | Win rate | Profit factor | Net result | Max drawdown |
|---|---|---|---|---|---|
| US500 | 1,294 | 42.9% | **1.00** | +$526 | **70.9%** |
| NAS100 | 991 | 44.9% | 1.08 | +$16,176 | 45.7% |

- **US500:** almost 1,300 trades to end up roughly where it started. A profit factor of 1.00 means **no edge at all** — and on the way it lost more than two thirds of the account at its worst point.
- **NAS100:** a small positive edge, but a **45.7% drawdown** to get there. At 2% risk per trade, that is far too deep for any real account, and it would fail any prop-firm challenge many times over.

For comparison: our own, simpler New York opening range breakout (post #11) did better on the same markets with about **a third of the drawdown**. More filters did not mean more quality.

## The lesson for you
- **Filters sound smart; numbers decide.** Every extra condition makes a system look more professional, but it also cuts the number of trades and makes it easier to fit a nice curve to the past.
- **Volume on CFDs is tick volume.** A "volume surge" on a retail CFD chart counts price updates, not real exchange volume, so a filter built on it is weaker than it looks.
- **Look at the drawdown first.** A strategy that is "profitable" with a 45–70% drawdown is not a strategy you can actually trade.
- **Test viral claims before you trade them.** A video shows one good stretch of chart. Six years of data shows the whole story.

## Files
Write-up only. The opening range family of strategies is close to how our robots work, so we don't publish code for it — this post shares the rules from the video and our results.

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
