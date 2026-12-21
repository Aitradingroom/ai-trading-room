import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
chip(d, (M, 190), "MEET AITR V1 · BACKTEST", font("Bold", 26))
d.text((M - 6, 280), "+$112,940", font=font("Black", 168), fill=YEL)
d.text((M, 480), "net profit · MT5 backtest 2021–2026", font=font("SemiBold", 36), fill=GREY)
y = draw_rich(d, (M, 620), "Our robot with the *highest* net profit.", font("Black", 76), W - 2 * M)
draw_rich(d, (M, y + 30), "The numbers, the prop simulation and the honest part. Swipe →", font("Medium", 40), W - 2 * M, color=GREY)
d.text((M, 1150), "$25,000 start · Alpari data · 1 Jan 2021 – 4 Dec 2026", font=font("SemiBold", 30), fill=GREY)
save(im, 1)

# 2 numbers
im, d = base(2)
chip(d, (M, 170), "THE NUMBERS", font("Bold", 26))
draw_rich(d, (M, 250), "6 years of *backtest* in 4 numbers", font("Bold", 66), W - 2 * M)
cells = [("Net profit", "+$112,940", GREEN), ("Max drawdown", "6.91%", WHITE),
         ("Prop sim passed", "100%", YEL), ("Median to pass", "35 days", WHITE)]
for i, (lab, v, col) in enumerate(cells):
    x = M - 20 + (i % 2) * 470; y = 450 + (i // 2) * 270
    d.rounded_rectangle((x, y, x + 450, y + 245), radius=28, fill=CARD, outline=LINE, width=2)
    d.text((x + 34, y + 40), lab, font=font("SemiBold", 30), fill=GREY)
    f = font("Black", 68 if len(v) < 8 else 58)
    d.text((x + 34, y + 100), v, font=f, fill=col)
yy = 1010
for it in ["Stop loss on every trade. No martingale, no grid.", "Continuous run with the FundedNext rule layer."]:
    d.ellipse((M, yy + 12, M + 16, yy + 28), fill=YEL)
    d.text((M + 36, yy), it, font=font("SemiBold", 32), fill=WHITE); yy += 56
save(im, 2)

# 3 prop sim
im, d = base(3)
chip(d, (M, 170), "PROP CHALLENGE SIMULATION", font("Bold", 26))
y = draw_rich(d, (M, 250), "*69* challenge starts. *0* failures.", font("Black", 74), W - 2 * M)
d.text((M, y + 10), "A new simulated challenge every month, 2021–2026.", font=font("Medium", 32), fill=GREY)
# grid of 69 dots
gx, gy = M, y + 90; r = 28; gap = 12
for i in range(69):
    cx = gx + (i % 13) * (2 * r + gap) + r + 2; cy = gy + (i // 13) * (2 * r + gap) + r
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN)
yy = gy + 6 * (2 * r + gap) + 20
rules = [("3%", "daily loss limit"), ("6%", "max loss limit"), ("10%", "profit target")]
for i, (v, lab) in enumerate(rules):
    x = M - 20 + i * 314
    d.rounded_rectangle((x, yy, x + 294, yy + 150), radius=24, fill=CARD)
    d.text((x + 28, yy + 22), v, font=font("Black", 56), fill=YEL)
    d.text((x + 28, yy + 96), lab, font=font("SemiBold", 26), fill=GREY)
draw_rich(d, (M, yy + 180), "All 69 eventually passed · median *35 trading days* · no time limit in the simulation", font("SemiBold", 32), W - 2 * M, color=WHITE)
save(im, 3)

# 4 V1 vs others (honest)
im, d = base(4)
chip(d, (M, 170), "V1 NEXT TO ITS SIBLINGS", font("Bold", 26))
y = draw_rich(d, (M, 250), "Most profit. Also the *deepest* drawdown.", font("Black", 70), W - 2 * M)
rows = [("AITR V1", 112940, 6.91), ("AITR V2", 76785, 4.60), ("AITR V3", 102090, 4.20), ("AITR V4", 111366, 3.77)]
d.text((M, y + 30), "Net profit (backtest)", font=font("SemiBold", 30), fill=GREY)
yy = y + 80; bw = W - 2 * M - 360
for n, p, dd in rows:
    hl = n == "AITR V1"
    d.text((M, yy + 6), n, font=font("Bold", 32), fill=WHITE if hl else GREY)
    d.rounded_rectangle((M + 170, yy, M + 170 + bw * p / 112940, yy + 46), radius=12, fill=GREEN if hl else (40, 110, 76))
    t = f"+${p:,}"; d.text((M + 190 + bw * p / 112940, yy + 6), t, font=font("Bold", 30), fill=WHITE if hl else GREY)
    yy += 66
d.text((M, yy + 30), "Max drawdown (backtest)", font=font("SemiBold", 30), fill=GREY)
yy += 80
for n, p, dd in rows:
    hl = n == "AITR V1"
    d.text((M, yy + 6), n, font=font("Bold", 32), fill=WHITE if hl else GREY)
    d.rounded_rectangle((M + 170, yy, M + 170 + bw * dd / 7.0, yy + 46), radius=12, fill=RED if hl else (110, 44, 44))
    t = f"{dd:.2f}%"; d.text((M + 190 + bw * dd / 7.0, yy + 6), t, font=font("Bold", 30), fill=WHITE if hl else GREY)
    yy += 66
save(im, 4)

# 5 protection + honest
im, d = base(5)
chip(d, (M, 170), "PROTECTION + HONEST PART", font("Bold", 26))
y = draw_rich(d, (M, 250), "Tested on data it had *never seen*", font("Black", 70), W - 2 * M)
d.rounded_rectangle((M - 20, y + 30, W - M + 20, y + 250), radius=28, fill=CARD, outline=YEL, width=3)
d.text((M + 20, y + 60), "+9.6%", font=font("Black", 96), fill=GREEN)
d.text((M + 20, y + 180), "AITR V1 out-of-sample, Jul–Dec 2020 (before the test period)", font=font("SemiBold", 27), fill=GREY)
items = ["Not every robot did well there: AITR V2 lost *−$1,204* in the same check.",
         "Position size shrinks automatically near the prop 6% loss floor.",
         "276 simulated challenges (4 robots): deepest point *−5.3%.*",
         "V1 has losing weeks and drawdowns. Every robot does."]
yy = y + 300
for it in items:
    d.ellipse((M, yy + 14, M + 18, yy + 32), fill=YEL)
    yy = draw_rich(d, (M + 40, yy), it, font("SemiBold", 35), W - 2 * M - 40) + 22
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 240), "Want AITR V1 on *your* MT5 account?", font("Black", 84), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 880), radius=40, fill=YEL)
f = font("Black", 64); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
draw_rich(d, (M, 930), "to rent it. AITR V2, V3 and V4 are available too.", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
save(im, 6)
