import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]
def base():
    im = background(W, H); d = ImageDraw.Draw(im); footer(d, W, H, y=1585, size=22); return im, d

im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "We ran *13,433* strategy tests. How many earned grade A or B?", font("Black", 74), W - 2 * M)
for i, (k, t) in enumerate([("A", "About 2,000"), ("B", "About 50")]):
    y = 920 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 57), t, font=font("Bold", 48), fill=WHITE)
draw_rich(d, (M, 1380), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

im, d = base()
chip(d, (M, 290), "OUR ANSWER · BACKTEST", font("Bold", 30))
draw_rich(d, (M, 380), "*B.* Only 54 out of 13,433.", font("Black", 90), W - 2 * M)
rows = [("Grade A", "16", YEL), ("Grade B", "38", GREEN), ("Grade C to G", "13,379", GREY)]
for i, (n, v, c) in enumerate(rows):
    y = 720 + i * 130
    d.rounded_rectangle((M - 10, y, W - M + 10, y + 110), radius=22, fill=CARD)
    d.text((M + 20, y + 32), n, font=font("Bold", 40), fill=WHITE)
    f = font("Black", 48); d.text((W - M - 20 - d.textlength(v, font=f), y + 28), v, font=f, fill=c)
draw_rich(d, (M, 1140), "A and B also had to beat *random entries* in at least 95 of 100 comparisons.", font("SemiBold", 40), W - 2 * M, color=WHITE)
im.save(f"{OUT}/story_2.png")

im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
d.text((M, 390), "13,433", font=font("Black", 190), fill=YEL)
draw_rich(d, (M, 630), "strategy tests. Only *54* made grade A or B.", font("Black", 70), W - 2 * M)
d.text((M, 840), "Inside our strategy farm · backtest, costs included", font=font("SemiBold", 34), fill=GREY)
d.rounded_rectangle((M, 1060, W - M, 1210), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 1107), t, font=f, fill=BG)
f = font("Bold", 44); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 1260), t, font=f, fill=WHITE)
im.save(f"{OUT}/story_3.png")
