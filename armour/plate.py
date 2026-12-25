"""Full plate harness for a classic R15 body, written out as Sculta scripts and built by Sculta.

Limb space is in studs: +X right, +Y front, +Z up, origin at the limb centre.
Part names are <Limb>__<material>__<n>, so the packer can merge by limb and material.
"""
import math, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCULTA = os.path.join(HERE, "..", "tools", "sculta-0.4.7", "bin", "sculta.exe")
D = math.pi / 180


def curve(keys):
    """Smooth curve through (x, y) keys, flat outside."""
    xs, ys = np.array([k[0] for k in keys], float), np.array([k[1] for k in keys], float)
    def f(x):
        x = min(max(x, xs[0]), xs[-1])
        i = min(max(int(np.searchsorted(xs, x)) - 1, 0), len(xs) - 2)
        h = xs[i + 1] - xs[i]
        s = (x - xs[i]) / h
        def slope(j):
            if j == 0 or j == len(xs) - 1:
                return 0.0
            return (ys[j + 1] - ys[j - 1]) / (xs[j + 1] - xs[j - 1])
        a, b = slope(i) * h, slope(i + 1) * h
        return float((2*s**3 - 3*s**2 + 1)*ys[i] + (s**3 - 2*s**2 + s)*a + (-2*s**3 + 3*s**2)*ys[i+1] + (s**3 - s**2)*b)
    return f


def smooth(lo, hi, x):
    s = min(max((x - lo) / (hi - lo), 0), 1)
    return s * s * (3 - 2 * s)


def oval(a, b, deg, n=2.4):
    c, s = math.cos(deg * D), math.sin(deg * D)
    return a * math.copysign(abs(c) ** (2 / n), c), b * math.copysign(abs(s) ** (2 / n), s)


class Suit:
    def __init__(self, name):
        self.name, self.parts, self.limb, self.count = name, [], None, 0
        self.outward = {}

    def on(self, limb):
        self.limb = limb

    def emit(self, mat, expr):
        self.count += 1
        self.parts.append(f"{self.limb}__{mat}__{self.count} = {expr}")

    def plate(self, f, nu=20, nv=6, t=0.035, lip=0.02, edges="vV", mat="steel", bump=None, band=0.045):
        """f(u, v) -> point, u around and v along. Edges named in `edges` (u U v V) get a raised rolled border."""
        us = list(np.linspace(0, 1, nu + 1))
        vs = list(np.linspace(0, 1, nv + 1))
        length = np.linalg.norm(np.subtract(f(0.5, 1), f(0.5, 0))) + 1e-6
        width = sum(np.linalg.norm(np.subtract(f(us[i + 1], .5), f(us[i], .5))) for i in range(nu)) + 1e-6
        bv, bu = min(band / length, 0.3), min(band / width, 0.2)
        if lip:
            if "v" in edges: vs += [bv, bv * 1.45]
            if "V" in edges: vs += [1 - bv, 1 - bv * 1.45]
            if "u" in edges: us += [bu, bu * 1.45]
            if "U" in edges: us += [1 - bu, 1 - bu * 1.45]
        def clean(xs):
            out = []
            for x in sorted(xs):
                if not out or x - out[-1] > 0.006:
                    out.append(x)
            out[-1] = 1.0
            return out
        us, vs = clean(us), clean(vs)
        e = 1e-3
        rows = []
        for v in vs:
            row = []
            for u in us:
                p = np.array(f(u, v), float)
                du = np.subtract(f(min(u + e, 1), v), f(max(u - e, 0), v))
                dv = np.subtract(f(u, min(v + e, 1)), f(u, max(v - e, 0)))
                n = np.cross(du, dv)
                m = np.linalg.norm(n)
                n = n / m if m > 1e-9 else np.array([0, 0, 1.0])
                off = bump(u, v) if bump else 0
                if lip:
                    edge = ("v" in edges and v <= bv + 1e-6) or ("V" in edges and v >= 1 - bv - 1e-6) \
                        or ("u" in edges and u <= bu + 1e-6) or ("U" in edges and u >= 1 - bu - 1e-6)
                    if edge: off = lip
                p = p + n * off * self.sign
                row.append("(%.4f,%.4f,%.4f)" % tuple(p))
            rows.append("[" + ",".join(row) + "]")
        self.emit(mat, f"sheet([{','.join(rows)}], t={t})")
        best = {}
        for uu in (.3, .5, .7):
            q = np.array(f(uu, .45), float)
            m = np.cross(np.subtract(f(uu + e, .45), f(uu - e, .45)), np.subtract(f(uu, .45 + e), f(uu, .45 - e)))
            best[uu] = [list(q), list(m / (np.linalg.norm(m) + 1e-12) * self.sign)]
        self.outward[f"{self.limb}__{mat}__{self.count}"] = list(best.values())

    sign = 1

    def tube(self, pts, r, mat):
        self.emit(mat, "tube([%s], r=%.4f)" % (",".join("(%.4f,%.4f,%.4f)" % tuple(p) for p in pts), r))

    def ball(self, p, r, mat="brass", segs=8):
        self.emit(mat, "sphere(%.4f, segs=%d, rings=%d) | move(%.4f,%.4f,%.4f)" % (r, segs, max(segs // 2, 3), *p))

    def rivets(self, f, uvs, r=0.022, mat="brass", out=0.03):
        for u, v in uvs:
            p, e = np.array(f(u, v), float), 1e-3
            n = np.cross(np.subtract(f(min(u+e,1), v), f(max(u-e,0), v)), np.subtract(f(u, min(v+e,1)), f(u, max(v-e,0))))
            n = n / (np.linalg.norm(n) + 1e-9) * self.sign
            self.ball(p + n * out, r, mat, 6)

    def ring(self, a, b, z0, z1, start=0, span=360, n=2.4, **kw):
        """Band around the limb. a(v), b(v) half widths; z0, z1 may depend on the angle."""
        za = z0 if callable(z0) else (lambda th: z0)
        zb = z1 if callable(z1) else (lambda th: z1)
        def f(u, v):
            th = start + span * u
            x, y = oval(a(v) if callable(a) else a, b(v) if callable(b) else b, th, n)
            return x, y, za(th) + (zb(th) - za(th)) * v
        self.plate(f, **kw)
        return f


def lerp(a, b):
    return lambda v: a + (b - a) * v


def harness(name, flutes=True, visor="sallet", breath=5):
    s = Suit(name)
    fl = 1.0 if flutes else 0.0

    # ---------------------------------------------------------------- chest
    s.on("UpperTorso")
    A = curve([(-.8, .84), (-.45, .88), (0, .96), (.4, .97), (.8, .80)])
    BF = curve([(-.8, .56), (-.45, .67), (-.05, .79), (.35, .70), (.8, .48)])
    BB = curve([(-.8, .54), (-.3, .57), (.2, .64), (.5, .60), (.8, .46)])
    neck = curve([(0, .49), (.3, .53), (.47, .67), (.62, .71), (.8, .47), (.97, .08)])
    def chest(extra, zb, zt):
        def f(u, v):
            th = 3 + 174 * u
            x0 = abs(math.cos(th * D))
            lo, hi = zb(x0), zt(x0)
            z = lo + (hi - lo) * v
            x, y = oval(A(z) + extra, BF(z) + extra, th, 2.5)
            y += .055 * max(0, 1 - abs(x) / .2) ** 1.4
            return x, y, z
        return f
    def fan(u, v):
        th = abs(u - .5) * 2
        return -.02 * fl * smooth(.2, .5, v) * (1 - smooth(.8, .93, v)) * smooth(.12, .26, th) * (1 - smooth(.72, .88, th)) * (.5 + .5 * math.cos(th * 34))
    s.plate(chest(0, lambda x: -.62, neck), nu=52, nv=11, bump=fan, lip=.028, edges="V", t=.04)
    plack = lambda x: -.40 + .56 * math.exp(-x / .26)
    pf = chest(.045, lambda x: -.80, plack)
    s.plate(pf, nu=44, nv=7, lip=.02, edges="V", t=.035,
            bump=lambda u, v: -.014 * fl * (1 - smooth(.7, .9, v)) * smooth(.06, .2, abs(u-.5)*2) * (.5 + .5 * math.cos(abs(u-.5) * 60)))
    s.rivets(pf, [(.1, .5), (.9, .5), (.5, .84)], .028)
    def back(extra, zb, zt):
        def f(u, v):
            th = 183 + 174 * u
            x0 = abs(math.cos(th * D))
            z = zb + (zt(x0) - zb) * v
            x, y = oval(A(z) + extra, BB(z) + extra, th, 2.5)
            return x, y + .035 * max(0, 1 - abs(x) / .16), z
        return f
    bneck = curve([(0, .66), (.45, .70), (.62, .70), (.8, .47), (.97, .08)])
    s.plate(back(0, -.5, bneck), nu=34, nv=9, edges="V", lip=.024,
            bump=lambda u, v: -.014 * fl * smooth(.15, .4, v) * (1 - smooth(.75, .92, v)) * (.5 + .5 * math.cos(abs(u-.5) * 46)))
    s.plate(back(.04, -.80, lambda x: -.42 + .3 * math.exp(-x / .3)), nu=26, nv=5, edges="V", lip=.018)
    # shoulder straps with buckles, front to back over the top
    for sx in (-1, 1):
        def strap(u, v, sx=sx):
            w = (u - .5) * .17
            ang = 20 + 140 * v
            return sx * (.62 + w), .55 * math.cos(ang * D), .52 + .30 * math.sin(ang * D)
        s.sign = -1
        s.plate(strap, nu=3, nv=9, t=.03, lip=0, mat="leather")
        s.sign = 1
        s.emit("brass", "box(.22,.05,.15) | cut(box(.13,.2,.08)) | rot(-24,0,0) | move(%.3f,.60,.60)" % (sx * .62))
    # gorget
    s.ring(lerp(.80, .56), lerp(.66, .55), .60, .80, n=2.1, nu=30, nv=3, edges="v", lip=.02)
    s.ring(lerp(.565, .50), lerp(.555, .50), .76, 1.0, n=2.0, nu=28, nv=3, edges="V", lip=.03)
    # mail shirt under everything
    ma, mb = curve([(-.86, .80), (0, .90), (.5, .90), (.68, .72), (.9, .44)]), curve([(-.86, .50), (0, .54), (.5, .50), (.68, .46), (.9, .42)])
    s.ring(lambda v: ma(-.86 + 1.76 * v), lambda v: mb(-.86 + 1.76 * v), -.86, .90, n=2.6, nu=26, nv=9, lip=0, mat="mail", t=.03)

    # ---------------------------------------------------------------- hips
    s.on("LowerTorso")
    for i in range(4):
        z = .27 - .175 * i
        g = .87 + .05 * i
        h = .62 + .045 * i
        cusp = (lambda th, z=z, i=i: z - .235 - (.05 * abs(math.sin(th * D)) ** 6 if i == 3 else 0))
        s.ring(lerp(g + .055, g), lerp(h + .05, h), cusp, z, n=2.5, nu=36, nv=3, edges="v", lip=.018,
               bump=(lambda u, v: -.008 * fl * (.5 + .5 * math.cos(u * 40 * math.pi)) * smooth(.3, .6, v)))
    s.ring(lerp(1.06, 1.0), lerp(.80, .74), lambda th: -.74 + .025 * math.cos(th * 9 * D), -.30, n=2.5, nu=40, nv=5, lip=0, mat="mail", t=.03)
    s.ring(.925, .665, .13, .27, n=2.5, nu=32, nv=2, lip=.0, mat="leather", t=.04)
    s.emit("brass", "box(.27,.06,.23) | cut(box(.17,.2,.13)) | move(0,.735,.2)")
    s.emit("brass", "box(.03,.05,.18) | move(.02,.76,.2)")
    s.tube([(-.13, .74, .16), (-.17, .77, -.05), (-.15, .80, -.28)], .045, "leather")
    s.emit("brass", "box(.1,.07,.09) | move(-.15,.81,-.31)")

    for side, sx in (("Left", -1), ("Right", 1)):
        out = 0 if sx > 0 else 180      # angle that faces away from the body
        def facing(th):
            return .5 + .5 * math.cos((th - out) * D)

        # ------------------------------------------------------------ upper arm
        s.on(side + "UpperArm")
        s.ring(.435, .445, -.60, .50, n=2.2, nu=20, nv=5, lip=0, mat="mail", t=.03)
        def dome(u, v):
            th = out - 180 + 360 * u
            w = facing(th)
            ph = (6 + (48 + 44 * smooth(.1, .75, w) - 6) * (1 - v)) * D
            x = (.65 * math.sin(ph) ** .9) * math.cos(th * D)
            y = (.69 * math.sin(ph) ** .9) * math.sin(th * D)
            return x - sx * .02, y, .03 + .66 * math.cos(ph)
        s.plate(dome, nu=44, nv=9, edges="v", lip=.026, t=.04,
                bump=lambda u, v: -.018 * fl * smooth(.1, .25, v) * (1 - smooth(.6, .85, v)) * (.5 + .5 * math.cos(u * 32 * math.pi)))
        s.ball((-sx * .02, 0, .705), .05, "brass", 10)
        for i in range(3):
            z = .09 - .135 * i
            f = s.ring(lerp(.645 - .035 * i, .615 - .035 * i), lerp(.675 - .035 * i, .645 - .035 * i), z - .175, z, start=out - 118, span=236, nu=22, nv=2, edges="v", lip=.016)
            s.rivets(f, [(.08, .55), (.92, .55)], .024)
        s.ring(lerp(.485, .505), lerp(.495, .515), -.50, -.12, n=2.2, nu=24, nv=4, edges="v", lip=.018,
               bump=lambda u, v: .02 * math.exp(-((u - (0 if sx > 0 else .5)) / .03) ** 2))
        # rondel guarding the armpit
        s.emit("steel", "revolve([(0,.10),(.05,.075),(.08,.045),(.17,.03),(.215,.045),(.235,.03),(.235,0),(0,0)], segs=24) | rot(-90,0,0) | move(%.3f,.66,.13)" % (-sx * .30))
        s.ball((-sx * .30, .76, .13), .035)

        # ------------------------------------------------------------ forearm
        s.on(side + "LowerArm")
        s.ring(.42, .43, -.45, .55, n=2.2, nu=18, nv=4, lip=0, mat="mail", t=.03)
        def elbow(u, v):
            th = 270 - 100 + 200 * u
            k = math.sin(math.pi * v)
            w = max(0, math.cos((th - 270) * D))
            x, y = oval(.47 + .07 * k, .47 + .10 * k + .10 * k * w ** 6, th, 2.1)
            return x, y, .02 + .48 * v
        s.plate(elbow, nu=26, nv=8, edges="vV", lip=.018)
        for z0, z1 in ((.46, .60), (-.08, .06)):
            s.ring(.50, .52, z0, z1, start=175, span=190, n=2.1, nu=16, nv=2, lip=0)
        def wing(cx, cz, ry, rz):
            def f(u, v):
                th = 360 * u
                r = 1 - v
                lobe = 1 + .10 * math.cos(3 * th * D) * r
                return sx * (cx + .07 * r * r - .05 * (1 - r)), math.cos(th * D) * ry * r * lobe - .02, cz + math.sin(th * D) * rz * r * lobe
            return f
        s.sign = sx
        s.plate(wing(.575, .26, .30, .25), nu=24, nv=5, edges="v", lip=.018, t=.03,
                bump=lambda u, v: -.012 * fl * (1 - smooth(.6, .9, v)) * (.5 + .5 * math.cos(u * 20 * math.pi)))
        s.sign = 1
        s.ball((sx * .56, -.02, .26), .045, "brass", 8)
        s.ring(lerp(.425, .485), lerp(.435, .495), -.34, .06, n=2.2, nu=24, nv=4, edges="V", lip=.016)
        s.ring(lerp(.445, .455), lerp(.455, .465), -.20, -.12, n=2.2, nu=20, nv=1, lip=0, mat="leather", t=.03)
        s.ring(lambda v: .43 + .15 * v ** 1.6, lambda v: .44 + .16 * v ** 1.6, -.52, lambda th: -.16 + .15 * facing(th) ** 3, n=2.1, nu=40, nv=6, edges="V", lip=.022,
               bump=lambda u, v: -.012 * fl * smooth(.2, .45, v) * (1 - smooth(.75, .92, v)) * (.5 + .5 * math.cos(u * 28 * math.pi)))

        # ------------------------------------------------------------ gauntlet
        s.on(side + "Hand")
        s.emit("leather", "sphere(1, segs=18, rings=10) | scale(.345,.40,.27) | move(0,0,-.05)")
        s.ring(lerp(.40, .425), lerp(.43, .44), -.02, .17, n=2.2, nu=22, nv=2, edges="V", lip=.014)
        def knuckle(u, v):
            y = -.40 + .80 * u
            al = (62 - 52 * v) * D
            r = .40 + .02 * math.cos(u * 6 * math.pi + math.pi)
            return sx * r * math.cos(-al + 40 * D), y, -.03 + r * math.sin(-al + 40 * D) + .04
        s.sign = -sx
        s.plate(knuckle, nu=16, nv=3, lip=.012, edges="v")
        s.sign = 1
        for i in range(4):
            yc = -.295 + .197 * i
            for a0, a1, rr in ((-14, -62, .365), (-56, -112, .35), (-106, -165, .325)):
                def finger(u, v, a0=a0, a1=a1, yc=yc, rr=rr):
                    al = (a0 + (a1 - a0) * v) * D
                    be = (-85 + 170 * u) * D
                    r = rr + .085 * math.cos(be)
                    return sx * r * math.cos(al), yc + .098 * math.sin(be), -.02 + r * math.sin(al) * .92
                s.sign = sx
                s.plate(finger, nu=6, nv=3, lip=.012, edges="v", t=.025, band=.03)
                s.sign = 1
            s.ball((sx * .455, yc, -.10), .034, "brass", 6)
        s.tube([(sx * .10, .40, .02), (-sx * .10, .47, -.10), (-sx * .28, .42, -.20)], .085, "leather")
        def thumb(u, v):
            be = (-80 + 160 * u) * D
            p = np.array([sx * .10, .40, .02]) * (1 - v) + np.array([-sx * .30, .43, -.21]) * v
            return p[0], p[1] + .115 * math.cos(be) + .05 * math.sin(math.pi * v), p[2] + .115 * math.sin(be)
        s.sign = sx
        s.plate(thumb, nu=6, nv=4, lip=.012, edges="vV", t=.025, band=.03)
        s.sign = 1

        # ------------------------------------------------------------ thigh
        s.on(side + "UpperLeg")
        s.ring(.43, .44, -.62, .60, n=2.2, nu=18, nv=4, lip=0, mat="mail", t=.03)
        ridge = lambda u, v: .03 * math.exp(-((u - .5) / .035) ** 2)
        s.ring(lerp(.465, .495), lerp(.475, .52), -.34, .40, start=-35, span=250, n=2.2, nu=32, nv=6, edges="vV", lip=.018, bump=ridge)
        s.ring(lerp(.485, .485), lerp(.50, .50), -.47, -.30, start=-10, span=200, n=2.2, nu=20, nv=2, edges="v", lip=.014, bump=ridge)
        s.ring(.475, .485, .02, .12, start=205, span=130, n=2.2, nu=10, nv=1, lip=0, mat="leather", t=.03)
        def tasset(u, v):
            th = 22 + 136 * u
            x0 = abs(math.cos(th * D))
            lo = -.02 - .26 * math.exp(-x0 / .34)
            x, y = oval(.53, .69 - .05 * v, th, 2.6)
            return x, y + .05 * max(0, 1 - abs(x) / .16) ** 1.3, lo + (.47 - lo) * v
        s.plate(tasset, nu=36, nv=7, edges="vuU", lip=.022, t=.04,
                bump=lambda u, v: -.016 * fl * smooth(.12, .3, v) * (1 - smooth(.7, .9, v)) * smooth(.12, .25, abs(u-.5)*2) * (.5 + .5 * math.cos(abs(u-.5) * 58)))
        for bx in (-.24, .24):
            s.emit("leather", "box(.11,.035,.30) | move(%.3f,.70,.50)" % bx)
            s.emit("brass", "box(.16,.05,.12) | cut(box(.09,.2,.06)) | move(%.3f,.725,.47)" % bx)

        # ------------------------------------------------------------ shin and knee
        s.on(side + "LowerLeg")
        s.ring(.42, .42, .10, .60, n=2.2, nu=18, nv=2, lip=0, mat="mail", t=.03)
        def knee(u, v):
            th = 90 - 105 + 210 * u
            k = math.sin(math.pi * v)
            w = max(0, math.cos((th - 90) * D))
            x, y = oval(.48 + .055 * k, .48 + .10 * k + .11 * k * w ** 6, th, 2.1)
            return x, y, .16 + .44 * v
        s.plate(knee, nu=28, nv=8, edges="vV", lip=.018)
        s.ring(.505, .525, .08, .20, start=-10, span=200, n=2.1, nu=18, nv=2, lip=0)
        s.sign = sx
        s.plate(wing(.565, .38, .29, .22), nu=24, nv=5, edges="v", lip=.018, t=.03,
                bump=lambda u, v: -.012 * fl * (1 - smooth(.6, .9, v)) * (.5 + .5 * math.cos(u * 20 * math.pi)))
        s.sign = 1
        s.ball((sx * .55, -.02, .38), .045, "brass", 8)
        ga = curve([(-.60, .365), (-.45, .36), (-.1, .45), (.05, .47), (.16, .465)])
        gf = curve([(-.60, .37), (-.45, .36), (-.1, .43), (.16, .47)])
        gb = curve([(-.60, .37), (-.45, .36), (-.12, .50), (.02, .52), (.16, .47)])
        def greave(front):
            def f(u, v):
                th = (0 if front else 180) + 180 * u
                z = -.58 + .74 * v
                x, y = oval(ga(z), gf(z) if front else gb(z), th, 2.15)
                if front: y += .045 * max(0, 1 - abs(x) / .13) ** 1.2
                return x, y, z
            return f
        s.plate(greave(True), nu=26, nv=8, edges="vV", lip=.016)
        s.plate(greave(False), nu=18, nv=8, edges="vV", lip=.016)
        for z in (-.30, -.02):
            s.ball((sx * (ga(z) + .035), 0, z), .035, "brass", 6)
            s.ring(ga(z) + .035, gb(z) + .035, z - .035, z + .035, start=182, span=176, n=2.15, nu=14, nv=1, lip=0, mat="leather", t=.025)

        # ------------------------------------------------------------ sabaton
        s.on(side + "Foot")
        W = curve([(-.5, .30), (-.2, .375), (.15, .40), (.42, .41), (.66, .30), (.95, .05)])
        H = curve([(-.5, .24), (0, .24), (.2, .16), (.45, .05), (.7, -.02), (.95, -.08)])
        cuts = [-.10, .10, .27, .43, .58, .95]
        for i in range(5):
            y0, y1 = cuts[i], cuts[i + 1] + (.05 if i < 4 else 0)
            def lame(u, v, y0=y0, y1=y1, i=i):
                y = y1 + (y0 - y1) * v
                g = .012 * (4 - i) + .016 * (1 - v)
                th = 180 * u
                c, sn = math.cos(th * D), math.sin(th * D)
                w, h = W(y) + g, H(y) + g + .14
                return w * math.copysign(abs(c) ** .85, c), y, -.14 + h * sn ** .8 + .02 * max(0, 1 - abs(c) / .25)
            s.sign = 1
            s.plate(lame, nu=18, nv=3 if i < 4 else 6, edges="v" if i < 4 else "", lip=.014, band=.035)
        def heel(u, v):
            th = 172 + 196 * u
            x, y = oval(.385, .52, th, 2.2)
            return x, y + .02, -.14 + .40 * v
        s.plate(heel, nu=22, nv=3, edges="V", lip=.016)
        outline = [(W(y) + .02, y) for y in np.linspace(-.35, .95, 14)] + [(-W(y) - .02, y) for y in np.linspace(.95, -.35, 14)]
        outline += [(-.25, -.50), (0, -.53), (.25, -.50)]
        s.emit("leather", "extrude2d([%s], -.18, -.12)" % ",".join("(%.4f,%.4f)" % p for p in outline))
        s.tube([(.40, -.05, .06), (.42, -.35, .07), (.20, -.57, .09), (0, -.60, .10), (-.20, -.57, .09), (-.42, -.35, .07), (-.40, -.05, .06)], .026, "brass")
        s.tube([(0, -.60, .10), (0, -.74, .13)], .024, "brass")
        s.emit("brass", "cyl(.075,.02,segs=8,axis=x) | move(0,-.79,.14)")

    # ---------------------------------------------------------------- helmet
    s.on("Head")
    s.emit("dark", "sphere(1, segs=18, rings=10) | scale(.55,.58,.56)")
    s.ring(lerp(.50, .53), lerp(.50, .53), -.62, -.1, n=2.0, nu=20, nv=2, lip=0, mat="mail", t=.03)
    def skull(u, v):
        th = -90 + 360 * u            # seam at the back
        fr = max(0, math.sin(th * D))
        bk = max(0, -math.sin(th * D))
        a, b = .625, .66 + .02 * bk
        t = 1 - v
        c, sn = math.cos(th * D), math.sin(th * D)
        if t < .62:
            ph = 90 * (t / .62) * D
            r = math.sin(ph)
            x, y, z = a * r * c, b * r * sn - .02, .14 + .60 * math.cos(ph)
            k = r
        else:
            q = (t - .62) / .38
            x0, y0 = a * c, b * sn - .02
            rz = .10 * fr ** .5 + (-.24) * (1 - fr) ** 1.0 - .20 * bk ** 1.5
            rx, ry = (a + .03) * c, y0 - .34 * bk ** 2.2 + .02 * fr
            x, y, z = x0 + (rx - x0) * q ** 1.5, y0 + (ry - y0) * q ** 1.7, .14 + (rz - .14) * q
            k = 1
        ridge = .05 * k ** .5 * (math.exp(-((th - 90) / 5.5) ** 2) + math.exp(-(min(abs(th + 90), abs(th - 270)) / 5.5) ** 2))
        n = math.hypot(x, y) + 1e-6
        return x * (1 + ridge * .5 / n), y * (1 + ridge / n), z + ridge * (1 - k) * .8 + (.05 * (1 - k) if t < .62 else 0)
    s.plate(skull, nu=52, nv=16, edges="v", lip=.022, t=.04)
    vis_top = lambda th: .035 - .02 * abs(math.cos(th * D)) ** 3
    def visor_f(u, v):
        th = -6 + 192 * u
        lo, hi = -.33 + .10 * abs(math.cos(th * D)), vis_top(th)
        z = lo + (hi - lo) * v
        x, y = oval(.665, .70 + .04 * math.sin(math.pi * v), th, 2.0)
        return x, y + .11 * max(0, 1 - abs(x) / .42) ** 1.5 * (.55 + .45 * v), z
    s.plate(visor_f, nu=40, nv=7, edges="vV", lip=.024, t=.035)
    for sg in (-1, 1):
        for i in range(breath):
            u = .5 + sg * (.075 + .05 * i)
            p = np.array(visor_f(u, .47 - .03 * i))
            ang = -math.degrees(math.atan2(p[0], p[1]))
            s.emit("dark", "box(.022,.05,.12) | rot(0,0,%.2f) | move(%.4f,%.4f,%.4f)" % (ang, p[0] * 1.032, p[1] * 1.032, p[2]))
        s.emit("steel", "cyl(.085,.05,segs=16,axis=x) | move(%.3f,-.02,.02)" % (sg * .685))
        s.ball((sg * .715, -.02, .02), .042, "brass", 8)
    def bevor(u, v):
        th = -22 + 224 * u
        z = -.80 + .60 * v
        flare = (1 - v) ** 3
        lo = z - .12 * flare * max(0, math.sin(th * D)) ** 3
        x, y = oval(.60 + .10 * flare, .64 + .12 * flare, th, 2.05)
        return x, y + .08 * max(0, 1 - abs(x) / .3) ** 1.4, lo
    s.plate(bevor, nu=34, nv=8, edges="v", lip=.024, t=.035)
    s.rivets(bevor, [(.06, .35), (.94, .35), (.5, .12)], .028)
    return s


def build(suit, preview=True):
    script = os.path.join(HERE, suit.name + ".sculta")
    with open(script, "w") as f:
        f.write("\n".join(suit.parts) + "\n")
    import json
    json.dump(suit.outward, open(os.path.join(HERE, suit.name + ".outward.json"), "w"))
    obj = os.path.join(HERE, suit.name + ".obj")
    r = subprocess.run([SCULTA, "eval", "--scene", "--no-strict", "--out", obj, script], capture_output=True, text=True)
    log = r.stdout + r.stderr
    print(suit.name, "parts", len(suit.parts), "exit", r.returncode)
    if r.returncode:
        print(log[-1500:])
        sys.exit(1)
    return obj


if __name__ == "__main__":
    build(harness("knight_hero"))
