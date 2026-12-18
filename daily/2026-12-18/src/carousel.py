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

ROB = [("AITR V1", "+$112,940", "6.91%", "100%", "35"),
       ("AITR V2", "+$76,785", "4.60%", "99%", "44"),
       ("AITR V3", "+$102,090", "4.20%", "100%", "37"),
       ("AITR V4", "+$111,366", "3.77%", "100%", "31")]
TAG = {"AITR V1": "Highest net profit", "AITR V2": "Most independent engine",
       "AITR V3": "2.81% DD with funded layer", "AITR V4": "Fastest & calmest"}

def card(d, y, r, hl=False):
    name, net, dd, sp, md = r
    d.rounded_rectangle((M - 20, y, W - M + 20, y + 400), radius=30, fill=CARD, outline=YEL if hl else LINE, width=3)
    d.text((M + 20, y + 30), name, font=font("Black", 56), fill=WHITE)
    chip(d, (M + 20, y + 105), TAG[name], font("Bold", 26), fg=BG, bg=YEL if hl else GREEN)
    cells = [("Net profit", net, GREEN), ("Max drawdown", dd, WHITE), ("Sim pass", sp, YEL), ("Median days", md, WHITE)]
    for i, (lab, v, col) in enumerate(cells):
        cx = M + 20 + (i % 2) * 470; cy = y + 185 + (i // 2) * 105
        d.text((cx, cy), lab, font=font("SemiBold", 26), fill=GREY)
        d.text((cx, cy + 32), v, font=font("Black", 50), fill=col)

# 1 hook
im, d = base(1)
chip(d, (M, 190), "4 ROBOTS · 4 PROP ACCOUNTS", font("Bold", 26))
d.text((M, 280), "4", font=font("Black", 300), fill=YEL)
draw_rich(d, (M + 230, 330), "robots. 4 different *engines.*", font("Black", 74), W - 2 * M - 230)
y = draw_rich(d, (M, 680), "Why we built *four* robots instead of one.", font("Bold", 62), W - 2 * M)
draw_rich(d, (M, y + 30), "Their bad months rarely line up. Swipe for each robot's backtest numbers →", font("Medium", 40), W - 2 * M, color=GREY)
d.text((M, 1150), "MT5 backtests 2021–2026 · $25,000 start each", font=font("SemiBold", 30), fill=GREY)
save(im, 1)

# 2 the idea
im, d = base(2)
chip(d, (M, 170), "THE IDEA", font("Bold", 26))
y = draw_rich(d, (M, 250), "One robot = one *engine.* Four robots = *four.*", font("Bold", 68), W - 2 * M)
pts = [("1", "Each version trades a *different* engine."),
       ("2", "So their losing months *rarely* happen at the same time."),
       ("3", "AITR V2 is the *most independent* of the four.")]
yy = y + 50
for k, t in pts:
    f = font("Black", 44)
    d.rounded_rectangle((M - 20, yy, W - M + 20, yy + 170), radius=24, fill=CARD)
    d.ellipse((M + 10, yy + 45, M + 90, yy + 125), fill=YEL)
    d.text((M + 50 - d.textlength(k, font=f) / 2, yy + 58), k, font=f, fill=BG)
    hh = text_h(d, t, font("SemiBold", 38), W - 2 * M - 150)
    draw_rich(d, (M + 130, yy + (170 - hh) / 2 + 4), t, font("SemiBold", 38), W - 2 * M - 150)
    yy += 192
draw_rich(d, (M, yy + 20), "That is the \"4 robots, 4 prop accounts\" idea.", font("SemiBold", 36), W - 2 * M, color=GREY)
save(im, 2)

# 3 V1 + V2
im, d = base(3)
d.text((M, 160), "Backtest 2021–2026 · prop sim = 69 monthly starts", font=font("SemiBold", 28), fill=GREY)
card(d, 230, ROB[0]); card(d, 680, ROB[1])
d.text((M, 1125), "V2: 99% passed, 0 failures. No time limit in the simulation.", font=font("Regular", 26), fill=GREY)
save(im, 3)

# 4 V3 + V4
im, d = base(4)
d.text((M, 160), "Backtest 2021–2026 · prop sim = 69 monthly starts", font=font("SemiBold", 28), fill=GREY)
card(d, 230, ROB[2]); card(d, 680, ROB[3], hl=True)
d.text((M, 1125), "V4 upgraded 11 Dec 2026, running on our live demo since.", font=font("Regular", 26), fill=GREY)
save(im, 4)

# 5 protection + honest
im, d = base(5)
chip(d, (M, 170), "PROTECTION + HONEST PART", font("Bold", 26))
y = draw_rich(d, (M, 250), "276 simulated challenges. Deepest point: *−5.3%*", font("Bold", 62), W - 2 * M)
d.text((M, y + 10), "Prop rule: 6% max loss. 69 starts × 4 robots.", font=font("Medium", 32), fill=GREY)
gy = y + 110; gx0, gx1 = M, W - M
d.rounded_rectangle((gx0, gy, gx1, gy + 56), radius=14, fill=LINE)
d.rounded_rectangle((gx0, gy, gx0 + (gx1 - gx0) * 5.3 / 6, gy + 56), radius=14, fill=(200, 150, 20))
d.line((gx1 - 4, gy - 12, gx1 - 4, gy + 68), fill=RED, width=8)
d.text((gx0, gy + 70), "0%", font=font("Bold", 28), fill=GREY)
t = "−6% limit"; d.text((gx1 - d.textlength(t, font=font("Bold", 28)), gy + 70), t, font=font("Bold", 28), fill=RED)
items = ["Position size shrinks automatically near the loss limit.",
         "Stop loss on every trade. No martingale, no grid.",
         "Out-of-sample Jul–Dec 2020: V1 +9.6%, V3 +8.3%, *V2 −$1,204.*",
         "Every robot has losing weeks and drawdowns."]
yy = gy + 160
for it in items:
    d.ellipse((M, yy + 14, M + 18, yy + 32), fill=YEL)
    yy = draw_rich(d, (M + 40, yy), it, font("SemiBold", 36), W - 2 * M - 40) + 22
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 240), "Run one. Or run *all four* on four prop accounts.", font("Black", 80), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 880), radius=40, fill=YEL)
f = font("Black", 64); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
draw_rich(d, (M, 930), "to rent it. AITR V1, V2, V3 and V4 available for MT5.", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
save(im, 6)
