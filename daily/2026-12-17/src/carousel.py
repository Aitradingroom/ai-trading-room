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
def bars(d, y0, rows, vmax, labw=200, unit="%"):
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * 90
        d.text((M, yy + 8), lab, font=font("Bold", 32), fill=WHITE)
        L = (W - 2 * M - labw - 170) * v / vmax
        d.rounded_rectangle((M + labw, yy, M + labw + L, yy + 56), radius=10, fill=col)
        d.text((M + labw + 15 + L, yy + 6), f"{v:g}{unit}", font=font("Black", 40), fill=WHITE)

# 1 hook
im, d = base(1)
chip(d, (M, 200), "LAB NOTES · PROP-CHALLENGE SIMULATION", font("Bold", 26))
fb = font("Black", 158); fa = font("Black", 100)
x = M; d.text((x, 300), "52%", font=fb, fill=GREY); x += d.textlength("52%", font=fb) + 25
d.text((x, 335), "→", font=fa, fill=DIM); x += d.textlength("→", font=fa) + 25
d.text((x, 300), "96%", font=fb, fill=YEL)
y = draw_rich(d, (M, 560), "Same robot. One change. *Pass rate* almost doubled.", font("Bold", 64), W - 2 * M)
y = draw_rich(d, (M, y + 30), "4 lessons from our own backtest lab (and one bug we had to admit).", font("Medium", 40), W - 2 * M, color=GREY)
d.text((M, 990), "Simulated prop-challenge pass rate, earlier AITR V1", font=font("SemiBold", 30), fill=GREY)
bars(d, 1050, [("Before", 52, DIM), ("After", 96, YEL)], 96)
save(im, 1)

# 2 lesson 1
im, d = base(2)
chip(d, (M, 170), "LESSON 1", font("Bold", 26))
y = draw_rich(d, (M, 250), "Smaller risk per trade *passed* more challenges", font("Bold", 68), W - 2 * M)
draw_rich(d, (M, y + 20), "An earlier version of AITR V1, same trades, smaller position size in the challenge:", font("Medium", 36), W - 2 * M, color=GREY)
d.text((M, 700), "Simulated pass rate", font=font("SemiBold", 30), fill=GREY)
bars(d, 760, [("Before", 52, DIM), ("After", 96, YEL)], 96)
draw_rich(d, (M, 1000), "Going fast feels good. Staying away from the *6% loss limit* is what passes.", font("SemiBold", 38), W - 2 * M)
save(im, 2)

# 3 lesson 2 bug
im, d = base(3)
chip(d, (M, 170), "LESSON 2", font("Bold", 26))
y = draw_rich(d, (M, 250), "We found a *bug* in our own tests", font("Bold", 68), W - 2 * M)
steps = [("1", "Many tests ran in parallel on one machine."),
         ("2", "They read the news-calendar file badly. One test ran without its news filter."),
         ("3", "We fixed it and re-ran *every* test. All numbers we post now come from the fixed runs.")]
yy = y + 50
for k, t in steps:
    f = font("Black", 44)
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 190), radius=24, fill=CARD)
    d.ellipse((M + 10, yy + 55, M + 90, yy + 135), fill=YEL)
    d.text((M + 50 - d.textlength(k, font=f) / 2, yy + 68), k, font=f, fill=BG)
    hh = text_h(d, t, font("SemiBold", 36), W - 2 * M - 150)
    draw_rich(d, (M + 130, yy + (190 - hh) / 2 + 4), t, font("SemiBold", 36), W - 2 * M - 150)
    yy += 215
save(im, 3)

# 4 lesson 3 OOS
im, d = base(4)
chip(d, (M, 170), "LESSON 3", font("Bold", 26))
y = draw_rich(d, (M, 250), "Test on data the robot has *never seen*", font("Bold", 68), W - 2 * M)
draw_rich(d, (M, y + 20), "Check: Jul – Dec 2020, before the 2021–2026 test period.", font("Medium", 36), W - 2 * M, color=GREY)
rows = [("AITR V1", "+9.6%", GREEN), ("AITR V3", "+8.3%", GREEN), ("AITR V2", "−$1,204", RED)]
yy = 690
for lab, v, col in rows:
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 120), radius=22, fill=CARD)
    d.text((M + 20, yy + 34), lab, font=font("Bold", 44), fill=WHITE)
    f = font("Black", 56); d.text((W - M - d.textlength(v, font=f), yy + 26), v, font=f, fill=col)
    yy += 145
draw_rich(d, (M, yy + 15), "Yes, V2 lost in that window. We show it anyway. *No robot wins every period.*", font("SemiBold", 36), W - 2 * M)
save(im, 4)

# 5 lesson 4 results
im, d = base(5)
chip(d, (M, 170), "LESSON 4", font("Bold", 26))
y = draw_rich(d, (M, 250), "Only rent out what *survived*", font("Bold", 68), W - 2 * M)
d.text((M, y + 20), "MT5 backtests 2021–2026, $25,000 start, prop sim = 69 starts", font=font("Medium", 28), fill=GREY)
hdr = y + 100
cols = [M + 10, M + 250, M + 520, M + 740]
for c, t in zip(cols, ["Robot", "Net profit", "Max DD", "Sim pass"]):
    d.text((c, hdr), t, font=font("SemiBold", 28), fill=GREY)
data = [("AITR V1", "+$112,940", "6.91%", "100%"), ("AITR V2", "+$76,785", "4.60%", "99%"),
        ("AITR V3", "+$102,090", "4.20%", "100%"), ("AITR V4", "+$111,366", "3.77%", "100%")]
yy = hdr + 55
for r in data:
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 100), radius=20, fill=CARD)
    for j, (c, t) in enumerate(zip(cols, r)):
        col = WHITE if j == 0 else (GREEN if j == 1 else (YEL if j == 3 else WHITE))
        d.text((c, yy + 28), t, font=font("Bold" if j == 0 else "Black", 38), fill=col)
    yy += 118
draw_rich(d, (M, yy + 15), "Every trade has a stop loss. No martingale, no grid. Every robot has losing weeks and drawdowns.", font("Medium", 32), W - 2 * M, color=GREY)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 240), "Want a robot that was *tested this hard* on your MT5?", font("Black", 80), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 880), radius=40, fill=YEL)
f = font("Black", 64); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
draw_rich(d, (M, 930), "to rent it. AITR V1, V2, V3 and V4 available.", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
save(im, 6)
