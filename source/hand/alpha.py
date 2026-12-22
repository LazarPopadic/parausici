# -*- coding: utf-8 -*-
"""A Latin alphabet in Milorad Paraušić's hand (second version).
Cut letters: Cyrillic letters of his that are also Latin ones (в = b, д = g, г = i, и = u, л = n, р = p ...).
Pen letters: drawn with his line width, his slant and the look of the scan, for the ones Cyrillic lacks.
A glyph is a list of closed loops, baseline at y 0, y growing downwards, in his units (one page pixel).
Small letters are about 29 high, capitals about 47, his line is about 2.75 wide."""
import json, io, sys
import numpy as np
sys.path.insert(0, "tools"); sys.path.insert(0, "hand")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from look import loops
import trace

Z = 8
N = json.load(io.open("ink/clean.json", encoding="utf8"))
LINE = 2.75


def fill(L, W, H, f):
    """loops -> bool raster, even-odd; f maps a point to pixels"""
    m = np.zeros((H, W), bool)
    for c in L:
        if len(c) < 3: continue
        i = Image.new("1", (W, H)); ImageDraw.Draw(i).polygon([f(p) for p in c], fill=1); m ^= np.asarray(i)
    return m


def disc(m, r, grow):
    """grow or shrink a raster by r pixels with a round brush"""
    if r < .5: return m
    a = m if grow else ~m; o = a.copy(); R = int(np.ceil(r))
    for dy in range(-R, R + 1):
        w = r * r - dy * dy
        if w < 0: continue
        w = int(np.sqrt(w)); s = np.zeros_like(a)
        if dy >= 0: s[dy:] = a[:a.shape[0] - dy]
        else: s[:dy] = a[-dy:]
        c = np.cumsum(np.pad(s.astype(np.int32), ((0, 0), (w + 1, w))), axis=1); o |= (c[:, 2 * w + 1:] - c[:, :-(2 * w + 1)]) > 0
    return o if grow else ~o


def to_loops(m, x0, y0, blur=0):
    im = Image.fromarray((m * 255).astype("uint8"))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur * Z))
    return [[(x / Z + x0, y / Z + y0) for x, y in l] for l in trace.contours(np.asarray(im).astype(float) / 255, .5) if len(l) > 20]


# ---------- a letter cut out of one of his names ----------
def cut(name, box, base, k=1.0, erase=(), least=5):
    x0, y0, x1, y1 = box; pad = 2; X0, Y0 = x0 - pad, y0 - pad; W, H = int((x1 - x0 + 2 * pad) * Z), int((y1 - y0 + 2 * pad) * Z)
    m = fill(loops(N[name]["d"]), W, H, lambda p: ((p[0] - X0) * Z, (p[1] - Y0) * Z))
    m[:pad * Z] = 0; m[-pad * Z:] = 0; m[:, :pad * Z] = 0; m[:, -pad * Z:] = 0
    for e in erase:
        P = [(e[0], e[1]), (e[2], e[1]), (e[2], e[3]), (e[0], e[3])] if len(e) == 4 else list(zip(e[::2], e[1::2]))
        m &= ~fill([P], W, H, lambda p: ((p[0] - X0) * Z, (p[1] - Y0) * Z))
    lab, info = trace.components(m); ok = np.zeros_like(m)
    for i, inf in enumerate(info):
        if inf and inf[0] > least * Z * Z: ok |= lab == i
    # enlarging a letter would thicken its line, shrinking would thin it: bring the line back to its own width
    d = LINE * (1 / k - 1) / 2 * Z
    if abs(d) > .5: ok = disc(ok, abs(d), d > 0)
    return [[(x * k, (y - base) * k) for x, y in l] for l in to_loops(ok, X0, Y0, .12)]


# ---------- the pen ----------
rnd = np.random.default_rng(11)


def lean(y, a=.19, b=.0045): return a * y + b * np.maximum(0, np.asarray(y) - 12) ** 2


def spline(P, n=16):
    P = np.array(P, float)
    if len(P) == 2: return np.linspace(P[0], P[1], 24)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        t0 = 0; t1 = t0 + np.hypot(*(b - a)) ** .5 + 1e-6; t2 = t1 + np.hypot(*(c - b)) ** .5 + 1e-6; t3 = t2 + np.hypot(*(d - c)) ** .5 + 1e-6
        for t in np.linspace(t1, t2, n, endpoint=False):
            A1 = (t1 - t) / (t1 - t0) * a + (t - t0) / (t1 - t0) * b; A2 = (t2 - t) / (t2 - t1) * b + (t - t1) / (t2 - t1) * c; A3 = (t3 - t) / (t3 - t2) * c + (t - t2) / (t3 - t2) * d
            B1 = (t2 - t) / (t2 - t0) * A1 + (t - t0) / (t2 - t0) * A2; B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3
            out.append((t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2)
    out.append(P[-1]); return np.array(out)


def even(C, step=.35):
    """points at equal distances along the stroke"""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; t = np.arange(0, s[-1], step); return np.stack([np.interp(t, s, C[:, 0]), np.interp(t, s, C[:, 1])], 1)


def wander(n, step, amp):
    k = max(4, int(n / step) + 3); v = rnd.normal(0, amp, k); x = np.linspace(0, k - 1.001, n); i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f)
    return v[i] * (1 - f) + v[np.minimum(i + 1, k - 1)] * f


def pen(*strokes, w=2.62, slant=lean, base=()):
    """strokes: lists of (x, y), y UP, letter upright; the slant is added here. base: a letter of his to draw onto."""
    pts = []; pad = 6
    for s in strokes:
        C = even(spline([(x + (float(slant(y)) if slant else 0), -y) for x, y in s])); n = len(C)
        C = C + np.stack([wander(n, 22, .22), wander(n, 22, .22)], 1)
        d = np.gradient(C, axis=0); up = np.clip(-d[:, 1] / (np.hypot(*d.T) + 1e-9), 0, 1)
        W = w * (1 + wander(n, 14, .085)) * (1 - .15 * up); t = np.arange(n) * .35
        W *= 1 + .16 * np.exp(-t / 2.2); W *= 1 - .12 * np.exp(-(t[-1] - t) / 2.5); pts.append((C, W))
    allp = np.vstack([p for p, _ in pts] + [np.array(l) for l in base]); x0, y0 = np.floor(allp.min(0)) - pad; x1, y1 = np.ceil(allp.max(0)) + pad
    sx, sy = rnd.uniform(0, 1, 2); x0 -= sx; y0 -= sy; Wd, Hd = int(np.ceil(x1 - x0)), int(np.ceil(y1 - y0))
    im = Image.new("L", (Wd * Z, Hd * Z)); d = ImageDraw.Draw(im)
    for C, W in pts:
        for (x, y), r in zip(C, W / 2): d.ellipse([(x - r - x0) * Z, (y - r - y0) * Z, (x + r - x0) * Z, (y + r - y0) * Z], fill=255)
    a = np.asarray(im) > 0
    if base: a = a | fill(base, a.shape[1], a.shape[0], lambda p: ((p[0] - x0) * Z, (p[1] - y0) * Z))
    # the scanner: a slightly soft lens, one pixel per unit, a little grain; then the same enlarging and tracing as his names
    g = Image.fromarray((a * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.5 * Z)).resize((Wd, Hd), Image.BOX); g = np.asarray(g).astype(float) / 255
    g = np.clip((g - .5) * 1.35 + .5 + rnd.normal(0, .075, g.shape) * ((g > .06) & (g < .97)), 0, 1)
    u = Image.fromarray((255 * g).astype("uint8")).resize((Wd * 4, Hd * 4), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.9))
    L = trace.contours(np.asarray(u).astype(float) / 255, .44); out = []
    for l in L:
        p = np.array(l); ar = abs(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])) / 2 / 16
        if ar > .5: out.append([(x / 4 + x0, y / 4 + y0) for x, y in l])
    return out


def join(*Ls):
    """several pieces -> one outline"""
    P = np.vstack([np.array(l) for L in Ls for l in L]); x0, y0 = P.min(0) - 2; x1, y1 = P.max(0) + 2; W, H = int((x1 - x0) * Z), int((y1 - y0) * Z); m = np.zeros((H, W), bool)
    for L in Ls: m |= fill(L, W, H, lambda p: ((p[0] - x0) * Z, (p[1] - y0) * Z))
    return to_loops(m, x0, y0, .15)


def move(L, dx=0, dy=0, k=1): return [[(x * k + dx, y * k + dy) for x, y in l] for l in L]


def zero(L):
    """left edge to x 0"""
    m = min(x for l in L for x, y in l); return move(L, -m)


def box(L): p = np.array([q for l in L for q in l]); return p.min(0), p.max(0)


# ---------- his own letters ----------
def his():
    G = {}
    # the a's whose tail is plainest, so they cannot be taken for an o
    G["a"] = [cut("toma", (104, 14, 141, 51), 49, .88), cut("radovan2", (22, 17, 46.6, 48), 45, 1.1, erase=[(20, 14, 31.6, 14, 28.6, 26, 26.6, 33, 24.6, 37, 20, 40), (26, 45.8, 34, 50), (39.6, 37.4, 48, 37.4, 48, 50, 38.6, 50, 37.6, 43)]),
              cut("sava2", (152, 7, 180, 40), 37.4, 1.0, erase=[(150, 5, 160, 5, 160, 18, 150, 18), (150, 18, 157.6, 18, 156.4, 30, 155.6, 40, 150, 40), (171.4, 30.6, 182, 30.6, 182, 42, 169, 42, 169.2, 36)]),
              cut("marko", (27, 5, 54.6, 37), 35.0, 1.08, erase=[(51.4, 26, 56, 40), (24, 2, 33.4, 2, 29.6, 15, 24, 17)]), cut("mina", (76, 9, 103, 38), 36, 1.12, erase=[(93.6, 26, 104, 26, 104, 39, 90.4, 39, 91.4, 32.4)])]
    G["d0"] = [G["a"][0], cut("t_pareusic", (37, 17, 67, 50), 47.6, .97, erase=[(65.4, 17, 70, 34), (63.4, 41.4, 70, 41.4, 70, 52, 62, 52)]), cut("jovan", (63, 10, 89, 46), 43.7, .93)]
    G["o"] = [cut("drago", (104, 6, 129, 40), 37.6, .95, erase=[(103, 4, 108.4, 11.4)]), cut("toma", (49, 19, 71.5, 51), 49.4, .97), cut("jovan", (22.5, 17, 41.3, 48), 45.4, 1.02),
              cut("radovan2", (218, 19, 239, 46), 44, 1.18), cut("radovan2", (65.7, 17, 86, 46), 43.6, 1.1, erase=[(64, 14, 68.8, 14, 68.8, 27.4, 66.4, 31, 64, 31)]), cut("zivko", (104, 12, 124, 43), 40.8, 1.05)]
    G["b"] = [cut("savic", (46, 6, 74, 64), 61.6, .92), cut("radosav", (155, 0, 190, 55), 50.4, .97, erase=[(150, 44, 162.2, 44, 163.4, 49, 160, 56, 150, 56), (150, 8, 158, 8, 158, 36, 150, 36)]),
              cut("radovan2", (85.4, 0, 106, 44), 41.4, 1.16)]
    G["c"] = [cut("radosav", (109, 16, 131, 51), 48, .98, erase=[(106, 14, 113.9, 14, 113.9, 32, 111.7, 38, 111.2, 52, 106, 52), (129.2, 37, 133, 52)]), cut("savic", (0, 23, 20.4, 60), 58, .87)]
    G["e"] = [cut("vule", (74.5, 0, 96, 38), 35.6, .84), cut("t_pareusic", (88.5, 14, 107, 48), 46, .97), cut("zelen", (63, 10, 79.4, 38), 36.2, 1.15), cut("zelen", (25, 13, 42.6, 38), 36.2, 1.24, erase=[(41, 13, 44, 30)])]
    G["g"] = [cut("obrad", (121, 22, 148, 81), 53.6, .98), cut("radovan2", (46, 13, 68, 59), 40.6, 1.12, erase=[(64.6, 30, 70, 46)]), cut("radovan2", (194, 13, 219, 64), 40.4, 1.1, erase=[(192, 24, 198, 24, 198, 34, 192, 34), (216.6, 24, 222, 44)])]
    # his г without the bar: a dotless i
    G["i"] = [cut("drago", (83, 9, 107, 40), 38, .97, erase=[(80, 0, 112, 0, 112, 10.4, 80, 10.4), (99.6, 8, 112, 27.6), (104.4, 20, 112, 42)]),
              cut("savic", (88, 29, 101, 64), 60.4, .96, erase=[(86, 28, 94.2, 28, 92.6, 42, 90.2, 50.4, 89.6, 66, 86, 66)]),
              cut("milic", (104.4, 20, 117.5, 53), 50.8, 1.0, erase=[(100, 18, 108.6, 18, 106.8, 36, 104.6, 42, 100, 43)])]
    G["dot"] = [cut("pujo", (88.5, 2, 96, 14.5), 14, .82, least=2)]
    G["j"] = [cut("pujo", (69, 15, 97, 70), 49, .92, erase=[(92.6, 10, 100, 70)]), cut("t_parausic", (85, 33, 106.9, 85), 58, 1.05, erase=[(82, 30, 100.6, 30, 98, 44, 93.8, 55.4, 90, 58.6, 82, 60)])]
    G["k0"] = [cut("t_skok", (46, 16, 81, 51), 50.4, .92), cut("t_skok", (120, 14, 158, 51), 50.4, .85), cut("zivko", (83, 11, 104.4, 42), 40, 1.06, erase=[(103, 11, 107, 32)])]
    G["n"] = [cut("milic", (66.5, 19, 93, 52), 50, .99), cut("milisav", (64, 9, 89.4, 34), 32.4, 1.2, erase=[(84.2, 9, 92, 9, 92, 36, 86.6, 36, 85.4, 26.4)]), cut("vule", (50.5, 0, 76, 38), 36.4, .83, erase=[(48, 0, 58, 0, 55.4, 24, 53, 30, 48, 30)]),
              cut("milic", (66.5, 19, 93, 52), 50, 1.0)]
    G["p"] = [cut("t_pareusic", (61, 8, 85, 67), 47, .97, erase=[(58, 24, 67.4, 24, 66.6, 36, 64.6, 50, 58, 50)]), cut("lazar5", (111, 5, 137, 62), 48, 1.0), cut("marko", (47, 4, 75, 48), 35, 1.14, erase=[(44, 0, 57, 0, 53.4, 24, 50, 34, 44, 36)])]
    G["u"] = [cut("milic", (94.5, 20, 117.5, 53), 51, .98), cut("t_parausic", (136, 32, 159.5, 60), 57.6, 1.12, erase=[(152.8, 50, 158, 42, 160, 42, 160, 62, 152.8, 62)]), cut("savic", (74, 29, 101, 64), 60.4, .96), cut("milic", (44.6, 18, 67, 53), 51, .97, erase=[(42, 34, 45.6, 48)])]
    # capitals
    G["M"] = [cut("milic", (0, 5, 44.5, 54), 50.4, 1.04), cut("milovan1", (0, 7, 44.2, 49), 46, 1.18)]
    G["O"] = [cut("obrad", (0, 15, 33.5, 61), 58.8, 1.09)]
    G["P"] = [cut("radosav", (0, 0, 45, 51), 49.4, .96, erase=[(34.6, 30, 46, 26, 48, 52, 34.6, 52)]), cut("radovan2", (0, 12, 30.4, 46), 44, 1.42, erase=[(24, 34, 30, 24, 32, 24, 32, 48, 24, 48)])]
    G["A"] = [cut("radovan2", (174, 9, 198.5, 45), 43, 1.36, erase=[(194.6, 30, 200, 46)])]
    G["J"] = [cut("jovan", (0, 7, 23.5, 45), 42.4, 1.3)]
    G["B"] = [cut("vule", (0, 0, 30, 42), 40.4, 1.16, erase=[(-1, 12, 6.4, 12, 6.4, 19.8, -1, 19.8)])]
    G["T"] = [cut("toma", (0, 0, 54, 51), 45.4, 1.02, erase=[(19.4, 48, 19.4, 40, 22.4, 25, 25.4, 20.6, 28, 14, 60, 14, 60, 54, 19.4, 54)])]
    G["K"] = [cut("t_skok", (120, 14, 158, 51), 50.6, 1.34)]
    G["-"] = [cut("radovan2", (153, 26, 173, 33), 43, 1.0)]
    return G


# ---------- letters for the pen: (x, y) with y up, upright ----------
PEN = dict(
    l=[[[(-1, 9), (5, 28), (9.4, 43), (9, 50.4), (5.8, 50.6), (3.8, 42), (2.6, 24), (2.4, 8), (4.8, .9), (8.6, 1.8), (12.4, 7.2)]],
       [[(5, 50.6), (3.6, 36), (2.4, 18), (2.6, 6), (5.2, .7), (8.8, 1.8), (12, 6.8)]],
       [[(.4, 13), (5.2, 31), (8.4, 44), (7.4, 49), (4.6, 47), (3, 34), (2, 17), (2.2, 5), (5, .5), (9.4, 3.2)]]],
    r=[[[(1.6, 28.8), (2.2, 16), (1.8, .4)], [(2.2, 14.6), (4.6, 23.4), (8.4, 28.6), (12, 28.4), (13, 25)]],
       [[(-1.8, 23.6), (1.4, 28.8), (2.4, 24), (2.2, 12), (1.6, .3)], [(2.3, 15), (5.4, 23.8), (9.4, 28.8), (12.8, 26.8)]]],
    s=[[[(12.8, 24.2), (11.2, 28.6), (7, 29), (4.4, 25), (6.2, 19), (9.8, 13.4), (11, 6.8), (7.8, .9), (2.8, .8), (-.6, 4.8)]],
       [[(12.2, 25.4), (9.2, 29.2), (5.4, 27.4), (5, 22.4), (8, 16.6), (11, 10.4), (10.2, 3.6), (5.4, .3), (.2, 3)]]],
    t=[[[(4.6, 43.4), (3.6, 28), (2.6, 13), (3, 4.2), (5.8, .5), (9.4, 2), (12.4, 6.8)], [(-5, 30.4), (3, 31), (11.4, 32.8), (12.6, 29.8)]],
       [[(4.8, 42.2), (3.4, 26), (2.6, 11), (3.4, 2.6), (6.6, .5), (11, 4.2)], [(-4.4, 29.6), (4, 31.2), (12.4, 32)]]],
    v=[[[(-.4, 23.8), (2, 28.8), (4.4, 25.4), (4.8, 13.6), (5.8, 2.4), (7.4, .8), (10.8, 8.6), (13.2, 19.4), (15.2, 28), (18.8, 27.4)]],
       [[(.8, 28.4), (3.4, 25), (4.2, 13), (5.4, 1.6), (7.2, 1), (11, 11), (13.4, 23), (16.4, 29.2)]]],
    z=[[[(.4, 24.8), (2.6, 28.6), (8, 27.4), (14, 28.8), (9, 17.8), (.6, 1.8), (3.4, 1.8), (8.6, 1.4), (13, .4), (16.8, 4.2)]],
       [[(.8, 26.8), (6.6, 28.2), (13.4, 28.2), (7.6, 14.8), (.2, 1.2), (4.6, 2.4), (10.6, .8), (15.4, 2.4)]]],
    m=[[[(-.6, 24.4), (2.2, 28.8), (3.2, 23), (2.6, 11), (1.8, .4)], [(2.8, 13.6), (6.2, 23.6), (10.2, 28.8), (12.8, 25), (12.4, 13), (11.6, .6)], [(12.4, 13.4), (16, 23.6), (20, 28.8), (22.6, 25), (22.2, 12), (22.6, 3.2), (25.2, .5), (28.8, 4.6)]]],
    # his л could pass for an n, but whoever reads Cyrillic would take it for an l; so the n is made like the m
    n=[[[(-.8, 24), (2, 28.8), (3.2, 23), (2.6, 11), (1.8, .4)], [(2.8, 13.6), (6.4, 23.8), (10.6, 28.8), (13.2, 25), (12.6, 12), (13, 3.2), (15.6, .5), (19.4, 4.8)]],
       [[(1.8, 28.6), (2.2, 15), (1.6, .4)], [(2.2, 12.6), (5.6, 22.4), (10.2, 28.4), (13.4, 25.6), (12.8, 13), (12.8, 4), (15, .6), (19.6, 3.6)]],
       [[(-1.4, 22.6), (1.4, 28.4), (2.8, 25), (2.6, 13), (1.6, .2)], [(2.6, 11), (5.2, 20), (9.8, 28.2), (13, 26.4), (12.8, 14), (12.2, 5), (14.2, .6), (18.2, 3.4)]]],
    D=[[[(7.6, 44.4), (6.8, 24), (5.4, 1.4)], [(-4.4, 37.6), (-1, 44.4), (8.6, 47.6), (20, 43.8), (27, 31), (25.6, 13.6), (15.6, 2), (4.4, .4), (-3, 3.6)]]],
    G=[[[(23.4, 36.4), (22.2, 44.6), (15, 47.6), (6, 40), (1.6, 25), (3.6, 8.4), (11.4, .8), (19.4, 5), (23.2, 18.6)], [(13.6, 19.8), (24.6, 21)], [(24.2, 20.4), (23.4, 8), (22.4, -4)]]],
    L=[[[(17.4, 39.4), (16, 46.6), (11.4, 46.4), (9.2, 36), (8.6, 20), (6.4, 6.4), (1, .3), (-3, 3), (1, 6), (9, 2.8), (17, -.2), (24.4, 4.8)]],
       [[(11, 47.6), (9.4, 32), (7.4, 14), (4, 1.8), (10, 2.4), (17.4, .2), (23.4, .8), (26.4, 5.8)]]],
    N=[[[(-7.6, 4.4), (-4, .3), (.4, 4.8), (3.6, 24), (5.6, 44.8)], [(5.8, 45.4), (10.4, 27), (16.4, 2.2)], [(16.4, 2), (19, 21), (21, 40), (25.6, 46.8)]]],
    S=[[[(20, 36.6), (19.2, 44.8), (13, 47.8), (7, 43.4), (6.8, 34.4), (12.6, 26), (18.6, 17.6), (18.4, 7), (11, .4), (2.4, 1.6), (-2.6, 9)]],
       [[(20.6, 38.8), (17.4, 46.6), (10.6, 46.8), (7, 39.4), (9.8, 31), (16.2, 23.2), (19.2, 13.4), (14.6, 2.6), (5.4, .3), (-1.6, 6)]]],
    U=[[[(-2, 37.4), (1.2, 45.4), (4.8, 41), (4.2, 22), (5, 6.4), (10.4, .6), (16.8, 6), (21.6, 21)], [(23, 46), (22.2, 24), (21.8, 6.4), (24.8, .6), (29.2, 5.4)]]],
    V=[[[(-2, 37.6), (1.2, 45.6), (5, 41), (7.6, 22), (10.4, 1.8), (12, 1.4), (17.4, 20), (21.6, 38), (27, 47)]]],
    Z=[[[(-.6, 37.6), (3, 45.6), (11, 44), (22.4, 46.8), (14, 27), (-.6, 2), (3, 2.4), (10, 3.6), (18, .4), (25.6, 5.2)]]],
)


def marks(kind, x, y):
    """the sign above a letter: x middle, y its lowest point (y up), already slanted"""
    if kind == "caron": return pen([(x - 4.4, y + 7.6), (x - .4, y), (x + 5.8, y + 8.8)], w=2.55, slant=None)
    if kind == "acute": return pen([(x - .6, y), (x + 3.2, y + 8.6)], w=2.75, slant=None)
    if kind == "bar": return pen([(x - 7, y), (x, y + .6), (x + 7.4, y + 1.6)], w=2.6, slant=None)


def alphabet():
    G = his()
    for c, vs in PEN.items(): G[c] = [pen(*v, slant=(lambda y: lean(y, .19, .0022)) if c.isupper() else lean) for v in vs]
    G["a"] = [zero(g) for g in G["a"]]; D0 = [zero(g) for g in G.pop("d0")]
    # three of them get the whole downstroke and tail that his clearest a has
    for i, st in ((1, [(20.6, 25.4), (18.8, 15), (16.2, 5), (18, .7), (22, 2), (26, 8.4)]), (2, [(15.6, 27), (17.8, 17), (14.6, 6), (16.4, .8), (20.6, 2), (24.8, 8.4)]), (4, [(21.4, 24.6), (19.8, 14), (17.2, 5), (19, .7), (23, 2.2), (27.6, 8.8)])):
        G["a"][i] = zero(pen(st, base=G["a"][i], slant=None, w=2.5))
    # d: his a with a tall stem
    d = []
    for i, (xt, yt, xm, xb) in ((0, (27.4, 51, 19.4, 15)), (1, (28.4, 50, 19.6, 14.6)), (2, (27, 51.5, 17.4, 12.6))):
        d.append(pen([(xt, yt), ((xt + xm) / 2 - .4, 37), (xm, 24), (xb, 9)], base=D0[i], slant=None))
    G["d"] = d
    # k: his к with the stem carried up
    k = [zero(g) for g in G.pop("k0")]
    G["k"] = [pen([(15, 51), (9.6, 38), (5.6, 25), (3.8, 16)], base=k[0], slant=None), pen([(14.8, 50), (9.8, 38), (6.2, 26), (4.4, 15)], base=k[1], slant=None), pen([(14.6, 50.6), (9.4, 38), (6, 25), (3.6, 13)], base=k[2], slant=None)]
    G["B"] = [pen([(9.2, 45.4), (12.6, 43.4), (16.4, 42.6)], base=zero(G["B"][0]), slant=None)]
    # R: his Р with a leg
    G["R"] = [pen([(23.4, 20), (29, 11), (35.6, 1.4), (40.4, 1.6), (43.4, 5.6)], base=zero(G["P"][0]), slant=None), pen([(19.4, 22.4), (23.4, 16.4), (28.4, 8), (34.4, .8), (40, 3.4)], base=zero(G["P"][1]), slant=None)]
    dot = zero(G.pop("dot")[0])
    for c in "ij":
        out = []
        for g in G[c]:
            g = zero(g); p = np.array([q for l in g for q in l]); top = p[p[:, 1] < p[:, 1].min() + 5]; x, y = top[:, 0].mean(), top[:, 1].min(); out.append(join(g, move(dot, x - .4, y - 4.6)))
        G[c + "0"] = [zero(g) for g in G[c]]; G[c] = out
    top = lambda g, d=6: (lambda p: (float(p[p[:, 1] < p[:, 1].min() + d][:, 0].mean()), float(-p[:, 1].min())))(np.array([q for l in g for q in l]))
    for c, base, kind in (("č", "c", "caron"), ("ć", "c", "acute"), ("š", "s", "caron"), ("ž", "z", "caron"), ("Š", "S", "caron"), ("Ž", "Z", "caron")):
        G[c] = []
        for g in G[base]:
            (x0, _), (x1, _) = box(g); x, y = top(g); x = (x0 + x1) / 2 + (5 if base.islower() else 8); G[c].append(join(g, marks(kind, x, y + 3.6)))
    G["đ"] = [join(g, marks("bar", box(g)[1][0] - 7 + (0 if i else -2), 40.4)) for i, g in enumerate(G["d"])]
    G["Đ"] = [join(g, marks("bar", 11, 23)) for g in G["D"]]
    return {c: [zero(g) for g in v] for c, v in G.items()}


def sheet(G, out, order=None, q=4, W=1560, rh=300, bl=200):
    F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 13); S = Image.new("L", (W, 4000), 255); D = ImageDraw.Draw(S); x = 20; y = 0
    for c in order or sorted(G):
        for i, L in enumerate(G[c]):
            (x0, _), (x1, _) = box(L); w = x1 - x0
            if x + w * q + 24 > W - 10: x = 20; y += rh
            m = fill(L, int(w * q + 20) * 2, rh * 2, lambda p: (((p[0] - x0) * q + 4) * 2, (p[1] * q + bl) * 2))
            S.paste(Image.fromarray((255 - 255 * m).astype("uint8")).resize((m.shape[1] // 2, rh), Image.LANCZOS), (int(x), y)); D.text((x, y + 4), f"{c}{i}", fill=0, font=F)
            D.line((x, y + bl, x + w * q, y + bl), fill=170); D.line((x, y + bl - 29 * q, x + 6, y + bl - 29 * q), fill=120); x += w * q + 26
    S.crop((0, 0, W, y + rh)).save(out); print(out, y + rh)


if __name__ == "__main__":
    G = alphabet(); json.dump(G, open("hand/alpha.json", "w"))
    low = ["a", "o", "b", "c", "č", "ć", "d", "đ", "e", "g", "i", "j", "k", "l", "m", "n", "p", "r", "s", "š", "t", "u", "v", "z", "ž"]
    cap = ["A", "B", "D", "Đ", "G", "J", "K", "L", "M", "N", "O", "P", "R", "S", "Š", "T", "U", "V", "Z", "Ž", "-"]
    sheet(G, "hand/s_low.png", low); sheet(G, "hand/s_cap.png", cap, rh=280, bl=215)
