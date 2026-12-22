from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math

F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
_cache = {}
def font(w, s):
    k = (w, s)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(F % w, s)
    return _cache[k]

BG = (9, 11, 14)
WHITE = (245, 246, 248)
GREY = (150, 156, 166)
DIM = (90, 96, 106)
YEL = (255, 214, 10)
GREEN = (38, 214, 128)
RED = (240, 72, 72)
CARD = (20, 24, 30)
LINE = (40, 46, 56)
DISC = "Backtest results. Past performance does not guarantee future results. Not financial advice."

def background(w, h, seed=1, glow=(38, 214, 128)):
    im = Image.new("RGB", (w, h), BG)
    g = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(g)
    d.ellipse((-w * 0.3, h * 0.55, w * 0.9, h * 1.3), fill=tuple(int(c * 0.10) for c in glow))
    d.ellipse((w * 0.5, -h * 0.2, w * 1.4, h * 0.35), fill=(int(YEL[0] * .05), int(YEL[1] * .05), 0))
    g = g.filter(ImageFilter.GaussianBlur(180))
    im = Image.fromarray(__import__("numpy").clip(__import__("numpy").asarray(im, dtype="int16") + __import__("numpy").asarray(g, dtype="int16"), 0, 255).astype("uint8"))
    return im

def rich_lines(text, fnt, maxw, d):
    """text with *yellow* words -> list of lines of (word, is_yellow)"""
    words = []
    for tok in text.split(" "):
        y = tok.startswith("*") or tok.endswith("*")
        words.append((tok.strip("*"), y))
    # handle multiword highlight: *a b* -> mark between
    out, on = [], False
    for tok in text.split(" "):
        start = tok.startswith("*"); end = tok.endswith("*")
        if start: on = True
        out.append((tok.strip("*"), on))
        if end: on = False
    lines, cur = [], []
    for wd in out:
        trial = " ".join(x[0] for x in cur + [wd])
        if cur and d.textlength(trial, font=fnt) > maxw:
            lines.append(cur); cur = [wd]
        else:
            cur.append(wd)
    if cur: lines.append(cur)
    return lines

def draw_rich(d, xy, text, fnt, maxw, color=WHITE, hl=YEL, align="left", spacing=1.18, alpha=255):
    x0, y = xy
    lines = rich_lines(text, fnt, maxw, d)
    lh = int(fnt.size * spacing)
    for ln in lines:
        full = " ".join(w for w, _ in ln)
        tw = d.textlength(full, font=fnt)
        x = x0 if align == "left" else x0 + (maxw - tw) / 2
        for i, (w, isy) in enumerate(ln):
            s = w + (" " if i < len(ln) - 1 else "")
            c = hl if isy else color
            if alpha < 255: c = c + (alpha,)
            d.text((x, y), s, font=fnt, fill=c)
            x += d.textlength(s, font=fnt)
        y += lh
    return y

def text_h(d, text, fnt, maxw, spacing=1.18):
    return len(rich_lines(text, fnt, maxw, d)) * int(fnt.size * spacing)

def chip(d, xy, text, fnt, fg=BG, bg=YEL, pad=(22, 12), r=None):
    x, y = xy
    tw = d.textlength(text, font=fnt)
    h = fnt.size + pad[1] * 2
    d.rounded_rectangle((x, y, x + tw + pad[0] * 2, y + h), radius=r or h // 2, fill=bg)
    d.text((x + pad[0], y + pad[1] - fnt.size * 0.08), text, font=fnt, fill=fg)
    return x + tw + pad[0] * 2

def brand(d, w, y=60, x=70):
    d.ellipse((x, y + 4, x + 22, y + 26), fill=YEL)
    d.text((x + 36, y), "AI TRADING ROOM", font=font("Bold", 28), fill=WHITE)

def footer(d, w, h, y=None, size=22):
    f = font("Regular", size)
    y = y if y is not None else h - 70
    tw = d.textlength(DISC, font=f)
    if tw > w - 120:
        a, b = "Backtest results. Past performance does not guarantee future results.", "Not financial advice."
        d.text(((w - d.textlength(a, font=f)) / 2, y - size - 6), a, font=f, fill=DIM)
        d.text(((w - d.textlength(b, font=f)) / 2, y), b, font=f, fill=DIM)
    else:
        d.text(((w - tw) / 2, y), DISC, font=f, fill=DIM)

def candles(n=60, seed=7, drift=0.0):
    r = random.Random(seed)
    p = 100.0; out = []
    for i in range(n):
        o = p
        c = o + r.gauss(drift, 1.0)
        hi = max(o, c) + abs(r.gauss(0, .6)); lo = min(o, c) - abs(r.gauss(0, .6))
        out.append((o, hi, lo, c)); p = c
    return out

def draw_candles(d, box, cs, ribbon=True, alpha=255):
    x0, y0, x1, y1 = box
    hi = max(c[1] for c in cs); lo = min(c[2] for c in cs)
    sx = (x1 - x0) / len(cs)
    fy = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    pts = []
    for i, (o, h, l, c) in enumerate(cs):
        cx = x0 + sx * (i + .5)
        col = GREEN if c >= o else RED
        d.line((cx, fy(h), cx, fy(l)), fill=col, width=2)
        d.rectangle((cx - sx * .32, fy(max(o, c)), cx + sx * .32, fy(min(o, c)) + 1), fill=col)
        pts.append((cx, fy(c)))
    return pts, fy, sx
