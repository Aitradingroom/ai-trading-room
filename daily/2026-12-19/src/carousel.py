import sys; sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1350
OUT = sys.argv[1]
M = 80
def base(n, total=6):
    im = background(W, H, seed=n); d = ImageDraw.Draw(im); brand(d, W)
    f = font("SemiBold", 26); t = f"{n}/{total}"
    d.text((W - M - d.textlength(t, font=f), 62), t, font=f, fill=GREY)
    footer(d, W, H, y=H - 62); return im, d
def save(im, n): im.save(f"{OUT}/carousel_{n}.png")

# 1 hook
im, d = base(1)
chip(d, (M, 190), "RESEARCH · OUR MT5 BACKTESTS", font("Bold", 26))
d.text((M, 250), "0.87", font=font("Black", 300), fill=RED)
y = draw_rich(d, (M, 620), "The *profit factor* of a breakout setup everyone shares.", font("Black", 68), W - 2 * M)
draw_rich(d, (M, y + 30), "Below 1.0 = it loses money. Here is the number viral setups never show you →", font("Medium", 40), W - 2 * M, color=GREY)
d.text((M, 1150), "Backtests 2021–2026 · spread + commission included", font=font("SemiBold", 30), fill=GREY)
save(im, 1)

# 2 what is PF
im, d = base(2)
chip(d, (M, 170), "30-SECOND LESSON", font("Bold", 26))
y = draw_rich(d, (M, 250), "Profit factor = *money won ÷ money lost*", font("Bold", 68), W - 2 * M)
rows = [("1.5", "Wins $1.50 for every $1 lost", GREEN),
        ("1.0", "Break-even. A coin flip.", YEL),
        ("0.8", "Loses money over time", RED)]
yy = y + 50
for v, t, col in rows:
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 150), radius=24, fill=CARD)
    d.text((M + 20, yy + 35), v, font=font("Black", 76), fill=col)
    hh = text_h(d, t, font("SemiBold", 40), W - 2 * M - 240)
    draw_rich(d, (M + 220, yy + (150 - hh) / 2 + 4), t, font("SemiBold", 40), W - 2 * M - 240)
    yy += 172
draw_rich(d, (M, yy + 20), "Win rate alone hides this. Costs push profit factor *down* on every trade.", font("SemiBold", 36), W - 2 * M, color=GREY)
save(im, 2)

# 3 scoreboard
im, d = base(3)
chip(d, (M, 170), "VIRAL SETUPS · PROFIT FACTOR", font("Bold", 26))
draw_rich(d, (M, 240), "Our backtest *scoreboard*", font("Bold", 64), W - 2 * M)
SC = [("\"15-min range close\" claim", 1.03, 1.03),
      ("Sweep & reclaim / Quasimodo", 0.88, 1.00),
      ("Inside-bar breakouts", 0.87, 0.87),
      ("Fading big-volume candles", 0.50, 0.96)]
gx0, gx1, vmax = M, W - M, 1.3
fx = lambda v: gx0 + (gx1 - gx0) * v / vmax
y0 = 370
for i, (n, a, b) in enumerate(SC):
    y = y0 + i * 150
    d.text((M, y), n, font=font("SemiBold", 34), fill=WHITE)
    by = y + 50
    d.rounded_rectangle((gx0, by, gx1, by + 44), radius=12, fill=LINE)
    col = (200, 150, 20) if b >= 1.0 else RED
    if a != b:
        d.rounded_rectangle((gx0, by, fx(b), by + 44), radius=12, fill=col + (0,) if False else (90, 60, 20) if b >= 1 else (110, 40, 40))
        d.rounded_rectangle((gx0, by, fx(a), by + 44), radius=12, fill=col)
        lab = f"{a:.2f}–{b:.2f}"
    else:
        d.rounded_rectangle((gx0, by, fx(a), by + 44), radius=12, fill=col)
        lab = f"{a:.2f}"
    f = font("Black", 34)
    d.text((gx1 - d.textlength(lab, font=f), y), lab, font=f, fill=YEL if b >= 1 else RED)
x1 = fx(1.0)
d.line((x1, y0 + 40, x1, y0 + 4 * 150 - 50), fill=WHITE, width=4)
t = "1.0 = break-even"; d.text((x1 - d.textlength(t, font=font("Bold", 26)) / 2, y0 + 4 * 150 - 40), t, font=font("Bold", 26), fill=WHITE)
draw_rich(d, (M, 1070), "Even 1.03 is too thin: one bad year or slightly higher costs wipes it out.", font("SemiBold", 34), W - 2 * M, color=GREY)
save(im, 3)

# 4 more fails
im, d = base(4)
chip(d, (M, 170), "MORE VIRAL CLAIMS, TESTED", font("Bold", 26))
y = draw_rich(d, (M, 250), "Big claims. *Same result.*", font("Bold", 68), W - 2 * M)
items = [("VWAP + EMA combos", "None profitable in *both halves* of the test period."),
         ("Gold \"92% prop pass\" Parabolic SAR", "*Failed* in our MT5 backtest."),
         ("Famous 1- & 5-min scalping setups", "Profit factor about 1.0 before costs. *All lost* after costs.")]
yy = y + 40
for h_, t in items:
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 200), radius=24, fill=CARD)
    d.text((M + 20, yy + 28), h_, font=font("Bold", 38), fill=WHITE)
    draw_rich(d, (M + 20, yy + 88), t, font("Medium", 34), W - 2 * M - 40, color=GREY, hl=RED)
    yy += 222
draw_rich(d, (M, yy + 10), "Why two halves? An idea that only works in one period is usually *luck.*", font("SemiBold", 34), W - 2 * M, color=GREY)
save(im, 4)

# 5 what we keep
im, d = base(5)
chip(d, (M, 170), "WHAT GOES INTO OUR ROBOTS", font("Bold", 26))
y = draw_rich(d, (M, 250), "Only edges that *survive* testing.", font("Bold", 68), W - 2 * M)
d.text((M, y + 30), "30+", font=font("Black", 170), fill=WHITE)
d.text((M + 420, y + 70), "popular ideas tested", font=font("Bold", 44), fill=WHITE)
d.text((M + 420, y + 125), "in one day (11 Dec 2026)", font=font("Medium", 34), fill=GREY)
y2 = y + 250
d.text((M, y2), "1", font=font("Black", 170), fill=YEL)
d.text((M + 420, y2 + 40), "survived MT5 testing", font=font("Bold", 44), fill=WHITE)
d.text((M + 420, y2 + 95), "and was added to AITR V4", font=font("Medium", 34), fill=GREY)
y3 = y2 + 250
d.rounded_rectangle((M - 20, y3, W - M + 20, y3 + 150), radius=24, fill=CARD, outline=YEL, width=3)
d.text((M + 20, y3 + 22), "AITR V4 backtest 2021–2026", font=font("SemiBold", 30), fill=GREY)
d.text((M + 20, y3 + 62), "+$111,366", font=font("Black", 54), fill=GREEN)
d.text((M + 470, y3 + 62), "max DD 3.77%", font=font("Black", 54), fill=WHITE)
d.text((M, y3 + 175), "$25,000 start. Every robot still has losing weeks and drawdowns.", font=font("Regular", 28), fill=GREY)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 240), "Skip the viral coin flips. Rent a *tested* robot.", font("Black", 80), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 880), radius=40, fill=YEL)
f = font("Black", 64); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
draw_rich(d, (M, 930), "to rent it. AITR V1, V2, V3 and V4 available for MT5.", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
save(im, 6)
