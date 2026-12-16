import sys; sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1350
OUT = sys.argv[1]
M = 80

def base(n, total=6):
    im = background(W, H, seed=n)
    d = ImageDraw.Draw(im)
    brand(d, W)
    f = font("SemiBold", 26)
    t = f"{n}/{total}"
    d.text((W - M - d.textlength(t, font=f), 62), t, font=f, fill=GREY)
    footer(d, W, H, y=H - 62)
    return im, d

def save(im, n):
    im.save(f"{OUT}/carousel_{n}.png")

# 1 hook
im, d = base(1)
chip(d, (M, 200), "AITR V4 · UPGRADED 11 DEC 2026", font("Bold", 26))
d.text((M, 300), "3.77%", font=font("Black", 250), fill=YEL)
y = draw_rich(d, (M, 590), "max drawdown in 6 years of *backtests*", font("Bold", 64), W - 2 * M)
y = draw_rich(d, (M, y + 30), "Our fastest robot got calmer. And more profitable.", font("Medium", 40), W - 2 * M, color=GREY)
# mini bars before/after
by = 1000
d.text((M, by), "Max drawdown (backtest)", font=font("SemiBold", 30), fill=GREY)
for i, (lab, v, col) in enumerate([("Before", 4.04, DIM), ("After", 3.77, YEL)]):
    yy = by + 60 + i * 80
    d.text((M, yy + 8), lab, font=font("Bold", 32), fill=WHITE)
    L = (W - 2 * M - 330) * v / 4.04
    d.rounded_rectangle((M + 160, yy, M + 160 + L, yy + 52), radius=10, fill=col)
    d.text((M + 175 + L, yy + 6), f"{v:.2f}%", font=font("Bold", 36), fill=WHITE)
save(im, 1)

# 2 before/after table
im, d = base(2)
draw_rich(d, (M, 170), "One upgrade. *Three numbers* moved.", font("Bold", 70), W - 2 * M)
rows = [("Net profit", "+$108,912", "+$111,366", True), ("Max drawdown", "4.04%", "3.77%", True), ("Median days to pass*", "33", "31", True)]
ty = 470
d.text((M + 430, ty), "Before", font=font("SemiBold", 30), fill=GREY)
d.text((M + 650, ty), "After", font=font("SemiBold", 30), fill=YEL)
for i, (a, b, c, good) in enumerate(rows):
    yy = ty + 70 + i * 150
    d.rounded_rectangle((M - 20, yy - 20, W - M + 20, yy + 110), radius=22, fill=CARD)
    d.text((M + 10, yy + 22), a, font=font("SemiBold", 34), fill=WHITE)
    d.text((M + 430, yy + 18), b, font=font("Bold", 40), fill=GREY)
    d.text((M + 650, yy + 14), c, font=font("Black", 46), fill=GREEN)
y = ty + 70 + 3 * 150 + 10
draw_rich(d, (M, y), "MT5 Strategy Tester backtest, Alpari data, 1 Jan 2021 – 4 Dec 2026, $25,000 start. Days = prop-challenge simulation: 3% daily / 6% max loss / 10% target, trading days.", font("Regular", 28), W - 2 * M, color=GREY)
save(im, 2)

# 3 research
im, d = base(3)
draw_rich(d, (M, 170), "Where the upgrade came from", font("Bold", 66), W - 2 * M)
big = [("30+", "popular trading ideas tested in ONE day (11 Dec 2026)", WHITE), ("1", "survived MT5 testing after costs", YEL)]
yy = 400
for n_, txt, col in big:
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 230), radius=26, fill=CARD)
    d.text((M + 20, yy + 30), n_, font=font("Black", 150), fill=col)
    nw = d.textlength(n_, font=font("Black", 150))
    draw_rich(d, (M + 60 + nw, yy + 60), txt, font("Bold", 42), W - 2 * M - nw - 80)
    yy += 270
draw_rich(d, (M, yy + 20), "Volume-profile and VWAP ideas, z-score reversion, candle patterns, adaptive weighting, 1-minute momentum... *all rejected* but one.", font("Medium", 36), W - 2 * M, color=GREY)
save(im, 3)

# 4 prop sim + protection
im, d = base(4)
draw_rich(d, (M, 170), "Prop-challenge *simulation*", font("Bold", 66), W - 2 * M)
d.text((M, 300), "69 challenge starts (a new one every month, 2021–2026)", font=font("Medium", 32), fill=GREY)
stats = [("100%", "eventually passed"), ("0", "failures"), ("31", "median trading days")]
cw = (W - 2 * M - 40) / 3
for i, (v, l) in enumerate(stats):
    x = M + i * (cw + 20)
    d.rounded_rectangle((x, 380, x + cw, 620), radius=24, fill=CARD)
    fv = font("Black", 84)
    d.text((x + (cw - d.textlength(v, font=fv)) / 2, 420), v, font=fv, fill=YEL if i == 0 else WHITE)
    draw_rich(d, (x + 15, 540), l, font("SemiBold", 28), cw - 30, color=GREY, align="center")
draw_rich(d, (M, 690), "Built-in *protection*", font("Bold", 52), W - 2 * M)
draw_rich(d, (M, 770), "Position size shrinks automatically as an account gets close to the prop firm's 6% loss limit.", font("Medium", 36), W - 2 * M, color=GREY)
# gauge
gy = 960
d.text((M, gy - 60), "Deepest point in 276 simulated challenges (4 robots)", font=font("SemiBold", 28), fill=WHITE)
x0, x1 = M, W - M
d.rounded_rectangle((x0, gy + 60, x1, gy + 110), radius=12, fill=LINE)
xs = x0 + (x1 - x0) * 5.3 / 6
d.rounded_rectangle((x0, gy + 60, xs, gy + 110), radius=12, fill=(200, 150, 20))
d.line((x1 - 3, gy + 45, x1 - 3, gy + 125), fill=RED, width=6)
d.text((xs - 60, gy + 130), "-5.3%", font=font("Black", 40), fill=YEL)
d.text((x1 - 140, gy - 5), "-6% limit", font=font("Bold", 30), fill=RED)
save(im, 4)

# 5 honesty
im, d = base(5)
draw_rich(d, (M, 170), "The *honest* part", font("Bold", 70), W - 2 * M)
pts = [
    "These are backtests and simulations, not live results.",
    "Every robot has losing weeks and drawdowns.",
    "The new V4 runs on our live demo since 11 Dec 2026. Too early to judge.",
    "Stop loss on every trade. No martingale. No grid.",
    "No profit promises. Markets change.",
]
y = 330
for p in pts:
    d.ellipse((M, y + 16, M + 18, y + 34), fill=YEL)
    y = draw_rich(d, (M + 45, y), p, font("SemiBold", 42), W - 2 * M - 45) + 38
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 260), "Want AITR V4 on *your* MT5 account?", font("Black", 86), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 880), radius=40, fill=YEL)
f = font("Black", 64); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
draw_rich(d, (M, 930), "to rent it. V1, V2, V3 and V4 available.", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
save(im, 6)
