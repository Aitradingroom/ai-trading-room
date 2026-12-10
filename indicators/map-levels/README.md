# MAP Levels: a round-number price map

**Platform:** TradingView  
**Type:** Indicator — a chart tool, not a strategy, so there is no backtest or result in this post

## The hook
Watch any chart long enough and you notice price hesitating at "obvious" numbers: 1.1000 on EURUSD, 2000 on gold, 20,000 on an index. Most traders draw those lines by hand, and every trader draws them a little differently.

MAP Levels draws them with one fixed rule, on every market and every timeframe. It is also the foundation for our next post, where we turned these levels into a trend-following system and tested it.

## The idea
MAP Levels is part of the **MAP Trading System**, Mohsen's own method. The general idea:

- Start from the **big round numbers** that traders all watch.
- Split the space between them into **finer levels**, so lower timeframes get more detail and higher timeframes stay clean.
- Colour the levels by importance, so the chart always reads "big level → small level", whatever the zoom.

Use it as a structure for where price is likely to react — a map, not a signal.

## Why there is no code here
MAP is our own method, so the indicator code and the exact level formula are not public. This post shares the story and the idea only.

## The lesson
Round numbers are a simple, objective way to put structure on a chart — but a line is not an edge. Whether these levels can actually be traded mechanically is a separate question, and that is exactly what the [next post](../../strategies/map-trend-rider/) tests.

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Trading leveraged products can lose more than you deposit.
