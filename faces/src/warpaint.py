"""War paint and clan paint: 16 markings built from the face itself. Flat bold shapes, 1-2 colours, dry-brush ends, one thin contrast edge.
They lie UNDER eyes, mouth and brows (so the ink stays readable) and leave the eye socket bare: any eye shape, blink or special eye fits.
Coordinates: 420-unit face; character's left = image right; mirror x' = 419 - x."""
from families import *

BLACK, RED, BONE, INDIGO, OCHRE, ASH = (26, 21, 25), (164, 28, 26), (240, 234, 220), (52, 72, 142), (204, 140, 46), (136, 132, 134)
Q = 1024 / 420
V, U = np.mgrid[0:1024, 0:1024].astype(np.float32) / Q            # V = y, U = x in face units


def socket():
    """Everything any of the 60 open eyes covers, plus a small margin."""
    f = Face(1); o = np.zeros((1024, 1024), bool)
    for s in (0, 1):
        f.flip = bool(s); o |= np.asarray(f.circle(282, 159.5, 26).resize((1024, 1024))) > 127
        for D in (EM, EF):
            for e in D.values():
                for a in AGES:
                    q = eage(e, a); o |= np.asarray(f.shape_mask(q["up"], q["low"]).resize((1024, 1024))) > 40
    o = ndi.binary_closing(np.pad(o, 40), iterations=10)[40:-40, 40:-40]
    return ndi.gaussian_filter((ndi.distance_transform_edt(~o) < 3.4 * Q).astype(np.float32), 3) > .5


SOCKET = socket()


class Paint:
    def __init__(self, seed):
        self.f = Face(seed); self.r = self.f.rng; self.hold = None

    # ---- shapes -> boolean fields (1024)
    def arr(self, m):
        return np.asarray(m.resize((1024, 1024), Image.BILINEAR)) > 127

    def stroke(self, pts, w):
        return self.arr(self.f.stroke_mask(pts, w, .03))

    def poly(self, pts):
        m, d = self.f.mask(); d.polygon([(x * K, y * K) for x, y in self.f._p(pts)], fill=255); return self.arr(m)

    def shape(self, top, bot):
        return self.arr(self.f.shape_mask(top, bot))

    # ---- paint
    def lay(self, a, col, ang=0.0, amp=7.0, dry=.0, tail=.0, ends=False, eyes=True, edge=True):
        """ang = brush direction in degrees (0 = sideways, 90 = down). amp = how far bristles break the edge. dry = streaks inside, growing along the stroke."""
        if self.f.flip:
            ang = 180 - ang
        t = np.radians(ang); al, pe = U * np.cos(t) + V * np.sin(t), -U * np.sin(t) + V * np.cos(t)
        pe = pe + 2.6 * np.sin(al / 62 + self.r.uniform(0, 6)) + 1.1 * np.sin(al / 23 + self.r.uniform(0, 6))      # a hand is never dead straight
        a = a & (U > 3.6) & (U < 415.4) & (V > 3.6) & (V < 415.4)
        g = np.linspace(-640, 640, 900)
        n1 = np.interp(pe, g, ndi.gaussian_filter1d(self.r.normal(size=900), 1.1) * 1.9)
        n2 = ndi.gaussian_filter(self.r.normal(size=(64, 64)).astype(np.float32), 1.2) * 4
        n2 = ndi.map_coordinates(n2, [np.mod(pe / 9, 63), np.mod(al / 46, 63)], order=1)
        dist = ndi.distance_transform_edt(a) / Q
        b = dist > amp * np.clip(.42 * n1 + .30 * n2 + .22, 0, 1.6) ** 1.4
        if dry:
            v = al[a]; lo, hi = np.percentile(v, (2, 98)); ramp = np.clip((al - lo) / max(hi - lo, 1), 0, 1); ramp = np.abs(ramp * 2 - 1) ** 1.6 if ends else ramp
            b &= ~((n1 + .5 * n2 > 1.95 - dry * ramp) & (dist > .1))
        if tail:                                                # the pull runs out bristle by bristle
            v = al[a]; lo, hi = np.percentile(v, (.5, 99.5)); ramp = np.clip((al - lo) / max(hi - lo, 1), 0, 1); ramp = np.abs(ramp * 2 - 1) if ends else ramp
            fing = np.interp(pe, g, ndi.gaussian_filter1d(self.r.normal(size=900), 1.5) * 2.3)
            b &= ramp < 1 - tail * np.clip(.5 + .42 * fing, 0, 1)
        if eyes:                                                # cut after brushing: the bare socket keeps a clean edge
            b &= ~SOCKET
        b = ndi.binary_opening(b, iterations=1)
        lab, n = ndi.label(b)
        if n > 1:                                               # no stray specks
            sz = ndi.sum_labels(b, lab, range(n + 1)); b = (sz > 130 * Q)[lab] & b
        if self.hold is not None:
            self.hold.append((b, col, eyes, edge))
        else:
            self.put(b, col, eyes, edge)

    def put(self, b, col, eyes, edge):
        soft_ = Image.fromarray((ndi.gaussian_filter(b.astype(np.float32), .8) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)
        if edge:
            lum = sum(col) / 3
            out = ndi.gaussian_filter((ndi.distance_transform_edt(~ndi.binary_closing(b, iterations=3)) < 1.9 * Q).astype(np.float32), .9)
            c, k = ((226, 200, 176), .62) if lum < 45 else (INK, .80) if lum > 180 else (INK, .55)
            if eyes:
                out = out * ~SOCKET
            self.f.lay(Image.fromarray((out * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), c, k)
        self.f.lay(soft_, col)

    def both(self, fn):
        """Same strokes on both sides, each with its own bristles, then joined: no seam where the halves meet."""
        h = []
        for s in (0, 1):
            self.f.flip = bool(s); self.hold = []; fn(); h.append(self.hold)
        self.f.flip = False; self.hold = None
        for l, m in zip(*h):
            self.put(l[0] | m[0], *l[1:])


# ------------------------------------------------------------------ quiet
def vigil(p):           # one red line under each eye, drawn out to the temple
    p.both(lambda: p.lay(p.stroke([(238, 207), (276, 215), (322, 209), (362, 190), (392, 166)], [3, 9.5, 11, 10, 3]), RED, -20, 3, dry=.7))


def oathline(p):        # one line down the middle of the face: drawn thin to the nose, taken up again on the chin
    p.lay(p.stroke([(209.5, 40), (209.5, 100), (209.5, 150), (209.5, 196)], [20, 19, 14, 3]), BONE, 90, 2.5, dry=.5)
    p.lay(p.stroke([(209.5, 296), (209.5, 340), (209.5, 400)], [15, 18, 8]), BONE, 90, 2.5, dry=.6, tail=.25)


def tally(p):           # four strokes and a slash on the left cheekbone
    for i, (a, b) in enumerate(((214, 268), (218, 274), (215, 270), (208, 262))):
        x = 282 + i * 23; p.lay(p.stroke([(x + 4, a), (x + 1, (a + b) / 2), (x - 3, b)], [10, 12, 7]), RED, 90, 3, dry=.4)
    p.lay(p.stroke([(262, 264), (314, 244), (374, 215)], [6, 11, 7]), RED, -20, 3, dry=.6)


def drawnblade(p):      # one long cut of indigo from the ear to the corner of the mouth
    p.both(lambda: p.lay(p.poly([(409, 182), (409, 226), (330, 250), (256, 274), (318, 224)]), INDIGO, -22, 4, dry=.8, tail=.22))


# ------------------------------------------------------------------ medium
def ridge(p):           # two strokes a side, falling from the bridge of the nose along the cheekbones
    def g():
        p.lay(p.poly([(209.5, 172), (232, 190), (300, 220), (396, 246), (398, 276), (296, 247), (209.5, 203)]), BLACK, 22, 7, dry=.8)
        p.lay(p.poly([(209.5, 211), (296, 256), (398, 286), (398, 300), (292, 271), (209.5, 225)]), OCHRE, 22, 4, dry=.8)
    p.both(g)


def bloodband(p):       # one broad pull across nose and cheekbones
    p.lay(p.shape([(2, 196), (110, 206), (209.5, 194), (309, 206), (417, 196)], [(2, 234), (110, 246), (209.5, 236), (309, 246), (417, 234)]), RED, 0, 4, dry=.8, tail=.42, ends=True)


def mourning(p):        # ash drawn straight down through each eye, brow to jaw
    p.both(lambda: p.lay(p.stroke([(284, 34), (285, 110), (285, 220), (284, 350)], [30, 54, 56, 40]), ASH, 90, 3, dry=.12, tail=.24))


def hawkwings(p):       # swept back from the brows over the temples
    def g():
        p.lay(p.shape([(226, 142), (262, 106), (320, 78), (408, 62)], [(226, 142), (290, 122), (352, 132), (408, 142)]), OCHRE, -16, 5, dry=.9, tail=.25)
        p.lay(p.poly([(350, 148), (408, 150), (406, 184), (336, 196)]), BLACK, -4, 4, dry=.8, tail=.35)
    p.both(g)


def stormcrescents(p):  # a heavy crescent holding each eye from the outside
    def g():
        p.lay(p.stroke([(366, 84), (386, 140), (370, 194), (318, 221), (240, 214)], [3, 24, 33, 28, 3]), INDIGO, 120, 1.2)
        p.lay(p.stroke([(326, 249), (376, 226), (402, 190)], [3, 12, 4]), BONE, 120, 1.2)
    p.both(g)


def gauntcheeks(p):     # the cheeks hollowed out in black, a red line above
    def g():
        p.lay(p.shape([(252, 284), (300, 256), (352, 232), (408, 214)], [(252, 284), (300, 298), (352, 312), (408, 324)]), BLACK, -2, 4, dry=.8, tail=.30)
        p.lay(p.poly([(256, 266), (310, 234), (408, 192), (408, 205), (312, 248), (262, 273)]), RED, -23, 3, dry=.6, tail=.2)
    p.both(g)


def silence(p):         # five bone bars closing the mouth
    for x, y0, y1, w in ((158, 262, 312, 12), (183, 254, 332, 15), (209.5, 250, 344, 17), (236, 254, 332, 15), (261, 262, 312, 12)):
        p.lay(p.stroke([(x, y0), (x, (y0 + y1) / 2), (x, y1)], [w * .8, w, w * .35]), BONE, 90, 2.4, dry=.5)


# ------------------------------------------------------------------ heavy
def nightband(p):       # temple to temple in two passes of a wide brush, bone line below
    p.lay(p.shape([(14, 116), (110, 100), (209.5, 108), (309, 100), (405, 116)], [(14, 200), (110, 216), (209.5, 208), (309, 216), (405, 200)]), BLACK, 0, 5, dry=1, tail=.22, ends=True)
    p.lay(p.stroke([(40, 219), (110, 232), (209.5, 226), (309, 232), (379, 219)], [4, 13, 13, 13, 4]), BONE, 0, 3, dry=.7, tail=.2, ends=True)


def gravejaw(p):        # the whole lower face in bone, cut along the cheekbones, closed off with a black line
    p.lay(p.poly([(2, 206), (120, 236), (176, 262), (209.5, 254), (243, 262), (299, 236), (417, 206), (417, 417), (2, 417)]), BONE, 90, 2.5)
    def g():
        p.lay(p.poly([(417, 176), (299, 212), (243, 240), (205, 232), (205, 258), (243, 267), (299, 241), (417, 211)]), BLACK, -18, 3, dry=.4)
    p.both(g)


def twofaces(p):        # the right half of the face given up to black, sealed with red
    p.lay(p.poly([(2, 2), (196, 2), (203, 150), (198, 230), (204, 417), (2, 417)]), BLACK, 90, 4)
    p.lay(p.stroke([(206, 12), (211, 150), (206, 232), (211, 400)], [11, 13, 13, 6]), RED, 90, 2.5, dry=.5)


def struck(p):          # one violent stroke from the right temple to the left jaw
    p.lay(p.poly([(20, 60), (64, 30), (404, 262), (398, 338), (372, 340)]), RED, 34, 7, dry=1.2, tail=.30)
    p.lay(p.poly([(12, 122), (20, 104), (318, 316), (306, 330)]), RED, 34, 5, dry=1.1, tail=.45)


def executioner(p):     # red from the hairline to the eyes, a black bar down the nose
    p.lay(p.poly([(2, 2), (417, 2), (417, 160), (346, 168), (246, 184), (209.5, 226), (173, 184), (73, 168), (2, 160)]), RED, 90, 5, dry=.05)
    p.lay(p.stroke([(209.5, 2), (209.5, 120), (209.5, 246)], [24, 21, 9]), BLACK, 90, 3, dry=.4)


# quiet -> heavy; the order is also the sheet order
MARK = dict(Vigil=vigil, OathLine=oathline, Tally=tally, DrawnBlade=drawnblade, Ridge=ridge, BloodBand=bloodband, Mourning=mourning, HawkWings=hawkwings,
            StormCrescents=stormcrescents, GauntCheeks=gauntcheeks, Silence=silence, NightBand=nightband, GraveJaw=gravejaw, TwoFaces=twofaces, Struck=struck, Executioner=executioner)


def marking(n):
    p = Paint(sum(map(ord, n))); MARK[n](p); return p.f.png()
