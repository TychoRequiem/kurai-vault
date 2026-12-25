# LIGHTNING after Kurai.mp4 / Recast.py (white-yellow core, jagged branching arcs, warm glow) and Skyfang.mp4 (the strike).
# python bolt_src.py bolt burst orbSide orbFront arc   -> ingame/boltsrc/*.png (colours turned back for the game's grading: Brightness 1.5, LightEmission 0) + *.jpg to look at
import os, sys, math
import numpy as np, cv2
from scipy.ndimage import map_coordinates
H = os.path.dirname(os.path.abspath(__file__)); BLUE = "blue" in sys.argv; OUT = H + (r"\ingame\boltsrc-blue" if BLUE else r"\ingame\boltsrc"); os.makedirs(OUT, exist_ok=True)
inv = np.load(H + r"\grade_inv.npy")
# KuraiBlueBolt 2026-12-25 (owner: "i think i want lightning to be blue"): add the word blue -> ingame/boltsrc-blue. Same shapes, other colours. LINE: from the heart of a stroke outwards; BALL: from the outer glow of the heart inwards
LINE = [(250, 253, 255), (226, 241, 255), (88, 164, 255), (20, 88, 255), (10, 54, 228), (8, 38, 190)] if BLUE else [(255, 255, 244), (255, 252, 222), (255, 228, 96), (255, 176, 18), (246, 128, 8), (240, 114, 8)]
BALL = ([.05, .07, .13, .40, .80, .96], [.20, .26, .42, .70, .92, .985], [.84, .92, 1, 1, 1, 1]) if BLUE else ([1, 1, 1, 1, 1, 1], [.56, .62, .78, .92, .985, 1], [.07, .10, .22, .50, .82, .94])
# ---------------------------------------------------------------- drawing: every line is a list of points (studs) with a half width at each
class Sheet:
    def __init__(s, w, h, x0, x1, y0, y1):   # pixels, studs
        s.w, s.h, s.x0, s.y1, s.k = w, h, x0, y1, w / (x1 - x0); s.D = np.full((h, w), 99., np.float32); s.G = np.zeros((h, w), np.float32); s.B = np.zeros((h, w), np.float32)
    def grid(s, ax, ay, bx, by, m):
        X0, X1 = int(max(0, (min(ax, bx) - m - s.x0) * s.k)), int(min(s.w, (max(ax, bx) + m - s.x0) * s.k + 2)); Y0, Y1 = int(max(0, (s.y1 - max(ay, by) - m) * s.k)), int(min(s.h, (s.y1 - min(ay, by) + m) * s.k + 2))
        if X1 <= X0 or Y1 <= Y0: return None
        x = (np.arange(X0, X1) + .5) / s.k + s.x0; y = s.y1 - (np.arange(Y0, Y1) + .5) / s.k; return (slice(Y0, Y1), slice(X0, X1)), x[None], y[:, None]
    def line(s, P, r, glow=1., reach=7.):
        for (a, b, ra, rb) in zip(P[:-1], P[1:], r[:-1], r[1:]):
            m = max(ra, rb) * reach + .1; g = s.grid(a[0], a[1], b[0], b[1], m)
            if g is None: continue
            sl, x, y = g; d = b - a; t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / (d @ d + 1e-9), 0, 1); dist = np.hypot(x - a[0] - t * d[0], y - a[1] - t * d[1]); w = ra + (rb - ra) * t
            s.D[sl] = np.minimum(s.D[sl], (dist - w) * s.k / np.maximum(w * s.k, 1.) )   # 0 = on the edge of the core, in half widths
            s.G[sl] = np.maximum(s.G[sl], glow * np.exp(-np.maximum(dist - w, 0) / (w * 1.45 + .05)) * np.clip((m - dist) / (m * .4), 0, 1) * np.clip(w * s.k / .8, 0, 1))
    def star(s, c, R, r, n, rg, turn=0.):       # a star with long and short points
        g = s.grid(c[0], c[1], c[0], c[1], R * 1.6)
        if g is None: return
        sl, x, y = g; dx, dy = x - c[0], y - c[1]; q = np.hypot(dx, dy); an = np.arctan2(dy, dx); e = np.full(q.shape, r)
        for k in range(n):
            a = turn + (k + rg.uniform(-.25, .25)) / n * 2 * np.pi; L = R * rg.uniform(.55, 1.); da = np.abs((an - a + np.pi) % (2 * np.pi) - np.pi); wid = .30; f = np.clip(1 - da / wid, 0, 1); e = np.maximum(e, r + (L - r) * f ** 2.6)
        s.D[sl] = np.minimum(s.D[sl], (q - e) / (r * .32)); s.G[sl] = np.maximum(s.G[sl], np.exp(-np.maximum(q - e, 0) / (r * .55)) * np.clip((R * 1.6 - q) / (R * .9), 0, 1) ** 1.5)
    def ball(s, c, r, bright=1.):               # the soft burning heart
        g = s.grid(c[0], c[1], c[0], c[1], r * 2.6)
        if g is None: return
        sl, x, y = g; q = np.hypot(x - c[0], y - c[1]) / r; s.B[sl] = np.maximum(s.B[sl], bright * np.exp(-q * q * 1.35) * np.clip((2.4 - q) / 1.4, 0, 1))
    def paint(s):
        # core -> yellow -> gold edge -> soft amber glow
        d = s.D; px = 1.0
        stops = list(zip((-1., -.42, -.12, .35, 1.1, 3.), LINE))
        X = [a for a, _ in stops]; C = np.stack([np.interp(d, X, [c[i] for _, c in stops]) for i in range(3)], -1) / 255
        solid = np.clip(1.15 - d / .75, 0, 1); A = np.maximum(solid, .76 * np.clip(s.G, 0, 1) ** 1.25)
        b = np.clip(s.B, 0, 1.2); BX = [0, .12, .35, .6, .85, 1.2]; BC = np.stack([np.interp(b, BX, v) for v in BALL], -1); BA = np.interp(b, [0, .06, .35, .6, 1.2], [0, .10, .55, .97, 1])
        # the heart lies over the glow, the lines over the heart
        k = np.clip(solid, 0, 1)[..., None]; both = np.maximum(A, BA)[..., None]; mixB = (BA / np.maximum(BA + .76 * s.G * (1 - BA), 1e-4))[..., None]
        col = (C * (1 - mixB) + BC * mixB) * (1 - k) + np.maximum(C, BC * (BA[..., None] > .5)) * k; al = 1 - (1 - A[..., None]) * (1 - BA[..., None])
        return np.clip(col, 0, 1), np.clip(al, 0, 1)
def save(name, C, A, edge=None):
    A = np.where(A < .035, 0, A); bg = np.zeros_like(C); h, w = C.shape[:2]; sky, soil = np.array([.60, .78, .92]), np.array([.24, .17, .15])
    side = (np.arange(w) * 8 // w) % 2 if name.startswith("orb") or name in ("arc", "burst", "pop") else (np.arange(w) * 2 // w)
    bg[:] = np.where(side[None, :, None] < 1, sky, soil); v = np.clip(C * A + bg * (1 - A), 0, 1); s = min(1, 1100 / max(h, w)); cv2.imwrite(f"{OUT}\\{name}.jpg", cv2.resize((v * 255)[..., ::-1], None, fx=s, fy=s, interpolation=cv2.INTER_AREA), [1, 93])
    N = inv.shape[0]; idx = C * (N - 1); X = np.stack([map_coordinates(inv[..., c], [idx[..., j] for j in range(3)], order=1) for c in range(3)], -1); X = X * 255 if inv.max() <= 1.01 else X
    cv2.imwrite(f"{OUT}\\{name}.png", np.clip(np.dstack([X[..., ::-1], A * 255]), 0, 255).round().astype(np.uint8)); np.savez_compressed(f"{OUT}\\{name}.npz", C=(C * 255).astype(np.uint8), A=(A * 255).astype(np.uint8)); print(name, C.shape, round(float(A.mean()), 3))
# ---------------------------------------------------------------- shapes
def zig(a, b, n, amp, rg, ends=.35):
    """a hard zigzag from a to b: long and short strokes, thrown from side to side"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; p = np.array([-d[1], d[0]]); t = np.sort(np.concatenate([[0, 1], (np.arange(1, n) + rg.uniform(-.38, .38, n - 1)) / n])); sgn = rg.choice([-1, 1]); P = []
    for i, q in enumerate(t):
        s = 0 if i in (0, len(t) - 1) else sgn * rg.uniform(.35, 1.) * amp * min(1, ends + 3 * min(q, 1 - q)); sgn = -sgn if rg.random() < .82 else sgn; P.append(a + d * L * q + p * s)
    return np.array(P)
def branch(S, P, r, i, side, L, rg, deep=1, lean=.8, glow=1.):
    d = P[min(i + 1, len(P) - 1)] - P[i - 1]; d = d / (np.linalg.norm(d) + 1e-9); p = np.array([-d[1], d[0]]) * side; v = d * lean + p * rg.uniform(.6, 1.05); v /= np.linalg.norm(v); n = max(3, int(L / 1.1) + 1); Q = zig(P[i], P[i] + v * L, n, L * .11 + .08, rg, .6); R = r * np.linspace(1, .16, len(Q)); S.line(Q, R, glow)
    if deep and len(Q) > 3: branch(S, Q, R[1] * .7, len(Q) // 2, -side, L * rg.uniform(.35, .5), rg, deep - 1, lean, glow)
# ---------------------------------------------------------------- the strike: 64 high, 16 wide, foot at the bottom middle
def jags(a, b, amp, rg, n):
    """a long stroke is never quite straight: small jags inside it"""
    d = b - a; L = np.linalg.norm(d); d /= L; p = np.array([-d[1], d[0]]); q = np.sort(rg.uniform(.12, .88, n)); return [a + d * L * x + p * rg.uniform(-1, 1) * amp for x in q]
def stroke(a, d, L, rg, wild, short=.9, long=6.5):
    """goes from a along d for L studs in strokes of very uneven length; wild: how far it swings (radians)"""
    P = [np.array(a, float)]; d = np.array(d, float) / np.linalg.norm(d); base = math.atan2(d[1], d[0]); gone = 0; s = rg.choice([-1, 1]); drift = 0.
    while gone < L:
        l = min(short + (long - short) * rg.random() ** 2.4, max(short * .6, L - gone)); big = rg.random() < .3; an = s * rg.uniform(.75, 1.25) * wild if big else s * rg.uniform(.12, .6) * wild
        l = min(l, long * .4) if big else l; q = P[-1] + l * np.array([math.cos(base + an - drift), math.sin(base + an - drift)])
        if l > long * .38: P += jags(P[-1], q, l * .055, rg, 2 + int(l > long * .65))
        P.append(q); gone += l; off = P[-1] - P[0]; drift = np.clip((d[0] * off[1] - d[1] * off[0]) / 6., -.5, .5); s = -s if rg.random() < .78 else s
    return np.array(P)
def far(P): return np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
def bolt():
    HI = 64
    for k, seed in enumerate((5, 12, 21, 33)):
        rg = np.random.default_rng(seed); S = Sheet(512, 2048, -8, 8, 0, HI); U = stroke((0, 0), (rg.uniform(-.05, .05), 1), HI * 1.6, rg, .85); U = U[U[:, 1] < HI + 4]; U[:, 0] *= np.clip(4.6 / np.abs(U[:, 0]).max(), 0, 1); q = np.clip(U[:, 1] / HI, 0, 1)
        r = .10 + .42 * (1 - q) ** 1.5 + .16 * np.exp(-U[:, 1] / 5); S.line(U, r)                                     # heavy where it hits, thin towards the sky
        n = [4, 3, 5, 4][k]; side = rg.choice([-1, 1]); at = np.linspace(.10, .66, n) + rg.uniform(-.05, .05, n)      # real branches: leave at a sharp angle, fork once, thin out to nothing
        for y in at:
            i = int(np.argmin(np.abs(U[:, 1] - y * HI))); an = rg.uniform(.60, 1.05); L = min(rg.uniform(7, 13), U[i][1] * .95); L = min(L, (7.4 - side * U[i][0]) / math.sin(an) * .95); 
            if L < 2: side = -side; continue
            B = stroke(U[i], (side * math.sin(an), -math.cos(an)), L, rg, .62, .5, 3.2); f = far(B); br = r[i] * .56 * (1 - f / f[-1]) ** .8 + .012; S.line(B, br)
            m = max(1, int(len(B) * rg.uniform(.3, .5))); a2 = an - rg.uniform(.7, .95); G = stroke(B[m], (side * math.sin(a2), -math.cos(a2)), min(L * rg.uniform(.35, .5), B[m][1] * .9 + .1), rg, .6, .4, 2.2); f = far(G); S.line(G, br[m] * .62 * (1 - f / f[-1]) ** .8 + .010); side = -side
        y = np.linspace(HI, 0, 2048)[:, None, None]; x = np.abs(np.linspace(-1, 1, 512))[None, :, None]; fade = np.clip((HI - y) / 26, 0, 1); fade = fade * fade * (3 - 2 * fade) * np.clip((y - .15) / 1.2, 0, 1) ** .8 * np.clip((1 - x) / .06, 0, 1)
        C, A = S.paint(); save(f"bolt{k}", C, A * fade)
        if k == 3: T = Sheet(512, 2048, -8, 8, 0, HI); T.line(U, r * .30 + .03, .55); C, A = T.paint(); save("boltGhost", C, A * fade)    # the thin core that stays in the eye for a moment
# ---------------------------------------------------------------- 4x4 sheets
def grid(name, cells):
    g = lambda i: np.vstack([np.hstack([cells[r * 4 + c][i] for c in range(4)]) for r in range(4)]); C, A = g(0), g(1); m = cells[0][1].shape[0]; e = np.minimum(np.arange(m), np.arange(m)[::-1]) / (m * .04); e = np.clip(np.minimum.outer(e, e), 0, 1); A = A * np.tile(e, (4, 4))[..., None]; save(name, C, A)
# the arcs of the strike, each its own: where (of half a turn), how long, born at picture, gone at picture
ARCS = [(.05, 5.6, 0, 7), (.20, 2.6, 3, 8), (.36, 8.6, 1, 11), (.52, 3.4, 5, 10), (.66, 6.3, 0, 6), (.79, 2.2, 2, 6), (.93, 4.6, 3, 12)]
def burst(full=False):
    """full: in the air, all the way round, 11 studs wide, heart in the middle. Else where it lands: a star, arcs that spring up and out and change shape every two pictures. 15 studs wide, foot 2.2 above the bottom edge"""
    cells = []
    for f in range(16):
        u = f / 15; shape = f // 2; rg = np.random.default_rng(500 + shape); S = Sheet(256, 256, -5.5, 5.5, -5.5, 5.5) if full else Sheet(512, 512, -7.5, 7.5, -2.2, 12.8); c = np.array([0., 0. if full else 1.35]); big = [1.9, 2.5, 2.4, 2.25, 2.3, 1.9, 1.5, 1.15, .9, .7, .5, .35, .2, 0, 0, 0][f]
        n = [6, 7, 7, 6, 5, 4, 3, 2][shape]; grow = [.62, 1., 1.02, 1., 1., .95, .9, .8][shape] * (1 + .03 * (f % 2)); start = [0, 0, 0, .14, .28, .42, .55, .66][shape]; thick = [.27, .25, .21, .17, .13, .105, .085, .06][shape] * (1 - .15 * (f % 2))
        for j, (a, L, born, gone) in enumerate(ARCS if not full else []):
            if not born <= f < gone: continue
            k = (f - born) // 2; q = (f - born) / (gone - born); ra = np.random.default_rng(1300 + 31 * j + k); a = math.pi * a + ra.uniform(-.13, .13); L *= (.6 if f == born else 1.) * ra.uniform(.88, 1.1); st = max(0, q - .35) * .95; d = np.array([math.cos(a), math.sin(a)]); P = zig(c + d * L * st, c + d * L, max(4, int(L * (1 - st) / .95)), .55, ra, .5); r = (.15 + .013 * L) * (1 - .68 * q) * np.linspace(1, .18, len(P))
            if st > 0: r[0] *= .3
            S.line(P, r)
            if L > 4 and len(P) > 4 and q < .7: branch(S, P, r[2] * .55, 2 + ra.integers(0, len(P) - 4), ra.choice([-1, 1]), L * .32, ra, 0, .9)
        for j in range(n if full else 0):
            a = 2 * math.pi * (j + rg.uniform(.2, .8)) / n if full else math.pi * (.04 + .92 * (j + rg.uniform(.15, .85)) / n); L = rg.uniform(2.9, 5.1) * grow if full else rg.uniform(4.4, 7.4) * grow * (1. if .2 < a / math.pi < .8 else .84); d = np.array([math.cos(a), math.sin(a)]); P = zig(c + d * L * start, c + d * L, max(4, int(L * (1 - start) / .95)), .55, rg, .5); r = thick * np.linspace(1, .18, len(P));
            if start > 0: r[0] *= .3
            S.line(P, r)
            if len(P) > 4 and shape < 6: branch(S, P, r[2] * .55, 2 + rg.integers(0, len(P) - 4), rg.choice([-1, 1]), L * .32, rg, 0, .9)
        if big > .15: S.star(c, big * 1.15, big * .34, 7, np.random.default_rng(900 + f // 2), .3 + .4 * (f // 2)); S.ball(c, big * .95, 1.05 if f < 8 else 1.05 - (f - 7) * .12)
        # sparks: short strokes flying out
        rs = np.random.default_rng(77)
        for j in range(16):
            a = math.pi * rs.uniform(.05, .95) * (2 if full else 1); v = rs.uniform(5, 11.5) * (.7 if full else 1); q = u * .62; x = np.array([math.cos(a) * v, math.sin(a) * v]) * (1 - math.exp(-3.2 * q)) / 1.9; x[1] += .4 - 5 * q * q; w = .05 * (1 - u) * rs.uniform(.6, 1.5); d = np.array([math.cos(a), math.sin(a) - 1.6 * q]); d /= np.linalg.norm(d)
            if f > 0 and w > .012: S.line(np.array([x, x + d * .38 * (1 - u * .6)]), np.array([w, w * .4]), .7)
        C, A = S.paint(); y = np.linspace(12.8, -2.2, 512)[:, None, None]; A = A if full else A * np.clip((y - .05) / 1.15, 0, 1) ** .8      # it melts into the floor instead of being cut by it
        if f > 12: A = A * (16 - f) / 4
        cells.append((C, A))
    grid("pop" if full else "burst", cells)
def orb(name, px, side, short=1.):
    """the thrown ball: burning heart and arcs, eight shapes. side: the arcs trail (picture stands with the head at the bottom), short: seen at an angle"""
    cells = []
    for f in range(16):
        shape = f // 2; rg = np.random.default_rng((40 if side else 80) + shape); w = 1 + .06 * (f % 2)
        S = Sheet(px, px, -4, 4, -2.1, 5.9) if side else Sheet(px, px, -3.2, 3.2, -3.2, 3.2); c = np.zeros(2)
        if side: L = [(rg.uniform(-.34, .34), rg.uniform(4., 5.6)), (rg.uniform(.35, .75), rg.uniform(2.6, 4.2)), (-rg.uniform(.35, .75), rg.uniform(2.6, 4.2)), (rg.uniform(1.3, 1.9), rg.uniform(1.6, 2.4)), (-rg.uniform(1.3, 1.9), rg.uniform(1.6, 2.4)), (rg.uniform(2.6, 3.6), rg.uniform(1.1, 1.6))]
        else: o = rg.uniform(0, 1); L = [((j + o + rg.uniform(-.25, .25)) / 6 * 2 * np.pi, rg.uniform(1.7, 2.9)) for j in range(6)]
        for a, l in L:
            d = np.array([math.sin(a), math.cos(a)]); d[1] *= short if d[1] > 0 else 1.; l *= np.linalg.norm(d); d /= np.linalg.norm(d); P = zig(c + d * .3, c + d * l, max(4, int(l / .62)), .30, rg, .6); r = .115 * w * np.linspace(1, .2, len(P)); S.line(P, r)
            if l > 2: branch(S, P, r[2] * .6, 2, rg.choice([-1, 1]), l * .3, rg, 0, .8)
        S.star(c, 1.02 * w, .50, 6, rg, rg.uniform(0, 1)); S.ball(c, .98 * w, 1.1); cells.append(S.paint())
    grid(name, cells)
def arc():
    """sixteen loose arcs, one stroke each, that jump about on somebody: lies across the picture"""
    cells = []
    for f in range(16):
        rg = np.random.default_rng(300 + f); S = Sheet(256, 256, -1.1, 1.1, -1.1, 1.1); a = rg.uniform(-.5, .5); d = np.array([math.cos(a), math.sin(a)]) * rg.uniform(.7, .92); P = zig(-d, d, 7, .22, rg, .6); t = np.linspace(0, 1, len(P)); r = .040 * np.sin(np.pi * (.08 + .86 * t)) ** .7; S.line(P, r); branch(S, P, .022, 2 + rg.integers(0, 3), rg.choice([-1, 1]), .5, rg, 0, .8); cells.append(S.paint())
    grid("arc", cells)
if __name__ == "__main__":
    for k in sys.argv[1:]:
        if k == "bolt": bolt()
        elif k == "burst": burst()
        elif k == "pop": burst(True)
        elif k == "orbSide": orb(k, 256, True)
        elif k == "orbQuarter": orb(k, 256, True, .62)
        elif k == "orbFront": orb(k, 256, False)
        elif k == "arc": arc()
