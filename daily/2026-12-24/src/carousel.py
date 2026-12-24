import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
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
chip(d, (M, 190), "VIRAL CLAIM vs BACKTEST", font("Bold", 26))
d.text((M - 6, 270), "0.88–1.00", font=font("Black", 150), fill=YEL)
d.text((M, 480), "profit factor · with ANY filter · backtest", font=font("SemiBold", 36), fill=GREY)
y = draw_rich(d, (M, 600), "The famous *sweep & reclaim* setup. We tried every filter.", font("Black", 72), W - 2 * M)
draw_rich(d, (M, y + 30), "Here is what the data said. Swipe →", font("Medium", 40), W - 2 * M, color=GREY)
save(im, 1)

# 2 the claim (illustrative)
im, d = base(2)
chip(d, (M, 170), "THE CLAIM", font("Bold", 26))
y = draw_rich(d, (M, 250), "Price grabs the stops above a high, then *snaps back.* Trade the reversal.", font("Bold", 54), W - 2 * M)
gb = (M + 10, y + 60, W - M - 10, y + 520)
r = random.Random(5); p = 100; cs = []
path = [0.6, 0.8, 0.5, 0.9, 0.7, -0.4, -0.5, -0.3, 0.2, 0.5, 0.6, 0.7, 0.4, 1.6, -1.9, -0.8, -0.9, -0.7, -0.6, -0.5]
for k, mv in enumerate(path):
    o = p; c = o + mv; hi = max(o, c) + abs(r.gauss(0, .25)); lo = min(o, c) - abs(r.gauss(0, .25))
    if k == 13: hi = c + 0.9
    cs.append((o, hi, lo, c)); p = c
pts, fy, sx = draw_candles(d, gb, cs)
prior = max(cs[i][1] for i in range(0, 12))
yl = fy(prior); d.line((gb[0], yl, gb[2], yl), fill=GREY, width=2)
chip(d, (gb[0], yl - 62), "OLD HIGH", font("Bold", 22), fg=WHITE, bg=(60, 66, 76))
x13 = gb[0] + sx * 13.5; y13 = fy(cs[13][1])
d.ellipse((x13 - 36, y13 - 36, x13 + 36, y13 + 36), outline=YEL, width=5)
chip(d, (x13 + 50, y13 - 30), "SWEEP", font("Bold", 24))
x14 = gb[0] + sx * 14.5; y14 = fy(cs[14][3])
chip(d, (x14 + 40, y14 + 10), "RECLAIM", font("Bold", 24), fg=WHITE, bg=RED)
d.text((M, gb[3] + 16), "Illustrative chart, not real results", font=font("Regular", 24), fill=GREY)
draw_rich(d, (M, gb[3] + 70), "Also sold online as \"Quasimodo\" or \"liquidity grab\".", font("SemiBold", 36), W - 2 * M, color=WHITE)
save(im, 2)

# 3 the result
im, d = base(3)
chip(d, (M, 170), "OUR BACKTEST · 2021–2026 · COSTS INCLUDED", font("Bold", 26))
y = draw_rich(d, (M, 250), "Filters changed the trades. Not the *result.*", font("Black", 66), W - 2 * M)
gx0, gx1, gy = M + 20, W - M - 20, y + 210
def gxv(v): return gx0 + (gx1 - gx0) * (v - 0.7) / 0.6
d.rounded_rectangle((gx0, gy, gxv(1.0), gy + 44), radius=22, fill=(120, 40, 40))
d.rounded_rectangle((gxv(1.0), gy, gx1, gy + 44), radius=22, fill=(24, 110, 70))
d.rounded_rectangle((gxv(0.88), gy - 14, gxv(1.0), gy + 58), radius=18, outline=YEL, width=6)
f = font("Bold", 30); t = "our range 0.88–1.00"
d.text((gxv(0.94) - d.textlength(t, font=f) / 2, gy - 70), t, font=f, fill=YEL)
for v, lab in [(0.7, "0.7"), (1.0, "1.0"), (1.3, "1.3")]:
    f = font("SemiBold", 28); tw = d.textlength(lab, font=f); x = min(max(gxv(v) - tw / 2, gx0), gx1 - tw)
    d.text((x, gy + 70), lab, font=f, fill=GREY)
d.text((gx0, gy + 120), "loses money", font=font("SemiBold", 28), fill=RED)
f = font("SemiBold", 28); t = "makes money"; d.text((gx1 - d.textlength(t, font=f), gy + 120), t, font=f, fill=GREEN)
yy = gy + 220
for it in ["Profit factor = money won ÷ money lost. *1.00 = break-even.*",
           "With any filter we added, the best case was *break-even.*",
           "At *0.88,* every $1.00 lost earned back only $0.88."]:
    yy = bullet(d, yy, it, 34)
save(im, 3)

# 4 why it fails
im, d = base(4)
chip(d, (M, 170), "WHY IT FAILED", font("Bold", 26))
y = draw_rich(d, (M, 250), "A pattern everyone can see is *rarely* an edge", font("Black", 66), W - 2 * M)
yy = y + 50
for it in ["*Sweeps are everywhere.* Many keep going instead of snapping back.",
           "*Costs bite:* spread and commission turn a thin edge into a loss.",
           "*Filter hunting* finds what fit the past, not what works next.",
           "*Nice screenshots* show the winners. A backtest shows them all."]:
    yy = bullet(d, yy, it, 36)
save(im, 4)

# 5 farm
im, d = base(5)
chip(d, (M, 170), "HOW WE TEST · DEC 2026", font("Bold", 26))
y = draw_rich(d, (M, 250), "One setup is one test. We ran *13,433.*", font("Black", 70), W - 2 * M)
yy = y + 60
for big, small in [("166", "strategy ideas planted"), ("35 × 4", "markets × timeframes"), ("16 + 38", "cells earned grade A + B"), ("95/100", "A/B had to beat random entries")]:
    d.rounded_rectangle((M - 10, yy, W - M + 10, yy + 116), radius=24, fill=CARD)
    d.text((M + 20, yy + 26), big, font=font("Black", 54), fill=YEL)
    d.text((M + 380, yy + 40), small, font=font("SemiBold", 34), fill=WHITE)
    yy += 132
draw_rich(d, (M, yy + 14), "Failed ideas are shown too. Sweep & reclaim is one of them.", font("SemiBold", 33), W - 2 * M, color=GREY)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 250), "Popular is not the same as *profitable.*", font("Black", 84), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 860), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
d.rounded_rectangle((M, 900, W - M, 1040), radius=40, outline=YEL, width=4)
f = font("Bold", 46); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 943), t, font=f, fill=WHITE)
draw_rich(d, (M, 1090), "Education and research only. No signals.", font("SemiBold", 34), W - 2 * M, color=GREY, align="center")
save(im, 6)
