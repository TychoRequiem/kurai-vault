from ink import *

WHITE = (232, 226, 214)
HAIR = (236, 236, 236)   # brow fill: near white, the game multiplies it by the hair colour


def mir(p):
    return [(419 - x, y) for x, y in p]


# ------------------------------------------------------------------ iris (tinted by eye colour)
def iris(side, seed=3):
    f = Face(seed); f.flip = side == "Right"
    x, y, r = IRIS
    disc = f.circle(x, y, r)
    f.lay(disc, (222, 222, 222))
    # darker upper half: the lid's shadow
    g = np.asarray(disc, np.float32) * np.clip((y + 3 - np.arange(N) / K) / 24, 0, 1)[:, None]
    f.lay(Image.fromarray(g.astype(np.uint8)), (60, 60, 60), 0.75)
    m, d = f.mask()
    for a in np.linspace(0, 2 * np.pi, 30, endpoint=False):
        a += f.rng.normal(0, 0.05)
        r0, r1 = 11.5, f.rng.uniform(15, 20)
        cx = 419 - x if f.flip else x
        d.line([((cx + np.cos(a) * r0) * K, (y + np.sin(a) * r0) * K), ((cx + np.cos(a) * r1) * K, (y + np.sin(a) * r1) * K)], fill=255, width=int(0.9 * K))
    f.lay(m, (90, 90, 90), 0.55)
    ring = np.asarray(disc, np.float32) - np.asarray(f.circle(x, y, r - 3.0), np.float32)
    f.lay(Image.fromarray(ring.clip(0, 255).astype(np.uint8)), INK)
    f.lay(f.circle(x, y + 0.5, 8.2), INK)
    f.lay(f.circle(x + (5.5 if f.flip else -5.5), y - 5.5, 2.7), (255, 255, 255), 0.95)
    return f.png()


# ------------------------------------------------------------------ eyes
# lid_t / lid_b: upper and lower edge of the inked upper lid; low: lower lid edge. inner corner first.
EYES = {
    "M_sharp": dict(lid_t=[(233, 171), (252, 147), (282, 131), (314, 133), (349, 151)],
                    lid_b=[(233, 171), (256, 154), (283, 143), (312, 145), (349, 151)],
                    low=[(233, 171), (254, 181), (284, 185.5), (318, 174), (349, 151)], lw=[1.2, 2.6, 2.6, 1.8, .8]),
    "M_tired": dict(lid_t=[(236, 161), (254, 140), (281, 131), (312, 137), (343, 167)],
                    lid_b=[(236, 161), (257, 148.5), (282, 145.5), (311, 149), (343, 167)],
                    low=[(236, 161), (253, 179), (281, 186.5), (312, 182), (343, 167)], lw=[1.2, 2.2, 3.0, 2.2, 1], fold=[(248, 131), (281, 121), (316, 128), (343, 149)]),
    "M_fierce": dict(lid_t=[(231, 176), (249, 154), (278, 134), (312, 130), (352, 143)],
                     lid_b=[(231, 176), (254, 163), (282, 148), (314, 142), (352, 143)],
                     low=[(231, 176), (255, 183), (285, 185.5), (321, 171), (352, 143)], lw=[1.5, 3.2, 3, 2, .8]),
    "M_cold": dict(lid_t=[(231, 166), (252, 141), (282, 132), (315, 133), (351, 157)],
                   lid_b=[(231, 166), (254, 150), (282, 147), (314, 147), (351, 157)],
                   low=[(231, 166), (254, 180), (284, 185.5), (320, 175), (351, 157)], lw=[1, 2, 2.2, 1.6, .8], fold=[(262, 122), (292, 119), (322, 123), (346, 137)]),
    "F_almond": dict(lid_t=[(236, 171), (254, 146), (282, 131), (314, 132), (346, 147)],
                     lid_b=[(236, 171), (257, 152), (283, 140), (312, 143), (346, 147)],
                     low=[(236, 171), (256, 181), (284, 186), (314, 180), (346, 147)], lw=[.8, 1.4, 1.8, 2.2, 1],
                     lash=[[(338, 146), (350, 143), (360, 134)], [(328, 138), (340, 133), (347, 125)]], fold=[(258, 128), (288, 119), (320, 122), (345, 134)]),
    "F_wing": dict(lid_t=[(231, 176), (250, 151), (280, 133), (316, 129), (352, 137)],
                   lid_b=[(231, 176), (255, 158), (283, 144), (315, 141), (352, 137)],
                   low=[(231, 176), (256, 184), (285, 186), (318, 175), (352, 137)], lw=[1, 1.8, 2.2, 2.6, 1.2],
                   lash=[[(341, 138.5), (355, 134), (371, 124)]]),
    "F_tired": dict(lid_t=[(237, 163), (255, 141), (282, 131), (313, 136), (343, 162)],
                    lid_b=[(237, 163), (257, 149), (282, 143.5), (311, 147), (343, 162)],
                    low=[(237, 163), (254, 180), (282, 187), (313, 182), (343, 162)], lw=[.8, 1.4, 2, 1.8, 1],
                    lash=[[(332, 152), (347, 157), (359, 156)], [(322, 143), (339, 146), (351, 142)]], fold=[(252, 128), (283, 119), (316, 126), (342, 145)]),
    "F_fierce": dict(lid_t=[(232, 176), (250, 153), (280, 133), (314, 130), (349, 143)],
                     lid_b=[(232, 176), (255, 161), (283, 146), (314, 142), (349, 143)],
                     low=[(232, 176), (256, 184), (285, 186), (317, 176), (349, 143)], lw=[1, 2, 2.4, 2.4, 1],
                     lash=[[(335, 142), (349, 140), (363, 131)], [(324, 134), (337, 130), (346, 121)]]),
}


def eye(kind, side, seed):
    e = EYES[kind]
    f = Face(seed + (50 if side == "Right" else 0)); f.flip = side == "Right"
    ball = f.shape_mask(e["lid_b"], e["low"])
    f.lay(ball, WHITE)
    # wash of shade under the lid and in the corners
    sh = f.stroke_mask(e["lid_b"], [10, 17, 17, 17, 12], 0).filter(ImageFilter.GaussianBlur(3.0 * K))
    f.lay(sh, (74, 62, 66), 0.75, inside=ball)
    f.erase(f.circle(*IRIS[:2], IRIS[2] - 1.2))
    # the shade also falls on the iris
    hole = f.circle(*IRIS[:2], IRIS[2] - 0.2)
    f.lay(sh, INK, 0.55, inside=Image.fromarray(np.minimum(np.asarray(hole), np.asarray(ball))))
    f.stroke(e["low"], [x * 1.15 for x in e["lw"]], a=0.95, rough=.2)
    male = kind[0] == "M"
    lid = f.shape_mask(e["lid_t"], e["lid_b"])
    xs = np.arange(N) / K
    def edge(p):
        q = spline(f._p(p)); q = q[np.argsort(q[:, 0])]
        return np.interp(xs, q[:, 0], q[:, 1])
    top, bot = edge(e["lid_t"]), edge(e["lid_b"])
    g = np.clip((xs[:, None] - top[None]) / np.maximum(bot - top, 1)[None], 0, 1)
    if male:     # deep-set: the lid is shadow, solid only at the lash line, and bleeds up into the socket
        soc = f.stroke_mask([(x, y - 5) for x, y in e["lid_t"][:4]] + [(e["lid_t"][4][0] - 8, e["lid_t"][4][1] - 6)], [5, 11, 13, 10, 3], 0)
        f.wash(soc, (40, 24, 32), .42, 3.2)
        f.lay(Image.fromarray((np.asarray(lid) * (.80 + .20 * g)).astype(np.uint8)), INK)
    else:
        f.lay(lid, INK)
    f.stroke([(x, y - 2.2) for x, y in e["lid_b"]], [2.2, 5.6, 5.2, 5.4, 1.4], rough=.2)
    if not male:
        f.stroke(e["lid_t"], [1.2, 2.2, 2.4, 2.4, 1.6], rough=.2)
        x, y = e["lid_t"][-1]
        px, py = e["lid_t"][-2]
        f.stroke([(px, py + 6), (x - 6, y - 1), (x + 4, y + (3 if y > py + 10 else -2))], [5, 4, .6])
    else:
        x, y = e["lid_b"][-1]
        f.stroke([(x - 14, (y + e["lid_b"][-2][1]) / 2 - 1), (x - 3, y - 1), (x + 5, y + 5)], [4.4, 4, .5])
    f.stroke([(e["low"][0][0] - 4, e["low"][0][1] + 2.5), (e["low"][0][0] + 5, e["low"][0][1] - 3)], [.6, 3.2])
    for l in e.get("lash", []):
        f.stroke(l, [4.6, 3.2, .5])
    if "fold" in e:
        f.stroke(e["fold"], [.4, 1.9, 1.7, .4], a=.85)
    return f.png()


def blink(gender, side, seed=9):
    f = Face(seed); f.flip = side == "Right"
    c = [(235, 169), (256, 178), (284, 182), (315, 178), (347, 164)]
    f.stroke(c, [1.2, 4.6, 6.0, 5.0, 1.0], rough=.14)
    f.stroke([(250, 150), (283, 141), (318, 146), (341, 156)], [.4, 1.8, 1.8, .4], a=.8)
    if gender == "F":
        f.stroke([(334, 170), (347, 171), (359, 166)], [4, 2.6, .5])
        f.stroke([(322, 176), (336, 181), (347, 180)], [3.6, 2.2, .5])
    else:
        f.stroke([(262, 189), (284, 193), (308, 190)], [.4, 1.5, .4], a=.6)
    return f.png()


# ------------------------------------------------------------------ brows
def brow(f, spine, w, hairs=26, wild=1.0):
    """Brush brow: ink underside, tintable body, loose hairs that break the edge. inner end first."""
    c = spline(spine)
    f.stroke([(x, y + 1.7) for x, y in spine], [w[0] * .75] + [x + 1.0 for x in w[1:]], INK, rough=.14)
    f.stroke(spine, [w[0] * .55] + [max(x - 1.8, .4) for x in w[1:]], HAIR, rough=.16)
    for i in range(hairs):
        t = (i + f.rng.uniform(0, 1)) / hairs * .93
        k = int(t * 159)
        ww = np.interp(t, np.linspace(0, 1, len(w)), w)
        tx, ty = c[min(k + 8, 159)] - c[max(k - 8, 0)]
        l = max(np.hypot(tx, ty), 1e-3); tx, ty = tx / l, ty / l
        v = f.rng.uniform(-.42, .46)
        L = f.rng.uniform(13, 21) * (.75 if t < .1 else 1)
        lift = ww * (.55 if t < .3 else .28 if t < .65 else -.05) * f.rng.uniform(.4, 1.15) * wild
        s = c[k] + np.array([-tx * 4, v * ww])
        e = s + np.array([tx, ty]) * L + np.array([0, -lift])
        mid = (s + e) / 2 + np.array([0, -lift * .12])
        dark = i % 3 == 0
        f.stroke([tuple(s), tuple(mid), tuple(e)], [1.0, 1.7 if dark else 2.3, .3], INK if dark else HAIR, a=.9 if dark else 1)

def both(fn):
    def run(f, *a, **k):
        for s in (False, True):
            f.flip = s
            fn(f, *a, **k)
        f.flip = False
    return run


def nose(f, kind):
    if kind in ("m", "bent"):
        side = [(220, 192), (226, 214), (233, 231), (225, 241)] if kind == "m" else [(212, 180), (222, 197), (217, 210), (230, 231), (222, 241)]
        f.wash(f.stroke_mask([(x - 5, y) for x, y in side], [1, 8, 13, 5], 0), (48, 26, 32), .26, 2.4)
        f.stroke(side, [.4, 2.4, 4.4, .8], rough=.18)
        f.stroke([(198, 241), (208, 245.5), (219, 242)], [.5, 4.2, .5])
        f.stroke([(187, 226), (184, 235), (191, 241)], [.4, 2.8, .5], a=.95)
    elif kind == "thin":
        f.wash(f.stroke_mask([(213, 204), (217, 222), (220, 234)], [1, 6, 9], 0), (48, 26, 32), .22, 2.2)
        f.stroke([(216, 200), (221, 220), (226, 233), (217, 240)], [.3, 2.1, 3.8, .6])
        f.stroke([(200, 240.5), (208, 243.5), (216, 241)], [.4, 3.2, .4])
    elif kind == "f":
        f.stroke([(215, 218), (220, 231), (214, 239)], [.3, 3.0, .5])
        f.stroke([(200, 238.5), (208, 241.5), (214, 239.5)], [.4, 2.8, .4])

@both
def bags(f, a=1.0, deep=True):
    f.stroke([(245, 189), (262, 199), (284, 202), (308, 196)], [.4, 2.4, 2.6, .4], a=.9 * a)
    if deep:
        f.stroke([(254, 203), (272, 209), (293, 209)], [.3, 1.5, .3], a=.7 * a)
    m = f.stroke_mask([(246, 191), (270, 198), (308, 191)], [5, 11, 4], 0)
    f.wash(m, (52, 30, 44), .30 * a, 2.6)


@both
def folds(f, a=1.0, long=True):      # nose-to-mouth lines
    f.stroke([(238, 236), (253, 251), (263, 270)] + ([(266, 288)] if long else []), [.4, 2.3, 1.8, .4], a=a)


@both
def crow(f, a=1.0):
    f.stroke([(355, 158), (366, 153), (374, 151)], [1.7, 1.4, .3], a=a)
    f.stroke([(355, 165), (367, 166), (376, 169)], [1.7, 1.4, .3], a=a)
    f.stroke([(352, 172), (362, 178), (369, 185)], [1.5, 1.2, .3], a=a)


@both
def cheek(f, a=1.0, n=4):            # hatched hollow cheek
    for i in range(n):
        x, y = 338 - i * 9, 228 + i * 9
        f.stroke([(x + 13, y - 11 + i), (x, y + 2), (x - 11, y + 17)], [.3, 1.9, .3], a=.8 * a)


def furrow(f, a=1.0, k=1.0):
    f.stroke([(200, 118), (203, 130), (200, 143)], [.4, 2.6 * k, .5], a=a)
    f.stroke([(219, 121), (216, 132), (219, 142)], [.4, 2.1 * k, .5], a=a)


def cut(f, pts, w, a=1.0):           # healed cut: ink line with short cross ticks at uneven spacing
    f.stroke(pts, w, a=a, rough=.22)


# ------------------------------------------------------------------ mouths
def mouth(kind, seed):
    f = Face(seed)
    if kind == "M_flat":
        f.stroke([(171, 289), (190, 287.5), (211, 289.5), (232, 287.5), (249, 289)], [1, 4.6, 3.6, 4.8, .9], rough=.16)
        f.stroke([(194, 303), (210, 306), (226, 303)], [.4, 2.4, .4], a=.75)
    elif kind == "M_down":
        f.stroke([(168, 296), (186, 288), (210, 286.5), (234, 288), (252, 297)], [2.8, 4.4, 4.2, 4.6, 2.2], rough=.16)
        f.stroke([(190, 303), (210, 300), (229, 303)], [.4, 2.6, .4], a=.75)
        f.stroke([(200, 316), (210, 318), (221, 316)], [.3, 1.6, .3], a=.6)
    elif kind == "M_crook":
        f.stroke([(176, 292), (195, 290), (216, 289), (237, 284), (250, 279)], [.9, 4.0, 4.2, 4.4, 1], rough=.16)
        f.stroke([(247, 273), (254, 279), (253, 287)], [.4, 2, .4], a=.85)
        f.stroke([(198, 304), (212, 306), (227, 301)], [.4, 2.2, .4], a=.75)
    elif kind.startswith("F"):
        lip = (104, 38, 42)
        c = {"F_soft": [(180, 288), (196, 286.5), (210, 288.5), (224, 286.5), (240, 287)],
             "F_firm": [(177, 291), (194, 288), (210, 288.5), (226, 288), (243, 291)],
             "F_frown": [(179, 295), (195, 288), (210, 286.5), (225, 288), (241, 295.5)]}[kind]
        up = f.shape_mask(c, [(c[0][0] + 5, c[0][1] - .5), (201, 281.5), (210, 283.5), (219, 281.5), (c[4][0] - 5, c[4][1] - .5)])
        lo = f.shape_mask(c, [(c[0][0] + 7, c[0][1] + 1), (196, 297), (210, 299.5), (224, 297), (c[4][0] - 7, c[4][1] + 1)])
        f.lay(up, lip, .62); f.lay(lo, lip, .42)
        f.stroke(c, [.8, 3.8, 3.0, 3.8, .8], rough=.15)
        f.stroke([(199, 301.5), (210, 303.5), (221, 301.5)], [.4, 2.1, .4], a=.75)
    return f.png()


def talk(i, seed=77):
    f = Face(seed + i)
    dark, teeth, tongue = (44, 14, 18), (214, 206, 190), (112, 44, 46)
    x0, x1, t, b = {2: (190, 229, 280, 299), 3: (177, 242, 282, 299), 4: (171, 249, 280, 303)}[i]
    top = [(x0, 288), (209.5, t), (x1, 288)] if i == 2 else [(x0, 288), (194, t + 1), (209.5, t + 2), (225, t + 1), (x1, 288)]
    bot = [(x0, 288), (209.5, b), (x1, 288)] if i == 2 else [(x0, 288), (192, b - 2), (209.5, b), (227, b - 2), (x1, 288)]
    m = f.shape_mask(top, bot)
    f.lay(m, dark)
    if i > 2:
        f.lay(f.shape_mask([(x0 + 6, t - 4), (x1 - 6, t - 4)], [(x0 + 6, 288.5), (209, 290), (x1 - 6, 288.5)]), teeth, 1, inside=m)
    f.lay(f.circle(209.5, b + 6, 11), tongue, .9, inside=m)
    f.stroke(top, [1, 3.4, 3.2, 3.4, 1] if i > 2 else [1.5, 3.4, 1.5])
    f.stroke(bot, [.8, 2.4, 2.8, 2.4, .8] if i > 2 else [1.5, 2.8, 1.5])
    f.stroke([(198, b + 6), (210, b + 8), (222, b + 6)], [.4, 2, .4], a=.7)
    return f.png()
