"""Mist photo round: trade counter, bench, sign, stands, furled sail, brazier, dried fish, dango, scarf, mat. Own design.
Uses the shapes, painted shaders and bake of smelter.py. 1 unit = 1 stud, floor z=0.
tools\\heavy.ps1 blender world-art\\mist\\photoround.py <log> <size wood> <size soft> <samples> <draft|final> [set,set]
-> world-art/mist/photoround/{wood,soft}_{color,normal,roughness}.png, *.glb, all.glb, view_*.jpg, info.json"""
import os, sys
_W = os.path.dirname(os.path.abspath(__file__)); _S = open(_W + '/smelter.py', encoding='utf8').read()
_a, _b = _S.index('# ---------------------------------------------------------------- the round'), _S.index('# ---------------------------------------------------------------- shaders')
_c = _S.index('sc = bpy.context.scene\n')
_sh = _S[_b:_c].replace("if furn or kind == 'iron':", "if False:")
NEW = '''    elif kind in ('plank', 'green'):
        a_, b_ = ((.37, .30, .225), (.53, .44, .335)) if kind == 'plank' else ((.165, .27, .245), (.235, .355, .32))
        c = s.mix(lin(a_), lin(b_), t); gr = s.noise(P, 6., 5, .62, (.08, 1, 1), .7); gf_ = s.noise(P, 24., 3, .6, (.05, 1, 1)); c = s.mix(c, lin((.63, .56, .45) if kind == 'plank' else (.37, .47, .43)), s.step(gr, .53, .70, 0, .5)); c = s.mix(c, lin((.17, .125, .09) if kind == 'plank' else (.07, .11, .10)), s.step(gr, .46, .32, 0, .75)); c = s.mix(c, lin((.15, .12, .09)), s.step(gf_, .43, .30, 0, .45))
        h = s.add(s.mul(gr, .5), s.mul(gf_, .22)); bst = .4; rough = .76; hi = lin((.72, .64, .51) if kind == 'plank' else (.46, .53, .48)); hs = .65; inkc = lin((.06, .05, .045))
    elif kind in ('canvas', 'indigo', 'white'):
        a_, b_ = {'canvas': ((.66, .625, .53), (.79, .76, .67)), 'indigo': ((.105, .19, .245), (.165, .275, .335)), 'white': ((.80, .80, .775), (.90, .90, .88))}[kind]
        c = s.mix(lin(a_), lin(b_), s.step(n1, .32, .68)); c = s.mix(c, lin(tuple(q * .72 for q in a_)), s.step(s.noise(P, 1.7, 5, .65), .55, .72, 0, .55)); w1 = s.noise(P, 34., 1, .4, (1, .05, .05)); w2 = s.noise(P, 34., 1, .4, (.05, 1, 1)); wv_ = s.add(w1, w2); c = s.mix(c, (0, 0, 0), s.step(wv_, 1.0, .72, 0, .22))
        h = s.add(s.mul(n2, .35), s.mul(wv_, .22)); bst = .35; rough = .92; hi = lin(tuple(min(1, q * 1.18) for q in b_)); hs = .45; inkc = lin(tuple(q * .28 for q in a_))
    elif kind == 'dango':
        c = s.mix(lin((.80, .47, .50)), lin((.90, .86, .76)), s.step(t, .32, .34)); c = s.mix(c, lin((.50, .61, .35)), s.step(t, .65, .67)); c = s.mix(c, lin((.52, .29, .12)), s.mul(s.step(up, .1, .8), s.step(n2, .42, .56), .55)); h = n2; bst = .12; rough = .34; hi = lin((.95, .9, .82)); hs = .15; inkc = lin((.30, .2, .14))
    elif kind == 'glaze': c = s.mix(lin((.15, .25, .30)), lin((.24, .36, .40)), n1); c = s.mix(c, lin((.60, .63, .59)), s.step(n2, .60, .72, 0, .5)); h = n1; bst = .15; rough = .3; hi = lin((.56, .44, .32)); hs = .9; inkc = lin((.05, .07, .08))
    elif kind == 'bronze':
        c = s.mix(lin((.25, .195, .125)), lin((.42, .325, .19)), s.step(n1, .3, .7)); ve = s.mul(s.step(n2, .50, .66), s.step(occ, 1., .6, .35, 1.)); c = s.mix(c, lin((.25, .41, .36)), s.mul(ve, .75)); h = s.add(s.mul(s.voro(P, 7.), .3), s.mul(n2, .2)); bst = .22; rough = s.add(.42, s.mul(ve, .4)); hi = lin((.70, .57, .34)); hs = .8; inkc = lin((.05, .045, .035))
    elif kind == 'char': c = s.mix(lin((.035, .034, .036)), lin((.115, .11, .108)), s.step(s.voro(P, 6., 'DISTANCE_TO_EDGE'), .02, .12)); c = s.mix(c, lin((.42, .42, .41)), s.step(n2, .60, .72, 0, .55)); h = s.voro(P, 6.); bst = .6; rough = .95; hi = lin((.33, .33, .33)); hs = .5; inkc = lin((.015, .015, .015))
    elif kind == 'fish':
        c = s.mix(lin((.60, .52, .40)), lin((.74, .68, .55)), s.step(n1, .35, .65)); bk = s.step(s.add(x, s.mul(s.sub(n2, .5), .10)), .06, .24); c = s.mix(c, lin((.205, .215, .215)), s.mul(bk, .92)); c = s.mix(c, lin((.44, .25, .145)), s.mul(s.step(x, -.05, -.22), s.step(n2, .42, .6), .7))
        sc_ = s.voro(pos, 25., 'DISTANCE_TO_EDGE'); body = s.step(z, 2.05, 1.95); c = s.mix(c, lin((.12, .11, .10)), s.mul(s.step(sc_, .09, .02), body, .42)); gill = s.step(s.math('ABSOLUTE', s.sub(s.add(z, s.mul(s.math('ABSOLUTE', x), .45)), 2.06)), .035, .012); c = s.mix(c, lin((.15, .09, .07)), s.mul(gill, .85))
        rib = s.math('SINE', s.mul(z, 26.)); c = s.mix(c, lin((.43, .31, .20)), s.mul(s.step(rib, .3, .9), s.step(s.math('ABSOLUTE', x), .16, .05), .30)); h = s.add(s.mul(sc_, 1.1), s.mul(n2, .25)); bst = .16; rough = s.add(.40, s.mul(n2, .3)); hi = lin((.82, .74, .58)); hs = .5; inkc = lin((.08, .06, .05))
    elif kind == 'eye': c = lin((.03, .03, .03)); c = s.mix(c, lin((.10, .10, .10)), n2); h = n2; bst = .05; rough = .2; hi = lin((.2, .2, .2)); hs = .2; inkc = lin((.02, .02, .02))
'''
_k = "    else: c = s.mix(lin((.045, .045, .05))"
assert _k in _sh; _sh = _sh.replace(_k, NEW + _k)
exec(compile(_S[:_a], 'kit', 'exec')); exec(compile(_sh, 'shaders', 'exec'))
O = W + '/photoround/'; os.makedirs(O, exist_ok=True); SZ = {'wood': int(a[0]), 'soft': int(a[1]), 'sign': 1024}

# ---------------------------------------------------------------- extra shapes
def loft(g, mat, rings, cap=True, tint=None, k=1.0, closed=True):
    """skin over rings of equal length; ends closed with a fan"""
    n = len(rings[0]); vs = [V(p) for r in rings for p in r]; fs = []; m = len(rings)
    for i in range(m - 1):
        for j in range(n if closed else n - 1): j2 = (j + 1) % n; fs.append([i * n + j, i * n + j2, (i + 1) * n + j2, (i + 1) * n + j])
    if cap: fs += [[j for j in range(n)][::-1], [(m - 1) * n + j for j in range(n)]]
    c0 = sum((V(p) for p in rings[0]), V()) / n; c1 = sum((V(p) for p in rings[1]), V()) / n; e = [vs[i] for i in fs[0]]; nn = (e[1] - e[0]).cross(e[2] - e[0])
    if nn.dot(sum(e, V()) / 4 - (c0 + c1) / 2) < 0: fs = [f[::-1] for f in fs]
    return g.add(vs, fs, mat, tint, None, None, k)
def lathe(g, mat, prof, c=(0, 0, 0), n=14, tint=None, cap=False, wob=0.):
    """prof: (radius, z) from outside bottom to inside; open ends fall together when radius is small"""
    c = V(c); ph = U(0, 6)
    return loft(g, mat, [[c + V((cos(2 * pi * j / n) * r * (1 + wob * sin(3 * 2 * pi * j / n + ph)), sin(2 * pi * j / n) * r * (1 + wob * sin(3 * 2 * pi * j / n + ph)), z)) for j in range(n)] for r, z in prof], cap, tint)
def ball(g, mat, c, r, tint, sq=.92, n=8, m=5): lathe(g, mat, [(max(.02, r * sin(pi * i / m)), -r * sq * cos(pi * i / m)) for i in range(m + 1)], c, n, tint, True)
def prism(g, mat, poly, y0, y1, tint=None, bev=.03):
    """flat board from an outline in x,z; y0 front, y1 back, edges broken"""
    c = sum((V((p[0], 0, p[1])) for p in poly), V()) / len(poly); sh_ = lambda p, q: c + (V((p[0], 0, p[1])) - c) * q; w = max((V((p[0], 0, p[1])) - c).length for p in poly); q = 1 - bev / w * 1.6
    f = lambda y, s: [sh_(p, s) + V((0, y, 0)) for p in poly]; loft(g, mat, [f(y0, q), f(y0 + bev, 1), f(y1 - bev, 1), f(y1, q)], True, tint)
def lash(g, c, r, turns=4, axis=2, th=.035):
    c = V(c); ax = [(1, 2), (0, 2), (0, 1)][axis]; pts = []
    for j in range(turns * 8 + 1):
        p = [0, 0, 0]; t = 2 * pi * j / 8; q = 1 / max(abs(cos(t)), abs(sin(t))) ** .55; p[ax[0]] = cos(t) * r * q; p[ax[1]] = sin(t) * r * q; p[axis] = (j / 8 - turns / 2) * th * 1.9; pts.append(c + V(p))
    tube(g, 'rope', pts, th, 4, True, U(.3, .7))
def ribbon(g, mat, prs, nrm):
    """flat strip of paint from pairs of points, always facing nrm"""
    vs = [V(p) for q in prs for p in q]; fs = []
    for i in range(len(prs) - 1):
        f = [2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2]; e = [vs[j] for j in f]; fs.append(f if (e[1] - e[0]).cross(e[2] - e[0]).dot(V(nrm)) > 0 else f[::-1])
    g.add(vs, fs, mat, .5)
def strap(g, c, d, ax='y'): box(g, 'iron', c, d, (0, 0, 0), .012, .003)

# ---------------------------------------------------------------- trade counter: 12.2 x 3.3, top at 3.40 (price plates lie on it)
def counter():
    g = Geo('counter'); random.seed(41)
    for i, y in enumerate((-1.08, 0, 1.08)): box(g, 'plank', (U(-.05, .05), y, 3.255), (11.5 + U(-.06, .06), 1.055, .27), (0, 0, 0), .035, .006, U(.25, .9))
    for s in (-1, 1): box(g, 'wood', (s * 5.92, 0, 3.24), (.36, 3.34, .32), (0, 0, s * .3), .045, .01, .3); [rivet(g, 'iron', (s * 5.92, y, 3.40), (0, 0, 1), .06, .02, 6) for y in (-1.3, -.8, -.25, .25, .8, 1.3)]
    for x in (-3.0, 0, 3.0): box(g, 'wood', (x, 0, 3.02), (.34, 2.9, .22), (0, 0, 0), .03, .008, .2)
    X, Y = 4.95, 1.2
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, 'stone', (sx * (X + .04), sy * (Y + .03), .10), (.92, .88, .62), (0, 0, U(-5, 5)), .09, .03); beam(g, 'wood', (sx * (X + .05), sy * (Y + .05), .36), (sx * (X - .06), sy * (Y - .06), 3.14), .44, .44, .06, .012, (0, 1, 0), U(.1, .5))
            beam(g, 'wood', (sx * (X - 1.05), sy * (Y - .02), 2.92), (sx * (X - .10), sy * (Y - .0), 1.95), .20, .20, .03, .008, (0, 1, 0), .3)   # brace
            lash(g, (sx * (X + .02), sy * (Y + .02), 1.02), .26, 5, 2, .034); strap(g, (sx * (X - .03), sy * (Y + .20), 2.80), (.60, .05, .22)); [rivet(g, 'iron', (sx * (X - .03) + q, sy * (Y + .225), 2.80), (0, sy, 0), .045, .03, 5) for q in (-.2, .2)]
        beam(g, 'wood', (sx * X, -1.62, 1.02), (sx * X, 1.62, 1.02), .26, .30, .04, .01, tint=.25)
    for sy in (-1, 1): box(g, 'wood', (0, sy * 1.23, 2.86), (10.5, .17, .46), (0, 0, 0), .035, .008, .35)
    for i, y in enumerate((-.95, -.32, .32, .95)): box(g, 'wood', (U(-.04, .04), y, 1.20), (10.7 + U(-.1, .1), .56, .13), (0, 0, U(-.3, .3)), .03, .012)   # shelf
    # short hanging cloth on both long sides, in panels with folds
    for sy in (-1, 1):
        for p in range(5):
            x0 = -4.15 + 1.68 * p; w = 1.60; d = U(.86, .98); n = 10; fr = []
            for t, off in ((0, 0), (.35, .02), (.7, .05), (1, .06)):
                fr.append([V((x0 + w * i / n, sy * (1.345 + off + .045 * (t + .15) * sin(i * 1.9 + p)), 2.99 - d * t - .035 * t * sin(i * 1.1 + p * 2))) for i in range(n + 1)])
            vs = [q for r in fr for q in r]; fs = [[r * (n + 1) + i, r * (n + 1) + i + 1, (r + 1) * (n + 1) + i + 1, (r + 1) * (n + 1) + i] for r in range(3) for i in range(n)]
            e = [vs[i] for i in fs[0]]; fs = fs if (e[1] - e[0]).cross(e[2] - e[0]).y * sy > 0 else [f[::-1] for f in fs]; back = [f[::-1] for f in fs]; off = V((0, -sy * .025, 0)); g.add(vs + [v + off for v in vs], fs + [[i + len(vs) for i in f] for f in back], 'indigo', .5)
            # painted wave: two arcs
            for zz in (.50, .66): pts = [V((x0 + w * (.18 + .64 * i / 8), sy * (1.345 + .055 + .045 * .8 * sin((.18 + .64 * i / 8) * n * 1.9 + p)), 2.99 - d * zz + .07 * sin(i / 8 * 2 * pi))) for i in range(9)]; ribbon(g, 'white', [[q + V((0, sy * .014, .035)), q + V((0, sy * .014, -.035))] for q in pts], (0, sy, 0))
        beam(g, 'wood', (-4.35, sy * 1.345, 2.99), (4.35, sy * 1.345, 2.99), .09, .09, .02, .004, tint=.2)
    # on the shelf: slatted box, two jars, a bundle of rolled cloth
    zc = 1.27; cx = -3.0
    for i in range(3): [box(g, 'plank', (cx, sy * .82, zc + .17 + .34 * i), (2.0, .08, .30), (0, 0, U(-.5, .5)), .02, .006) for sy in (-1, 1)]; [box(g, 'plank', (cx + sx * 1.0, 0, zc + .17 + .34 * i), (.08, 1.6, .30), (0, 0, 0), .02, .006) for sx in (-1, 1)]
    for sx in (-1, 1):
        for sy in (-1, 1): box(g, 'wood', (cx + sx * .9, sy * .72, zc + .52), (.12, .12, 1.06), (0, 0, 0), .02, .004, .1)
    box(g, 'plank', (cx, 0, zc + 1.02), (1.95, 1.5, .08), (0, 2.0, 0), .02, .006, .7)
    for x, y, s_ in ((.55, .25, 1.0), (1.55, -.3, .82)): lathe(g, 'clay' if s_ > .9 else 'glaze', [(.02, 0), (.36 * s_, 0), (.52 * s_, .32 * s_), (.55 * s_, .62 * s_), (.40 * s_, .98 * s_), (.27 * s_, 1.10 * s_), (.33 * s_, 1.22 * s_)], (x, y, zc), 12, .5); lathe(g, 'canvas', [(.36 * s_, 1.10 * s_), (.355 * s_, 1.24 * s_), (.2 * s_, 1.31 * s_), (.01, 1.33 * s_)], (x, y, zc), 10, .5); tube(g, 'rope', [(x + cos(2 * pi * j / 10) * .35 * s_, y + sin(2 * pi * j / 10) * .35 * s_, zc + 1.13 * s_) for j in range(10)], .03, 4, True, .5, closed=True)
    for i, (y, z, m) in enumerate(((-.62, .21, 'indigo'), (-.18, .21, 'canvas'), (.26, .21, 'indigo'), (-.40, .57, 'canvas'), (.04, .57, 'white'))): tube(g, m, [(2.55, y, zc + z), (3.2, y + U(-.02, .02), zc + z), (4.2, y, zc + z)], [.20, .215, .20], 9)
    print('counter tris', g.tris()); return g

# ---------------------------------------------------------------- bench 7 x 1.9, seat at 2.05
def bench():
    g = Geo('bench'); random.seed(52)
    for i, (y, w) in enumerate(((-.47, .90), (.47, .90))): box(g, 'plank', (U(-.05, .05), y, 1.93), (6.95 + U(-.08, .08), w, .24), (0, 0, U(-.25, .25)), .045, .014, .35 + .35 * i)
    for s in (-1, 1):
        box(g, 'wood', (s * 2.45, 0, 1.72), (.34, 1.74, .20), (0, 0, 0), .03, .008, .2)
        # shaped plank leg: wide foot with an arch
        o = [(-.86, -.12), (-.46, -.12), (-.30, .20), (0, .32), (.30, .20), (.46, -.12), (.86, -.12), (.80, .22), (.60, .60), (.56, 1.1), (.70, 1.64), (-.70, 1.64), (-.56, 1.1), (-.60, .60), (-.80, .22)]; R = Matrix.Rotation(math.radians(s * 5), 3, 'Y')
        P_ = lambda x, q: [R @ V((x, p[0] * q, p[1])) + V((s * 2.50, 0, 0)) for p in o]; loft(g, 'wood', [P_(-.13, .97), P_(-.10, 1), P_(.10, 1), P_(.13, .97)], True, .3)
        for y in (-.62, .62): rivet(g, 'iron', (s * 2.45, y, 2.05), (0, 0, 1), .065, .02, 6)
        beam(g, 'wood', (s * 2.78, 0, .46), (s * 2.78, 0, .92), .10, .10, .015, .004, tint=.8)   # wedge
    beam(g, 'wood', (-3.0, 0, .70), (3.0, 0, .70), .20, .34, .035, .01, (0, 0, 1), .45)
    print('bench tris', g.tris()); return g

# ---------------------------------------------------------------- sign with two arrow boards, painted pictures
def sign():
    g = Geo('sign'); random.seed(63)
    box(g, 'stone', (0, 0, .06), (1.75, 1.7, .62), (0, 0, 4), .12, .05); box(g, 'stone', (0, 0, .50), (1.25, 1.2, .40), (0, 0, -6), .09, .035); beam(g, 'wood', (0, 0, .3), (0, 0, 8.02), .52, .52, .07, .012, (0, 1, 0), .35)
    lash(g, (0, 0, 1.15), .31, 6, 2, .04)
    for s, z, ic in ((1, 6.70, 'wave'), (-1, 5.25, 'gate')):
        T = lambda x, zz: (s * x, z + zz); o = [T(-.95, -.56), T(2.55, -.58), T(3.45, .02), T(2.55, .60), T(-.95, .56), T(-.80, 0)]; o = o if s > 0 else o[::-1]
        prism(g, 'plank', o, -.50, -.28, .45 if s > 0 else .7, .035)
        for q in (-1, 1): prism(g, 'wood', [T(*p) for p in ((-.92, q * .60 - .07), (2.56, q * .62 - .07), (2.56, q * .62 + .07), (-.92, q * .60 + .07))][::s], -.55, -.24, .2, .015)
        for q, qq in (((2.54, .62), (3.46, .02)), ((2.54, -.60), (3.46, .02))): beam(g, 'wood', (s * q[0], -.395, z + q[1]), (s * qq[0], -.395, z + qq[1]), .30, .13, .015, .004, (0, 1, 0), .2)
        for x in (-.20, .20): pass
        strap(g, (0, -.525, z), (.20, .05, 1.02)); [rivet(g, 'iron', (0, -.55, z + q), (0, -1, 0), .06, .04, 6) for q in (-.38, .38)]; box(g, 'wood', (0, -.27, z), (.46, .10, .9), (0, 0, 0), .015, .004, .1)
        def paint(pts, r=.05, y=-.512): ribbon(g, 'white', [[V((s * p[0], y, z + p[1] + r)), V((s * p[0], y, z + p[1] - r))] if abs(pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]) > .1 else [V((s * p[0] - r, y, z + p[1])), V((s * p[0] + r, y, z + p[1]))] for i, p in enumerate(pts)], (0, -1 if y < -.4 else 1, 0)); y < -.4 and paint(pts, r, -.268)
        if ic == 'wave':
            for zz in (-.24, .0, .24): paint([(.62 + 1.55 * i / 14, zz + .085 * sin(i / 14 * 4 * pi)) for i in range(15)], .042)
        else:
            paint([(.75, .27), (1.4, .24), (2.05, .27)], .055); paint([(.92, .06), (1.4, .06), (1.88, .06)], .04); [(paint([(1.4 - q * .355, .198), (1.4 - q * .36, .102)], .055), paint([(1.4 - q * .364, .018), (1.4 - q * .38, -.38)], .055)) for q in (-1, 1)]
    # little shingled roof
    beam(g, 'wood', (-1.05, 0, 8.42), (1.05, 0, 8.42), .20, .20, .03, .006, (0, 0, 1), .2); [beam(g, 'wood', (0, 0, 7.86), (0, s * .78, 8.02), .16, .16, .025, .005, (1, 0, 0), .3) for s in (-1, 1)]
    for s in (-1, 1):
        for r in range(2):
            for i in range(5): box(g, 'green', (-.92 + .46 * i + (.0 if r else .0), s * (.68 - .40 * r), 8.05 + .19 * r + U(-.01, .01)), (.44, .60, .07), (-s * 26, 0, U(-1.5, 1.5)), .02, .008, grain=1)
    box(g, 'wood', (0, 0, 8.50), (2.3, .22, .10), (0, 0, 0), .025, .006, .15)
    print('sign tris', g.tris()); return g
def dockstair():
    """wooden steps from a jetty into the water; origin on the edge of the deck, going down to -Y, 32 degrees"""
    g = Geo('dockstair'); random.seed(66); k = .64
    for s in (-1, 1):
        beam(g, 'wood', (s * 2.28, .15, -.22), (s * 2.28, -7.25, -.22 - 7.4 * k), .20, .62, .035, .01, (1, 0, 0), .2)
        beam(g, 'wood', (s * 2.46, -.34, -1.3), (s * 2.46, -.34, 2.45), .30, .30, .05, .012, (0, 1, 0), .35); beam(g, 'wood', (s * 2.46, -3.30, -4.2), (s * 2.46, -3.30, .72), .28, .28, .05, .012, (0, 1, 0), .15); beam(g, 'wood', (s * 2.46, -7.0, -8.6), (s * 2.46, -7.0, -3.3), .30, .30, .05, .012, (0, 1, 0), .1)
        tube(g, 'wood', [(s * 2.46, .10, 2.42), (s * 2.46, -.34, 2.18), (s * 2.46, -1.8, 1.32), (s * 2.46, -3.30, .42), (s * 2.46, -3.62, .22)], [.09, .10, .095, .10, .085], 7, tint=.8); lash(g, (s * 2.46, -.34, 2.08), .19, 4, 2, .03); lash(g, (s * 2.46, -3.30, .34), .18, 4, 2, .03); strap(g, (s * 2.46, -.505, -.42), (.36, .05, .20))
    for i in range(7): box(g, 'plank', (U(-.03, .03), -.52 - 1.05 * i, -.62 - 1.05 * k * i), (4.42, .92, .17), (U(-1, 1), 0, U(-.4, .4)), .035, .01, U(.2, .7)); [rivet(g, 'iron', (s * 2.0, -.52 - 1.05 * i, -.535 - 1.05 * k * i), (0, 0, 1), .05, .02, 5) for s in (-1, 1)]
    print('dockstair tris', g.tris()); return g
def vestand():
    g = Geo('vestand'); random.seed(7); lathe(g, 'plank', [(.02, 0), (.62, 0), (.66, .05), (.62, .13), (.16, .16), (.10, .22)], (0, 0, 0), 14, .3); tube(g, 'wood', [(0, 0, .12), (0, 0, 1.2), (0, 0, 2.30)], [.085, .075, .07], 7, tint=.6); tube(g, 'plank', [(-.82, 0, 2.12), (-.45, 0, 2.27), (0, 0, 2.31), (.45, 0, 2.27), (.82, 0, 2.12)], [.07, .10, .12, .10, .07], 7, tint=.6); return g
def swordrack():
    g = Geo('swordrack'); random.seed(8)
    for s in (-1, 1):
        o = [(-.42, 0), (.42, 0), (.40, .11), (.17, .20), (.13, .62), (.27, .74), (.29, .96), (.20, .96), (.16, .84), (.02, .80), (-.02, .55), (-.17, .47), (-.22, .56), (-.31, .54), (-.30, .36), (-.15, .24), (-.40, .11)]
        P_ = lambda x, q: [V((s * 1.15 + x, p[0] * q, p[1])) for p in o]; loft(g, 'plank', [P_(-.07, .95), P_(-.045, 1), P_(.045, 1), P_(.07, .95)], True, .25)
    beam(g, 'plank', (-1.4, 0, .16), (1.4, 0, .16), .16, .12, .025, .005, (0, 0, 1), .3); return g

# ---------------------------------------------------------------- furled sail, in the coordinates of infra.py fishboat() (the ties of the boat's rope mesh sit at x = 1.02 - 1.22 i)
def sail():
    g = Geo('sail'); random.seed(74); n = 16; rings = []; tie = [1.05 - 1.22 * i for i in range(1, 9)]
    fold = [(U(0, 2 * pi), U(.5, 1), random.choice((2, 3, 3, 4, 5))) for _ in range(7)]
    xs = sorted({round(v, 3) for t in tie for v in (t - .20, t - .09, t + .09, t + .20, t + .42, t - .42)} | {1.42, 1.36, 1.22, .95, .62, .3, -9.05, -9.4, -9.75, -10.0, -10.10}, reverse=True); xs = [x for i, x in enumerate(xs)]
    for x in xs:
        i = (1.0 - x) / 1.22; z = 6.9 + .1 * i; r = .70 - .034 * i; d = min(abs(x - t) for t in tie); b = ss(.09, .46, d); r = r * (.965 + .115 * b)
        if x > 1.2: r *= {1.42: .80, 1.36: .93, 1.22: 1.0}[round(x, 2)]
        if x < -9.7: r *= {-9.75: .97, -10.0: .90, -10.1: .74}[round(x, 2)]
        ring = []
        for j in range(n):
            t = 2 * pi * j / n; q = 1 + b * sum(.040 * w * sin(m * t + ph + x * (.8 - .3 * m)) for ph, w, m in fold) / 1.6; q += .10 * b * (1 if j in (3, 4) else 0) + .018   # outer edge of the cloth as a lip
            ring.append(V((x, cos(t) * r * q * 1.02, z + sin(t) * r * q * (.94 if sin(t) < 0 else 1.0) - .05 * b * (1 - abs(cos(t))) * (1 if sin(t) < 0 else 0))))
        rings.append(ring)
    loft(g, 'canvas', rings, False, .5)
    for e, s in ((rings[0], 1), (rings[-1], -1)):   # rolled ends: a cup with a turn inside
        c = sum(e, V()) / n; L = [e, [c + (p - c) * .80 + V((-s * .07, 0, 0)) for p in e], [c + (p - c) * .56 + V((-s * .02, 0, .02)) for p in e], [c + (p - c) * .50 + V((-s * .10, 0, .02)) for p in e], [c + (p - c) * .22 + V((-s * .05, 0, .0)) for p in e], [c + (p - c) * .04 + V((-s * .06, 0, 0)) for p in e]]
        vs = [p for r in L for p in r]; fs = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(5) for j in range(n)]; q = [vs[i] for i in fs[0]]; fs = fs if (q[1] - q[0]).cross(q[2] - q[0]).x * s > 0 else [f[::-1] for f in fs]; g.add(vs, fs, 'canvas', .5)
    for k_, t in enumerate(tie):   # knots with loose ends on the near side, alternating
        i = (1.0 - t) / 1.22; z = 6.9 + .1 * i; r = .70 - .034 * i + .02; s = 1 if k_ % 2 else -1; th = .55
        lump(g, 'rope', (t, s * cos(th) * r, z + sin(th) * r), .105, (1, 1, .9), .12, .5)
        for q in (-1, 1): L = U(.45, .75); tube(g, 'rope', [(t, s * cos(th) * (r + .03), z + sin(th) * r), (t + q * .10, s * (cos(th) * r + .09), z + sin(th) * r - L * .45), (t + q * .13, s * (cos(th) * r + .10), z + sin(th) * r - L)], [.04, .036, .045], 4, True, .5)
    print('sail tris', g.tris()); return g

# ---------------------------------------------------------------- brazier: bronze bowl on three legs, 3.6 high
def brazier():
    g = Geo('brazier'); random.seed(85); n = 24
    lathe(g, 'stone', [(1.02, -.05), (1.62, -.05), (1.64, .10), (1.52, .24), (1.02, .27), (.02, .27)], (0, 0, 0), 18, .5)
    lathe(g, 'bronze', [(.02, 1.88), (.42, 1.90), (.92, 2.06), (1.36, 2.38), (1.62, 2.84), (1.70, 3.14), (1.84, 3.22), (1.90, 3.30), (1.84, 3.38), (1.66, 3.37), (1.58, 3.26), (1.52, 2.96)], (0, 0, 0), n, .5)
    lathe(g, 'iron', [(1.655, 2.70), (1.71, 2.70), (1.755, 2.92), (1.69, 2.94)], (0, 0, 0), n, .5); lathe(g, 'ash', [(1.56, 3.02), (1.20, 3.07), (.7, 3.14), (.02, 3.16)], (0, 0, 0), 16, .5, False, .03)
    for j in range(12): t = 2 * pi * j / 12; rivet(g, 'iron', (cos(t) * 1.735, sin(t) * 1.735, 2.82), (cos(t), sin(t), -.25), .07, .05, 6)
    for i in range(3):
        t = 2 * pi * i / 3 + pi / 2; c, s = cos(t), sin(t); q = lambda r, z: (c * r, s * r, z); tube(g, 'iron', [q(1.46, 2.78), q(1.72, 2.42), q(1.60, 1.80), q(1.22, 1.20), q(1.10, .72), q(1.24, .40), q(1.46, .31), q(1.50, .40)], [.13, .17, .16, .13, .12, .13, .12, .07], 8, True, .4)
        t += pi / 3; c, s = cos(t), sin(t); box(g, 'iron', (c * 1.74, s * 1.74, 2.90), (.10, .34, .40), (0, 0, math.degrees(t)), .02, .003); d = V((-s, c, 0)); o = V((c * 1.90, s * 1.90, 2.62)); tube(g, 'bronze', [o + d * cos(2 * pi * j / 12) * .27 + V((c * .03, s * .03, 1)) * sin(2 * pi * j / 12) * .27 for j in range(12)], .048, 6, True, .6, closed=True)
    tube(g, 'iron', [(cos(2 * pi * j / 18) * 1.14, sin(2 * pi * j / 18) * 1.14, .86) for j in range(18)], .055, 6, True, .5, closed=True)
    for r, m in ((.38, 5), (.80, 9), (1.18, 12)):
        for j in range(m): t = 2 * pi * (j + U(-.25, .25)) / m; lump(g, 'char', (cos(t) * r, sin(t) * r, 3.30 - .10 * r + U(-.04, .05)), U(.19, .29), (1.15, 1, .72), .24)
    for p, q in (((-.95, -.35, 3.36), (.55, .30, 3.72)), ((.80, -.62, 3.34), (-.35, .45, 3.66)), ((.10, .95, 3.33), (.05, -.50, 3.78))): beam(g, 'char', p, q, .27, .24, .06, .03)
    print('brazier tris', g.tris()); return g
def glow():
    g = Geo('glow'); random.seed(86)
    for r, m in ((.20, 3), (.60, 8), (1.0, 11)):
        for j in range(m): t = 2 * pi * (j + .5 + U(-.2, .2)) / m; lump(g, 'glow', (cos(t) * r, sin(t) * r, 3.245 - .06 * r + U(-.02, .02)), U(.13, .19), (1, 1, .6), .2)
    return g

def bed_(n_, mat, r0, r1, m, z, seed):
    g = Geo(n_); random.seed(seed)
    for i in range(m[0]):
        for j in range(m[1]):
            x = (i + .5 + (.5 if j % 2 else 0) + U(-.2, .2)) / (m[0] + .5) * 2 - 1; y = (j + .5 + U(-.2, .2)) / m[1] * 2 - 1; d = max(abs(x), abs(y))
            lump(g, mat, (x * 2.45, y * 1.45, z + .20 * (1 - d * d) + U(-.03, .04)), U(r0, r1), (1.15, 1, .72), .24)
    print(n_, 'tris', g.tris()); return g
def coalbed(): return bed_('coalbed', 'char', .24, .36, (9, 6), .08, 131)
def coalglow(): return bed_('coalglow', 'glow', .17, .25, (6, 4), .10, 133)

# ---------------------------------------------------------------- dried fish, head up, hung at z=2.6; broad side to -Y; back to +X
def fish(v):
    g = Geo(f'fish{v}'); random.seed(90 + v); be = (.05, -.07, .0)[v]; n = 8; lean = (1.0, .9, 1.1)[v]
    P_ = [(2.60, .05, .05), (2.50, .13, .10), (2.32, .235, .15), (2.10, .315, .165), (1.75, .375, .16), (1.35, .36, .14), (.98, .275, .105), (.66, .155, .07), (.45, .10, .045)]
    ax_ = lambda z: be * sin((2.6 - z) / 2.2 * pi); rings = [[V((ax_(z) + cos(2 * pi * j / n) * w * (lean if cos(2 * pi * j / n) < 0 else 1), sin(2 * pi * j / n) * d * (1 - .25 * abs(cos(2 * pi * j / n))), z)) for j in range(n)] for z, w, d in P_]; loft(g, 'fish', rings, True, .5)
    def fin(p):   # thin blade, both sides
        c = sum((V(q) for q in p), V()) / len(p); f = lambda y, s: [c + (V(q) - c) * s + V((0, y, 0)) for q in p]; loft(g, 'fish', [f(-.018, 1), f(.018, 1)], True, .5)
    fin([(ax_(.45) - .08, 0, .50), (ax_(.45) + .08, 0, .50), (.34, 0, .06), (.27, 0, -.02), (.02, 0, .22), (-.25, 0, .0), (-.33, 0, .08)])
    fin([(ax_(1.9) + .30, 0, 1.95), (ax_(1.8) + .47, 0, 1.74), (ax_(1.4) + .43, 0, 1.40), (ax_(1.2) + .28, 0, 1.18)]); fin([(ax_(1.1) - .24 * lean, 0, 1.18), (ax_(1.) - .40, 0, .95), (ax_(.9) - .20, 0, .88)])
    for s in (-1, 1):
        lump(g, 'eye', (ax_(2.3) + .06, s * .148, 2.33), .045, (1, .5, 1), .02, .5); fin([(ax_(1.9) - .10, s * .15, 1.93), (ax_(1.9) - .02, s * .17, 1.95), (ax_(1.7) - .10, s * .26, 1.62), (ax_(1.7) - .22, s * .24, 1.66)])
    tube(g, 'rope', [(-.04, -.06, 2.42), (-.02, -.03, 2.62), (.0, 0, 2.86)], .03, 4, True, .5); tube(g, 'rope', [(.05, .06, 2.44), (.02, .03, 2.62), (.0, 0, 2.86)], .03, 4, True, .5)
    return g
def dango():
    g = Geo('dango'); random.seed(101); lathe(g, 'glaze', [(.02, .04), (.34, .04), (.36, 0), (.42, .0), (.46, .07), (.72, .15), (.75, .19), (.71, .21), (.45, .125), (.02, .10)], (0, 0, 0), 18, .5)
    for i, (y, rz_) in enumerate(((-.30, 4), (.02, -3), (.33, 6))):
        d = V((cos(math.radians(rz_)), sin(math.radians(rz_)), .05)); c = V((-.08, y, .275)); tube(g, 'plank', [c - d * .60, c + d * .30, c + d * 1.02], [.022, .024, .024], 5, True, .9); [ball(g, 'dango', c + d * (-.36 + .315 * q) + V((0, 0, .0)), .165, (.15, .5, .85)[q], .95) for q in range(3)]
    print('dango tris', g.tris()); return g
def scarf():
    g = Geo('scarf'); random.seed(111)
    def layer(cx, cy, z, w, d, h, rot=0, m='white'):
        R = Matrix.Rotation(math.radians(rot), 3, 'Z'); n = 12; o = []
        for j in range(n): t = 2 * pi * j / n; c, s = cos(t), sin(t); o.append((abs(c) ** .45 * (1 if c > 0 else -1) * d / 2, abs(s) ** .8 * (1 if s > 0 else -1) * h / 2))
        rs = []
        for i in range(7): u = i / 6; q = (.90 if i in (0, 6) else 1); rs.append([V((cx, cy, z + h / 2)) + R @ V(((u - .5) * w + .03 * sin(p[0] * 5 + i), p[0] * q + .025 * sin(i * 2.1 + z * 9), p[1] * q * (1 + .10 * sin(i * 1.7 + p[0] * 4)))) for p in o])
        loft(g, m, rs, True, .5)
    layer(0, 0, 0, 1.9, 1.15, .22); layer(.02, .02, .19, 1.84, 1.10, .21, 1.5); layer(-.02, -.01, .37, 1.80, 1.08, .20, -2); layer(.42, -.06, .55, .62, 1.16, .16, 3)
    # loose end over the front edge with fringe
    loft(g, 'white', [[V((.42 + x, y, z)) for x in (-.30, .30)] + [V((.42 + x, y - ny_ * .05, z - nz_ * .05)) for x in (.30, -.30)] for y, z, ny_, nz_ in ((-.40, .73, 0, 1), (-.60, .70, -.6, .8), (-.70, .54, -1, .2), (-.735, .28, -1, 0), (-.79, .13, -.8, .6), (-.98, .055, 0, 1))], True, .5)
    for i in range(7): x = .42 - .26 + .52 * i / 6; tube(g, 'white', [(x, -.94, .035), (x + U(-.03, .03), -1.08, .03), (x + U(-.05, .05), -1.22, .025)], [.032, .03, .012], 4, True, .4)
    print('scarf tris', g.tris()); return g
def mat():
    g = Geo('mat'); random.seed(121); nx, ny = 12, 5; W_, D_ = 3.72, 1.80; vs = []
    H = lambda x, y: .030 + .016 * mn.noise(V((x * 1.4, y * 1.6, 3))) + .008 * sin(x * 4)
    top = [V((x := (i / nx - .5) * W_ + (0 if 0 < i < nx else U(-.03, .03)), y := (j / ny - .5) * D_ + (0 if 0 < j < ny else U(-.02, .02)), H(x, y))) for j in range(ny + 1) for i in range(nx + 1)]; F = [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)]
    N_ = len(top); rim = [i for i in range(nx + 1)] + [j * (nx + 1) + nx for j in range(1, ny + 1)] + [ny * (nx + 1) + i for i in range(nx - 1, -1, -1)] + [j * (nx + 1) for j in range(ny - 1, 0, -1)]; low = [V((top[i].x * 1.004, top[i].y * 1.006, 0)) for i in rim]; F += [[N_ + q, N_ + (q + 1) % len(rim), rim[(q + 1) % len(rim)], rim[q]] for q in range(len(rim))]
    g.add(top + low, F, 'indigo', .5)
    for s in (-1, 1): ribbon(g, 'white', [[V((x_, s * (D_ / 2 - .16) + o, H(x_, s * (D_ / 2 - .16)) + .012)) for o in (.03, -.03)] for x_ in [(-.5 + i / 12) * (W_ - .1) for i in range(13)]], (0, 0, 1))
    for s in (-1, 1):
        for i in range(12): y = (i / 11 - .5) * (D_ - .08); tube(g, 'indigo', [(s * W_ / 2, y, .02), (s * (W_ / 2 + .09), y + U(-.02, .02), .014)], [.022, .012], 4, True, .5)
    print('mat tris', g.tris()); return g

# ---------------------------------------------------------------- build, bake
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = False; sc.render.bake.margin = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10; sc.cycles.max_bounces = 2
SETS = {'sign': [sign], 'wood': [counter, bench, dockstair, vestand, swordrack], 'soft': [sail, brazier, lambda: fish(0), lambda: fish(1), lambda: fish(2), dango, scarf, mat, coalbed]}
SETS = {k: v for k, v in SETS.items() if ONLY is None or k in ONLY}
bk = _S[_S.index('def bake(name, objs, size):'):_S.index('for name in SETS:\n')]; exec(compile(bk, 'bake', 'exec'))
OB = {}; info = json.load(open(O + 'info.json')) if os.path.exists(O + 'info.json') else {}
def note(o): b = [V(c) for c in o.bound_box]; o.data.calc_loop_triangles(); info[o.name] = dict(tris=len(o.data.loop_triangles), min=[round(min(c[i] for c in b), 4) for i in range(3)], max=[round(max(c[i] for c in b), 4) for i in range(3)])
for name, fs_ in SETS.items(): OB[name] = [make(f()) for f in fs_]; pack(OB[name], SZ[name])
for name in SETS: bake(name, OB[name], SZ[name])
def strip(o):
    for at_ in ('tint', 'loc'): q = o.data.attributes.get(at_); q and o.data.attributes.remove(q)
for l in OB.values(): [strip(o) for o in l]
def out(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.export_scene.gltf(filepath=O + o.name + '.glb', use_selection=True, export_image_format='NONE', export_yup=True, export_materials='NONE', export_vertex_color='NONE')
if 'soft' in OB:
    # a full rack of fish in the coordinates of round2.py rack2(): the three upper beams, seven each
    random.seed(7); fv = [o for o in OB['soft'] if o.name.startswith('fish')]; cp = []
    for y, z in ((0, 7.7), (-.98, 4.6), (.98, 4.6)):
        for i in range(7):
            s_ = .92 - .08 * (i % 3); x = -4.5 + .9 + 7.2 * i / 6 + (.25 if y else 0); q = fv[(i + (2 if y < 0 else 1 if y else 0)) % 3].copy(); q.data = q.data.copy(); sc.collection.objects.link(q); q.scale = (s_,) * 3; q.rotation_euler = (U(-.04, .04), U(-.05, .05), U(-.30, .30) + (pi if i % 2 else 0)); q.location = (x, y, z - .12 - 2.86 * s_); cp.append(q)
    bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in cp]; bpy.context.view_layer.objects.active = cp[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.ops.object.join(); r = bpy.context.object; r.name = r.data.name = 'fishrack'; OB['rack'] = [r]
    OB['glow'] = [make(glow(), k_uv=False), make(coalglow(), k_uv=False)]; [strip(q) for q in OB['glow']]
for l in OB.values():
    for o in l: o.data.name = o.name; note(o); out(o)
json.dump(info, open(O + 'info.json', 'w'), indent=1); print(json.dumps(info), flush=True)
for name in SETS:
    for c in ('normal', 'roughness'):
        i = bpy.data.images.load(O + f'{name}_{c}.png'); i.colorspace_settings.name = 'Non-Color'
        if i.size[0] > 1024: i.scale(1024, 1024); i.filepath_raw = O + f'{name}_{c}_1k.png'; i.file_format = 'PNG'; i.save()
# ---------------------------------------------------------------- views
bpy.ops.mesh.primitive_plane_add(size=80); pl = bpy.context.object; m = bpy.data.materials.new('G'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.12, .145, .16, 1); pl.data.materials.append(m)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.60, .66, .70, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = 2.8; l.data.angle = .2; l.rotation_euler = (math.radians(48), 0, math.radians(-32)); sc.collection.objects.link(l)
AT = {'counter': (0, 0, 0), 'bench': (0, -6, 0), 'sign': (11, 0, 0), 'vestand': (-9, -3, 0), 'dockstair': (22, 0, 5), 'swordrack': (-9, -6, 0), 'sail': (4.5, 14, -5.6), 'brazier': (-9, 12, 0), 'glow': (-9, 12, 0), 'fishrack': (14, 13, 0), 'fish0': (-14, 10, 0), 'fish1': (-15.2, 10, 0), 'fish2': (-16.4, 10, 0), 'dango': (-14, 7, 0), 'scarf': (-16.5, 7, 0), 'mat': (-15, 4, 0), 'coalbed': (-20, 4, 0), 'coalglow': (-20, 4, 0)}
for o in bpy.data.objects:
    o.hide_render = False
    if o.name in AT: o.location = AT[o.name]
if 'soft' in OB: e = bpy.data.materials.new('E'); e.use_nodes = True; b_ = e.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (1, .25, .04, 1); b_.inputs['Emission Strength'].default_value = 3; [(q.data.materials.clear(), q.data.materials.append(e)) for q in OB['glow']]
sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 24 if MODE == 'draft' else 48; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
VW = {'sign': {'sign': ((8, -13, 6), (11, 0, 5.2), 40), 'sign2': ((14, 13, 6), (11, 0, 5.2), 40)}, 'wood': {'counter': ((6, -13, 7), (0, 0, 1.9), 40), 'counter2': ((-7, 9, 4.5), (0, 0, 1.9), 34), 'bench': ((4.5, -12.5, 4.5), (0, -6, 1.0), 42), 'dock': ((15, -13, 9), (22, -3, 3), 38), 'stands': ((-6.5, -10, 3.2), (-9, -4.4, 1.0), 40)},
      'soft': {'sail': ((2, 1, 4.5), (0, 14, 1.8), 40), 'sail2': ((-9.5, 8.6, 3.2), (-3, 14, 1.9), 40), 'brazier': ((-7, 5, 6.2), (-9, 12, 2.0), 45), 'rack': ((14, 1, 6), (14, 13, 5.4), 42), 'fish': ((-14.8, 5.6, 2.4), (-15.2, 10, 1.4), 45), 'goods': ((-13.2, 1.2, 3.6), (-16.2, 6, .2), 36)}}
for name in SETS:
    for n_, (p, t_, ln) in VW[name].items():
        cam.data.lens = ln; cam.location = p; cam.rotation_euler = (V(t_) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = 1000, 700; sc.render.filepath = O + f'view_{n_}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE', flush=True)
