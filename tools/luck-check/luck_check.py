#!/usr/bin/env python3
"""luck_check: could your backtest be luck?

Give it the list of your trade results (one number per trade, after costs) and
how many versions of the strategy you tried. No installs, plain Python 3.8+.

    python luck_check.py trades.csv --tries 50
    python luck_check.py trades.csv --column profit --tries 50 --cost 2

MIT License, AI Trading Room Lab, https://www.aitradingroomlab.com
"""
import argparse
import csv
import math
import random
import sys


def read_trades(path, column=None):
    """Read one number per trade from a CSV or text file."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        text = f.read()
    if not text.strip():
        raise ValueError("the file is empty")
    first = text.splitlines()[0]
    delim = max(",;\t", key=first.count)
    rows = [r for r in csv.reader(text.splitlines(), delimiter=delim) if any(c.strip() for c in r)]

    def num(s):
        return float(s.strip().replace(" ", "").replace("$", ""))

    header = None
    try:
        num(rows[0][0 if column is None else int(column) if column.isdigit() else -1])
        if column is not None and not column.isdigit():
            header = rows[0]
    except (ValueError, IndexError):
        header = rows[0]
    if column is None:
        if len(rows[-1]) > 1:
            raise ValueError("the file has several columns, choose one with --column (name or number, first = 0)")
        idx = 0
    elif column.isdigit():
        idx = int(column)
    else:
        names = [c.strip().lower() for c in header]
        if column.strip().lower() not in names:
            raise ValueError("no column '%s'; found: %s" % (column, ", ".join(names)))
        idx = names.index(column.strip().lower())
    body = rows[1:] if header else rows
    out = []
    for n, r in enumerate(body, 2 if header else 1):
        try:
            v = num(r[idx])
        except (ValueError, IndexError):
            raise ValueError("row %d has no readable number in that column" % n)
        if not math.isfinite(v):
            raise ValueError("row %d is not a finite number" % n)
        out.append(v)
    return out


def profit_factor(t):
    win = sum(x for x in t if x > 0)
    loss = -sum(x for x in t if x < 0)
    return win / loss if loss > 0 else float("inf")


def luck_p(trades, runs=5000, seed=1):
    """Chance that a strategy with NO edge, but the same size of wins and losses,
    makes at least this average. Trades are shifted to an average of zero and
    drawn again with replacement (bootstrap)."""
    n = len(trades)
    mean = sum(trades) / n
    zero = [x - mean for x in trades]
    rnd = random.Random(seed)
    hit = sum(sum(rnd.choices(zero, k=n)) / n >= mean for _ in range(runs))
    return (hit + 1) / (runs + 1)


def check(trades, tries=1, cost=0.0, runs=5000, seed=1):
    if len(trades) < 10:
        raise ValueError("at least 10 trades are needed, %d found" % len(trades))
    if tries < 1:
        raise ValueError("--tries must be 1 or more")
    t = [x - cost for x in trades]
    n = len(t)
    p = luck_p(t, runs, seed)
    best = max(1, round(n * 0.05))
    h = n // 2
    r = {
        "trades": n,
        "total": sum(t),
        "pf": profit_factor(t),
        "p_one": p,
        "p_all": 1 - (1 - p) ** tries,      # best of `tries` independent versions
        "first_half": sum(t[:h]),
        "second_half": sum(t[h:]),
        "best_n": best,
        "without_best": sum(sorted(t)[:-best]),
    }
    r["tests"] = [
        ("Enough trades (100 or more)", n >= 100),
        ("Luck explains it in under 5% of cases, all tries counted", r["p_all"] < 0.05),
        ("Money made in the first half AND the second half", r["first_half"] > 0 and r["second_half"] > 0),
        ("Still positive without the best 5% of trades", r["without_best"] > 0),
    ]
    return r


def report(r, tries):
    print("Trades %d   Total %.2f   Profit factor %.2f" % (r["trades"], r["total"], r["pf"]))
    print("Chance of a result like this with no edge:")
    print("  one try            %5.1f%%" % (100 * r["p_one"]))
    print("  best of %-4d tries %5.1f%%" % (tries, 100 * r["p_all"]))
    print("First half %.2f   Second half %.2f" % (r["first_half"], r["second_half"]))
    print("Without the best %d trade(s): %.2f\n" % (r["best_n"], r["without_best"]))
    for name, ok in r["tests"]:
        print("  [%s] %s" % ("pass" if ok else "FAIL", name))
    good = sum(ok for _, ok in r["tests"])
    print("\n%d of 4 passed. " % good + (
        "Not easily explained by luck. Next step: data the strategy has never seen."
        if good == 4 else "Treat this backtest as unproven."))


def main(argv=None):
    a = argparse.ArgumentParser(description="Could your backtest be luck?")
    a.add_argument("file", help="CSV or text file, one trade per row, oldest first")
    a.add_argument("--column", help="column name or number (first = 0)")
    a.add_argument("--tries", type=int, default=1, help="how many versions or settings you tried (be honest)")
    a.add_argument("--cost", type=float, default=0.0, help="extra cost to subtract from every trade")
    a.add_argument("--runs", type=int, default=5000)
    o = a.parse_args(argv)
    try:
        r = check(read_trades(o.file, o.column), o.tries, o.cost, o.runs)
    except (ValueError, OSError) as e:
        print("Error: %s" % e, file=sys.stderr)
        return 2
    report(r, o.tries)
    return 0


if __name__ == "__main__":
    sys.exit(main())
