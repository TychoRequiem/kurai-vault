"""Set 3, Dread: blackened spiked plate, horned T-slit helm, torn cape."""
from lib import *
from lib import dots, around

A, L = (1.54, 0), (.52, 0)
SPIKE = lambda h: [(1, -.04), (.92, .02), (.5, h * .45), (.02, h)]


def point(at, d, w=16):
    """pull the lower edge of a plate down (d<0) or up into a point"""
    return lambda ph, v: d * np.maximum(0, 1 - np.abs((ph - at + 180) % 360 - 180) / w) * (1 - v)


# ---------- helm
p = Piece('helm', 'Head')
p.loft([(3.98, .66, .70), (3.92, .71, .755), (4.0, .725, .77), (4.3, .72, .765), (4.62, .73, .78), (4.9, .70, .755), (5.1, .60, .67), (5.27, .44, .50), (5.39, .24, .28), (5.45, .02, .03)], 'dark', n=2.5,
       dr=lambda ph, v, z: ridge(-90, .05, 9)(ph, v, z) + ridge(90, .05, 9)(ph, v, z))
p.loft([(3.94, .775, .84), (4.3, .775, .84), (4.72, .765, .83)], 'void', n=2.5, arc=(-160, -20), cap=0, dr=ridge(-90, .06, 9))
for a, b in ((-172, -99), (-81, -8)):  # cheek plates leave a vertical slit
    side = -90
    p.loft([(3.92, .70, .76), (3.80, .74, .80), (3.80, .80, .89), (3.86, .805, .905), (4.1, .805, .92), (4.34, .81, .93), (4.50, .815, .92), (4.55, .81, .91), (4.55, .74, .82)], 'dark', n=2.5, arc=(a, b),
           dr=lambda ph, v, z: .10 * np.exp(-((ph + 90) / 26) ** 2), dz=lambda ph, v: -.14 * np.exp(-((ph + 90) / 22) ** 2) * (1 - v) + .10 * np.clip((np.abs(ph + 90) - 25) / 55, 0, 1) * v ** 4)
p.loft([(4.68, .72, .79), (4.66, .79, .875), (4.70, .815, .90), (4.76, .81, .895), (4.78, .785, .865), (4.95, .735, .80), (5.08, .65, .72), (5.09, .56, .63)], ['dark', 'brass', 'brass', 'brass', 'dark', 'dark', 'dark'], n=2.5, arc=(-172, -8),
       dr=ridge(-90, .10, 12), dz=lambda ph, v: (-.13 * np.exp(-((ph + 90) / 12) ** 2) + .10 * np.clip((np.abs(ph + 90) - 30) / 50, 0, 1)) * (1 - v) ** 2)
p.lame(3.80, 4.04, (.83, .88), (.74, .79), 'dark', n=2.5, arc=(5, 175), bulge=0)
for sx in (1, -1):
    p.disc((sx * .70, -.05, 4.90), (sx, 0, .35), .20, .10, 'brass', 10)
    t = np.linspace(0, 1, 10)
    hn = np.stack([sx * (.68 + .62 * np.sin(t * 1.9)), -.05 - .42 * t ** 2, 4.92 + .06 * np.sin(t * 3) + 1.0 * t ** 1.9], 1)
    p.tube(hn, [.15, .148, .14, .13, .117, .10, .082, .060, .036, .006], 'bone', 8)


def horn_d(P, o):
    x, y, z = P.T
    c = o['is']('bone')
    r = line((np.hypot(x, z - 4.6) / .075 + .1 * noise(P, 9, 3)) % 1 - .5, .22)
    o['h'] -= .010 * c * r
    o['cav'] = np.maximum(o['cav'], c * r * .5)


def helm_d(P, o):
    x, y, z = P.T
    f = o['is']('dark') * (y < -.3)
    for k in range(4):  # slanted breaths
        d = z - 3.98 - .085 * k - (np.abs(x) - .25) * .35
        m = f * (np.abs(d) < .017) * (np.abs(x) > .22) * (np.abs(x) < .50 - .03 * k)
        o['black'] = np.maximum(o['black'], m)
        o['h'] += f * line(np.abs(d) - .028, .012) * (np.abs(x) > .20) * (np.abs(x) < .52 - .03 * k) * .008


p.details += [horn_d, helm_d]

# ---------- cuirass
p = Piece('cuirass', 'Torso')
kf = lambda ph, v, z: ridge(-90, .10, 9, 2., 3.8)(ph, v, z) + ridge(90, .05, 9, 2., 3.8)(ph, v, z)
T = dict(n=8)
for i in range(3):
    p.lame(2.08 + i * .20, 2.38 + i * .20, (1.045, .68), (1.03, .635), 'dark', dr=kf, dz=point(-90, -.09, 34), **T)
p.loft([(2.70, 1.0, .62), (2.66, 1.0, .62), (2.66, 1.05, .72), (2.71, 1.05, .725), (2.725, 1.03, .70), (3.0, 1.03, .755), (3.3, 1.03, .775), (3.55, 1.03, .745), (3.80, 1.03, .675), (3.94, 1.02, .61), (4.03, .97, .55), (4.07, .75, .48)],
       ['dark', 'brass', 'brass', 'brass'] + ['dark'] * 7, dr=kf, dz=lambda ph, v: point(-90, -.16, 40)(ph, v) * (1 - v) ** 3, **T)
p.lame(3.92, 4.14, (.96, .76), (.82, .68), 'dark', 'brass', n=3.2, bulge=0, dz=lambda ph, v: -.10 * np.exp(-((ph + 90) / 25) ** 2) * (1 - v))
p.lame(4.0, 4.30, (.84, .72), (.86, .82), 'dark', n=2.8, arc=(-20, 200), bulge=-.01)
p.loft([(2.0, 1.0, .60), (1.96, 1.0, .60), (1.96, 1.075, .755), (2.0, 1.085, .765), (2.15, 1.085, .765), (2.18, 1.075, .755), (2.18, 1.0, .62)], 'leather', n=8, dr=ridge(-90, .06, 9))
p.disc((0, -.83, 2.08), (0, -1, 0), .19, .08, 'brass', 8)
p.disc((0, -.90, 2.08), (0, -1, 0), .09, .06, 'dark', 8)


def chest_d(P, o):
    x, y, z = P.T
    c = o['is']('dark') * (z > 2.76) * (z < 3.86) * (np.abs(x) < .88)
    for k in range(4):  # engraved rib chevrons
        g = c * line(z - (2.86 + .21 * k) - np.abs(x) * .55, .022) * (np.abs(x) > .10) * (np.abs(x) < .84 - .06 * k)
        o['h'] -= .022 * g
        o['cav'] = np.maximum(o['cav'], g)
        o['edge'] = np.maximum(o['edge'], c * line(z - (2.895 + .21 * k) - np.abs(x) * .55, .014) * (np.abs(x) > .10) * (np.abs(x) < .84 - .06 * k) * .6)


p.details += [chest_d, dots(around((0, 0), 1.085, .765, 2.07, [-140, -125, -55, -40, 40, 60, 90, 120, 140], 8), .03, .02)]

# ---------- cape and front cloth
def hang(name, sgn, hinge, z0, z1, w0, w1, y0, y1, rag, folds, seed, nu=17, nv=10):
    q = Piece(name, 'Torso', hinge=hinge)
    R = np.random.default_rng(seed)
    cut = -R.uniform(0, rag, nu); cut[1::2] *= .15
    G = []
    for i in range(nv + 1):
        v = i / nv
        row = []
        for j, u in enumerate(np.linspace(-1, 1, nu)):
            y = y0 + (y1 - y0) * v ** .8 + folds * (.3 + v) * (np.sin(u * 10 + seed + .5 * v) * .65 + np.sin(u * 17 + seed * 2 - v) * .35)
            row.append((u * (w0 + (w1 - w0) * v) * sgn, -y * sgn, z0 + (z1 - z0) * v - cut[j] * (v ** 5)))
        G.append(row)
    q.sheet(G, 'cloth', .035 * sgn)
    return q


hang('cape', -1, (0, .80, 3.92), 3.93, .28, .86, 1.16, .84, 1.16, .60, .10, 4, 27, 10)
hang('loincloth', 1, (0, -.80, 2.0), 1.98, .62, .34, .30, .82, .90, .35, .02, 7, 9, 7)

# ---------- arms
p = Piece('pauldron', 'LeftArm', True)
out = lambda k, w=30: (lambda ph, v, z: k * np.exp(-(ph / w) ** 2))
for z0, z1, h0, h1, k in ((2.90, 3.24, .665, .60, .02), (3.12, 3.46, .705, .635, .05), (3.34, 3.72, .75, .67, .09)):
    p.lame(z0, z1, (h0, h0 - .01), (h1, h1), 'dark', c=A, dr=out(k), dz=point(0, -.10, 45))
p.loft([(3.70, .66, .65), (3.60, .68, .67), (3.60, .80, .775), (3.67, .81, .785), (3.69, .785, .76), (3.86, .79, .765), (4.02, .755, .735), (4.16, .66, .65), (4.27, .50, .50), (4.34, .29, .30), (4.36, .02, .02)], ['dark', 'brass', 'brass', 'brass'] + ['dark'] * 6, c=(1.58, 0), n=4,
       dr=lambda ph, v, z: out(.14, 26)(ph, v, z) * (z < 4.1), dz=lambda ph, v: .10 * np.exp(-(ph / 26) ** 2) * (1 - v))
for (x, y, z), d, r, h in (((2.30, 0, 4.02), (.8, 0, .6), .12, .42), ((2.02, -.30, 4.22), (.45, -.35, .85), .10, .32), ((2.02, .30, 4.22), (.45, .35, .85), .10, .32)):
    p.disc((x, y, z), d, r, h, 'edge_steel', 8, SPIKE(h))
p.details.append(dots(around((1.58, 0), .80, .775, 3.645, [-130, -100, -75, -50, 50, 75, 100, 130], 4), .022, .016))

p = Piece('gauntlet', 'LeftArm', True)
p.loft([(2.60, .56, .56), (2.8, .575, .575), (3.12, .57, .57)], 'mail', c=(1.52, 0), n=7)
p.loft([(2.30, .56, .56), (2.24, .595, .595), (2.30, .605, .605), (2.60, .64, .64), (2.78, .69, .69), (2.80, .69, .69), (2.80, .64, .64), (2.60, .59, .59)], ['dark', 'dark', 'dark', 'dark', 'brass', 'brass', 'dark'], c=A, dz=lambda ph, v: .16 * np.maximum(0, 1 - np.abs(ph) / 50) * v ** 2)
p.lame(2.08, 2.34, (.60, .60), (.57, .57), 'dark', c=A, n=6, bulge=.01, dz=point(0, -.05, 60))
p.loft([(1.93, .02, .02), (1.93, .50, .50), (1.96, .56, .56), (2.02, .575, .575), (2.14, .565, .565)], ['leather', 'leather', 'dark', 'dark'], c=A, n=6)
for y in (-.24, 0, .24):
    p.disc((2.11, y, 2.06), (1, 0, 0), .055, .13, 'edge_steel', 6, SPIKE(.13))

# ---------- legs
p = Piece('tasset', 'LeftLeg', True)
p.loft([(1.7, .535, .545), (2.0, .535, .545), (2.2, .50, .50), (2.38, .30, .36)], 'mail', c=L, n=6)
for i, (z0, z1, a, b) in enumerate(((1.30, 1.64, .15, .06), (1.52, 1.84, .10, .03), (1.74, 2.02, .05, .0))):
    p.lame(z0, z1, (.60 + a, .635 + a), (.58 + b, .61 + b), 'dark', 'brass' if i == 0 else None, c=L, arc=(-168, 110), bulge=0, dz=point(-45, -.12, 60))
p = Piece('greave', 'LeftLeg', True)
p.loft([(.95, .565, .565), (1.3, .575, .58), (1.75, .56, .56)], 'mail', c=L, n=7)
p.lame(1.0, 1.36, (.615, .625), (.595, .60), 'dark', c=L, dr=ridge(-90, .03, 12))
p.loft([(.62, .56, .57), (.58, .60, .625), (.62, .615, .64), (.78, .625, .655), (.93, .63, .66), (1.10, .62, .645), (1.18, .605, .625), (1.18, .55, .57)], ['dark', 'dark', 'dark', 'dark', 'dark', 'brass', 'dark'], c=L,
       dr=lambda ph, v, z: .12 * np.exp(-((ph + 90) / 22) ** 2) * np.exp(-((z - .92) / .14) ** 2), dz=lambda ph, v: .14 * np.maximum(0, 1 - np.abs(ph + 90) / 40) * v ** 3 - .10 * np.maximum(0, 1 - np.abs(ph + 90) / 40) * (1 - v) ** 3)
p.disc((.52, -.76, .93), (0, -1, .25), .10, .24, 'edge_steel', 8, SPIKE(.24))
p.loft([(.16, .575, .60), (.24, .60, .635), (.45, .615, .66), (.62, .60, .64), (.70, .575, .60)], 'dark', c=L, dr=ridge(-90, .07, 11))
p.loft([(-.01, .02, .02, 5, 0, -.10), (-.01, .56, .68, 5, 0, -.14), (.03, .60, .77, 3.5, 0, -.17), (.09, .60, .77, 3.5, 0, -.17), (.17, .585, .69, 4, 0, -.11), (.25, .57, .60, 5, 0, -.03), (.30, .55, .56, 5)],
       ['leather', 'leather', 'leather', 'dark', 'dark', 'dark'], c=L, dr=lambda ph, v, z: .10 * np.exp(-((ph + 90) / 12) ** 2) * (z < .2) * (z > .0))
p.lame(.17, .36, (.61, .68), (.585, .61), 'dark', c=L, bulge=0, dz=point(-90, -.05, 40))


def leg_d(P, o):
    x, y, z = P.T
    c = o['is']('dark') * (z < .20)
    g = c * line(((y + .5) / .12) % 1 - .5, .15) * (y < -.45)
    o['h'] -= .016 * g
    o['cav'] = np.maximum(o['cav'], g)


p.details.append(leg_d)
ORDER = ['helm', 'cuirass', 'cape', 'loincloth', 'pauldron', 'gauntlet', 'tasset', 'greave']
RUN = {'cape': 22, 'loincloth': -34}
COL = dict(steel=(.10, .105, .115), edge=(.42, .43, .45), dark=(.040, .041, .046), brass=(.20, .115, .045), leather=(.040, .026, .018), cloth=(.013, .015, .021), mail=(.11, .115, .125), bone=(.17, .135, .095), gold=(.2, .15, .08))
