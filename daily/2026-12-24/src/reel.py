import sys, os, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 27.0; M = 80
OUT = sys.argv[1]
BGI = background(W, H)
events = []
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def fade_layer(base, layer, a):
    if a <= 0: return base
    return Image.composite(layer, base, layer.split()[3].point(lambda v: int(v * a)))
def NL(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def ev(t, k): events.append((t, k))
def head(text, size=84, y=330):
    L = NL(); draw_rich(ImageDraw.Draw(L), (M, y), text, font("Black", size), W - 2 * M); return L
def sub(text, y=600, size=42, color=GREY):
    L = NL(); draw_rich(ImageDraw.Draw(L), (M, y), text, font("SemiBold", size), W - 2 * M, color=color); return L
def chipL(text, y=240, bg=YEL, fg=BG):
    L = NL(); chip(ImageDraw.Draw(L), (M, y), text, font("Bold", 30), bg=bg, fg=fg); return L


# ---------- scene 1: hook chart
cs = candles(60, seed=21, drift=0.03)
chart = NL(); dc = ImageDraw.Draw(chart)
box = (M, 900, W - M, 1460)
for gy in range(box[1], box[3], 80): dc.line((box[0], gy, box[2], gy), fill=(30, 35, 42, 255))
pts, fy, sx = draw_candles(dc, box, cs)
rib = NL(); dr = ImageDraw.Draw(rib)
ma = np.convolve([p[1] for p in pts], np.ones(8) / 8, mode="valid")
mp = [(pts[i + 7][0], ma[i]) for i in range(len(ma))]
for i in range(len(mp) - 1):
    col = (38, 214, 128, 70) if mp[i + 1][1] <= mp[i][1] else (240, 72, 72, 70)
    (x0, y0), (x1, y1) = mp[i], mp[i + 1]
    dr.polygon([(x0, y0 - 22), (x1, y1 - 22), (x1, y1 + 22), (x0, y0 + 22)], fill=col)
rib = rib.filter(ImageFilter.GaussianBlur(6))
CHN = NL(); ImageDraw.Draw(CHN).text((M, 1480), "Illustrative chart", font=font("Regular", 24), fill=GREY)
H1 = head("Win *70%* of your trades and still lose money?", 96)
C1 = chipL("TRADING 101 · PROFIT FACTOR", y=760)
bigc = int(np.argmin([c[3] - c[0] for c in cs[30:55]])) + 30

# ---------- scene 2: formula
S2c = chipL("ONE NUMBER")
S2h = head("Profit factor = money *won* ÷ money *lost*", 86)
def formula(p):
    L = NL(); d = ImageDraw.Draw(L); x0, x1 = M, W - M
    for i, (lab, val, col, fr) in enumerate([("Money won", "$1,200", GREEN, 1.0), ("Money lost", "$1,000", RED, 1000 / 1200)]):
        y = 760 + i * 200
        d.text((x0, y), lab, font=font("Bold", 38), fill=WHITE)
        f = font("Black", 44); d.text((x1 - d.textlength(val, font=f), y - 6), val, font=f, fill=col)
        d.rounded_rectangle((x0, y + 60, x1, y + 130), radius=20, fill=LINE + (255,))
        d.rounded_rectangle((x0, y + 60, x0 + max(40, (x1 - x0) * fr * ease(p - i * 0.3)), y + 130), radius=20, fill=col + (255,))
    return L
S2r = NL(); d = ImageDraw.Draw(S2r)
t = "= 1.20"; f = font("Black", 130); d.text(((W - d.textlength(t, font=f)) / 2, 1180), t, font=f, fill=YEL)
d.text((M, 1370), "Example numbers, not a real result", font=font("Regular", 24), fill=GREY)

# ---------- scene 3: win rate trap
S3c = chipL("WHY WIN RATE LIES")
S3h = head("7 small wins. 3 *big* losses.", 92)
def tiles(p):
    L = NL(); d = ImageDraw.Draw(L)
    vals = [100] * 7 + [-300] * 3
    order = [0, 1, 7, 2, 3, 8, 4, 5, 9, 6]
    for k, j in enumerate(order):
        q = ease(p * 10 - k)
        if q <= 0: continue
        v = vals[j]; x = M + (k % 5) * 186; y = 700 + (k // 5) * 200
        col = GREEN if v > 0 else RED
        d.rounded_rectangle((x, y, x + 166, y + 170), radius=26, fill=col + (int(60 * q),), outline=col + (int(255 * q),), width=4)
        t = ("+$" if v > 0 else "−$") + str(abs(v)); f = font("Black", 38)
        d.text((x + 83 - d.textlength(t, font=f) / 2, y + 62), t, font=f, fill=WHITE + (int(255 * q),))
    return L
S3n = sub("Win rate *70%.* Profit factor 700 ÷ 900 = *0.78.* It loses.", y=1150, size=48, color=WHITE)
S3x = NL(); ImageDraw.Draw(S3x).text((M, 1380), "Example numbers, not a real result", font=font("Regular", 24), fill=GREY)

# ---------- scene 4: viral setups
S4c = chipL("VIRAL SETUPS · OUR BACKTEST 2021–2026")
S4h = head("Below *1.00* = it loses money", 92)
gx0, gx1 = M + 330, W - M
def gxv(v): return gx0 + (gx1 - gx0) * (v - 0.6) / 0.6
ROWS = [("Inside-bar", 0.87, "0.87"), ("Sweep & reclaim", 1.00, "0.88–1.00"), ("15-min range close", 1.03, "1.03")]
def pfbars(p):
    L = NL(); d = ImageDraw.Draw(L)
    xb = gxv(1.0); d.line((xb, 700, xb, 1260), fill=GREY + (255,), width=3)
    t = "1.00"; f = font("Bold", 28); d.text((xb - d.textlength(t, font=f) / 2, 1270), t, font=f, fill=GREY)
    for i, (lab, v, s) in enumerate(ROWS):
        q = ease(p * 3 - i); y = 740 + i * 170
        d.text((M, y + 10), lab, font=font("Bold", 34), fill=WHITE)
        col = GREEN if v > 1.01 else (YEL if v >= 1.0 else RED)
        d.rounded_rectangle((gx0, y, gx0 + max(30, (gxv(v) - gx0) * q), y + 66), radius=18, fill=col + (255,))
        if q > 0.6:
            f = font("Black", 34); d.text((gx0 + 20, y + 14), s, font=f, fill=BG)
    return L
S4n = sub("Even the best, *1.03,* is barely above break-even.", y=1340, size=42, color=WHITE)

# ---------- scene 5: costs
S5c = chipL("THE COST TRAP")
S5h = head("Costs pull every profit factor *down*", 90)
def costs(p):
    L = NL(); d = ImageDraw.Draw(L); x0, x1 = M, W - M
    d.text((x0, 760), "Famous scalping setups, before costs", font=font("Bold", 34), fill=WHITE)
    d.rounded_rectangle((x0, 820, x1, 900), radius=20, fill=LINE + (255,))
    d.rounded_rectangle((x0, 820, x0 + (x1 - x0) * 0.6, 900), radius=20, fill=YEL + (255,))
    d.text((x0 + 24, 836), "about 1.0", font=font("Black", 38), fill=BG)
    d.text((x0, 960), "After spread + commission", font=font("Bold", 34), fill=WHITE)
    d.rounded_rectangle((x0, 1020, x1, 1100), radius=20, fill=LINE + (255,))
    w = (x1 - x0) * (0.6 - 0.12 * ease(p))
    d.rounded_rectangle((x0, 1020, x0 + w, 1100), radius=20, fill=RED + (255,))
    if p > 0.7: d.text((x0 + 24, 1036), "all lost", font=font("Black", 38), fill=WHITE)
    d.text((x0, 1130), "Bar lengths are illustrative · backtest 1-/5-min charts", font=font("Regular", 24), fill=GREY)
    return L
S5n = sub("Always ask: profit factor *after costs?*", y=1230, size=50, color=WHITE)

# ---------- scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "Before you trust a setup, ask for its *profit factor.*", font("Black", 84), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 960, W - M, 1130), radius=46, fill=YEL + (255,))
f = font("Black", 54); t = "Follow for honest strategy tests"; d.text(((W - d.textlength(t, font=f)) / 2, 1012), t, font=f, fill=BG)
d.rounded_rectangle((M, 1170, W - M, 1310), radius=46, outline=YEL + (255,), width=4)
f = font("Bold", 48); t = "Free strategy farm coming soon"; d.text(((W - d.textlength(t, font=f)) / 2, 1212), t, font=f, fill=WHITE)

FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 9.0), (9.0, 14.0), (14.0, 19.0), (19.0, 23.0), (23.0, 27.0)]
ev(0.1, "whoosh"); ev(0.6, "pop"); ev(2.2, "circle")
ev(4.0, "whoosh"); ev(4.3, "pop"); ev(5.0, "line"); ev(5.6, "line"); ev(6.8, "pop")
ev(9.0, "whoosh"); ev(9.3, "pop")
for k in range(10): ev(9.8 + k * 0.18, "pop")
ev(11.9, "pop")
ev(14.0, "whoosh"); ev(14.3, "pop"); ev(14.8, "line"); ev(15.5, "line"); ev(16.2, "line"); ev(16.4, "circle"); ev(17.2, "pop")
ev(19.0, "whoosh"); ev(19.3, "pop"); ev(19.8, "line"); ev(20.9, "pop")
ev(23.0, "whoosh"); ev(23.9, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
def circ_layer(x, y, r, p):
    L = NL(); ImageDraw.Draw(L).arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6); return L
def frame(t):
    im = BGI.copy().convert("RGBA")
    a = sa(t, *SC[0])
    if a > 0:
        z = 1 + 0.04 * t / 4
        ch = chart.copy(); ch.alpha_composite(rib)
        p = ease((t - 2.2) / 0.6)
        if p > 0:
            cx = pts[bigc][0]; cy = (fy(cs[bigc][0]) + fy(cs[bigc][3])) / 2; r = 60
            ImageDraw.Draw(ch).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.85); im = fade_layer(im, CHN, a)
        im = fade_layer(im, H1, a * ease(t / 0.3)); im = fade_layer(im, C1, a * ease((t - 0.6) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2c, a); im = fade_layer(im, S2h, a)
        im = fade_layer(im, formula(ease((t - 5.0) / 1.2) * 1.3), a)
        im = fade_layer(im, S2r, a * ease((t - 6.8) / 0.4))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3c, a); im = fade_layer(im, S3h, a)
        im = fade_layer(im, tiles((t - 9.8) / 1.8), a)
        im = fade_layer(im, S3n, a * ease((t - 11.9) / 0.4)); im = fade_layer(im, S3x, a)
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4c, a); im = fade_layer(im, S4h, a)
        im = fade_layer(im, pfbars(min(1, max(0, (t - 14.8) / 2.1))), a)
        p = ease((t - 16.4) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(gxv(1.0), 1290, 46, p), a)
        im = fade_layer(im, S4n, a * ease((t - 17.2) / 0.4))
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5c, a); im = fade_layer(im, S5h, a)
        im = fade_layer(im, costs(ease((t - 19.8) / 1.2)), a)
        im = fade_layer(im, S5n, a * ease((t - 20.9) / 0.4))
    a = ease((t - SC[5][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S6, a); im = fade_layer(im, S6b, a * ease((t - 23.9) / 0.4))
    im.alpha_composite(FOOT)
    return im.convert("RGB")
if __name__ == "__main__":
    if len(sys.argv) > 2:
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"{OUT}/_f{tt}.png")
        sys.exit()
    sr = 44100; n = int(sr * DUR); tt = np.arange(n) / sr; mus = np.zeros(n)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]]
    seg = DUR / 6
    for k in range(6):
        c = chords[k % 4]; s0 = int(k * seg * sr); s1 = min(n, int((k + 1) * seg * sr + sr)); tl = np.arange(s1 - s0) / sr
        env = np.minimum(1, tl / 1.2) * np.minimum(1, (tl[-1] - tl) / 1.2 + 0.001)
        for fq in c: mus[s0:s1] += env * (np.sin(2 * np.pi * fq * tl) + 0.3 * np.sin(2 * np.pi * fq * 2 * tl)) * 0.05
    for b in np.arange(0, DUR, 60 / 78):
        s0 = int(b * sr); tl = np.arange(min(int(.25 * sr), n - s0)) / sr
        mus[s0:s0 + len(tl)] += np.sin(2 * np.pi * 55 * tl) * np.exp(-tl * 18) * 0.12
    sfx = np.zeros(n); rng = np.random.default_rng(3)
    for t0, k in events:
        s0 = int(t0 * sr)
        if k == "pop":
            L = int(.12 * sr); tl = np.arange(L) / sr; sig = np.sin(2 * np.pi * (900 - 2500 * tl) * tl) * np.exp(-tl * 45) * .18
        elif k in ("circle", "line"):
            L = int(.6 * sr); tl = np.arange(L) / sr; sig = np.sin(2 * np.pi * (600 + 500 * tl) * tl) * np.exp(-tl * 6) * .06
        else:
            L = int(.5 * sr); tl = np.arange(L) / sr; nz = np.convolve(rng.standard_normal(L), np.ones(30) / 30, mode="same")
            sig = nz * np.sin(np.pi * tl / tl[-1]) ** 2 * .25
        e = min(n, s0 + L); sfx[s0:e] += sig[:e - s0]
    mix = (mus + sfx) * np.minimum(1, (DUR - tt) / 1.5); mix = mix / np.max(np.abs(mix)) * .5
    with wave.open(f"{OUT}/_audio.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", f"{OUT}/_audio.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", f"{OUT}/reel.mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
