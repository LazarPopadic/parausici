# -*- coding: utf-8 -*-
"""A Latin alphabet in Milorad Paraušić's hand.
Letters that Cyrillic and Latin share are cut out of the names he wrote (his в is b, д is g, г is i, и is u, л is n, р is p).
The others are drawn as pen strokes with his line width and slant, sometimes on top of a letter of his, and then taken
through the same steps as the scan (one pixel per unit, smoothing, tracing), so the edge of the line looks the same.
Units: his own (one page pixel). Baseline 0, y grows downwards. Small letters are about 29 high, capitals about 47."""
import json, io, re, sys
import numpy as np
sys.path.insert(0, "tools"); sys.path.insert(0, "hand")
from PIL import Image, ImageDraw, ImageFilter
from look import loops
import trace

Z = 8                                  # raster pixels per unit
N = json.load(io.open("ink/clean.json", encoding="utf8"))
SL = .27                               # his slant: this far right for every unit up


# ---------- a letter cut out of one of his names ----------
def cut(name, box, base, k=1.0, erase=(), keep=None, dx=0):
    """box = x0,y0,x1,y1 in the name's units; base = y of the writing line; erase = polygons to clear"""
    x0, y0, x1, y1 = box; v = N[name]
    W, H = int((x1 - x0) * Z), int((y1 - y0) * Z)
    m = np.zeros((H, W), bool)
    for c in loops(v["d"]):
        im = Image.new("1", (W, H)); ImageDraw.Draw(im).polygon([((p[0] - x0) * Z, (p[1] - y0) * Z) for p in c], fill=1); m ^= np.asarray(im)
    if erase:
        im = Image.new("1", (W, H)); d = ImageDraw.Draw(im)
        for e in erase:
            P = [(e[0], e[1]), (e[2], e[1]), (e[2], e[3]), (e[0], e[3])] if len(e) == 4 else list(zip(e[::2], e[1::2]))
            d.polygon([((a - x0) * Z, (b - y0) * Z) for a, b in P], fill=1)
        m &= ~np.asarray(im)
    # small scraps of the neighbouring letters go
    lab, info = trace.components(m); ok = np.zeros_like(m)
    for i, inf in enumerate(info):
        if inf and inf[0] > (keep or 6) * Z * Z: ok |= lab == i
    L = [[(x / Z, y / Z) for x, y in l] for l in trace.contours(ok.astype(float), .5)]
    return [[((x + x0 - x0) * k + dx, (y + y0 - base) * k) for x, y in l] for l in L]


# ---------- a letter drawn with the pen ----------
rnd = np.random.default_rng(7)


def spline(P, n=14):
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        # centripetal spacing keeps tight turns from overshooting
        t0 = 0; t1 = t0 + np.hypot(*(b - a)) ** .5 + 1e-6; t2 = t1 + np.hypot(*(c - b)) ** .5 + 1e-6; t3 = t2 + np.hypot(*(d - c)) ** .5 + 1e-6
        for t in np.linspace(t1, t2, n, endpoint=False):
            A1 = (t1 - t) / (t1 - t0) * a + (t - t0) / (t1 - t0) * b; A2 = (t2 - t) / (t2 - t1) * b + (t - t1) / (t2 - t1) * c; A3 = (t3 - t) / (t3 - t2) * c + (t - t2) / (t3 - t2) * d
            B1 = (t2 - t) / (t2 - t0) * A1 + (t - t0) / (t2 - t0) * A2; B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3
            out.append((t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2)
    out.append(P[-1]); return np.array(out)


def smooth_noise(n, step, amp):
    k = max(2, int(n / step) + 2); return np.interp(np.linspace(0, k - 1, n), np.arange(k), rnd.normal(0, amp, k))


def pen(*strokes, w=4.3, slant=SL, base=()):
    """strokes: lists of (x, y) with y UP and the letter upright; slant is added here. base: loops of a letter of his to draw onto"""
    S = 4; pad = 14; pts = []
    for s in strokes:
        s = [(x + slant * y, -y) for x, y in s]; C = spline(s); n = len(C)
        C = C + np.stack([smooth_noise(n, 16, .22), smooth_noise(n, 16, .22)], 1)
        W = w * (1 + smooth_noise(n, 10, .05)); W[:5] *= np.linspace(1.12, 1, 5); W[-5:] *= np.linspace(1, .94, 5)
        # rising strokes run lighter than falling ones
        d = np.gradient(C, axis=0); up = np.clip(-d[:, 1] / (np.hypot(*d.T) + 1e-9), 0, 1); W = W * (1 - .13 * up); pts.append((C, W))
    allp = np.vstack([p for p, _ in pts] + [np.array(l) for l in base]); x0, y0 = np.floor(allp.min(0)) - pad; x1, y1 = np.ceil(allp.max(0)) + pad
    q = 6; im = Image.new("L", (int((x1 - x0) * q), int((y1 - y0) * q))); d = ImageDraw.Draw(im)
    for C, W in pts:
        for (x, y), r in zip(C, W / 2):
            d.ellipse([(x - r - x0) * q, (y - r - y0) * q, (x + r - x0) * q, (y + r - y0) * q], fill=255)
    a = np.asarray(im).copy()
    if base:
        m = np.zeros(a.shape, bool)
        for c in base:
            i = Image.new("1", (a.shape[1], a.shape[0])); ImageDraw.Draw(i).polygon([((p[0] - x0) * q, (p[1] - y0) * q) for p in c], fill=1); m ^= np.asarray(i)
        a[m] = 255
    # the scanner: one pixel per unit, a hard contrast, a little grain
    g = np.asarray(Image.fromarray(a).resize((int(x1 - x0), int(y1 - y0)), Image.BOX)).astype(float) / 255
    g = np.clip((g - .5) * 1.9 + .5 + rnd.normal(0, .07, g.shape) * ((g > .05) & (g < .95)), 0, 1)
    u = Image.fromarray((255 * np.clip(g * 1.12, 0, 1)).astype("uint8")).resize((g.shape[1] * S, g.shape[0] * S), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.9))
    L = trace.contours(np.asarray(u).astype(float) / 255, .44)
    return [[(x / S + x0, y / S + y0) for x, y in l] for l in L if len(l) > 14]


def shift(L, dx=0, dy=0, k=1): return [[(x * k + dx, y * k + dy) for x, y in l] for l in L]


# ---------- the alphabet ----------
def alphabet():
    G = {}
    # his own letters, each from two or more places so that repeats differ
    G["a"] = [cut("toma", (104, 14, 141, 51), 49, .9), cut("jovan", (63, 10, 89, 46), 43.5, .93), cut("sava2", (152, 7, 180, 40), 37, 1.0),
              cut("milovan1", (118, 12, 147, 47), 43.5, .97), cut("t_parausic", (65.5, 32, 85.5, 63), 60.5, 1.04, erase=[(60, 30, 66.6, 64), (84.8, 30, 90, 46)])]
    G["o"] = [cut("drago", (104, 6, 129, 40), 37, .95), cut("toma", (49, 19, 71.5, 51), 49, .97), cut("jovan", (22.5, 17, 41.3, 48), 45, 1.02), cut("radovan2", (218, 19, 239, 46), 43.5, 1.2),
              cut("radovan2", (65.7, 17, 86, 46), 43, 1.12)]
    G["b"] = [cut("savic", (46, 6, 74, 64), 61, .93), cut("radosav", (155, 0, 190, 55), 50, .97, erase=[(150, 44, 162, 56)])]
    G["c"] = [cut("radosav", (111, 16, 131, 51), 47.5, .98, erase=[(108, 16, 115.5, 26)]), cut("savic", (0, 23, 19.5, 60), 58, .88)]
    G["e"] = [cut("vule", (74.5, 0, 96, 38), 35.5, .85), cut("t_pareusic", (88.5, 14, 107, 48), 46, .98), cut("zelen", (63, 10, 79.2, 38), 36, 1.16)]
    G["g"] = [cut("obrad", (121, 22, 148, 81), 54, .98), cut("radovan2", (46, 13, 68, 59), 40.5, 1.13)]
    G["i0"] = [cut("drago", (83, 9, 107, 40), 37.5, .98, erase=[(83, 0, 112, 10.5), (83, 9, 93, 14), (100, 8, 112, 22)]), cut("sava2", (140, 8, 163, 40), 38, 1.05, erase=[(140, 5, 150.5, 14.6), (155, 5, 164, 28)])]
    G["dot"] = [cut("pujo", (88.5, 2, 96, 14.5), 14, .86, keep=3)]
    G["j0"] = [cut("pujo", (69, 15, 97, 70), 48.5, .92, erase=[(92, 10, 100, 40)]), ]
    G["k0"] = [cut("t_skok", (46, 16, 81, 51), 50, .93), cut("t_skok", (120, 14, 158, 51), 50, .86), cut("zivko", (83, 11, 106.5, 42), 40, 1.07)]
    G["n"] = [cut("milic", (66.5, 19, 93, 52), 49.5, 1.0), cut("vule", (50.5, 0, 76, 38), 36, .84), cut("milovan1", (58.5, 15, 81, 46), 43.5, 1.1, erase=[(56, 40, 64, 48)])]
    G["p"] = [cut("t_pareusic", (61, 8, 85, 67), 46.5, .98), cut("drago", (27, 1, 54, 60), 41.5, .94)]
    G["u"] = [cut("milic", (94.5, 20, 117.5, 53), 50.5, 1.0), cut("t_parausic", (136, 32, 159.5, 60), 57, 1.15), cut("savic", (74, 29, 101, 64), 60, .97), cut("milic", (44, 18, 67, 53), 50.5, .97)]
    # capitals of his
    G["M"] = [cut("milic", (0, 5, 44.5, 54), 50, 1.05), cut("milovan1", (0, 7, 44.2, 49), 45.5, 1.18)]
    G["O"] = [cut("obrad", (0, 15, 33.5, 61), 58.5, 1.1)]
    G["P"] = [cut("radosav", (0, 0, 45, 51), 49, .97)]
    G["A"] = [cut("radovan2", (174, 9, 198.5, 45), 43, 1.36)]
    G["J"] = [cut("jovan", (0, 7, 23.5, 45), 42, 1.32)]
    G["B"] = [cut("vule", (0, 0, 30, 42), 40, 1.17)]
    G["T"] = [cut("toma", (0, 0, 54, 51), 45, 1.0, erase=[(20.2, 21, 22, 48, 60, 52, 60, 14, 27, 14, 25.3, 21.5)])]
    # built from his strokes and the pen
    a = G["a"][1]; ax = max(x for l in a for x, y in l)
    G["d"] = [pen([(9.6, 51), (9.9, 38), (9.4, 24), (9.2, 12)], base=shift(a), w=4.4), pen([(12.8, 50), (12.6, 36), (12, 22), (11.8, 10)], base=shift(G["a"][3]), w=4.4)]
    k = G["k0"]
    G["k"] = [pen([(.4, 50), (0, 38), (.3, 27), (.9, 15)], base=k[0], w=4.3), pen([(1, 49), (.6, 38), (1.2, 27), (2, 14)], base=k[1], w=4.2), pen([(-.8, 49), (-.6, 38), (-.4, 27), (.1, 12)], base=k[2], w=4.3)]
    return G


PEN = dict(
    l=[[[(3.4, 50.5), (3.2, 34), (2.8, 16), (3.2, 5), (6.2, .4), (10.4, 2.2), (13.6, 8)]],
       [[(.4, 15), (4.2, 32), (7.4, 46), (6.4, 51.4), (3.6, 47), (3, 30), (2.6, 12), (4, 2.6), (7.6, .4), (12.4, 5.4)]]],
    r=[[[(1.4, 28.6), (1.9, 15), (1.6, .4)], [(1.9, 12), (3.8, 20.6), (7.8, 27.6), (12.2, 28.6), (13.6, 24.8)]],
       [[(-1.4, 24.4), (1.2, 29), (2, 24), (1.8, 12), (1.5, .3)], [(1.8, 13), (4.6, 22), (9, 28.4), (13.2, 27.2)]]],
    s=[[[(13.2, 23.6), (11.8, 28.6), (7, 29.4), (3.4, 25), (5.4, 18.6), (10, 13), (11.8, 6.6), (8.2, .8), (2.6, .6), (-.6, 5)]],
       [[(12.4, 25), (9.8, 29.2), (5.2, 27.8), (4, 22.8), (7.4, 16.8), (11.2, 11), (10.8, 3.8), (5.6, .2), (0, 2.8)]]],
    t=[[[(4.6, 45), (4.2, 30), (3.4, 14), (3.8, 4.4), (6.8, .4), (11, 2.6), (13.6, 7.4)], [(-5, 29.6), (3, 29.8), (11, 31.6)]]],
    v=[[[(-.6, 23.6), (1.8, 28.6), (4, 25.4), (4.6, 13), (6, 1.4), (7.6, 1), (11.4, 12), (14, 23.6), (16.6, 28.8), (19.6, 27.4)]],
       [[(.4, 28.4), (3, 25), (4.2, 12), (5.6, 1), (7.4, 1.2), (11.4, 14), (13.4, 25.6), (16.8, 28.8)]]],
    z=[[[(.8, 24.6), (3, 28.4), (8.4, 27), (14.8, 28.6), (9.4, 17), (.6, 2), (2.2, .6), (8, 2.8), (12.4, .4), (17, 4.4)]]],
    m=[[[(.6, 26), (2.4, 28.6), (2.8, 15), (2, .4)], [(2.6, 13), (5.6, 22.6), (10, 28.4), (12.8, 24.6), (12.6, 12), (12, .6)], [(12.6, 12.4), (15.8, 22.6), (20.4, 28.4), (23, 24.4), (22.4, 11), (23.4, 2.4), (26.4, .6), (30, 5.2)]]],
    D=[[[(5.8, 45), (5.2, 24), (4.6, 1.6)], [(-6, 38.6), (-2, 45), (8, 48), (20, 44.4), (27.6, 32), (26.4, 14), (16, 1.8), (4, .2), (-3.6, 3.4)]]],
    G=[[[(24.4, 36.4), (24, 44.8), (16.2, 48), (6.6, 41), (1.4, 25), (3.2, 8.6), (11.4, .6), (20.4, 5), (25.4, 19)], [(14.6, 20.6), (26, 21.8)], [(25.6, 21), (24.8, 8), (23.8, -5)]]],
    L=[[[(16.4, 41.4), (14, 47.6), (9.6, 44.6), (8.2, 31), (7, 14), (4.4, 2.6), (-.6, .4), (-1.4, 4), (3.6, 4.8), (12, 1.6), (19.4, -.4), (26, 5)]],
       [[(9.4, 48), (8.2, 32), (6.4, 14), (3.4, 2.2), (9.6, 2), (17, .2), (23.4, .6), (26.6, 6)]]],
    N=[[[(-7.4, 4.4), (-4.4, .2), (-.4, 4.6), (2.8, 24), (4.6, 44.8)], [(4.8, 46), (9.6, 27), (15.6, 2.4)], [(15.6, 2), (18, 22), (19.8, 42), (24.4, 47.4)]]],
    R=[],
    S=[[[(20.8, 36.4), (20.4, 44.6), (13.4, 48.2), (5.8, 43.8), (5.2, 34.4), (12.2, 26), (19, 17.6), (18.6, 6.6), (10.4, .2), (1.4, 2.4), (-2.6, 10)]],
       [[(21.6, 38.4), (18.6, 46.6), (10.8, 47.2), (5.8, 40), (8.6, 31.4), (16, 23.6), (19.6, 13.6), (14.8, 2.6), (5, .2), (-2, 6.4)]]],
    U=[[[(-2.4, 38), (.4, 46), (3.8, 41.4), (3, 22), (4, 6), (9.6, .2), (16.2, 5.6), (20.8, 20)], [(22.4, 46.6), (21.4, 24), (21, 6.6), (24, .4), (28.6, 5.4)]]],
    V=[[[(-3, 37.6), (.6, 46.2), (4.4, 41), (7, 20), (10.2, 1.2), (12, 1.4), (17.4, 20), (20.8, 39), (26.4, 47.6)]]],
    Z=[[[(-.4, 38), (3, 46.2), (12, 44.4), (24, 47), (15.4, 28), (-.6, 1.8), (2, .4), (12, 3.4), (20, .2), (27, 5.4)]]],
)


def caron(x, y, k=1): return [(x - 6.2 * k, y + 8.6 * k), (x - .6 * k, y), (x + 6.6 * k, y + 10 * k)]


def acute(x, y, k=1): return [(x - 1.6 * k, y), (x + 3.4 * k, y + 10 * k)]


def build():
    G = alphabet()
    for c, vs in PEN.items():
        if vs: G[c] = [pen(*v) for v in vs]
    # R: his Р with a leg
    G["R"] = [pen([(24.6, 21.4), (32, 11), (41, .8), (47, 4.6)], base=G["P"][0], slant=0, w=4.4)]
    G["K"] = [shift(cut("t_skok", (120, 14, 158, 51), 50, 1.36))]
    return G


if __name__ == "__main__":
    G = build(); json.dump(G, open("hand/glyphs.json", "w"))
    from PIL import ImageFont
    F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 13); q = 4
    S = Image.new("L", (1560, 2600), 255); D = ImageDraw.Draw(S); x = 20; y = 0
    for c in ["a", "o", "b", "c", "d", "e", "g", "i0", "dot", "j0", "k", "l", "m", "n", "p", "r", "s", "t", "u", "v", "z", "A", "B", "D", "G", "J", "K", "L", "M", "N", "O", "P", "R", "S", "T", "U", "V", "Z"]:
        for L in G[c]:
            xs = [p[0] for l in L for p in l]; w = max(xs) - min(xs)
            if x + w * q + 24 > 1550: x = 20; y += 330
            B = np.zeros((330 * 2, int(w * q + 20) * 2), bool)
            for l in L:
                i = Image.new("1", (B.shape[1], B.shape[0])); ImageDraw.Draw(i).polygon([(((a - min(xs)) * q + 4) * 2, (b * q + 220) * 2) for a, b in l], fill=1); B ^= np.asarray(i)
            S.paste(Image.fromarray((255 - 255 * B).astype("uint8")).resize((B.shape[1] // 2, 330), Image.LANCZOS), (int(x), y)); D.text((x, y + 4), c, fill=0, font=F)
            D.line((x, y + 220, x + w * q, y + 220), fill=170); D.line((x, y + 220 - 29 * q, x + 6, y + 220 - 29 * q), fill=120); x += w * q + 26
    S.crop((0, 0, 1560, y + 330)).save("hand/sheet.png"); print(y + 330)
