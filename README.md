# AI Trading Room: honest backtests of famous trading strategies

[![621 good backtests from 2020 to 2026 were run on older prices back to 2005; 404 still made money](assets/backtests-that-survived.png)](research/do-good-backtests-survive/)

We code trading ideas, test them on real price data with costs, and publish the result here, **including the ones that failed.**

| Start here | What you get |
|---|---|
| 🎲 [**Luck Check**](tools/luck-check/) | Free Python tool: could your backtest be luck? No installs |
| 📈 [**SMC Minimal v2**](indicators/smc-minimal-v2/) | Free TradingView indicator with open Pine Script code |
| 🔬 [**Do good backtests survive?**](research/do-good-backtests-survive/) | 621 profitable backtests, sent back to 2005 |
| 🌱 [**The Greenhouse**](https://www.aitradingroomlab.com) | Our website: 540 strategies with grades, from 38,577 tests |

### Try the luck check in one minute
```bash
git clone https://github.com/Aitradingroom/ai-trading-room
cd ai-trading-room/tools/luck-check
python luck_check.py example_coin_flips.csv --tries 200
```
The example is pure coin flipping: the best of 200 random "strategies". It has a profit factor of 1.48 and looks great until you count the 200 tries.

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results. Past performance does not guarantee future results, and trading leveraged products can lose more than you deposit.

## All posts
Each post has its own folder with a plain-language write-up. Code is included where the strategy is not part of our own robots or the MAP system.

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
| 19 | [Volume tools on CFD tick volume: four famous rules, zero winners](research/volume-tools/) | Research (failed, write-up only) | MT5 |
| 20 | [The viral "15-minute range close" on US500: 1,464 trades later](research/range-close-us500/) | Research (failed, write-up only) | — |
| 21 | [VWAP + EMA combos: 108 variants, none profitable in both halves](research/vwap-ema-combos/) | Research (failed, write-up only) | — |
| 22 | [Fading the Asia-range sweep on forex: PF 0.74](research/asia-sweep-fx/) | Research (failed, write-up only) | — |
| 23 | [Inside-bar breakouts: the quiet candle that didn't pay (PF 0.87)](research/inside-bar-breakouts/) | Research (failed, write-up only) | — |
| 24 | ["Never use a stop loss": the same trades, with and without a stop](research/no-stop-loss/) | Risk research (write-up only) | — |
| 25 | [Martingale "10 bullets" on $100: 47 hits, 146 blow-ups](research/martingale-10-bullets/) | Risk research (failed, write-up only) | — |
| 26 | [The overnight-hold effect: PF 1.01, then swap took it](research/overnight-hold/) | Research (failed, write-up only) | — |
| 27 | [The turn-of-month effect: PF 1.38, but only $4,647 in six years](research/turn-of-month/) | Research (positive but small, write-up only) | — |
| 28 | [Four famous scalping setups on 1- and 5-minute charts: all lost after costs](research/scalping-setups/) | Research (failed, write-up only) | — |
| 29 | [Do good backtests survive? 621 of them, sent back to 2005](research/do-good-backtests-survive/) | Research (404 of 621 still profitable) | — |
| 30 | [Luck Check: could your backtest be luck?](tools/luck-check/) | Free tool | Python |
| 31 | [Gold Parabolic SAR and the "92% prop pass" claim: failed](research/gold-parabolic-sar/) | Research (failed, write-up only) | — |
| 32 | [Liquidity sweeps and Quasimodo: does the reclaim pay?](research/liquidity-sweeps/) | Research (failed, write-up only) | — |
| 33 | [Fading the high and low of big-volume candles: PF 0.5–0.96](research/big-volume-candle-fade/) | Research (failed, write-up only) | — |

## Coming next
- Z-score mean reversion: does a stretched price come back?
- Rising and falling three methods: does the classic candle pattern pay?
- …and more from our research log

## About
AI Trading Room Lab, our educational platform: https://www.aitradingroomlab.com

Found a mistake, or want an idea tested? [Open an issue](https://github.com/Aitradingroom/ai-trading-room/issues). If this saved you from a bad strategy, a ⭐ helps others find it.

AI Trading Room — research by Mohsen, coded and tested with Claude (Anthropic). Code is released under the MIT License (see `LICENSE`).
