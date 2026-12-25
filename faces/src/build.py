"""Renders every layer to faces/png and the contact sheets. python build.py [outdir_for_sheets]"""
import os, sys, json
from parts import *
from patterns import PATTERNS, pattern
from mock import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG = os.path.join(ROOT, "png")
os.makedirs(PNG, exist_ok=True)


def base(name):
    f = Face(sum(map(ord, name)) * 7)

    def brows(l, r=None, wl=None, wr=None, **k):
        f.flip = False; brow(f, l, wl, **k)
        f.flip = True; brow(f, r or l, wr or wl, **k)
        f.flip = False
    if name == "M1":      # stoic
        brows([(234, 131), (262, 119), (300, 111), (356, 118)], wl=[9, 12, 11, 2])
        nose(f, "m"); furrow(f, .8, .9)
    elif name == "M2":    # veteran: broken nose, notched brow, cut over the cheekbone
        brows([(232, 129), (262, 118), (302, 110), (354, 117)], [(233, 133), (262, 124), (300, 115), (352, 121)], wl=[10, 13, 12, 2])
        nose(f, "bent"); furrow(f, 1, 1.1); folds(f, .8, False)
        m = f.stroke_mask([(318, 98), (311, 112), (308, 126)], [5, 6, 4], .2); f.erase(m)
        cut(f, [(321, 96), (312, 111), (308, 127)], [.5, 2.6, .6])
        cut(f, [(262, 219), (290, 216), (318, 222), (345, 219)], [.5, 3.4, 3.8, .6])
        for x in (277, 296, 322):
            cut(f, [(x - 2, 211), (x + 2, 226)], [.4, 2, .4], .9)
    elif name == "M3":    # weary
        brows([(236, 121), (264, 113), (304, 114), (350, 131)], wl=[9, 11, 9, 2])
        nose(f, "thin"); bags(f); folds(f, .75, False)
        f.stroke([(188, 88), (210, 85), (232, 88)], [.4, 1.8, .4], a=.7)
    elif name == "M4":    # fierce
        brows([(230, 142), (256, 128), (298, 110), (354, 104)], wl=[11, 15, 13, 2], wild=1.5)
        nose(f, "bent"); furrow(f, 1, 1.6); cheek(f, .9, 3)
        both(lambda f: f.stroke([(233, 190), (242, 200), (246, 212)], [.4, 2.2, .4], a=.85))(f)
    elif name == "M5":    # elder
        brows([(233, 128), (262, 112), (304, 105), (358, 122)], wl=[11, 17, 16, 5], wild=2.0, hairs=34)
        nose(f, "m"); folds(f, 1); crow(f); bags(f, .75); furrow(f, .9, 1)
        for y, w in ((78, 58), (90, 74)):
            f.stroke([(209 - w, y + 5), (180, y), (212, y + 2), (243, y - 1), (209 + w, y + 5)], [.4, 2, 1.4, 2, .4], a=.75)
    elif name == "M6":    # cold
        brows([(238, 121), (266, 112), (304, 106), (352, 115)], wl=[5, 7.5, 6.5, 1.5], wild=.6, hairs=18)
        nose(f, "thin"); cheek(f, .9, 4)
    elif name == "F1":    # calm
        brows([(238, 121), (264, 110), (304, 103), (350, 116)], wl=[5, 7.5, 6, 1.4], wild=.7, hairs=20)
        nose(f, "f")
    elif name == "F2":    # huntress: nick through the brow and a cut on the cheek
        brows([(234, 129), (262, 118), (304, 106), (354, 108)], wl=[6, 9, 7.5, 1.6], wild=.9)
        nose(f, "f")
        f.flip = True
        f.erase(f.stroke_mask([(312, 94), (305, 116)], [4, 4], .2))
        cut(f, [(314, 93), (307, 106), (303, 119)], [.5, 2.4, .6])
        cut(f, [(286, 238), (306, 226), (334, 214)], [.5, 3.4, .6])
        cut(f, [(300, 243), (314, 234), (328, 229)], [.4, 2.2, .4])
        f.flip = False
    elif name == "F3":    # weary healer
        brows([(238, 117), (264, 110), (302, 110), (346, 127)], wl=[6, 7.5, 6, 1.4], wild=.8)
        nose(f, "f"); bags(f, .85)
    elif name == "F4":    # fierce
        brows([(231, 140), (257, 126), (300, 108), (353, 105)], wl=[8, 11, 9, 1.8], wild=1.2)
        nose(f, "thin"); furrow(f, 1, 1.2)
        both(lambda f: f.stroke([(234, 191), (243, 200), (247, 210)], [.4, 1.8, .4], a=.75))(f)
    elif name == "F5":    # matriarch
        brows([(237, 114), (264, 100), (304, 95), (352, 113)], wl=[5, 7, 6, 1.4], wild=.6, hairs=18)
        nose(f, "thin"); folds(f, .85, False); crow(f, .8); bags(f, .6, False); furrow(f, .7, .7)
        f.stroke([(160, 80), (185, 76), (210, 78), (235, 75), (260, 80)], [.4, 1.7, 1.2, 1.7, .4], a=.65)
    elif name == "F6":    # quiet: blunt short brows, beauty mark
        brows([(240, 118), (266, 113), (298, 111), (334, 117)], wl=[7, 9.5, 9, 3], wild=.7)
        nose(f, "f"); f.lay(f.circle(307, 217, 2.7), INK);
        both(lambda f: f.stroke([(252, 192), (270, 197), (290, 197)], [.3, 1.6, .3], a=.6))(f)
    return f.png()


FACES = {  # face -> eye shape, mouth
    "M1": ("M_sharp", "M_flat"), "M2": ("M_sharp", "M_down"), "M3": ("M_tired", "M_flat"),
    "M4": ("M_fierce", "M_down"), "M5": ("M_tired", "M_down"), "M6": ("M_cold", "M_crook"),
    "F1": ("F_almond", "F_soft"), "F2": ("F_wing", "F_firm"), "F3": ("F_tired", "F_soft"),
    "F4": ("F_fierce", "F_frown"), "F5": ("F_tired", "F_firm"), "F6": ("F_almond", "F_frown"),
}


def render():
    P = {}
    for s in ("Left", "Right"):
        P["Iris_" + s] = iris(s)
        for i, k in enumerate(EYES):
            P[f"Eye_{k}_{s}"] = eye(k, s, 5 + i)
        for g in "MF":
            P[f"Blink_{g}_{s}"] = blink(g, s)
    for i, k in enumerate(["M_flat", "M_down", "M_crook", "F_soft", "F_firm", "F_frown"]):
        P["Mouth_" + k] = mouth(k, 4 + i)
    for i in (2, 3, 4):
        P[f"Talk_{i}"] = talk(i)
    for n in FACES:
        P["Base_" + n] = base(n)
    for k in PATTERNS:
        P[f"Mark_{k:02d}"] = pattern(k)
    for k, im in P.items():
        im.save(os.path.join(PNG, k + ".png"), optimize=True)
    return P


SKINS = [(236, 196, 160), (222, 176, 136), (188, 132, 92), (150, 100, 68), (104, 66, 44), (74, 48, 36)]
HAIRS = [(42, 34, 32), (104, 66, 40), (196, 190, 184), (150, 52, 40), (30, 28, 34), (176, 136, 82)]
IRISC = [(112, 78, 48), (84, 112, 92), (92, 112, 140), (140, 98, 44), (70, 60, 58), (120, 70, 60)]
PAINT = [(196, 58, 48), (226, 220, 206), (60, 84, 140), (70, 116, 82), (120, 60, 120), (206, 142, 56)]


def compose(P, n, i, mark=None, skin=None):
    e, m = FACES[n]
    L = [tint(P["Iris_Left"], IRISC[i % 6]), tint(P["Iris_Right"], IRISC[i % 6])]
    if mark:
        keep = PATTERNS[mark][1]
        L.insert(0, P[f"Mark_{mark:02d}"] if keep else tint(P[f"Mark_{mark:02d}"], PAINT[i % 6]))
    L += [P[f"Eye_{e}_Left"], P[f"Eye_{e}_Right"], tint(P["Base_" + n], HAIRS[i % 6]), P["Mouth_" + m]]
    return stack(L, skin or SKINS[i % 6])


def label(d, xy, t):
    d.text(xy, t, fill=(226, 218, 204))


def sheets(P, out):
    names = list(FACES)
    c, far_c = 300, 90
    W = Image.new("RGB", (6 * c, 4 * c + 4 * 0 + 5 * 180 - 180), (74, 70, 66))
    d = ImageDraw.Draw(W)
    for i, n in enumerate(names):
        r, q = divmod(i, 6)
        for k, sk in enumerate((SKINS[(i * 2 + 1) % 3], SKINS[3 + (i + r) % 3])):
            y = r * 2 * c + k * c
            W.paste(head(compose(P, n, i + k, skin=sk), c), (q * c, y))
        label(d, (q * c + 6, r * 2 * c + 2), n)
    y0 = 4 * c
    for j, k in enumerate(PATTERNS):
        r, q = divmod(j, 8)
        s = 6 * c // 8
        n = names[(j * 5 + 2) % 12]
        im = head(compose(P, n, j, mark=k), s)
        if y0 + (r + 1) * s > W.height:
            W2 = Image.new("RGB", (W.width, y0 + 3 * s), (74, 70, 66)); W2.paste(W, (0, 0)); W = W2; d = ImageDraw.Draw(W)
        W.paste(im, (q * s, y0 + r * s))
        label(d, (q * s + 5, y0 + r * s + 2), f"mark {k}")
    W.save(out, quality=90)
    F = Image.new("RGB", (6 * 150, 300), (74, 70, 66))
    for i, n in enumerate(names):
        r, q = divmod(i, 6)
        F.paste(far(compose(P, n, i), 36, 4), (q * 150 + 3, r * 150 + 3))
    return W, F


if __name__ == "__main__":
    P = render()
    W, F = sheets(P, os.path.join(ROOT, "faces-2026-12-22.jpg"))
    if len(sys.argv) > 1:
        c = 300
        W.crop((0, 0, 1800, 1200)).save(os.path.join(sys.argv[1], "s1.png"))
        W.crop((0, 1200, 1800, W.height)).save(os.path.join(sys.argv[1], "s2.png"))
        F.save(os.path.join(sys.argv[1], "far.png"))
    print(len(P), W.size)
