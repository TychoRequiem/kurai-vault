"""Kid, Rogue and Boss: their own faces. Each = one flat Face (iris painted in, scars allowed) + Brows tinted by hair colour.
Kid_F1 and Boss_M1 (npc.py) belong to the same sets. Older rogues M4, M6, F4 come from the first set."""
from fam_sheet import *
from overlays import scar, marking
import npc as base

IRISR = 25


def flat(g, en, age, mk, nk, irisL, irisR, over=(), under=(), socket=0.0, stubble=0, bent=False, seed=1):
    D = EM if g == "M" else EF; e = eage(D[en], age)
    f = Face(seed)
    if socket:
        for s in (0, 1):
            f.flip = bool(s); lo = e["low"]
            f.wash(f.stroke_mask([(lo[0][0] + 4, lo[0][1] + 4), (lo[1][0] + 4, lo[1][1] + 6), (lo[2][0] + 6, lo[2][1] + 6), (lo[3][0] + 6, lo[3][1]), (lo[4][0], lo[4][1] + 4)], [5, 15, 17, 13, 4], .1), (52, 22, 32), socket, 3.2)
        f.flip = False
    if stubble:
        for _ in range(stubble):
            x = f.rng.normal(209.5, 54); u = abs(x - 209.5) / 150; y = 314 - 60 * u ** 1.5 + abs(f.rng.normal(0, 19))
            if y < 372 and abs(x - 209.5) < 150:
                f.stroke([(x, y), (x + f.rng.normal(0, 1), y + 5)], [.7, 1.4, .4], LINE, a=.55)
    if bent:
        line(f, [(214, 178), (221, 192), (215, 204), (220, 212)], [.4, 2.8, 2.6, .4], a=.95)
    o = f.png()
    for l in [*under, tint(IL, irisL), tint(IRR, irisR), eye(e, "Left", seed + 5, age, seed), eye(e, "Right", seed + 5, age, seed), mouth(mk, nk, age, g == "F", seed + 9), *over]:
        o = Image.alpha_composite(o, l)
    return o


def brow_img(d, age, g, seed):
    return brows(d, age, seed * 10, g == "F")


def kid(up, low, t, iris_col, mfn, lash=False, fr=0):
    def paint(f):
        e = dict(up=up, low=low, t=t, iris=(283, 163, 26), glint=6, pupil=9.4, tail=[(up[4][0] - 10, up[4][1] - 14), (up[4][0] + 2, up[4][1] - 6), (up[4][0] + 9, up[4][1] - 3)],
                 lash=[[(313, 135), (326, 136), (336, 131)]] if lash else [], lines=[([(262, 121), (286, 114.5), (312, 119)], [.3, 1.6, .3], .7)])
        for s in (0, 1):
            base.neye(f, e, bool(s), iris_col)
        line(f, [(203, 224), (209.5, 226.5), (216, 224)], [.5, 3.2, .5]); mfn(f)
        if fr:
            for i in range(fr * 2):
                s = 1 if i % 2 else -1; f.lay(f.circle(209.5 + s * f.rng.uniform(14, 82), f.rng.uniform(203, 216), f.rng.uniform(1, 1.9)), (92, 56, 44), f.rng.uniform(.34, .6))
    return paint


def m_sulk(f):
    line(f, [(193, 271), (201, 267.6), (210, 268.4), (219, 267.6), (227, 271.5)], [1.6, 4, 3.4, 4, 1.4]); line(f, [(202, 278), (210, 276.4), (218, 278)], [.3, 2, .3], a=.7)


def m_grin(f):
    c = [(186, 263), (197, 268.4), (210, 270), (223, 268), (235, 261)]; line(f, c, [1.2, 3.6, 3.8, 3.6, 1.2])
    for x in (204.6, 212.4):                                      # two front teeth just showing
        m = f.shape_mask([(x - 3.4, 269.6), (x + 3.4, 269.6)], [(x - 2.9, 275), (x, 276), (x + 2.9, 275)]); f.lay(m, (240, 234, 220))
        f.stroke([(x - 3.3, 270.5), (x - 2.7, 275), (x, 276.2), (x + 2.7, 275), (x + 3.3, 270.5)], [.8, 1.2, 1.2, 1.2, .8], LINE)
    line(f, c, [1.2, 3.6, 3.8, 3.6, 1.2])
    line(f, [(234, 257), (238, 260.5), (237.5, 265)], [.4, 2, .4], a=.85)


def m_awe(f):
    m = f.shape_mask([(201, 268), (209.5, 263.4), (218, 268)], [(201, 268), (209.5, 278), (218, 268)]); rim(f, [(201, 268), (209.5, 278), (218, 268)], [1, 3, 1], .36)
    f.lay(m, (62, 20, 24)); f.lay(f.circle(209.5, 281, 6), (150, 66, 64), .9, inside=m)
    f.stroke([(201, 268), (209.5, 263.4), (218, 268)], [1, 2.6, 1], LINE); f.stroke([(201, 268), (209.5, 278), (218, 268)], [1, 2.2, 1], LINE)


KU = [(241, 163), (255, 142), (283, 131.5), (310, 137.5), (330, 160)]; KL = [(241, 163), (254, 184), (283, 194), (312, 187), (330, 160)]; KT = [1, 4, 6.2, 6.6, 2.6]
KD = [(240, 160), (255, 141), (282, 132.5), (311, 141), (333, 165)]; KDL = [(240, 160), (253, 183), (283, 194), (313, 189), (333, 165)]
KF = [(240, 167), (255, 147), (283, 136.5), (311, 138), (333, 152)]; KFL = [(240, 167), (254, 185), (283, 193), (313, 185), (333, 152)]


def build():
    o = {}
    def add(n, face_im, brow_im, hair):
        o[n] = (face_im, brow_im, hair)
    for n, fn, b, hair in (
        ("Kid_M1", kid(KF, KFL, KT, (86, 60, 44), m_sulk), B([(238, 113), (264, 108), (296, 102), (326, 106)], [8, 10, 8.5, 2], 16, 1), (44, 38, 42)),
        ("Kid_M2", kid(KU, KL, KT, (92, 118, 82), m_grin, fr=11), B([(247, 98), (270, 91), (298, 92), (324, 103)], [6.5, 8.5, 7.4, 2], 15, 1.2), (150, 92, 50)),
        ("Kid_F2", kid(KD, KDL, KT, (92, 104, 138), m_awe, lash=True), B([(247, 99), (268, 95), (296, 98), (324, 110)], [5, 6.6, 5.6, 1.5], 12, .5), (58, 46, 44))):
        f = Face(sum(map(ord, n))); fn(f); add(n, f.png(), brow_img(b, "Y", n[4], 60 + ord(n[-1])), hair)
    G = dict(
        Rogue_M1=("M", 5, "A", "smirk", "hook", (150, 120, 60), (150, 120, 60), ["Slash"], .40, 120, False, B([(236, 131), (266, 119), (308, 103), (348, 100)], [7, 10, 9, 1.5], 18, 1), (44, 38, 38)),
        Rogue_M2=("M", 8, "A", "grin", "broad", (88, 70, 56), (88, 70, 56), ["Brow", "Jaw"], .45, 170, True, B([(228, 131), (260, 122), (304, 113), (350, 119)], [14, 17, 14, 3], 32, 1.5), (92, 58, 40)),
        Rogue_F1=("F", 7, "A", "stubborn", "straight", (110, 124, 110), (110, 124, 110), ["Lip", "Cheek"], .40, 0, False, B([(234, 130), (264, 120), (306, 105), (348, 106)], [7, 10, 8, 1.5], 17, .9), (132, 60, 40)),
        Rogue_F2=("F", 5, "A", "smirk", "button", (120, 90, 60), (120, 90, 60), ["Eye"], .45, 0, False, B([(238, 113), (268, 101), (308, 94), (348, 106)], [6, 9, 7.6, 1.5], 15, .7, sp2=[(236, 125), (266, 119), (306, 111), (346, 116)]), (46, 42, 48)),
        Boss_M2=("M", 2, "O", "thin", "hook", (120, 130, 140), (214, 216, 214), ["Eye", "Slash"], .62, 0, False, B([(232, 132), (262, 121), (306, 106), (350, 104)], [11, 13, 11, 2], 26, 1.5), (120, 116, 114)),
        Boss_M3=("M", 10, "A", "grin", "broad", (196, 92, 40), (196, 92, 40), ["*Executioner"], .60, 0, True, B([(230, 127), (262, 113), (306, 97), (350, 104)], [13, 16, 13, 2], 28, 1.4), (40, 34, 36)),
        Boss_F1=("F", 2, "A", "full", "straight", (122, 60, 70), (122, 60, 70), ["*TwoFaces"], .60, 0, False, B([(238, 112), (268, 97), (310, 88), (350, 101)], [5, 8, 7, 1.2], 14, .4), (40, 36, 44)),
        Boss_F2=("F", 7, "O", "frown", "hook", (128, 140, 150), (128, 140, 150), ["Brow", "Lip"], .55, 0, False, B([(234, 128), (264, 116), (308, 100), (348, 102)], [8, 11, 9, 1.6], 20, 1.1), (182, 176, 172)))
    for i, (n, (g, en, a, mk, nk, il, ir, ov, so, st, bent, b, hair)) in enumerate(G.items()):
        over = [scar(v, "Healed") for v in ov if v[0] != "*"]; under = [marking(v[1:]) for v in ov if v[0] == "*"]
        add(n, flat(g, en, a, mk, nk, il, ir, over, under, so, st, bent, 40 + i * 13), brow_img(b, a, g, 70 + i), hair)
    return o


if __name__ == "__main__":
    out = os.path.join(ROOT, "png-npc"); O = build(); c = 300
    NAMES = list(O); W = Image.new("RGB", (c * 6, c * 4), (58, 55, 52)); d = ImageDraw.Draw(W)
    for i, n in enumerate(NAMES):
        fi, bi, hair = O[n]; fi.save(f"{out}/{n}_Face.png", optimize=True); bi.save(f"{out}/{n}_Brows.png", optimize=True)
        for q in (0, 1):
            x, y = (i % 6) * c, (i // 6 * 2 + q) * c
            W.paste(head(stack([fi, tint(bi, hair)], SK[(0, 2)[q]]), c, bg=(58, 55, 52)), (x, y)); d.text((x + 6, y + 2), n, fill=(230, 220, 205))
    W.save(sys.argv[1], quality=91)
