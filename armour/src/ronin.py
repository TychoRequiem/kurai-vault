"""Set 2, Ronin: laced lacquer plates, horned kabuto and half mask."""
from lib import *

A, L = (1.54, 0), (.52, 0)


def lacing(tops, gap=.13, hgt=.10, where=None):
    """paired cords hanging from the top of every plate"""
    def f(P, o):
        x, y, z = P.T
        c = o['is']('lacquer')
        if where is not None:
            c = c * where(P)
        s = np.where(np.abs(x - o['cx']) * o['asp'] > np.abs(y), y, x)
        u = np.abs((s / gap + .5) % 1 - .5) * gap
        k = np.zeros(len(P))
        for t in tops:
            k = np.maximum(k, (z < t) & (z > t - hgt))
        m = c * k * (1 - step(.013, .018, np.abs(u - .021)))
        o['paint_cord'] = np.maximum(o['paint_cord'], m)
        o['h'] += .012 * m
        o['cav'] = np.maximum(o['cav'], c * k * line(np.abs(u - .021) - .022, .010) * .6)
    return f


def frame(cx, asp):
    def f(P, o):
        o['cx'], o['asp'] = cx, asp
    return f


# ---------- kabuto
p = Piece('kabuto', 'Head')
p.loft([(4.52, .70, .74), (4.48, .775, .815), (4.53, .79, .83), (4.58, .785, .825), (4.60, .755, .795), (4.82, .75, .79), (5.02, .69, .73), (5.18, .57, .61), (5.29, .40, .43), (5.35, .20, .22), (5.36, .11, .12)],
       ['brass', 'brass', 'brass', 'brass'] + ['lacquer'] * 6, n=2.3)
p.loft([(5.34, .15, .16), (5.40, .15, .16), (5.42, .11, .12), (5.45, .10, .11), (5.46, .01, .01)], 'brass', n=2.05)
# brow peak
p.loft([(4.46, .74, .80), (4.42, .80, .98), (4.435, .81, 1.0), (4.47, .80, .97), (4.56, .76, .80)], ['lacquer', 'brass', 'brass', 'lacquer'], n=2.5, arc=(-158, -22))
# neck guard: three flaring plates open at the face
for i, (z0, z1, h0, h1) in enumerate(((4.22, 4.54, (.90, .93), (.77, .81)), (4.02, 4.32, (1.0, 1.02), (.86, .89)), (3.86, 4.12, (1.10, 1.10), (.96, .98)))):
    p.lame(z0, z1, h0, h1, 'lacquer', 'brass' if i == 2 else None, n=2.5, arc=(-28 - 0 * i, 208), bulge=.0, lip=.01)
for sx in (1, -1):  # turned-back wings
    p.box((sx * .92, -.50, 4.38), (.13, .025, .15), 'lacquer', .015, rz=sx * 28)
    p.disc((sx * .905, -.535, 4.38), (sx * .47, -.88, 0), .06, .02, 'brass', 8)
    th = np.linspace(0, 1, 9)
    hp = [(sx * (.10 + .52 * np.sin(t * 1.75) + .06 * t), -.90 + .10 * t - .06 * np.sin(t * 3), 4.66 + 1.02 * t ** 1.15) for t in th]
    p.tube(hp, [.05, .055, .058, .056, .052, .046, .038, .026, .006], 'brass', 6)
p.disc((0, -.86, 4.70), (0, -1, .15), .13, .05, 'brass', 12)
# black face recess and the half mask
p.loft([(3.98, .64, .66), (4.3, .655, .675), (4.60, .655, .675)], 'void', n=2.4, cap=0)
nose = lambda ph, v, z: .16 * np.exp(-((ph + 90) / 13) ** 2) * np.exp(-((z - 4.27) / .085) ** 2) + .10 * np.exp(-((ph + 90) / 30) ** 2) * np.exp(-((z - 4.0) / .10) ** 2)
p.loft([(3.86, .60, .62), (3.84, .66, .69), (3.90, .69, .73), (4.0, .70, .74), (4.08, .69, .72), (4.16, .695, .725), (4.27, .70, .73), (4.35, .69, .72), (4.36, .62, .65)], 'dark', n=2.4, arc=(-172, -8), dr=nose)
for z0, z1, r in ((3.76, 3.92, .74), (3.86, 4.0, .71)):
    p.lame(z0, z1, (r, r + .03), (r - .05, r - .03), 'lacquer', n=2.4, arc=(-165, -15), bulge=0)


def kab_d(P, o):
    x, y, z = P.T
    ph = np.degrees(np.arctan2(y, x))
    c = o['is']('lacquer') * (z > 4.61) * (np.hypot(x, y) > .16)
    r = line((ph / 15 + .5) % 1 - .5, .10)
    o['h'] += .016 * c * r
    o['edge'] = np.maximum(o['edge'], c * r * .55)
    m = o['is']('dark')
    # mouth, teeth, cheek lines
    mo = m * (np.abs(z - 4.105) < .038) * (np.abs(x) < .30)
    o['black'] = np.maximum(o['black'], mo * (1 - .0))
    te = mo * (np.abs(z - 4.105) < .032) * (np.abs((x / .062) % 1 - .5) < .40)
    o['paint_bone'] = np.maximum(o['paint_bone'], te)
    o['black'] = o['black'] * (1 - te)
    for k in (.36, .43, .50):
        g = m * line(np.abs(x) - k + (z - 4.1) * .5, .014) * (z > 3.95) * (z < 4.30)
        o['h'] -= .012 * g
        o['cav'] = np.maximum(o['cav'], g)


p.details += [kab_d, frame(0, 1), lacing((4.50, 4.24, 4.04), where=lambda P: P[:, 1] > -.55)]

# ---------- chest
p = Piece('dou', 'Torso')
T = dict(n=8, lip=.008)
tops = []
for i in range(5):
    z0 = 2.06 + i * .235
    b = [.0, .015, .035, .055, .06][i]
    p.lame(z0, z0 + .30, (1.045, .67 + b), (1.03, .625 + b), 'lacquer', **T)
    tops.append(z0 + .235)
p.loft([(3.20, 1.0, .62), (3.20, 1.05, .735), (3.26, 1.05, .74), (3.28, 1.035, .72), (3.55, 1.03, .715), (3.80, 1.03, .665), (3.94, 1.02, .60), (4.03, .97, .54), (4.07, .74, .47)],
       ['brass', 'brass', 'brass'] + ['lacquer'] * 5, n=8)
p.lame(3.93, 4.12, (.92, .70), (.78, .64), 'brass', n=3.2, bulge=0)
for sx in (1, -1):  # shoulder straps
    p.loft([(3.52, .17, .0), (3.52, .17, .0)], 'leather') if False else None
    p.box((sx * .62, -.70, 3.72), (.13, .035, .20), 'dark', .015)
    p.disc((sx * .62, -.74, 3.62), (0, -1, 0), .045, .03, 'brass', 8)
# rope belt with a side knot and two tails
ring = [(1.07 * np.cos(q) / (abs(np.cos(q)) ** 6 + abs(np.sin(q)) ** 6) ** (1 / 6), .735 * np.sin(q) / (abs(np.cos(q)) ** 6 + abs(np.sin(q)) ** 6) ** (1 / 6)) for q in np.arange(20) / 20 * 2 * np.pi]
for z in (2.10, 2.20):
    p.tube([(x, y, z) for x, y in ring], .052, 'cloth2', 6, True)
p.disc((.42, -.80, 2.15), (0, -1, 0), .12, .11, 'cloth2', 8)
for dx, l in ((-.05, .52), (.07, .40)):
    p.tube([(.42 + dx * t * 1.5, -.83 - .05 * t, 2.12 - l * t) for t in np.linspace(0, 1, 5)], [.04, .038, .038, .042, .05], 'cloth2', 6)


def mon(P, o):
    """own crest: three waves inside a ring"""
    x, y, z = P.T
    c = o['is']('lacquer') * (y < -.4) * (z > 3.29)
    X, Z = x / .185, (z - 3.56) / .185
    r = np.hypot(X, Z)
    m = line(r - .92, .13)
    for k in (-.42, 0, .42):
        m = np.maximum(m, line(Z - k - .12 * np.sin(X * 7), .13) * (r < .72))
    o['gold'] = np.maximum(o['gold'], c * m)


p.details += [frame(0, .6), lacing(tops + [], where=lambda P: P[:, 2] < 3.2), mon]

# ---------- arms
p = Piece('sode', 'LeftArm', True)
c = (1.58, 0)
tops = []
for i in range(5):
    z0 = 2.98 + i * .20
    p.lame(z0, z0 + .27, (.70 + .008 * i, .66), (.665 + .008 * i, .635), 'lacquer', 'brass' if i == 0 else None, c=c, n=8, arc=(-118, 118), bulge=.0, lip=.01)
    tops.append(z0 + .20)
p.loft([(3.98, .62, .60), (3.96, .725, .675), (4.02, .73, .68), (4.10, .70, .655), (4.16, .60, .56), (4.18, .30, .30), (4.18, .02, .02)], ['brass', 'brass', 'brass', 'lacquer', 'lacquer', 'lacquer'], c=c, n=6)
p.details += [frame(1.58, 1.), lacing(tops)]

p = Piece('kote', 'LeftArm', True)
puff = lambda ph, v, z: .022 * np.sin(np.radians(ph) * 5 + z * 9) * np.sin(np.pi * v)
p.loft([(2.62, .55, .55), (2.68, .60, .60), (2.95, .635, .63), (3.3, .60, .60), (3.6, .56, .56)], 'cloth', c=(1.52, 0), n=6, dr=puff)
p.loft([(2.16, .55, .55), (2.16, .60, .60), (2.21, .605, .605), (2.225, .59, .59), (2.62, .60, .60), (2.635, .615, .615), (2.68, .615, .615), (2.68, .56, .56)], ['brass', 'brass', 'brass', 'dark', 'brass', 'brass', 'brass'], c=A, n=6)
p.loft([(1.93, .02, .02), (1.93, .50, .50), (1.96, .555, .555), (2.2, .565, .565)], 'leather', c=A, n=6)
p.lame(2.0, 2.2, (.60, .60), (.575, .575), 'dark', c=A, n=6, arc=(-70, 70), bulge=.01)


def splint(z0, z1, cx):
    def f(P, o):
        x, y, z = P.T
        m = o['is']('dark') * (z > z0) * (z < z1)
        s = np.where(np.abs(x - cx) > np.abs(y), y, x - cx)
        u = np.abs((s / .15 + .5) % 1 - .5) * .15
        o['h'] += .018 * m * (1 - step(.040, .050, u))
        o['cav'] = np.maximum(o['cav'], m * line(u - .056, .014))
        o['edge'] = np.maximum(o['edge'], m * line(u - .042, .010) * .7)
    return f


p.details.append(splint(2.25, 2.60, 1.54))

# ---------- legs
p = Piece('kusazuri', 'LeftLeg', True)
arc = (-172, 172)
tops = []
p.loft([(1.7, .535, .545), (2.0, .535, .545), (2.2, .50, .50), (2.38, .30, .36)], 'cloth', c=L, n=6)
for i in range(4):
    z0 = 1.20 + i * .205
    f = .045 * (3 - i)
    p.lame(z0, z0 + .27, (.615 + f, .655 + f), (.58 + f * .9, .615 + f * .9), 'lacquer', 'brass' if i == 0 else None, c=L, arc=arc, bulge=0, lip=.01)
    tops.append(z0 + .205)
p.details += [frame(.52, 1.), lacing(tops)]

p = Piece('suneate', 'LeftLeg', True)
p.loft([(.66, .56, .56), (.72, .60, .60), (.90, .63, .635), (1.2, .605, .61), (1.6, .56, .56)], 'cloth', c=L, n=6, dr=puff)
p.loft([(.16, .56, .57), (.22, .575, .585), (.70, .575, .585)], 'cloth', c=L, n=6)
p.loft([(.20, .56, .57), (.20, .615, .64), (.245, .62, .645), (.26, .605, .63), (.70, .61, .635), (.80, .625, .655), (.86, .62, .65), (.88, .56, .58)], ['brass', 'brass', 'brass', 'dark', 'dark', 'brass', 'brass'], c=L, arc=(-178, -2), n=6, dr=ridge(-90, .03, 14))
p.loft([(-.01, .02, .02, 5, 0, -.08), (-.01, .565, .63, 5, 0, -.10), (.05, .60, .69, 4, 0, -.11), (.13, .585, .66, 4, 0, -.09), (.21, .565, .58, 5, 0, -.01), (.26, .55, .56, 5)], 'leather', c=L)


def leg_d(P, o):
    x, y, z = P.T
    for zz in (.36, .56):
        s_ = o['is']('cloth') * (y > -.05) * (np.abs(z - zz) < .035)
        o['leatherize'] = np.maximum(o['leatherize'], s_)
        o['h'] += .014 * s_
    g = o['is']('leather') * line(x - .52, .016) * (y < -.4) * (z > .06)   # split toe
    o['h'] -= .03 * g
    o['cav'] = np.maximum(o['cav'], g)


p.details += [splint(.28, .66, .52), leg_d]

ORDER = ['kabuto', 'dou', 'sode', 'kote', 'kusazuri', 'suneate']
RUN = {}
COL = dict(steel=(.16, .17, .19), edge=(.50, .50, .50), dark=(.075, .078, .085), brass=(.36, .22, .075), leather=(.060, .036, .022), cloth=(.016, .024, .050), cloth2=(.50, .43, .31),
           lacquer=(.013, .012, .014), cord=(.36, .040, .014), gold=(.48, .30, .10), mail=(.17, .18, .20))
