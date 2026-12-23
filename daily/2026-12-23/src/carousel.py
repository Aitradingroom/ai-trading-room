import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np
W, H = 1080, 1350
OUT = sys.argv[1]
M = 80
T = 6
def base(n):
    im = background(W, H, seed=n); d = ImageDraw.Draw(im); brand(d, W)
    f = font("SemiBold", 26); t = f"{n}/{T}"
    d.text((W - M - d.textlength(t, font=f), 62), t, font=f, fill=GREY)
    footer(d, W, H, y=H - 62); return im, d
def save(im, n): im.save(f"{OUT}/carousel_{n}.png")
def bullet(d, y, text, size=35):
    d.ellipse((M, y + 14, M + 18, y + 32), fill=YEL)
    return draw_rich(d, (M + 40, y), text, font("SemiBold", size), W - 2 * M - 40) + 22

# 1 hook
im, d = base(1)
chip(d, (M, 190), "TRADING 101 · DRAWDOWN", font("Bold", 26))
d.text((M - 6, 270), "10% → 17%", font=font("Black", 150), fill=YEL)
d.text((M, 480), "max drawdown · same profit · backtest", font=font("SemiBold", 36), fill=GREY)
y = draw_rich(d, (M, 600), "The number that ends accounts is *not* profit.", font("Black", 76), W - 2 * M)
draw_rich(d, (M, y + 30), "Drawdown, explained simply. Swipe →", font("Medium", 40), W - 2 * M, color=GREY)
save(im, 1)

# 2 what is drawdown (illustrative curve)
im, d = base(2)
chip(d, (M, 170), "WHAT IS DRAWDOWN?", font("Bold", 26))
y = draw_rich(d, (M, 250), "The drop from your *highest* point to the lowest point after it", font("Bold", 58), W - 2 * M)
gb = (M + 10, y + 60, W - M - 10, y + 500)
r = np.random.default_rng(11)
c = np.concatenate([[0], np.cumsum(r.normal(0.35, 1.0, 90))])
c[40:62] = c[40] - np.linspace(0, 9, 22) + r.normal(0, .5, 22)
c[62:] = c[61] + np.cumsum(r.normal(0.45, 1.0, len(c) - 62))
lo, hi = c.min() - 2, c.max() + 2
P = [(gb[0] + (gb[2] - gb[0]) * i / (len(c) - 1), gb[3] - (v - lo) / (hi - lo) * (gb[3] - gb[1])) for i, v in enumerate(c)]
d.line((gb[0], gb[3], gb[2], gb[3]), fill=LINE, width=3)
pk = int(np.argmax(c[:45])); tr = pk + int(np.argmin(c[pk:70]))
d.rectangle((P[pk][0], P[pk][1], P[tr][0], P[tr][1]), fill=(60, 20, 22))
d.line(P, fill=GREEN, width=6, joint="curve")
d.line((P[pk][0], P[pk][1], gb[2], P[pk][1]), fill=GREY, width=2)
for (x, yy) in (P[pk], P[tr]): d.ellipse((x - 26, yy - 26, x + 26, yy + 26), outline=YEL, width=5)
chip(d, (P[pk][0] - 60, P[pk][1] - 80), "PEAK", font("Bold", 24))
chip(d, (P[tr][0] - 30, P[tr][1] + 40), "DRAWDOWN", font("Bold", 24), fg=WHITE, bg=RED)
d.text((M, gb[3] + 16), "Illustrative curve, not real results", font=font("Regular", 24), fill=GREY)
draw_rich(d, (M, gb[3] + 80), "It shows how much pain you must sit through to get the profit.", font("SemiBold", 36), W - 2 * M, color=WHITE)
save(im, 2)

# 3 recovery math
im, d = base(3)
chip(d, (M, 170), "WHY IT HURTS · SIMPLE MATH", font("Bold", 26))
y = draw_rich(d, (M, 250), "Losses need *bigger* gains to recover", font("Black", 68), W - 2 * M)
rows = [("−10%", "+11.1%"), ("−17%", "+20.5%"), ("−30%", "+42.9%"), ("−50%", "+100%")]
yy = y + 50
d.text((M + 20, yy), "If you lose", font=font("SemiBold", 28), fill=GREY)
f0 = font("SemiBold", 28); t = "you need to gain"; d.text((W - M - 20 - d.textlength(t, font=f0), yy), t, font=f0, fill=GREY)
yy += 56
for a, b in rows:
    d.rounded_rectangle((M - 10, yy, W - M + 10, yy + 104), radius=22, fill=CARD)
    d.text((M + 20, yy + 26), a, font=font("Black", 48), fill=RED)
    d.text((W / 2 - 30, yy + 30), "→", font=font("Bold", 42), fill=DIM)
    f = font("Black", 48); d.text((W - M - 20 - d.textlength(b, font=f), yy + 26), b, font=f, fill=GREEN)
    yy += 120
draw_rich(d, (M, yy + 10), "Math only, not a backtest: the deeper the hole, the harder the climb.", font("SemiBold", 33), W - 2 * M, color=WHITE)
save(im, 3)

# 4 viral claim test
im, d = base(4)
chip(d, (M, 170), "VIRAL CLAIM vs BACKTEST", font("Bold", 26))
y = draw_rich(d, (M, 250), "\"Never use a stop loss. Trades come back.\"", font("Black", 62), W - 2 * M)
d.text((M, y + 20), "Our backtest 2021–2026, costs included", font=font("SemiBold", 30), fill=GREY)
yy = y + 100
for lab, val, col, frac in [("With stop loss", "~10%", GREEN, 10 / 17), ("No stop loss", "~17%", RED, 1.0)]:
    d.text((M, yy), lab, font=font("Bold", 36), fill=WHITE)
    f = font("Black", 44); d.text((W - M - d.textlength(val, font=f), yy - 6), val, font=f, fill=col)
    d.rounded_rectangle((M, yy + 58, W - M, yy + 112), radius=16, fill=LINE)
    d.rounded_rectangle((M, yy + 58, M + (W - 2 * M) * frac, yy + 112), radius=16, fill=col)
    yy += 170
d.text((M, yy - 30), "max drawdown", font=font("SemiBold", 28), fill=GREY)
draw_rich(d, (M, yy + 30), "Result: *no more profit.* Just a deeper drawdown.", font("Black", 48), W - 2 * M)
save(im, 4)

# 5 how to read a test
im, d = base(5)
chip(d, (M, 170), "HOW TO READ ANY BACKTEST", font("Bold", 26))
y = draw_rich(d, (M, 250), "Profit is only *half* the story. Check:", font("Black", 66), W - 2 * M)
yy = y + 50
for it in ["*Max drawdown:* could you really sit through it?",
           "*Costs:* spread, commission and swap included?",
           "*Both halves* of the data: does it work in each?",
           "*Losing years:* are they shown, or hidden?",
           "*Random entries:* does it beat them?"]:
    yy = bullet(d, yy, it, 36)
draw_rich(d, (M, yy + 10), "A fair test shows you all five.", font("SemiBold", 33), W - 2 * M, color=GREY)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 250), "Same profit, less pain is the *real* goal.", font("Black", 84), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 860), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
d.rounded_rectangle((M, 900, W - M, 1040), radius=40, outline=YEL, width=4)
f = font("Bold", 46); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 943), t, font=f, fill=WHITE)
draw_rich(d, (M, 1090), "Education and research only. No signals.", font("SemiBold", 34), W - 2 * M, color=GREY, align="center")
save(im, 6)
