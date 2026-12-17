# IBS mean reversion on stock indices: a real edge, almost eaten by costs

**Platform:** MetaTrader 5 + TradingView (write-up only)  
**Verdict:** ⚠️ Weak — the edge is real but small after costs, and the basket version needed a hard cap to survive

## The hook
"Buy the index after an ugly close, sell it when it bounces." It is one of the oldest short-term ideas in index trading, and on a chart it looks almost too easy.

We coded it twice: once on a single index, and once as a basket that trades many indices at the same time. The single-index version showed a small, real edge. The basket version looked like a way to multiply that edge — until it produced a **−40% month**.

This post is about both: a small edge that survives, and a diversification idea that did not diversify anything.

## The idea and where it came from
**IBS (Internal Bar Strength)** measures where the day closed inside its own range:

`IBS = (close − low) / (high − low)`

- IBS near **0** → the day closed at its low (sellers in control into the close).
- IBS near **1** → the day closed at its high.

The popular observation is that stock indices tend to bounce after a close near the low, especially when the market has already pulled back. We combined the IBS filter with a simple pullback band, which is a common way this rule is shared in short-term index-trading research.

## The rules (general idea only)
Everything is on the **daily** bar, long only.
- **Entry:** the last day closed near its **low** (low IBS) while the index was in a **pullback** from its recent highs.
- **Exit:** when the bounce comes. No stop loss in the research version — the trade waits for the bounce (one more reason the worst month was so bad).
- **Basket version:** many indices at once, each position a fixed share of equity, later with a cap on total exposure.

> **Why there is no code or exact parameters here:** an IBS component is related to the AI Trading Room robots (AITR V1–V4), so we removed the code and settings from this post (December 2026). The research story and results stay.

## How we tested it
- MetaTrader 5 Strategy Tester on CFD stock indices from a retail broker, so spread and overnight financing are included in the result.
- **Single index:** one index at a time.
- **Basket:** a list of major indices (US500, US30, NAS100, GER40, UK100, JP225, FRA40, EU50, AUS200, HK50, ESP35 and similar), with a monthly report — share of positive months, average, worst and best month — plus yearly returns and per-symbol results.

## What happened
**Single index:** the edge is **real but small**. The rule does tend to catch bounces, but on CFD indices a good part of it goes to the spread and the overnight financing you pay while you wait for the exit.

**Basket, first version:** the idea was "more indices = more trades = smoother returns". Instead, the worst month was **about −40%**. The reason is simple: stock indices around the world fall **together**. On a bad day, almost every index in the basket gives a buy signal at the same time, so the robot ends up fully loaded on one bet — "global stocks will bounce" — exactly when that bet is most dangerous.

**Basket, with the exposure cap:** capping total exposure stopped the blow-up. But it also removed **most of the return**. The cap mostly blocked the very trades that made the money.

We describe the rest qualitatively on purpose: the exact numbers depend heavily on the broker's spread and financing, and the conclusion does not change.

## The lesson for you
- **A real edge is not the same as a tradable edge.** Small edges get eaten by spread and financing, especially on CFDs you hold overnight.
- **Many markets is not the same as diversification.** If all your markets drop on the same day, a basket is just one big position split into pieces.
- **Look at the worst month, not the average.** A −40% month is something you will not sit through in real life, whatever the long-term curve says.
- **Risk limits cost return.** A cap that fixes the blow-up often removes the profit too. If a strategy only makes money when its risk is uncapped, it is not a good strategy.

## Files
Write-up only. The code was removed in December 2026 to protect our robots.

> **Disclaimer:** Research and education only, not financial advice. Nothing here is a signal service. Backtests are not live results, past performance does not predict future returns, and trading leveraged products can lose more than you deposit.
