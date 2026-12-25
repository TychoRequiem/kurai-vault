"""Facial marks, one per key of ServerStorage.Assets.Faces.Patterns (15 does not exist in the game).
(description, keep colour). Paint is drawn light and tinted by FacialMarkingColor; keep-colour marks want a white tint,
but are drawn dark enough to survive any tint."""
from ink import *

P1, P2 = (206, 200, 192), (150, 144, 138)          # weathered paint: tops out below white so no tint turns neon
SCAR, CLOTH = (58, 26, 28), (206, 194, 170)

PATTERNS = {
    1: ("dry brush band across the eyes", False), 2: ("one slash from brow to jaw", False), 3: ("three falling dots under each eye", False),
    4: ("bar from lip to chin", False), 5: ("lower face dipped in paint", False), 6: ("half the face in soot", False),
    7: ("four fingers dragged down one cheek", False), 8: ("broken brush ring on one cheek", False), 9: ("narrow band over the nose", False),
    10: ("long tear wedges", False), 11: ("beast scars, left", True), 12: ("forked blade scar, right", True),
    13: ("cloth strip over the nose", True), 14: ("torn cloth over the cheekbone", True), 16: ("stubble", True),
    17: ("short beard", True), 18: ("weathered freckles and nicks", True), 19: ("three reeds, left cheek", False),
    20: ("two falling strokes, right cheek", False), 21: ("splash over one eye", False), 22: ("stitched cut under the eye", True),
    23: ("stitched brow", True), 24: ("dashes down the temple", False),
}


def scar(f, pts, w, ticks=0):
    f.wash(f.stroke_mask(pts, [x * 2.6 for x in w], .1), (120, 44, 44), .38, 1.6)
    f.stroke(pts, w, SCAR, rough=.28)
    f.stroke([(x + 1.2, y + 1.5) for x, y in pts], [x * .28 for x in w], (196, 140, 126), a=.75)
    c = spline(pts)
    for i in range(ticks):
        k = int((i + .7) / (ticks + .4) * 159)
        t = c[min(k + 5, 159)] - c[max(k - 5, 0)]; t = t / np.hypot(*t)
        n = np.array([-t[1], t[0]]); j = f.rng.normal(0, .8, 2)
        f.stroke([tuple(c[k] - n * 7 + j), tuple(c[k] + n * 7 - j)], [1.2, 2.2, 1.2], INK)


def cloth(f, pts, w, seed=0):
    m = f.stroke_mask(pts, w, .05, caps=False)
    f.wash(m, (40, 24, 28), .40, 2.2)
    f.lay(m, CLOTH)
    c = spline(pts)
    t = np.gradient(c, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None]
    n = np.c_[-t[:, 1], t[:, 0]]
    for u, a in ((-.28, .5), (.05, .4), (.30, .5)):                       # weave lines
        f.stroke([tuple(q) for q in (c + n * (u * max(w)))[8:152:24]], [.6, 1.1, .5], (112, 96, 80), a=a, inside=m)
    for k in range(14, 150, 17):
        x, y = c[k] + n[k] * f.rng.uniform(-6, 6)
        f.stroke([(x - 2, y - 5), (x + 1, y + 5)], [.4, 1.0, .4], (112, 96, 80), a=.45, inside=m)
    f.lay(f.stroke_mask([tuple(q) for q in (c + n * (.42 * max(w)))[2:158:22]], [3, 4, 3], .2), (110, 92, 78), .45, inside=m)
    for s in (-.5, .5):
        f.stroke([tuple(q) for q in (c + n * (s * np.interp(np.linspace(0, 1, 160), np.linspace(0, 1, len(w)), w))[:, None])[2:158:12]], [1.8, 2.3, 1.8], INK, rough=.25)
    for k in (1, 158):
        h = np.interp(k / 159, np.linspace(0, 1, len(w)), w) / 2
        f.stroke([tuple(c[k] - n[k] * h), tuple(c[k] + t[k] * 1.5), tuple(c[k] + n[k] * h)], [1.8, 2.2, 1.8], INK, rough=.25)


def holes(f):
    for x in (282, 137):
        f.erase(f.circle(x, 159.5, 25))


def pattern(k):
    f = Face(300 + k)
    if k == 1:
        f.dry([(38, 160), (120, 154), (210, 161), (300, 153), (384, 159)], [50, 60, 54, 60, 44], P1, .95, load=.92, bristle=2.4)
        f.dry([(52, 176), (150, 184), (260, 180), (352, 178)], [10, 16, 14, 8], P2, .8, load=.8)
    elif k == 2:
        f.dry([(338, 58), (286, 128), (212, 214), (126, 308), (92, 346)], [16, 30, 33, 25, 10], P1, .95, load=.6, bristle=2.0, spread=.25)
        f.stroke([(336, 60), (296, 114), (250, 170)], [3, 13, .8], P1, a=.8, rough=.3)
        f.dry([(356, 78), (306, 144), (244, 218)], [5, 9, 5], P2, .85, load=.6)
    elif k == 3:
        for s in (0, 1):
            f.flip = bool(s)
            for x, y, r in ((284, 206, 7.2), (303, 224, 5.8), (316, 244, 4.4)):
                f.stroke([(x - 1, y - r * .5), (x + 1, y + r * .6)], [r * 1.7, r * 1.9, r * 1.2], P1, rough=.2)
                f.stroke([(x + 1, y + r), (x + 1.5, y + r * 1.9)], [r * .7, .4], P1, a=.8)
    elif k == 4:
        f.dry([(209, 306), (211, 330), (208, 372)], [22, 25, 17], P1, .97, load=.84, bristle=2.0)
        f.stroke([(188, 309), (189, 332), (187, 345)], [2, 4, .5], P1); f.stroke([(231, 309), (230, 330), (232, 341)], [2, 4, .5], P1)
    elif k == 5:                                     # horizontal sweeps of a wide brush, thinner towards the jaw
        for i, (y, a, l) in enumerate(((266, .96, .95), (292, .92, .9), (318, .85, .84), (343, .72, .74), (366, .5, .6))):
            q = [(-6, y + 4), (90, y - 3), (209, y + 2), (320, y - 4), (426, y + 3)]
            f.dry(q if i % 2 else q[::-1], [26, 33, 34, 33, 26], P1 if i != 2 else P2, a, load=l, bristle=2.4)
        f.erase(f.stroke_mask([(170, 288), (209, 291), (249, 288)], [2, 14, 2], .2), .85)
    elif k == 6:                                     # soot rubbed over one half: smudge, not strokes
        edge = [(236, 30), (222, 84), (229, 140), (215, 200), (225, 262), (212, 322), (228, 392)]
        m = f.shape_mask(edge, [(424, 30), (424, 210), (424, 392)])
        fall = np.clip(1.15 - np.abs(np.arange(N)[:, None] / K - 205) / 185, 0, 1) ** .6
        g = ndi.gaussian_filter(f.rng.normal(0, 1, (256, 256)), (9, 16)); g = g / g.std()
        g2 = ndi.gaussian_filter(f.rng.normal(0, 1, (512, 512)), (1.2, 5)); g2 = g2 / g2.std()
        tex = np.asarray(Image.fromarray((np.clip(.80 + .13 * g, 0, 1) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), np.float32) / 255
        tex *= np.clip(np.asarray(Image.fromarray((np.clip(.9 + .16 * g2, 0, 1) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), np.float32) / 255, 0, 1)
        soft = np.asarray(m.filter(ImageFilter.GaussianBlur(2.2 * K)), np.float32)
        f.lay(Image.fromarray((soft * tex * fall).clip(0, 255).astype(np.uint8)), P2, .95)
    elif k == 7:
        for x, y0, y1, w in ((268, 214, 300, 12), (290, 204, 326, 14), (313, 206, 322, 13), (334, 216, 296, 11)):
            f.stroke([(x, y0), (x + 1, y0 + 9)], [w, w * 1.05, w * .9], P1, rough=.12)
            f.dry([(x, y0 + 4), (x - 3, (y0 + y1) / 2), (x - 9, y1)], [w, w * .92, w * .6], P1, .95, load=.62, bristle=1.7)
    elif k == 8:
        a = np.linspace(-.5, 5.35, 12)
        p = [(306 + 27 * np.cos(t), 238 + 27 * np.sin(t)) for t in a]
        f.dry(p, [12, 10, 8, 6, 3], P1, .97, load=.9, bristle=1.5)
        f.stroke(p[:7], [9, 8, 5, 1], P1, a=.9)
    elif k == 9:                                     # narrow band over the bridge of the nose, cheek to cheek
        f.dry([(92, 217), (150, 206), (209, 203), (270, 205), (330, 215)], [9, 15, 17, 14, 7], P1, .97, load=.86, bristle=1.8)
        f.stroke([(118, 210), (209, 203), (286, 207)], [1, 11, 1], P1, a=.9, rough=.25)
        f.dry([(128, 226), (209, 221), (282, 224)], [3, 5, 3], P2, .9, load=.75)
    elif k == 10:
        for s in (0, 1):
            f.flip = bool(s)
            f.stroke([(286, 190), (289, 236), (283, 290), (281, 326)], [15, 11, 6, .5], P1, a=.95, rough=.14)
            f.stroke([(306, 193), (307, 216), (304, 240)], [5, 3.6, .5], P1, a=.9)
    elif k == 11:
        scar(f, [(352, 196), (318, 224), (284, 268)], [.8, 5.2, 4.4, .6])
        scar(f, [(365, 214), (334, 243), (306, 284)], [.8, 6, 5, .6])
        scar(f, [(372, 238), (350, 262), (330, 292)], [.6, 4, .6])
    elif k == 12:                                    # old blade scar from the cheekbone to the jaw, forked at the end
        f.flip = True
        scar(f, [(342, 194), (326, 226), (318, 254), (296, 288), (290, 318)], [.8, 5.4, 6.4, 5.2, .7])
        scar(f, [(317, 256), (322, 276), (334, 292)], [2.4, 3.6, .5])
    elif k == 13:
        cloth(f, [(140, 211), (176, 207), (210, 209), (244, 206), (281, 212)], [21, 23, 24, 23, 21])
    elif k == 14:                                    # torn strip laid over the cheekbone, loose end hanging
        cloth(f, [(258, 232), (290, 232), (326, 222), (372, 200)], [25, 28, 28, 25])
        cloth(f, [(262, 246), (268, 262), (264, 281)], [11, 12, 8])
    elif k == 16:
        m, d = f.mask()
        for _ in range(2600):
            x = f.rng.normal(209.5, 72); u = (x - 209.5) / 150
            if abs(u) > 1.15: continue
            y0 = 316 - 74 * abs(u) ** 1.5
            y = y0 + abs(f.rng.normal(0, 24)) - 6 + f.rng.normal(0, 5)
            if y > 384 or (abs(x - 209.5) < 50 and 274 < y < 307): continue
            q = np.array([x, y]); l = f.rng.uniform(3, 6)
            e = q + np.array([u * 2.2 + f.rng.normal(0, .5), l])
            d.line([tuple(q * K), tuple(e * K)], fill=int(f.rng.uniform(110, 230)), width=int(1.3 * K))
        for _ in range(170):
            x = f.rng.normal(209.5, 21); y = f.rng.uniform(260, 276)
            d.line([(x * K, y * K), ((x + (x - 209) * .05) * K, (y + 5) * K)], fill=int(f.rng.uniform(110, 220)), width=int(1.3 * K))
        f.lay(m, INK, .85)
        f.wash(f.stroke_mask([(84, 296), (124, 338), (209, 356), (295, 338), (335, 296)], [12, 44, 58, 44, 12], 0), (30, 22, 26), .26, 9)
    elif k == 17:
        g = (70, 60, 60)
        body = f.shape_mask([(166, 300), (188, 312), (209, 310), (231, 312), (253, 300)], [(166, 300), (182, 342), (209, 366), (237, 342), (253, 300)])
        f.lay(body, INK, .96)
        for s in (0, 1):
            f.flip = bool(s)
            f.stroke([(212, 266), (230, 269), (249, 279), (257, 296), (250, 318)], [4, 9, 9, 8, 8], INK, rough=.35)
            for i in range(12):
                t = i / 11
                f.stroke([(212 + 36 * t, 263 + 7 * t), (220 + 36 * t, 269 + 9 * t), (229 + 32 * t, 277 + 20 * t)], [.8, 3.4, .4], INK if i % 3 else g)
            for i in range(30):
                x = 210 + 44 * f.rng.uniform(0, 1); u = (x - 210) / 44
                y = f.rng.uniform(306, 344 - 26 * u); L = f.rng.uniform(16, 34)
                f.stroke([(x, y), (x + 1.5 * u, y + L * .5), (x - 5 * u + f.rng.normal(0, 1.5), y + L)], [1.2, 4.0, .4], INK if i % 4 else g, rough=.2)
    elif k == 18:
        for s in (0, 1):
            f.flip = bool(s)
            f.spots(232, 200, 330, 234, 20, .9, 2.3, (92, 48, 38), .8)
        f.flip = False
        f.spots(196, 196, 224, 222, 8, .9, 2.0, (92, 48, 38), .8)
        scar(f, [(309, 256), (322, 250), (338, 247)], [.5, 3, .5]); scar(f, [(118, 252), (124, 264), (126, 277)], [.5, 2.8, .5])
        scar(f, [(228, 322), (237, 327), (247, 329)], [.5, 2.8, .5])
    elif k == 19:
        for x1, y1, xm in ((276, 206, 292), (306, 196, 306), (340, 208, 324)):
            f.stroke([(306, 286), (xm, 248), (x1, y1)], [2.4, 9, .5], P1, rough=.16)
        f.stroke([(290, 293), (308, 290), (324, 293)], [.5, 4, .5], P1)
    elif k == 20:                                    # two falling strokes, the second cut short
        f.flip = True
        f.dry([(346, 198), (322, 236), (276, 290)], [13, 18, 8], P1, .97, load=.75, bristle=1.7)
        f.stroke([(345, 200), (324, 232), (298, 264)], [6, 12, 1], P1, a=.9, rough=.25)
        f.dry([(362, 226), (346, 256), (322, 286)], [9, 13, 7], P1, .97, load=.7, bristle=1.7)
        f.stroke([(361, 228), (349, 250), (336, 266)], [4, 8, 1], P1, a=.9, rough=.25)
    elif k == 21:
        c = np.array([292, 146]); pts = []
        for i in range(17):
            a = i / 16 * 2 * np.pi; r = (74 if i % 2 else 52) * f.rng.uniform(.82, 1.15)
            pts.append(tuple(c + np.array([np.cos(a) * r, np.sin(a) * r * .9])))
        pts[-1] = pts[0]
        m, d = f.mask(); q = spline(pts, 500) * K
        d.polygon([tuple(v) for v in q], fill=255)
        f.lay(m, P1, .95)
        for i in range(24):
            a = f.rng.uniform(0, 6.28); r = f.rng.uniform(72, 104); x, y = c + np.array([np.cos(a), np.sin(a) * .9]) * r
            f.lay(f.circle(min(x, 392), y, f.rng.uniform(1.4, 4.6)), P1, .95)
        for x, l in ((262, 62), (287, 96), (322, 74)):
            f.stroke([(x, 192), (x + 1, 192 + l * .6), (x, 192 + l)], [11, 5, 5.5], P1, a=.95)
        for i in range(30):
            x, y = f.rng.uniform(236, 350), f.rng.uniform(88, 200)
            f.erase(f.stroke_mask([(x, y), (x + 9, y - 13)], [.4, 2, .4], .4), .4)
    elif k == 22:
        f.flip = True
        scar(f, [(256, 212), (288, 220), (326, 214)], [.8, 4.6, 4.4, .7], ticks=5)
    elif k == 23:
        f.flip = True
        scar(f, [(262, 66), (282, 88), (292, 108), (296, 126)], [.8, 4.8, 4.4, .7], ticks=5)
    elif k == 24:
        for i in range(8):
            y = 192 + i * 18; x = 352 - i * 2.6 - i * i * .62
            f.stroke([(x, y), (x - 4, y + 10)], [10 - i * .5, 11 - i * .6, 3], P1, rough=.2)
        f.stroke([(330, 202), (325, 240), (306, 280)], [.6, 5.4, .6], P1, a=.95)
    f.flip = False
    if not PATTERNS[k][1]:
        holes(f)
    return f.png()
