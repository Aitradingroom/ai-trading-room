import sys, os, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 26.0; M = 80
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

# ---------- scene 1: hook over chart
cs = candles(70, seed=31, drift=0.08)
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
H1 = head("Your backtest made money. Was it *luck?*", 96)
C1 = chipL("THE RANDOM-ENTRY TEST, EXPLAINED", y=720)
entries = [12, 27, 41, 55]
def markers(p):
    L = NL(); d = ImageDraw.Draw(L)
    for k, i in enumerate(entries):
        q = ease(p * len(entries) - k)
        if q <= 0: continue
        x, y = pts[i]; r = 14 * q
        d.polygon([(x, y + 30), (x - r, y + 30 + 1.6 * r), (x + r, y + 30 + 1.6 * r)], fill=YEL + (255,))
    return L

# ---------- scene 2: your strategy line
S2c = chipL("STEP 1")
S2h = head("Run your rule. Note its *result.*", 88)
S2t = sub("Same costs, same exits, same number of trades.", y=600)
gbox = (M + 40, 820, W - M - 20, 1400)
def eq_curve(seed, drift, n=80):
    r = np.random.default_rng(seed); s = np.cumsum(r.normal(drift, 1.0, n)); return np.concatenate([[0], s])
def map_curve(c, lo=-14, hi=26):
    x0, y0, x1, y1 = gbox
    return [(x0 + (x1 - x0) * i / (len(c) - 1), y1 - (v - lo) / (hi - lo) * (y1 - y0)) for i, v in enumerate(c)]
AX = NL(); d = ImageDraw.Draw(AX)
x0, y0, x1, y1 = gbox
d.line((x0, y0, x0, y1), fill=LINE + (255,), width=3); d.line((x0, y1, x1, y1), fill=LINE + (255,), width=3)
zy = map_curve([0, 0])[0][1]
for xx in range(int(x0), int(x1), 24): d.line((xx, zy, xx + 12, zy), fill=(70, 76, 86, 255), width=2)
d.text((x0, y1 + 16), "trades →", font=font("SemiBold", 26), fill=GREY)
d.text((x0, 1480), "Illustration of the method, not real results", font=font("Regular", 24), fill=GREY)
strat = map_curve(eq_curve(5, 0.28))
def poly(curve, p, col, w):
    L = NL(); d = ImageDraw.Draw(L)
    k = max(2, int(len(curve) * p)); d.line(curve[:k], fill=col, width=w, joint="curve"); return L

# ---------- scene 3: 100 random twins
S3c = chipL("STEP 2")
S3h = head("Now enter at *random.* 100 times.", 88)
S3t = sub("If random entries do as well, the entry rule is not the edge.", y=600)
rand_curves = [map_curve(eq_curve(100 + i, 0.02 + 0.10 * ((i * 37) % 100) / 100)) for i in range(100)]
RANDL = NL(); d = ImageDraw.Draw(RANDL)
for c in rand_curves: d.line(c, fill=(120, 126, 138, 70), width=2)
_m = Image.new('L', (W, H), 0); ImageDraw.Draw(_m).rectangle(gbox, fill=255)
RANDL.putalpha(Image.fromarray(np.minimum(np.asarray(RANDL.split()[3]), np.asarray(_m))))
LBL_S = NL(); chip(ImageDraw.Draw(LBL_S), (W - M - 300, 760), "YOUR RULE", font("Bold", 28))
LBL_R = NL(); chip(ImageDraw.Draw(LBL_R), (x0 + 30, 1330), "100 RANDOM TWINS", font("Bold", 26), fg=WHITE, bg=(60, 64, 72))

# ---------- scene 4: 95 of 100 bar
S4c = chipL("OUR FARM'S BAR")
S4h = head("Beat random in at least *95 of 100*", 88)
S4t = sub("Only then can a test earn grade A or B.", y=600)
def dots(p):
    L = NL(); d = ImageDraw.Draw(L); r = 30; gap = 14
    gx = (W - (10 * 2 * r + 9 * gap)) / 2; gy = 820
    n = int(100 * p)
    for i in range(100):
        cx = gx + (i % 10) * (2 * r + gap) + r; cy = gy + (i // 10) * (2 * r + gap) + r
        col = (GREEN if i < 95 else RED) if i < n else (40, 44, 52)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (255,))
    return L

# ---------- scene 5: farm result
S5c = chipL("STRATEGY FARM · BACKTEST")
S5h = head("We ran this on every test", 88)
def counter(v):
    L = NL(); d = ImageDraw.Draw(L)
    t = f"{int(v):,}"; f = font("Black", 170); d.text(((W - d.textlength(t, font=f)) / 2, 720), t, font=f, fill=YEL)
    t = "strategy tests, costs included"; f2 = font("SemiBold", 40); d.text(((W - d.textlength(t, font=f2)) / 2, 930), t, font=f2, fill=GREY)
    return L
S5r = NL(); d = ImageDraw.Draw(S5r)
d.rounded_rectangle((M, 1080, W - M, 1290), radius=36, fill=CARD + (255,), outline=YEL + (255,), width=3)
t = "Only 54 made A or B"; f = font("Black", 72); d.text(((W - d.textlength(t, font=f)) / 2, 1120), t, font=f, fill=WHITE)
t = "16 grade A · 38 grade B"; f = font("SemiBold", 36); d.text(((W - d.textlength(t, font=f)) / 2, 1220), t, font=f, fill=GREY)
S5n = sub("Even those have drawdowns and losing years.", y=1340, size=38, color=WHITE)

# ---------- scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "Most edges are *luck.* We test them so you can see.", font("Black", 84), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 960, W - M, 1130), radius=46, fill=YEL + (255,))
f = font("Black", 54); t = "Follow for honest strategy tests"; d.text(((W - d.textlength(t, font=f)) / 2, 1012), t, font=f, fill=BG)
d.rounded_rectangle((M, 1170, W - M, 1310), radius=46, outline=YEL + (255,), width=4)
f = font("Bold", 48); t = "Free strategy farm coming soon"; d.text(((W - d.textlength(t, font=f)) / 2, 1212), t, font=f, fill=WHITE)

FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 8.0), (8.0, 13.0), (13.0, 17.5), (17.5, 22.0), (22.0, 26.0)]
ev(0.1, "whoosh"); ev(0.5, "pop"); [ev(1.3 + k * 0.3, "pop") for k in range(4)]; ev(2.6, "circle")
ev(4.0, "whoosh"); ev(4.3, "pop"); ev(4.8, "pop"); ev(5.4, "line"); ev(7.0, "pop")
ev(8.0, "whoosh"); ev(8.3, "pop"); ev(8.8, "pop"); ev(9.3, "line"); ev(11.0, "circle"); ev(11.3, "pop")
ev(13.0, "whoosh"); ev(13.3, "pop"); ev(13.8, "pop"); ev(14.2, "line"); ev(16.0, "circle")
ev(17.5, "whoosh"); ev(17.8, "pop"); ev(18.2, "line"); ev(19.6, "pop"); ev(20.4, "pop")
ev(22.0, "whoosh"); ev(22.9, "pop"); ev(23.3, "pop")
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
        ch = chart.copy(); ch.alpha_composite(rib); ch.alpha_composite(markers(ease((t - 1.3) / 1.2)))
        p = ease((t - 2.6) / 0.6)
        if p > 0:
            cx, cy = pts[entries[-1]]; r = 50
            ImageDraw.Draw(ch).arc((cx - r, cy - r + 40, cx + r, cy + r + 40), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.85); im = fade_layer(im, CHN, a)
        im = fade_layer(im, H1, a * ease(t / 0.3)); im = fade_layer(im, C1, a * ease((t - 0.5) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2c, a); im = fade_layer(im, S2h, a); im = fade_layer(im, S2t, a * ease((t - 4.8) / 0.4))
        im = fade_layer(im, AX, a)
        im = fade_layer(im, poly(strat, ease((t - 5.4) / 1.6), YEL + (255,), 7), a)
        im = fade_layer(im, LBL_S, a * ease((t - 7.0) / 0.3))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3c, a); im = fade_layer(im, S3h, a); im = fade_layer(im, S3t, a * ease((t - 8.8) / 0.4))
        im = fade_layer(im, AX, a)
        im = fade_layer(im, RANDL, a * ease((t - 9.3) / 1.5))
        im = fade_layer(im, poly(strat, 1, YEL + (255,), 7), a); im = fade_layer(im, LBL_S, a)
        p = ease((t - 11.0) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(*strat[-1], 46, p), a)
        im = fade_layer(im, LBL_R, a * ease((t - 11.3) / 0.3))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4c, a); im = fade_layer(im, S4h, a); im = fade_layer(im, S4t, a * ease((t - 13.8) / 0.4))
        im = fade_layer(im, dots(ease((t - 14.2) / 1.6)), a)
        p = ease((t - 16.0) / 0.6)
        if p > 0:
            r = 30; gap = 14; gx = (W - (10 * 2 * r + 9 * gap)) / 2
            im = fade_layer(im, circ_layer(gx + 7 * (2 * r + gap) + r, 820 + 9 * (2 * r + gap) + r, 220 if False else 80, p), a)
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5c, a); im = fade_layer(im, S5h, a)
        im = fade_layer(im, counter(13433 * ease((t - 18.2) / 1.3)), a * ease((t - 17.8) / 0.3))
        im = fade_layer(im, S5r, a * ease((t - 19.6) / 0.4)); im = fade_layer(im, S5n, a * ease((t - 20.4) / 0.4))
    a = ease((t - SC[5][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S6, a); im = fade_layer(im, S6b, a * ease((t - 22.9) / 0.4))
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
