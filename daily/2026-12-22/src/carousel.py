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
chip(d, (M, 190), "STRATEGY FARM · BACKTEST", font("Bold", 26))
d.text((M - 6, 270), "13,433", font=font("Black", 190), fill=YEL)
d.text((M, 500), "strategy tests · costs included", font=font("SemiBold", 36), fill=GREY)
y = draw_rich(d, (M, 620), "Only *54* earned grade A or B.", font("Black", 80), W - 2 * M)
draw_rich(d, (M, y + 30), "What we tested, how we graded it, and what failed. Swipe →", font("Medium", 40), W - 2 * M, color=GREY)
save(im, 1)

# 2 how the farm works
im, d = base(2)
chip(d, (M, 170), "HOW THE FARM WORKS", font("Bold", 26))
draw_rich(d, (M, 250), "Every idea gets tested *everywhere*", font("Bold", 66), W - 2 * M)
cells = [("166", "strategy ideas"), ("35", "markets"), ("4", "timeframes")]
x = M - 10
for i, (v, lab) in enumerate(cells):
    xx = M - 20 + i * 314
    d.rounded_rectangle((xx, 470, xx + 294, 680), radius=28, fill=CARD, outline=LINE, width=2)
    d.text((xx + 30, 500), v, font=font("Black", 92), fill=YEL)
    d.text((xx + 30, 618), lab, font=font("SemiBold", 28), fill=GREY)
d.rounded_rectangle((M - 20, 720, W - M + 20, 880), radius=28, fill=CARD, outline=YEL, width=3)
d.text((M + 20, 745), "= 13,433", font=font("Black", 80), fill=WHITE)
d.text((M + 470, 775), "tested cells", font=font("SemiBold", 34), fill=GREY)
d.text((M + 470, 818), "(idea × market × timeframe)", font=font("Medium", 26), fill=DIM)
yy = 930
for it in ["Trading costs included in every test.", "Each cell gets a grade from *A* (best) to *G.*", "Failed ideas stay visible. No hiding."]:
    yy = bullet(d, yy, it, 34)
save(im, 2)

# 3 funnel
im, d = base(3)
chip(d, (M, 170), "THE RESULT", font("Bold", 26))
y = draw_rich(d, (M, 250), "*0.4%* of tests made the top grades", font("Black", 70), W - 2 * M)
rows = [("All tested cells", 13433, GREY), ("Grade B", 38, GREEN), ("Grade A", 16, YEL)]
yy = y + 60; bw = W - 2 * M
for lab, v, col in rows:
    d.text((M, yy), lab, font=font("Bold", 34), fill=WHITE)
    t = f"{v:,}"; f = font("Black", 40)
    d.text((W - M - d.textlength(t, font=f), yy - 4), t, font=f, fill=col)
    d.rounded_rectangle((M, yy + 56, W - M, yy + 104), radius=14, fill=LINE)
    w = max(18, bw * v / 13433)
    d.rounded_rectangle((M, yy + 56, M + w, yy + 104), radius=14, fill=col)
    yy += 150
draw_rich(d, (M, yy + 20), "The other *13,379* cells got C to G. Most ideas simply do not survive costs.", font("SemiBold", 36), W - 2 * M, color=WHITE)
save(im, 3)

# 4 random entries
im, d = base(4)
chip(d, (M, 170), "THE LUCK TEST", font("Bold", 26))
y = draw_rich(d, (M, 250), "A and B also had to beat *random entries*", font("Black", 68), W - 2 * M)
gx, gy = M + 4, y + 50; r = 17; gap = 10
for i in range(100):
    cx = gx + (i % 20) * (2 * r + gap) + r; cy = gy + (i // 20) * (2 * r + gap) + r
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN if i < 95 else (60, 64, 72))
yy = gy + 5 * (2 * r + gap) + 30
y2 = draw_rich(d, (M, yy), "In at least *95 of 100* comparisons.", font("Bold", 44), W - 2 * M)
draw_rich(d, (M, y2 + 20), "If entering at random does just as well, the entry rule is not an edge. It is luck.", font("SemiBold", 36), W - 2 * M, color=GREY)
save(im, 4)

# 5 failed
im, d = base(5)
chip(d, (M, 170), "WHAT FAILED (PROFIT FACTOR)", font("Bold", 26))
y = draw_rich(d, (M, 250), "Viral setups that did *not* make it", font("Black", 66), W - 2 * M)
d.text((M, y + 20), "1.0 = break-even · backtest 2021–2026, after costs", font=font("SemiBold", 28), fill=GREY)
rows = [("15-min range close", "1.03"), ("Liquidity sweep & reclaim", "0.88–1.00"), ("Inside-bar breakouts", "0.87"), ("Asia-range sweep reversal (FX)", "0.74")]
yy = y + 80
for n_, v in rows:
    d.rounded_rectangle((M - 10, yy, W - M + 10, yy + 100), radius=22, fill=CARD)
    d.text((M + 20, yy + 30), n_, font=font("Bold", 34), fill=WHITE)
    f = font("Black", 40); d.text((W - M - 20 - d.textlength(v, font=f), yy + 28), v, font=f, fill=RED)
    yy += 116
draw_rich(d, (M, yy + 16), "Honest part: even grade A cells have drawdowns and losing years.", font("SemiBold", 33), W - 2 * M, color=WHITE)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 250), "We test the hype so you *don't* have to guess.", font("Black", 84), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 860), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
d.rounded_rectangle((M, 900, W - M, 1040), radius=40, outline=YEL, width=4)
f = font("Bold", 46); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 943), t, font=f, fill=WHITE)
draw_rich(d, (M, 1090), "Education and research only. No signals.", font("SemiBold", 34), W - 2 * M, color=GREY, align="center")
save(im, 6)
