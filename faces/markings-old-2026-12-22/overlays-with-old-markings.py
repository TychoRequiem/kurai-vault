"""Overlay decals that fit every family and age. Not tinted; each line carries its own light or dark edge, so it reads on any skin.
Scars: 7 places x 3 stages (Fresh, Stitched, Healed). Markings: 16 original designs. All stay clear of both eyes."""
from families import *


# ------------------------------------------------------------------ SCARS   place: (flip to the character's right side?, [paths], width)
PLACE = {
    "Brow": (False, [[(327, 84), (318, 104), (306, 122)]], 4.2),
    "Eye": (True, [[(300, 90), (296, 106), (290, 121)], [(270, 202), (263, 218), (252, 236)]], 4.0),      # right eye, slanted, broken by the eye
    "Cheek": (False, [[(300, 214), (322, 226), (352, 232)]], 4.0),
    "Nose": (False, [[(198, 178), (209, 186), (224, 203)]], 3.4),                                          # slanted over the bridge
    "Lip": (True, [[(229, 256), (226, 270), (229, 284), (225, 297)]], 3.4),
    "Jaw": (False, [[(288, 304), (322, 292), (352, 266)]], 4.2),
    "Slash": (True, [[(256, 212), (290, 232), (322, 262), (344, 288)]], 4.6),                              # long one, cheekbone to jaw
}


def tang(c, k):
    d = c[min(k + 4, 159)] - c[max(k - 4, 0)]; d = d / max(np.hypot(*d), 1e-3)
    return d, np.array([-d[1], d[0]])


def scar(place, stage):
    fl, paths, w = PLACE[place]
    f = Face(sum(map(ord, place + stage))); f.flip = fl
    for p in paths:
        c = spline(p); L = float(np.hypot(*np.diff(c, axis=0).T).sum()); n = len(p)
        W = lambda a, b: [a] + [b] * (n - 2) + [a * .6]
        if stage == "Healed":                                   # raised pale line, shadow under it, a few pulls to the side
            f.wash(f.stroke_mask(p, W(2, w * 2.2), .2), (128, 56, 50), .28, 1.6)
            f.stroke([(x + .7, y + 1.7) for x, y in p], W(1.4, w * 1.25), (92, 40, 38), a=.9, rough=.3)
            f.stroke(p, W(1, w * .95), (236, 184, 164), rough=.35)
            for i in range(int(L / 13)):
                k = int(f.rng.uniform(.12, .88) * 159); d, m = tang(c, k); s = 1 if i % 2 else -1
                q = c[k] + m * s * w * .4; e = q + m * s * f.rng.uniform(2.6, 5) + d * f.rng.uniform(-2, 2)
                f.stroke([tuple(q + (.5, 1)), tuple(e + (.5, 1))], [1.5, .4], (96, 44, 42), a=.6); f.stroke([tuple(q), tuple(e)], [1.4, .3], (232, 178, 158), a=.85)
        elif stage == "Fresh":                                  # open cut: swollen edge, dark inside, wet light, one or two short runs
            f.wash(f.stroke_mask(p, W(5, w * 4.2), .15), (168, 40, 36), .42, 2.6)
            rim(f, p, W(1.4, w * 1.25), .5, off=(.8, 2), grow=3)
            f.stroke(p, W(1.6, w * 1.55), (150, 30, 30), rough=.28); f.stroke(p, W(.8, w * .85), (62, 10, 14), rough=.3)
            f.stroke([(x - .6, y - .9) for x, y in p], [.2] + [.9] * (n - 2) + [.2], (236, 150, 138), a=.75)
            for i in range(1 if L < 34 else 2):
                q = c[int((.46 if i == 0 else .74) * 159)]; l = f.rng.uniform(8, 13)
                f.stroke([tuple(q), (q[0] + .5, q[1] + l * .55), (q[0] + .2, q[1] + l)], [2, 1.7, 2.5], (128, 20, 22))
        else:                                                   # stitched: closed, sore, thread with short tails
            f.wash(f.stroke_mask(p, W(4, w * 3.6), .15), (160, 58, 52), .40, 2.2)
            rim(f, p, W(1.2, w * .9), .45, grow=2.6)
            f.stroke(p, W(1, w * .72), (84, 22, 24), rough=.3)
            m_ = max(3, round(L / 9.5))
            for i in range(m_):
                k = int((.10 + .80 * i / (m_ - 1)) * 159); d, m = tang(c, k); h = w * 1.35 + f.rng.uniform(-.4, .6)
                a, b = c[k] - m * h - d * .8, c[k] + m * h + d * .8
                f.stroke([tuple(a + (.6, 1.2)), tuple(b + (.6, 1.2))], [2.6, 2.6], RIM, a=.5); f.stroke([tuple(a), tuple(b)], [1.6, 1.7], INK, rough=.2)
                f.lay(f.circle(*a, 1.1), INK); f.lay(f.circle(*b, 1.1), INK)
    return f.png()


# ------------------------------------------------------------------ MARKINGS
BONE, RUST, GOLD, INDIGO, TEAL, FROST, COAL, EMBER = (236, 226, 206), (150, 34, 30), (214, 164, 74), (62, 84, 150), (92, 178, 168), (196, 224, 236), (28, 20, 26), (232, 116, 44)


def edge(f, m, col):
    """Light edge for dark paint, dark edge for light paint."""
    b = m.getbbox()
    if not b:
        return
    d = sum(col) < 300
    o = Image.new("L", (N, N), 0); o.paste(m.crop(b), (b[0] + int(.7 * K), b[1] + int(1.5 * K)))
    f.wash(o, RIM if d else (52, 26, 28), .50 if d else .62, .8)


def P(f, pts, w, col, a=1.0, rough=.14):
    m = f.stroke_mask(pts, w, rough); edge(f, m, col); f.lay(m, col, a)


def leaf(f, p, q, w, col, bend=0.0, a=1.0, e=True):
    p, q = np.array(p, float), np.array(q, float); d = q - p; n = np.array([-d[1], d[0]]) / max(np.hypot(*d), 1e-3)
    mid = (p + q) / 2 + n * bend
    m = f.shape_mask([tuple(p), tuple(mid + n * w / 2 - d * .06), tuple(q)], [tuple(p), tuple(mid - n * w / 2 - d * .06), tuple(q)])
    if e:
        edge(f, m, col)
    f.lay(m, col, a)


def disc(f, x, y, r, col, a=1.0):
    m = f.circle(x, y, r); edge(f, m, col); f.lay(m, col, a)


def both(f, fn):
    for s in (0, 1):
        f.flip = bool(s); fn()
    f.flip = False


def eclipse(f):         # a swallowed sun under the left eye, its light leaking on one side
    x, y = 306, 238
    for i in range(13):
        a = -2.5 + i * .42; r0 = 21.5; r1 = 27 + (7 if i % 3 == 1 else 2.5) + f.rng.uniform(-1, 1)
        P(f, [(x + r0 * np.cos(a), y + r0 * np.sin(a)), (x + r1 * np.cos(a), y + r1 * np.sin(a))], [2.4, .4], GOLD)
    disc(f, x, y, 17.5, GOLD); f.lay(f.circle(x - 2.6, y + 1.4, 15.8), COAL)


def kintsugi(f):        # broken and mended with gold, from the right temple
    f.flip = True
    P(f, [(384, 158), (366, 176), (359, 197), (336, 214), (322, 238), (328, 262), (312, 290)], [3.6, 4.4, 3.2, 4.6, 3.4, 3.8, 1], GOLD, rough=.35)
    for p, w in (([(359, 197), (374, 214), (371, 238), (382, 256)], [3, 3.2, 2.4, .8]), ([(336, 214), (314, 211), (298, 219), (282, 216)], [3, 3, 2.2, .6]),
                 ([(322, 238), (302, 246), (292, 262)], [2.6, 2.4, .6]), ([(366, 176), (380, 186), (390, 184)], [2.4, 2, .6]), ([(328, 262), (346, 270), (354, 286)], [2.6, 2.2, .6])):
        P(f, p, w, GOLD, rough=.35)
    for x, y, r in ((359, 197, 3.6), (336, 214, 3.8), (322, 238, 3.4), (328, 262, 3.2)):
        f.lay(f.circle(x, y, r), GOLD); f.lay(f.circle(x - 1, y - 1.1, r * .36), (255, 236, 184))
    f.flip = False


def thorns(f):          # a bramble climbing the left side of the face
    st = [(330, 306), (352, 280), (346, 250), (364, 224), (362, 190), (376, 160)]
    P(f, st, [2.4, 5, 4.4, 4.6, 3.6, 1], COAL, rough=.22); c = spline(st)
    for i in range(11):
        k = int((.05 + .085 * i) * 159); d, m = tang(c, k); s = 1 if i % 2 else -1
        leaf(f, c[k] - d * 2.6 * s * 0 + m * s, c[k] + m * s * 10.5 + d * 5, 5.4, COAL, bend=1.5 * s)
    P(f, [(346, 250), (328, 244), (318, 230), (324, 220)], [3, 2.8, 2, .5], COAL)
    for a, b in (((330, 245), (324, 254)), ((319, 233), (309, 236))):
        leaf(f, a, b, 4.4, COAL)


def moth(f):            # a pale moth resting on the right cheek
    f.flip = True; x, y = 318, 240
    for s in (-1, 1):
        for (a, b, w, bd) in (((x + s, y - 5), (x + s * 34, y - 21), 21, -5 * s), ((x + s, y + 2), (x + s * 23, y + 23), 15, 4 * s)):
            leaf(f, a, b, w, BONE, bend=bd)
        for i in range(4):
            q = (x + s * (13 + i * 5.4), y - 14 - i * 1.6 + 5 * (i % 2)); f.stroke([(x + s * 4, y - 4), q], [.5, 1.3], (92, 62, 54), a=.75)
        f.lay(f.circle(x + s * 21, y - 13.5, 4), (92, 40, 36)); f.lay(f.circle(x + s * 21, y - 13.5, 1.7), BONE)
        f.lay(f.circle(x + s * 13.5, y + 12.5, 2.4), (92, 40, 36))
        P(f, [(x + s, y - 11), (x + s * 6, y - 20), (x + s * 13, y - 25)], [1.6, 1.4, .8], BONE)
    P(f, [(x, y - 11), (x, y + 2), (x, y + 17)], [5, 6.6, 1.6], (92, 62, 54)); f.flip = False


def moons(f):           # the month under the left eye, new moon to new moon
    c = spline([(240, 222), (272, 235), (310, 237), (348, 220), (370, 192)])
    for i, (t, r, ph) in enumerate(((0, 6, -.95), (.25, 8, -.45), (.5, 10.6, 0), (.75, 8, .45), (1, 6, .95))):
        x, y = c[int(t * 159)]; disc(f, x, y, r, BONE)
        if ph:
            m = f.circle(x - np.sign(ph) * r * (2 - 1.45 * abs(ph)) * .62, y, r * 1.02)
            f.lay(m, COAL, 1, inside=f.circle(x, y, r - .9))
        else:
            for a, b, q in ((-3, -3, 2.2), (3.4, 2.2, 1.7), (-2.2, 4.4, 1.3)):
                f.lay(f.circle(x + a, y + b, q), (176, 160, 140), .8)


def shide(f):           # sacred rope over the cheekbones, folded paper hanging from it
    r = [(76, 206), (120, 220), (168, 217), (209.5, 210), (251, 217), (299, 220), (343, 206)]
    m = f.stroke_mask(r, [2, 6.4, 7, 7, 7, 6.4, 2], .06); edge(f, m, BONE); f.lay(m, BONE)
    c = spline(r)
    for k in range(6, 156, 5):
        d, n = tang(c, k); f.stroke([tuple(c[k] - n * 3.4 - d * 2), tuple(c[k] + n * 3.4 + d * 2)], [.8, 1.3], (120, 84, 62), a=.9, inside=m)
    for x, y in ((136, 223), (283, 223)):
        q = [(x - 5, y), (x + 5, y), (x + 5, y + 10), (x + 11, y + 10), (x + 11, y + 22), (x + 5, y + 22), (x + 12, y + 36), (x - 1, y + 25), (x - 1, y + 14), (x - 5, y + 14)]
        mm, d = f.mask(); d.polygon([(a * K, b * K) for a, b in q], fill=255); edge(f, mm, BONE); f.lay(mm, BONE)
        for a, b in (((x - 4, y + 12), (x + 5, y + 10)), ((x - 1, y + 24), (x + 9, y + 22))):
            f.stroke([a, b], [1, .8], (120, 84, 62), a=.8)


def embers(f):          # the right jaw burnt to coal, still glowing in the cracks
    f.flip = True
    for q, w, a in (([(384, 214), (376, 252), (350, 288), (308, 318)], [10, 40, 48, 14], .80), ([(392, 230), (380, 268), (350, 304)], [16, 34, 26], .55)):
        f.wash(f.stroke_mask(q, w, .35), COAL, a, 3.2)
    for p, w in (([(378, 212), (368, 234), (374, 254), (352, 270), (346, 292), (318, 306)], [.6, 2.6, 3.4, 3.8, 3, .6]), ([(374, 254), (388, 268), (384, 288)], [2.8, 2.2, .4]),
                 ([(352, 270), (336, 266), (326, 276)], [2.8, 2.2, .4]), ([(346, 292), (360, 304), (356, 318)], [2.4, 2, .4]), ([(368, 234), (354, 240), (348, 250)], [2.2, 1.8, .4])):
        f.wash(f.stroke_mask(p, [v * 3 for v in w], .1), (206, 62, 24), .55, 2); f.stroke(p, w, EMBER, rough=.4); f.stroke(p, [v * .36 for v in w], (255, 214, 130), rough=.3)
    for x, y, q in ((352, 226, 1.7), (342, 214, 1.2), (330, 240, 1.5), (318, 226, 1), (360, 206, 1.1), (312, 262, 1.3)):
        disc(f, x, y, q, EMBER)
    f.flip = False


def frost(f):           # ice taking hold at the left edge: rays with side needles at sixty degrees
    o = np.array((398., 250.))
    for a, L in ((102, 60), (128, 58), (152, 88), (176, 104), (200, 92), (226, 74), (252, 52)):
        d = np.array((np.cos(np.radians(a)), -np.sin(np.radians(a)))); e = o + d * L
        P(f, [tuple(o), tuple((o + e) / 2), tuple(e)], [3.4, 2.4, .5], FROST, rough=.2)
        for t in (.42, .6, .76, .9):
            for s in (-1, 1):
                c_, s_ = np.cos(np.radians(60 * s)), np.sin(np.radians(60 * s)); v = np.array((d[0] * c_ - d[1] * s_, d[0] * s_ + d[1] * c_)); q = o + d * L * t; l = L * .20 * (1.25 - t)  * 1.6
                P(f, [tuple(q), tuple(q + v * l)], [1.8, .4], FROST, rough=.2)


def waves(f):           # storm sea breaking along both cheeks
    def g():
        for r_, (y, xs) in enumerate(((292, (268, 296, 324, 352)), (276, (310, 338, 364)), (260, (352, 374)))):
            for x in xs:
                for rr, w in ((13.5, 2.8), (8.4, 2.2), (3.8, 1.8)):
                    P(f, [(x + rr * np.cos(a), y - rr * np.sin(a)) for a in np.linspace(.12, np.pi - .12, 5)], [w * .6, w, w, w, w * .6], INDIGO, rough=.1)
    both(f, g)


def feather(f):         # one black feather lying along the left cheek
    a, b = np.array((356., 196.)), np.array((288., 280.)); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]])
    leaf(f, a, b, 27, COAL, bend=4)
    for t, s, l in ((.36, 1, 13), (.55, -1, 14), (.70, 1, 11), (.80, -1, 9)):
        q = a + (b - a) * t; f.erase(f.stroke_mask([tuple(q + n * s * 2.6), tuple(q + n * s * l * .6 + d * -5), tuple(q + n * s * (l + 6) + d * -9)], [.5, 2, 3.4], .1))
    P(f, [tuple(a - d * 13), tuple(a + (b - a) * .3 + n * 2.6), tuple(a + (b - a) * .65 + n * 3), tuple(b)], [2.4, 2.4, 1.8, .5], (196, 176, 158))


def centipede(f):       # crawling up from the right jaw towards the ear
    f.flip = True; st = [(262, 302), (290, 292), (306, 270), (330, 258), (344, 234), (364, 220), (368, 194)]; c = spline(st)
    for i in range(17):
        k = int((.05 + .056 * i) * 159); d, m = tang(c, k)
        for s in (-1, 1):
            P(f, [tuple(c[k]), tuple(c[k] + m * s * 7.4 + d * 1.5), tuple(c[k] + m * s * 11.5 - d * 3.6)], [1.8, 1.6, .4], (122, 40, 28))
    for i in range(19):
        k = int((.02 + .0535 * i) * 159); d, m = tang(c, min(k, 157)); r = 4.9 - abs(i - 11) * .12
        disc(f, *c[min(k, 159)], r, COAL); f.stroke([tuple(c[min(k, 159)] - m * r * .6), tuple(c[min(k, 159)] + m * r * .6)], [.5, 1.1], (150, 104, 84), a=.55)
    h = c[-1]; disc(f, h[0], h[1] - 2, 5.6, (122, 40, 28))
    for s in (-1, 1):
        P(f, [(h[0] + s * 2, h[1] - 6), (h[0] + s * 8, h[1] - 14), (h[0] + s * 7, h[1] - 23)], [1.6, 1.3, .3], (122, 40, 28))
    f.flip = False


def fallstar(f):        # a falling star across the left cheek
    x, y = 282, 252
    for o, l, w in ((-6, 74, 1.8), (0, 100, 3.6), (6, 60, 1.6)):
        n = np.array((-.52, -.85)); q = np.array((x, y)) + n * o * 1.0; e = q + np.array((.85, -.52)) * l
        P(f, [tuple(e), tuple((q + e) / 2 + (0, 2)), tuple(q)], [.3, w * .7, w], BONE)
    pts = []
    for i in range(8):
        a = i * np.pi / 4 + .28; r = (18 if i % 2 == 0 else 5.2); pts.append(((x + r * np.cos(a)) * K, (y + r * np.sin(a)) * K))
    m, d = f.mask(); d.polygon(pts, fill=255); edge(f, m, BONE); f.lay(m, BONE)


def lily(f):            # red spider lily, the flower of graves
    x, y = 324, 240
    P(f, [(x - 1, y + 3), (x + 2, y + 32), (x - 9, y + 66)], [2.6, 2.8, 1], (66, 74, 50))
    for i, a in enumerate(np.linspace(-np.pi * 1.06, np.pi * .06, 7)):
        l = 31 + 3 * (i % 2); d = np.array((np.cos(a), np.sin(a) * .92)); t = 1 if np.cos(a) > 0 else -1
        p1 = np.array((x, y)) + d * l * .6; p2 = np.array((x, y)) + d * l + (t * 2, 0); p3 = p2 + (t * 3.4 if abs(d[0]) > .2 else 4, 8)
        P(f, [(x, y), tuple(p1), tuple(p2), tuple(p3)], [2.4, 5.2, 4, .5], RUST)
    for a in np.linspace(-np.pi * .94, -np.pi * .06, 6):
        d = np.array((np.cos(a), np.sin(a))); e = np.array((x, y)) + d * 41
        P(f, [(x, y), tuple(np.array((x, y)) + d * 24 + (0, -2)), tuple(e)], [1.1, 1.2, .8], (206, 74, 58)); f.lay(f.circle(*e, 1.9), GOLD)


def foxfire(f):         # a cold ghost-flame curling under each eye
    def g():
        for q, w in (([(288, 268), (302, 254), (296, 238), (276, 230), (282, 210)], [1, 13, 15, 7, .5]), ([(318, 252), (328, 242), (320, 230), (330, 212)], [.8, 8, 7, .4]), ([(262, 256), (256, 247), (261, 236)], [.6, 5, .4])):
            P(f, q, w, TEAL, rough=.05)
            f.stroke([(x + .6, y + 1.6) for x, y in q[:-1]] + [((q[-1][0] + q[-2][0]) / 2, (q[-1][1] + q[-2][1]) / 2)], [v * .42 for v in w[:-1]] + [.3], (226, 246, 238), rough=.05)
    both(f, g)


def roots(f):           # black veins climbing from the neck, further up on one side
    for s, V in ((0, [[(262, 414), (270, 376), (256, 344), (268, 316), (260, 300)], [(300, 416), (296, 372), (316, 334), (306, 296), (322, 262), (314, 226)], [(352, 412), (344, 366), (360, 326), (346, 288), (362, 252), (356, 214)]]),
                 (1, [[(280, 416), (288, 378), (276, 346), (290, 318)], [(334, 414), (326, 372), (342, 336), (330, 302), (344, 274)]])):
        f.flip = bool(s)
        for v in V:
            w = [6.4, 5.4, 4.4, 3.4, 2.2, .5][-len(v):]; P(f, v, w, COAL, rough=.3); c = spline(v)
            for i in range(len(v) * 2 - 2):
                k = int((.18 + .72 * i / (len(v) * 2 - 2)) * 159); d, m = tang(c, k); h = 1 if i % 2 else -1; l = f.rng.uniform(16, 26) * (1.2 - k / 220)
                a = c[k] + d * l * .55 + m * h * l * .55; e = c[k] + d * l * 1.3 + m * h * l * .75
                P(f, [tuple(c[k]), tuple(a), tuple(e)], [2.8, 1.9, .4], COAL, rough=.3)
                P(f, [tuple(a), tuple(a + m * h * l * .45 + d * l * .1)], [1.5, .3], COAL)
    f.flip = False


def ashrain(f):         # wet ash dragged down from the eyes with two fingers
    for s, V in ((0, [(268, 206, 96, 11), (291, 208, 132, 13), (314, 205, 74, 9)]), (1, [(272, 207, 118, 12), (296, 208, 84, 11), (317, 203, 56, 8)])):
        f.flip = bool(s)
        for x, y, l, w in V:
            q = [(x, y), (x + 1.5, y + l * .4), (x - 1, y + l)]
            f.wash(f.stroke_mask(q, [w * .7, w * .8, 1], .2), (70, 62, 64), .30, 1.4)
            f.dry(q, [w, w * 1.05, w * .8], (168, 160, 156), load=.62, bristle=1.7)
    f.flip = False


MARK = dict(Eclipse=eclipse, Kintsugi=kintsugi, Thorns=thorns, Moth=moth, Moons=moons, SacredRope=shide, Embers=embers, Frost=frost,
            StormSea=waves, Feather=feather, Centipede=centipede, FallingStar=fallstar, GraveLily=lily, Foxfire=foxfire, BlackRoots=roots, AshRain=ashrain)


def marking(n):
    f = Face(sum(map(ord, n))); MARK[n](f); return f.png()
