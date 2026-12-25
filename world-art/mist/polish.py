"""Mist polish round: smithy tools/anvils/logs/coal bin/trough/ingots/blades, fresh fish on ice, fruit and vegetables, basket rims, rope coil.
Uses the shapes, painted shaders and bake of smelter.py and photoround.py (both unchanged).
tools\\gentle_blender.ps1 world-art\\mist\\polish.py <log> <size smith> <size food> <samples> <draft|final> [set,set]
-> world-art/mist/polish/{smith,food}_{color,normal,roughness}.png, *.glb, view_*.jpg, info.json. Coordinates of smithset = round2.py smithy_f()."""
import os
_D = os.path.dirname(os.path.abspath(__file__)); _R = open(_D + '/photoround.py', encoding='utf8').read()
_F = _R[_R.index('def fish(v):'):_R.index('def dango():')]
_R = _R[:_R.index('# ---------------------------------------------------------------- build, bake')]
MINE = '''    elif kind == 'steel': c = s.mix(lin((.50, .54, .57)), lin((.70, .74, .76)), s.step(n1, .3, .7)); c = s.mix(c, lin((.36, .40, .43)), s.step(s.noise(P, 14., 3, .6, (.1, 1, 1)), .55, .72, 0, .5)); h = n1; bst = .08; rough = .28; hi = lin((.92, .95, .96)); hs = .8; inkc = lin((.10, .12, .13))
    elif kind == 'cut':
        sp_ = s.n('ShaderNodeSeparateXYZ'); s.put(sp_.inputs[0], P); rr_ = s.math('SQRT', s.add(s.mul(sp_.outputs[0], sp_.outputs[0]), s.mul(sp_.outputs[1], sp_.outputs[1]))); rg_ = s.math('SINE', s.add(s.mul(rr_, 85.), s.mul(n1, 5.))); c = s.mix(lin((.60, .48, .33)), lin((.74, .62, .45)), n2); c = s.mix(c, lin((.36, .26, .165)), s.step(rg_, .1, .9, 0, .75)); c = s.mix(c, lin((.30, .22, .15)), s.step(n1, .55, .75, 0, .5)); h = rg_; bst = .15; rough = .9; hi = lin((.8, .7, .54)); hs = .3; inkc = lin((.07, .05, .035))
    elif kind == 'bark':
        c = s.mix(lin((.22, .175, .135)), lin((.36, .30, .235)), t); gr = s.noise(P, 6., 5, .65, (.22, 1, 1), .9); c = s.mix(c, lin((.09, .07, .055)), s.step(gr, .50, .36, 0, .9)); c = s.mix(c, lin((.47, .42, .35)), s.step(gr, .56, .70, 0, .55)); h = s.add(s.mul(gr, .9), s.mul(n3, .2)); bst = .7; rough = .95; hi = lin((.50, .45, .37)); hs = .4; inkc = lin((.04, .032, .025))
    elif kind == 'water':
        c = s.mix(lin((.045, .10, .115)), lin((.09, .19, .205)), s.step(n1, .3, .7)); c = s.mix(c, lin((.42, .54, .55)), s.step(s.noise(P, 1.6, 3, .6, (.5, 1.3, 1), 1.5), .56, .70, 0, .28)); h = n1; bst = .12; rough = .08; hi = lin((.4, .5, .5)); hs = .0; inkc = lin((.02, .05, .06))
    elif kind == 'ice':
        c = s.mix(lin((.64, .74, .78)), lin((.88, .93, .94)), s.voro(P, 7., 'F1')); c = s.mix(c, lin((.46, .60, .67)), s.step(s.voro(P, 7., 'DISTANCE_TO_EDGE'), .10, .0, 0, .75)); c = s.mix(c, lin((.97, .99, .99)), s.step(n2, .58, .70, 0, .7)); h = s.voro(P, 7.); bst = .7; rough = .22; hi = lin((1., 1., 1.)); hs = .3; inkc = lin((.36, .48, .54))
    elif kind == 'fresh':
        c = s.mix(lin((.60, .66, .67)), lin((.80, .83, .82)), s.step(n1, .35, .65)); wx = s.add(x, s.mul(s.sub(n2, .5), .10)); c = s.mix(c, lin((.40, .53, .57)), s.step(wx, .02, .14)); c = s.mix(c, lin((.115, .21, .25)), s.mul(s.step(wx, .12, .26), .95)); c = s.mix(c, lin((.72, .56, .50)), s.mul(s.step(x, -.02, -.24), s.step(n2, .46, .62), .45))
        sc_ = s.voro(pos, 25., 'DISTANCE_TO_EDGE'); body = s.step(z, 2.05, 1.95); c = s.mix(c, lin((.10, .15, .17)), s.mul(s.step(sc_, .09, .02), body, .38)); gill = s.step(s.math('ABSOLUTE', s.sub(s.add(z, s.mul(s.math('ABSOLUTE', x), .45)), 2.06)), .035, .012); c = s.mix(c, lin((.30, .10, .10)), s.mul(gill, .85)); fin_ = s.step(z, .52, .40); c = s.mix(c, lin((.24, .33, .36)), s.mul(fin_, .7))
        h = s.add(s.mul(sc_, 1.1), s.mul(n2, .2)); bst = .14; rough = s.add(.24, s.mul(n2, .2)); hi = lin((.92, .95, .95)); hs = .5; inkc = lin((.05, .08, .09))
    elif kind == 'fruit':
        c = s.mix(lin((.80, .36, .09)), lin((.93, .53, .16)), s.step(n1, .3, .7)); c2 = s.mix(lin((.46, .075, .06)), lin((.70, .17, .10)), s.step(n1, .3, .7)); c2 = s.mix(c2, lin((.80, .55, .24)), s.step(s.noise(P, 11., 3, .6, (1, 1, .2)), .56, .70, 0, .55)); c = s.mix(c, c2, s.step(t, .49, .51)); c = s.mix(c, lin((.45, .22, .09)), s.step(s.voro(P, 16.), .14, .05, 0, .35)); h = n1; bst = .1; rough = .36; hi = lin((.98, .75, .42)); hs = .15; inkc = lin((.16, .05, .025))
    elif kind == 'cabb':
        ve = s.voro(P, 5.5, 'DISTANCE_TO_EDGE'); c = s.mix(lin((.34, .50, .20)), lin((.58, .70, .36)), s.step(n1, .3, .7)); c = s.mix(c, lin((.80, .87, .62)), s.step(ve, .10, .015, 0, .8)); c = s.mix(c, lin((.20, .35, .15)), s.step(t, .6, .9, 0, .45)); h = ve; bst = .35; rough = .6; hi = lin((.78, .86, .58)); hs = .7; inkc = lin((.12, .22, .07))
    elif kind == 'daik':
        c = s.mix(lin((.78, .77, .69)), lin((.92, .91, .86)), s.step(n1, .3, .7)); c = s.mix(c, lin((.55, .68, .36)), s.step(t, .8, .95, 0, .8)); c = s.mix(c, lin((.55, .50, .40)), s.step(s.noise(P, 9., 3, .6, (.2, 1, 1)), .60, .72, 0, .5)); h = n2; bst = .15; rough = .55; hi = lin((.98, .98, .94)); hs = .2; inkc = lin((.25, .22, .15))
    elif kind == 'leaf':
        c = s.mix(lin((.12, .27, .09)), lin((.29, .45, .16)), t); c = s.mix(c, lin((.44, .56, .27)), s.step(n2, .55, .70, 0, .5)); h = n2; bst = .2; rough = .65; hi = lin((.50, .62, .32)); hs = .5; inkc = lin((.13, .26, .085))
'''
_R = _R.replace("NEW = '''", "NEW = '''" + MINE).replace("W + '/photoround/'", "W + '/polish/'").replace("SZ = {'wood': int(a[0]), 'soft': int(a[1]), 'sign': 1024}", "SZ = {'smith': int(a[0]), 'food': int(a[1])}")
exec(compile(_R, 'photoround part', 'exec'))
rad = math.radians

# ---------------------------------------------------------------- shapes
def capdisc(g, c, n_, r, m=12, mat='cut'):
    """end grain: rings around the heart, own coordinates so the rings are round"""
    c, n_ = V(c), V(n_).normalized(); x = n_.orthogonal().normalized(); y = n_.cross(x); ph = U(0, 6); hx, hy = U(-.12, .12) * r, U(-.12, .12) * r
    p = [(cos(2 * pi * j / m + ph) * r * U(.97, 1.0), sin(2 * pi * j / m + ph) * r * U(.97, 1.0)) for j in range(m)]; b = len(g.p)
    g.add([c + n_ * .012] + [c + x * u + y * v for u, v in p], [[0, 1 + j, 1 + (j + 1) % m] for j in range(m)], mat, .5); q = 40 * int(U(0, 9)); g.p[b] = V((0, 0, q))
    for j, (u, v) in enumerate(p): g.p[b + 1 + j] = V((u - hx, v - hy, q))
def rr(hx, hy, n=12, e=.32):
    o = []
    for j in range(n): q = 2 * pi * (j + .5) / n; o.append((math.copysign(abs(cos(q)) ** e, cos(q)) * hx, math.copysign(abs(sin(q)) ** e, sin(q)) * hy))
    return o
def capring(g, ring, n_):
    """end grain on exactly the ring that the bark ends with"""
    c = sum((V(p) for p in ring), V()) / len(ring); n_ = V(n_).normalized(); x = n_.orthogonal().normalized(); y = n_.cross(x); m = len(ring); hx, hy = U(-.05, .05), U(-.05, .05); b = len(g.p); q = 40 * int(U(0, 9)); vs = [c + n_ * .012] + [V(p) for p in ring]
    fs = [[0, 1 + j, 1 + (j + 1) % m] for j in range(m)]; e = [vs[i] for i in fs[0]]; g.add(vs, fs if (e[1] - e[0]).cross(e[2] - e[0]).dot(n_) > 0 else [k_[::-1] for k_ in fs], 'cut', .5)
    for j, p in enumerate(vs): g.p[b + j] = V((0 if j == 0 else (p - c).dot(x) - hx, 0 if j == 0 else (p - c).dot(y) - hy, q))
def log(g, p, q, r):
    p, q = V(p), V(q); m = 9; ph = U(0, 6); wb = [U(.95, 1.05) for _ in range(m)]; R_ = [[c + V((0, cos(2 * pi * j / m + ph), sin(2 * pi * j / m + ph))) * r * wb[j] * k_ for j in range(m)] for c, k_ in ((p, 1.0), (p.lerp(q, .5) + V((0, U(-.03, .03), U(-.02, .02))), U(.96, 1.03)), (q, U(.95, 1)))]
    loft(g, 'bark', R_, False, U(0, 1)); capring(g, R_[0], p - q); capring(g, R_[-1], q - p)

def anvil(g, x, y, z, a, tool):
    R = Matrix.Rotation(rad(a), 3, 'Z'); T = lambda u, v, t: V((x, y, z)) + R @ V((u, v, t)); m = 14; tp = 1.86; ph = U(0, 6); wb = [U(.96, 1.05) for _ in range(m)]
    loft(g, 'bark', [[T(cos(2 * pi * j / m + ph) * r * wb[j], sin(2 * pi * j / m + ph) * r * wb[j], h) for j in range(m)] for r, h in ((1.58, -.05), (1.46, .35), (1.40, 1.2), (1.40, 1.78), (1.34, tp))], False, .4); capring(g, [T(cos(2 * pi * j / m + ph) * 1.34 * wb[j], sin(2 * pi * j / m + ph) * 1.34 * wb[j], tp) for j in range(m)], (0, 0, 1))
    for h in (.55, 1.46): tube(g, 'iron', [T(cos(2 * pi * j / m + ph) * (1.43 if h < 1 else 1.41) * wb[j], sin(2 * pi * j / m + ph) * (1.43 if h < 1 else 1.41) * wb[j], h) for j in range(m)], .075, 6, False, .5, closed=True, flat=1.5)
    sec = [(.86, .58, tp), (.90, .62, tp + .05), (.88, .60, tp + .17), (.66, .42, tp + .27), (.46, .30, tp + .46), (.44, .28, tp + .60), (.62, .36, tp + .76), (.86, .43, tp + .88)]
    loft(g, 'iron', [[T(u, v, t) for u, v in rr(hx, hy)] for hx, hy, t in sec], True, .45)
    b0, b1 = tp + .82, tp + 1.30; prof = [(-1.36, .80, .80), (-1.30, 1.0, 1.0), (-.6, 1.0, 1.0), (.4, 1.0, 1.0), (.92, 1.0, 1.0), (.96, .90, .90)]   # face block with a thinner heel
    loft(g, 'iron', [[T(u, v * .46 * q, lerp(b0 + (.20 * ss(-.5, -1.3, u)), b1, .5) + w * (b1 - b0 - .20 * ss(-.5, -1.3, u)) / 2 * k_) for v, w in rr(1, 1, 12, .22)] for u, q, k_ in prof], True, .8)
    hn = [(.90, .37, .0), (1.12, .37, .0), (1.45, .31, .02), (1.80, .21, .07), (2.08, .11, .11), (2.22, .035, .13)]; tube(g, 'iron', [T(u, 0, b1 - .06 - r + e * .6) for u, r, e in hn], [r for _, r, _ in hn], 10, True, .75)
    box(g, 'char', T(-1.05, 0, b1 + .003), (.15, .15, .012), R, .004, 0, .1); box(g, 'char', T(-.80, .20, b1 + .003), (.09, .09, .012), R, .004, 0, .1)
    for s in (-1, 1): beam(g, 'iron', T(s * .98, -.52, tp + .02), T(s * .98, .52, tp + .02), .12, .10, .02, .004)
    if tool: hammer(g, T(-.25, .05, b1 + .17), R @ Matrix.Rotation(rad(24), 3, 'Z') @ Matrix.Rotation(rad(90), 3, 'X'), .8)
def hammer(g, c, R, s=1.0, kind=0, L=2.3):
    """head at c; handle runs down local -z; head lies along local x"""
    c = V(c); T = lambda u, v, t: c + R @ V((u * s, v * s, t * s)); tube(g, 'plank', [T(0, 0, .30), T(0, 0, 0), T(0, .01, -L * .5), T(.01, 0, -L)], [.075 * s, .075 * s, .065 * s, .095 * s], 8, True, .75)
    hh = (.24, .20, .32)[kind]; P_ = {0: [(-.58, .86), (-.54, 1.0), (-.28, 1.0), (-.18, .80), (.18, .80), (.30, 1.0), (.54, 1.0), (.58, .86)], 1: [(-.50, .85), (-.46, 1.0), (-.20, 1.0), (.12, .92), (.42, .50), (.62, .20)], 2: [(-.70, .88), (-.64, 1.0), (.64, 1.0), (.70, .88)]}[kind]
    loft(g, 'iron', [[T(u, v, w) for v, w in rr(hh * (q if kind != 1 else max(q, .25)), hh * (q if kind != 1 else 1), 10, .34)] for u, q in P_], True, .5); tube(g, 'cut', [T(0, 0, hh + .02), T(0, 0, hh + .07)], .06 * s, 6, True, .5)
def tongs(g, c, R, L=3.0, jaw=0):
    """reins hang from local z=0 down to the jaws at -L"""
    c = V(c); T = lambda u, v, t: c + R @ V((u, v, t)); pv = -L * .70
    for s in (-1, 1): tube(g, 'iron', [T(s * .15, -s * .03, -.02), T(s * .19, -s * .03, -.35), T(s * .13, -s * .03, L * -.45), T(s * .03, -s * .05, pv), T(-s * .17, -s * .03, pv - .22), T(-s * (.21 if jaw else .10), 0, pv - .5), T(-s * (.17 if jaw else .05), 0, -L + .08), T(-s * .03, 0, -L)], [.045, .042, .048, .078, .066, .062, .058, .04], 7, True, .45)
    rivet(g, 'iron', T(0, -.12, pv), R @ V((0, -1, 0)), .08, .05, 8, .8); rivet(g, 'iron', T(0, .12, pv), R @ V((0, 1, 0)), .08, .05, 8, .8)

def sword(g, c, R, L=4.1, w=.17):
    """guard at c, blade up local z, edge towards local +x, slight curve"""
    c = V(c); T = lambda u, v, t: c + R @ V((u, v, t)); cv = lambda t: -.22 * (t / L) ** 1.7; vs = [(0, 1), (L * .35, 1), (L * .7, .94), (L * .93, .86), (L * .975, .55), (L, .06)]
    loft(g, 'steel', [[T(cv(t) + w * (1 - 2 * (1 - q) * (1 if t > L * .9 else 0)), 0, t), T(cv(t) + .02, .042 * q, t), T(cv(t) - w * .92, .028 * q, t), T(cv(t) - w, 0, t), T(cv(t) - w * .92, -.028 * q, t), T(cv(t) + .02, -.042 * q, t)] for t, q in vs], True, .5)
    loft(g, 'bronze', [[T(u, v, t) for u, v in rr(.36 * q, .27 * q, 10, .7)] for t, q in ((-.075, .92), (-.05, 1), (.02, 1), (.045, .92))], True, .5); loft(g, 'bronze', [[T(u, v, t) for u, v in rr(.20, .075, 8, .6)] for t in (.03, .20)], True, .8)
    loft(g, 'leather', [[T(.03 * sin(t * 2) + u, v, t) for u, v in rr(.17 * q, .115 * q, 8, .7)] for t, q in ((-.06, 1.0), (-.5, .93), (-.95, .95), (-1.35, 1.02))], True, .3)
    for i in range(6):
        z_ = -.22 - .20 * i
        for s in (-1, 1): tube(g, 'rope', [T(-.17, s * .03, z_ + .07 * s), T(0, s * .125, z_), T(.17, s * .03, z_ - .07 * s)], .026, 4, False, .7)
    loft(g, 'bronze', [[T(u, v, t) for u, v in rr(.185 * q, .13 * q, 8, .7)] for t, q in ((-1.30, 1), (-1.42, 1.02), (-1.48, .8))], True, .5)

# ---------------------------------------------------------------- everything of the smithy that was blocks and balls, one mesh
def smithset():
    g = Geo('smithset'); random.seed(301); G0 = .5
    # wall tools under the old rail (rail at z 7.9, wall face x -14.05); local u -> +y, out -> +x
    RW = Matrix(((0, -1, 0), (1, 0, 0), (0, 0, 1))); xw = -13.60; zr = G0 + 7.08
    for i, (u, k_) in enumerate(((-2.75, 'h0'), (-1.70, 't0'), (-.65, 'h1'), (.50, 't1'), (1.60, 'h2'), (2.75, 'p'))):
        y = .2 + u
        for s in ((-.13, .13) if k_[0] == 'h' else (0,)): tube(g, 'iron', [(-13.92, y + s, 7.86), (-13.75, y + s, 7.80), (xw - .20, y + s, 7.56), (xw - .06, y + s, 7.30), (xw + .12, y + s, 7.28), (xw + .20, y + s, 7.42)], .035, 5, True, .4)
        if k_[0] == 'h': hammer(g, (xw + .04, y, 7.52 if k_ != 'h2' else 7.62), RW, 1.0 if k_ != 'h1' else .85, int(k_[1]), (2.5, 2.4, 3.0)[int(k_[1])])
        elif k_[0] == 't': tongs(g, (xw + .08, y, 7.22), RW, 3.1 if k_ == 't0' else 2.7, int(k_[1])); tube(g, 'iron', [(xw + .08 + .03 * sin(4 * pi * j / 14), y + cos(2 * pi * j / 14) * .25, 7.20 + sin(2 * pi * j / 14) * (.13 if j < 7 else .10)) for j in range(14)], .03, 5, True, .6, closed=True)
        else:
            tube(g, 'iron', [(xw + .06, y, 7.12), (xw + .06, y, 5.9), (xw + .05, y, 5.0), (xw + .05, y - .03, 4.62), (xw + .08, y + .12, 4.50), (xw + .10, y + .26, 4.62)], [.05, .045, .048, .05, .04, .02], 7, True, .5); tube(g, 'iron', [(xw + .06, y + sin(2 * pi * j / 10) * .13, 7.26 + cos(2 * pi * j / 10) * .14) for j in range(10)], .035, 5, True, .5, closed=True)
    # coal bin with a heap and a shovel
    cx, cy = -9.0, 1.75; w_, d_ = 4.2, 1.9
    for s in (-1, 1):
        for i, z in enumerate((.24, .66)): box(g, 'wood', (cx + U(-.03, .03), cy + s * (d_ / 2 - .06), G0 + z), (w_, .13, .40), (0, 0, U(-.5, .5)), .03, .01); box(g, 'wood', (cx + s * (w_ / 2 - .07), cy, G0 + z), (.13, d_ - .26, .39), (0, 0, 0), .03, .01)
        for e in (-1, 1): box(g, 'wood', (cx + s * (w_ / 2 - .05), cy + e * (d_ / 2 - .03), G0 + .50), (.24, .22, 1.04), (0, 0, 0), .035, .01, .15); [rivet(g, 'iron', (cx + s * (w_ / 2 - .05), cy + e * (d_ / 2 + .08), G0 + z), (0, e, 0), .05, .03, 6) for z in (.25, .72)]
    for q in range(3):
        nx, ny = (10, 6, 3)[q], (4, 3, 1)[q]
        for i in range(nx):
            for j in range(ny): lump(g, 'char', (cx + ((i + .5) / nx - .5) * (w_ - .5) * (1, .72, .42)[q] + U(-.08, .08), cy + ((j + .5) / ny - .5) * (d_ - .5) * (1, .72, .3)[q] + U(-.06, .06), G0 + .66 + .24 * q + U(-.05, .05)), U(.22, .33), (1.15, 1, .85), .26)
    p, q = V((cx - .9, cy - .25, G0 + 1.02)), V((cx - 2.0, cy - 1.15, G0 + 3.3)); d = (q - p).normalized(); tube(g, 'plank', [p + d * .35, (p + q) / 2, q], [.07, .065, .075], 7, True, .7); tube(g, 'plank', [q + V((.24, -.2, .0)), q, q - V((.24, -.2, .0))], .065, 6, True, .5); x_ = V((.64, -.77, 0)); y_ = d.cross(x_).normalized()
    loft(g, 'iron', [[p + d * t + x_ * (u * .42 * f) + y_ * (.10 * u * u + v) for u, v in ((-1, 0), (-.5, 0), (0, 0), (.5, 0), (1, 0), (1, .035), (.5, .035), (0, .035), (-.5, .035), (-1, .035))] for t, f in ((-.62, .80), (-.35, 1.0), (.22, 1.0), (.36, .45))], True, .4); tube(g, 'iron', [p + d * .25, p + d * .75], [.09, .085], 7, True, .4)
    # log pile, three courses between stakes
    for j in range(3):
        for i in range(6 - j): y = -3.45 + .64 * (i + .5 * j); z = G0 + .31 + .545 * j; r = U(.285, .315); log(g, (-13.45 + U(-.10, .10), y, z), (-9.25 + U(-.12, .12), y + U(-.03, .03), z + U(-.01, .02)), r)
    for s in (-1, 1):
        for x in (-12.4, -10.3): y = -1.85 + s * 1.98; beam(g, 'wood', (x, y + s * .02, G0 - .05), (x, y + s * .14, G0 + 1.75), .2, .2, .03, .01)
    # anvils on banded stumps
    anvil(g, -3, -1.2, G0, 20, True); anvil(g, 5.5, .5, G0, -12, False)
    # quench trough: planks, iron bands, water
    cx, cy, L, B_, H_ = 2.6, 7.6, 7.0, 2.4, 2.35
    for i in range(3):
        z = G0 + .16 + .37 + .74 * i
        for s in (-1, 1): box(g, 'wood', (cx + U(-.03, .03), cy + s * (B_ / 2 - .10), z), (L, .20, .725), (0, 0, 0), .035, .012); box(g, 'wood', (cx + s * (L / 2 - .32), cy, z), (.20, B_ - .4, .72), (0, 0, 0), .03, .01)
    for s in (-1, 1):
        for x in (-2.55, 0, 2.55): box(g, 'iron', (cx + x, cy + s * (B_ / 2 + .02), G0 + 1.27), (.24, .06, 2.16), (0, 0, 0), .015, .004); [rivet(g, 'iron', (cx + x, cy + s * (B_ / 2 + .05), G0 + z), (0, s, 0), .06, .04, 6) for z in (.5, 1.27, 2.0)]
        box(g, 'wood', (cx, cy + s * (B_ / 2 - .10), G0 + H_ + .09), (L + .16, .34, .14), (0, 0, 0), .035, .01, .8); box(g, 'wood', (cx + s * (L / 2 - .30), cy, G0 + H_ + .085), (.34, B_ - .52, .13), (0, 0, 0), .035, .01, .7)
    for x in (-2.6, 2.6): box(g, 'wood', (cx + x, cy, G0 + .08), (.5, B_ - .1, .22), (0, 0, 0), .04, .01, .1)
    nx, ny = 8, 3; vs = [(cx + (i / nx - .5) * (L - .8), cy + (j / ny - .5) * (B_ - .36), G0 + 2.02) for j in range(ny + 1) for i in range(nx + 1)]; g.add(vs, [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)], 'water', .5)
    tongs(g, (cx + 1.55, cy - 1.22, G0 + 3.75), Matrix.Rotation(rad(-14), 3, 'X') @ Matrix.Rotation(rad(8), 3, 'Y'), 2.9)
    # ingots on the lower shelf (top of the board z 6.82)
    def ingot(c, a, mat, f=1.0):
        R = Matrix.Rotation(rad(a), 3, 'Z'); loft(g, mat, [[V(c) + R @ V((u, v, t)) for u, v in rr(.25 * q, .52 * q ** .5, 10, .3)] for t, q in ((0, .97), (.03, 1.0), (.23, .82), (.27, .74), (.245, .60), (.24, .05))], True, U(.2, .9))
    for x0, mat, rows in ((1.30, 'iron', (3, 2)), (3.05, 'bronze', (3, 2, 1)), (4.90, 'iron', (3, 1))):
        for j, m in enumerate(rows): [ingot((x0 + .56 * (i + .5 * (rows[0] - m)), 9.32 + U(-.05, .05), 6.82 + .262 * j), U(-3, 3), mat) for i in range(m)]
    # swords on the two beams of the right wall (beam fronts x 13.73, z 6.9 and 8.9)
    for i in range(6):
        y = 4.8 - 3.75 + 1.5 * i; sword(g, (13.50, y, 7.16), Matrix.Rotation(rad(90 if i % 2 else -90), 3, 'Z') @ Matrix.Rotation(rad(U(-1, 1)), 3, 'Y'), 4.1 + U(-.2, .2))
        for s in (-1, 1): tube(g, 'wood', [(13.86, y + s * .245, 7.02), (13.40, y + s * .245, 7.05), (13.26, y + s * .245, 7.10)], .055, 6, True, .6); tube(g, 'wood', [(13.86, y + s * .30, 8.92), (13.40, y + s * .30, 8.95), (13.28, y + s * .30, 9.0)], .05, 6, True, .6)
    # work on the table (top z 3.40): an unfinished blade, a hammer, tongs, a whetstone
    M_ = Matrix.Rotation(rad(90), 3, 'X'); loft(g, 'steel', [[V((11.7 + .10 * sin(t / 5 * 3) + u * q, .2 + t, 3.435 + v)) for u, v in ((.17, 0), (0, .035), (-.17, .02), (-.17, -.02), (0, -.03))] for t, q in ((0, .45), (.8, .5), (.9, 1), (3.6, 1), (4.3, .8), (4.6, .1))], True, .2)
    hammer(g, (10.6, 4.9, 3.60), Matrix.Rotation(rad(12), 3, 'Z') @ M_, .8, 1); tongs(g, (10.75, .1 + 2.6, 3.47), Matrix.Rotation(rad(-8), 3, 'Z') @ Matrix.Rotation(rad(90), 3, 'X'), 2.6, 1); box(g, 'stone', (11.9, 5.55, 3.50), (.42, .95, .2), (0, 0, 14), .04, .01, .8)
    print('smithset tris', g.tris()); return g

# ---------------------------------------------------------------- food units (baked once, copied after the bake)
def fresh(v): return FRESH(v)
exec(compile('\n'.join(l for l in _F.replace("def fish(v):", "def FRESH(v):").replace("Geo(f'fish{v}')", "Geo(f'fresh{v}')").replace("'fish'", "'fresh'").split('\n') if not l.startswith("    tube(g, 'rope'")), 'fresh', 'exec'))
def ice():
    g = Geo('ice'); random.seed(311); nx, ny = 9, 8; W_, D_ = 2.52, 3.0; H = lambda i, j: U(.035, .075) if i in (0, nx) or j in (0, ny) else .10 + U(-.03, .09)
    vs = [((i / nx - .5) * W_ + (U(-.07, .07) if 0 < i < nx else 0), (j / ny - .5) * D_ + (U(-.07, .07) if 0 < j < ny else 0), H(i, j)) for j in range(ny + 1) for i in range(nx + 1)]; g.add(vs, [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)], 'ice', .5)
    for _ in range(16): lump(g, 'ice', (U(-1.1, 1.1), U(-1.35, 1.35), .14), U(.07, .13), (1, 1, .9), .3)
    return g
def fruit(v):
    g = Geo(('kaki', 'apple')[v]); random.seed(320 + v); m = 4; n = 8; r = .205; sq = (.80, .92)[v]; lathe(g, 'fruit', [(max(.015, r * sin(pi * i / m) * 1), -r * sq * cos(pi * i / m) - (.05 if i == m else 0)) for i in range(m + 1)], (0, 0, 0), n, (.2, .8)[v], True, .02)
    if v == 0:
        for i in range(4): q = pi / 2 * i + .3; e = V((cos(q), sin(q), 0)); f = V((-e.y, e.x, 0)); vs = [V((0, 0, r * sq - .035)), e * .075 + f * .055 + V((0, 0, r * sq - .005)), e * .15 + V((0, 0, r * sq - .03)), e * .075 - f * .055 + V((0, 0, r * sq - .005))]; g.add(vs, [[0, 3, 2, 1]], 'leaf', .3)
    tube(g, 'wood', [(0, 0, r * sq - .06), (.015, .01, r * sq + .06)], .016, 4, True, .2); return g
def cabbage():
    g = Geo('cabbage'); random.seed(330); ball(g, 'cabb', (0, 0, 0), .27, .3, .86, 8, 4)
    for i in range(5):   # outer leaves, thin shells that stand off at the rim
        a_ = 2 * pi * i / 5 + U(-.2, .2); P_ = lambda da, t, o: V((cos(a_ + da) * sin(t) * (.285 + o), sin(a_ + da) * sin(t) * (.285 + o), -cos(t) * (.25 + o))); g_ = [[P_(da * w, t, o + (.03 * abs(da) if t > 1.2 else 0)) for da in (-.72, 0, .72)] for t, w, o in ((.45, .6, .0), (1.2, 1.0, .02), (1.9, .72, .075))]
        vs = [p for r_ in g_ for p in r_]; F = [[r_ * 3 + j, r_ * 3 + j + 1, (r_ + 1) * 3 + j + 1, (r_ + 1) * 3 + j] for r_ in range(2) for j in range(2)]; g.add(vs, F, 'cabb', .85); g.add([p * .985 for p in vs], [f[::-1] for f in F], 'cabb', .95)
    return g
def daikon():
    """root along -z, leaves up; 1.6 long"""
    g = Geo('daikon'); random.seed(340); tube(g, 'daik', [(0, 0, .02), (0, 0, -.05)], [.06, .115], 8, True, .95); tube(g, 'daik', [(0, 0, -.05), (.01, 0, -.30), (.03, .01, -.70), (.02, .0, -.95), (.05, .0, -1.12)], [.115, .14, .125, .065, .012], 8, False, .3)
    for i in range(5):
        a_ = 2 * pi * i / 5; e = V((cos(a_), sin(a_), 0)); f = V((-e.y, e.x, 0)); prs = [(e * .02 + V((0, 0, .0)), .03), (e * .07 + V((0, 0, .18)), .035), (e * .15 + V((0, 0, .36)), .10), (e * .27 + V((0, 0, .52)), .09), (e * .42 + V((0, 0, .58)), .01)]
        vs = [c + f * s * w for c, w in prs for s in (-1, 1)]; F = [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(4)]; g.add(vs, F, 'leaf', U(.2, .9)); g.add(vs, [q[::-1] for q in F], 'leaf', U(.2, .6))
    return g
def rim():
    g = Geo('rim'); random.seed(350); n = 20; tube(g, 'rope', [(cos(2 * pi * j / n), sin(2 * pi * j / n), .018 * (-1) ** j) for j in range(n)], .125, 7, False, .6, closed=True, flat=1.0); return g
def coil():
    """neat coil of rope on the planks, loose end beside it"""
    g = Geo('coil'); random.seed(360); P_ = []; n = 14
    for lay, (r0, r1, z) in enumerate(((1.12, .52, .09), (.60, 1.02, .255))):
        tn = 4 if lay == 0 else 3
        for j in range(tn * n + 1): u = j / (tn * n); r = lerp(r0, r1, u) * (1 + .012 * sin(j * 2.3)); a_ = 2 * pi * (j / n) + (0 if lay == 0 else 0); P_.append(V((cos(a_) * r, sin(a_) * r, z + .012 * sin(j * 1.7))))
    P_ += [V((1.22, .22, .12)), V((1.38, .62, .08)), V((1.30, 1.0, .08)), V((1.05, 1.22, .08))]; tube(g, 'rope', P_, .085, 6, True, .6, cuts=3.0); print('coil tris', g.tris()); return g

# ---------------------------------------------------------------- bake
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = False; sc.render.bake.margin = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10; sc.cycles.max_bounces = 2
SETS = {'smith': [smithset], 'food': [lambda: FRESH(0), lambda: FRESH(1), ice, lambda: fruit(0), lambda: fruit(1), cabbage, daikon, rim, coil]}
SETS = {k: v for k, v in SETS.items() if ONLY is None or k in ONLY}
bk = _S[_S.index('def bake(name, objs, size):'):_S.index('for name in SETS:\n')]; exec(compile(bk, 'bake', 'exec'))
OB = {}; info = json.load(open(O + 'info.json')) if os.path.exists(O + 'info.json') else {}
def note(o): b = [V(c) for c in o.bound_box]; o.data.calc_loop_triangles(); info[o.name] = dict(tris=len(o.data.loop_triangles), min=[round(min(c[i] for c in b), 4) for i in range(3)], max=[round(max(c[i] for c in b), 4) for i in range(3)])
for name, fs_ in SETS.items(): OB[name] = [make(f()) for f in fs_]; pack(OB[name], SZ[name])
for name in SETS: bake(name, OB[name], SZ[name])
for l in OB.values():
    for o in l:
        for at_ in ('tint', 'loc'): q = o.data.attributes.get(at_); q and o.data.attributes.remove(q)
def out(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.export_scene.gltf(filepath=O + o.name + '.glb', use_selection=True, export_image_format='NONE', export_yup=True, export_materials='NONE', export_vertex_color='NONE')
def E(x=0, y=0, z=0): return Matrix.Rotation(rad(z), 4, 'Z') @ Matrix.Rotation(rad(y), 4, 'Y') @ Matrix.Rotation(rad(x), 4, 'X')
def put(cp, n_, loc, R=None, s=1.0):
    q = bpy.data.objects[n_].copy(); q.data = q.data.copy(); sc.collection.objects.link(q); S_ = s if isinstance(s, tuple) else (s,) * 3; q.matrix_world = Matrix.Translation(V(loc)) @ (R or Matrix.Identity(4)) @ Matrix.Diagonal((*S_, 1)); cp.append(q)
def join(cp, name):
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in cp]; bpy.context.view_layer.objects.active = cp[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.ops.object.join(); r = bpy.context.object; r.name = r.data.name = name; OB.setdefault('mix', []).append(r)
def lay(cp, i, c, a, s=.8, roll=0, pitch=0):
    """lying fish, middle of the body at c, head towards angle a (0 = +y), broad side up"""
    R = E(0, 0, a) @ E(-90 + pitch, 0, 0) @ E(0, 0, roll); m = R @ V((0, 0, 1.35 * s)); put(cp, f'fresh{i % 2}', V(c) - m, R, s)
if 'food' in OB:
    random.seed(401); Uu = random.uniform
    # market table 7.7 x 3.2, z=0 is the table board
    cp = []; [put(cp, 'ice', (x, 0, 0), E(0, 0, 180 * (i % 2)), (1.0, 1.03, 1.0)) for i, x in enumerate((-2.53, 0, 2.53))]
    for j, y in enumerate((-.72, .74)):
        for i in range(8): lay(cp, i + j, (-3.33 + .95 * i + Uu(-.05, .05), y + Uu(-.04, .04), .24), Uu(-8, 8) + 14 * (-1) ** j + (180 if j else 0), .56 + Uu(-.03, .04), Uu(-12, 12))
    join(cp, 'fishtable')
    # stall_a, coordinates of round2.stall(): three trays and the row of hanging fish
    cp = []
    for i, x in enumerate((-3.1, 0, 3.1)):
        put(cp, 'ice', (x, -.9, 3.50), E(0, 0, 180 * (i % 2)), (.99, .795, .8)); [lay(cp, i + j, (x - .78 + .52 * j + Uu(-.03, .03), -.9 + Uu(-.06, .06), 3.70 + .02 * (j % 2)), Uu(-7, 7) + (180 if i == 1 else 0), .70 - .04 * i, Uu(-14, 14)) for j in range(4)]
    [put(cp, f'fresh{i % 2}', (-3.6 + 1.2 * i, 2.8, 10.52 - 2.6 * .78), E(0, Uu(-3, 3), 90 + Uu(-20, 20)), .78) for i in range(7)]; join(cp, 'stallfish')
    # one basket (radius 1, z=0 = fill height)
    def pile(cp, c, r, seed):
        random.seed(seed)
        for i, (x, y, z, a_, p) in enumerate(((-.28, -.10, .06, 20, 6), (.26, .06, .08, 200, 5), (.0, .20, .24, 75, 8), (-.05, -.24, .26, 262, 7), (.10, .02, .42, 140, 10))): lay(cp, i, (c[0] + x * r, c[1] + y * r, c[2] + z * r), a_ + random.uniform(-8, 8), .56 * r, random.uniform(-15, 15), p)
    cp = []; pile(cp, (0, 0, 0), 1, 5); join(cp, 'fishpile')
    cp = []; [put(cp, 'rim', (x, y, h + .02), E(0, 0, 25 * i), (r, r, r ** .5)) for i, (x, y, r, h) in enumerate(((0, 0, 1.2, 1.7), (2.6, .4, 1.0, 1.4), (1.3, -1.9, .9, 1.2)))]; pile(cp, (0, 0, 1.7 * .67), 1.05, 5); pile(cp, (1.3, -1.9, 1.2 * .67), .79, 9); join(cp, 'basketfish')
    # crate lid 2.3 x 2.3 at z=0
    random.seed(77); cp = []; put(cp, 'ice', (0, 0, -.02), None, (.80, .67, .85)); [lay(cp, i, (-.72 + .48 * i, Uu(-.05, .05), .20), Uu(-6, 6) + (180 if i % 2 else 0), .62, Uu(-14, 14)) for i in range(4)]; join(cp, 'cratefish')
    # vegetables: unit basket s=1, z=0 is the bottom of the basket
    def veg(cp, c, s, k, seed):
        random.seed(seed); rnd = lambda q=180: E(Uu(-25, 25), Uu(-25, 25), Uu(-q, q)); c = V(c)
        if k in ('kaki', 'apple'):
            for r_, m, z in ((.52, 8, .56), (.20, 3, .60), (.33, 5, .84), (.0, 1, 1.04)): [put(cp, k, c + V((cos(2 * pi * j / m + z * 7) * r_, sin(2 * pi * j / m + z * 7) * r_, z + Uu(-.02, .02))) * s, rnd(), s * Uu(.94, 1.06)) for j in range(m)]
        elif k == 'cabbage':
            for r_, m, z in ((.44, 5, .66), (.0, 1, .70), (.22, 3, 1.00)): [put(cp, k, c + V((cos(2 * pi * j / m + z * 5) * r_, sin(2 * pi * j / m + z * 5) * r_, z)) * s, rnd(), s * Uu(.92, 1.05)) for j in range(m)]
        else:
            for j in range(7): put(cp, 'daikon', c + V((-.34 + .115 * j, Uu(-.08, .02) + .22, .62 + .13 * (j % 2) + .05 * (3 - abs(3 - j)))) * s, E(0, 0, Uu(-10, 10)) @ E(-72 + Uu(-6, 6), 0, Uu(0, 360)), s * .92)
    for k in ('kaki', 'cabbage'): cp = []; veg(cp, (0, 0, 0), 1, k, 3); join(cp, 'bk_' + k)
    cp = []; [veg(cp, (x, y, 3.1), .95, f, 11 + i) for i, (x, y, f) in enumerate(((-3.4, -1.6, 'kaki'), (-1.2, -1.6, 'cabbage'), (1.0, -1.6, 'daikon'), (3.2, -1.6, 'cabbage'), (-2.3, .1, 'daikon'), (0, .1, 'apple'), (2.3, .1, 'kaki')))]; random.seed(5)
    for i in range(7): x = -3.4 + 1.1 * i; put(cp, 'daikon', (x - .10, 2.8, 10.35), E(0, 7, Uu(0, 360)), 1.05); put(cp, 'daikon', (x + .11, 2.82, 10.22), E(0, -8, Uu(0, 360)), 1.0); put(cp, 'rim', (x, 2.81, 10.42), E(0, 0, 0), (.10, .10, .28))
    join(cp, 'stallveg')
for l in OB.values():
    for o in l: o.data.name = o.name; note(o); out(o)
json.dump(info, open(O + 'info.json', 'w'), indent=1); print(json.dumps(info), flush=True)
for name in SETS:
    for c in ('color', 'normal', 'roughness'):
        i = bpy.data.images.load(O + f'{name}_{c}.png')
        if c != 'color': i.colorspace_settings.name = 'Non-Color'
        if i.size[0] > 1024: i.scale(1024, 1024); i.filepath_raw = O + f'{name}_{c}_1k.png'; i.file_format = 'PNG'; i.save()
# ---------------------------------------------------------------- views
bpy.ops.mesh.primitive_plane_add(size=120); pl = bpy.context.object; m = bpy.data.materials.new('G'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.12, .145, .16, 1); pl.data.materials.append(m)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.60, .66, .70, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = 2.8; l.data.angle = .2; l.rotation_euler = (rad(48), 0, rad(-32)); sc.collection.objects.link(l)
for o in bpy.data.objects: o.hide_render = False
AT = {'fishtable': (40, 0, 0), 'stallfish': (52, 0, 0), 'fishpile': (40, -6, 0), 'basketfish': (46, -6, 0), 'cratefish': (36, -6, 0), 'bk_kaki': (33, -6, 0), 'bk_cabbage': (30.5, -6, 0), 'stallveg': (64, 0, 0), 'coil': (28, -6, 0)}
for n_ in ('fresh0', 'fresh1', 'ice', 'kaki', 'apple', 'cabbage', 'daikon', 'rim'):
    if n_ in bpy.data.objects: bpy.data.objects[n_].location = (0, 80, 0)
for n_, p in AT.items():
    if n_ in bpy.data.objects: bpy.data.objects[n_].location = p
sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
VW = {'smith': {'tools': ((-7.0, .2, 6.6), (-13.8, .2, 6.2), 34), 'anvil': ((-1.5, -8, 5.2), (-3, -1.2, 2.2), 45), 'bin': ((-6, -7.5, 5.5), (-10.5, -.4, 1.3), 38), 'trough': ((4.5, 1.6, 6.8), (3, 8.4, 4), 32), 'swords': ((7.0, 4.8, 8.2), (13.6, 4.8, 8), 34), 'table': ((8.2, .4, 6.4), (11.3, 2.8, 3.4), 40)},
      'food': {'table': ((40, -7, 4.6), (40, 0, .2), 44), 'stallfish': ((52, -9, 6.5), (52, 0, 6.2), 34), 'small': ((37.5, -14.5, 5), (37.5, -5.6, .3), 32), 'baskets': ((46.6, -12, 5), (47, -6.4, 1), 40), 'stallveg': ((64, -7.5, 6.6), (64, 0, 6), 30)}}
for name in SETS:
    for n_, (p, t_, ln) in VW[name].items():
        cam.data.lens = ln; cam.location = p; cam.rotation_euler = (V(t_) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = 1000, 700; sc.render.filepath = O + f'view_{name}_{n_}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE', flush=True)
