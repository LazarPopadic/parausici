# -*- coding: utf-8 -*-
"""Write a name with the alphabet: his spacing, partly joined letters, and no two copies of a letter quite alike."""
import json, io, sys, hashlib
import numpy as np
sys.path.insert(0, "tools"); sys.path.insert(0, "hand")
from PIL import Image, ImageDraw, ImageFont
from alpha import fill, to_loops, Z
import trace
from multiprocessing import Pool

G = json.load(open("hand/alpha.json"))
# which drawings of a letter to use first
PICK = {"p": [2, 0, 1], "a": [0, 1, 2, 3, 4], "o": [0, 3, 4, 2, 1, 5], "l": [0, 1, 2], "e": [1, 0, 3, 2], "n": [0, 1, 2], "u": [0, 1, 2, 3], "i": [0, 2, 1], "k": [1, 0, 2], "g": [1, 0, 2], "ć": [1, 0], "č": [1, 0], "c": [1, 0], "L": [0, 1], "R": [0, 1], "P": [0, 1], "M": [0, 1], "S": [1, 0]}
JOINS = set("acčćdđehiklmntuzžLMAKRZŽ")        # letters that leave the line with a stroke to the right
TOP, BOT = -72, 30                           # rows a letter can occupy


def profile(L):
    """leftmost and rightmost ink for every row"""
    p = np.array([q for l in L for q in l]); x0 = p[:, 0].min() - 1; x1 = p[:, 0].max() + 1; q = 3
    m = fill(L, int((x1 - x0) * q) + 2, (BOT - TOP) * q, lambda t: ((t[0] - x0) * q, (t[1] - TOP) * q)); m = m.reshape(BOT - TOP, q, -1).any(1)
    has = m.any(1); lo = np.where(has, m.argmax(1) / q + x0, np.inf); hi = np.where(has, (m.shape[1] - 1 - m[:, ::-1].argmax(1)) / q + x0, -np.inf); return lo, hi


def widen(v, r, f):
    o = v.copy()
    for d in range(1, r + 1):
        o[d:] = f(o[d:], v[:-d]); o[:-d] = f(o[:-d], v[d:])
    return o


def vary(L, r, amt=1.0):
    """a letter written again: a little larger or smaller, steeper or flatter, and gently bent"""
    s = 1 + r.normal(0, .022) * amt; sx = s * (1 + r.normal(0, .02) * amt); sh = r.normal(0, .022) * amt; an = r.normal(0, .012) * amt
    a1, a2, b1, b2 = r.uniform(0, 6.28, 4); w1, w2 = r.uniform(.05, .11, 2); A = .55 * amt; c, n = np.cos(an), np.sin(an); out = []
    for l in L:
        p = np.array(l, float); x, y = p[:, 0] * sx - p[:, 1] * sh, p[:, 1] * s; x, y = x * c - y * n, x * n + y * c
        out.append(np.stack([x + A * np.sin(y * w1 + a1) + .4 * A * np.sin(x * .16 + a2), y + .7 * A * np.sin(x * w2 + b1) + .3 * A * np.sin(y * .15 + b2)], 1).tolist())
    return out


def write(text, seed=None, tight=0, amt=1.0, fix=None):
    """-> loops with the writing line at y 0"""
    r = np.random.default_rng(int(hashlib.md5((text if seed is None else str(seed) + text).encode("utf8")).hexdigest()[:8], 16)); used = {}; x = 0; prev = None; out = []; drift = r.normal(0, .012); dy = 0
    fix = fix or {}
    for i, ch in enumerate(text):
        if ch == " ": x += 17 + r.normal(0, 1); prev = None; continue
        pick = [k for k in PICK.get(ch, range(len(G[ch]))) if k < len(G[ch])]; k = fix.get(i, pick[used.get(ch, 0) % len(pick)]); used[ch] = used.get(ch, 0) + 1
        L = vary(G[ch][k], r, amt); m = min(p[0] for l in L for p in l); L = [[(a - m, b) for a, b in l] for l in L]
        if ch == "-":
            x += 9; L = [[(a + x, b + r.normal(0, .01)) for a, b in l] for l in L]; out += L; x = max(p[0] for l in L for p in l) + 10; prev = None; continue
        dy = .6 * dy + r.normal(0, .55); lo, hi = profile(L)
        if prev is None: at = x
        else:
            pc, ph = prev; rows = np.arange(TOP, BOT); mid = (rows > -31) & (rows < 3); up = rows <= -31
            a, b = widen(ph, 2, np.maximum), widen(lo, 2, np.minimum); gap = lambda z: np.min((b - a)[z & np.isfinite(a) & np.isfinite(b)], initial=np.inf)
            joined = pc in JOINS and r.random() < .72
            want = ((.3 if pc == "a" else -.5) if joined else 2.2 if pc in JOINS else 3.7) + r.normal(0, .5) - tight
            at = max(want - gap(mid), 1.5 - gap(up)) if np.isfinite(gap(mid)) else want + ph[np.isfinite(ph)].max()
            # never tuck a letter far under the one before it, and never leave a hole
            w = ph[(rows > -31) & (rows < 3) & np.isfinite(ph)]
            left = lo[(rows > -31) & (rows < 3)].min()         # a loop hanging below the line does not count as the letter's edge
            if len(w): at = max(at, np.percentile(w, 55) + (2.8 if pc.isupper() else 2.6 if pc == "a" else 1.9) - left); at = min(at, w.max() + 7 - left)
        y = dy - drift * at
        out += [[(p[0] + at, p[1] + y) for p in l] for l in L]; prev = (ch, hi + at); x = at + max(p[0] for l in L for p in l)
    return out


def path(loops, eps):
    """like trace.path, but with steps instead of positions: a third fewer bytes"""
    out = []; s = 1 / trace.UP; f = lambda v: ("%.1f" % v).rstrip("0").rstrip(".").replace("-0.", "-.").replace("0.", ".", 1) if abs(v) < 1 else ("%.1f" % v).rstrip("0").rstrip(".")
    g = lambda v: (lambda t: "0" if t in ("", "-", "-0", ".", "-.") else t)(f(v))
    for l in loops:
        P = trace.rdp(l, eps) * s
        if len(P) < 3: continue
        M = (P + np.roll(P, -1, 0)) / 2; c = np.round(M[-1], 1); d = "M" + g(c[0]) + " " + g(c[1]) + "q"; first = True
        for p, m in zip(P, M):
            a = np.round(p - c, 1); b = np.round(m - c, 1); t = "".join((x if x[0] == "-" or first and i == 0 else " " + x) for i, x in enumerate(map(g, (a[0], a[1], b[0], b[1])))); d += t; first = False; c = np.round(c + b, 1)
        out.append(d + "z")
    return "".join(out)


def outline(L, eps=1.05):
    """letters -> one outline {w, h, d, b}; b is the height of the writing line"""
    p = np.array([q for l in L for q in l]); x0, y0 = p.min(0) - 1; x1, y1 = p.max(0) + 1; W, H = int((x1 - x0) * Z), int((y1 - y0) * Z); m = np.zeros((H, W), bool)
    # every letter is an even-odd shape of its own, so they are filled one by one
    for g in groups(L): m |= fill(g, W, H, lambda t: ((t[0] - x0) * Z, (t[1] - y0) * Z))
    loops = to_loops(m, x0, y0, .16); q = np.array([t for l in loops for t in l]); a, b = q.min(0), q.max(0); u = trace.UP
    loops = [[((x - a[0]) * u, (y - a[1]) * u) for x, y in l] for l in loops if area(l) > .35]
    return {"w": round(float(b[0] - a[0]), 1), "h": round(float(b[1] - a[1]), 1), "d": path(loops, eps), "b": round(float(-a[1]), 1)}


def area(l): p = np.array(l); return abs(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])) / 2


def groups(L):
    """holes stay with the loop around them"""
    bb = [(np.array(l).min(0), np.array(l).max(0)) for l in L]; o = sorted(range(len(L)), key=lambda i: -np.prod(bb[i][1] - bb[i][0])); g = []
    for i in o:
        for h in g:
            j = h[0]
            if (bb[i][0] >= bb[j][0] - .01).all() and (bb[i][1] <= bb[j][1] + .01).all() and inside(L[i][0], L[j]): h.append(i); break
        else: g.append([i])
    return [[L[i] for i in h] for h in g]


def inside(p, l):
    q = np.array(l); a, b = q, np.roll(q, -1, 0); c = (a[:, 1] > p[1]) != (b[:, 1] > p[1])
    with np.errstate(divide="ignore", invalid="ignore"): x = (b[:, 0] - a[:, 0]) * (p[1] - a[:, 1]) / (b[:, 1] - a[:, 1]) + a[:, 0]
    return bool((c & (p[0] < x)).sum() % 2)


def steps(d):
    """points of an outline, positions or steps"""
    import re; from look import loops as old
    if "Q" in d: return old(d)
    out = []
    for part in d.split("M")[1:]:
        v = [float(t) for t in re.findall(r"-?(?:\d+\.?\d*|\.\d+)", part)]; x, y = v[0], v[1]; cur = []
        for i in range(2, len(v) - 3, 4):
            a, b, c, e = v[i:i + 4]
            for s in (.25, .5, .75, 1): cur.append((x + 2 * (1 - s) * s * a + s * s * c, y + 2 * (1 - s) * s * b + s * s * e))
            x += c; y += e
        out.append(cur)
    return out


def show(items, out, q=2.6, W=1560):
    """items: (label, {w,h,d}) drawn on a sheet"""
    loops = steps
    F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 13); S = Image.new("L", (W, 6000), 255); D = ImageDraw.Draw(S); x = 12; y = 0; rh = 0
    for t, v in items:
        w, h = int(v["w"] * q) + 8, int(v["h"] * q) + 8
        if x + w + 24 > W: x = 12; y += rh + 34; rh = 0
        m = fill(loops(v["d"]), w * 2, h * 2, lambda p: ((p[0] * q + 4) * 2, (p[1] * q + 4) * 2)); S.paste(Image.fromarray((255 - 255 * m).astype("uint8")).resize((w, h), Image.LANCZOS), (x, y + 18)); D.text((x, y + 2), t, fill=90, font=F); x += w + 30; rh = max(rh, h + 18)
    S.crop((0, 0, W, y + rh + 20)).save(out); print(out, y + rh + 20)


def one(kt): return outline(write(kt[1], seed=kt[0]))


def everyone():
    D = json.load(io.open("build/data.json", encoding="utf8")); P = D["P"]; T = {}
    for k, p in P.items():
        if p.get("nameless"): continue
        # the notebook writes the nickname after a dash for these; Mina's handwriting shows the one name
        T[k] = p["n"] + ("-" + p["nick"] if p.get("nick") and p.get("major") and k != "mina" else "")
    T["t_parausic"] = "Paraušić"
    T["zeljka1"] = "Željka"                # the first name alone, for the bark of the rings
    return T


if __name__ == "__main__":
    T = everyone()
    with Pool(8) as pool: O = dict(zip(T, pool.map(one, T.items(), chunksize=4)))
    json.dump(O, open("build/lat.json", "w"), separators=(",", ":")); print(len(O), "names", sum(len(v["d"]) for v in O.values()) // 1024, "KB")
    it = [(T[k], v) for k, v in O.items()]; n = len(it) // 2; show(it[:n], "hand/all1.png", q=2, W=1560); show(it[n:], "hand/all2.png", q=2, W=1560)
