import sys; sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]

def base():
    im = background(W, H); d = ImageDraw.Draw(im)
    footer(d, W, H, y=1585, size=22)
    return im, d

# 1 A/B question
im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "A strategy goes viral claiming a *92% prop pass rate.* You...", font("Black", 78), W - 2 * M)
for i, (k, t) in enumerate([("A", "Trust it and trade it"), ("B", "Backtest it first")]):
    y = 900 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 55), t, font=font("Bold", 52), fill=WHITE)
draw_rich(d, (M, 1360), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

# 2 proof
im, d = base()
chip(d, (M, 290), "WE BACKTEST EVERYTHING", font("Bold", 30))
draw_rich(d, (M, 380), "30+ ideas tested in one day. *Only 1* made it into AITR V4.", font("Black", 70), W - 2 * M)
d.text((M, 760), "AITR V4 after the upgrade (backtest)", font=font("SemiBold", 34), fill=GREY)
rows = [("Net profit", "+$108,912", "+$111,366"), ("Max drawdown", "4.04%", "3.77%"), ("Median days to pass (sim)", "33", "31")]
for i, (a, b, c) in enumerate(rows):
    y = 830 + i * 190
    d.rounded_rectangle((M, y, W - M, y + 160), radius=28, fill=CARD)
    d.text((M + 35, y + 25), a, font=font("SemiBold", 34), fill=GREY)
    d.text((M + 35, y + 78), b, font=font("Bold", 46), fill=DIM)
    d.text((M + 330, y + 78), "→", font=font("Bold", 46), fill=GREY)
    d.text((M + 420, y + 74), c, font=font("Black", 52), fill=GREEN)
d.text((M, 1420), "MT5 backtest 2021–2026, $25,000 start.", font=font("Regular", 30), fill=GREY)
d.text((M, 1465), "Every robot has losing weeks and drawdowns.", font=font("Regular", 30), fill=GREY)
im.save(f"{OUT}/story_2.png")

# 3 new post live
im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
draw_rich(d, (M, 400), "AITR V4 just got *calmer* and more profitable", font("Black", 84), W - 2 * M)
d.text((M, 820), "3.77%", font=font("Black", 200), fill=YEL)
d.text((M, 1050), "max drawdown, 6 years of backtests", font=font("Bold", 42), fill=WHITE)
d.rounded_rectangle((M, 1200, W - M, 1370), radius=40, fill=YEL)
f = font("Black", 66); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 1245), t, font=f, fill=BG)
draw_rich(d, (M, 1410), "to rent it for your MT5 account", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
im.save(f"{OUT}/story_3.png")
