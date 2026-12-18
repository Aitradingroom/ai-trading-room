import sys, subprocess, wave
import numpy as np
sys.path.insert(0, "/home/claude/work")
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
# scene 1: hook over generic chart
cs = candles(70, seed=41, drift=0.0)
chart = NL(); dc = ImageDraw.Draw(chart)
box = (M, 920, W - M, 1480)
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
H1 = NL(); draw_rich(ImageDraw.Draw(H1), (M, 330), "4 famous scalping setups. *All lost* after costs.", font("Black", 96), W - 2 * M)
CH1 = NL(); chip(ImageDraw.Draw(CH1), (M, 720), "1- & 5-MINUTE CHARTS", font("Bold", 32))
CH1b = NL(); chip(ImageDraw.Draw(CH1b), (M, 800), "OUR MT5 BACKTESTS 2021–2026", font("Bold", 28), fg=WHITE, bg=(60, 64, 72))
# scene 2: the setups
S2h = NL(); draw_rich(ImageDraw.Draw(S2h), (M, 330), "The setups *everyone* shares", font("Black", 88), W - 2 * M)
names = ["Holy Grail", "Al Brooks H2 / L2", "Turtle Soup", "Volman-style block breaks"]
cards = []
for i, n_ in enumerate(names):
    L = NL(); d = ImageDraw.Draw(L); y = 620 + i * 190
    d.rounded_rectangle((M, y, W - M, y + 160), radius=28, fill=CARD + (255,))
    d.ellipse((M + 36, y + 45, M + 106, y + 115), fill=YEL + (255,))
    f = font("Black", 42); k = str(i + 1); d.text((M + 71 - d.textlength(k, font=f) / 2, y + 55), k, font=f, fill=BG)
    d.text((M + 140, y + 50), n_, font=font("Bold", 52), fill=WHITE)
    cards.append(L)
# scene 3/4: profit factor gauge
S3h = NL(); draw_rich(ImageDraw.Draw(S3h), (M, 330), "Before costs: profit factor about *1.0*", font("Black", 84), W - 2 * M)
S3t = NL(); draw_rich(ImageDraw.Draw(S3t), (M, 560), "1.0 = the wins only just pay for the losses. A coin flip.", font("SemiBold", 44), W - 2 * M, color=GREY)
S4h = NL(); draw_rich(ImageDraw.Draw(S4h), (M, 330), "Then add *spread + commission*", font("Black", 88), W - 2 * M)
S4t = NL(); draw_rich(ImageDraw.Draw(S4t), (M, 560), "On 1-minute trades, costs eat a big part of every small win.", font("SemiBold", 44), W - 2 * M, color=GREY)
gx0, gx1, gy = M, W - M, 1000
GA = NL(); d = ImageDraw.Draw(GA)
d.rounded_rectangle((gx0, gy, gx1, gy + 80), radius=16, fill=LINE + (255,))
x1 = gx0 + (gx1 - gx0) * 1.0 / 1.5
d.line((x1, gy - 30, x1, gy + 110), fill=WHITE + (255,), width=5)
t = "1.0 break-even"; d.text((x1 - d.textlength(t, font=font("Bold", 32)) / 2, gy - 80), t, font=font("Bold", 32), fill=WHITE)
d.text((gx0, gy + 110), "0", font=font("Bold", 30), fill=GREY)
t = "1.5"; d.text((gx1 - d.textlength(t, font=font("Bold", 30)), gy + 110), t, font=font("Bold", 30), fill=GREY)
S4n = NL(); d = ImageDraw.Draw(S4n)
d.text((M, 1230), "ALL 4 LOST", font=font("Black", 130), fill=RED)
d.text((M, 1390), "after costs, in our backtests", font=font("Bold", 42), fill=WHITE)
d.text((M, 1450), "Bar length after costs: illustration only", font=font("Regular", 26), fill=GREY)
# scene 5: lesson
S5h = NL(); draw_rich(ImageDraw.Draw(S5h), (M, 330), "Our robots are built only from edges that *survived* testing", font("Black", 80), W - 2 * M)
rob = []
for i, n_ in enumerate(["AITR V1", "AITR V2", "AITR V3", "AITR V4"]):
    L = NL(); d = ImageDraw.Draw(L); x = M + (i % 2) * 470; y = 820 + (i // 2) * 170
    d.rounded_rectangle((x, y, x + 440, y + 140), radius=28, fill=CARD + (255,), outline=YEL + (255,), width=3)
    f = font("Black", 56); d.text((x + 220 - d.textlength(n_, font=f) / 2, y + 38), n_, font=f, fill=WHITE)
    rob.append(L)
S5n = NL(); d = ImageDraw.Draw(S5n)
d.text((M, 1220), "Backtests 2021–2026: max drawdown 3.77%–6.91%", font=font("SemiBold", 36), fill=GREY)
d.text((M, 1270), "Every robot still has losing weeks.", font=font("SemiBold", 36), fill=GREY)
# scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "Skip the coin flips. Rent a *tested* robot.", font("Black", 88), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 1000, W - M, 1190), radius=46, fill=YEL + (255,))
f = font("Black", 76); t = "DM us ROBOT"; d.text(((W - d.textlength(t, font=f)) / 2, 1048), t, font=f, fill=BG)
t2 = "to rent it for your MT5 account"; d.text(((W - d.textlength(t2, font=font("SemiBold", 40))) / 2, 1230), t2, font=font("SemiBold", 40), fill=GREY)
FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
d.text((M, 1600), "Research from our MT5 backtests 2021–2026, costs included.", font=font("Regular", 24), fill=DIM)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 9.0), (9.0, 13.5), (13.5, 18.5), (18.5, 23.0), (23.0, 26.0)]
ev(0.1, "whoosh"); ev(0.6, "pop"); ev(1.0, "pop"); ev(1.6, "circle")
ev(4.0, "whoosh"); [ev(4.6 + i * 0.8, "pop") for i in range(4)]
ev(9.0, "whoosh"); ev(9.5, "pop"); ev(10.0, "line"); ev(11.6, "circle")
ev(13.5, "whoosh"); ev(14.1, "pop"); ev(14.7, "line"); ev(16.2, "pop"); ev(16.6, "circle")
ev(18.5, "whoosh"); [ev(19.4 + i * 0.5, "pop") for i in range(4)]; ev(21.6, "pop")
ev(23.0, "whoosh"); ev(23.8, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
cx, cy = pts[60]
def gaugebar(v, col, circ):
    L = NL(); d = ImageDraw.Draw(L)
    xe = gx0 + (gx1 - gx0) * v / 1.5
    d.rounded_rectangle((gx0, gy, max(gx0 + 32, xe), gy + 80), radius=16, fill=col + (255,))
    if circ > 0:
        r = 70; d.arc((xe - r, gy + 40 - r, xe + r, gy + 40 + r), -90, -90 + 360 * circ, fill=YEL + (255,), width=6)
    return L
def frame(t):
    im = BGI.copy().convert("RGBA")
    a = sa(t, *SC[0])
    if a > 0:
        z = 1 + 0.04 * t / 4
        ch = chart.copy(); ch.alpha_composite(rib)
        p = ease((t - 1.6) / 0.6)
        if p > 0:
            r = 48; ImageDraw.Draw(ch).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.85)
        im = fade_layer(im, H1, a * ease(t / 0.3))
        im = fade_layer(im, CH1, a * ease((t - 0.6) / 0.3)); im = fade_layer(im, CH1b, a * ease((t - 1.0) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2h, a)
        for i, L in enumerate(cards): im = fade_layer(im, L, a * ease((t - 4.6 - i * 0.8) / 0.35))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3h, a); im = fade_layer(im, S3t, a * ease((t - 9.5) / 0.4))
        im = fade_layer(im, GA, a * ease((t - 9.5) / 0.4))
        p = ease((t - 10.0) / 1.4)
        if p > 0: im = fade_layer(im, gaugebar(1.0 * p, (200, 150, 20), ease((t - 11.6) / 0.6)), a)
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4h, a); im = fade_layer(im, S4t, a * ease((t - 14.1) / 0.4))
        im = fade_layer(im, GA, a)
        q = ease((t - 14.7) / 1.3); v = 1.0 - 0.18 * q
        col = tuple(int((200, 150, 20)[k] * (1 - q) + RED[k] * q) for k in range(3))
        im = fade_layer(im, gaugebar(v, col, ease((t - 16.6) / 0.6)), a)
        im = fade_layer(im, S4n, a * ease((t - 16.2) / 0.4))
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5h, a)
        for i, L in enumerate(rob): im = fade_layer(im, L, a * ease((t - 19.4 - i * 0.5) / 0.35))
        im = fade_layer(im, S5n, a * ease((t - 21.6) / 0.4))
    a = ease((t - SC[5][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S6, a); im = fade_layer(im, S6b, a * ease((t - 23.8) / 0.4))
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
