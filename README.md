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
| 4 | [IBS mean reversion on stock indices: a real edge, almost eaten by costs](strategies/ibs-mean-reversion/) | Strategy research (weak, write-up only) | MT5 + TradingView |
| 5 | [G10 carry, momentum and value — and the swap trap in MT5 backtests](strategies/fx-g10-basket/) | Strategy research (failed) | MT5 |
| 6 | [Time-series momentum on retail CFDs: overnight swap eats the trend](strategies/trend-portfolio/) | Strategy research (failed) | MT5 |
| 7 | [Turtle-style pyramiding 2016–2026: adding to winners didn't save the trend](strategies/trend-pyramid/) | Strategy research (failed) | MT5 |
| 8 | [MAP Levels: a round-number price map](indicators/map-levels/) | Indicator (write-up only) | TradingView |
| 9 | [MAP Trend Rider: trend following on round-number levels, 2005–2026](strategies/map-trend-rider/) | Strategy research (failed) | MT5 + TradingView |
| 10 | [Turn-of-the-month + IBS on an index basket](strategies/index-system/) | Strategy research (weak, write-up only) | MT5 |
| 11 | [New York opening range breakout on US500 + NAS100: our best result so far](strategies/orb-ny-indices/) | Strategy research (results only, robot) | MT5 |
| 12 | [5 strategies × 5 sessions: why the New York breakout broke on forex](strategies/session-lab-fx/) | Strategy research (results only, robot) | MT5 |
| 13 | [London opening range breakout: EURUSD, GBPUSD, DAX and the JPY crosses](strategies/london-orb/) | Strategy research (results only, robot) | MT5 |
| 14 | [One account, five markets: London + New York ORB together, risk 0.5–2%](strategies/portfolio-5/) | Strategy research (results only, robot) | MT5 |
| 15 | [IVB: the viral "Initial Volatility Breakout" claim vs MT5](strategies/ivb-fail/) | Strategy research (failed) | MT5 |
| 16 | [Forex squeeze breakout: a classic idea, rejected](strategies/range-breakout-fx/) | Strategy research (rejected, write-up only) | MT5 + TradingView |
| 17 | [Can a filter cut drawdown? Five popular tricks tested on a 5-market portfolio](strategies/drawdown-control/) | Risk research (write-up only) | MT5 |
| 18 | [Why "$5k → $3.5M" backtests lie: the compounding trap](docs/compounding-trap/) | Education (write-up only) | — |

## Coming next
- NY ORB Signal: a free TradingView indicator
- …and more from our research log

## Our robots (for rent)
Final MT5 Strategy Tester **backtests** on Alpari data, 1 Jan 2021 – 4 Dec 2026, $25,000 start, continuous runs with the FundedNext rule layer (updated 11 Dec 2026). Prop figures are **simulations** of a 3% daily / 6% max loss / 10% target challenge, a new challenge started every month (69 starts per robot), no time limit. Every trade has a stop loss; no martingale, no grid.

| Robot | Net profit (backtest) | Max drawdown | Challenge simulation | Median days to pass |
|---|---|---|---|---|
| **AI Trading Room Version 1 (AITR V1)** | +$112,940 | 6.91% | 100% eventually passed (0 failures) | 35 trading days |
| **AI Trading Room Version 2 (AITR V2)** — most independent of the four | +$76,785 | 4.60% | 99% passed (0 failures) | 44 trading days |
| **AI Trading Room Version 3 (AITR V3)** | +$102,090 | 4.20% (2.81% with the funded weekend/news layer) | 100% passed | 37 trading days |
| **AI Trading Room Version 4 (AITR V4)** — fastest and calmest, on our live demo since 11 Dec 2026 | +$111,366 | 3.77% | 100% passed (0 failures) | 31 trading days |

- **Protection:** position size shrinks automatically as an account gets close to the 6% loss floor. In 276 simulated challenges (69 starts × 4 robots) no robot got closer than −5.3%.
- **Honest live note (AITR V3):** V3 ran first on our live demo. In its first weeks (26 Nov – 10 Dec 2026) an older higher-risk setting was **−7.5%** during a long losing streak; a backtest of the same days on the same server matched the live trades.
- **Out-of-sample check (Jul – Dec 2020):** V1 +9.6%, V3 +8.3%, V2 −$1,204. Every robot has losing weeks and drawdowns.

Code, rules and settings of the robots are not public. Backtests and simulations are not live results; past performance does not guarantee future results.

**Want to rent the robot? Message us on Instagram @aitradingroom or join our Telegram channel.**

## About
AI Trading Room — research by Mohsen, coded and tested with Claude (Anthropic). Code is released under the MIT License (see `LICENSE`).
