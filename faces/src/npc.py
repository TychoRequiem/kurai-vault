"""NPC faces: one flat image (eyes, iris, nose, mouth, age, scars; not tinted) + a brow image tinted by hair colour.
No blink, talk or eye jutsu on NPCs, so the iris may change size and the lids may really cover it."""
from young import *


def neye(f, e, flip, ic):
    f.flip = flip
    underlight(f, e.get("under", 1))
    up, lo = e["up"], e["low"]
    ball = f.shape_mask(up, lo)
    if "socket" in e:                                             # deep-set or sleepless
        pts, w, a = e["socket"]
        f.wash(f.stroke_mask(pts, w, .1), (44, 22, 32), a, 3)
    f.lay(ball, e.get("white", (234, 227, 214)))
    x, y, r = e["iris"]
    f.lay(f.circle(x, y, r), ic, 1, inside=ball)
    g = np.asarray(f.circle(x, y, r), np.float32) * np.clip((y + 4 - np.arange(N) / K) / r, 0, 1)[:, None]
    f.lay(Image.fromarray(g.astype(np.uint8)), (22, 14, 18), .62, inside=ball)
    pool = f.stroke_mask([(x - r * .5, y + r * .5), (x, y + r * .72), (x + r * .5, y + r * .5)], [1, r * .24, 1], 0).filter(ImageFilter.GaussianBlur(1.3 * K))
    f.lay(pool, (255, 240, 216), .34, inside=ball)
    ring = np.asarray(f.circle(x, y, r), np.float32) - np.asarray(f.circle(x, y, r - 2.8), np.float32)
    f.lay(Image.fromarray(ring.clip(0, 255).astype(np.uint8)), INK, 1, inside=ball)
    f.lay(f.circle(x, y + .5, e.get("pupil", r * .34)), INK, 1, inside=ball)
    sh = f.stroke_mask([(a, b + 1) for a, b in up], [8, 13, 14, 13, 8], 0).filter(ImageFilter.GaussianBlur(2.4 * K))
    f.lay(sh, (52, 38, 50), .52, inside=ball)
    if e.get("glint", 4):
        gx = x + (r * .27 if flip else -r * .27)
        f.lay(f.circle(gx, y - r * .28, e.get("glint", 4)), (255, 253, 248), .95, inside=ball)
    f.stroke(lo, e.get("lw", [.4, 1.3, 2.1, 2.3, 1.4]), LINE, a=.92, rough=.18)
    top = [(x0, y0 - t) for (x0, y0), t in zip(up, e["t"])]
    f.lay(f.shape_mask(top, up), LINE)
    f.stroke(up, [1.6, 2.4, 2.4, 2.4, 1.6], LINE, rough=.18); f.stroke(top, [1.2, 1.8, 1.8, 1.8, 1.2], LINE, rough=.22)
    if "tail" in e:
        f.stroke(e["tail"], [4.2, 3.4, .5], LINE)
    for l in e.get("lash", []):
        f.stroke(l, [3.6, 2.4, .4], LINE)
    for p, w, a in e.get("lines", []):                            # folds, bags, crow's feet: per eye
        line(f, p, w, a=a, r=.36)
    f.flip = False


def nboth(f, items):
    for s in (0, 1):
        f.flip = bool(s)
        for p, w, a in items:
            line(f, p, w, a=a, r=.38)
    f.flip = False


# ------------------------------------------------------------------ the samples
def kid_f1(f):
    e = dict(up=[(241, 163), (255, 142), (283, 131.5), (310, 137.5), (330, 160)], t=[1, 4, 6.2, 6.6, 2.6],
             low=[(241, 163), (254, 184), (283, 194), (312, 187), (330, 160)], iris=(283, 163, 26.5), glint=6, pupil=9.5,
             tail=[(320, 145), (332, 153), (342, 153)], lash=[[(313, 134), (326, 135), (336, 130)]],
             lines=[([(262, 121), (286, 114.5), (312, 119)], [.3, 1.6, .3], .7)])
    for s in (0, 1):
        neye(f, e, bool(s), (108, 72, 42))
    line(f, [(203, 224), (209.5, 226.5), (216, 224)], [.5, 3.2, .5])
    # gap-toothed grin
    top = [(180, 262), (194, 265.5), (209.5, 266.5), (225, 265.5), (239, 261)]
    bot = [(180, 262), (192, 279), (209.5, 286), (227, 278.5), (239, 261)]
    m = f.shape_mask(top, bot)
    rim(f, bot, [1, 3, 3.4, 3, 1], .42)
    f.lay(m, (62, 20, 24))
    f.lay(f.shape_mask([(180, 255), (239, 255)], [(183, 268), (209.5, 274.6), (237, 268)]), (236, 230, 216), 1, inside=m)
    f.lay(f.shape_mask([(213, 262), (222, 262)], [(213.6, 280), (221.4, 280)]), (62, 20, 24), 1, inside=m)     # missing tooth
    f.stroke([(204, 267), (204, 273.6)], [.8, 1.2], LINE, a=.7)
    f.lay(f.circle(209.5, 291, 10), (150, 66, 64), .95, inside=m)
    f.stroke(top, [1.2, 3, 2.8, 3, 1.2], LINE); f.stroke(bot, [1, 2.4, 2.8, 2.4, 1], LINE)
    nboth(f, [([(240, 255), (245, 260), (244, 266)], [.4, 2.2, .4], .85)])


def boss_m1(f):
    e = dict(up=[(233, 170), (252, 158), (280, 151), (314, 146), (347, 145)], t=[1.4, 5, 7.4, 6.4, 2],
             low=[(233, 170), (255, 178), (283, 180), (318, 170), (347, 145)], iris=(284, 162, 15.5), pupil=5, glint=2.6,
             white=(222, 210, 190), tail=[(335, 144), (347, 144), (356, 140)], lw=[.8, 2.2, 3, 2.6, 1.2],
             socket=([(240, 178), (266, 193), (300, 192), (340, 166)], [8, 21, 20, 6], .60),
             lines=[([(240, 184), (262, 197), (292, 200), (318, 191)], [.5, 3.0, 2.6, .4], .95),
                    ([(247, 146), (276, 137), (314, 133), (343, 134)], [.4, 2.4, 2.2, .4], .9)])
    for s in (0, 1):
        neye(f, e, bool(s), (150, 128, 66))
    # nose broken twice
    line(f, [(216, 176), (224, 196), (215, 210), (229, 228), (222, 240)], [.5, 3.2, 3, 4.6, .8], rough=.2)
    line(f, [(194, 240), (206, 245), (217, 241.5)], [.5, 3.8, .6]); line(f, [(187, 226), (183, 235), (190, 240.5)], [.4, 2.8, .5])
    line(f, [(202, 120), (205, 132), (201, 146)], [.5, 3.2, .5]); line(f, [(218, 124), (215, 134), (219, 144)], [.5, 2.6, .5])
    # mouth: hard line, one corner torn up the cheek and badly sewn
    line(f, [(168, 287), (188, 282), (210, 283.5), (232, 281), (248, 277)], [2, 5, 4.4, 5, 3], rough=.2)
    sc = [(246, 278), (264, 270), (284, 254), (300, 234)]
    f.wash(f.stroke_mask(sc, [4, 11, 10, 3], .2), (124, 44, 44), .42, 1.8)
    line(f, sc, [3, 4.4, 3.6, .5], rough=.3)
    c = spline(sc)
    for i, k in enumerate((14, 44, 76, 106, 136)):
        t = c[min(k + 5, 159)] - c[k - 5]; t = t / np.hypot(*t); nn = np.array([-t[1], t[0]])
        f.stroke([tuple(c[k] - nn * (8 - i * .6)), tuple(c[k] + nn * (8.5 - i * .6) + t * 1.5)], [1.4, 2.4, 1.3], INK, rough=.2)
    line(f, [(192, 299), (210, 302), (228, 298)], [.4, 2.8, .4], a=.85)
    nboth(f, [([(352, 216), (336, 240), (322, 266)], [.4, 3.2, .4], .85), ([(364, 222), (350, 246), (338, 266)], [.3, 2.2, .3], .7)])
    # unshaven, sparse
    for _ in range(230):
        x = f.rng.normal(209.5, 52); u = abs(x - 209.5) / 150
        yy = 312 - 60 * u ** 1.5 + abs(f.rng.normal(0, 19))
        if yy < 372:
            f.stroke([(x, yy), (x + f.rng.normal(0, 1), yy + 5)], [.7, 1.4, .4], LINE, a=.55)


def shop_f1(f):
    e = dict(up=[(238, 170), (256, 157), (283, 150.5), (310, 154), (333, 171)], t=[1.4, 4.4, 5.6, 5.4, 2.4],
             low=[(238, 170), (258, 172.5), (284, 172), (311, 171.5), (333, 171)], iris=(284, 162, 21), pupil=8, glint=3.6,
             tail=[(323, 162), (334, 170), (343, 176)], lw=[.6, 1.9, 2.4, 2.2, .8],
             lines=[([(247, 182), (268, 188), (292, 188), (314, 182)], [.4, 2.4, 2.2, .4], .85),
                    ([(246, 147), (272, 137), (304, 138), (334, 156)], [.4, 2.2, 2.2, .4], .85),
                    ([(347, 166), (360, 160), (370, 159)], [1.8, 1.7, .3], .9), ([(348, 173), (361, 173), (372, 176)], [1.8, 1.8, .3], .9),
                    ([(344, 180), (356, 185), (364, 192)], [1.6, 1.6, .3], .85)])
    for s in (0, 1):
        neye(f, e, bool(s), (92, 74, 58))
    line(f, [(196, 232), (201, 238), (209.5, 240), (218, 238), (223, 232)], [.6, 3, 2.4, 3, .6])
    line(f, [(189, 226), (186, 233), (191, 238)], [.4, 2.4, .4]); line(f, [(230, 226), (233, 233), (228, 238)], [.4, 2.4, .4])
    lip = (150, 64, 62)
    c = [(172, 270), (190, 278.5), (209.5, 280.5), (229, 278), (247, 269)]
    f.lay(f.shape_mask(c, [(180, 275), (195, 286.5), (209.5, 289), (224, 286), (239, 274)]), lip, .42)
    line(f, c, [1.2, 3.8, 3.6, 3.8, 1.2])
    line(f, [(198, 295), (210, 297), (222, 294.5)], [.4, 2, .4], a=.75)
    nboth(f, [([(237, 236), (252, 246), (264, 261)], [.5, 2.8, .4], .85),          # smile fold stops short of the mouth
              ([(330, 212), (322, 228), (307, 238)], [.3, 2, .3], .6)])
    line(f, [(249, 264), (254, 268), (254, 274)], [.4, 2, .4], a=.8); line(f, [(170, 264), (165, 268), (165, 274)], [.4, 2, .4], a=.8)
    line(f, [(160, 92), (185, 87), (211, 90), (236, 86), (260, 91)], [.4, 2.2, 1.6, 2.2, .4], a=.7, r=.3)
    line(f, [(176, 78), (209, 75), (244, 78)], [.3, 1.8, .3], a=.55, r=.26)


NPC = {   # painter, brow spine(s), widths, brow options, hair colour for the sheet
    "Kid_F1": (kid_f1, [[(247, 101), (268, 95), (296, 97), (322, 108)]], [5.5, 7, 6, 1.6], dict(wild=.5, hairs=12), (112, 70, 42)),
    "Boss_M1": (boss_m1, [[(230, 141), (258, 128), (302, 115), (352, 115)], [(231, 139), (262, 125), (304, 113), (350, 112)]], [11, 14, 12, 2], dict(wild=1.6, hairs=28), (52, 46, 48)),
    "Shopkeeper_F1": (shop_f1, [[(243, 124), (268, 113), (302, 112), (338, 128)]], [5.5, 7.5, 6.5, 1.6], dict(wild=.8, hairs=16), (176, 170, 164)),
}


def npc(n):
    fn, spine, w, o, _ = NPC[n]
    f = Face(sum(map(ord, n))); fn(f)
    b = Face(sum(map(ord, n)) + 9)
    for s in (0, 1):
        b.flip = bool(s)
        ybrow(b, spine[s if len(spine) > 1 else 0], w, **o)
    b.flip = False
    if n == "Boss_M1":     # brow split by an old cut (gap only: the skin shows)
        b.erase(b.stroke_mask([(318, 98), (311, 114), (309, 130)], [5, 6, 4], .2))
    return {f"{n}_Face": f.png(), f"{n}_Brows": b.png()}
