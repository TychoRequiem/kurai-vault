"""Chakra paper: five sheets of 4x4 frames (1024 px), drawn here from nothing. Frame 0 is the same blank slip in every sheet.
Frames 1-3: the seal takes the chakra (blue). Frames 4-15: what the element does to the paper. python paper.py [Fire ...]"""
import sys, os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
N, SS = 256, 3; S = N * SS                       # a frame, and how much larger it is drawn
PW, PH = 146 * SS, 206 * SS                      # the slip inside a frame
X0, Y0 = (S - PW) // 2, (S - PH) // 2 + 4 * SS
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
u, v = (xx - X0) / PW, (yy - Y0) / PH            # 0..1 on the slip

def noise(seed, cells, octaves=4, gain=.5):
    r = np.random.default_rng(seed); out = np.zeros((S, S), np.float32); a = 1; t = 0
    for o in range(octaves):
        c = int(cells * 2 ** o) + 3
        out += a * cv2.resize(r.random((c, c)).astype(np.float32), (S, S), interpolation=cv2.INTER_CUBIC); t += a; a *= gain
    out /= t; return (out - out.mean()) / (out.std() + 1e-6)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, k): return a + (np.asarray(b, np.float32) - a) * (k[..., None] if np.ndim(k) else k)
def rgb(*c): return np.array(c, np.float32) / 255

# ---------------------------------------------------------------- the slip
edge = np.minimum(np.minimum(u, 1 - u) * PW, np.minimum(v, 1 - v) * PH) + noise(1, 26, 3) * 1.5 * SS
MASK = ss(0, 1.6 * SS, edge)
fibre = cv2.GaussianBlur(np.random.default_rng(3).random((S, S)).astype(np.float32), (0, 0), sigmaX=9, sigmaY=.8); fibre = (fibre - fibre.mean()) / fibre.std()
PAPER = mix(np.ones((S, S, 3), np.float32) * rgb(239, 227, 197), rgb(214, 194, 152), np.clip(.24 + .12 * noise(2, 5) + .05 * fibre, 0, 1))
PAPER = mix(PAPER, rgb(176, 148, 104), .55 * (1 - ss(0, 13 * SS, edge)))
def line(d, w): return 1 - ss(w * .5, w * .5 + 1.3 * SS, np.abs(d))
def brush(d, w, seed): n = noise(seed, 18, 3); return line(d, w * (1 + .28 * n)) * np.clip(1.05 + .25 * n, 0, 1)
cx, cy = X0 + PW * .5, Y0 + PH * .47
R = np.hypot(xx - cx, yy - cy); A = np.arctan2(yy - cy, xx - cx)
INK = brush(R - 42 * SS, 5.2 * SS, 11) * (1 - ss(2.5, 2.75, A) * (1 - ss(2.95, 3.1, A)))          # an open brush ring
INK = np.maximum(INK, brush(R - 31 * SS, 1.5 * SS, 12) * .8)
for k in range(5):                                                                              # five marks for five elements
    a = -np.pi / 2 + k * 2 * np.pi / 5; px, py = cx + 20 * SS * np.cos(a), cy + 20 * SS * np.sin(a)
    q = np.hypot((xx - px) * np.cos(a) + (yy - py) * np.sin(a), 1.9 * (-(xx - px) * np.sin(a) + (yy - py) * np.cos(a)))
    INK = np.maximum(INK, 1 - ss(7.2 * SS, 9 * SS, q + noise(20 + k, 30, 2) * .5 * SS))
INK = np.maximum(INK, 1 - ss(3.6 * SS, 5 * SS, R))
frame = np.minimum(np.minimum(u, 1 - u) * PW, np.minimum(v, 1 - v) * PH)
INK = np.maximum(INK, .78 * brush(frame - 10 * SS, 1.5 * SS, 13) * (MASK > .5))
BLANK = mix(PAPER, rgb(44, 36, 38), INK * .9)
def lit(k):
    """k 0..1: the seal takes the chakra"""
    c = mix(PAPER, rgb(44, 36, 38), INK * .9 * (1 - k)); c = mix(c, rgb(58, 160, 255), INK * k)
    c = mix(c, rgb(214, 244, 255), INK ** 3 * k * .75)
    halo = cv2.GaussianBlur(INK, (0, 0), 7 * SS); return np.clip(c + halo[..., None] * rgb(40, 120, 220) * k * 1.1, 0, 1), MASK
def cells(seed, n):
    r = np.random.default_rng(seed); p = np.c_[X0 + PW * r.random(n), Y0 + PH * r.random(n)].astype(np.float32)
    w = 5 * SS; d = np.stack([np.hypot(xx + noise(seed + 1, 9) * w - a, yy + noise(seed + 2, 9) * w - b) for a, b in p]); o = np.argsort(d, 0)[:2]
    d1, d2 = np.take_along_axis(d, o, 0); return o[0], d2 - d1, p, r

# ---------------------------------------------------------------- the elements; t runs 0..1
def fire(t):
    d = np.hypot((u - .96) * .72, v - .02) + .055 * noise(31, 7) + .02 * noise(32, 30, 2); q = t * 1.2 - .02
    c = mix(BLANK, rgb(120, 78, 40), .75 * (1 - ss(q, q + .34, d))); c = mix(c, rgb(24, 17, 15), 1 - ss(q + .03, q + .13, d))
    g = (1 - ss(q + .004, q + .05, d)); c = mix(c, rgb(255, 96, 18), g); c = mix(c, rgb(255, 226, 120), 1 - ss(q, q + .021, d))
    return c, MASK * ss(q - .008, q + .002, d)
def water(t):
    d = np.hypot((u - .5) * .8, (v - .46)) + .05 * noise(41, 6); q = t * 1.05
    wet = 1 - ss(q - .03, q + .02, d); rim = np.exp(-((d - q) / .018) ** 2)
    c = mix(BLANK, BLANK * rgb(150, 168, 176) * 1.02, wet); c = mix(c, rgb(112, 120, 116), rim * .55)
    smear = cv2.GaussianBlur(INK, (0, 0), sigmaX=2.2 * SS, sigmaY=9 * SS * (.2 + t)); c = mix(c, rgb(54, 62, 84), np.clip(smear * wet * .8 * t, 0, 1))
    shine = np.clip(noise(42, 9, 3) - 1.05, 0, 1) * wet; c = np.clip(c + shine[..., None] * rgb(170, 215, 235) * .55, 0, 1)
    k = ss(.35, 1, t)                             # heavy with water: it hangs and narrows towards the bottom
    vv = np.clip(v, 0, 1); mx = cx + (xx - cx) / (1 - .3 * k * vv ** 1.6) + np.sin(vv * 7 + 1) * 5 * SS * k * vv; my = Y0 + (yy - Y0) / (1 + .1 * k * np.clip((yy - Y0) / PH, 0, 1.2))
    a = MASK * (1 - .2 * wet); o = [cv2.remap(z, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderValue=0) for z in (c, a)]
    fold = 1 + .13 * k * np.sin(u * 15 + vv * 4) * vv; return np.clip(o[0] * fold[..., None], 0, 1), o[1]
def layers(parts):
    c = np.zeros((S, S, 3), np.float32); a = np.zeros((S, S), np.float32)
    for pc, pa in parts:
        n = pa + a * (1 - pa); c = np.where(n[..., None] > 1e-4, (pc * pa[..., None] + c * (a * (1 - pa))[..., None]) / np.maximum(n, 1e-4)[..., None], pc); a = n
    return c, a
def move(c, a, dx, dy, rot, px, py, sc=1.):
    M = cv2.getRotationMatrix2D((float(px), float(py)), rot, sc); M[:, 2] += (dx, dy)
    return cv2.warpAffine(c, M, (S, S), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(a, M, (S, S))
CUT = u - .5 - .035 * np.sin(v * 3.1 + .5) - .006 * noise(51, 14, 3)
def wind(t):
    shade = lambda s: np.clip(BLANK * (1 + .18 * s * np.exp(-np.abs(CUT) * 22) * ss(0, .2, t))[..., None], 0, 1)
    reach = ss(t * 4.2 - .12, t * 4.2 + .02, v)   # the cut runs down first, then the halves part
    gap = ss(.0, .007, np.abs(CUT)) if t > .24 else np.maximum(ss(.0, .009, np.abs(CUT)), reach)
    k = np.clip((t - .24) / .76, 0, 1); parts = []
    for s in (-1, 1):
        a = MASK * (CUT * s > 0) * gap; w = np.sin(k * 5 + (s > 0)) * .5
        parts.append(move(shade(-s), a, s * (30 * k ** .8 + 5 * w * k) * SS, (16 * k ** 2 + (8 if s > 0 else 0) * k) * SS, -s * (13 * k + 7 * w * k), cx + s * PW * .25, cy))
    c, a = layers(parts); return c, a
CE, GE, PE, RE = cells(61, 34); FALL = .30 + .42 * (1 - PE[:, 1] / PE[:, 1].max()) * 0 + .42 * RE.random(len(PE)) + .16 * (PE[:, 1] - Y0) / PH; SPIN = RE.uniform(-1, 1, len(PE)); DRIFT = RE.uniform(-1, 1, len(PE))
def earth(t):
    d = 1 - v + .10 * noise(62, 6); k = ss(-.12, .06, t * 2.1 - d); n = noise(63, 22, 4)
    clay = np.clip(mix(np.ones((S, S, 3), np.float32) * rgb(140, 92, 52), rgb(94, 60, 36), np.clip(.45 + .28 * n, 0, 1)), 0, 1); clay = mix(clay, rgb(62, 40, 26), INK * .75)
    c = mix(BLANK, clay, k); crack = 1 - ss(.6 * SS, (1.2 + 2.6 * t) * SS, GE); c = mix(c, rgb(38, 24, 17), crack * k); c = np.clip(c + (np.exp(-((GE - 4.2 * SS) / (1.4 * SS)) ** 2) * k * .12)[..., None], 0, 1)
    parts = []; still = np.zeros((S, S), np.float32)
    for i in range(len(PE)):
        a = MASK * (CE == i); q = t - FALL[i]
        if q <= 0: still += a
        elif q < .3: parts.append(move(c, a, DRIFT[i] * 60 * q * SS, 620 * q ** 2 * SS, SPIN[i] * 190 * q, *PE[i], 1 - 1.3 * q)); parts[-1] = (parts[-1][0], parts[-1][1] * (1 - ss(.17, .3, q)))
    return layers([(c, still)] + parts)
CL, GL, PL, RL = cells(71, 26); TONE = RL.uniform(-1, 1, len(PL))[CL]
def lightning(t):
    k = ss(0, .75, t); c = BLANK * (1 + .30 * k * TONE - .30 * k * np.exp(-GL / (3.2 * SS)))[..., None]; c = np.clip(c, 0, 1)
    fl = .55 + .45 * np.sin(t * 61); live = ss(-.1, .1, t * 1.7 - np.hypot(u - .5, v - .47)) * (1 - ss(.72, 1, t)); arc = (noise(72, 5) * 1 + np.sin(t * 40 + 9 * v + 7 * u)) > .15
    core = np.exp(-(GL / (1.5 * SS)) ** 2) * live * arc * (.6 + .4 * fl); glow = cv2.GaussianBlur((core * MASK).astype(np.float32), (0, 0), 4.5 * SS)
    burnt = np.exp(-(GL / (3.5 * SS)) ** 2) * ss(.45, 1, t); c = mix(c, rgb(66, 58, 62), burnt * .6)
    c = np.clip(mix(c, rgb(236, 250, 255), np.clip(core, 0, 1)) + glow[..., None] * rgb(70, 160, 255) * 1.5, 0, 1)
    z = 1 - .3 * k; jx, jy = noise(73, 5) * 7 * SS * k, noise(74, 5) * 7 * SS * k     # it draws together
    mx, my = cx + (xx - cx) / z + jx, cy + (yy - cy) / (z + .03) + jy; return tuple(cv2.remap(q.astype(np.float32), mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderValue=0) for q in (c, MASK))

ALL = dict(Fire=fire, Water=water, Wind=wind, Earth=earth, Lightning=lightning)
def cell(c, a):
    p = cv2.resize((c * a[..., None]).astype(np.float32), (N, N), interpolation=cv2.INTER_AREA); a = cv2.resize(a.astype(np.float32), (N, N), interpolation=cv2.INTER_AREA)
    c = np.where(a[..., None] > .004, p / np.maximum(a, .004)[..., None], 0); solid = (a > .5).astype(np.float32)   # colour runs on under the clear parts: no dark rims
    b = cv2.GaussianBlur(c * solid[..., None], (0, 0), 3); w = cv2.GaussianBlur(solid, (0, 0), 3); c = np.where((a > .5)[..., None], c, np.where(w[..., None] > .002, b / np.maximum(w, .002)[..., None], rgb(200, 180, 140)))
    a[:2] = a[-2:] = 0; a[:, :2] = a[:, -2:] = 0; return np.dstack([np.clip(c, 0, 1)[..., ::-1], np.clip(a, 0, 1)])
if __name__ == '__main__':
    names = sys.argv[1:] or list(ALL); looks = []
    for n in names:
        fr = [cell(BLANK, MASK)] + [cell(*lit(k)) for k in (.35, .8, 1)] + [cell(*ALL[n](t)) for t in np.linspace(.07, 1, 12)]
        sheet = np.vstack([np.hstack(fr[r * 4:r * 4 + 4]) for r in range(4)]); cv2.imwrite(f'{HERE}/{n}.png', (sheet * 255 + .5).astype(np.uint8))
        bg = np.ones((N, N * 8, 3)) * np.array((52, 58, 66)) / 255
        row = np.vstack([np.hstack(fr[:8]), np.hstack(fr[8:])]); bg = np.vstack([bg, bg]); looks.append(bg * (1 - row[..., 3:]) + row[..., :3] * row[..., 3:]); print(n)
    cv2.imwrite(HERE + '/look.jpg', (np.vstack(looks) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
