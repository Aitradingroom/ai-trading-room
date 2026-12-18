import sys; sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1920; M = 80; OUT = sys.argv[1]
def base():
    im = background(W, H); d = ImageDraw.Draw(im); footer(d, W, H, y=1585, size=22); return im, d
im, d = base()
chip(d, (M, 290), "QUICK QUESTION", font("Bold", 30))
draw_rich(d, (M, 380), "Passing prop challenges: which would *you* pick?", font("Black", 80), W - 2 * M)
for i, (k, t) in enumerate([("A", "1 robot, 1 account"), ("B", "4 robots, 4 accounts")]):
    y = 900 + i * 210
    d.rounded_rectangle((M, y, W - M, y + 170), radius=36, fill=CARD, outline=LINE, width=3)
    d.ellipse((M + 30, y + 35, M + 130, y + 135), fill=YEL)
    f = font("Black", 60); d.text((M + 80 - d.textlength(k, font=f) / 2, y + 47), k, font=f, fill=BG)
    d.text((M + 170, y + 57), t, font=font("Bold", 48), fill=WHITE)
draw_rich(d, (M, 1360), "Reply *A* or *B* to this story", font("Bold", 48), W - 2 * M, align="center")
im.save(f"{OUT}/story_1.png")

im, d = base()
chip(d, (M, 290), "4 ROBOTS · BACKTEST 2021–2026", font("Bold", 30))
draw_rich(d, (M, 380), "4 engines. *Bad months rarely line up.*", font("Black", 76), W - 2 * M)
rows = [("AITR V1", "6.91%", "100%"), ("AITR V2", "4.60%", "99%"), ("AITR V3", "4.20%", "100%"), ("AITR V4", "3.77%", "100%")]
d.text((M + 330, 790), "Max DD", font=font("SemiBold", 30), fill=GREY)
d.text((M + 640, 790), "Sim pass", font=font("SemiBold", 30), fill=GREY)
for i, (n, dd, p) in enumerate(rows):
    y = 840 + i * 120
    d.rounded_rectangle((M - 10, y, W - M + 10, y + 100), radius=22, fill=CARD)
    d.text((M + 20, y + 26), n, font=font("Bold", 44), fill=WHITE)
    d.text((M + 330, y + 22), dd, font=font("Black", 50), fill=WHITE)
    d.text((M + 640, y + 22), p, font=font("Black", 50), fill=YEL)
d.text((M, 1340), "Prop sim: 3% daily / 6% max loss / 10% target,", font=font("Regular", 30), fill=GREY)
d.text((M, 1385), "69 monthly starts each. Not live results.", font=font("Regular", 30), fill=GREY)
im.save(f"{OUT}/story_2.png")

im, d = base()
chip(d, (M, 290), "NEW POST IS LIVE", font("Bold", 30), bg=GREEN)
draw_rich(d, (M, 400), "4 robots. *4 prop accounts.*", font("Black", 92), W - 2 * M)
d.text((M, 760), "−5.3%", font=font("Black", 150), fill=YEL)
d.text((M, 960), "deepest point in 276 simulated challenges", font=font("Bold", 40), fill=WHITE)
d.text((M, 1015), "(limit: −6%)", font=font("Bold", 40), fill=GREY)
d.rounded_rectangle((M, 1150, W - M, 1320), radius=40, fill=YEL)
f = font("Black", 66); t = "DM us ROBOT"
d.text(((W - d.textlength(t, font=f)) / 2, 1195), t, font=f, fill=BG)
draw_rich(d, (M, 1360), "to rent one for your MT5 account", font("SemiBold", 40), W - 2 * M, color=GREY, align="center")
im.save(f"{OUT}/story_3.png")
