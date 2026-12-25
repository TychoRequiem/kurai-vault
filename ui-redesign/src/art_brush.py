"""Brush, paper, cloth, steel textures -> ../assets"""
import numpy as np, cv2, os, sys
from brush import *
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets') + os.sep
R = lambda s: np.random.default_rng(s)

def slab():      # heavy title/button slab: two overlapping loaded passes
    i = Ink(1024, 256)
    i.stroke([(40, 122), (300, 108), (650, 118), (1016, 103)], 150, 3, .74, rag=.16, rough=.10, tin=.025, tout=0, minw=.55)
    i.stroke([(60, 160), (400, 152), (760, 158), (1000, 150)], 96, 9, .70, rag=.22, rough=.12, tin=.03, tout=0, minw=.4)
    i.spray(50, 170, 2.6, .5, 44, 10, 5, 7)
    save(A + 'brush_slab.png', i.alpha())

def swath():     # long flat wash behind rows (hotbar, list rows); sits still under content
    i = Ink(1024, 160)
    i.stroke([(14, 80), (340, 76), (700, 82), (1016, 78)], 132, 21, .52, rag=.12, rough=.05, tin=.012, tout=0, streak=140, minw=.7)
    i.stroke([(24, 84), (500, 82), (1016, 84)], 112, 25, .45, rag=.14, rough=.05, tin=.01, tout=0, streak=140, minw=.7)
    save(A + 'brush_swath.png', i.alpha())

def line():
    i = Ink(1024, 32)
    i.stroke([(6, 17), (300, 14), (700, 18), (1018, 15)], 12, 5, .75, prof=[(0, .8), (.1, 1), (.6, .55), (1, .3)], rough=.2, tin=.01, tout=.1)
    save(A + 'brush_line.png', i.alpha())

def enso():
    i = Ink(512, 512)
    th = np.radians(np.linspace(-118, 214, 26)); r = np.linspace(196, 188, 26)
    pts = np.c_[256 + r * np.cos(th), 258 + r * np.sin(th) * .985]
    i.stroke(pts, 62, 14, .86, prof=[(0, .75), (.08, 1.05), (.5, .85), (.8, .7), (1, .5)], rough=.12, tin=.03, tout=.08, streak=160)
    i.spray(100, 150, 2.4, .7, 60, 12, 5, 3)
    save(A + 'brush_ring.png', i.alpha())

def slash():
    i = Ink(1024, 256)
    i.stroke([(20, 206), (300, 150), (640, 92), (1006, 40)], 92, 31, .70, prof=[(0, .0), (.10, .7), (.30, 1), (.5, .8), (1, 0)], rough=.10, tin=.02, tout=.02, streak=150, smooth=.06)
    i.spray(330, 150, -.2, .16, 560, 46, 7, 12)
    save(A + 'brush_slash.png', i.alpha())

def splat():
    i = Ink(512, 512); g = R(8)
    i.blob(256, 256, 96, 3, .16); i.blob(300, 226, 60, 8, .2)
    for k in range(26):
        a = g.uniform(0, 6.283); d = g.uniform(110, 236) * (1 if k % 3 else .8)
        x, y = 256 + np.cos(a) * d, 256 + np.sin(a) * d
        i.stroke([(256 + np.cos(a) * 60, 256 + np.sin(a) * 60), ((256 + x) / 2 + g.normal() * 6, (256 + y) / 2 + g.normal() * 6), (x, y)], g.uniform(12, 40), 50 + k, .15,
                 prof=[(0, 1), (.55, .42), (.82, .14), (.93, .35), (1, .3)], tin=0, tout=.05, rough=.15)
        i.blob(x, y, g.uniform(3, 10), k, .3, sx=1.5, rot=a)
    i.spray(256, 256, 0, 3.2, 250, 70, 6, 2)
    save(A + 'ink_splat.png', i.alpha())

def dab():       # single blot for sign tiles, icon backs
    i = Ink(256, 256)
    i.blob(128, 128, 96, 5, .16)
    i.stroke([(48, 92), (120, 60), (204, 96), (206, 168), (128, 204), (54, 168), (44, 110)], 62, 6, .5, rough=.12)
    i.spray(196, 72, -.7, .5, 56, 9, 6, 5); i.spray(62, 190, 2.4, .5, 46, 7, 5, 6)
    save(A + 'ink_blot.png', i.alpha())

def fill():      # bar fill: grey ink body, wet highlights, stretch X freely
    r = R(2); h, w = 64, 512
    s = tile_noise(h, w, 1.0, 46, r) * .6 + tile_noise(h, w, 2.4, 90, r) * .4
    y = np.linspace(0, 1, h)[:, None]
    lum = .80 + (s - .5) * .50 + .20 * np.exp(-((y - .20) / .10) ** 2) - .26 * np.clip((y - .60) / .4, 0, 1)
    save(A + 'bar_fill.png', np.ones((h, w)), lum)

def edge():      # torn brush lead edge for bar fills, white
    i = Ink(64, 128); g = R(6)
    for k in range(22):
        y = 2 + k * 5.9; L = 16 + 40 * g.beta(1.2, 1.7)
        i.stroke([(-14, y), (L * .5, y + g.normal()), (L, y + g.normal() * 1.5)], g.uniform(7, 12), k, .4, prof=[(0, 1), (.6, .8), (1, .15)], tin=0, tout=.2)
    save(A + 'bar_edge.png', i.alpha())

def paper():
    r = R(11); n = 512
    fib = tile_noise(n, n, .7, 9, r) * .5 + tile_noise(n, n, 8, .7, r) * .3 + tile_noise(n, n, .8, .8, r) * .35
    cloud = tile_noise(n, n, 70, 90, r)
    lum = .925 + (fib - .575) * .20 + (cloud - .5) * .15
    f = np.zeros((n, n), np.float32)                    # long mulberry fibres
    for _ in range(150):
        x, y, a, L = r.uniform(0, n), r.uniform(0, n), r.uniform(0, 3.14), r.uniform(8, 34); b = a + r.normal() * .7
        p = np.array([(x, y), (x + np.cos(a) * L, y + np.sin(a) * L), (x + np.cos(a) * L + np.cos(b) * L, y + np.sin(a) * L + np.sin(b) * L)])
        for ox in (-n, 0, n):
            for oy in (-n, 0, n): cv2.polylines(f, [np.round((p + [ox, oy]) * 16).astype(np.int32)], False, float(r.uniform(.3, 1)), 1, cv2.LINE_AA, 4)
    lum -= cv2.GaussianBlur(f, (0, 0), .5) * .10
    save(A + 'paper_tile.png', np.ones((n, n)), lum)
    # 9-slice sheet: worn edge, burnt rim, soft centre so the tile shows on top/below
    d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n), n - 1 - np.arange(n)), np.minimum(np.arange(n), n - 1 - np.arange(n))))
    wob = (noise(n, n, 7, 7, r) - .5) * 15 + (noise(n, n, 1.5, 1.5, r) - .5) * 5
    a = np.clip((d - 9 + wob) * .8, 0, 1)
    rim = np.exp(-np.clip(d - 8 + wob, 0, 99) / 9.) * .42 + np.exp(-np.clip(d - 8, 0, 200) / 26.) * .16
    save(A + 'paper_sheet.png', a, np.clip(.97 - rim * np.clip((58 - d) / 30, 0, 1), 0, 1))

def silk():      # scroll mounting brocade, original interlocked-diamond + wave weave
    n = 128; y, x = np.mgrid[0:n, 0:n] / n
    d = np.abs(((x * 2) % 1) - .5) + np.abs(((y * 2) % 1) - .5)
    d2 = np.abs(((x * 2 + .5) % 1) - .5) + np.abs(((y * 2 + .5) % 1) - .5)
    pat = np.where(np.abs(d - .36) < .035, 1, 0) + np.where(d < .10, 1, 0) + np.where(np.abs(d2 - .22) < .03, .7, 0)
    pat = cv2.GaussianBlur(np.tile(pat.astype(np.float32), (3, 3)), (0, 0), .6)[n:2*n, n:2*n]
    weave = .04 * np.sin(x * n * np.pi) * np.sin(y * n * np.pi / 2) + (tile_noise(n, n, .6, 3, R(4)) - .5) * .12
    save(A + 'silk_tile.png', np.ones((n, n)), .70 + pat * .27 + weave)

def cloth():     # headband cloth: long strip, folds, frayed; tail with knot notch
    r = R(19); h, w = 128, 512; y = np.linspace(-1, 1, h)[:, None]; x = np.linspace(0, 1, w)[None]
    fold = sum(a * np.sin((y * f + p + x * q) * 3.14) for a, f, p, q in [(.13, 1.3, .2, .9), (.08, 2.6, .9, -1.3), (.04, 5, .3, 1.6)])
    fine = (noise(h, w, 3, 60, r) - .5) * .16 + (noise(h, w, .5, 1.5, r) - .5) * .10 + .035 * np.sin(np.arange(h)[:, None] * 2.1)
    lum = .80 + fold + fine - .30 * np.abs(y) ** 5
    e = 1 - np.abs(y) * (1.03 + .02 * np.sin(x * 21) + .05 * (noise(1, w, .01, 9, r) - .5))
    a = np.clip(e * h * .5, 0, 1)
    tip = 1 - (.050 * np.abs(np.sin(y * 4.2 + .4)) + .03 * noise(h, 1, 1.2, .01, r))    # frayed free end at right
    al = a * np.clip((tip - x) * w * .6, 0, 1)
    lum = lum - .35 * np.exp(-x / .03)
    save(A + 'cloth_tail.png', al, lum)

def steel():     # headband plate 9-slice, bevel + brushed + rivets in the end caps
    r = R(23); h, w = 192, 768; ss = 2
    def rr(m, rad):
        o = np.zeros((h * ss, w * ss), np.uint8); a, b, c, d = [int(v * ss) for v in (m, m, w - 1 - m, h - 1 - m)]; q = int(rad * ss)
        cv2.rectangle(o, (a + q, b), (c - q, d), 255, -1); cv2.rectangle(o, (a, b + q), (c, d - q), 255, -1)
        for X in (a + q, c - q):
            for Y in (b + q, d - q): cv2.circle(o, (X, Y), q, 255, -1, cv2.LINE_AA)
        return cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    al = rr(3, 26); y = np.linspace(0, 1, h)[:, None] * np.ones((1, w)); X = np.arange(w)[None] * np.ones((h, 1))
    brushed = (noise(h, w, .6, 60, r) - .5) * .20 + (noise(h, w, .5, 6, r) - .5) * .07
    lum = .74 - .20 * y + .16 * np.exp(-((y - .16) / .09) ** 2) + .07 * np.exp(-((y - .74) / .10) ** 2) + brushed
    dist = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5)
    gy = cv2.Sobel(cv2.GaussianBlur(np.minimum(dist, 9), (0, 0), 1.2), cv2.CV_32F, 0, 1); gx = cv2.Sobel(cv2.GaussianBlur(np.minimum(dist, 9), (0, 0), 1.2), cv2.CV_32F, 1, 0)
    lum += np.clip((gy + gx * .6) / 8, -1, 1) * .22 * (dist < 10)
    lum -= .5 * np.exp(-((dist - 1) / 1.4) ** 2)
    lum -= .22 * np.exp(-((dist - 12) / 1.1) ** 2) - .14 * np.exp(-((dist - 14) / 1.1) ** 2)
    for cx in (40, w - 41):                                            # rivets
        for cy in (46, 96, 146):
            d = np.hypot(X - cx, y * (h - 1) - cy); k = d < 13
            nx, ny = (X - cx) / 13, (y * (h - 1) - cy) / 13
            sh = .66 + .30 * (-nx * .5 - ny * .8) + .28 * np.exp(-((nx + .35) ** 2 + (ny + .42) ** 2) / .06)
            lum = np.where(k, sh, lum); lum -= .45 * np.exp(-((d - 14.2) / 1.6) ** 2)
    sc = np.zeros((h * 2, w * 2), np.float32)                          # battle scratches, ends only (they would stretch in the middle)
    for _ in range(26):
        x0 = r.choice([r.uniform(4, 100), r.uniform(w - 100, w - 4)]); y0 = r.uniform(8, h - 8); a = r.normal(-.6, .5); L = r.uniform(10, 60)
        cv2.line(sc, (int(x0 * 2), int(y0 * 2)), (int((x0 + np.cos(a) * L) * 2), int((y0 + np.sin(a) * L) * 2)), float(r.uniform(.3, 1)), 1, cv2.LINE_AA)
    sc = cv2.resize(sc, (w, h), interpolation=cv2.INTER_AREA)
    lum = lum - sc * .30 + np.roll(sc, 1, 0) * .22
    save(A + 'steel_plate.png', al, lum)

def rod():       # scroll rod: lacquer shaft, turned knobs. vertical 9-slice
    h, w = 512, 96; X = np.linspace(-48, 48, w)[None] * np.ones((h, 1)); Y = np.arange(h)[:, None] * np.ones((1, w)); r = R(31)
    e = np.minimum(Y, h - 1 - Y)
    rad = np.select([e < 10, e < 40, e < 48, e < 62, e < 70], [14 + e * 1.5, 30 - 0 * e, 20, 34, 24], 21.)
    rad = np.where(e < 40, 30 * np.sqrt(np.clip(1 - ((e - 22) / 24.) ** 2, .02, 1)), rad)
    t = X / rad; al = np.clip((rad - np.abs(X)) * 1.0 + .5, 0, 1)
    lum = .46 + .40 * np.exp(-((t + .38) / .20) ** 2) + .12 * np.exp(-((t - .60) / .16) ** 2) - .34 * np.abs(t) ** 4
    lum += (noise(h, w, 50, .8, r) - .5) * .12
    cap = (e < 48) | ((e >= 48) & (e < 70)); lum = np.where(cap, lum * 1.16, lum)
    for q in (48, 62, 70): lum -= .3 * np.exp(-((e - q) / 1.3) ** 2)
    save(A + 'scroll_rod.png', al, lum)

def stamp():     # carved seal blocks: solid (left) + outline (right) 9-slice pair as two files
    r = R(41); n = 192
    d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n), n - 1 - np.arange(n)), np.minimum(np.arange(n), n - 1 - np.arange(n)))).astype(np.float32)
    w1 = (noise(n, n, 5, 5, r) - .5) * 6 + (noise(n, n, 1.2, 1.2, r) - .5) * 3
    pit = np.clip((noise(n, n, 1.5, 1.5, r) - .02) * 12, 0, 1) * (.86 + .14 * np.clip(noise(n, n, 14, 14, r) * 3 - .5, 0, 1))
    sol = np.clip((d - 7 + w1) * .9, 0, 1) * pit
    grv = np.clip(1 - np.abs(d - 20 + w1 * .5) / 2.6, 0, 1)
    save(A + 'seal_solid.png', sol * (1 - .92 * grv))
    ring = np.clip((d - 7 + w1) * .9, 0, 1) * np.clip((19 - d - w1 * .7) * .9, 0, 1) * pit
    save(A + 'seal_frame.png', ring)

def halftone():  # manga screen-tone, dots shrink left->right; tint + transparency
    w, h = 512, 256; ss = 3; y, x = np.mgrid[0:h * ss, 0:w * ss] / ss; c = 16
    u = (x + y) / 2 ** .5 / c; v = (x - y) / 2 ** .5 / c
    d = np.hypot(u - np.round(u), v - np.round(v)) * c; rad = 8.6 * np.clip(1 - x / w, 0, 1) ** .8
    save(A + 'halftone.png', cv2.resize(np.clip((rad - d) * 2, 0, 1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA))

def speed():     # focus lines, transparent centre, one quarter-free full frame
    w, h = 1024, 576; r = R(52); o = np.zeros((h * 2, w * 2), np.uint8); c = np.array([w, h], float)
    a = 0
    while a < 6.283:
        a += r.uniform(.006, .05); q = r.uniform(.002, .011); s = r.uniform(.62, 1.05)
        f = lambda t, k: c + np.array([np.cos(t) * w * 1.5 * k, np.sin(t) * h * 1.5 * k])
        cv2.fillPoly(o, [np.round(np.array([f(a, s * .72), f(a - q, 1.1), f(a + q, 1.1)]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    save(A + 'speed_lines.png', cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA) / 255.)

def sun():       # brushed disc
    i = Ink(512, 512);
    for k in range(15):
        y = 40 + k * 31; hw = np.sqrt(max(236 ** 2 - (y - 256) ** 2, 0)); d = 1 if k % 2 else -1
        i.stroke([(256 - d * hw, y + 4), (256, y - 4), (256 + d * hw, y + 3)], 46, 80 + k, .34, rough=.10, tin=.01, tout=.02, minw=.7, streak=110)
    y, x = np.mgrid[0:512, 0:512]; m = np.clip(232 - np.hypot(x - 256, y - 256) + (noise(512, 512, 5, 5, R(3)) - .5) * 12, 0, 1)
    save(A + 'sun_disc.png', i.alpha() * m)

if __name__ == '__main__':
    todo = sys.argv[1:] or ['slab','swath','line','enso','slash','splat','dab','fill','edge','paper','silk','cloth','steel','rod','stamp','halftone','speed','sun']
    for t in todo: globals()[t]()
