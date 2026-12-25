"""Harvest: carrot, tomato, long red pepper, vegetable soup (hand items). 2026-12-23. Same kit and style as items_goods.py and items_dango.py.
python items_harvest.py [names] = textures (512 per item)      blender items_harvest.py -- prev|export [names]
prev draws chk_harvest_<name>.jpg: three sides and one view in an R6 arm of 1x2x1 studs, true scale. HOLD = CFrame of the look in the Handle (Onigiri grip; Ramen grip for the soup)."""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
NAMES = ['carrot', 'tomato', 'pepper', 'soup']
R_ = dict(carrot=dict(skin=(0, 0, 512, 256), leaf=(0, 256, 256, 256), stalk=(256, 256, 256, 64), crown=(256, 320, 128, 128)),
          tomato=dict(skin=(0, 0, 512, 352), leaf=(0, 352, 256, 160), stalk=(256, 352, 256, 64), cut=(256, 416, 64, 64)),
          pepper=dict(skin=(0, 0, 512, 256), leaf=(0, 256, 256, 128), stalk=(256, 256, 256, 64), cut=(256, 320, 64, 64)),
          soup=dict(out=(0, 0, 160, 512), rim=(160, 0, 48, 512), broth=(208, 0, 304, 304), slice=(208, 304, 128, 128), side=(336, 304, 128, 64), onion=(336, 368, 96, 96), onside=(432, 368, 64, 96)))
if 'bpy' not in sys.modules and not any('blender' in a.lower() for a in sys.orig_argv[:1]):
    import numpy as np
    from items_kit import Atlas, rgb, mix, step
    tau = 2 * np.pi; pick = [a for a in sys.argv[1:] if a in NAMES] or NAMES; col = lambda c, k: c[..., None] * k
    def green(lo, hi, vein=.25):      # u = base to tip, v = across
        def f(u, v, n): t = np.clip(.5 + .22 * n(20, 8) + .10 * n(4, 4), 0, 1); c = mix(lo, hi, t); mid = np.exp(-((v - .5) / .045) ** 2); ribs = np.clip(np.sin((u * 9 - np.abs(v - .5) * 7) * tau), 0, 1) ** 4; return mix(c, hi * 1.25, mid * .5 + ribs * vein), 0, .62, 1.6 * n(12, 6) - 2.5 * mid - 1.2 * ribs
        return f
    LO, HI = rgb(.165, .275, .095), rgb(.345, .475, .170)
    if 'carrot' in pick:
        A = Atlas('carrot', 512, 31)
        def skin(u, v, n):      # u: shoulder -> tip
            c = mix(rgb(.830, .385, .095), rgb(.905, .500, .165), np.clip(.5 + .30 * n(60, 14) + .08 * n(5, 5), 0, 1)); lines = np.zeros_like(u); q = np.random.default_rng(3)
            for _ in range(95): x, y, w = q.random() ** .85, q.random(), q.uniform(.05, .22); dv = np.abs((v - y + .5) % 1 - .5); lines = np.maximum(lines, np.exp(-((u - x - .006 * np.sin(v * 9 + x * 40)) / .0030) ** 2) * step(-dv, -w, -w * .55) * q.uniform(.45, 1))
            c = mix(c, rgb(.560, .235, .060), lines * .62); c = mix(c, rgb(.480, .400, .130), (1 - step(u, .015, .075)) * .75); c = mix(c, rgb(.900, .600, .290), step(u, .84, 1) * .55); c = c * (1 - .10 * np.clip(n(30, 30) - 1.1, 0, 1))[..., None]; return c, 0, .50 + .04 * n(10, 10), .9 * n(40, 12) - 3.2 * lines
        A.put(R_['carrot']['skin'], skin, .55); A.put(R_['carrot']['leaf'], green(LO, HI), .5); A.put(R_['carrot']['stalk'], lambda u, v, n: (mix(rgb(.50, .60, .28), HI, step(u, .05, .45)) * (.94 + .07 * n(40, 2))[..., None], 0, .58, 1.2 * n(50, 2)), .5)
        A.put(R_['carrot']['crown'], lambda u, v, n: (mix(rgb(.42, .42, .15), rgb(.66, .34, .10), step(np.hypot(u - .5, v - .5), .18, .46)) * (1 + .06 * n(6, 6))[..., None], 0, .65, 1.5 * n(6, 6)), .5); A.save()
    if 'tomato' in pick:
        A = Atlas('tomato', 512, 32)
        def skin(u, v, n):      # u: stem -> bottom
            t = np.clip(.62 + .20 * n(60, 40) + .05 * n(6, 6), 0, 1); c = mix(rgb(.640, .075, .045), rgb(.860, .175, .075), t); st = np.clip(n(70, 5), 0, 2); c = mix(c, rgb(.900, .440, .130), (1 - step(u, .06, .30)) * (.42 + .22 * st)); c = mix(c, rgb(.440, .490, .150), (1 - step(u, .02, .13)) * .70); dots = np.clip(n(2.2, 2.2) - 2.1, 0, 1); c = mix(c, rgb(.930, .520, .240), dots * .5 + .5 * step(u, .975, .995)); return c, 0, .24 + .03 * n(14, 14), .8 * n(50, 50) + .15 * n(4, 4)
        A.put(R_['tomato']['skin'], skin, .4); A.put(R_['tomato']['leaf'], green(LO, HI, .1), .5); A.put(R_['tomato']['stalk'], lambda u, v, n: (mix(LO, HI, np.clip(.6 + .25 * n(30, 3), 0, 1)), 0, .6, n(40, 3)), .5); A.put(R_['tomato']['cut'], lambda u, v, n: (col(.9 + .06 * n(4, 4), rgb(.56, .56, .32)), 0, .75, n(4, 4)), .4); A.save()
    if 'pepper' in pick:
        A = Atlas('pepper', 512, 33)
        def skin(u, v, n):      # u: calyx -> tip
            t = np.clip(.55 + .26 * n(70, 12) + .04 * n(6, 6), 0, 1); c = mix(rgb(.520, .050, .040), rgb(.800, .115, .065), t); c = mix(c, rgb(.340, .025, .030), np.clip(-n(60, 9) - .9, 0, 1) * .5); c = mix(c, rgb(.850, .330, .090), (1 - step(u, .01, .07)) * .55); return c, 0, .22 + .03 * n(20, 10), 2.4 * n(60, 9)
        A.put(R_['pepper']['skin'], skin, .5); A.put(R_['pepper']['leaf'], green(LO, HI, .1), .5); A.put(R_['pepper']['stalk'], lambda u, v, n: (mix(LO * 1.1, HI, np.clip(.55 + .25 * n(40, 3), 0, 1)), 0, .6, 1.4 * n(40, 3)), .5); A.put(R_['pepper']['cut'], lambda u, v, n: (col(.9 + .06 * n(4, 4), rgb(.56, .56, .32)), 0, .75, n(4, 4)), .4); A.save()
    if 'soup' in pick:
        A = Atlas('soup', 512, 34)
        def wood(u, v, n):      # turned bowl: grain runs round (v), rings of the lathe across (u)
            g = np.sin((u * 7 + .30 * n(14, 90)) * tau) * .5 + .5; c = col(.80 + .20 * g + .05 * n(1.4, 50), rgb(.265, .150, .090)); c = mix(c, rgb(.115, .065, .045), np.clip(n(3, 60) - 1.3, 0, 1) * .55 + (1 - step(u, .06, .13)) * .55); return mix(c, rgb(.47, .29, .165), step(u, .95, .99) * .55 + .25 * np.clip(n(16, 24) - 1.5, 0, 1)), 0, .42 + .05 * n(12, 30), 1.4 * g + .5 * n(1.4, 50)
        A.put(R_['soup']['out'], wood, .55); A.put(R_['soup']['rim'], lambda u, v, n: (col(.86 + .08 * n(8, 40) + .04 * n(2, 20), rgb(.330, .190, .110)), 0, .38, .8 * n(4, 40)), .5)
        def broth(u, v, n):
            r = np.hypot(u - .5, v - .5) * 2; cl = np.clip(.5 + .34 * n(46, 46) + .12 * n(14, 14), 0, 1); c = mix(rgb(.545, .300, .105), rgb(.760, .500, .215), cl); c = mix(c, rgb(.350, .180, .070), step(r, .80, .99) * .7); q = np.random.default_rng(8); eye = np.zeros_like(u)
            for _ in range(34): a, k, s = q.random() * tau, q.random() ** .5 * .43, q.uniform(.007, .024); d = np.hypot(u - .5 - k * np.cos(a), v - .5 - k * np.sin(a)); eye = np.maximum(eye, np.exp(-((d - s) / .0035) ** 2) + .35 * (d < s))
            return mix(c, rgb(.930, .720, .340), eye * .55), 0, .14 + .04 * (1 - cl), 1.0 * n(50, 50) + .8 * eye
        A.put(R_['soup']['broth'], broth, .4)
        def slice_(u, v, n):
            x, y = u - .5, v - .5; r = np.hypot(x, y) * 2; a = np.arctan2(y, x); core = .40 + .035 * np.cos(a * 9); c = mix(rgb(.930, .560, .180), rgb(.870, .415, .110), step(r, core - .06, core + .05)); ray = np.clip(np.cos(a * 22 + n(20, 20) * .5), 0, 1) ** 3; c = mix(c, rgb(.960, .660, .300), ray * step(r, .12, .3) * (1 - step(r, .8, .95)) * .35); return mix(c, rgb(.720, .300, .080), step(r, .90, 1) * .6), 0, .40, .35 * n(8, 8) - .8 * np.exp(-((r - core) / .05) ** 2)
        A.put(R_['soup']['slice'], slice_, .5); A.put(R_['soup']['side'], lambda u, v, n: (col(.96 + .05 * n(8, 8), rgb(.820, .385, .100)), 0, .32, n(8, 8)), .4)
        def onion(u, v, n): r = np.hypot(u - .5, v - .5) * 2; c = mix(rgb(.690, .790, .420), rgb(.300, .500, .165), step(r, .55, .92)); return mix(c, rgb(.500, .390, .150), 1 - step(r, .30, .40)), 0, .34, 3 * step(r, .30, .5)
        A.put(R_['soup']['onion'], onion, .5); A.put(R_['soup']['onside'], lambda u, v, n: (col(.95 + .06 * n(12, 3), rgb(.285, .480, .160)), 0, .36, n(12, 3)), .4); A.save()
    print('TEX', pick)
else:
    from items_kit import *
    import bpy
    from mathutils import Matrix, Vector
    a = sys.argv[sys.argv.index('--') + 1:]; pick = [x for x in NAMES if x in a] or NAMES
    g = {}
    V = lambda *p: Vector(p)
    def leaflet(b, p, d, up, L, W, r, th=.012, droop=0.0):
        """small solid leaf: 5 points round, raised middle, 12 triangles"""
        d = d.normalized(); s = d.cross(up).normalized(); n_ = s.cross(d); q = [p, p + d * L * .38 + s * W / 2, p + d * L * .78 + s * W * .34 - n_ * droop * .5, p + d * L - n_ * droop, p + d * L * .78 - s * W * .34 - n_ * droop * .5, p + d * L * .38 - s * W / 2]; t = [(.02, .5), (.38, .95), (.78, .82), (.98, .5), (.78, .18), (.38, .05)]
        for k in (1, -1):
            m = p + d * L * .5 + n_ * (th * k - droop * .2)
            for i in range(6): j = (i + 1) % 6; b.face([q[i], q[j], m][::k], [at(r, *t[i]), at(r, *t[j]), at(r, .5, .5)][::k])
    def carrot():
        """root 1.02 long with a short bunch of cut stalks and feathery leaves; greens at +y, tip at -y"""
        b = B(); q = random.Random(5); n = 16; prof = [(-.52, .006), (-.505, .016), (-.45, .028), (-.36, .048), (-.24, .074), (-.10, .101), (.05, .125), (.19, .145), (.31, .159), (.40, .163), (.455, .150), (.485, .118), (.490, .070)]; rings = []
        for y, r in prof[::-1]:
            bow = .045 * (y / .5) ** 2 * (1 if y < 0 else .25); f = 1 + .018 * math.sin(y * 31) + .012 * math.sin(y * 53 + 1); rings.append([(r * f * (1 + .030 * math.sin(2 * t + y * 5) + .018 * math.sin(3 * t - y * 9)) * math.cos(t) + bow, y, r * f * (1 + .025 * math.sin(2 * t + 1 - y * 6)) * math.sin(t)) for t in [2 * math.pi * j / n for j in range(n)]])
        Y = [p[0] for p in prof[::-1]]; loft(b, rings, g['skin'], us=[(Y[0] - y) / (Y[0] - Y[-1]) for y in Y], cap0=g['crown'])
        for i in range(6):
            t = i * 2.4 + q.uniform(-.2, .2); k = (.022, .040)[i % 2]; o = V(.012 + k * math.cos(t), .480, k * math.sin(t)); lean = q.uniform(.22, .42) if i else .05; d = V(math.cos(t) * lean, 1, math.sin(t) * lean).normalized(); L = q.uniform(.21, .29); e = o + d * L
            tube(b, [o, o + d * L * .5, e], [.019, .015, .010], g['stalk'], n=4, us=[0, .5, 1]); s = d.cross(V(math.sin(t), .1, -math.cos(t))).normalized(); w = d.cross(s)
            leaflet(b, e - d * .02, d + s * .1, s, .15, .070, g['leaf'], droop=.02)
            for h, sd in ((.55, 1), (.62, -1), (.86, 1), (.90, -1)): leaflet(b, o + d * L * h, d * .75 + w * sd * .9, s, q.uniform(.095, .125), .055, g['leaf'], droop=.015)
        return b
    def tomato():
        """flattened round fruit .64 wide, five soft ribs, green calyx and a short stalk; stalk at +y"""
        b = B(); q = random.Random(9); n = 20; rows = 11; rings = []
        for i in range(rows):
            t = math.pi * (.035 + .945 * i / (rows - 1)); r = .32 * math.sin(t) ** .86; y = .262 * math.cos(t) - .050 * math.exp(-(t / .42) ** 2) + .012 * math.exp(-((math.pi - t) / .3) ** 2)
            rings.append([(max(r, .012) * (1 + .030 * math.cos(5 * f + .4) * (.35 + .65 * abs(math.cos(t))) + .018 * math.cos(2 * f)) * math.cos(f) + .010, y + .010 * math.cos(f - 1) * math.sin(t), max(r, .012) * (1 + .030 * math.cos(5 * f + .4) * (.35 + .65 * abs(math.cos(t))) + .018 * math.cos(2 * f)) * math.sin(f)) for f in [2 * math.pi * j / n for j in range(n)]])
        loft(b, rings, g['skin'], us=[i / (rows - 1) for i in range(rows)])
        for i in range(6):
            f = i * math.pi / 3 + q.uniform(-.16, .16); d = V(math.cos(f), 0, math.sin(f)); s = V(-math.sin(f), 0, math.cos(f)); L = q.uniform(.17, .22); pts = [(0, .208, .026), (.32, .226, .038), (.72, .232 + q.uniform(-.004, .008), .024), (1, .222 + q.uniform(.0, .040), .002)]; P = [(d * L * k + V(0, y, 0), w) for k, y, w in pts]
            for k in (1, -1):
                off = V(0, .007 * k, 0)
                for (p, w), (p2, w2), u0, u1 in zip(P, P[1:], (0, .33, .7), (.33, .7, 1)): b.face([p - s * w + off, p2 - s * w2 + off, p2 + s * w2 + off, p + s * w + off][::k], [at(g['leaf'], u0, .1), at(g['leaf'], u1, .3), at(g['leaf'], u1, .7), at(g['leaf'], u0, .9)][::k])
        tube(b, [(0, .195, 0), (.006, .270, .004), (.026, .335, .012)], [.030, .021, .025], g['stalk'], n=6, us=[0, .5, 1], cap1=g['cut']); return b
    def pepper():
        """long red pepper 1.2 with a slight bend and wrinkles, green cap and a curved stalk; stalk at +y, tip at -y"""
        b = B(); n = 12; m = 15; path = []; rad = []
        for i in range(m): k = i / (m - 1); y = .36 - .94 * k; path.append((.115 * math.sin(k * 2.7) - .02 * k, y, .035 * math.sin(k * 5.0))); rad.append((.080 + .028 * math.sin(min(1, k / .28) * math.pi / 2)) * (1 - .30 * k) * max(.03, 1 - max(0, (k - .62) / .38) ** 2.2) * (1 + .035 * math.sin(k * 24) + .02 * math.sin(k * 41)))
        o = B(); tube(o, path, rad, g['skin'], n=n, us=[i / (m - 1) for i in range(m)]); b.add(o, lambda x, y, z: (x * (1 + .10 * math.sin(y * 11)), y, z * (1 - .06 * math.sin(y * 9))))
        cap = [(.084, .335), (.090, .352), (.070, .380), (.030, .405), (.022, .415)]; loft(b, [[((r + (.010 * math.cos(6 * t) if i < 2 else 0)) * math.cos(t), y - (.016 * (1 + math.cos(6 * t)) if i == 0 else 0), (r + (.010 * math.cos(6 * t) if i < 2 else 0)) * math.sin(t)) for t in [2 * math.pi * j / 12 for j in range(12)]] for i, (r, y) in enumerate(cap)], g['leaf'], us=[0, .15, .45, .85, 1])
        tube(b, [(0, .405, 0), (.004, .470, .002), (.022, .540, .006), (.060, .600, .012)], [.022, .019, .018, .024], g['stalk'], n=6, us=[0, .3, .6, 1], cap1=g['cut']); return b
    def soup():
        """dark turned wooden bowl 1.18 wide with broth, five carrot slices and spring onion rings; opening at +y"""
        b = B(); n = 24; q = random.Random(12); at_ = lambda r, y: [(r * math.cos(t), y, r * math.sin(t)) for t in [2 * math.pi * j / n for j in range(n)]]
        loft(b, [at_(r, y) for r, y in ((.24, -.27), (.265, -.265), (.255, -.215), (.40, -.165), (.525, -.03), (.580, .13), (.590, .235))], g['out'], us=[0, .05, .14, .34, .62, .88, 1], cap0=g['out'], capuv=.02); loft(b, [at_(r, y) for r, y in ((.590, .235), (.572, .250), (.548, .240), (.530, .135))], g['rim'], us=[0, .25, .5, 1])
        f = at_(.534, .150); uv = lambda p: at(g['broth'], .5 + p[0] / 1.08, .5 - p[2] / 1.08); b.face(f[::-1], [uv(p) for p in f[::-1]])
        def disc(x, z, r, h, y, k, tilt, turn, top, side):
            o = B(); f = [2 * math.pi * j / k for j in range(k)]; lo = [(r * math.cos(t), -h, r * math.sin(t)) for t in f]; hi = [(r * math.cos(t), 0, r * math.sin(t)) for t in f]
            for j in range(k): i = (j + 1) % k; o.face([lo[j], hi[j], hi[i], lo[i]], [at(side, j / k, 0), at(side, j / k, 1), at(side, (j + 1) / k, 1), at(side, (j + 1) / k, 0)])
            o.face(hi[::-1], [at(top, .5 + .48 * p[0] / r, .5 + .48 * p[2] / r) for p in hi[::-1]]); M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, 'Y') @ Matrix.Rotation(tilt, 4, 'X'); b.add(o, lambda x, y, z: tuple(M @ Vector((x, y, z))))
        for x, z, r, y, tilt, turn in ((-.21, .13, .150, .186, .16, .3), (.03, .25, .135, .192, .20, 2.0), (-.07, -.05, .145, .214, .26, 4.2), (.25, .05, .128, .184, .12, 5.4), (.10, -.27, .138, .186, .18, 1.1)): disc(x, z, r, .055, y, 11, tilt, turn, g['slice'], g['side'])
        for i in range(12): t = i * 2.399 + .5; k = .13 + .29 * (i / 11) ** .6; disc(k * math.cos(t), k * math.sin(t), q.uniform(.034, .046), .035, .176 + (.045 if k < .24 else 0), 7, q.uniform(-.25, .25), t, g['onion'], g['onside'])
        return b
    C = lambda x, y, z, *rot: Matrix.Translation((x, y, z)) @ (Matrix.Rotation(math.radians(rot[1]), 4, rot[0]) if rot else Matrix.Identity(4))
    # look in the Handle, Roblox axes. Holding a tool the R6 arm points forward: arm -y = forward, arm -z = up. Onigiri grip: Handle has the axes of the arm, .1 in front of the fist.
    HOLD = dict(carrot=C(0, -.05, -.18, 'X', -90), tomato=C(0, -.14, -.08, 'X', -90), pepper=C(0, -.02, -.20, 'X', -90), soup=C(0, .10, 0, 'X', 180))
    GRIP = dict(o=Matrix(((1, 0, 0, 0), (0, 0, 1, .1), (0, -1, 0, 0), (0, 0, 0, 1))), soup=Matrix(((0, 0, -1, -.1), (0, -1, 0, .497), (-1, 0, 0, 0), (0, 0, 0, 1))))      # Onigiri and Ramen tool in the game
    def arm_view(o, name):
        """true scale: item in the hand, arm centre at the origin, arm raised as when holding a tool"""
        X = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))      # Roblox -> Blender
        up = Matrix.Rotation(math.pi / 2, 4, 'X'); hand = C(0, -1, 0, 'X', -90) @ GRIP.get(name, GRIP['o']).inverted() @ HOLD[name]; return X @ up @ hand @ X.inverted(), X @ up @ X.inverted()
    def shot(o, name):
        sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.42, .46, .55, 1); bg.inputs[1].default_value = .8
        for e, r, c in ((3.6, (50, 12, 30), (1, .93, .82)), (1.2, (60, 0, 215), (.6, .75, 1))): l = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); l.data.energy = e; l.data.color = c; l.rotation_euler = [math.radians(x) for x in r]; sc.collection.objects.link(l)
        big = max(o.dimensions); S = 1.9 / big
        for i, (rx, rz) in enumerate(((18, -30), (18, 90), (62 if name in ('tomato', 'soup') else 12, 205))): q = o.copy(); sc.collection.objects.link(q); q.matrix_world = Matrix.Translation(((i - 1.5) * 2.4, 0, 0)) @ Matrix.Rotation(math.radians(rx), 4, 'X') @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Scale(S, 4)
        bpy.ops.mesh.primitive_cube_add(size=1); arm = bpy.context.object; arm.scale = (1, 1, 2); mt = bpy.data.materials.new('skin'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.80, .47, .28, 1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .8; arm.data.materials.append(mt); bpy.context.view_layer.update()
        T = Matrix.Translation((3.15, 0, -.1)) @ Matrix.Rotation(math.radians(16), 4, 'X') @ Matrix.Rotation(math.radians(-112), 4, 'Z') @ Matrix.Scale(.86, 4); item, raised = arm_view(o, name); arm.matrix_world = T @ raised @ Matrix.Diagonal((1, 1, 2, 1)); o.matrix_world = T @ item
        me = bpy.data.meshes.new('bk'); me.from_pydata([(-9, 4, -5), (9, 4, -5), (9, 4, 5), (-9, 4, 5)], [], [(0, 1, 2, 3)]); bk = bpy.data.objects.new('bk', me); sc.collection.objects.link(bk); mk = bpy.data.materials.new('bk'); mk.use_nodes = True; mk.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.035, .036, .042, 1); mk.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; me.materials.append(mk)
        c = bpy.data.cameras.new('c'); k = bpy.data.objects.new('c', c); sc.collection.objects.link(k); sc.camera = k; c.type = 'ORTHO'; k.location = (0, -12, 0); k.rotation_euler = (math.pi / 2, 0, 0); c.ortho_scale = 9.6
        sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'JPEG'; sc.render.resolution_x, sc.render.resolution_y = 1600, 420; sc.render.filepath = f'{D}/chk_harvest_{name}.jpg'; bpy.ops.render.render(write_still=True); print('RENDERED', name)
    for name in pick:
        start(); g.clear(); g.update({k: reg(v, 3, 512) for k, v in R_[name].items()}); o = build(name.capitalize(), dict(carrot=carrot, tomato=tomato, pepper=pepper, soup=soup)[name](), material(name), None, angle=60)
        if 'export' in a: export([o], name)
        else: shot(o, name)
