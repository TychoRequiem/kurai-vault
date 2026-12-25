"""Player families: one person at three ages (Y young, A adult, O old).
Parts per gender: eye shapes (open + own blink), nose+mouth pairs (+ talk frames per nose), one brow per family (with its moles/freckles).
Likeness = same eye geometry, brow line, nose type, mouth habit, moles. Age only transforms them. No scars or markings here."""
import copy
from young import *

# ------------------------------------------------------------------ same look, faster: work on the mask's own box
def _lay(self, m, color, a=1.0, inside=None):
    b = m.getbbox()
    if not b:
        return
    arr = np.asarray(m.crop(b), np.float32) * a
    if inside is not None:
        arr = arr * (np.asarray(inside.crop(b), np.float32) / 255)
    im = Image.new("RGBA", (b[2] - b[0], b[3] - b[1]), tuple(color) + (0,))
    im.putalpha(Image.fromarray(arr.clip(0, 255).astype(np.uint8)))
    self.im.paste(Image.alpha_composite(self.im.crop(b), im), b[:2])


def _wash(self, m, color, a, blur):
    b = m.getbbox()
    if not b:
        return
    g = int(blur * K * 3.2) + 2
    b = (max(b[0] - g, 0), max(b[1] - g, 0), min(b[2] + g, N), min(b[3] + g, N))
    o = Image.new("L", (N, N), 0); o.paste(m.crop(b).filter(ImageFilter.GaussianBlur(blur * K)), b[:2])
    self.lay(o, color, a)


Face.lay, Face.wash = _lay, _wash


def soft(m, blur):
    b = m.getbbox(); g = int(blur * K * 3.2) + 2
    b = (max(b[0] - g, 0), max(b[1] - g, 0), min(b[2] + g, N), min(b[3] + g, N))
    o = Image.new("L", (N, N), 0); o.paste(m.crop(b).filter(ImageFilter.GaussianBlur(blur * K)), b[:2])
    return o


# ------------------------------------------------------------------ EYES (young form; character's left eye)
def E(up, low, t=(1, 4.8, 7, 6.8, 2), tail=None, fold=None, lash=(), lowlash=(), glint=4.6, **o):
    ox, oy = up[4]
    return dict(up=up, low=low, t=list(t), tail=tail or [(ox - 11, oy - 12), (ox, oy - 3), (ox + 7, oy + 4)], fold=fold, lash=list(lash), lowlash=list(lowlash), glint=glint, **o)


EM = {
    1: E(**{k: v for k, v in YOUNG["YM1"]["eye"].items()}),                                        # open round almond
    2: E([(236, 169), (255, 153), (282, 143.5), (312, 144), (338, 153)], [(236, 169), (254, 181), (283, 187), (314, 178), (338, 153)],
         t=(1, 5.5, 9.4, 6.4, 2), tail=[(327, 147), (337, 151), (343, 157)], glint=4, bag=1, crow=3),  # narrow monolid
    3: E([(241, 164), (255, 144), (282, 133.5), (309, 139), (330, 160)], [(241, 164), (254, 183), (282, 191), (310, 186), (330, 160)],
         t=(1, 4.4, 6, 6, 2), fold=[(257, 127), (284, 118.5), (311, 122.5), (330, 137)], glint=5, bag=2, crow=2),  # big, round, boyish
    4: E([(238, 159), (254, 144.5), (281, 138), (311, 146), (337, 168)], [(238, 159), (252, 177), (281, 189), (313, 187.5), (337, 168)],
         t=(1, 4.6, 6.6, 7.4, 3), tail=[(324, 154), (337, 166), (344, 175)], fold=[(256, 131), (283, 124), (312, 131), (337, 149)], bag=2, crow=2),  # drooping, gentle
    5: E([(235, 174), (254, 155), (283, 142), (314, 138), (344, 143)], [(235, 174), (255, 184), (284, 188), (317, 178.5), (344, 143)],
         t=(1, 4.8, 7, 6.8, 2.4), tail=[(330, 136), (345, 138), (355, 132)], fold=[(262, 131), (291, 122.5), (318, 121.5), (340, 126)], bag=1, crow=3),  # fox, upturned
    6: E([(237, 163), (255, 153), (282, 149), (311, 151), (335, 163)], [(237, 163), (253, 179), (282, 188), (312, 184), (335, 163)],
         t=(1, 4.6, 6, 6, 2), fold=[(248, 145), (280, 135.5), (314, 138), (337, 153)], fw=[.4, 2.4, 2.3, .4], glint=3.8, bag=2, crow=2),  # heavy-lidded, sleepy
    7: E([(233, 168), (253, 151), (282, 141), (315, 143), (347, 158)], [(233, 168), (254, 181), (283, 187), (316, 180.5), (347, 158)],
         t=(1, 5, 7.4, 6.4, 2), fold=[(252, 135), (282, 126), (316, 128), (344, 142)], bag=1, crow=3),  # long, level
    8: E([(238, 161), (250, 145.5), (282, 140), (317, 142), (337, 157)], [(238, 161), (250, 181), (283, 187.5), (317, 183.5), (337, 157)],
         t=(1.4, 6, 6.6, 7, 3), fold=[(250, 137), (283, 131), (317, 133), (336, 145)], fw=[.4, 2, 2, .4], bag=2, crow=2),  # squared, deep-set
    9: E([(239, 166), (256, 150.5), (283, 142), (311, 146), (333, 162)], [(239, 166), (255, 182), (283, 189), (311, 184), (333, 162)],
         t=(1, 6, 9, 7, 2), glint=4.4, bag=1, crow=2),                                               # soft monolid
    10: E([(238, 166), (254, 143.5), (282, 130.5), (313, 135), (339, 155)], [(238, 166), (254, 183), (283, 189), (314, 182), (339, 155)],
          t=(1, 4.4, 6, 6, 2), tail=[(328, 143), (339, 151), (347, 156)], fold=[(262, 122), (287, 114.5), (316, 118), (338, 132)], glint=4, bag=1, crow=3),  # keen, wide open
}
EF = {
    1: E(**{k: v for k, v in YOUNG["YF1"]["eye"].items()}),                                        # big round, soft lashes
    2: E(**{k: v for k, v in YOUNG["YF2"]["eye"].items()}, bag=1, crow=3),                         # upturned, long wing
    3: E([(233, 169), (253, 152), (282, 141), (314, 142), (346, 156)], [(233, 169), (254, 182), (283, 188), (316, 181), (346, 156)],
         t=(1, 5, 7.6, 7.8, 3), tail=[(332, 143), (347, 151), (359, 152)], lash=[[(322, 137), (337, 138), (349, 133)]],
         fold=[(252, 135), (282, 125.5), (316, 126), (344, 139)], bag=1, crow=2),                   # long almond
    4: E([(238, 160), (254, 145), (281, 137.5), (311, 145), (336, 167)], [(238, 160), (252, 178), (281, 189.5), (313, 188), (336, 167)],
         t=(1, 4.8, 7, 8, 3.6), tail=[(323, 152), (338, 164), (350, 169)], lash=[[(328, 157), (342, 159), (351, 157)]],
         lowlash=[[(314, 188), (320, 192), (326, 193)]], fold=[(256, 130), (283, 122.5), (312, 129.5), (337, 148)], bag=2, crow=2),  # drooping, tender
    5: E([(236, 169), (255, 153.5), (282, 144.5), (312, 145), (338, 154)], [(236, 169), (254, 181), (283, 187), (314, 179), (338, 154)],
         t=(1, 6, 9.4, 7.6, 2.6), tail=[(327, 147), (340, 150), (351, 147)], lash=[[(318, 141), (331, 140), (341, 135)]], glint=4, bag=1, crow=2),  # narrow monolid
    6: E([(238, 163), (255, 152.5), (282, 148), (311, 150), (335, 162)], [(238, 163), (253, 180), (282, 189), (312, 185), (335, 162)],
         t=(1, 4.8, 6.6, 7.4, 3), tail=[(323, 152), (337, 159), (349, 161)], lash=[[(328, 153), (341, 153), (350, 149)]],
         fold=[(249, 144), (280, 134.5), (314, 137), (338, 151)], fw=[.4, 2.2, 2.2, .4], glint=3.8, bag=2, crow=2),  # sleepy
    7: E([(235, 172), (254, 156), (283, 145), (314, 142), (344, 148)], [(235, 172), (255, 182), (284, 186.5), (316, 177), (344, 148)],
         t=(1, 5, 7.6, 7.4, 2.6), tail=[(330, 141), (346, 142), (360, 135)], fold=[(258, 138), (289, 128.5), (318, 126.5), (342, 131)], glint=4, bag=1, crow=3),  # sharp, narrow
    8: E([(241, 163), (255, 143), (283, 132.5), (311, 138), (333, 159)], [(241, 163), (255, 182), (283, 190), (312, 184), (333, 159)],
         t=(1, 4.6, 7, 8, 3.4), tail=[(322, 144), (335, 153), (347, 153)], lash=[[(303, 133), (315, 127), (323, 121)], [(315, 137), (329, 134), (339, 128)]],
         fold=[(259, 125.5), (285, 117), (313, 120.5), (334, 135)], bag=1, crow=2),                 # doe, thick lashes
    9: E([(238, 167), (255, 149), (283, 140), (312, 144), (335, 161)], [(238, 167), (256, 178.5), (283, 182.5), (312, 178.5), (335, 161)],
         t=(1, 5, 7.2, 7.2, 3), tail=[(324, 150), (337, 158), (349, 158)], fold=[(256, 134), (284, 125.5), (313, 129), (334, 143)],
         lw=[.4, 1.4, 2.2, 2.4, 1.4], bag=2, crow=3),                                                # smiling eyes, raised lower lid
    10: E([(238, 165), (253, 147), (282, 138), (313, 141.5), (337, 158)], [(238, 165), (253, 181), (283, 188), (314, 182), (337, 158)],
          t=(1, 4.4, 6, 6, 2), fold=[(256, 132), (284, 123.5), (314, 126), (335, 140)], bag=1, crow=2),  # plain, no lashes
}


def cover(e, cap):
    """The iris is a separate full circle under this image, so the inked lid must reach its top and the lower lid its bottom."""
    u = e["up"]; d = max(u[2][1] - cap, 0)
    e["up"] = u = [(x, y - d * q) for (x, y), q in zip(u, (0, .8, 1, .8, 0))]
    t = e["t"]
    t[2] = max(t[2], u[2][1] - 133.6); t[1] = max(t[1], min(u[1][1] - 146, t[2] * .95)); t[3] = max(t[3], min(u[3][1] - 141.5, t[2] * .95))
    e["low"] = [(x, max(y, m)) for (x, y), m in zip(e["low"], (0, 178.5, 185, 178, 0))]
    return e


def eage(e, age):
    e = _eage(e, age)
    return cover(e, {"Y": 142.5, "A": 144.5, "O": 145.5}[age])


def _eage(e, age):
    e = copy.deepcopy(e)
    if age == "Y":
        return e
    lx, ly = np.array(e["low"], float).T
    k = (0, .12, .13, .16, 0) if age == "A" else (0, .13, .17, .27, .0)
    h = [np.interp(x, lx, ly) - y for x, y in e["up"]]
    e["up"] = [(x, y + q * v) for (x, y), q, v in zip(e["up"], k, h)]
    dy = k[2] * h[2]
    if age == "A":                                              # firmer lid and fold, a touch less open; lower lid (so the blink) unchanged
        e["t"] = [v + q for v, q in zip(e["t"], (.4, 1.2, 1.4, 1.2, .4))]
        if e["fold"]:
            e["fold"] = [(x, y + dy * .75) for x, y in e["fold"]]; e["fw"] = [v * 1.35 for v in e.get("fw", [.3, 1.7, 1.8, .4])]
        e["tail"] = [(x, y + 3) for x, y in e["tail"]]; e["lash"] = [[(x, y + 3) for x, y in l] for l in e["lash"]]
        e["lowlash"] = []; e["lw"] = [v * 1.35 for v in e.get("lw", [.4, 1.1, 1.8, 2.3, 1.6])]; e["glint"] -= .9
        return e
    drop = 3.5
    e["up"][4] = (e["up"][4][0], e["up"][4][1] + drop)
    e["low"] = [(x, y + d) for (x, y), d in zip(e["low"], (0, 1.2, 1.8, 2.4, drop))]
    e["t"] = [v * .74 for v in e["t"]]
    e["tail"] = [(x - 1.5 * i, y + 5 + 2 * i) for i, (x, y) in enumerate(e["tail"])]
    e["tailw"] = [3.8, 2.8, .5]
    e["lash"] = [[(x, y + 8) for x, y in l] for l in e["lash"][-1:]]; e["lowlash"] = []
    e["lw"] = [.5, 1.6, 2.1, 2.2, 1.3]; e["glint"] = max(e["glint"] - 1.2, 3); e["dim"] = 1
    u = e["up"]; ox, oy = u[4]
    # the lid's own fold sinks and hangs over the outer corner
    e["fold"] = [(u[1][0] - 3, u[1][1] - 10), (u[2][0], u[2][1] - 11.5), (u[3][0] + 3, u[3][1] - 9), (ox + 7, oy + 1)]
    e["fw"] = [.5, 2.4, 2.8, .6]
    lo = e["low"]; L = []
    L.append(([(lo[1][0] - 3, lo[1][1] + 10), (lo[2][0] - 6, lo[2][1] + 11), (lo[3][0] - 4, lo[3][1] + 9), (lo[3][0] + 9, lo[3][1] + 2)], [.4, 2.5, 2.2, .4], .9))
    if e.get("bag", 1) > 1:
        L.append(([(lo[1][0] + 4, lo[1][1] + 19), (lo[2][0], lo[2][1] + 19), (lo[3][0] - 2, lo[3][1] + 16)], [.3, 1.7, .3], .7))
    cx, cy = ox + 15, oy + 4
    for a, ln in ((-.42, 13), (.08, 15), (.52, 12))[:e.get("crow", 2)] if e.get("crow", 2) > 2 else ((-.25, 13), (.35, 13)):
        s = (cx, cy + 11 * a); L.append(([s, (s[0] + ln * .55, s[1] + ln * a * .8), (s[0] + ln, s[1] + ln * a * 1.2)], [1.7, 1.6, .3], .85))
    e["lines"] = L
    return e


def fore(f, k):
    """Old only: forehead and frown lines, half in each eye image so they stay during a blink."""
    if k % 3 != 2:
        line(f, [(209.5, 92), (236, 89), (266, 91), (290, 96)], [1.6, 2, 1.8, .3], a=.62, r=.26)
    if k % 3 == 1:
        line(f, [(209.5, 80), (232, 78), (262, 81)], [1.3, 1.6, .3], a=.5, r=.22)
    if k % 2:
        line(f, [(218, 120), (215.5, 130), (218.5, 141)], [.4, 2.4, .4], a=.85, r=.36)


def eye(e, side, seed, age, k=0):
    f = Face(seed + (40 if side == "Right" else 0)); f.flip = side == "Right"
    underlight(f, .8 if age != "Y" else 1)
    up, lo = e["up"], e["low"]
    ball = f.shape_mask(up, lo)
    f.lay(ball, (228, 219, 203) if age == "O" else (238, 232, 222))
    sh = soft(f.stroke_mask([(x, y + 1) for x, y in up], [8, 13, 14, 13, 8], 0), 2.4)
    f.lay(sh, (96, 84, 98), .62, inside=ball)
    x, y, r = IRIS
    f.erase(f.circle(x, y, r - 1.2))
    hole = Image.fromarray(np.minimum(np.asarray(f.circle(x, y, r - .2)), np.asarray(ball)))
    # skin side of the lid must not show the iris: the lid covers it with ink + the soft shadow above
    f.lay(sh, LINE, .46, inside=hole)
    f.lay(soft(f.stroke_mask([(x - 13, y + 12), (x, y + 18), (x + 13, y + 12)], [1, 6, 1], 0), 1.3), (255, 244, 226), .38, inside=hole)
    f.lay(f.circle(x + (6.4 if f.flip else -6.4), max(y - 7.2, np.interp(x, [p[0] for p in up], [p[1] for p in up]) + 8), e["glint"]), (255, 253, 248), .96, inside=hole)
    f.stroke(lo, e.get("lw", [.3, .9, 1.7, 2.3, 1.6]), LINE, a=.88, rough=.16)
    top = [(a, b - t) for (a, b), t in zip(up, e["t"])]
    f.lay(f.shape_mask(top, up), LINE)
    f.lay(Image.fromarray(np.minimum(np.asarray(f.circle(x, y, r + .5)), 255 - np.asarray(f.shape_mask(up, [(a, 230) for a, _ in up])))), LINE)
    if e["t"][2] > 9:                                           # a deep lid: one mid-tone crease, so it reads as skin folding and not as paint
        f.stroke([(a, b - t * .60) for (a, b), t in list(zip(up, e["t"]))[1:4]], [.3, 1.5, .3], (142, 98, 80), a=.7)
    f.stroke(up, [1.6, 2.4, 2.4, 2.4, 1.6], LINE, rough=.18); f.stroke(top, [1.2, 1.8, 1.8, 1.8, 1.2], LINE, rough=.22)
    f.stroke(e["tail"], e.get("tailw", [4.6, 3.6, .5]), LINE)
    for l in e["lash"]:
        f.stroke(l, [3.8, 2.6, .4], LINE)
    for l in e["lowlash"]:
        f.stroke(l, [1.8, 1.4, .3], LINE, a=.9)
    if e["fold"]:
        line(f, e["fold"], e.get("fw", [.3, 1.7, 1.8, .4]), a=.92 if age == "O" else .8, r=.34 if age == "O" else .22)
    if age == "O":
        for p, w, a in e["lines"]:
            line(f, p, w, a=a, r=.34)
        fore(f, k)
    return f.png()


def blink(e, side, seed, age, k=0):
    f = Face(seed + 70); f.flip = side == "Right"
    underlight(f, .8 if age != "Y" else 1)
    lo = e["low"]
    c = [(lo[0][0], lo[0][1] + 5)] + [(x, y - d) for (x, y), d in zip(lo[1:4], (5, 5, 4))] + [(lo[4][0], lo[4][1] + 6)]
    ox, oy = c[4]
    rim(f, c, [1, 4, 5, 4.6, 1], .30)
    f.stroke(c, [1.0, 3.6, 4.8, 5.2, 1.2] if age != "O" else [1, 3.2, 4, 4.2, 1.2], LINE, rough=.14)
    t = e["tail"]
    if t[2][1] < t[0][1] - 1:
        f.stroke([c[3], (ox - 2, oy), (ox + 12, oy - 6)], [4.2, 3.4, .5], LINE)
    else:
        f.stroke([c[3], (ox - 1, oy), (ox + 7, oy + 1)], [4.2, 3.0, .5], LINE)
    if e["lash"]:
        for u, dx, dy in ((.80, 11, 9), (.93, 13, 6))[:1 if age == "O" else 2]:
            q = spline(c)[int(u * 159)]
            f.stroke([tuple(q), (q[0] + dx * .55, q[1] + dy * .75), (q[0] + dx, q[1] + dy)], [3.0, 2.0, .4], LINE)
    if e["fold"]:
        line(f, [(x, y + 9) for x, y in e["fold"][:3]] + [e["fold"][3]], [.3, 1.3, 1.3, .3] if age != "O" else [.4, 2, 2.2, .5], a=.55 if age != "O" else .8, r=.18 if age != "O" else .3)
    if age == "O":
        for p, w, a in e["lines"]:
            line(f, p, w, a=a, r=.34)
        fore(f, k)
    return f.png()


# ------------------------------------------------------------------ BROWS (tinted by hair colour), with moles and freckles
def B(sp, w, hairs=18, wild=.8, sp2=None, mole=(), fr=0):
    return dict(brow=[sp] if sp2 is None else [sp, sp2], bw=w, hairs=hairs, wild=wild, mole=list(mole), fr=fr)


def brows(d, age, seed, fem):
    f = Face(seed)
    kw = {"Y": 1, "A": 1.2 if fem else 1.36, "O": .80}[age]
    for s in (0, 1):
        f.flip = bool(s)
        p = d["brow"][s if len(d["brow"]) > 1 else 0]
        if age == "A":
            p = [(x - q, y + u) for (x, y), q, u in zip(p, (2.5, 0, -1, -5), (5, 4.5, 4, 5))]
        elif age == "O":
            p = [(x + q, y + u) for (x, y), q, u in zip(p, (2, 0, 0, 1), (.5, .5, 2.5, 7))]
        w = [v * kw for v in d["bw"]]
        wild = d["wild"] * {"Y": 1, "A": 1.05, "O": 1.7}[age]
        ybrow(f, p, w, int(d["hairs"] * {"Y": 1, "A": 1.3, "O": .95}[age]), wild)
        if age == "O":                                          # thinned out: skin between the hairs, and a few long ones
            c = spline(p); mw = max(w)
            for i in range(7):
                j = int(f.rng.uniform(.25, .97) * 150); q = c[j]; l = mw * f.rng.uniform(.5, .9)
                f.erase(f.stroke_mask([(q[0] - 3, q[1] + l), (q[0] + 1, q[1]), (q[0] + 5, q[1] - l)], [.3, f.rng.uniform(.9, 1.9), .3], .2), .85)
            for i in range(3 if fem else 6):
                j = int(f.rng.uniform(.1, .85) * 150); q = c[j]
                f.stroke([(q[0], q[1] + mw * .3), (q[0] + 6, q[1] - mw * .35), (q[0] + 14, q[1] - mw * f.rng.uniform(.5, .85))], [.8, 1.7, .3], HAIR)
    f.flip = False
    for x, y, r in d["mole"]:
        f.lay(f.circle(x, y, r * (1.08 if age == "O" else 1)), INK, .92)
    if d["fr"]:
        g = np.random.default_rng(seed // 10)
        for i in range(d["fr"] * 2):
            side = 1 if i % 2 else -1
            x = 209.5 + side * (16 + 76 * g.uniform() ** .8); y = 212 - 9 * abs(x - 209.5) / 92 + g.uniform(-7, 7); r = g.uniform(1.0, 1.9); a = g.uniform(.34, .60)
            f.lay(f.circle(x, y, r), (92, 56, 44), a * {"Y": 1, "A": .8, "O": .6}[age])
    if age == "O":                                              # two or three age spots, kept to the temple
        g = np.random.default_rng(seed // 10 + 1); s = 1 if g.uniform() < .5 else -1
        x, y = 209.5 + s * g.uniform(146, 158), g.uniform(196, 224)
        f.lay(f.circle(x, y, 3.4), (104, 66, 50), .30); f.lay(f.circle(x - s * 13, y + 9, 2.1), (104, 66, 50), .30)
    return f.png()


# ------------------------------------------------------------------ NOSES and old folds (same strokes in the mouth and its talk frames)
NOSE = {
    "dot": [([(202, 229), (209.5, 232), (217, 229)], [.5, 3.4, .5], 1)],
    "short": [([(214, 212), (220, 226), (213, 234)], [.4, 3.5, .5], 1), ([(199, 233), (205.5, 235), (211, 233.5)], [.4, 2.3, .4], .95)],
    "straight": [([(214, 194), (217, 212), (222, 228), (214, 235)], [.3, 1.9, 3.8, .5], 1), ([(199, 235), (206, 237.5), (212, 235.5)], [.4, 2.7, .4], 1)],
    "broad": [([(222, 208), (228, 222), (231, 231), (224, 236)], [.4, 2.0, 3.4, .6], 1), ([(196, 235), (209, 238.5), (221, 235.5)], [.5, 3.3, .5], 1), ([(192, 223), (188.5, 230), (194, 235)], [.4, 2.3, .4], .95)],
    "hook": [([(212, 188), (220, 200), (223, 217), (217, 236)], [.3, 2.8, 3.6, .5], 1), ([(199, 231), (206, 235.5), (214, 236.5)], [.4, 2.8, .5], 1)],
    "button": [([(200, 226.5), (203, 231), (209.5, 229), (216, 231), (219, 226.5)], [.5, 2.9, 1.5, 2.9, .5], 1)],
}
WING = [([(195, 224), (191.5, 230.5), (196, 235)], [.4, 2.3, .4], .9)]
WINGR = [([(224, 224), (227.5, 230.5), (223, 235)], [.4, 2.3, .4], .9)]
HOLLOW = ([(338, 220), (326, 240), (314, 258)], [.4, 2.6, .4], .7)
CHEEK = ([(330, 212), (322, 226), (308, 236)], [.3, 2, .3], .6)
FOLD = {   # smile folds: short, straight, falling away from the nose; they never arch round the mouth
    "dot": [([(245, 249), (252, 257), (257, 267)], [.4, 2.6, .4], .8), CHEEK],
    "short": [([(238, 240), (248, 250), (257, 263)], [.4, 3, .4], .88)],
    "straight": [([(239, 239), (249, 247), (261, 258)], [.4, 2.8, .4], .85), HOLLOW],
    "broad": [([(245, 240), (256, 250), (266, 264)], [.4, 3.2, .4], .9)],
    "hook": [([(241, 243), (253, 253), (263, 267)], [.4, 3, .4], .88), HOLLOW],
    "button": [([(243, 244), (254, 252), (262, 263)], [.4, 2.7, .4], .82), CHEEK],
}


def nose(f, kind, age):
    sx, sy, kw, dy = {"Y": (1, 1, 1, 0), "A": (1.2, 1.2, 1.14, 1), "O": (1.22, 1.18, 1.12, 3)}[age]
    cx, cy = 209.5, 230
    st = list(NOSE[kind])
    if age != "Y" and kind in ("dot", "short", "button"):
        st += WING if kind != "button" else WING + WINGR
    if age == "O" and kind in ("straight", "hook", "short"):
        st += WING
    if age == "A" and kind in ("dot", "button", "short"):                # a bridge appears
        st += [([(215, 196), (217, 208), (216.5, 218)], [.3, 1.6, .3], .6)]
    for p, w, a in st:
        line(f, [(cx + (x - cx) * sx, cy + (y - cy) * sy + dy) for x, y in p], [v * kw if v > 1 else v for v in w], a=a)
    if age == "O":
        for s in (0, 1):
            f.flip = bool(s)
            for p, w, a in FOLD[kind]:
                line(f, p, w, a=a, r=.38)
        f.flip = False


# ------------------------------------------------------------------ MOUTHS
MO = {   # c centre line, w widths, lo/up lip fullness (units), tk corner ticks, un underline y
    "smile": dict(c=[(183, 273), (195, 278), (210, 279.4), (226, 277), (239, 270.5)], w=[1.2, 3.8, 4.2, 4, 1.2], lo=6, up=2.6, tk="r"),
    "smirk": dict(c=[(183, 279), (197, 278.6), (211, 278.4), (226, 274), (239, 266.5)], w=[1, 3.5, 3.3, 3.6, 1.1], lo=7.4, up=4, tk="r"),
    "stubborn": dict(c=[(186, 279), (199, 276.5), (212, 277.5), (225, 276.5), (237, 280)], w=[2, 4.2, 3.6, 4.2, 1.8], lo=5, up=2.4, un=-1),
    "calm": dict(c=[(181, 279), (195, 277.4), (210, 278.8), (225, 277.4), (239, 279)], w=[1.2, 3.9, 3.4, 3.9, 1.2], lo=6.4, up=3.6),
    "shy": dict(c=[(192, 277), (201, 275.6), (210, 277.4), (219, 275.6), (228, 277)], w=[.9, 3.3, 2.6, 3.3, .9], lo=7.4, up=4.4),
    "pout": dict(c=[(190, 278.5), (200, 275.4), (210, 276.4), (220, 275.4), (230, 278.5)], w=[1.4, 3.6, 3, 3.6, 1.4], lo=9.5, up=4.4),
    "frown": dict(c=[(184, 282.5), (197, 278), (211, 276.4), (225, 277.8), (237, 283)], w=[1.6, 4, 3.8, 4, 1.4], lo=5, up=2.4),
    "soft": dict(c=[(188, 274), (199, 277.8), (210, 279), (221, 277.8), (232, 274)], w=[1, 3.5, 3.6, 3.5, 1], lo=6.8, up=3.4),
    "crooked": dict(c=[(184, 275), (197, 278.4), (211, 279.2), (225, 279.4), (238, 277)], w=[2, 4, 3.4, 3.8, 1], lo=6, up=3, tk="l"),
    "parted": dict(c=[(191, 276), (200, 274.6), (210, 275.8), (220, 274.6), (229, 276)], w=[.9, 2.9, 2.5, 2.9, .9], lo=7, up=3.8, gap=5.4),
    "grin": dict(c=[(175, 269), (191, 276), (210, 278), (229, 275.6), (245, 268)], w=[1.4, 3.6, 3.6, 3.6, 1.4], lo=5, up=2, tk="b", gap=7),
    "full": dict(c=[(186, 278), (199, 276.4), (210, 278.4), (221, 276.4), (234, 278)], w=[1, 3.4, 2.8, 3.4, 1], lo=10, up=6.4),
    "thin": dict(c=[(180, 277), (195, 278), (210, 277.4), (226, 278), (241, 276)], w=[1, 3.4, 3.8, 3.4, 1], lo=0, up=0),
}


def mouth(kind, nk, age, fem, seed):
    f = Face(seed); nose(f, nk, age)
    d = MO[kind]
    sx, dy, kw, kl = {"Y": (1, 0, 1, 1), "A": (1.2, 4, 1.12, 1.1), "O": (1.10, 5, .92, .52)}[age]
    c = [(209.5 + (x - 209.5) * sx, y + dy) for x, y in d["c"]]
    if age == "O":
        c = [(x, y + q) for (x, y), q in zip(c, (2.2, .4, 0, .4, 2.2))]
    w = [v * kw for v in d["w"]]
    lo, up = d["lo"] * kl, d["up"] * kl
    lip = (150, 58, 60) if fem else (128, 62, 56)
    aL, aU = ((.38, .48) if fem else (.13, .16))
    if age == "O":
        aL *= .75; aU *= .7
    off = (0, 0, 0, 0, 0)
    bot = c
    if "gap" in d:                                              # lips apart: dark, with the edge of the teeth
        g = d["gap"] * (1 if age != "O" else .8)
        bot = [c[0]] + [(x, y + g * q) for (x, y), q in zip(c[1:4], (.8, 1, .8))] + [c[4]]
        m = f.shape_mask(c, bot); f.lay(m, (58, 18, 22))
        f.lay(f.shape_mask([(x, y - 3) for x, y in c], [(x, y + g * .52) for x, y in c]), (228, 220, 206) if age != "O" else (212, 200, 178), 1, inside=m)
        if kind == "grin":
            for x in (195, 202.5, 210, 217.5, 225):
                f.stroke([(x, 274 + dy), (x, 282 + dy)], [.6, .9], LINE, a=.45, inside=m) if False else f.lay(f.stroke_mask([(x, 273 + dy), (x, 283 + dy)], [.7, .9]), LINE, .45, inside=m)
    if lo:
        b = [(x + a, y + lo * q) for (x, y), a, q in zip(bot, (5, 2, 0, -2, -5), (.14, .8, 1, .8, .14))]
        f.lay(f.shape_mask(bot, b), lip, aL)
        rim(f, b[1:4], [.6, 2, .6], .30 if fem else .2, off=(0, .8), grow=1.4)
    if up:
        f.lay(f.shape_mask([(x + a, y - up * q) for (x, y), a, q in zip(c, (5, 4, 0, -4, -5), (.1, 1, .62, 1, .1))], c), lip, aU)
    line(f, c, w)
    if "gap" in d:
        line(f, bot, [.8, 1.8, 2.4, 1.8, .8])
    x0, y0, x1, y1 = *c[0], *c[4]
    tk = d.get("tk", "")
    if tk in ("r", "b"):
        line(f, [(x1 - 1.5, y1 - 3.5), (x1 + 2.8, y1 - .2), (x1 + 2.3, y1 + 4)], [.4, 2.1, .4], a=.88)
    if tk in ("l", "b"):
        line(f, [(x0 + 1.5, y0 - 3.5), (x0 - 2.8, y0 - .2), (x0 - 2.3, y0 + 4)], [.4, 2.1, .4], a=.88)
    uy = c[2][1] + max(lo, 5.5) + (6 if "gap" not in d else 6 + d["gap"]); q = d.get("un", 1)
    line(f, [(201, uy), (210, uy + 1.6 * q), (219, uy)], [.3, 1.8 if age == "Y" else 2.4, .3], a=.6 if age == "Y" else .75)
    if age == "O" and fem:
        for x in (201, 209, 218):
            line(f, [(x, c[2][1] - 11), (x + .4, c[2][1] - 6.5)], [.4, 1.3], a=.5, r=.2)
    return f.png()


def talk(i, nk, age, fem):
    f = Face(177 + i); nose(f, nk, age)
    dy = {"Y": 0, "A": 4, "O": 5}[age]; sx = {"Y": 1, "A": 1.18, "O": 1.08}[age]
    X = lambda x: 209.5 + (x - 209.5) * sx
    x0, x1, t, b = {2: (196, 223, 270, 287), 3: (187, 232, 272.5, 286), 4: (182, 237, 271, 291)}[i]
    x0, x1 = X(x0), X(x1); t += dy; b += dy; cy = 276.5 + dy
    if i == 2:
        top, bot, wt, wb, wr = [(x0, cy), (209.5, t), (x1, cy)], [(x0, cy), (209.5, b), (x1, cy)], [1.2, 2.8, 1.2], [1.2, 2.3, 1.2], [1, 3, 1]
    else:
        top = [(x0, cy), (X(198), t + .6), (209.5, t + 1.4), (X(221), t + .6), (x1, cy)]
        bot = [(x0, cy), (X(197), b - 1.6), (209.5, b), (X(222), b - 1.6), (x1, cy)]
        wt, wb, wr = [.9, 2.8, 2.5, 2.8, .9], [.8, 1.9, 2.3, 1.9, .8], [1, 3, 3, 3, 1]
    m = f.shape_mask(top, bot)
    rim(f, bot, wr, .3); f.lay(m, (58, 18, 22))
    if i > 2:
        f.lay(f.shape_mask([(x0 + 5, t - 4), (x1 - 5, t - 4)], [(x0 + 5, cy + .4), (209, cy + 1.6), (x1 - 5, cy + .4)]), (226, 218, 204) if age != "O" else (210, 198, 176), 1, inside=m)
    f.lay(f.circle(209.5, b + 6, 9.5), (140, 58, 58), .9, inside=m)
    f.stroke(top, wt, LINE); f.stroke(bot, wb, LINE)
    return f.png()


# ------------------------------------------------------------------ PAIRS and FAMILIES
MM = {1: ("smile", "short"), 2: ("stubborn", "straight"), 3: ("calm", "broad"), 4: ("smirk", "short"), 5: ("frown", "hook"),
      6: ("soft", "button"), 7: ("crooked", "straight"), 8: ("parted", "dot"), 9: ("grin", "broad"), 10: ("thin", "hook")}
MF = {1: ("shy", "dot"), 2: ("smirk", "short"), 3: ("full", "broad"), 4: ("pout", "button"), 5: ("soft", "straight"),
      6: ("stubborn", "short"), 7: ("smile", "button"), 8: ("parted", "dot"), 9: ("calm", "hook"), 10: ("crooked", "straight")}

# family: (eye, mouth, brow, sheet hair colour, sheet iris colour)
K1, K2, BR, DB, AU, BL, RD, GB, WH = (38, 34, 40), (52, 42, 40), (84, 56, 40), (62, 42, 32), (124, 70, 42), (176, 136, 84), (124, 46, 34), (104, 98, 92), (178, 172, 168)
b1, b2, g1, g2, gr, am, vi, dk = (120, 82, 46), (84, 58, 42), (84, 118, 96), (108, 116, 70), (92, 112, 140), (156, 108, 46), (112, 92, 132), (64, 52, 48)
FM = {
    1: (1, 1, B([(238, 119), (264, 109), (300, 103), (341, 114)], [9, 12, 10, 2], 22, 1.1, sp2=[(238, 116), (264, 106), (300, 101), (341, 113)]), DB, b1),   # bright
    2: (2, 2, B([(236, 128), (264, 121), (304, 113), (348, 113)], [8, 11, 9.6, 2], 16, .5), K1, gr),                       # cold
    3: (3, 8, B([(246, 112), (270, 105), (298, 104), (326, 113)], [7, 9, 7.6, 2], 15, .8, fr=12), AU, g1),                 # curious
    4: (4, 6, B([(242, 103), (268, 103), (304, 108), (342, 124)], [8, 10, 8, 2], 16, .8), BR, b2),                         # kind
    5: (5, 4, B([(238, 117), (268, 103), (308, 92), (346, 102)], [7, 10, 9, 1.6], 17, .8, sp2=[(236, 127), (266, 118), (306, 106), (344, 108)], mole=[(330, 214, 2.3)]), K1, am),  # sly
    6: (6, 7, B([(238, 118), (268, 112), (306, 111), (346, 118)], [9, 11, 10, 2.4], 22, 1.3), GB, dk),                     # sleepy
    7: (7, 3, B([(232, 124), (262, 111), (306, 102), (352, 116)], [11, 14, 12, 2.2], 26, 1), K2, b2),                      # steady
    8: (8, 5, B([(230, 132), (260, 123), (306, 115), (350, 122)], [12, 15, 12.5, 2.6], 28, 1), DB, gr),                    # stern
    9: (9, 9, B([(243, 119), (266, 113), (294, 110), (320, 113)], [11, 12.5, 12, 6], 20, .9), K1, dk),                     # cheerful
    10: (10, 10, B([(240, 112), (268, 100), (312, 88), (346, 102)], [6, 8.5, 8, 1.5], 14, .6), WH, vi),                    # sharp
    11: (1, 2, B([(238, 118), (266, 108), (302, 103), (340, 112)], [13, 13, 10, 2], 28, 1.8), RD, g2),                     # stubborn
    12: (2, 6, B([(242, 121), (270, 116), (306, 113), (342, 117)], [5.5, 7, 6.6, 1.6], 13, .5, mole=[(132, 262, 2.4)]), K2, b1),  # quiet
    13: (3, 9, B([(246, 102), (270, 94), (300, 94), (330, 107)], [8, 10, 9, 2], 18, 1, fr=15), BL, gr),                    # mischief
    14: (4, 5, B([(236, 109), (266, 104), (308, 111), (352, 130)], [9, 12, 10, 1.8], 20, .9), K1, dk),                     # melancholy
    15: (5, 10, B([(236, 130), (266, 118), (308, 103), (346, 98)], [6, 9, 8, 1.5], 14, .5), GB, g1),                       # calculating
    16: (6, 3, B([(240, 122), (268, 114), (306, 108), (346, 114)], [6, 10, 14, 4], 22, 1.1), BR, am),                      # unbothered
    17: (7, 4, B([(226, 126), (256, 116), (298, 104), (340, 110)], [8, 12, 10, 1.6], 19, .8, mole=[(148, 234, 2.4)]), BL, b1),  # proud
    18: (8, 1, B([(252, 118), (278, 108), (310, 104), (350, 114)], [10, 13, 11, 2], 22, 1.1, fr=10), AU, b1),              # hearty
    19: (9, 8, B([(246, 118), (272, 111), (302, 111), (332, 119)], [5, 6.6, 6, 1.6], 12, .5), K2, gr),                     # shy
    20: (10, 7, B([(232, 126), (263, 114), (306, 99), (348, 104)], [12, 14, 11, 2], 26, 1.5), K1, am),                    # hot-headed
}
FF = {
    1: (2, 2, B([(238, 113), (266, 99), (304, 91), (346, 103)], [6.5, 9, 7.6, 1.6], 15, .7, sp2=[(236, 123), (264, 115), (304, 106), (346, 110)], mole=[(268, 258, 2.6)]), RD, am),  # sly
    2: (1, 1, B([(245, 104), (267, 99.5), (296, 101), (326, 112)], [6, 7.4, 6.2, 1.6], 13, .5, fr=15), BR, g1),            # shy
    3: (3, 3, B([(236, 118), (268, 104), (310, 97), (352, 114)], [6, 9, 7.6, 1.4], 16, .5), K1, b2),                       # poised
    4: (4, 5, B([(242, 101), (268, 101), (304, 108), (340, 123)], [6, 7.6, 6.4, 1.4], 13, .5), BL, gr),                    # tender
    5: (5, 9, B([(238, 122), (268, 118), (308, 115), (346, 118)], [6, 8, 7, 1.6], 14, .4), K1, dk),                        # composed
    6: (6, 4, B([(240, 120), (268, 111), (304, 110), (340, 120)], [7, 9, 8, 1.8], 16, .9), DB, b1),                        # bored
    7: (7, 6, B([(234, 131), (264, 120), (306, 104), (346, 102)], [7, 10, 8, 1.4], 16, .6, mole=[(322, 214, 2.3)]), GB, gr),  # determined
    8: (8, 8, B([(248, 100), (272, 91), (304, 91), (336, 104)], [5, 6.4, 5.6, 1.3], 12, .4), WH, vi),                      # dreamy
    9: (9, 7, B([(242, 112), (268, 101), (304, 97), (342, 108)], [7, 9.6, 8, 1.6], 16, .8, fr=12), AU, g2),                # sunny
    10: (10, 10, B([(236, 122), (264, 112), (304, 107), (346, 116)], [10, 13, 11, 2.2], 24, 1.2), K2, b2),                 # down-to-earth
    11: (1, 7, B([(246, 112), (268, 105), (296, 104), (322, 111)], [9, 11, 9.6, 3], 18, .9), K1, am),                      # lively
    12: (2, 9, B([(240, 110), (270, 94), (312, 88), (350, 104)], [4.6, 6.4, 5.6, 1.2], 12, .3, mole=[(134, 262, 2.4)]), K2, g1),  # haughty
    13: (3, 6, B([(234, 126), (264, 118), (306, 110), (350, 113)], [9, 12, 10, 1.8], 20, .6), DB, gr),                     # strong-willed
    14: (4, 1, B([(246, 98), (268, 98), (298, 103), (328, 114)], [7, 8.6, 7, 1.6], 14, .7), GB, b1),                       # timid
    15: (5, 3, B([(244, 121), (270, 117), (302, 115), (334, 119)], [5, 6.6, 6, 1.6], 12, .4), K1, vi),                     # still
    16: (6, 2, B([(238, 114), (268, 100), (306, 94), (346, 106)], [6, 8.4, 7, 1.5], 15, .6, sp2=[(236, 124), (266, 118), (306, 112), (346, 119)], mole=[(226, 263, 2.2)]), BR, am),  # teasing
    17: (7, 5, B([(236, 124), (266, 112), (308, 98), (348, 100)], [5, 8, 9, 1.6], 15, .5), RD, g1),                        # keen
    18: (8, 4, B([(240, 112), (268, 102), (302, 100), (338, 111)], [9, 11.5, 10, 2], 22, 1.4, fr=14), AU, b1),             # sulky
    19: (9, 10, B([(238, 110), (268, 105), (308, 110), (350, 127)], [6, 9, 8, 1.4], 15, .6), K2, dk),                      # wry
    20: (10, 8, B([(252, 108), (278, 97), (310, 95), (344, 107)], [7, 9, 8, 1.6], 16, .7, mole=[(140, 232, 2.2), (152, 243, 1.9)]), BL, gr),  # curious
}
AGES = "YAO"


def leak(e, png):
    """Share of the iris circle that would show outside the open eye (iris or special eye peeking past a lid)."""
    f = Face(1); ball = np.asarray(f.shape_mask(e["up"], e["low"]).resize((OUT, OUT))) > 100
    c = np.asarray(f.circle(IRIS[0], IRIS[1], 24.7).resize((OUT, OUT))) > 128
    a = np.asarray(png)[..., 3]
    return float((c & ~ball & (a < 150)).sum() / c.sum())

