import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]
def base():
    im = background(W, H); d = ImageDraw.Draw(im); footer(d, W, H, y=1585, size=22); return im, d

im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "We tested *108* versions of the viral VWAP + EMA combo. How many made a profit in both halves of the test?", font("Black", 62), W - 2 * M)
for i, (k, t) in enumerate([("A", "Dozens of them"), ("B", "Not a single one")]):
    y = 920 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 57), t, font=font("Bold", 48), fill=WHITE)
draw_rich(d, (M, 1380), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

im, d = base()
chip(d, (M, 290), "OUR ANSWER · BACKTEST 2021–2026", font("Bold", 30))
draw_rich(d, (M, 380), "*B.* Not a single one.", font("Black", 90), W - 2 * M)
t = "0 / 108"; f = font("Black", 170); d.text(((W - d.textlength(t, font=f)) / 2, 660), t, font=f, fill=YEL)
t = "profitable in both halves, costs included"; f = font("SemiBold", 38); d.text(((W - d.textlength(t, font=f)) / 2, 880), t, font=f, fill=GREY)
draw_rich(d, (M, 1040), "Two averages of the same price agreeing is often one signal shown twice. Full test in today's reel.", font("SemiBold", 40), W - 2 * M, color=WHITE)
im.save(f"{OUT}/story_2.png")

im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
d.text((M, 390), "0.87", font=font("Black", 170), fill=YEL)
draw_rich(d, (M, 620), "How to check a trading rule *candle by candle.*", font("Black", 70), W - 2 * M)
d.text((M, 850), "4 steps · inside-bar example · swipe the carousel", font=font("SemiBold", 34), fill=GREY)
d.rounded_rectangle((M, 1060, W - M, 1210), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 1107), t, font=f, fill=BG)
f = font("Bold", 44); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 1260), t, font=f, fill=WHITE)
im.save(f"{OUT}/story_3.png")
