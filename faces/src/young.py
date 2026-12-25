"""Young player faces. Same decals per head as before, but the content moved:
Brows (tinted by hair): brows, freckles, moles, nicks | Eye L/R + Blink L/R (not tinted): eyes, folds, light under the brow
Mouth and talk frames (not tinted): mouth AND nose, so the lines keep their light edge on dark skin.
Iris stays at (282,159.5) r25."""
from parts import *

LINE = (32, 16, 18)
RIM = (244, 202, 170)       # close to light skin (invisible there), reads as a lit edge on dark skin


def rim(f, pts, w, a=.42, off=(0.8, 2.1), grow=3.6):
    m = f.stroke_mask([(x + off[0], y + off[1]) for x, y in pts], [v + grow * min(1, v / 1.5) for v in w], .05)
    f.wash(m, RIM, a, .7)


def line(f, pts, w, a=1.0, r=.42, rough=.12):
    if r:
        rim(f, pts, w, r)
    f.stroke(pts, w, LINE, a=a, rough=rough)


def underlight(f, k=1.0):
    """Soft light on the brow bone: lifts dark brows off dark skin. In the open and the closed eye alike."""
    f.wash(f.stroke_mask([(246, 121), (282, 113), (318, 115), (342, 126)], [2, 7, 8, 2], 0), RIM, .24 * k, 4.2)


def yeye(e, side, seed):
    f = Face(seed + (40 if side == "Right" else 0)); f.flip = side == "Right"
    underlight(f, e.get("under", 1))
    up, lo = e["up"], e["low"]
    ball = f.shape_mask(up, lo)
    f.lay(ball, (238, 232, 222))
    sh = f.stroke_mask([(x, y + 1) for x, y in up], [8, 13, 14, 13, 8], 0).filter(ImageFilter.GaussianBlur(2.4 * K))
    f.lay(sh, (96, 84, 98), .62, inside=ball)
    f.erase(f.circle(*IRIS[:2], IRIS[2] - 1.2))
    hole = Image.fromarray(np.minimum(np.asarray(f.circle(*IRIS[:2], IRIS[2] - .2)), np.asarray(ball)))
    f.lay(sh, LINE, .46, inside=hole)
    # light pooling low in the iris and one clear glint, same side on both eyes
    x, y, r = IRIS
    pool = f.stroke_mask([(x - 13, y + 12), (x, y + 18), (x + 13, y + 12)], [1, 6, 1], 0).filter(ImageFilter.GaussianBlur(1.3 * K))
    f.lay(pool, (255, 244, 226), .38, inside=hole)
    gx = x + (6.4 if f.flip else -6.4)
    f.lay(f.circle(gx, y - 7.2, e.get("glint", 4.6)), (255, 253, 248), .96, inside=hole)
    # lower lid: only a light line, open towards the nose
    n = len(lo)
    f.stroke(lo, e.get("lw", [.3, .9, 1.7, 2.3, 1.6]), LINE, a=.88, rough=.16)
    # upper lid: one brush stroke, thick over the outer half
    top = [(x0, y0 - t) for (x0, y0), t in zip(up, e["t"])]
    f.lay(f.shape_mask(top, up), LINE)
    f.stroke(up, [1.6, 2.4, 2.4, 2.4, 1.6], LINE, rough=.18)
    f.stroke(top, [1.2, 1.8, 1.8, 1.8, 1.2], LINE, rough=.22)
    if "tail" in e:
        f.stroke(e["tail"], e.get("tailw", [4.6, 3.6, .5]), LINE)
    for l in e.get("lash", []):
        f.stroke(l, [3.8, 2.6, .4], LINE)
    for l in e.get("lowlash", []):
        f.stroke(l, [1.8, 1.4, .3], LINE, a=.9)
    if "fold" in e:
        line(f, e["fold"], e.get("fw", [.3, 1.7, 1.8, .4]), a=.8, r=.22)
    return f.png()


def yblink(e, side, seed):
    """Closed lid lands on this eye's own lower lid, so nothing jumps."""
    f = Face(seed + 70); f.flip = side == "Right"
    underlight(f, e.get("under", 1))
    lo, up = e["low"], e["up"]
    c = [(lo[0][0], lo[0][1] + 5)] + [(x, y - d) for (x, y), d in zip(lo[1:4], (5, 5, 4))] + [(lo[4][0], lo[4][1] + 6)]
    rim(f, c, [1, 4, 5, 4.6, 1], .30)
    f.stroke(c, [1.0, 3.6, 4.8, 5.2, 1.2], LINE, rough=.14)
    if "tail" in e and e["tail"][2][1] < e["tail"][0][1] - 1:      # upturned corner
        ox, oy = c[4]
        f.stroke([c[3], (ox - 2, oy), (ox + 12, oy - 6)], [4.2, 3.4, .5], LINE)
    else:
        ox, oy = c[4]
        f.stroke([c[3], (ox - 1, oy), (ox + 7, oy + 1)], [4.2, 3.0, .5], LINE)
    if e.get("lash"):
        for t, dx, dy in ((.80, 11, 9), (.93, 13, 6)):
            q = spline(c)[int(t * 159)]
            f.stroke([tuple(q), (q[0] + dx * .55, q[1] + dy * .75), (q[0] + dx, q[1] + dy)], [3.0, 2.0, .4], LINE)
    fo = e.get("fold")
    if fo:
        line(f, [(x, y + 9) for x, y in fo], [.3, 1.3, 1.3, .3], a=.55, r=.18)
    return f.png()


# ------------------------------------------------------------------ brows (tinted)
def ybrow(f, spine, w, hairs=16, wild=.7, dark=5):
    """Clean young brow: one tapered stroke with a few hairs breaking it; ink only as a thin edge."""
    c = spline(spine)
    f.stroke([(x, y + .9) for x, y in spine], [w[0] * .85] + [v + 1.3 for v in w[1:]], INK, rough=.12)
    f.stroke(spine, [w[0] * .62] + [max(v - 1.3, .4) for v in w[1:]], HAIR, rough=.12)
    for i in range(hairs):
        t = (i + f.rng.uniform(.1, .9)) / hairs * .9
        k = int(t * 159); ww = np.interp(t, np.linspace(0, 1, len(w)), w)
        d = c[min(k + 8, 159)] - c[max(k - 8, 0)]; d = d / max(np.hypot(*d), 1e-3)
        s = c[k] + np.array([-d[0] * 3, f.rng.uniform(-.3, .42) * ww])
        lift = ww * (.62 if t < .3 else .3 if t < .65 else -.02) * f.rng.uniform(.5, 1.1) * wild
        e = s + d * f.rng.uniform(11, 18) + np.array([0, -lift])
        dk = i % dark == dark - 1
        f.stroke([tuple(s), tuple((s + e) / 2 + np.array([0, -lift * .1])), tuple(e)], [.9, 1.5 if dk else 2.3, .3], INK if dk else HAIR, a=.75 if dk else 1)


def ybase(d, seed):
    f = Face(seed)
    for s in (0, 1):
        f.flip = bool(s)
        ybrow(f, d["brow"][s if len(d["brow"]) > 1 else 0], d["bw"], d.get("hairs", 16), d.get("wild", .7))
    f.flip = False
    for x, y, r in d.get("mole", []):
        f.lay(f.circle(x, y, r), INK, .92)
    if "freckles" in d:
        for i in range(d["freckles"] * 2):
            side = 1 if i % 2 else -1
            u = f.rng.uniform(0, 1) ** .8
            x = 209.5 + side * (16 + 76 * u); y = 212 - 9 * u + f.rng.uniform(-7, 7)
            f.lay(f.circle(x, y, f.rng.uniform(1.0, 1.9)), (92, 56, 44), f.rng.uniform(.34, .60))
    for p, w in d.get("nick", []):
        f.erase(f.stroke_mask(p, w, .15))
    return f.png()


# ------------------------------------------------------------------ nose + mouth (not tinted)
def ynose(f, k):
    if k == "broad":
        return _broad(f)
    if k == "dot":
        line(f, [(202, 229), (209.5, 232), (217, 229)], [.5, 3.4, .5])
    elif k == "short":
        line(f, [(214, 212), (220, 226), (213, 234)], [.4, 3.5, .5])
        line(f, [(199, 233), (205.5, 235), (211, 233.5)], [.4, 2.3, .4], a=.95)
    elif k == "straight":
        line(f, [(214, 194), (217, 212), (222, 228), (214, 235)], [.3, 1.9, 3.8, .5])
        line(f, [(199, 235), (206, 237.5), (212, 235.5)], [.4, 2.7, .4])


def _broad(f):
    line(f, [(222, 206), (228, 222), (231, 231), (224, 237)], [.4, 2.0, 3.6, .6])
    line(f, [(196, 235.5), (209, 239.5), (221, 236)], [.5, 3.4, .5])
    line(f, [(192, 223), (188.5, 230), (194, 235)], [.4, 2.4, .4], a=.95)


def ymouth(kind, nose, seed):
    f = Face(seed); ynose(f, nose)
    if kind == "smile":         # closed, corners lifted a little more on one side
        line(f, [(183, 273), (195, 278), (210, 279.4), (226, 277), (239, 270.5)], [1.2, 3.8, 4.2, 4.0, 1.2])
        line(f, [(238, 267), (242, 270), (241.5, 274)], [.4, 2.0, .4], a=.85)
        line(f, [(202, 291), (211, 292.5), (220, 291)], [.3, 1.7, .3], a=.6)
    elif kind == "stubborn":    # pressed flat, one corner tucked
        line(f, [(186, 279), (199, 276.5), (212, 277.5), (225, 276.5), (237, 280)], [2.0, 4.2, 3.6, 4.2, 1.8])
        line(f, [(201, 288.5), (211, 286.5), (221, 288.5)], [.3, 2.0, .3], a=.65)
    elif kind == "calm":        # adult: wider, level, a shadow under the lip
        line(f, [(176, 281), (193, 278.6), (210, 280.4), (227, 278.6), (244, 280.5)], [1.4, 4.4, 3.8, 4.4, 1.3])
        line(f, [(195, 292), (210, 294.6), (225, 292)], [.4, 2.6, .4], a=.75)
    elif kind == "shy":         # small and soft
        lip = (150, 62, 62)
        c = [(192, 277), (201, 275.6), (210, 277.4), (219, 275.6), (228, 277)]
        f.lay(f.shape_mask(c, [(196, 278), (202, 283), (210, 284.8), (218, 283), (224, 278)]), lip, .36)
        f.lay(f.shape_mask(c, [(195, 276.5), (203, 272.2), (210, 273.8), (217, 272.2), (225, 276.5)]), lip, .48)
        line(f, c, [.9, 3.3, 2.6, 3.3, .9])
        line(f, [(203, 288), (210, 289.4), (217, 288)], [.3, 1.6, .3], a=.6)
    elif kind == "smirk":
        lip = (142, 54, 58)
        c = [(183, 279), (197, 278.6), (211, 278.4), (226, 274), (239, 266.5)]
        f.lay(f.shape_mask(c, [(188, 279.6), (200, 285), (212, 286), (225, 280.5), (235, 270)]), lip, .34)
        f.lay(f.shape_mask(c, [(188, 278.4), (203, 274), (211, 275), (219, 271.8), (235, 268)]), lip, .46)
        line(f, c, [1.0, 3.5, 3.3, 3.6, 1.1])
        line(f, [(236, 263), (241, 266.5), (240.5, 271)], [.4, 2.1, .4], a=.9)
        line(f, [(204, 290.5), (212, 291.4), (220, 289)], [.3, 1.6, .3], a=.6)
    return f.png()


def ytalk(i, nose, seed=177):
    """Talking frames for the young mouths (centre y 277), one trio per nose."""
    f = Face(seed + i); ynose(f, nose)
    dark, teeth, tongue = (58, 18, 22), (226, 218, 204), (140, 58, 58)
    x0, x1, t, b = {2: (196, 223, 270, 287), 3: (187, 232, 272.5, 286), 4: (182, 237, 271, 291)}[i]
    cy = 276.5
    top = [(x0, cy), (209.5, t), (x1, cy)] if i == 2 else [(x0, cy), (198, t + .6), (209.5, t + 1.4), (221, t + .6), (x1, cy)]
    bot = [(x0, cy), (209.5, b), (x1, cy)] if i == 2 else [(x0, cy), (197, b - 1.6), (209.5, b), (222, b - 1.6), (x1, cy)]
    m = f.shape_mask(top, bot)
    rim(f, bot, [1, 3, 1] if i == 2 else [1, 3, 3, 3, 1], .3)
    f.lay(m, dark)
    if i > 2:
        f.lay(f.shape_mask([(x0 + 5, t - 4), (x1 - 5, t - 4)], [(x0 + 5, cy + .4), (209, cy + 1.6), (x1 - 5, cy + .4)]), teeth, 1, inside=m)
    f.lay(f.circle(209.5, b + 6, 9.5), tongue, .9, inside=m)
    f.stroke(top, [1.2, 2.8, 1.2] if i == 2 else [.9, 2.8, 2.5, 2.8, .9], LINE)
    f.stroke(bot, [1.2, 2.3, 1.2] if i == 2 else [.8, 1.9, 2.3, 1.9, .8], LINE)
    return f.png()


# ------------------------------------------------------------------ the first four
YOUNG = {
    "YM1": dict(  # bright: open round-almond eyes, loose brows, half a smile
        eye=dict(up=[(238, 166), (254, 147), (282, 137), (311, 142), (333, 161)], t=[1, 4.6, 6.6, 6.8, 2],
                 low=[(238, 166), (253, 182), (282, 189.5), (311, 184), (333, 161)],
                 tail=[(322, 148), (333, 157), (340, 164)], fold=[(258, 131), (284, 122.5), (312, 126), (332, 141)]),
        brow=[[(238, 119), (264, 109), (300, 103), (341, 114)], [(238, 116), (264, 106), (300, 101), (341, 113)]], bw=[9, 12, 10, 2], wild=1.1, hairs=22,
        mouth=("smile", "short")),
    "YM2": dict(  # cold, stubborn: narrow monolid turned up at the outside
        eye=dict(up=[(236, 169), (255, 153), (282, 143.5), (312, 144), (338, 153)], t=[1, 5.5, 9.6, 6.4, 2],
                 low=[(236, 169), (254, 181), (283, 187), (314, 178), (338, 153)],
                 tail=[(327, 147), (337, 151), (343, 157)], tailw=[4, 3.4, .5], glint=4.0),
        brow=[[(236, 128), (264, 121), (304, 113), (348, 113)]], bw=[8, 11, 9.6, 2], wild=.5, hairs=16,
        mouth=("stubborn", "straight")),
    "YF1": dict(  # shy, kind: big round eyes, short soft brows lifted in the middle
        eye=dict(up=[(240, 163), (255, 143.5), (282, 134.5), (309, 140), (329, 160)], t=[1, 4.6, 7, 7.6, 3],
                 low=[(240, 163), (254, 182), (282, 191), (310, 185.5), (329, 160)], glint=4.8,
                 tail=[(319, 146), (332, 154), (343, 154)], lash=[[(311, 135), (325, 137), (337, 133)], [(326, 150), (339, 147), (348, 141)]],
                 lowlash=[[(312, 185), (318, 189), (324, 190)], [(319, 179), (326, 182), (331, 182)]],
                 fold=[(256, 127), (284, 118.5), (312, 122.5), (331, 137)]),
        brow=[[(245, 104), (267, 99.5), (296, 101), (326, 112)]], bw=[6, 7.4, 6.2, 1.6], wild=.5, hairs=13,
        mouth=("shy", "dot"), freckles=15),
    "YF2": dict(  # sly, cocky: upturned eyes, one brow up
        eye=dict(up=[(234, 173), (253, 152), (282, 139.5), (313, 137.5), (344, 143)], t=[1, 5, 7.4, 8, 3],
                 low=[(234, 173), (254, 184), (283, 189), (316, 179.5), (344, 143)],
                 tail=[(328, 137), (347, 135), (364, 124)], lash=[[(318, 131), (333, 126), (343, 117)]],
                 fold=[(262, 128), (290, 119.5), (318, 119), (340, 124)]),
        brow=[[(238, 113), (266, 99), (304, 91), (346, 103)], [(236, 123), (264, 115), (304, 106), (346, 110)]], bw=[6.5, 9, 7.6, 1.6], wild=.7, hairs=15,
        mouth=("smirk", "short"), mole=[(262, 263, 2.6)]),
}


YOUNG["AM1"] = dict(  # adult player: level, steady; lower lid and brow carry the years, no wrinkles
    eye=dict(up=[(234, 168), (253, 152.5), (282, 143), (313, 145), (344, 158)], t=[1.4, 5.4, 8, 6.4, 2],
             low=[(234, 168), (254, 180), (283, 186.6), (315, 179), (344, 158)], lw=[.5, 1.5, 2.4, 2.4, 1.3], glint=3.6,
             tail=[(332, 151), (343, 157), (350, 163)], fold=[(247, 138), (276, 128), (312, 129), (341, 143)], fw=[.4, 2.2, 2.2, .4], under=.8),
    brow=[[(230, 126), (260, 115), (302, 107), (354, 118)], [(231, 124), (260, 114), (302, 107), (352, 119)]], bw=[11, 14.5, 12.5, 2.2], wild=1.0, hairs=26,
    mouth=("calm", "broad"))


def layers(n, seed=None):
    d = YOUNG[n]; s = seed or sum(map(ord, n))
    o = {f"{n}_Brows": ybase(d, s), f"{n}_Mouth": ymouth(*d["mouth"], s + 3)}
    for side in ("Left", "Right"):
        o[f"{n}_Eye_{side}"] = yeye(d["eye"], side, s + 5)
        o[f"{n}_Blink_{side}"] = yblink(d["eye"], side, s + 5)
    return o
