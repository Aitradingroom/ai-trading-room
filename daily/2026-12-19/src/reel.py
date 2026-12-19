import sys, subprocess, wave
import numpy as np
sys.path.insert(0, "/home/claude/work")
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
DUR = 27.0
# scene 1: hook over generic illustrative chart
cs = candles(70, seed=23, drift=0.08)
chart = NL(); dc = ImageDraw.Draw(chart)
box = (M, 1000, W - M, 1500)
for gy_ in range(box[1], box[3], 80): dc.line((box[0], gy_, box[2], gy_), fill=(30, 35, 42, 255))
pts, fy, sx = draw_candles(dc, box, cs)
rib = NL(); dr = ImageDraw.Draw(rib)
ma = np.convolve([p[1] for p in pts], np.ones(8) / 8, mode="valid")
mp = [(pts[i + 7][0], ma[i]) for i in range(len(ma))]
for i in range(len(mp) - 1):
    col = (38, 214, 128, 70) if mp[i + 1][1] <= mp[i][1] else (240, 72, 72, 70)
    (x0, y0), (x1, y1) = mp[i], mp[i + 1]
    dr.polygon([(x0, y0 - 22), (x1, y1 - 22), (x1, y1 + 22), (x0, y0 + 22)], fill=col)
rib = rib.filter(ImageFilter.GaussianBlur(6))
H1 = NL(); d = ImageDraw.Draw(H1)
draw_rich(d, (M, 320), "Meet *AITR V3*", font("Black", 100), W - 2 * M)
d.text((M, 450), "2.81%", font=font("Black", 230), fill=YEL)
d.text((M, 720), "max drawdown with the funded layer", font=font("Bold", 46), fill=WHITE)
CH1 = NL(); chip(ImageDraw.Draw(CH1), (M, 810), "MT5 BACKTEST 2021–2026", font("Bold", 30))
CH1b = NL(); chip(ImageDraw.Draw(CH1b), (M, 885), "ILLUSTRATIVE CHART, NOT ROBOT TRADES", font("Bold", 24), fg=WHITE, bg=(60, 64, 72))
# scene 2: net profit counter
S2h = NL(); draw_rich(ImageDraw.Draw(S2h), (M, 330), "Net profit from a *$25,000* start", font("Black", 88), W - 2 * M)
S2t = NL(); d = ImageDraw.Draw(S2t)
d.text((M, 1010), "Jan 2021 – Dec 2026 · Alpari data", font=font("SemiBold", 40), fill=GREY)
d.text((M, 1065), "Stop loss on every trade. No martingale, no grid.", font=font("SemiBold", 40), fill=GREY)
def counter(v):
    L = NL(); d = ImageDraw.Draw(L); t = f"+${int(v):,}"
    f = font("Black", 150); d.text(((W - d.textlength(t, font=f)) / 2, 730), t, font=f, fill=GREEN); return L
# scene 3: drawdown bars vs 6%
S3h = NL(); draw_rich(ImageDraw.Draw(S3h), (M, 330), "Max drawdown vs a *6%* prop limit", font("Black", 88), W - 2 * M)
gx0, gx1 = M, W - M - 40
fx = lambda v: gx0 + (gx1 - gx0) * v / 6.0
BARS = [("Standard", 4.20, 780), ("With funded weekend/news layer", 2.81, 1000)]
GA = NL(); d = ImageDraw.Draw(GA)
for lab, v, y in BARS:
    d.text((gx0, y - 60), lab, font=font("Bold", 38), fill=WHITE)
    d.rounded_rectangle((gx0, y, gx1, y + 80), radius=16, fill=LINE + (255,))
d.line((gx1, 700, gx1, 1110), fill=RED + (255,), width=6)
t = "6% limit"; d.text((gx1 - d.textlength(t, font=font("Bold", 34)), 1125), t, font=font("Bold", 34), fill=RED)
def ddbars(p, circ):
    L = NL(); d = ImageDraw.Draw(L)
    for lab, v, y in BARS:
        xe = fx(v * p); d.rounded_rectangle((gx0, y, max(gx0 + 32, xe), y + 80), radius=16, fill=(YEL if v < 3 else (200, 150, 20)) + (255,))
        t = f"{v * p:.2f}%"; d.text((xe + 85, y + 14), t, font=font("Black", 48), fill=WHITE)
    if circ > 0:
        xe = fx(2.81); r = 54; d.arc((xe - r, 1040 - r, xe + r, 1040 + r), -90, -90 + 360 * circ, fill=YEL + (255,), width=6)
    return L
S3n = NL(); d = ImageDraw.Draw(S3n)
d.text((M, 1260), "Backtest max drawdown, 2021–2026.", font=font("SemiBold", 38), fill=GREY)
# scene 4: prop sim
S4h = NL(); draw_rich(ImageDraw.Draw(S4h), (M, 330), "Prop challenge *simulation*", font("Black", 92), W - 2 * M)
S4a = NL(); d = ImageDraw.Draw(S4a)
d.text((M, 620), "100%", font=font("Black", 240), fill=YEL)
d.text((M, 890), "of 69 monthly starts passed", font=font("Bold", 48), fill=WHITE)
S4b = NL(); d = ImageDraw.Draw(S4b)
d.rounded_rectangle((M, 1010, W - M, 1170), radius=30, fill=CARD + (255,), outline=LINE + (255,), width=3)
d.text((M + 40, 1035), "37", font=font("Black", 96), fill=WHITE)
d.text((M + 200, 1050), "median trading days", font=font("Bold", 44), fill=WHITE)
d.text((M + 200, 1105), "to reach the 10% target", font=font("SemiBold", 34), fill=GREY)
d.text((M, 1220), "Simulated rules: 3% daily / 6% max loss / 10% target,", font=font("Regular", 30), fill=GREY)
d.text((M, 1262), "no time limit. A simulation, not live results.", font=font("Regular", 30), fill=GREY)
# scene 5: honest part
S5h = NL(); draw_rich(ImageDraw.Draw(S5h), (M, 330), "The *honest* part", font("Black", 96), W - 2 * M)
HON = ["Out-of-sample check, Jul–Dec 2020 (before the test period): *+8.3%*",
       "Position size shrinks automatically near the prop loss limit.",
       "It still has *losing weeks* and drawdowns."]
hon = []
yy = 620
for it in HON:
    L = NL(); d = ImageDraw.Draw(L)
    hh = text_h(d, it, font("SemiBold", 46), W - 2 * M - 70)
    d.rounded_rectangle((M - 10, yy - 20, W - M + 10, yy + hh + 20), radius=26, fill=CARD + (255,))
    d.ellipse((M + 15, yy + 14, M + 39, yy + 38), fill=YEL + (255,))
    draw_rich(d, (M + 65, yy), it, font("SemiBold", 46), W - 2 * M - 90)
    hon.append(L); yy += hh + 80
# scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "Rent *AITR V3* for your MT5 account", font("Black", 92), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 1000, W - M, 1190), radius=46, fill=YEL + (255,))
f = font("Black", 76); t = "DM us ROBOT"; d.text(((W - d.textlength(t, font=f)) / 2, 1048), t, font=f, fill=BG)
t2 = "to rent it · V1, V2 and V4 also available"; d.text(((W - d.textlength(t2, font=font("SemiBold", 38))) / 2, 1230), t2, font=font("SemiBold", 38), fill=GREY)
FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
d.text((M, 1600), "MT5 Strategy Tester backtest 2021–2026, $25,000 start.", font=font("Regular", 24), fill=DIM)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 9.0), (9.0, 14.0), (14.0, 19.0), (19.0, 23.5), (23.5, 27.0)]
ev(0.1, "whoosh"); ev(0.3, "pop"); ev(0.9, "pop"); ev(1.3, "pop"); ev(2.0, "circle")
ev(4.0, "whoosh"); ev(4.6, "line"); ev(6.8, "pop")
ev(9.0, "whoosh"); ev(9.5, "pop"); ev(10.0, "line"); ev(12.0, "circle")
ev(14.0, "whoosh"); ev(14.6, "pop"); ev(16.0, "pop")
ev(19.0, "whoosh"); [ev(19.6 + i * 0.9, "pop") for i in range(3)]
ev(23.5, "whoosh"); ev(24.3, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
cx, cy = pts[62]
def frame(t):
    im = BGI.copy().convert("RGBA")
    a = sa(t, *SC[0])
    if a > 0:
        z = 1 + 0.04 * t / 4
        ch = chart.copy(); ch.alpha_composite(rib)
        p = ease((t - 2.0) / 0.6)
        if p > 0:
            r = 48; ImageDraw.Draw(ch).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.6)
        im = fade_layer(im, H1, a * ease(t / 0.3))
        im = fade_layer(im, CH1, a * ease((t - 0.9) / 0.3)); im = fade_layer(im, CH1b, a * ease((t - 1.3) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2h, a)
        im = fade_layer(im, counter(102090 * ease((t - 4.6) / 2.2)), a * ease((t - 4.6) / 0.3))
        im = fade_layer(im, S2t, a * ease((t - 6.8) / 0.4))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3h, a); im = fade_layer(im, GA, a * ease((t - 9.5) / 0.4))
        im = fade_layer(im, ddbars(ease((t - 10.0) / 1.5), ease((t - 12.0) / 0.6)), a * ease((t - 10.0) / 0.2))
        im = fade_layer(im, S3n, a * ease((t - 12.0) / 0.4))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4h, a); im = fade_layer(im, S4a, a * ease((t - 14.6) / 0.4))
        im = fade_layer(im, S4b, a * ease((t - 16.0) / 0.4))
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5h, a)
        for i, L in enumerate(hon): im = fade_layer(im, L, a * ease((t - 19.6 - i * 0.9) / 0.35))
    a = ease((t - SC[5][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S6, a); im = fade_layer(im, S6b, a * ease((t - 24.3) / 0.4))
    im.alpha_composite(FOOT)
    return im.convert("RGB")
if __name__ == "__main__":
    if len(sys.argv) > 2:
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"{OUT}/_f{tt}.png")
        sys.exit()
    sr = 44100; n = int(sr * DUR); tt = np.arange(n) / sr; mus = np.zeros(n)
    chords = [[196, 246.9, 293.7], [164.8, 196, 246.9], [174.6, 220, 261.6], [220, 261.6, 329.6]]
    seg = DUR / 6
    for k in range(6):
        c = chords[k % 4]; s0 = int(k * seg * sr); s1 = min(n, int((k + 1) * seg * sr + sr)); tl = np.arange(s1 - s0) / sr
        env = np.minimum(1, tl / 1.2) * np.minimum(1, (tl[-1] - tl) / 1.2 + 0.001)
        for fq in c: mus[s0:s1] += env * (np.sin(2 * np.pi * fq * tl) + 0.3 * np.sin(2 * np.pi * fq * 2 * tl)) * 0.05
    for b in np.arange(0, DUR, 60 / 80):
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
