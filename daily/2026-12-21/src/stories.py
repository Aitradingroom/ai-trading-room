import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]
def base():
    im = background(W, H); d = ImageDraw.Draw(im); footer(d, W, H, y=1585, size=22); return im, d
im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "Which test kills *more* viral strategies?", font("Black", 82), W - 2 * M)
for i, (k, t) in enumerate([("A", "Adding real trading costs"), ("B", "Testing on unseen data")]):
    y = 900 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 57), t, font=font("Bold", 44), fill=WHITE)
draw_rich(d, (M, 1360), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

im, d = base()
chip(d, (M, 290), "OUR ANSWER · BACKTEST 2021–2026", font("Bold", 30))
draw_rich(d, (M, 380), "*A.* Costs sank the famous scalping setups.", font("Black", 84), W - 2 * M)
rows = [("Scalping setups, before costs", "≈1.0"), ("Same setups, after costs", "all lost"), ("Inside-bar breakouts", "0.87")]
d.text((M, 760), "Profit factor (1.0 = break-even)", font=font("SemiBold", 32), fill=GREY)
for i, (n, v) in enumerate(rows):
    y = 820 + i * 130
    d.rounded_rectangle((M - 10, y, W - M + 10, y + 110), radius=22, fill=CARD)
    d.text((M + 20, y + 32), n, font=font("Bold", 38), fill=WHITE)
    f = font("Black", 44); d.text((W - M - 20 - d.textlength(v, font=f), y + 30), v, font=f, fill=RED)
d.text((M, 1240), "Holy Grail, H2/L2, Turtle Soup, Volman.", font=font("SemiBold", 36), fill=GREY)
d.text((M, 1290), "AITR V1 after costs: +$112,940.", font=font("SemiBold", 36), fill=WHITE)
im.save(f"{OUT}/story_2.png")

im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
draw_rich(d, (M, 400), "Meet *AITR V1*", font("Black", 96), W - 2 * M)
d.text((M, 620), "+$112,940", font=font("Black", 170), fill=YEL)
d.text((M, 830), "net profit · backtest 2021–2026", font=font("Bold", 42), fill=WHITE)
d.text((M, 890), "max DD 6.91% · 69/69 prop sims passed", font=font("SemiBold", 38), fill=GREY)
d.rounded_rectangle((M, 1150, W - M, 1320), radius=40, fill=YEL)
f = font("Black", 66); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 1195), t, font=f, fill=BG)
draw_rich(d, (M, 1360), "to rent it for your MT5 account", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
im.save(f"{OUT}/story_3.png")
