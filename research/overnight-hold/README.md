# The overnight-hold effect: PF 1.01, then swap took it (-$7,730)

> **Backtest research, 2021–2026.** Research and education only, not financial advice.

**Question:** Can a retail trader earn the famous "overnight" return by buying the close and selling the next open?  
**Verdict:** ❌ Not in our test. The trades came out at PF 1.01, almost exactly break-even, and overnight swap (**-$7,730**) erased what was left

## The hook
"The stock market makes its money while you sleep."

You may have seen the chart. One line buys at the close and sells at the next open. The other buys at the open and sells at the close. The overnight line climbs, and the daytime line goes almost nowhere.

It looks like free money: one simple trade a day, no indicator, no screen time. So we tested what is left of it on a retail account.

## The idea and where it came from
This is not just a social media claim. Academic researchers have studied the gap between overnight and daytime stock returns for years, for example **Cliff, Cooper & Gulen (2008)** and **Lou, Polk & Skouras (2019)**.

The usual explanations are that much company news arrives when the market is closed, and that people who hold overnight want to be paid for a risk they can't exit.

But a chart like that usually shows **price moves only**. It leaves out the cost of holding the position.

## The rules in plain words
- **Buy** near the end of the trading day.
- **Hold** through the night.
- **Sell** after the next open.
- Repeat.

## How we tested it
- **Period:** 2021–2026
- **Costs:** included, with overnight swap looked at separately
- **Main measure:** profit factor (PF), which is gross profit divided by gross loss. PF 1.00 is break-even.

## What happened

| Measure (backtest) | Result |
|---|---|
| Profit factor | **1.01** |
| Overnight swap | **-$7,730** |
| Verdict | Edge erased |

A PF of 1.01 means that for every $100 lost, the winners brought in $101. That one dollar is all there is to pay for the nights, and it was not enough.

## How thin is 1.01?
This is simple arithmetic, not extra test data. At PF 1.01, the profit is 1% of the gross loss. To cover a swap bill of $7,730, the losing trades alone would have to add up to about **$773,000**, with the winners at about $780,730.

That is the problem with a tiny edge: you need a huge amount of trading to pay a normal bill.

## Why this idea is so exposed to swap
A day trader closes before the broker's daily cut-off and pays no swap. A long-term holder pays swap, but pays the spread only once. The overnight trader gets the bad side of both: **a spread every day and financing every night.**

An example with a rate we made up to keep the numbers easy. Say financing costs 6% a year on a $10,000 position:

| Period | Financing cost |
|---|---|
| One night | about $1.64 |
| One year | about $600 |

You don't escape the weekend either. Brokers normally charge for it by adding extra nights on one day of the week.

Notice also that the cost is based on the **size of the position**, not on your deposit. With leverage, a small account can carry a large financing bill.

## Caveats
- This is our version of the idea. Other entry times, exit times and markets could give a different result.
- We report the profit factor and the swap figure only. The markets, trade count, account size, drawdown and yearly results are not part of this write-up, so -$7,730 can't be turned into a percentage of an account.
- Swap differs between brokers and changes over time. Backtests can also get it wrong: the MT5 tester applies today's swap rates to the whole history, as we explained in [post #5](../../strategies/fx-g10-basket/).
- Our result is about trading the effect on a retail account. It does not prove that the academic research is wrong.

## The lesson for you
1. **Ask what the chart leaves out.** When you see a curve with positions held overnight, ask if financing is included. If nobody can tell you, assume it isn't.
2. **Look up your swap before you hold.** In MT5, right-click the symbol and open *Specification*. Check the long swap, the short swap and the day with the extra nights.
3. **Split your results into price and swap.** If the price part is positive and the total is not, your problem is the holding cost, not the signal.
4. **Treat PF 1.01 as zero.** A slightly wider spread or a few worse fills can remove it, even without swap.

On a prop-firm challenge there is one more point: a position held overnight can open with a gap, past your stop. Check your firm's rules on overnight holding and daily loss first.

Related: [time-series momentum on retail CFDs](../../strategies/trend-portfolio/) is another good idea from the research papers that lost its profit to swap.

## Files
Write-up only.

---
More research from AI Trading Room Lab: https://aitradingroomlab.com

> **Disclaimer:** Research and education only, not financial advice. Past performance does not guarantee future results. Backtests are not live results, and trading leveraged products can lose more than you deposit.
