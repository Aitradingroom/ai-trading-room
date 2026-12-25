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


# ---------- scene 1+2: chart with VWAP + EMA (illustrative)
cs = candles(60, seed=33, drift=0.05)
chart = NL(); dc = ImageDraw.Draw(chart)
box = (M, 860, W - M, 1440)
for gy in range(box[1], box[3], 80): dc.line((box[0], gy, box[2], gy), fill=(30, 35, 42, 255))
pts, fy, sx = draw_candles(dc, box, cs)
closes = np.array([c[3] for c in cs])
vw = np.cumsum(closes) / np.arange(1, 61)            # running average (illustration)
k = 2 / 11; em = [closes[0]]
for v in closes[1:]: em.append(em[-1] + k * (v - em[-1]))
em = np.array(em)
VW = [(pts[i][0], fy(vw[i])) for i in range(60)]; EM = [(pts[i][0], fy(em[i])) for i in range(60)]
rib = NL(); dr = ImageDraw.Draw(rib)
for i in range(59):
    col = (38, 214, 128, 60) if em[i + 1] >= vw[i + 1] else (240, 72, 72, 60)
    dr.polygon([VW[i], VW[i + 1], EM[i + 1], EM[i]], fill=col)
rib = rib.filter(ImageFilter.GaussianBlur(4))
def lines_layer(p):
    L = NL(); d = ImageDraw.Draw(L); n = max(2, int(60 * p))
    d.line(VW[:n], fill=(120, 170, 255, 255), width=5); d.line(EM[:n], fill=YEL + (255,), width=5)
    return L
cross = next((i for i in range(20, 59) if closes[i] > max(vw[i], em[i]) and closes[i - 1] <= max(vw[i - 1], em[i - 1])), 40)
CHN = NL(); ImageDraw.Draw(CHN).text((M, 1460), "Illustrative chart", font=font("Regular", 24), fill=GREY)
H1 = head("*108* versions of the viral VWAP + EMA combo.", 92)
H1b = sub("How many really worked?", y=720, size=50, color=WHITE)
C1 = chipL("VIRAL CLAIM vs BACKTEST", y=230)
S2c = chipL("THE CLAIM", y=230)
S2h = head("VWAP and EMA *agree* → you enter.", 92)
def lab(text, y, col):
    L = NL(); d = ImageDraw.Draw(L); f = font("Bold", 30)
    d.rounded_rectangle((M, y, M + d.textlength(text, font=f) + 44, y + 54), radius=27, fill=col + (255,))
    d.text((M + 22, y + 10), text, font=f, fill=BG); return L
L_V = lab("VWAP · who is in control", 620, (120, 170, 255))
L_E = lab("EMA · the trend", 700, YEL)

# ---------- scene 3: both halves
S3c = chipL("THE TEST · 2021–2026 · COSTS INCLUDED")
S3h = head("Pass mark: a profit in *both halves.*", 90)
def halves(p):
    L = NL(); d = ImageDraw.Draw(L); x0, x1, y = M, W - M, 820; xm = (x0 + x1) / 2
    q1 = ease(p * 2); q2 = ease(p * 2 - 1)
    for (a, b, q, t) in [(x0, xm - 10, q1, "HALF 1"), (xm + 10, x1, q2, "HALF 2")]:
        if q <= 0: continue
        d.rounded_rectangle((a, y, a + (b - a) * q, y + 200), radius=30, fill=CARD + (255,), outline=YEL + (int(255 * q),), width=4)
        if q > .8:
            f = font("Black", 52); d.text(((a + b) / 2 - d.textlength(t, font=f) / 2, y + 40), t, font=f, fill=WHITE)
            f = font("SemiBold", 34); s = "profitable?"; d.text(((a + b) / 2 - d.textlength(s, font=f) / 2, y + 120), s, font=f, fill=GREY)
    f = font("Bold", 30); d.text((x0, y + 220), "2021", font=f, fill=GREY); s = "2026"; d.text((x1 - d.textlength(s, font=f), y + 220), s, font=f, fill=GREY)
    return L
S3n = sub("A low bar: it only asks for a profit *twice.* One lucky period is not enough.", y=1160, size=46, color=WHITE)

# ---------- scene 4: 0 of 108
S4c = chipL("THE RESULT · BACKTEST")
S4h = head("Variants that passed:", 92)
def grid(p, fail):
    L = NL(); d = ImageDraw.Draw(L); cols = 12; gap = (W - 2 * M) / cols
    for i in range(108):
        q = ease(p * 10 - i / 12)
        if q <= 0: continue
        x = M + gap * (i % cols) + gap / 2; y = 650 + (i // cols) * 50
        col = tuple(int(GREY[j] + (RED[j] - GREY[j]) * fail) for j in range(3))
        r = 17 * q; d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,))
    return L
S4r = NL(); d = ImageDraw.Draw(S4r)
t = "0 / 108"; f = font("Black", 180); X0 = (W - d.textlength(t, font=f)) / 2; d.text((X0, 1140), t, font=f, fill=YEL)
ZX = X0 + d.textlength("0", font=f) / 2
t = "profitable in both halves · costs included"; f = font("SemiBold", 38); d.text(((W - d.textlength(t, font=f)) / 2, 1360), t, font=f, fill=GREY)

# ---------- scene 5: why
S5c = chipL("WHY A 2ND INDICATOR MAY NOT HELP")
S5h = head("Both tools read the *same price.*", 92)
S5a = sub("VWAP and EMA are both averages of past prices. When they agree, it is often *one signal shown twice.*", y=620, size=46, color=WHITE)
S5b = sub("A filter can't create an edge. It only picks from the trades the idea already gives.", y=960, size=42)
S5x = NL(); ImageDraw.Draw(S5x).text((M, 1250), "Our explanation, not something the test proves", font=font("Regular", 26), fill=GREY)

# ---------- scene 6: CTA
S6 = NL(); draw_rich(ImageDraw.Draw(S6), (M, 420), "Before adding a filter, test *the idea itself.*", font("Black", 84), W - 2 * M, align="center")
S6b = NL(); d = ImageDraw.Draw(S6b)
d.rounded_rectangle((M, 960, W - M, 1130), radius=46, fill=YEL + (255,))
f = font("Black", 54); t = "Follow for honest strategy tests"; d.text(((W - d.textlength(t, font=f)) / 2, 1012), t, font=f, fill=BG)
d.rounded_rectangle((M, 1170, W - M, 1310), radius=46, outline=YEL + (255,), width=4)
f = font("Bold", 48); t = "Free strategy farm coming soon"; d.text(((W - d.textlength(t, font=f)) / 2, 1212), t, font=f, fill=WHITE)

FOOT = NL(); d = ImageDraw.Draw(FOOT); brand(d, W, y=150)
footer(d, W, H, y=1680, size=24)

SC = [(0, 4.0), (4.0, 9.0), (9.0, 14.0), (14.0, 19.0), (19.0, 23.0), (23.0, 27.0)]
ev(0.1, "whoosh"); ev(0.4, "line"); ev(0.9, "pop"); ev(1.6, "pop")
ev(4.3, "pop"); ev(5.0, "pop"); ev(5.7, "pop"); ev(6.6, "circle")
ev(9.0, "whoosh"); ev(9.3, "pop"); ev(9.8, "line"); ev(10.7, "line"); ev(11.8, "pop")
ev(14.0, "whoosh"); ev(14.3, "pop"); ev(14.6, "line"); ev(16.4, "line"); ev(17.0, "pop"); ev(17.2, "circle")
ev(19.0, "whoosh"); ev(19.3, "pop"); ev(20.0, "pop"); ev(21.2, "pop")
ev(23.0, "whoosh"); ev(23.9, "pop")
def sa(t, a, b):
    out = 1 - ease((t - (b - 0.45)) / 0.45)
    return out * (ease((t - a) / 0.45) if a > 0 else 1)
def circ_layer(x, y, r, p):
    L = NL(); ImageDraw.Draw(L).arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * p, fill=YEL + (255,), width=6); return L
def frame(t):
    im = BGI.copy().convert("RGBA")
    a = sa(t, 0, 9.0)
    if a > 0:
        z = 1 + 0.05 * t / 9
        ch = chart.copy()
        lp = ease((t - 0.3) / 1.4)
        ch.alpha_composite(fade_layer(NL(), rib, lp)); ch.alpha_composite(lines_layer(lp))
        p = ease((t - 6.6) / 0.6)
        if p > 0 and t > 4:
            cx, cy = pts[cross]; r = 56
            ImageDraw.Draw(ch).arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * p, fill=WHITE + (255,), width=6)
        ox, oy = int(W * (z - 1) / 2), int(H * (z - 1) / 2)
        ch = ch.resize((int(W * z), int(H * z))).crop((ox, oy, ox + W, oy + H))
        im = fade_layer(im, ch, a * 0.9); im = fade_layer(im, CHN, a)
    a = sa(t, *SC[0])
    if a > 0:
        im = fade_layer(im, C1, a * ease((t - 0.1) / 0.3)); im = fade_layer(im, H1, a * ease(t / 0.25))
        im = fade_layer(im, H1b, a * ease((t - 1.6) / 0.4))
    a = sa(t, *SC[1])
    if a > 0:
        im = fade_layer(im, S2c, a * ease((t - 4.3) / 0.3)); im = fade_layer(im, S2h, a)
        im = fade_layer(im, L_V, a * ease((t - 5.0) / 0.35)); im = fade_layer(im, L_E, a * ease((t - 5.7) / 0.35))
    a = sa(t, *SC[2])
    if a > 0:
        im = fade_layer(im, S3c, a); im = fade_layer(im, S3h, a)
        im = fade_layer(im, halves((t - 9.8) / 1.8), a)
        im = fade_layer(im, S3n, a * ease((t - 11.8) / 0.4))
    a = sa(t, *SC[3])
    if a > 0:
        im = fade_layer(im, S4c, a); im = fade_layer(im, S4h, a)
        im = fade_layer(im, grid(min(1, max(0, (t - 14.6) / 1.6)), ease((t - 16.4) / 0.6)), a)
        im = fade_layer(im, S4r, a * ease((t - 17.0) / 0.4))
        p = ease((t - 17.2) / 0.6)
        if p > 0: im = fade_layer(im, circ_layer(ZX, 1245, 105, p), a)
    a = sa(t, *SC[4])
    if a > 0:
        im = fade_layer(im, S5c, a); im = fade_layer(im, S5h, a)
        im = fade_layer(im, S5a, a * ease((t - 20.0) / 0.4)); im = fade_layer(im, S5b, a * ease((t - 21.2) / 0.4))
        im = fade_layer(im, S5x, a * ease((t - 21.2) / 0.4))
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
