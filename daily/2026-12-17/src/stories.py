import sys; sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]
def base():
    im = background(W, H); d = ImageDraw.Draw(im); footer(d, W, H, y=1585, size=22); return im, d
im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "In a prop challenge, what fails *more traders?*", font("Black", 80), W - 2 * M)
for i, (k, t) in enumerate([("A", "Not making enough profit"), ("B", "Hitting the loss limit")]):
    y = 900 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 57), t, font=font("Bold", 48), fill=WHITE)
draw_rich(d, (M, 1360), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

im, d = base()
chip(d, (M, 290), "FROM OUR BACKTEST LAB", font("Bold", 30))
draw_rich(d, (M, 380), "Smaller risk per trade. *Pass rate almost doubled.*", font("Black", 76), W - 2 * M)
d.text((M, 800), "Simulated pass rate, earlier AITR V1", font=font("SemiBold", 34), fill=GREY)
for i, (lab, v, col) in enumerate([("Before", 52, DIM), ("After", 96, YEL)]):
    y = 880 + i * 200
    d.text((M, y), lab, font=font("Bold", 40), fill=WHITE)
    L = (W - 2 * M - 230) * v / 96
    d.rounded_rectangle((M, y + 60, M + L, y + 140), radius=16, fill=col)
    d.text((M + L + 20, y + 68), f"{v}%", font=font("Black", 56), fill=WHITE)
d.text((M, 1310), "Rules: 3% daily / 6% max loss / 10% target.", font=font("Regular", 30), fill=GREY)
d.text((M, 1355), "Simulation, not live results.", font=font("Regular", 30), fill=GREY)
im.save(f"{OUT}/story_2.png")

im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
draw_rich(d, (M, 400), "4 lessons from our *backtest lab*", font("Black", 88), W - 2 * M)
d.text((M, 760), "52% → 96%", font=font("Black", 134), fill=YEL)
d.text((M, 960), "simulated prop pass rate, one change", font=font("Bold", 42), fill=WHITE)
d.rounded_rectangle((M, 1150, W - M, 1320), radius=40, fill=YEL)
f = font("Black", 66); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 1195), t, font=f, fill=BG)
draw_rich(d, (M, 1360), "to rent one for your MT5 account", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
im.save(f"{OUT}/story_3.png")
