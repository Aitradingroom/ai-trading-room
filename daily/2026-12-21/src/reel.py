import sys, os, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
W, H = 1080, 1920; FPS = 30; DUR = 28.0; M = 80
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
def step(n):
    L = NL(); chip(ImageDraw.Draw(L), (M, 240), f"TEST {n} OF 5", font("Bold", 30)); return L

# scene 1: hook over generic chart
cs = candles(70, seed=23, drift=0.05)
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
CHN = NL(); ImageDraw.Draw(CHN).text((M, 1500), "Illustrative chart, not robot trades", font=font("Regular", 24), fill=GREY)
H1 = head("5 tests we use to try to *break* a strategy", 96)
CH1 = NL(); chip(ImageDraw.Draw(CH1), (M, 720), "30+ IDEAS IN ONE DAY · 1 SURVIVED", font("Bold", 32))
CH1b = NL(); chip(ImageDraw.Draw(CH1b), (M, 800), "OUR MT5 BACKTESTS 2021–2026", font("Bold", 28), fg=WHITE, bg=(60, 64, 72))

# scene 2: costs
S2s = step(1); S2h = head("Add *real costs*", 96); S2t = sub("Spread + commission on every trade.")
def pf_row(y, label, val, vtxt, col):
    L = NL(); d = ImageDraw.Draw(L)
    d.rounded_rectangle((M, y, W - M, y + 150), radius=28, fill=CARD + (255,))
    d.text((M + 36, y + 28), label, font=font("Bold", 40), fill=WHITE)
    f = font("Black", 56); d.text((W - M - 36 - d.textlength(vtxt, font=f), y + 70), vtxt, font=f, fill=col)
    d.text((M + 36, y + 88), "profit factor", font=font("SemiBold", 28), fill=GREY)
    return L
S2a = pf_row(820, "Scalping setups, before costs", 1.0, "≈1.0", (200, 150, 20))
S2b = pf_row(1000, "Same setups, after costs", 0, "ALL LOST", RED)

# scene 3: both halves
S3s = step(2); S3h = head("Profit in *both halves* of the data", 88); S3t = sub("A real edge should not need one lucky period.", y=600)
S3c = NL(); d = ImageDraw.Draw(S3c)
for i, lab in enumerate(["First half", "Second half"]):
    x = M + i * 470
    d.rounded_rectangle((x, 860, x + 450, 1160), radius=28, fill=CARD + (255,), outline=LINE + (255,), width=2)
    d.text((x + 36, 890), lab, font=font("Bold", 40), fill=GREY)
S3v = NL(); d = ImageDraw.Draw(S3v)
d.text((M, 1220), "VWAP + EMA combos:", font=font("Bold", 46), fill=WHITE)
d.text((M, 1285), "none profitable in both", font=font("Black", 60), fill=RED)
S3q = NL(); d = ImageDraw.Draw(S3q)
for i in range(2):
    x = M + i * 470; d.text((x + 36, 970), "?", font=font("Black", 120), fill=YEL)

# scene 4: out of sample
S4s = step(3); S4h = head("Data the robot has *never seen*", 88); S4t = sub("Jul–Dec 2020, before the test period:", y=600)
oos = [("AITR V1", "+9.6%", GREEN), ("AITR V3", "+8.3%", GREEN), ("AITR V2", "−$1,204", RED)]
S4r = []
for i, (n_, v, c) in enumerate(oos):
    L = NL(); d = ImageDraw.Draw(L); y = 760 + i * 180
    d.rounded_rectangle((M, y, W - M, y + 150), radius=28, fill=CARD + (255,))
    d.text((M + 36, y + 45), n_, font=font("Bold", 52), fill=WHITE)
    f = font("Black", 64); d.text((W - M - 36 - d.textlength(v, font=f), y + 40), v, font=f, fill=c)
    S4r.append(L)
S4n = sub("We show the *loss* too. Honest beats pretty.", y=1330, size=44, color=WHITE)

# scene 5: bug hunt
S5s = step(4); S5h = head("Hunt for *bugs* in the test itself", 88)
S5a = sub("We found one: parallel tests read the news file badly, so one test ran without the news filter.", y=640, size=44, color=WHITE)
S5b = NL(); chip(ImageDraw.Draw(S5b), (M, 1060), "FIXED", font("Black", 44), bg=GREEN)
S5c = NL(); chip(ImageDraw.Draw(S5c), (M + 230, 1060), "RE-RAN EVERYTHING", font("Black", 44))

# scene 6: prop sims
S6s = step(5); S6h = head("Simulate *276* prop challenges", 88)
S6t = sub("69 monthly starts × 4 robots · 3% daily / 6% max loss rules", y=600, size=38)
gx0, gx1, gy = M, W - M, 980
GA = NL(); d = ImageDraw.Draw(GA)
d.rounded_rectangle((gx0, gy, gx1, gy + 80), radius=16, fill=LINE + (255,))
d.line((gx1 - 4, gy - 20, gx1 - 4, gy + 100), fill=RED + (255,), width=8)
d.text((gx0, gy + 110), "0%", font=font("Bold", 32), fill=GREY)
t = "−6% limit"; d.text((gx1 - d.textlength(t, font=font("Bold", 32)), gy + 110), t, font=font("Bold", 32), fill=RED)
S6n = NL(); d = ImageDraw.Draw(S6n)
d.text((M, 1220), "Deepest point: −5.3%", font=font("Black", 76), fill=YEL)
d.text((M, 1320), "Size shrinks automatically near the limit.", font=font("SemiBold", 38), fill=GREY)
def gaugebar(v, circ):
    L = NL(); d = ImageDraw.Draw(L)
    xe = gx0 + (gx1 - gx0) * v / 6.0
    d.rounded_rectangle((gx0, gy, max(gx0 + 32, xe), gy + 80), radius=16, fill=(200, 150, 20, 255))
    if circ > 0:
        r = 70; d.arc((xe - r, gy + 40 - r, xe + r, gy + 40 + r), -90, -90 + 360 * circ, fill=YEL + (255,), width=6)
    return L

# scene 7: CTA
S7 = NL(); draw_rich(ImageDraw.Draw(S7), (M, 380), "Only what *survived* went into AITR V1–V4", font("Black", 84), W - 2 * M, align="center")
S7b = NL(); d = ImageDraw.Draw(S7b)
d.rounded_rectangle((M, 1000, W - M, 1190), radius=46, fill=YEL + (255,))
f = font("Black", 76); t = "DM us ROBOT"; d.text(((W - d.textlength(t, font=f)) / 2, 1048), t, font=f, fill=BG)
t2 = "to rent it for your MT5 account"; d.text(((W - d.textlength(t2, font=font("SemiBold", 40))) / 2, 1230), t2, font=font("SemiBold", 40), fill=GREY)
FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
d.text((M, 1600), "Research from our MT5 backtests 2021–2026, costs included.", font=font("Regular", 24), fill=DIM)
footer(d, W, H, y=1680, size=24)

SC = [(0, 3.8), (3.8, 7.8), (7.8, 11.8), (11.8, 15.8), (15.8, 19.8), (19.8, 24.0), (24.0, 28.0)]
ev(0.1, "whoosh"); ev(0.6, "pop"); ev(1.0, "pop"); ev(1.6, "circle")
ev(3.8, "whoosh"); ev(4.2, "pop"); ev(4.9, "pop"); ev(5.9, "pop")
ev(7.8, "whoosh"); ev(8.3, "pop"); ev(9.0, "pop"); ev(9.8, "circle"); ev(10.3, "pop")
ev(11.8, "whoosh"); [ev(12.5 + i * 0.6, "pop") for i in range(3)]; ev(14.1, "circle"); ev(14.4, "pop")
ev(15.8, "whoosh"); ev(16.4, "pop"); ev(17.6, "pop"); ev(18.1, "pop")
ev(19.8, "whoosh"); ev(20.3, "pop"); ev(20.8, "line"); ev(22.2, "circle"); ev(22.4, "pop")
ev(24.0, "whoosh"); ev(24.9, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
cx, cy = pts[58]
def circ_layer(x, y, r, p):
    L = NL(); ImageDraw.Draw(L).arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6); return L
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
        im = fade_layer(im, ch, a * 0.85); im = fade_layer(im, CHN, a)
        im = fade_layer(im, H1, a * ease(t / 0.3))
        im = fade_layer(im, CH1, a * ease((t - 0.6) / 0.3)); im = fade_layer(im, CH1b, a * ease((t - 1.0) / 0.3))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2s, a); im = fade_layer(im, S2h, a)
        im = fade_layer(im, S2t, a * ease((t - 4.2) / 0.4))
        im = fade_layer(im, S2a, a * ease((t - 4.9) / 0.4)); im = fade_layer(im, S2b, a * ease((t - 5.9) / 0.4))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3s, a); im = fade_layer(im, S3h, a); im = fade_layer(im, S3t, a * ease((t - 8.3) / 0.4))
        im = fade_layer(im, S3c, a * ease((t - 9.0) / 0.4)); im = fade_layer(im, S3q, a * ease((t - 9.0) / 0.4))
        p = ease((t - 9.8) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(M + 470 + 66, 1045, 90, p), a)
        im = fade_layer(im, S3v, a * ease((t - 10.3) / 0.4))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4s, a); im = fade_layer(im, S4h, a); im = fade_layer(im, S4t, a * ease((t - 12.0) / 0.4))
        for i, L in enumerate(S4r): im = fade_layer(im, L, a * ease((t - 12.5 - i * 0.6) / 0.35))
        p = ease((t - 14.1) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(840, 760 + 2 * 180 + 75, 150, p), a)
        im = fade_layer(im, S4n, a * ease((t - 14.4) / 0.4))
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5s, a); im = fade_layer(im, S5h, a); im = fade_layer(im, S5a, a * ease((t - 16.4) / 0.4))
        im = fade_layer(im, S5b, a * ease((t - 17.6) / 0.3)); im = fade_layer(im, S5c, a * ease((t - 18.1) / 0.3))
    a = sa(t, *SC[5])
    if a > 0:
        im = fade_layer(im, S6s, a); im = fade_layer(im, S6h, a); im = fade_layer(im, S6t, a * ease((t - 20.3) / 0.4))
        im = fade_layer(im, GA, a * ease((t - 20.3) / 0.4))
        p = ease((t - 20.8) / 1.4)
        if p > 0: im = fade_layer(im, gaugebar(5.3 * p, ease((t - 22.2) / 0.6)), a)
        im = fade_layer(im, S6n, a * ease((t - 22.4) / 0.4))
    a = ease((t - SC[6][0]) / 0.45)
    if a > 0:
        im = fade_layer(im, S7, a); im = fade_layer(im, S7b, a * ease((t - 24.9) / 0.4))
    im.alpha_composite(FOOT)
    return im.convert("RGB")
if __name__ == "__main__":
    if len(sys.argv) > 2:
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"{OUT}/_f{tt}.png")
        sys.exit()
    sr = 44100; n = int(sr * DUR); tt = np.arange(n) / sr; mus = np.zeros(n)
    chords = [[196, 246.9, 293.7], [164.8, 196, 246.9], [174.6, 220, 261.6], [220, 261.6, 329.6]]
    seg = DUR / 7
    for k in range(7):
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
