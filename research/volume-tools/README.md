# Volume tools on CFD tick volume: four famous rules, zero winners

> **Backtest research, 2021–2026, trading costs included.** Research and education only, not financial advice.

## The hook
Volume Profile, the Point of Control, VWAP bands, cumulative delta… Social media is full of traders who say "price is just noise, **volume** shows you what the big players are doing." Most retail traders, though, trade forex, gold and indices through **CFD brokers** — and a CFD broker does not give you real exchange volume. It gives you **tick volume**: the number of price changes in a bar.

So we asked a simple question: **do the most famous volume rules still work when the only "volume" you have is CFD tick volume?**

## The four ideas we tested
We used the classic, textbook versions of each rule — the way they are usually taught online:

1. **Market Profile "80% rule".** If price opens outside yesterday's value area and then trades back inside it, the rule says it has a high chance of travelling all the way through to the other side of the value area.
2. **POC magnet.** The Point of Control (the price level with the most volume in the profile) is said to "pull" price back to it — so trade back toward the POC when price moves away.
3. **VWAP 2-sigma fade.** When price stretches to the outer (2 standard deviation) VWAP band, fade it and target a return toward VWAP.
4. **CVD-style divergence.** When price makes a new high or low but cumulative delta (built here from tick data, as a CFD trader would have to) does not confirm it, trade the reversal.

## How we tested it
- Period: **2021–2026**, on broker CFD data with **tick volume** as the volume source.
- **Trading costs included.**
- Results measured in **R** (1R = the amount risked on one trade) and **profit factor (PF)** — gross profit divided by gross loss. A PF below 1.0 means the rule lost money.

## What happened

| Rule | Result (backtest, after costs) |
|---|---|
| Market Profile 80% rule | **−229R** |
| POC magnet | **−1,045R** |
| VWAP 2-sigma fade | **PF 0.3–0.6** |
| CVD-style divergence | **PF 0.36–0.68** |

**None of the four worked.** Not one variant came close to break-even after costs. The POC magnet was the worst: over a thousand R lost. The VWAP band fade and the divergence rule kept only 30–68 cents of profit for every dollar they lost.

## Why we think it failed
- **Tick volume is not real volume.** It counts how often price moved, not how many contracts traded. A level that "had the most volume" on a CFD feed may simply be where price wiggled the most.
- **Real "delta" needs real order flow.** CVD needs to know whether each trade hit the bid or the ask. A CFD feed does not show that, so any delta you build from it is a guess.
- **Popular levels are crowded.** Even where the idea has some logic, rules that everyone can see on their chart tend to get traded away — and costs finish off what's left.

## Caveats (read these too)
- We tested the **textbook versions** on **CFD tick volume**. These tests say nothing about the same tools on real exchange futures volume or true order-flow data.
- It is one backtest over one period. A different market, session or rule variant could behave differently — but you would need to prove it, not assume it.

## The lesson for you
- **Know what your data actually is.** "Volume" on a CFD chart is tick activity. Tools designed for exchange volume may not mean what the video says they mean.
- **Test the famous rule before you trust it.** All four ideas sound convincing on a chart screenshot; all four lost money over six years once costs were included.
- **A rule that loses big is still useful research** — it saves you from learning the same lesson with real money.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
