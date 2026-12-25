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

def ib_chart(seed, n, ib_at):
    """illustrative candles with inside bars at given indices"""
    r = random.Random(seed); p = 100; cs = []
    for k in range(n):
        if k in ib_at and cs:
            po, ph, pl, pc = cs[-1]
            lo = pl + (ph - pl) * 0.3; hi = ph - (ph - pl) * 0.3
            o = lo + (hi - lo) * 0.3; c = lo + (hi - lo) * 0.7
            if r.random() < .5: o, c = c, o
            cs.append((o, hi - 0.05, lo + 0.05, c)); p = c; continue
        big = (k + 1) in ib_at
        o = p; mv = r.gauss(0, 1.0) * (2.2 if big else 1)
        if big and abs(mv) < 1.2: mv = 1.6 if mv >= 0 else -1.6
        c = o + mv
        hi = max(o, c) + abs(r.gauss(0, .35)); lo = min(o, c) - abs(r.gauss(0, .35))
        cs.append((o, hi, lo, c)); p = c
    return cs

# 1 hook
im, d = base(1)
chip(d, (M, 190), "TRADING 101 · TEST A RULE", font("Bold", 26))
d.text((M - 6, 300), "0.87", font=font("Black", 220), fill=YEL)
d.text((M, 580), "profit factor of inside-bar breakouts · backtest", font=font("SemiBold", 36), fill=GREY)
y = draw_rich(d, (M, 720), "How to check a trading rule *candle by candle.*", font("Black", 74), W - 2 * M)
draw_rich(d, (M, y + 30), "4 steps, using a viral setup as the example. Swipe →", font("Medium", 40), W - 2 * M, color=GREY)
save(im, 1)

# 2 define it
im, d = base(2)
chip(d, (M, 170), "STEP 1 · DEFINE IT EXACTLY", font("Bold", 26))
y = draw_rich(d, (M, 250), "An inside bar sits *completely inside* the candle before it.", font("Bold", 54), W - 2 * M)
gb = (M + 60, y + 70, W - M - 60, y + 560)
cs = ib_chart(11, 12, {8})
pts, fy, sx = draw_candles(d, gb, cs)
xm = gb[0] + sx * 7.5; xi = gb[0] + sx * 8.5
for v in (cs[7][1], cs[7][2]):
    d.line((xm - sx * .5, fy(v), gb[2], fy(v)), fill=GREY, width=2)
cy = (fy(cs[8][1]) + fy(cs[8][2])) / 2; r = max(48, (fy(cs[8][2]) - fy(cs[8][1])) / 2 + 26)
d.ellipse((xi - r, cy - r, xi + r, cy + r), outline=YEL, width=5)
chip(d, (xi + r + 14, cy - 24), "INSIDE BAR", font("Bold", 24))
chip(d, (xm - 95, fy(cs[7][1]) - 66), "MOTHER BAR", font("Bold", 24), fg=WHITE, bg=(60, 66, 76))
d.text((M, gb[3] + 20), "Illustrative chart, not real results", font=font("Regular", 24), fill=GREY)
draw_rich(d, (M, gb[3] + 74), "Lower high and higher low. If the rule is vague, you can't test it.", font("SemiBold", 36), W - 2 * M, color=WHITE)
save(im, 2)

# 3 write the rule
im, d = base(3)
chip(d, (M, 170), "STEP 2 · WRITE THE RULE DOWN", font("Bold", 26))
y = draw_rich(d, (M, 250), "Could a computer follow it with *no guessing?*", font("Black", 66), W - 2 * M)
yy = y + 50
for it in ["*Entry:* exactly which price, on which candle?",
           "*Stop:* where, decided before the trade?",
           "*Exit:* target, time, or both?",
           "*Where:* which markets, timeframes and hours?",
           "If two traders can read it differently, it is an *opinion,* not a rule."]:
    yy = bullet(d, yy, it, 37)
save(im, 3)

# 4 check every case
im, d = base(4)
chip(d, (M, 170), "STEP 3 · COUNT EVERY CASE", font("Bold", 26))
y = draw_rich(d, (M, 250), "A screenshot shows one winner. A test shows *all of them.*", font("Black", 62), W - 2 * M)
gb = (M, y + 130, W - M, y + 540)
ibs = {5, 12, 19, 26, 33}
cs = ib_chart(4, 38, ibs)
pts, fy, sx = draw_candles(d, gb, cs)
res = {5: True, 12: False, 19: False, 26: True, 33: False}
for k in sorted(ibs):
    x = gb[0] + sx * (k + .5); yc = (fy(cs[k][1]) + fy(cs[k][2])) / 2; rr = max(22, (fy(cs[k][2]) - fy(cs[k][1])) / 2 + 14)
    d.ellipse((x - rr, yc - rr, x + rr, yc + rr), outline=YEL, width=4)
    col = GREEN if res[k] else RED; t = "W" if res[k] else "L"; f = font("Black", 30)
    d.rounded_rectangle((x - 22, yc - rr - 56, x + 22, yc - rr - 12), radius=10, fill=col)
    d.text((x - d.textlength(t, font=f) / 2, yc - rr - 52), t, font=f, fill=BG)
d.text((M, gb[3] + 16), "Illustrative chart: W = win, L = loss", font=font("Regular", 24), fill=GREY)
draw_rich(d, (M, gb[3] + 70), "Every inside bar, on every market and year in the test. No picking.", font("SemiBold", 36), W - 2 * M, color=WHITE)
save(im, 4)

# 5 costs + result
im, d = base(5)
chip(d, (M, 170), "STEP 4 · ADD COSTS, READ THE RESULT", font("Bold", 26))
y = draw_rich(d, (M, 250), "Inside-bar breakouts after costs: *0.87*", font("Black", 66), W - 2 * M)
gx0, gx1, gy = M + 20, W - M - 20, y + 200
def gxv(v): return gx0 + (gx1 - gx0) * (v - 0.7) / 0.6
d.rounded_rectangle((gx0, gy, gxv(1.0), gy + 44), radius=22, fill=(120, 40, 40))
d.rounded_rectangle((gxv(1.0), gy, gx1, gy + 44), radius=22, fill=(24, 110, 70))
xv = gxv(0.87); d.ellipse((xv - 34, gy - 12, xv + 34, gy + 56), outline=YEL, width=6)
f = font("Bold", 30); t = "0.87"; d.text((xv - d.textlength(t, font=f) / 2, gy - 62), t, font=f, fill=YEL)
for v, lab in [(0.7, "0.7"), (1.0, "1.0 = break-even"), (1.3, "1.3")]:
    f = font("SemiBold", 28); tw = d.textlength(lab, font=f); x = min(max(gxv(v) - tw / 2, gx0), gx1 - tw)
    d.text((x, gy + 70), lab, font=f, fill=GREY)
yy = gy + 160
for it in ["Profit factor = money won ÷ money lost.",
           "At *0.87,* every $1.00 lost earned back only $0.87.",
           "Then check more: does it hold in *both halves* of the data? How deep is the drawdown?"]:
    yy = bullet(d, yy, it, 34)
d.text((M, yy + 6), "Backtest 2021–2026, costs included", font=font("Regular", 26), fill=GREY)
save(im, 5)

# 6 CTA
im, d = base(6)
draw_rich(d, (M, 250), "Don't trust the screenshot. *Test the rule.*", font("Black", 84), W - 2 * M)
d.rounded_rectangle((M, 700, W - M, 860), radius=40, fill=YEL)
f = font("Black", 50); t = "Follow for honest strategy tests"
d.text(((W - d.textlength(t, font=f)) / 2, 750), t, font=f, fill=BG)
d.rounded_rectangle((M, 900, W - M, 1040), radius=40, outline=YEL, width=4)
f = font("Bold", 46); t = "Free strategy farm coming soon"
d.text(((W - d.textlength(t, font=f)) / 2, 943), t, font=f, fill=WHITE)
draw_rich(d, (M, 1090), "Education and research only. No signals.", font("SemiBold", 34), W - 2 * M, color=GREY, align="center")
save(im, 6)
