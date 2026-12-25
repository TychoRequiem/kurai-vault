"""Set 1, Warden: heavy closed-helm plate with a war-cloth."""
from lib import *

A, L = (1.54, 0), (.52, 0)


# ---------- helm
p = Piece('helm', 'Head')
keel = lambda ph, v, z: ridge(-90, .035, 9)(ph, v, z) + ridge(90, .035, 9)(ph, v, z)
p.loft([(3.98, .66, .70), (3.93, .70, .75), (4.0, .725, .775), (4.3, .715, .765), (4.62, .73, .785), (4.9, .71, .77), (5.1, .62, .69), (5.25, .47, .54), (5.345, .27, .33), (5.38, .02, .03)],
       'steel', n=2.5, dr=keel)
# comb along the crown
cr = [(0, y, z) for y, z in ((-.70, 4.96), (-.665, 5.10), (-.54, 5.235), (-.35, 5.345), (-.15, 5.405), (.10, 5.405), (.35, 5.345), (.54, 5.235), (.665, 5.10), (.745, 4.90), (.75, 4.66))]
p.tube(cr, [.025, .04, .05, .055, .058, .058, .058, .055, .05, .04, .025], 'steel', 6)
p.loft([(4.50, .75, .80), (4.60, .755, .81), (4.72, .75, .80)], 'void', n=2.5, arc=(-172, -8), cap=0, dr=ridge(-90, .05, 9))
snout = lambda ph, v, z: .30 * np.exp(-((ph + 90) / 30) ** 2) * np.exp(-((z - 4.42) / .22) ** 2) + ridge(-90, .035, 9)(ph, v, z)
VA = (-170, -10)
p.loft([(4.06, .70, .74), (3.98, .70, .74), (3.96, .775, .83), (4.02, .78, .835), (4.18, .765, .82), (4.36, .775, .835), (4.50, .785, .845), (4.545, .795, .855), (4.56, .78, .84), (4.55, .70, .76)],
       'steel', n=2.5, arc=VA, dr=snout, dz=lambda ph, v: -.05 * np.exp(-((ph + 90) / 30) ** 2) * (1 - v))
p.loft([(4.68, .70, .76), (4.655, .775, .835), (4.67, .80, .86), (4.73, .80, .86), (4.75, .775, .835), (4.92, .745, .81), (5.02, .69, .755), (5.03, .62, .68)],
       'steel', n=2.5, arc=VA, dr=ridge(-90, .05, 11))
for z0, z1, h0, h1 in ((3.80, 4.02, (.80, .86), (.745, .80)),):
    p.lame(z0, z1, h0, h1, n=2.5, arc=(5, 175), bulge=.0)
for sx in (1, -1):
    p.disc((sx * .775, -.10, 4.62), (sx, 0, 0), .115, .06, 'steel', 12)
    p.disc((sx * .83, -.10, 4.62), (sx, 0, 0), .045, .03, 'brass', 8)


def helm_d(P, o):
    x, y, z = P.T
    front = y < -.35
    # breaths: staggered holes on both cheeks
    row = np.round((z - 4.02) / .085)
    ox = np.abs(x) - .06 * (row % 2) * .5
    col = np.round((ox - .20) / .085)
    d = np.hypot(ox - .20 - col * .085, z - 4.02 - row * .085)
    ok = front & (row >= 1) & (row <= 4) & (col >= 0) & (col <= 4 - np.abs(row - 2.5) * .6)
    hole = ok * (1 - step(.020, .026, d))
    o['black'] = np.maximum(o['black'], hole)
    o['h'] += -.03 * hole + ok * .006 * line(d - .033, .012)


p.details += [helm_d, dots(around((0, 0), .80, .86, 4.70, [-165, -140, -115, -65, -40, -15], 2.5), .022, .014), dots(around((0, 0), .82, .88, 3.83, [15, 50, 90, 130, 165], 2.5), .022, .014)]

# ---------- cuirass
p = Piece('cuirass', 'Torso')
kf = ridge(-90, .045, 9, 2.0, 3.86)
kb = ridge(90, -.03, 11, 2.2, 3.8)
T = dict(n=8)
p.lame(2.12, 2.42, (1.04, .665), (1.03, .63), dr=kf, **T)
p.lame(2.34, 2.66, (1.04, .665), (1.03, .64), dr=kf, **T)
p.loft([(2.62, 1.0, .60), (2.56, 1.0, .60), (2.56, 1.05, .70), (2.62, 1.05, .70), (2.635, 1.03, .675), (2.9, 1.03, .73), (3.2, 1.03, .755), (3.5, 1.03, .735), (3.78, 1.03, .675), (3.93, 1.02, .61), (4.03, .97, .55), (4.07, .75, .48)],
       'steel', dr=lambda ph, v, z: kf(ph, v, z) + kb(ph, v, z), **T)
# raised neck roll and gorget
p.lame(3.92, 4.10, (.93, .72), (.80, .66), n=3.2, bulge=.01, lip=.02)
p.lame(4.02, 4.24, (.80, .70), (.765, .74), n=2.8, bulge=-.01, lip=.015, t=.05)
# belt
p.loft([(2.02, 1.0, .60), (1.98, 1.0, .60), (1.98, 1.075, .725), (2.0, 1.085, .735), (2.17, 1.085, .735), (2.19, 1.075, .725), (2.19, 1.0, .62)], 'leather', n=8)
p.box((-.62, -.755, 2.085), (.12, .035, .125), 'brass', .015)
p.box((-.62, -.785, 2.085), (.022, .02, .105), 'steel', .008)
p.box((.66, -.79, 1.99), (.17, .09, .17), 'leather', .03)
p.box((.66, -.80, 2.08), (.18, .10, .07), 'leather', .025)
p.box((.66, -.90, 2.02), (.03, .015, .035), 'brass', .008)
# war-cloth over the chest and back
for a, flip in ((-90, 1), (90, -1)):
    p.loft([(2.10, 1.03, .705), (2.3, 1.03, .715), (2.55, 1.03, .735), (2.9, 1.03, .765), (3.2, 1.03, .79), (3.5, 1.03, .77), (3.74, 1.03, .715), (3.88, 1.02, .665), (3.98, .98, .60)],
           'cloth', n=8, arc=(a - 25, a + 25), cap=.05, dr=lambda ph, v, z, a=a: .028 * np.exp(-((ph - a) / 9) ** 2) * (a < 0) + .006 * np.sin(ph * .55 + z * 2))


def cloth_pat(P, o, w=.47):
    x, y, z = P.T
    c = o['is']('cloth')
    e = np.abs(x)
    b = np.maximum(line(e - w * .86, .016), line(e - w * .68, .016))
    zz = (z / .145) % 1 - .5
    dia = np.abs(e - w * .77) / .026 + np.abs(zz) * .145 / .042
    b = np.maximum(b, 1 - step(.8, 1.1, dia))
    o['gold'] = np.maximum(o['gold'], c * b)
    o['h'] += c * b * .004


def crest(z0, s):
    """own emblem: watch-tower flame, a split diamond over three bars"""
    def f(P, o):
        x, y, z = P.T
        c = o['is']('cloth') * (y < 0)
        X, Z = np.abs(x) / s, (z - z0) / s
        d = X / .52 + np.abs(Z - .35) / .85
        m = (1 - step(.94, 1.0, d)) * step(.60, .66, d)
        m = np.maximum(m, (1 - step(.28, .34, d)))
        for k in range(3):
            m = np.maximum(m, (1 - step(.045, .07, np.abs(Z + .66 + .2 * k))) * (1 - step(.50 - .13 * k, .53 - .13 * k, X)))
        o['gold'] = np.maximum(o['gold'], c * m)
        o['h'] += c * m * .004
    return f


p.details += [cloth_pat, crest(3.22, .27), dots([(s * .80, -.70, z) for s in (1, -1) for z in (2.59,)] + around((0, 0), 1.06, .69, 2.15, [-128, -52, 52, 128], 8), .026, .016)]


def belt_d(P, o):
    x, y, z = P.T
    c = o['is']('leather') * (np.abs(z - 2.085) < .12)
    st = np.maximum(line(z - 2.15, .012), line(z - 2.02, .012)) * (((x + y) * 14 % 1) > .35)
    o['h'] += c * st * .006
    o['stitch'] = np.maximum(o['stitch'], c * st)


p.details.append(belt_d)

for nm, sgn in (('warcloth_F', 1), ('warcloth_B', -1)):
    q = Piece(nm, 'Torso', hinge=(0, -.70 * sgn, 2.05))
    G = []
    for i, z in enumerate(np.linspace(2.06, .72, 8)):
        v = i / 7
        row = []
        for u in np.linspace(-1, 1, 11):
            w = .47 + .05 * v
            y = -.755 - .10 * min(1, v * 3.2) - .02 * v - .025 * v * np.sin(u * 5.2 + .6) - .02 * v * np.sin(u * 11)
            hem = (-.16 * (1 - abs(u)) + .03 * np.sin(u * 23)) * v ** 6
            row.append((u * w * sgn, y * sgn, z + hem))
        G.append(row)
    if sgn > 0:
        q.sheet(G, 'cloth')
    else:
        q.sheet(np.array(G), 'cloth', -.035)
    q.details.append(cloth_pat)

# ---------- arms
p = Piece('pauldron', 'LeftArm', True)
p.lame(2.94, 3.24, (.655, .65), (.59, .59), c=A)
p.lame(3.14, 3.44, (.69, .68), (.62, .62), c=A)
p.lame(3.34, 3.66, (.725, .71), (.65, .64), c=A)
p.loft([(3.62, .64, .63), (3.54, .64, .63), (3.54, .775, .755), (3.60, .78, .76), (3.615, .755, .735), (3.80, .775, .75), (3.98, .75, .73), (4.13, .67, .655), (4.25, .52, .52), (4.325, .31, .32), (4.35, .02, .02)], 'steel', c=(1.57, 0), n=4,
       dr=ridge(0, .03, 9))
p.details.append(dots(around((1.57, 0), .785, .765, 3.57, [-135, -100, -70, -45, -20, 20, 45, 70, 100, 135], 4), .024, .016))
for z, h in ((3.0, .655), (3.2, .69), (3.40, .725)):
    p.details.append(dots(around(A, h, h - .01, z, [-45, 45]), .022, .015))

p = Piece('gauntlet', 'LeftArm', True)
p.loft([(2.60, .56, .56), (2.8, .575, .575), (3.12, .57, .57)], 'mail', c=(1.52, 0), n=7)
p.lame(2.60, 2.90, (.60, .60), (.605, .605), c=A, bulge=.03, dr=lambda ph, v, z: ridge(0, .06, 22)(ph, v, z))
p.loft([(2.26, .55, .55, 6), (2.28, .575, .575, 6), (2.45, .59, .59, 6), (2.66, .59, .59, 6)], 'steel', c=A)
p.loft([(2.50, .60, .60), (2.64, .665, .665), (2.68, .672, .672), (2.68, .645, .645), (2.42, .60, .60), (2.30, .595, .595), (2.24, .60, .60), (2.24, .56, .56)][::-1], 'steel', c=A, n=5, dz=lambda ph, v: .05 * np.exp(-(ph / 40) ** 2) * (1 - v))
p.lame(2.10, 2.32, (.585, .585), (.57, .57), c=A, n=6, bulge=.01, lip=.014, rh=.04)
p.loft([(1.93, .02, .02), (1.93, .50, .50), (1.96, .56, .56), (2.02, .575, .575), (2.14, .565, .565)], ['leather', 'leather', 'steel', 'steel'], c=A, n=6)
p.disc((2.19, 0, 2.77), (1, 0, 0), .13, .06, 'steel', 10)


def gaunt_d(P, o):
    x, y, z = P.T
    c = o['is']('steel') * (z < 2.13)
    g = c * line((y * 4 + .5) % 1 - .5, .10) * (np.abs(y) < .5)
    o['h'] -= .02 * g
    o['cav'] = np.maximum(o['cav'], g)


p.details += [gaunt_d, dots(around(A, .672, .672, 2.60, [-120, -60, -20, 20, 60, 120]), .02, .014)]

# ---------- legs
p = Piece('tasset', 'LeftLeg', True)
arc = (-165, 100)
p.loft([(1.7, .535, .545), (2.0, .535, .545), (2.2, .50, .50), (2.38, .30, .36)], 'mail', c=L, n=6)
p.lame(1.36, 1.68, (.70, .755), (.615, .65), c=L, arc=arc, dz=lambda ph, v: -.05 * np.exp(-((ph + 60) / 40) ** 2) * (1 - v))
p.lame(1.56, 1.86, (.665, .72), (.60, .645), c=L, arc=arc)
p.lame(1.76, 2.02, (.63, .685), (.585, .63), c=L, arc=arc)
for z, h in ((1.42, (.695, .75)), (1.62, (.66, .715)), (1.82, (.63, .685))):
    p.details.append(dots(around(L, *h, z, [-140, -50, 40]), .022, .015))

p = Piece('greave', 'LeftLeg', True)
p.loft([(.95, .565, .565), (1.3, .575, .58), (1.75, .56, .56)], 'mail', c=L, n=7)
p.lame(.98, 1.36, (.605, .61), (.595, .60), c=L, dr=ridge(-90, .02, 12))
p.lame(.62, .84, (.60, .62), (.58, .60), c=L, dr=ridge(-90, .03, 14), bulge=.0)
knee = lambda ph, v, z: .13 * np.exp(-((ph + 90) / 24) ** 2) * np.exp(-((z - .93) / .13) ** 2)
p.loft([(.80, .55, .56), (.74, .56, .57), (.75, .605, .63), (.80, .615, .64), (.93, .62, .645), (1.06, .615, .64), (1.11, .605, .63), (1.12, .55, .57)], 'steel', c=L, dr=knee)
p.disc((1.13, -.05, .93), (1, 0, 0), .15, .07, 'steel', 10)
p.disc((1.19, -.05, .93), (1, 0, 0), .05, .035, 'brass', 8)
p.loft([(.16, .575, .60), (.24, .575, .60), (.45, .60, .635), (.62, .595, .63), (.70, .575, .60)], 'steel', c=L)
p.loft([(.20, .575, .60), (.20, .615, .67), (.24, .62, .675), (.45, .63, .70), (.62, .62, .69), (.66, .575, .62)], 'steel', c=L, arc=(-178, -2), dr=ridge(-90, .06, 13))
# sabaton
p.loft([(-.01, .02, .02, 5, 0, -.10), (-.01, .56, .66, 5, 0, -.12), (.03, .60, .74, 4, 0, -.14), (.09, .60, .74, 4, 0, -.14), (.17, .585, .68, 4, 0, -.10), (.25, .57, .60, 5, 0, -.03), (.30, .55, .56, 5)],
       ['leather', 'leather', 'leather', 'steel', 'steel', 'steel'], c=L)
p.lame(.17, .36, (.60, .66), (.585, .61), c=L, bulge=.0, lip=.014, rh=.04)


def leg_d(P, o):
    x, y, z = P.T
    c = o['is']('steel') * (z < .20)
    g = c * line(((y + .5) / .11) % 1 - .5, .16) * (y < -.45)
    o['h'] -= .016 * g
    o['cav'] = np.maximum(o['cav'], g)
    for zz in (.34, .56):  # leather straps at the calf
        s_ = o['is']('steel') * (y > -.02) * (np.abs(z - zz) < .038)
        o['leatherize'] = np.maximum(o['leatherize'], s_)
        o['h'] += .012 * s_


p.details.append(leg_d)

ORDER = ['helm', 'cuirass', 'warcloth_F', 'warcloth_B', 'pauldron', 'gauntlet', 'tasset', 'greave']
COL = dict(steel=(.155, .168, .19), edge=(.50, .52, .55), brass=(.42, .27, .10), leather=(.085, .045, .024), cloth=(.085, .008, .009), mail=(.17, .18, .20), gold=(.33, .25, .13))

RUN = {'warcloth_F': -34, 'warcloth_B': 34}
