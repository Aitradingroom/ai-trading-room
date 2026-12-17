import sys, subprocess, wave
import numpy as np
sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 24.0; M = 80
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
cs = candles(70, seed=23, drift=0.06)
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
H1 = NL(); draw_rich(ImageDraw.Draw(H1), (M, 330), "*276* prop challenges. Simulated.", font("Black", 100), W - 2 * M)
CH1 = NL(); chip(ImageDraw.Draw(CH1), (M, 720), "4 ROBOTS × 69 MONTHLY STARTS", font("Bold", 32))
CH1b = NL(); chip(ImageDraw.Draw(CH1b), (M, 800), "3% DAILY · 6% MAX LOSS · 10% TARGET", font("Bold", 28), fg=WHITE, bg=(60, 64, 72))
# scene 2: gauge
S2h = NL(); draw_rich(ImageDraw.Draw(S2h), (M, 330), "How close did any robot get to the *6% limit?*", font("Black", 84), W - 2 * M)
gx0, gx1, gy = M, W - M, 1000
S2g = NL(); d = ImageDraw.Draw(S2g)
d.rounded_rectangle((gx0, gy, gx1, gy + 70), radius=16, fill=LINE + (255,))
d.text((gx0, gy - 60), "0%", font=font("Bold", 34), fill=GREY)
lt = "-6% limit"; d.text((gx1 - d.textlength(lt, font=font("Bold", 34)), gy - 60), lt, font=font("Bold", 34), fill=RED)
S2r = NL(); ImageDraw.Draw(S2r).line((gx1 - 4, gy - 15, gx1 - 4, gy + 85), fill=RED + (255,), width=8)
xs = gx0 + (gx1 - gx0) * 5.3 / 6
S2n = NL(); d = ImageDraw.Draw(S2n)
f = font("Black", 130); d.text((M, 1180), "-5.3%", font=f, fill=YEL)
d.text((M, 1340), "deepest point in all 276 challenges", font=font("Bold", 42), fill=WHITE)
# scene 3: robot cards
S3h = NL(); draw_rich(ImageDraw.Draw(S3h), (M, 300), "Every robot, *every* month since 2021", font("Black", 80), W - 2 * M)
S3s = NL(); ImageDraw.Draw(S3s).text((M, 500), "Share of challenge starts that eventually passed · median trading days", font=font("SemiBold", 26), fill=GREY)
robots = [("AITR V1", "100%", "35 days"), ("AITR V2", "99%", "44 days"), ("AITR V3", "100%", "37 days"), ("AITR V4", "100%", "31 days")]
cards = []
for i, (n_, p, dd) in enumerate(robots):
    L = NL(); d = ImageDraw.Draw(L); y = 570 + i * 200
    d.rounded_rectangle((M, y, W - M, y + 170), radius=28, fill=CARD + (255,))
    d.text((M + 40, y + 52), n_, font=font("Bold", 52), fill=WHITE)
    f = font("Black", 80); d.text((M + 430, y + 36), p, font=f, fill=YEL if i == 3 else GREEN)
    f2 = font("Bold", 40); d.text((W - M - 40 - d.textlength(dd, font=f2), y + 64), dd, font=f2, fill=GREY)
    cards.append(L)
S3n = NL(); d = ImageDraw.Draw(S3n)
d.text((M, 1400), "V2: 99% passed, 0 failures.", font=font("Regular", 28), fill=GREY)
d.text((M, 1440), "No time limit in the simulation.", font=font("Regular", 28), fill=GREY)
# scene 4: protection
S4h = NL(); draw_rich(ImageDraw.Draw(S4h), (M, 330), "Built-in *protection*", font("Black", 96), W - 2 * M)
S4t = NL(); draw_rich(ImageDraw.Draw(S4t), (M, 500), "Position size shrinks automatically as an account gets close to the loss limit.", font("SemiBold", 44), W - 2 * M, color=GREY)
blabels = [("Normal", 1.0), ("Deeper", 0.6), ("Near limit", 0.3)]
blays = []
for i, (lab, v) in enumerate(blabels):
    L = NL(); d = ImageDraw.Draw(L); x = M + 60 + i * 300; base_y = 1350
    hh = int(480 * v)
    d.rounded_rectangle((x, base_y - hh, x + 180, base_y), radius=16, fill=(YEL if i == 0 else (200, 150, 20)) + (255,))
    f = font("Bold", 40); d.text((x + 90 - d.textlength(lab, font=f) / 2, base_y + 20), lab, font=f, fill=WHITE)
    blays.append(L)
S4n = NL(); d = ImageDraw.Draw(S4n)
d.text((M, 1440), "Illustration only: account drawdown → position size", font=font("Regular", 28), fill=GREY)
d.text((M, 1480), "Stop loss on every trade. No martingale, no grid.", font=font("Regular", 28), fill=GREY)
# scene 5: CTA
S5 = NL(); draw_rich(ImageDraw.Draw(S5), (M, 420), "Want a robot built to *protect the account* first?", font("Black", 84), W - 2 * M, align="center")
S5b = NL(); d = ImageDraw.Draw(S5b)
d.rounded_rectangle((M, 1000, W - M, 1190), radius=46, fill=YEL + (255,))
f = font("Black", 76); t = "DM us ROBOT"; d.text(((W - d.textlength(t, font=f)) / 2, 1048), t, font=f, fill=BG)
t2 = "to rent it for your MT5 account"; d.text(((W - d.textlength(t2, font=font("SemiBold", 40))) / 2, 1230), t2, font=font("SemiBold", 40), fill=GREY)
FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
d.text((M, 1600), "Simulation from MT5 backtests 2021–2026. Not live results.", font=font("Regular", 24), fill=DIM)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 9.0), (9.0, 14.8), (14.8, 19.8), (19.8, 24.0)]
ev(0.1, "whoosh"); ev(0.6, "pop"); ev(1.0, "pop"); ev(1.6, "circle")
ev(4.0, "whoosh"); ev(4.6, "pop"); ev(5.2, "line"); ev(6.6, "pop"); ev(7.3, "circle")
ev(9.0, "whoosh"); ev(9.5, "pop"); [ev(10.0 + i * 0.9, "pop") for i in range(4)]; ev(13.8, "pop")
ev(14.8, "whoosh"); ev(15.5, "pop"); [ev(16.2 + i * 0.6, "pop") for i in range(3)]; ev(18.8, "pop")
ev(19.8, "whoosh"); ev(20.8, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
cx, cy = pts[58]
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
        im = fade_layer(im, S2h, a); im = fade_layer(im, S2g, a * ease((t - 4.6) / 0.4))
        im = fade_layer(im, S2r, a * ease((t - 4.6) / 0.4))
        p = ease((t - 5.2) / 1.4)
        if p > 0:
            L = NL(); d = ImageDraw.Draw(L)
            d.rounded_rectangle((gx0, gy, gx0 + max(32, (xs - gx0) * p), gy + 70), radius=16, fill=(200, 150, 20, 255))
            if t > 7.3:
                q = ease((t - 7.3) / 0.6); r = 62
                d.arc((xs - r, gy + 35 - r, xs + r, gy + 35 + r), -90, -90 + 360 * q, fill=YEL + (255,), width=6)
            im = fade_layer(im, L, a)
        im = fade_layer(im, S2n, a * ease((t - 6.6) / 0.4))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3h, a); im = fade_layer(im, S3s, a * ease((t - 9.5) / 0.4))
        for i, L in enumerate(cards): im = fade_layer(im, L, a * ease((t - 10.0 - i * 0.9) / 0.35))
        im = fade_layer(im, S3n, a * ease((t - 13.8) / 0.4))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4h, a); im = fade_layer(im, S4t, a * ease((t - 15.5) / 0.4))
        for i, L in enumerate(blays): im = fade_layer(im, L, a * ease((t - 16.2 - i * 0.6) / 0.35))
        im = fade_layer(im, S4n, a * ease((t - 18.8) / 0.4))
    a = ease((t - SC[4][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S5, a); im = fade_layer(im, S5b, a * ease((t - 20.8) / 0.4))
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
