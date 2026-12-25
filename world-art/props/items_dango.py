"""Dango: skewer with three dumplings (hand model) and a small dish with three skewers (shop counter). 2026-12-23
python items_dango.py = textures (512)      gentle_blender items_dango.py prev | export   -> items_dango.glb, both parts
Skewer stands along y, bare end down. Same kit, style and scale as the onigiri in items_goods.py."""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
R_ = dict(pink=(0, 0, 128, 256), white=(128, 0, 128, 256), green=(256, 0, 128, 256), side=(384, 0, 128, 256), stick=(0, 256, 256, 32), cut=(256, 256, 64, 64), dish=(0, 288, 256, 224))
if 'bpy' not in sys.modules and not any('blender' in a.lower() for a in sys.orig_argv[:1]):
    import numpy as np
    from items_kit import Atlas, rgb, mix, step
    A = Atlas('dango', 512, 14); tau = 2 * np.pi
    def mochi(base, deep):      # u = along the skewer, v = around; steamed rice dough under a thin clear glaze
        def f(u, v, n):
            e = np.abs(u - .5) * 2; big = n(22, 22); c = base * (1 + .022 * big + .010 * n(3, 3))[..., None]
            c = mix(c, deep, step(e, .55, 1) * .55 + .07 * np.clip(n(30, 30), 0, 2)); pool = np.clip(n(16, 26) - 1.0, 0, 1); c = mix(c, deep * 1.04, pool * .22)
            return c, 0, .30 + .05 * n(12, 12) - .08 * pool + .22 * step(e, .75, 1), 2.2 * big + .25 * n(4, 4)
        return f
    A.put(R_['pink'], mochi(rgb(.880, .610, .620), rgb(.720, .405, .410)), .5); A.put(R_['white'], mochi(rgb(.935, .905, .840), rgb(.790, .700, .560)), .5); A.put(R_['green'], mochi(rgb(.560, .625, .395), rgb(.375, .440, .235)), .5)
    A.put(R_['stick'], lambda u, v, n: (mix((.90 + .07 * n(40, 1) + .03 * n(12, 6))[..., None] * rgb(.76, .60, .37), rgb(.40, .26, .14), np.clip(n(30, 2) - 1.3, 0, 1) * .5 + .35 * (1 - step(u, 0, .03))), 0, .62, .8 * n(40, 1)), .5)
    A.put(R_['cut'], lambda u, v, n: ((.80 + .06 * n(3, 3))[..., None] * rgb(.70, .54, .33), 0, .8, .4 * n(3, 3)))
    def glaze(u, v, n, edge):
        c = (.97 + .06 * n(26, 26) + .02 * n(3, 3))[..., None] * rgb(.17, .20, .235); worn = np.clip(n(8, 8) - 1.6, 0, 1); return mix(c, rgb(.42, .29, .19), np.clip(edge + worn * .35, 0, 1)), 0, .30 + .25 * edge + .02 * n(8, 8), .7 * n(20, 20)
    def dish(u, v, n):
        e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); c, m, r, z = glaze(u, v, n, np.exp(-(e / .016) ** 2) * .8); line = np.exp(-((e - .085 - .004 * n(20, 20)) / .011) ** 4) * (.80 + .08 * n(5, 5)); return mix(c, rgb(.80, .74, .62), line), m, r, z
    A.put(R_['dish'], dish, .5); A.put(R_['side'], lambda u, v, n: glaze(u, v, n, (1 - step(u, .10, .22)) * .85 + step(u, .93, 1) * .6), .5)
    A.save(); print('TEX ok')
else:
    from items_kit import *
    g = {k: reg(v, 3, 512) for k, v in R_.items()}
    PITCH, RAD = .292, .176; Y0 = .355      # centre of the lowest dumpling above the middle of the bare stick
    def skewer(b, n, rows, seed, stick=8):
        """n = points around a dumpling, rows = rings; the ends inside the neighbours stay open"""
        q = random.Random(seed); o = B()
        for k, col in enumerate(('green', 'white', 'pink')):
            sx, sz, sy = 1 + q.uniform(-.045, .045), 1 + q.uniform(-.045, .045), 1 + q.uniform(-.03, .03); dx, dz = q.uniform(-.012, .012), q.uniform(-.012, .012); p2, p3 = q.uniform(0, 6.28), q.uniform(0, 6.28); lean = q.uniform(-.07, .07); lo, hi = (4 if k == 0 else 27), (176 if k == 2 else 153); rings = []
            for i in range(rows):
                t = math.radians(lo + (hi - lo) * i / (rows - 1)); r = RAD * max(math.sin(t), .0) ** .88; h = -RAD * .93 * sy * math.cos(t); ring_ = []
                for j in range(n):
                    a = 2 * math.pi * j / n; w = 1 + .022 * math.sin(2 * a + p2 + h * 5) + .016 * math.sin(3 * a + p3 - h * 9); x = max(r, .016) * w * sx * math.cos(a); z = max(r, .016) * w * sz * math.sin(a); ring_.append((x + dx, Y0 + k * PITCH + h + lean * x, z + dz))
                rings.append(ring_)
            loft(o, rings, g[col], us=[(lo + (hi - lo) * i / (rows - 1)) / 180 for i in range(rows)])
        top = Y0 + 2 * PITCH + RAD * .93; tube(o, [(0, -.20, 0), (.004, Y0 - RAD * .80, .002)], [.021, .022], g['stick'], n=stick, us=[0, .6], cap0=g['cut']); tube(o, [(0, top - .03, 0), (.002, top + .045, .002), (.002, top + .075, .002)], [.021, .017, .004], g['stick'], n=stick, us=[.8, .95, 1])
        return b.add(o)
    def dango(): return skewer(B(), 18, 8, 4)
    def plate():
        """oblong dish with a low rim, three skewers side by side, bare ends over the edge; bottom at the lowest point"""
        b = B(); n = 12; S = lambda hx, hz, y: [(x, y, z) for x, z in ring(hx, hz, n, 5, math.pi / n)]; X, Z = .60, .56
        loft(b, [S(X * .80, Z * .80, 0), S(X, Z, .085), S(X * .955, Z * .95, .09)], g['side'], us=[0, .92, 1])
        for a, c in ((S(X * .955, Z * .95, .09), S(X * .80, Z * .80, .042)),):
            uv = lambda p: at(g['dish'], .5 + p[0] / (2 * X), .5 - p[2] / (2 * Z))
            for j in range(n): q = [a[j], a[(j + 1) % n], c[(j + 1) % n], c[j]]; b.face(q, [uv(p) for p in q])
            b.face(c, [uv(p) for p in c])
        for i, (z, turn, dx, seed) in enumerate(((-.345, .05, .02, 7), (.0, -.03, -.03, 11), (.345, .035, .03, 23))):
            o = skewer(B(), 10, 5, seed, stick=4); ca, sa = math.cos(turn), math.sin(turn); roll = i * 2.1; cr, sr = math.cos(roll), math.sin(roll)
            def T(x, y, w, ca=ca, sa=sa, cr=cr, sr=sr, z=z, dx=dx): x, w = x * cr - w * sr, x * sr + w * cr; l = y - .60; return (l * ca - w * sa + dx, .042 + RAD * .97 + x - (l + .1) * .015, l * sa + w * ca + z)
            b.add(o, T)
        return b
    a = sys.argv[sys.argv.index('--') + 1:]; start(); M = material('dango'); O = [build('Dango', dango(), M, None, angle=60), build('DangoPlate', plate(), M, None, angle=50)]
    if 'export' in a: export(O, 'dango')
    else: preview(O, 'chk_item.jpg', cols=4, res=(1600, 860), turns=((15, -30, 0), (10, 150, 0), (65, 25, 0), (30, 60, 0)))
