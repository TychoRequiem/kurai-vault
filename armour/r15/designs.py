"""The two suits. Proportions follow the owner's references: 2-wide block torso, chunky arms, big pauldrons, wide helm, split surcoat over short legs."""
import numpy as np
from kit15 import Suit, ridge
import paint15 as pt

# block torso outline (z, half width, half depth)
TZ = np.array([2.00, 2.55, 3.00, 3.50, 3.85, 4.05, 4.17, 4.26, 4.34]); TX = np.array([1.00, 1.01, 1.02, 1.03, 1.02, .97, .84, .64, .52]); TY = np.array([.55, .56, .60, .64, .61, .55, .50, .47, .47])
tx = lambda z: np.interp(z, TZ, TX); ty = lambda z: np.interp(z, TZ, TY)
A, L = (1.49, 0), (.50, 0)


def torso(s, cloth):
    s.on('UpperTorso')
    fold = lambda ph, v, z: .010 * np.sin(ph * .21 + z * 1.7) * np.clip((3.7 - z) / .6, 0, 1) + .008 * np.sin(ph * .47 + 2 + z * 3) * np.clip((3.3 - z) / .6, 0, 1)
    s.loft([(z, tx(z) + .02, ty(z) + .02) for z in (2.50, 2.62, 2.85, 3.1, 3.35, 3.6, 3.85, 4.0, 4.1, 4.18, 4.26)], cloth, n=6, dr=fold)
    # mail mantle under the collar plate
    s.loft([(z, tx(z) + .045, ty(z) + .045) for z in (3.72, 3.86, 4.0, 4.1, 4.18, 4.26, 4.34)] + [(4.46, .50, .48)], 'mail', n=5, dz=lambda ph, v: -.10 * (1 - v) * np.abs(np.sin(np.radians(ph))) ** 3)
    # V collar plate: hangs to a point front and back
    ph = np.concatenate([np.arange(0, 60, 12), np.arange(60, 121, 5), np.arange(132, 240, 12), np.arange(240, 301, 6), np.arange(312, 361, 12)]).astype(float)
    S = np.sin(np.radians(ph)); C = np.cos(np.radians(ph)); n = 4.5; k = (np.abs(C) ** n + np.abs(S) ** n) ** (-1 / n)
    x01 = np.clip(np.abs(C * k), 0, 1); bot = np.where(S > 0, 3.40 + .60 * x01 ** .9, 3.62 + .40 * x01); bot = np.maximum(bot, 0) ; G = []
    prof = [(0, -.02), (0, .062), (.035, .090), (.085, .090), (.11, .068), (.30, .078), (.55, .080), (.78, .072), (.93, .066), (.965, .092), (1, .092), (1.01, .04)]
    for v, o in prof:
        z = bot + (4.44 - bot) * v; keel = .035 * np.exp(-((ph - 90) / 6) ** 2); G.append(np.stack([C * k * (np.interp(z, TZ, TX) + o), S * k * (np.interp(z, TZ, TY) + o) + keel, z], -1))
    j = int(np.argmin(np.abs(ph - 70))); G = np.array(G); s.grid(G, 'steel', (G[6, j], (0, 1, .2)))
    rv = []
    for a in (30, 62, 77, 103, 118, 150, 215, 250, 290, 325):
        i = int(np.argmin(np.abs(ph - a))); rv.append((G[4, i] * .6 + G[5, i] * .4))
    s.paint(pt.dots(rv, .026, .018))


def belt(s, cloth, pouch=True, tail=1):
    s.on('LowerTorso')
    s.loft([(2.02, 1.02, .61), (2.2, 1.02, .60), (2.4, 1.02, .59), (2.62, 1.02, .58)], cloth, n=6)
    bw = lambda ph, v, z: .008 * np.sin(ph * .1 + 1)
    s.loft([(2.40, 1.0, .58), (2.40, 1.055, .63), (2.415, 1.075, .65), (2.50, 1.082, .657), (2.585, 1.075, .65), (2.60, 1.055, .63), (2.60, 1.0, .58)], 'leather', n=6, dr=bw)
    y = .675
    for dx, dz, hx, hz in ((-.115, 0, .018, .135), (.115, 0, .018, .135), (0, .118, .13, .018), (0, -.118, .13, .018)): s.box((-.10 + dx, y + .015, 2.50 + dz), (hx, .026, hz), 'iron', .008)
    s.box((-.045, y + .03, 2.50), (.085, .014, .012), 'iron', .005)
    # the loose end, looped over the belt and hanging
    if tail:
        P = [(.03, y + .02, 2.50), (.18, y + .035, 2.505), (.27, y + .05, 2.46), (.30, y + .065, 2.36), (.305, y + .075, 2.2), (.315, y + .085, 2.0), (.32, y + .10, 1.82)]
        W = [(0, 0, .085), (0, 0, .085), (.045, 0, .06), (.075, 0, .01), (.075, 0, 0), (.075, 0, 0), (.055, 0, 0)]; s.strap(P, W, 'leather', .018)
        s.paint(pt.dots([(.305, y + .095, 2.12), (.312, y + .10, 1.98)], .022, .012, 'cav'))
    for x in (-.62, -.42, .52): s.paint(pt.dots([(x, y - .005, 2.50)], .030, .014))
    if pouch:
        s.box((.80, .70, 2.27), (.17, .11, .19), 'leather', .035); s.box((.80, .715, 2.385), (.185, .125, .075), 'leather', .03); s.disc((.80, .845, 2.35), (0, 1, 0), .032, .022, 'iron', 8)
        for x in (.70, .90): s.box((x, .665, 2.5), (.028, .03, .13), 'leather', .008)


def skirt(s, cloth, hem=.98, flare=1.):
    s.on('RightUpperLeg')
    fold = lambda ph, v, z: (.034 * np.sin(ph * .125 + .4) + .020 * np.sin(ph * .27 + 1.1)) * np.clip((2.25 - z) / 1.1, 0, 1)
    zs = np.linspace(hem, 2.28, 7); k = (2.28 - zs) / (2.28 - .98)
    rows = [(z, .99 + .15 * flare * q, .585 + .215 * flare * q) for z, q in zip(zs, k)]
    s.loft([(rows[0][0] + .02, rows[0][1] - .02, rows[0][2] - .02)] + rows, cloth, n=5, arc=(-88.5, 88.5), dr=fold, fold=.03, keep=True, t=.03, dz=lambda ph, v: .03 * np.sin(ph * .2) * (1 - v) ** 3)


def legs(s, steel=True):
    s.on('RightUpperLeg'); s.loft([(1.02, .455, .47), (1.5, .47, .49), (2.1, .47, .50)], 'mail' if steel else 'gamb', c=L, n=5)
    s.on('RightLowerLeg')
    if steel:
        s.loft([(.20, .44, .45), (.9, .46, .47), (1.40, .455, .47), (1.46, .30, .30)], 'mail', c=L, n=5)
        g = ridge(90, .045, 9)
        s.loft([(.22, .42, .44), (.215, .485, .515), (.235, .51, .54), (.265, .51, .54), (.285, .488, .518), (.45, .485, .515), (.70, .497, .53), (.90, .505, .535), (.955, .500, .53), (.975, .525, .555), (1.0, .525, .555), (1.012, .50, .53), (1.0, .45, .47)], 'steel', c=L, n=5, dr=g, dz=lambda ph, v: .07 * np.exp(-((ph - 90) / 34) ** 2) * v ** 4)
        kn = lambda ph, v, z: .10 * np.exp(-((ph - 90) / 26) ** 2) * np.sin(np.pi * np.clip((z - .98) / .44, 0, 1)) + g(ph, v, z) * .8
        s.loft([(1.0, .47, .49), (.985, .53, .56), (1.0, .555, .585), (1.035, .555, .585), (1.05, .54, .565), (1.18, .555, .59), (1.32, .54, .57), (1.355, .53, .56), (1.37, .55, .58), (1.395, .55, .58), (1.40, .47, .49)], 'steel', c=L, n=4.6, arc=(-20, 200), dr=kn)
        s.disc((1.055, .02, 1.19), (1, 0, 0), .15, .075, 'steel', 14); s.disc((1.12, .02, 1.19), (1, 0, 0), .045, .035, 'iron', 8)
        for z in (.42, .74): s.loft([(z - .05, .45, .48), (z - .05, .515, .543), (z - .035, .525, .553), (z + .035, .525, .553), (z + .05, .515, .543), (z + .05, .45, .48)], 'leather', c=L, n=5, arc=(196, 344)); s.box((1.035, -.10, z), (.022, .06, .06), 'iron', .01)
    else:
        s.loft([(.20, .46, .49), (.30, .485, .515), (.55, .475, .505), (.95, .50, .53), (1.10, .51, .54), (1.14, .53, .56), (1.17, .53, .56), (1.17, .46, .48)], 'leather', c=L, n=4.6, dr=lambda ph, v, z: .012 * np.sin(z * 34 + np.sin(np.radians(ph)) * 1.5))
        for z in (.50, .86): s.loft([(z - .05, .45, .48), (z - .05, .525, .553), (z - .035, .535, .563), (z + .035, .535, .563), (z + .05, .525, .553), (z + .05, .45, .48)], 'leather2', c=L, n=5); s.box((1.045, .08, z), (.022, .055, .065), 'iron', .01)
    s.on('RightFoot')
    boot = lambda y0: [(-.005, .05, .05), (-.005, .46, .56), (.0, .51, .62), (.075, .515, .63), (.085, .485, .59), (.16, .49, .58), (.25, .47, .50), (.33, .43, .42), (.36, .38, .36)]
    if not steel: s.loft(boot(0), 'leather', c=(.50, .09), n=3.6)
    else:
        s.loft(boot(0)[:6], 'leather', c=(.50, .09), n=4)
        for i, (y, h, z0, z1) in enumerate(((.09, .60, .07, .19), (.055, .575, .15, .27), (.02, .55, .235, .35))): s.lame(z0, z1, (.505 - .008 * i, h), (.49 - .008 * i, h - .06), c=(.50, y), n=4, bulge=.012, lip=.014, rh=.03, t=.04)
        s.paint(pt.toe_grooves)
    if False:
        for i in range(4):
            y = .52 - .15 * i; z = .20 + .045 * i; G = []
            for v, o in ((0, -.03), (0, .022), (.18, .032), (.32, .016), (1, .004), (1.05, -.02)):
                G.append([(.50 + (.47 - .012 * (3 - i) + o) * np.sign(np.cos(q)) * abs(np.cos(q)) ** .55, y + .11 * (1 - v * 1.7) + .05 * np.sin(q) * (1 - i * .2), .085 + (z - .085 + .085 + o) * abs(np.sin(q)) ** .5) for q in np.radians(np.linspace(0, 180, 17))])
            s.grid(G, 'steel', ((.50, y, z + .12), (0, .1, 1)))


def arm_plate(s):
    s.on('RightUpperArm')
    s.loft([(2.98, .47, .47), (3.2, .50, .50), (3.45, .515, .515), (3.7, .50, .50)], 'gamb', c=A, n=5)
    s.lame(3.10, 3.36, (.565, .555), (.545, .535), c=A, dz=lambda ph, v: -.03 * np.cos(np.radians(ph)) * (1 - v))
    s.lame(3.26, 3.56, (.605, .595), (.57, .56), c=A, dz=lambda ph, v: -.035 * np.cos(np.radians(ph)) * (1 - v))
    dome = [(3.52, .60, .58), (3.475, .635, .615), (3.47, .685, .665), (3.495, .705, .685), (3.525, .70, .68), (3.545, .672, .655), (3.70, .690, .67), (3.88, .680, .66), (4.04, .625, .61), (4.17, .53, .52), (4.26, .39, .39), (4.315, .22, .22), (4.335, .02, .02)]
    s.loft(dome, 'steel', c=(1.50, 0), n=4.3, dr=ridge(0, .03, 9), dz=lambda ph, v: -.07 * np.cos(np.radians(ph)) * (1 - v) ** 2)
    s.paint(pt.dots(pt.around((1.50, 0), .69, .67, lambda a: 3.575 - .06 * np.cos(np.radians(a)), [-120, -80, -45, -15, 15, 45, 80, 120], 4.3), .026, .018), pt.dots(pt.around(A, .57, .56, 3.19, [-50, 50], 5), .024, .016), pt.dots(pt.around(A, .605, .595, 3.35, [-50, 50], 5), .024, .016))
    s.on('RightLowerArm')
    s.loft([(2.72, .50, .50), (2.95, .51, .51), (3.2, .515, .515), (3.42, .495, .495), (3.50, .30, .30)], 'mail', c=A, n=5)
    # elbow cop with a side fan
    el = lambda ph, v, z: .09 * np.exp(-((ph - 270) / 24) ** 2) * np.sin(np.pi * np.clip((z - 3.0) / .42, 0, 1))
    s.loft([(3.02, .47, .47), (3.005, .53, .53), (3.02, .555, .555), (3.05, .555, .555), (3.065, .54, .54), (3.20, .56, .56), (3.33, .54, .54), (3.35, .555, .555), (3.38, .555, .555), (3.385, .47, .47)], 'steel', c=A, n=4.6, arc=(165, 375), dr=el)
    G = []
    for r, o in ((1, -.02), (1, .02), (.93, .035), (.85, .02), (.5, .055), (.05, .08)):
        G.append([(2.04 + o + .06 * r * r, -.02 + .27 * r * (1 + .10 * np.cos(3 * q)) * np.cos(q), 3.20 + .25 * r * (1 + .10 * np.cos(3 * q)) * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 25)])
    s.grid(G, 'steel', ((2.1, 0, 3.2), (1, 0, 0))); s.disc((2.115, -.02, 3.20), (1, 0, 0), .04, .03, 'iron', 8)
    # vambrace: two shells, scalloped upper edge, straps on the inside
    cut = lambda ph, v: (.10 * np.cos(np.radians(ph)) - .05 * np.abs(np.sin(np.radians(ph))) ** 4) * v ** 3
    s.loft([(2.42, .48, .48), (2.395, .53, .53), (2.41, .565, .565), (2.445, .565, .565), (2.46, .54, .54), (2.62, .545, .545), (2.80, .565, .565), (2.90, .575, .575), (2.915, .60, .60), (2.94, .60, .60), (2.95, .575, .575), (2.94, .50, .50)], 'steel', c=A, n=5, dz=cut, dr=ridge(0, .03, 10))
    for z in (2.56, 2.76): s.loft([(z - .045, .50, .50), (z - .045, .575, .575), (z - .03, .588, .588), (z + .03, .588, .588), (z + .045, .575, .575), (z + .045, .50, .50)], 'leather', c=A, n=5, arc=(35, 145)); s.box((1.40, .592, z), (.055, .02, .06), 'iron', .01); s.disc((1.72, .575, z), (0, 1, 0), .028, .025, 'iron', 8)


def glove(s, steel):
    s.on('RightHand')
    s.loft([(2.115, .03, .03), (2.115, .42, .42), (2.135, .475, .475), (2.20, .50, .50), (2.36, .50, .50), (2.50, .47, .47)], 'leather2', c=(1.472, 0), n=5)
    if steel: s.lame(2.30, 2.46, (.535, .535), (.52, .52), c=(1.472, 0), n=5, bulge=.0, lip=.014, rh=.035, t=.03); s.paint(pt.finger_grooves)
    else: s.loft([(2.36, .46, .46), (2.36, .515, .515), (2.375, .53, .53), (2.46, .53, .53), (2.475, .515, .515), (2.475, .46, .46)], 'leather2', c=(1.472, 0), n=5)


def helm_closed(s):
    """smooth, softly pointed skull with upright sides; face plate narrowing to the chin, upright slots, one nose ridge from brow to chin"""
    s.on('Head'); G = lambda ph, w: np.exp(-(((ph - 90 + 180) % 360 - 180) / w) ** 2)
    keel = lambda ph, v, z: (.035 * G(ph, 7) + .022 * G(ph - 180, 9)) * np.clip((6.0 - z) / .3, 0, 1)
    SK = [(4.36, .55, .59), (4.31, .575, .62), (4.305, .622, .668), (4.325, .638, .684), (4.35, .634, .68), (4.37, .612, .66), (4.6, .628, .682), (4.85, .642, .70), (5.05, .645, .705), (5.22, .628, .69), (5.38, .588, .65), (5.52, .522, .58), (5.64, .435, .485), (5.74, .33, .37), (5.82, .215, .24), (5.875, .11, .125), (5.90, .012, .012)]
    # open at the front: the wearer's own head shows through, so the skull stops above the eyes and nothing lines the inside
    def front(ph): d = np.abs((ph - 90 + 180) % 360 - 180); t = np.clip((84 - d) / 24, 0, 1); return t * t * (3 - 2 * t)
    sz = np.array([r[0] for r in SK]); lift = lambda ph, v: front(ph) * np.maximum(0, 5.25 + (np.interp(v, np.linspace(0, 1, len(SK)), sz) - 4.31) * .06 - np.interp(v, np.linspace(0, 1, len(SK)), sz))
    s.loft(SK, 'steel', n=2.35, dr=lambda ph, v, z: keel(ph, v, z) - .085 * np.clip((100 - np.abs((ph - 90 + 180) % 360 - 180)) / 14, 0, 1) * np.clip((4.74 - z) / .25, 0, 1), dz=lift)
    s.cuts = [(sg * cx, z0, z1, .034) for sg in (-1, 1) for cx, z0, z1 in pt.SLOTS]
    FP = [(4.36, .50, .55), (4.255, .535, .59), (4.24, .580, .635), (4.258, .602, .660), (4.29, .605, .663), (4.31, .588, .645), (4.44, .625, .682), (4.58, .662, .715), (4.72, .685, .738), (4.775, .692, .745), (4.795, .698, .752), (4.81, .714, .768), (4.832, .714, .768), (4.845, .692, .745), (4.83, .64, .69)]
    jut = lambda ph, z: (.105 * G(ph, 30) + .03 * G(ph, 7)) * np.interp(z, [4.24, 4.45, 4.62, 4.88], [.75, 1.0, .95, .45])
    s.loft(FP, 'steel', n=2.35, arc=(-9, 189), dr=lambda ph, v, z: jut(ph, z), dz=lambda ph, v: -.07 * G(ph, 28) * (1 - v) ** 2 + .16 * (1 - v) ** 2 * (1 - G(ph, 62)) - .02 * (1 - G(ph, 50)) * v)
    BD = [(5.225, .60, .66), (5.205, .660, .72), (5.212, .680, .742), (5.235, .684, .746), (5.31, .672, .734), (5.342, .658, .720), (5.355, .636, .698), (5.345, .55, .61)]
    s.loft(BD, 'steel', n=2.35, dr=keel, dz=lambda ph, v: .035 * G(ph - 34, 20) + .035 * G(ph + 34, 20) - .02 * G(ph, 12))
    ys = lambda z: max(np.interp(z, [r[0] for r in SK[5:]], [r[2] for r in SK[5:]]) + .035, np.interp(z, [5.20, 5.35], [.746, .720], 0, 0) + .035, (np.interp(z, [r[0] for r in FP[4:13]], [r[2] for r in FP[4:13]]) + jut(90., z)) if z < 4.85 else 0)
    # nose ridge in two parts, on the brow and on the face plate, so nothing crosses the eyes
    for Z, W in (([5.57, 5.48, 5.39, 5.31, 5.22], [.012, .026, .036, .040, .030]), ([4.815, 4.74, 4.64, 4.52, 4.40, 4.30], [.030, .046, .050, .046, .038, .022])):
        s.strap([(0, ys(z) + (-.012 if z > 5.5 else .006), z) for z in Z], [(w, 0, 0) for w in W], 'steel', .036)
    s.paint(pt.face_slots, pt.dots(pt.around((0, 0), .690, .752, lambda a: 5.276 + .035 * G(a - 34, 20) + .035 * G(a + 34, 20), [18, 38, 58, 122, 142, 162, 200, 235, 270, 305, 340], 2.35), .022, .018), pt.dots(pt.around((0, 0), .688, .742, 4.70, [4, 176], 2.35), .036, .026), pt.dots(pt.around((0, 0), .622, .675, 4.44, [205, 238, 302, 335], 2.35), .022, .014))


def helm_open(s):
    s.on('Head')
    # skull with a face opening: columns sweep round the back, front edge arches over the brow
    zs = np.array([4.44, 4.40, 4.40, 4.42, 4.455, 4.475, 4.62, 4.80, 5.0, 5.20, 5.39, 5.56, 5.71, 5.80, 5.835]); zv = lambda v: np.interp(v, np.linspace(0, 1, 15), zs)
    arch = lambda ph, v: np.exp(-np.abs(((ph - 90 + 180) % 360 - 180) / 48) ** 3.4) * np.maximum(0, 5.235 + (zv(v) - 4.40) * .55 * (zv(v) < 4.6) + (zv(v) >= 4.6) * (.045 + (zv(v) - 4.6) * .06) - zv(v))
    keel = lambda ph, v, z: ridge(90, .035, 8, 5.0)(ph, v, z) + ridge(270, .03, 9)(ph, v, z)
    s.loft([(4.44, .56, .60), (4.40, .60, .64), (4.40, .665, .715), (4.42, .685, .735), (4.455, .68, .73), (4.475, .655, .705), (4.62, .655, .71), (4.80, .665, .72), (5.0, .655, .71), (5.20, .61, .67), (5.39, .51, .565), (5.56, .385, .43), (5.71, .24, .27), (5.80, .12, .135), (5.835, .02, .02)], 'steel', n=2.6, dr=keel, dz=arch)
    # mail curtain from the helm to the shoulders
    s.loft([(4.12, .655, .62), (4.2, .64, .62), (4.32, .625, .635), (4.40, .612, .64), (4.47, .605, .635)], 'mail', n=2.8, dr=lambda ph, v, z: .012 * np.sin(ph * .2))
    s.paint(pt.dots(pt.around((0, 0), .66, .71, 4.52, [185, 215, 245, 295, 325, 355], 2.6), .024, .015), pt.dots([(-.45, .53, 5.10), (-.23, .63, 5.36), (.23, .63, 5.36), (.45, .53, 5.10)], .024, .015))


def arm_mail(s, pauldron=True):
    s.on('RightUpperArm')
    s.loft([(2.98, .50, .50), (3.02, .535, .535), (3.3, .54, .54), (3.6, .545, .545), (3.85, .53, .53), (4.0, .47, .47), (4.08, .40, .40), (4.12, .26, .26), (4.13, .02, .02)], 'mail', c=(1.49, 0), n=5.5, dr=lambda ph, v, z: .010 * np.sin(ph * .13 + z * 5))
    if pauldron:
        s.loft([(3.78, .57, .57), (3.735, .60, .60), (3.73, .64, .635), (3.75, .655, .65), (3.785, .65, .645), (3.80, .625, .62), (3.95, .63, .62), (4.08, .585, .575), (4.19, .49, .48), (4.265, .36, .36), (4.31, .20, .20), (4.325, .02, .02)], 'steel', c=(1.52, 0), n=3.7, dz=lambda ph, v: -.10 * np.cos(np.radians(ph)) * (1 - v) ** 2)
        s.paint(pt.dots(pt.around((1.52, 0), .64, .63, lambda a: 3.835 - .085 * np.cos(np.radians(a)), [-110, -70, -35, 0, 35, 70, 110], 3.7), .024, .016))
    s.on('RightLowerArm')
    s.loft([(2.90, .50, .50), (2.93, .53, .53), (3.2, .535, .535), (3.42, .50, .50), (3.50, .30, .30)], 'mail', c=A, n=5.5)
    s.loft([(2.40, .47, .47), (2.40, .52, .52), (2.43, .54, .54), (2.6, .535, .535), (2.8, .545, .545), (2.96, .56, .56), (2.985, .575, .575), (3.01, .57, .57), (3.01, .50, .50)], 'leather', c=A, n=5, dr=lambda ph, v, z: .006 * np.sin(z * 40 + ph * .05))
    for z in (2.56, 2.80): s.loft([(z - .045, .50, .50), (z - .045, .56, .56), (z - .03, .572, .572), (z + .03, .572, .572), (z + .045, .56, .56), (z + .045, .50, .50)], 'leather2', c=A, n=5); s.box((2.065, .10, z), (.02, .055, .06), 'iron', .01)


def knight():
    s = Suit('knight'); torso(s, 'cloth'); s.on('UpperTorso'); s.paint(pt.stag(0, 3.00, .36), pt.binding)
    belt(s, 'cloth'); skirt(s, 'cloth'); s.paint(pt.binding); legs(s); arm_plate(s); glove(s, True); helm_closed(s); return s


def manatarms():
    s = Suit('manatarms'); torso(s, 'quilt'); belt(s, 'quilt', pouch=True); skirt(s, 'quilt', hem=.78, flare=.85); legs(s, False); arm_mail(s); glove(s, False); helm_open(s); return s


COL = dict(
    knight=dict(steel=(.150, .137, .119), dark=(.020, .018, .015), edge=(.36, .335, .30), iron=(.11, .10, .087), leather=(.048, .023, .014), leather2=(.022, .016, .013), cloth=(.118, .103, .076), ink=(.030, .024, .022), trim=(.045, .030, .022), mail=(.15, .138, .12), gamb=(.095, .066, .045), quilt=(.05, .03, .02)),
    manatarms=dict(steel=(.118, .107, .093), dark=(.017, .015, .013), edge=(.31, .288, .258), iron=(.095, .086, .075), leather=(.040, .025, .018), leather2=(.058, .034, .023), cloth=(.2, .18, .14), ink=(.03, .03, .03), trim=(.03, .02, .015), mail=(.13, .12, .105), gamb=(.045, .036, .030), quilt=(.047, .029, .021)))
SUITS = dict(knight=knight, manatarms=manatarms)
