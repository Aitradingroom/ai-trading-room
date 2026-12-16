import sys, subprocess, math, wave
import numpy as np
sys.path.insert(0, "/home/claude/work")
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 23.0; M = 80
OUT = sys.argv[1]
BGI = background(W, H)
cs = candles(70, seed=11, drift=0.08)
events = []  # (time, kind)

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

def fade_layer(base, layer, a):
    if a <= 0: return base
    return Image.composite(layer, base, layer.split()[3].point(lambda v: int(v * a)))

def new_layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ---- static layers ----
# scene 1 chart
chart = new_layer(); dc = ImageDraw.Draw(chart)
box = (M, 760, W - M, 1400)
for gy in range(box[1], box[3], 80): dc.line((box[0], gy, box[2], gy), fill=(30, 35, 42, 255))
pts, fy, sx = draw_candles(dc, box, cs)
# ribbon
rib = new_layer(); dr = ImageDraw.Draw(rib)
ma = np.convolve([p[1] for p in pts], np.ones(8) / 8, mode="valid")
mpts = [(pts[i + 7][0], ma[i]) for i in range(len(ma))]
for i in range(len(mpts) - 1):
    up = mpts[i + 1][1] <= mpts[i][1]
    col = (38, 214, 128, 70) if up else (240, 72, 72, 70)
    x0, y0 = mpts[i]; x1, y1 = mpts[i + 1]
    dr.polygon([(x0, y0 - 22), (x1, y1 - 22), (x1, y1 + 22), (x0, y0 + 22)], fill=col)
rib = rib.filter(ImageFilter.GaussianBlur(6))
ci = 52; cx, cy = pts[ci]
H1 = new_layer(); d = ImageDraw.Draw(H1)
draw_rich(d, (M, 330), "We tested *30+* viral trading ideas", font("Black", 92), W - 2 * M)
CH1 = new_layer(); chip(ImageDraw.Draw(CH1), (M, 640), "IN ONE DAY · MT5 BACKTESTS", font("Bold", 32))
CH1b = new_layer(); chip(ImageDraw.Draw(CH1b), (int(cx) - 420, int(cy) + 70), "\"92% pass rate!\"", font("Bold", 34), fg=WHITE, bg=(60, 64, 72))
# scene 2
S2 = new_layer(); d = ImageDraw.Draw(S2)
f = font("Black", 300); t = "30+"; d.text(((W - d.textlength(t, font=f)) / 2, 520), t, font=f, fill=(120, 126, 136))
d.text(((W - d.textlength("→", font=font("Black", 140))) / 2, 870), "→", font=font("Black", 140), fill=GREY)
f2 = font("Black", 380); d.text(((W - d.textlength("1", font=f2)) / 2, 1010), "1", font=f2, fill=YEL)
S2h = new_layer(); draw_rich(ImageDraw.Draw(S2h), (M, 330), "Only *one* survived.", font("Black", 96), W - 2 * M, align="center")
# scene 3 scorecard
S3h = new_layer(); d = ImageDraw.Draw(S3h)
draw_rich(d, (M, 290), "Viral claims vs *real backtests*", font("Black", 80), W - 2 * M)
d.text((M, 500), "Profit factor after costs · 2021–2026 · below 1.0 = loses money", font=font("SemiBold", 28), fill=GREY)
items = [("Gold \"92% prop pass\" SAR", None, "FAILED"), ("Inside-bar breakouts", 0.87, "0.87"),
         ("Liquidity sweep & reclaim", 1.00, "0.88–1.00"), ("Fading big-volume candles", 0.96, "0.50–0.96"),
         ("Famous 1-/5-min scalps", None, "LOST"), ("VWAP + EMA combos", None, "0 of them")]
rows = []
for i, (lab, v, txt) in enumerate(items):
    L = new_layer(); d = ImageDraw.Draw(L)
    y = 580 + i * 150
    d.rounded_rectangle((M, y, W - M, y + 125), radius=24, fill=CARD + (255,))
    d.text((M + 30, y + 18), lab, font=font("Bold", 36), fill=WHITE)
    bx0, bx1 = M + 30, W - M - 260
    d.rounded_rectangle((bx0, y + 76, bx1, y + 96), radius=8, fill=LINE + (255,))
    if v is not None:
        d.rounded_rectangle((bx0, y + 76, bx0 + (bx1 - bx0) * v / 1.3, y + 96), radius=8, fill=RED + (255,))
    ox = bx0 + (bx1 - bx0) * 1.0 / 1.3
    d.line((ox, y + 66, ox, y + 106), fill=WHITE + (255,), width=3)
    f = font("Black", 40); d.text((W - M - 30 - d.textlength(txt, font=f), y + 52), txt, font=f, fill=RED)
    rows.append(L)
S3n = new_layer(); d = ImageDraw.Draw(S3n)
d.text((M, 1460), "Scalps: profit factor ~1.0 before costs, all lost after costs.", font=font("Regular", 28), fill=GREY)
d.text((M, 1500), "VWAP + EMA: none profitable in both halves of the test.", font=font("Regular", 28), fill=GREY)
d.text((M, 1540), "White line = profit factor 1.0 (break-even).", font=font("Regular", 28), fill=GREY)
# scene 4
S4 = new_layer(); d = ImageDraw.Draw(S4)
draw_rich(d, (M, 330), "The survivor went into *AITR V4*", font("Black", 90), W - 2 * M)
S4a = new_layer(); d = ImageDraw.Draw(S4a)
d.rounded_rectangle((M, 720, W - M, 960), radius=30, fill=CARD + (255,))
d.text((M + 40, 750), "Net profit (backtest)", font=font("SemiBold", 34), fill=GREY)
d.text((M + 40, 810), "+$111,366", font=font("Black", 100), fill=GREEN)
S4b = new_layer(); d = ImageDraw.Draw(S4b)
d.rounded_rectangle((M, 1000, W - M, 1240), radius=30, fill=CARD + (255,))
d.text((M + 40, 1030), "Max drawdown", font=font("SemiBold", 34), fill=GREY)
d.text((M + 40, 1090), "3.77%", font=font("Black", 100), fill=YEL)
d.text((M + 470, 1120), "was 4.04%", font=font("Bold", 44), fill=DIM)
S4c = new_layer(); d = ImageDraw.Draw(S4c)
d.text((M, 1290), "$25k start, Jan 2021 – Dec 2026. Losing weeks included.", font=font("Medium", 32), fill=GREY)
d.text((M, 1340), "Prop sim: 100% passed, median 31 trading days.", font=font("Medium", 32), fill=GREY)
# scene 5
S5 = new_layer(); d = ImageDraw.Draw(S5)
draw_rich(d, (M, 420), "Our robots are built only from edges that *survived*", font("Black", 84), W - 2 * M, align="center")
S5b = new_layer(); d = ImageDraw.Draw(S5b)
d.rounded_rectangle((M, 1000, W - M, 1190), radius=46, fill=YEL + (255,))
f = font("Black", 76); t = "DM us ROBOT"; d.text(((W - d.textlength(t, font=f)) / 2, 1048), t, font=f, fill=BG)
d2 = ImageDraw.Draw(S5b); t2 = "to rent one for your MT5 account"
d2.text(((W - d2.textlength(t2, font=font("SemiBold", 40))) / 2, 1230), t2, font=font("SemiBold", 40), fill=GREY)
FOOT = new_layer(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
footer(d, W, H, y=1680, size=24)

def ev(t, k):
    events.append((t, k))
# scene timing
SC = [(0, 3.6), (3.6, 6.6), (6.6, 15.2), (15.2, 19.4), (19.4, 23.0)]
ev(0.15, "whoosh"); ev(0.7, "pop"); ev(1.2, "pop"); ev(1.6, "circle")
ev(3.6, "whoosh"); ev(4.3, "pop"); ev(5.0, "pop")
ev(6.6, "whoosh"); [ev(7.4 + i * 1.1, "pop") for i in range(6)]; ev(14.0, "pop")
ev(15.2, "whoosh"); ev(16.0, "pop"); ev(16.9, "pop"); ev(17.8, "pop")
ev(19.4, "whoosh"); ev(20.4, "pop")

def scene_alpha(t, a, b):
    return ease((t - a) / 0.45) * (1 - ease((t - (b - 0.45)) / 0.45)) if a > 0 else (1 - ease((t - (b - 0.45)) / 0.45))

def frame(t):
    im = BGI.copy().convert("RGBA")
    a1 = scene_alpha(t, *SC[0]);
    if a1 > 0:
        z = 1 + 0.04 * t / 3.6
        ch = Image.alpha_composite(chart, rib.point(lambda v: v) ) if False else chart.copy()
        ch.alpha_composite(rib)
        # circle draw
        p = ease((t - 1.6) / 0.6)
        if p > 0:
            dd = ImageDraw.Draw(ch); r = 48
            dd.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6)
        ch = ch.resize((int(W * z), int(H * z))).crop((int(W * (z - 1) / 2), int(H * (z - 1) / 2), int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H))
        im = fade_layer(im, ch, a1 * 0.9)
        im = fade_layer(im, H1, a1 * ease(t / 0.3))
        im = fade_layer(im, CH1, a1 * ease((t - 0.7) / 0.3))
        im = fade_layer(im, CH1b, a1 * ease((t - 1.2) / 0.3))
    a = scene_alpha(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2h, a); im = fade_layer(im, S2, a * ease((t - 4.3) / 0.4))
    a = scene_alpha(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3h, a)
        for i, L in enumerate(rows): im = fade_layer(im, L, a * ease((t - 7.4 - i * 1.1) / 0.35))
        im = fade_layer(im, S3n, a * ease((t - 14.0) / 0.4))
    a = scene_alpha(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4, a)
        for L, st in ((S4a, 16.0), (S4b, 16.9), (S4c, 17.8)): im = fade_layer(im, L, a * ease((t - st) / 0.4))
    a = ease((t - SC[4][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S5, a); im = fade_layer(im, S5b, a * ease((t - 20.4) / 0.4))
    im.alpha_composite(FOOT)
    return im.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"{OUT}/_f{tt}.png")
        sys.exit()
    # audio
    sr = 44100; n = int(sr * DUR); tt = np.arange(n) / sr
    mus = np.zeros(n)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 196, 246.9]]
    seg = DUR / 6
    for k in range(6):
        c = chords[k % 4]; s0 = int(k * seg * sr); s1 = min(n, int((k + 1) * seg * sr + sr))
        tl = np.arange(s1 - s0) / sr
        env = np.minimum(1, tl / 1.2) * np.minimum(1, (tl[-1] - tl) / 1.2 + 0.001)
        for fq in c:
            mus[s0:s1] += env * (np.sin(2 * np.pi * fq * tl) + 0.3 * np.sin(2 * np.pi * fq * 2 * tl)) * 0.05
    # soft pulse
    beat = 60 / 84
    for b in np.arange(0, DUR, beat):
        s0 = int(b * sr); L = int(0.25 * sr); tl = np.arange(min(L, n - s0)) / sr
        mus[s0:s0 + len(tl)] += np.sin(2 * np.pi * 55 * tl) * np.exp(-tl * 18) * 0.12
    sfx = np.zeros(n); rng = np.random.default_rng(1)
    for t0, k in events:
        s0 = int(t0 * sr)
        if k == "pop":
            L = int(0.12 * sr); tl = np.arange(L) / sr
            sig = np.sin(2 * np.pi * (900 - 2500 * tl) * tl) * np.exp(-tl * 45) * 0.18
        elif k == "circle":
            L = int(0.6 * sr); tl = np.arange(L) / sr
            sig = np.sin(2 * np.pi * (600 + 500 * tl) * tl) * np.exp(-tl * 6) * 0.06
        else:
            L = int(0.5 * sr); tl = np.arange(L) / sr
            noise = rng.standard_normal(L); noise = np.convolve(noise, np.ones(30) / 30, mode="same")
            sig = noise * np.sin(np.pi * tl / tl[-1]) ** 2 * 0.25
        e = min(n, s0 + L); sfx[s0:e] += sig[:e - s0]
    mix = mus + sfx
    fadeo = np.minimum(1, (DUR - tt) / 1.5); mix *= fadeo
    mix = mix / np.max(np.abs(mix)) * 0.5
    with wave.open(f"{OUT}/_audio.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", f"{OUT}/_audio.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", f"{OUT}/reel.mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
