# AI Trading Room

Open trading research built with AI. Every idea is coded, backtested on real broker data and published here with the honest result, **including the ones that failed.**

New research is posted one topic at a time. Each post has its own folder with a plain-language write-up and the result — plus the code for strategies that are not part of our robots or the MAP system.

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results. Past performance does not guarantee future results, and trading leveraged products can lose more than you deposit.

## Posts
| # | Topic | Type | Platform |
|---|---|---|---|
| 1 | [SMC Minimal v2: strict market structure, session lines and daily volume profile](indicators/smc-minimal-v2/) | Free indicator | TradingView |
| 2 | [The "Shadow" grid robot: why a smooth balance curve can hide a disaster](strategies/shadow-grid/) | Strategy research (failed) | MT5 |
| 3 | [Session VWAP: 3 popular rules tested on indices, forex and gold](strategies/vwap-intraday/) | Strategy research (failed) | MT5 |
| 4 | [IBS mean reversion on stock indices: a real edge, almost eaten by costs](strategies/ibs-mean-reversion/) | Strategy research (weak) | MT5 + TradingView |
| 5 | [G10 carry, momentum and value — and the swap trap in MT5 backtests](strategies/fx-g10-basket/) | Strategy research (failed) | MT5 |
| 6 | [Time-series momentum on retail CFDs: overnight swap eats the trend](strategies/trend-portfolio/) | Strategy research (failed) | MT5 |
| 7 | [Turtle-style pyramiding 2016–2026: adding to winners didn't save the trend](strategies/trend-pyramid/) | Strategy research (failed) | MT5 |
| 8 | [MAP Levels: a round-number price map](indicators/map-levels/) | Indicator (write-up only) | TradingView |
| 9 | [MAP Trend Rider: trend following on round-number levels, 2005–2026](strategies/map-trend-rider/) | Strategy research (failed) | MT5 + TradingView |
| 10 | [Turn-of-the-month + IBS on an index basket](strategies/index-system/) | Strategy research (weak) | MT5 |
| 11 | [New York opening range breakout on US500 + NAS100: our best result so far](strategies/orb-ny-indices/) | Strategy research (results only, robot) | MT5 |
| 12 | [5 strategies × 5 sessions: why the New York breakout broke on forex](strategies/session-lab-fx/) | Strategy research (results only, robot) | MT5 |
| 13 | [London opening range breakout: EURUSD, GBPUSD, DAX and the JPY crosses](strategies/london-orb/) | Strategy research (results only, robot) | MT5 |
| 14 | [One account, five markets: London + New York ORB together, risk 0.5–2%](strategies/portfolio-5/) | Strategy research (results only, robot) | MT5 |

## Coming next
- IVB: the viral claim vs MT5
- …and more from our research log

## Our robots (for rent)
MT5 Strategy Tester **backtests** on Alpari data, Jan 2021 – Dec 2026, $25,000 start (updated 10 Dec 2026). Prop figures are **simulations** of a 3% daily / 6% max loss / 10% target challenge, a new challenge started every month, no time limit.

| Robot | Backtest headline |
|---|---|
| **AI Trading Room Version 1 (AITR V1)** — prop-safe | Net +$81,400, max drawdown 4.7%; challenge simulation 96–99% eventually passed, median ≈39–40 trading days |
| **AI Trading Room Version 2 (AITR V2)** | About +$89,000, drawdown 8–10%; prop version with equity protection: 96% passed in simulation, median 48 trading days |
| **AI Trading Room Version 3 (AITR V3)** — prop flagship, running on our live demo | Net +$100,700, max drawdown 2.6%; challenge simulation 96% passed, median 31 trading days |
| **AI Trading Room Version 4 (AITR V4)** — growth, profits reinvested | +$568,177 on $25,000 compounded, profit factor 1.27, max drawdown 6.1% |

**Honest live note (AITR V3):** in its first live-demo weeks (26 Nov – 10 Dec 2026) it was **−7.5%**, during an older higher-risk setting and a long losing streak. A backtest of the same days on the same server matched the live trades.

Code, rules and settings of the robots are not public. Backtests and simulations are not live results; past performance does not guarantee future results.

**Want to rent the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

## About
AI Trading Room — research by Mohsen, coded and tested with Claude (Anthropic). Code is released under the MIT License (see `LICENSE`).
