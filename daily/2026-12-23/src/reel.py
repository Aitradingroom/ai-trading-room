import sys, os, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 26.5; M = 80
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


# ---------- scene 1: hook chart with night bands
cs = candles(72, seed=44, drift=0.05)
chart = NL(); dc = ImageDraw.Draw(chart)
box = (M, 900, W - M, 1460)
sxx = (box[2] - box[0]) / len(cs)
nights = [11, 29, 47, 63]
for k in nights:
    dc.rectangle((box[0] + sxx * (k - 1.5), box[1] - 20, box[0] + sxx * (k + .5), box[3] + 20), fill=(28, 34, 60, 255))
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
CHN = NL(); ImageDraw.Draw(CHN).text((M, 1480), "Illustrative chart · blue = overnight", font=font("Regular", 24), fill=GREY)
H1 = head("Viral claim: the money is made *overnight.*", 96)
C1 = chipL("VIRAL CLAIM vs BACKTEST", y=720)

# ---------- scene 2: the idea
S2c = chipL("THE CLAIM")
S2h = head("Buy at the *close.* Sell at the next open.", 88)
S2t = sub("Hold through the night, catch the gap.", y=600)
def idea(p):
    L = NL(); d = ImageDraw.Draw(L)
    d.rectangle((420, 680, 660, 1380), fill=(28, 34, 60, 255))
    d.text((470, 1395), "NIGHT", font=font("Bold", 30), fill=(140, 150, 200, 255))
    # day 1 candle
    d.line((300, 900, 300, 1260), fill=GREEN + (255,), width=4); d.rectangle((260, 960, 340, 1200), fill=GREEN + (255,))
    # day 2 candle gap up
    q = ease(p)
    if q > 0:
        d.line((780, 690, 780, 930), fill=GREEN + (int(255 * q),), width=4); d.rectangle((740, 730, 820, 900), fill=GREEN + (int(255 * q),))
        d.line((340, 960, 740, 900), fill=YEL + (int(255 * q),), width=4)
    return L
LB1 = NL(); chip(ImageDraw.Draw(LB1), (170, 1290), "BUY CLOSE", font("Bold", 28))
LB2 = NL(); chip(ImageDraw.Draw(LB2), (680, 950), "SELL OPEN", font("Bold", 28))
CHN2 = NL(); ImageDraw.Draw(CHN2).text((M, 1480), "Illustration of the idea", font=font("Regular", 24), fill=GREY)

# ---------- scene 3: PF counter
S3c = chipL("OUR BACKTEST · 2021–2026")
S3h = head("We tested it. *Costs included.*", 88)
def pf(v):
    L = NL(); d = ImageDraw.Draw(L)
    t = f"{v:.2f}"; f = font("Black", 220); d.text(((W - d.textlength(t, font=f)) / 2, 700), t, font=f, fill=YEL)
    t = "profit factor"; f2 = font("SemiBold", 44); d.text(((W - d.textlength(t, font=f2)) / 2, 960), t, font=f2, fill=GREY)
    return L
GAUGE = NL(); d = ImageDraw.Draw(GAUGE)
gx0, gx1, gy = M + 40, W - M - 40, 1180
d.rounded_rectangle((gx0, gy, gx1, gy + 30), radius=15, fill=LINE + (255,))
def gxv(v): return gx0 + (gx1 - gx0) * (v - 0.8) / 0.6
d.rounded_rectangle((gx0, gy, gxv(1.0), gy + 30), radius=15, fill=(120, 40, 40, 255))
d.rounded_rectangle((gxv(1.0), gy, gx1, gy + 30), radius=15, fill=(24, 110, 70, 255))
for v, lab in [(0.8, "0.8"), (1.0, "1.0 = break-even"), (1.4, "1.4")]:
    f = font("SemiBold", 26); tw = d.textlength(lab, font=f); x = min(max(gxv(v) - tw / 2, gx0), gx1 - tw)
    d.text((x, gy + 50), lab, font=f, fill=GREY)
def marker(p):
    L = NL(); d = ImageDraw.Draw(L); x = gxv(0.8 + 0.21 * p)
    d.polygon([(x, gy - 6), (x - 18, gy - 40), (x + 18, gy - 40)], fill=YEL + (255,)); return L
S3n = sub("Barely above break-even.", y=1320, size=44, color=WHITE)

# ---------- scene 4: swap ate it
S4c = chipL("WHY IT FAILED")
S4h = head("The *swap* ate the edge.", 92)
S4t = sub("Holding overnight costs a financing fee (swap) every night.", y=600)
def bars(p):
    L = NL(); d = ImageDraw.Draw(L)
    x0, x1 = M, W - M
    d.text((x0, 760), "Gap edge before overnight costs", font=font("Bold", 34), fill=WHITE)
    d.rounded_rectangle((x0, 820, x1, 900), radius=20, fill=LINE + (255,))
    d.rounded_rectangle((x0, 820, x0 + (x1 - x0) * 0.55, 900), radius=20, fill=GREEN + (255,))
    d.text((x0, 960), "After swap, every night", font=font("Bold", 34), fill=WHITE)
    d.rounded_rectangle((x0, 1020, x1, 1100), radius=20, fill=LINE + (255,))
    w = (x1 - x0) * (0.55 - 0.53 * ease(p))
    d.rounded_rectangle((x0, 1020, x0 + max(24, w), 1100), radius=20, fill=YEL + (255,))
    d.text((x0, 1140), "Illustration, not to scale", font=font("Regular", 24), fill=GREY)
    return L
S4n = sub("What is left: profit factor *1.01.*", y=1230, size=48, color=WHITE)

# ---------- scene 5: lesson
S5c = chipL("THE LESSON")
S5h = head("An edge smaller than its costs is *not* an edge.", 88)
CHK = NL(); d = ImageDraw.Draw(CHK)
for i, (k, t) in enumerate([("Spread", "paid on every entry"), ("Commission", "paid on every trade"), ("Swap", "paid on every night held")]):
    y = 820 + i * 150
    d.rounded_rectangle((M, y, W - M, y + 120), radius=28, fill=CARD + (255,), outline=LINE + (255,), width=2)
    d.text((M + 40, y + 36), k, font=font("Black", 44), fill=YEL)
    d.text((M + 380, y + 44), t, font=font("SemiBold", 34), fill=WHITE)
def chks(p):
    L = NL(); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, W, 820 + 450 * ease(p)), fill=255)
    L.paste(CHK, (0, 0), Image.fromarray(np.minimum(np.asarray(CHK.split()[3]), np.asarray(m)))); return L

# ---------- scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "We test viral claims *after costs.* Every time.", font("Black", 84), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 960, W - M, 1130), radius=46, fill=YEL + (255,))
f = font("Black", 54); t = "Follow for honest strategy tests"; d.text(((W - d.textlength(t, font=f)) / 2, 1012), t, font=f, fill=BG)
d.rounded_rectangle((M, 1170, W - M, 1310), radius=46, outline=YEL + (255,), width=4)
f = font("Bold", 48); t = "Free strategy farm coming soon"; d.text(((W - d.textlength(t, font=f)) / 2, 1212), t, font=f, fill=WHITE)

FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 8.5), (8.5, 13.0), (13.0, 18.0), (18.0, 22.5), (22.5, 26.5)]
ev(0.1, "whoosh"); ev(0.5, "pop"); ev(2.4, "circle")
ev(4.0, "whoosh"); ev(4.3, "pop"); ev(4.8, "pop"); ev(5.4, "line"); ev(6.4, "pop"); ev(6.8, "pop")
ev(8.5, "whoosh"); ev(8.8, "pop"); ev(9.2, "line"); ev(10.6, "circle"); ev(11.4, "pop")
ev(13.0, "whoosh"); ev(13.3, "pop"); ev(13.8, "pop"); ev(14.4, "line"); ev(16.4, "pop")
ev(18.0, "whoosh"); ev(18.3, "pop"); ev(18.9, "line"); ev(19.4, "pop"); ev(19.9, "pop")
ev(22.5, "whoosh"); ev(23.4, "pop"); ev(23.8, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
def circ_layer(x, y, r, p):
    L = NL(); ImageDraw.Draw(L).arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6); return L
gapc = nights[2] + 1
def frame(t):
    im = BGI.copy().convert("RGBA")
    a = sa(t, *SC[0])
    if a > 0:
        z = 1 + 0.04 * t / 4
        ch = chart.copy(); ch.alpha_composite(rib)
        p = ease((t - 2.4) / 0.6)
        if p > 0:
            cx, cy = pts[gapc]; r = 56
            ImageDraw.Draw(ch).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.85); im = fade_layer(im, CHN, a)
        im = fade_layer(im, H1, a * ease(t / 0.3)); im = fade_layer(im, C1, a * ease((t - 0.5) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2c, a); im = fade_layer(im, S2h, a); im = fade_layer(im, S2t, a * ease((t - 4.8) / 0.4))
        im = fade_layer(im, idea(ease((t - 5.4) / 0.8)), a); im = fade_layer(im, CHN2, a)
        im = fade_layer(im, LB1, a * ease((t - 6.4) / 0.3)); im = fade_layer(im, LB2, a * ease((t - 6.8) / 0.3))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3c, a); im = fade_layer(im, S3h, a)
        im = fade_layer(im, pf(1.01 * ease((t - 9.2) / 1.4)), a * ease((t - 8.8) / 0.3))
        im = fade_layer(im, GAUGE, a); im = fade_layer(im, marker(ease((t - 9.2) / 1.4)), a)
        p = ease((t - 10.6) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(W / 2, 840, 270, p), a)
        im = fade_layer(im, S3n, a * ease((t - 11.4) / 0.4))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4c, a); im = fade_layer(im, S4h, a); im = fade_layer(im, S4t, a * ease((t - 13.8) / 0.4))
        im = fade_layer(im, bars(ease((t - 14.4) / 1.8)), a)
        im = fade_layer(im, S4n, a * ease((t - 16.4) / 0.4))
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5c, a); im = fade_layer(im, S5h, a)
        im = fade_layer(im, chks(ease((t - 18.9) / 1.2)), a)
    a = ease((t - SC[5][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S6, a); im = fade_layer(im, S6b, a * ease((t - 23.4) / 0.4))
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
