# KuraiAccessories 2026-12-23: the pieces. Every function gives one Piece. python (in Blender) pieces.py <set> [nobuild] [only=Name]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from acc_kit import *
import acc_kit
LT = lambda **k: M('leather', '#d6cec5', 1, **k)            # leather that takes the colour
LF = lambda **k: M('leather', LEA, 0, **k); LD = lambda **k: M('leather', LEAD, 0, **k)
CT = lambda **k: M('cloth', GREY, 1, **k); CV = lambda **k: M('canvas', GREY, 1, **k); ME = lambda **k: M('metal', MET, 0, **k)
def lay(x, out, y): return np.stack([unit(x), unit(out), unit(y)], 1)     # for lathe: its axis points 'out'
def axis(d, up=(0, 1, 0)): B = basis(d, up); return np.stack([B[:, 0], B[:, 2], B[:, 1]], 1)
CORE = lambda P, h=(.8, .8, .3): unit(P - np.clip(P, -A3(*h), A3(*h)))
def squ(phi, rx_, rz_, e=3.2): c, s = np.cos(np.radians(phi)), np.sin(np.radians(phi)); return np.sign(c) * np.abs(c) ** (2 / e) * rx_, np.sign(s) * np.abs(s) ** (2 / e) * rz_

def armstrap(p, y, wd, mat, t=.022): P, N = ringrect(.585, .662, .13, y); P[:, 0] += .072; p.strap(P, N, wd, t, mat)
# ---------------------------------------------------------------- head
def goggles(name, y, w=1.3):
    p = Piece(name, 'Head', w); P, N = ringhead(y, .030, 26); p.strap(P, N, .115, .022, CV(fold=.3), crown=.006)
    first = None
    for s in (1, -1):
        a = 18.5 * s; c = onhead(a, y, .02); n = headnormal(a)
        if s == 1:
            k0 = len(p.parts); p.lathe([(.176, -.06), (.186, .0), (.176, .035)], LF(stitch=0), c, axis(n), 14); p.lathe([(.168, .03), (.172, .085), (.158, .105), (.134, .105), (.126, .080)], ME(rust=.15), c, axis(n), 16); p.lathe([(.127, .082), (.08, .095), (0, .100)], M('glass', '#2b4a4c'), c, axis(n), 14)
            q = c + n * .06; e = np.cross((0, 1, 0), n); p.rbox(q + e * .19 * (1 if e[0] > 0 else -1), (.07, .10, .05), ME(rust=.15), basis(n), .012, 1); k1 = len(p.parts)
        else:
            for k in range(k0, k1): p.again(k, mirror=True)
    c = onhead(0, y, .085); p.rbox(c, (.10, .045, .03), ME(rust=.15), b=.01, seg=1); return p
# ---------------------------------------------------------------- face
def halfmask(name='HalfMask'):
    p = Piece(name, 'Head', 1.15); n = 30; a = np.linspace(0, 360, n + 1)[:-1]; b = np.minimum(a, 360 - a); top = np.interp(b, [0, 14, 40, 75, 110, 180], [.02, -.01, -.10, -.06, -.02, -.10]); rows = []
    for t in (0, .10, .24, .40, .58, .78, 1.):
        y = top * (1 - t) - .64 * t; r = np.maximum(headr(np.clip(y, -.59, .59), .035), .50); r = r + .085 * np.exp(-(b / 15) ** 2) * np.exp(-((y + .13) / .12) ** 2) + .012 * np.sin(a * .12 + t * 9); q = np.radians(a); rows.append(np.stack([np.sin(q) * r, y, -np.cos(q) * r], 1))
    p.sheet(np.stack(rows), .03, CT(dir=(1.5, 9), fold=1.25), cc=True); return p
# ---------------------------------------------------------------- neck
def wound(p, y, rx_, rz_, r, flat, mat, seed=0, n=26, tilt=.05, m=8):
    t = np.linspace(0, 2 * pi, n, endpoint=False); g = np.random.default_rng(seed); w = sum(g.uniform(.3, 1) * np.sin(k * t + g.uniform(0, 6)) for k in (2, 3, 5)) * .010
    P = np.stack([np.sin(t) * (rx_ + w), y + tilt * -np.cos(t) * -1 + w, -np.cos(t) * (rz_ + w)], 1); return p.tube(P, r * (1 + 4 * w), mat, m, closed=True, up=(0, 1, 0), flat=flat)
def tail(p, top, down, wd, mat, z=.06, seed=0, rows=9, cols=5, t=.035, side=(1, 0, 0), out=(0, 0, 1), flare=1.15, w=1.0):
    """hanging cloth end from point top to point down"""
    g = np.random.default_rng(seed); top, down = A3(*top), A3(*down); s_, o_ = unit(side), unit(out); G = []; ph = g.uniform(0, 6)
    for i, v in enumerate(np.linspace(0, 1, rows)):
        c = top * (1 - v) + down * v + s_ * .05 * np.sin(v * 5 + ph) + o_ * .03 * np.sin(v * 6 + ph); k = np.linspace(-.5, .5, cols); wv = np.sin(k * 7 + ph + v * 2) * z * (.4 + v); G.append([c + s_ * a * wd * (.72 + (flare - .72) * sm(0, .35, v)) + o_ * b for a, b in zip(k, wv)])
    p.sheet(np.array(G), t, mat, back=True, out=('d', out), w=w)
def scarf(name='ScarfRing'):
    p = Piece(name, 'Torso', .85); m = CT(dir=(1.2, 5), fold=1.5, stitch=0); wound(p, 1.16, .93, .86, .135, 1.25, m, 1); wound(p, 1.33, .84, .80, .115, 1.2, m, 5, tilt=-.05); return p
def scarftails(name='ScarfTails'):
    p = Piece(name, 'Torso', .85); c = CT(fold=1.3, dir=(5, 1.1), trim=.07); tail(p, (-.20, 1.20, .90), (-.30, -.42, .93), .44, c, seed=2); tail(p, (.12, 1.18, .95), (.22, .10, 1.0), .40, c, seed=4); return p
# ---------------------------------------------------------------- shoulders
def lame(p, rows, mat, rad_=.72, span=90, cols=13, t=.03, cx=.02, cloth=None):
    ph = np.linspace(-span, span, cols); G = []
    for y, k in rows: x, z = squ(ph, rad_ * k, rad_ * .93 * k); G.append(np.stack([cx + x, np.full(cols, y) - .05 * (np.abs(ph) / span) ** 2 * (1 if y < .95 else 0), z], 1))
    p.sheet(np.array(G), t, mat, out=(0, .3, 0)); return np.array(G)
def plates(name='SteelPlates'):
    p = Piece(name, 'Right Arm', 1.0); s = ME(trim=.035)
    lame(p, [(.40, .985), (.34, 1.00), (.12, 1.05)], s, .72); lame(p, [(.72, .99), (.64, 1.005), (.38, 1.06)], s, .735); lame(p, [(1.175, .30), (1.165, .70), (1.10, .92), (.98, 1.0), (.66, 1.075)], s, .74)
    c = CT(stitch=0, fold=.4)
    for ph in (-62, -24, 24, 62):
        for y, r in ((.655, .80), (.375, .785)): x, z = squ(np.array([ph]), r, r * .93); n = unit(A3(cos(rad(ph)), 0, sin(rad(ph)))); p.rbox((x[0] + .02, y - .05 * (abs(ph) / 96) ** 2, z[0]), (.085, .13, .014), c, basis(n), .012, 1, skip=('z-',))
    for ph in (-80, -43, 0, 43, 80): x, z = squ(np.array([ph]), .755, .755 * .93); n = unit(A3(cos(rad(ph)), .15, sin(rad(ph)))); p.rivet((x[0] + .02, .86 - .05 * (abs(ph) / 96) ** 2, z[0]), n, .026)
    armstrap(p, .30, .13, LF()); return p
# ---------------------------------------------------------------- hands
def gloves(name='FinglessGloves'):
    p = Piece(name, 'Right Arm', 1.0); rows = []
    for y, h in ((-.52, .59), (-.58, .575), (-.68, .552), (-.78, .55), (-.875, .55)): P, N = ringrect(h, h, .11, y, 3, 1); rows.append(P)
    p.sheet(np.array(rows), .028, LT(at=.032), cc=True); P, N = ringrect(.566, .566, .12, -.625); p.strap(P, N, .085, .022, LD()); p.buckle((.592, -.625, .16), np.stack([A3(0, 0, 1), A3(0, 1, 0), A3(1, 0, 0)], 1), .10, .10)
    p.rbox((.566, -.775, 0), (.66, .165, .055), ME(), basis((1, 0, 0)), .018, 2, skip=('z-',), puff=.012)
    for z in (-.21, -.07, .07, .21): p.rivet((.598, -.785, z), (1, 0, 0), .034)
    return p
# ---------------------------------------------------------------- back
def scroll(p, c, d, L, r, band=None, up=(0, 1, 0), paper='#b7a988', knob='#5e3a2b', w=1.0, n_=11):
    B = axis(d, up); k0 = len(p.parts); h = L / 2; p.lathe([(r * .30, -h), (r * .92, -h), (r, -h + .015), (r, h - .015), (r * .92, h), (r * .30, h)], M('paper', paper), c, B, n_, w)
    e = .085; n = lambda s: [(r * .42, s * h), (r * .42, s * (h + e * .35)), (r * .66, s * (h + e * .45)), (r * .66, s * (h + e)), (r * .50, s * (h + e * 1.2)), (0, s * (h + e * 1.25))]
    p.lathe(n(1), M('paint', knob, rough=.4, chip=.6), c, B, 8, w * .9); p.lathe(n(-1), M('paint', knob, rough=.4, chip=.6), c, B, 8, w * .9)
    for q in band or (): p.lathe([(r, q - .065), (r + .014, q - .055), (r + .014, q + .055), (r, q + .065)], CT(stitch=0, fold=.4), c, B, n_, w)
    return range(k0, len(p.parts))
def rack(name='ScrollRack'):
    p = Piece(name, 'Torso', .95); p.rbox((0, .13, .755), (1.02, 1.02, .07), LF(at=.04), b=.03, skip=('z-',)); ks = scroll(p, (0, .14, .94), (0, 1, 0), 1.18, .145, (.40, -.40), up=(0, 0, 1))
    for x, y in ((-.325, -.05), (.325, .03)):
        for k in ks: p.again(k, ry(140 * np.sign(x)), (x, .14 + y, .94), about=(0, .14, .94))
    for y in (.36, -.12):
        P = spline([(-.56, y, .73), (-.52, y, .92), (-.38, y, 1.09), (-.25, y, 1.09), (-.165, y, 1.02), (-.08, y, 1.09), (.08, y, 1.09), (.165, y, 1.02), (.25, y, 1.09), (.38, y, 1.09), (.52, y, .92), (.56, y, .73)], 24); N = np.gradient(P, axis=0); N = np.stack([-N[:, 2], 0 * N[:, 0], N[:, 0]], 1); p.strap(P + unit(N) * .004, N, .10, .022, LD(), closed=False, ends=False); p.buckle((-.32, y, 1.125), np.stack([A3(1, 0, 0), A3(0, 1, 0), A3(0, 0, 1)], 1), .11, .13)
    return p
def harness(name='Harness'):
    p = Piece(name, 'Torso', .85); K = [(.46, .42, .73), (.47, 1.0, .73), (.49, 1.28, .50), (.50, 1.335, .05), (.50, 1.26, -.46), (.52, 1.02, -.78), (.56, .62, -.90), (.72, .22, -.90), (.98, .02, -.78), (1.17, -.06, -.48), (1.19, -.08, 0), (1.17, -.04, .46), (.95, .06, .70), (.52, .16, .73)]
    P = spline(K, 40); k = p.strap(P, CORE(P), .15, .028, LT(), closed=False, crown=.004); p.buckle((.555, .70, -.925), basis((0, .1, -1))[:, [1, 0, 2]], .13, .17); p.again(k, mirror=True); p.buckle((-.555, .70, -.925), basis((0, .1, -1))[:, [1, 0, 2]], .13, .17)
    P = np.array([(x, .50, -.925 - .02 * (1 - (x / .56) ** 2)) for x in np.linspace(-.56, .56, 8)]); p.strap(P, np.tile((0, 0, -1.), (8, 1)), .11, .024, LT(), closed=False); p.buckle((0, .50, -.965), np.stack([A3(1, 0, 0), A3(0, 1, 0), A3(0, 0, -1)], 1), .15, .15); return p
# ---------------------------------------------------------------- waist
def pouch(p, c, size, out=(0, 0, 1), mat=None, flap=None, straps=1, w=1.0, fl=.55, sg=2):
    B = basis(out); W, H, D = size; c = A3(*c); at = lambda x, y, z: c + B @ A3(x, y, z); k0 = len(p.parts); mat = mat or LT(); flap = flap or mat
    p.rbox(at(0, 0, D / 2), (W, H, D), mat, B, .045, sg, puff=.035, taper=-.0, w=w, skip=('z-',)); p.rbox(at(0, H * (.5 - fl / 2) + .012, D + .022), (W + .03, H * fl, .035), flap, B, .016, sg, puff=.03, w=w, skip=('z-',)); p.rbox(at(0, H / 2 + .012, D / 2 + .01), (W + .03, .035, D + .03), flap, B, .014, 1, w=w * .8)
    for x in ([0] if straps == 1 else [-W * .28, W * .28]): p.rbox(at(x, H * (.5 - fl) + .02, D + .060), (.075, H * fl * .95, .022), LD(), B, .008, 1, w=w * .9, skip=('z-',)); p.buckle(at(x, H * (.5 - fl) + .02, D + .070), B, .10, .085)
    return range(k0, len(p.parts))
def backpouch(name='BackPouch'):
    p = Piece(name, 'Torso', 1.15); pouch(p, (-.44, -.87, .76), (.78, .54, .27), straps=2)
    for x in (-.70, -.18): p.rbox((x, -.80, .765), (.10, .58, .05), LD(), b=.012, seg=1)
    return p
# ---------------------------------------------------------------- legs
def squring(a, R_, y, e=3.0):
    '''closed path round a leg that hugs the plates: a = 0 in front'''
    x, z = squ(a, 1., 1., e); P = np.stack([z * R_, np.full(len(a), y), -x * R_], 1); T_ = np.roll(P, -1, 0) - np.roll(P, 1, 0); N = np.stack([T_[:, 2], 0 * T_[:, 0], -T_[:, 0]], 1); N = N * np.sign((N * P).sum(1, keepdims=True)); return P, unit(N)

def legplate(ys, r, span, cols, lift=0., top=None, bump=None, e=5.0):
    """rows of a plate round the front of a leg; the side edges bend in until they touch the leg"""
    ph = np.linspace(-span, span, cols); u = ph / span; G = []
    for i, y in enumerate(ys):
        k = i / (len(ys) - 1); x, z = squ(ph, 1., 1., e); R_ = r + lift * (1 - np.abs(u) ** 6) * (1 - .55 * abs(2 * k - 1) ** 6); b = bump(u, k) if bump else 0; G.append(np.stack([z * R_, np.full(cols, float(y)) + (top(u, k) if top else 0), -x * R_ - b], 1))
    return np.array(G)
def shins(name='ShinGuards'):
    p = Piece(name, 'Right Leg', 1.0); arc = lambda u, k: (.16 * (1 - np.abs(u) ** 1.8) - .05) * (1 - k) ** 2 - .05 * np.abs(u) ** 2 * k * -1; rib = lambda u, k: .050 * np.exp(-(u / .13) ** 2)
    p.sheet(legplate([.02, -.10, -.40, -.70], .640, 78, 15, .022, arc), .03, CV(fold=.5)); p.sheet(legplate([-.04, -.14, -.30, -.47, -.64], .640, 70, 15, .056, arc, rib), .03, ME(trim=.04))
    for y in (-.20, -.50): a = np.linspace(0, 360, 37)[:-1]; c = np.cos(np.radians(a)); R_ = .642 + .062 * sm(.25, .55, c); P, N = squring(a, R_, y, 5.0); P[:, 2] -= .050 * np.exp(-(((a + 180) % 360 - 180) / 9.) ** 2); p.strap(P, N, .10, .022, LF()); p.buckle((-.24, y, -.728), np.stack([A3(1, 0, 0), A3(0, 1, 0), A3(0, 0, -1)], 1), .13, .13)
    for y in (-.09, -.35, -.59):
        for x in (-.44, .44): p.rivet((x, y, -.690), (0, 0, -1), .024)
    return p

T, H_, RA, LA, RL, LL = 'Torso', 'Head', 'Right Arm', 'Left Arm', 'Right Leg', 'Left Leg'
SETS = {
    'acc_a': (lambda: [goggles('GogglesUp', .33), halfmask(), scarf(), scarftails(), plates(), gloves('FingerlessGlove'), rack(), harness(), backpouch(), shins('ShinGuard')],
              {'GogglesUp': [('GogglesUp', H_, 0)], 'HalfMask': [('HalfMask', H_, 0)], 'LongScarf': [('ScarfRing', T, 0), ('ScarfTails', T, 0)], 'SteelPlates': [('SteelPlates', RA, 0), ('SteelPlates', LA, 1)], 'Gloves': [('FingerlessGlove', RA, 0), ('FingerlessGlove', LA, 1)], 'ScrollRack': [('ScrollRack', T, 0), ('Harness', T, 0)], 'BackPouch': [('BackPouch', T, 0)], 'ShinGuards': [('ShinGuard', RL, 0), ('ShinGuard', LL, 0)]}),
}
if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--') + 1:]; tag = arg[0]; make, wear = SETS[tag]
    if 'nobuild' in arg: info = json.load(open(f'{R}/models/{tag}.json')); bpy.ops.wm.read_factory_settings(use_empty=True)
    else: info = build(tag, make())
    if 'nopic' not in arg:
        only = [a[5:].split(',') for a in arg if a.startswith('only=')]; preview(tag, info, wear, only=only[0] if only else None, vest='both' if 'both' in arg else 'bare' not in arg, out=f'{R}/checks/{tag}_only.png' if only else None, views=((25, 6), (205, 6)))
