"""sand_acc_waist 2026-12-25: waist accessories of Sand 7, 11, 48 and 51 (<nr>-hd.png, <nr>-hd-accessories.png). One new sheet, sand_acc_waist: painted at 2048, 1024 in the game.
hd.ps1 acc_sandwaist.py -A "paint" -Small sand_acc_waist      tools: acc_4446.py, acc_46.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
All on the torso, everything above y -.63 (there the moving cloth of 7, 9, 11, 12, 48, 52 hinges). Distances = off the body: dress of 7 .09 / .08 behind / .065 side, drape of 11 .15, tunic of 48 .07, inside of its coat .109, tie belt of 51 .13 behind.
Leather takes the dye; cord, wood, iron and paper have their own colour."""
import acc_4446 as C4
from acc_4446 import *
A = C4.A; Q = A.Q = 'sand_acc_waist'; SETS.clear()
A.SPEC = SPEC = dict(blt=(150, 17, 6.8), nar=(150, 8, 6.8), rol=(128, 94, 6.6), rl2=(128, 100, 6.6), bak=(84, 32, 7), pch=(28, 21, 12), pfl=(29, 14, 12), tng=(40, 11, 8), cor=(64, 14, 7), wen=(64, 14, 7), peg=(48, 14, 8), irn=(48, 8, 7), crd=(96, 8, 7))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
CRD, PEG, CORE, WEND, IRON = '#6f6759', '#82694d', '#b5ad98', '#574434', '#8d918f'
def calm(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
# ---------------------------------------------------------------- paint
def paint_belts():
    for n, sd, m in (('blt', 5101, 2.0), ('nar', 5102, 1.5), ('tng', 5103, 1.7)):
        p, c = new(n, sd, False, 1.1, HIDE); calm(c, .7); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; [stitches(c, [(-2, y), (w + 2, y)], (0,), 2.6, 1.4, .4) for y in (m, h - m)]
        if n == 'blt': [crease(c, *q) for q in ((30, 6, 41, 10, .5, 1.8), (92, 11, 104, 7, .5, 1.8), (128, 6, 137, 9, .4, 1.6))]
        lea(p, 1.04, .95)
def roll_(n, sd, strings=()):
    """x = round the roll (0 = below, 32 = outside, 64 = top), y = along it"""
    p, c = new(n, sd, True, 1.7, HIDE); calm(c, 1.1); w, h = c.w, c.h; m = c.rect(19, -9, 92, h + 9); c.layer(m, HIDE, 1.1, keep=.8, shadow=.6); c.hem(m, 1., .6); stitches(c, [(21.4, -2), (21.4, h + 2)], (0,), 2.6, 1.4, .4); ink(c, [(19, -2), (19, h + 2)], .45, .4)
    [stitches(c, [(-2, y), (w + 2, y)], (0,), 2.6, 1.4, .4) for y in (3., h - 3.)]; [ink(c, [(-2, y), (w + 2, y)], .3, .22) for y in (4.6, h - 4.6)]; [crease(c, *q) for q in ((34, h * .3, 50, h * .36, .8, 2.2), (28, h * .72, 42, h * .66, .7, 2.2), (56, h * .52, 44, h * .47, .6, 2.))]
    for y0 in strings:          # cord wound round it, painted
        for y in (y0 - 1.15, y0 + 1.15): q = (c.x / 4.27 + (c.y - y) / 5) % 1; k = c.rect(-9, y - 1.1, w + 9, y + 1.1, .25); c.layer(k, CRD, 1.1, tint=0, shadow=.6); c.H += k * .6 * np.sin(np.pi * q) ** .6; c.D *= 1 - .36 * k * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2)
    c.D *= 1 - .20 * sstep(20, 4, c.x) - .0; lea(p, 1.0, 1.0)
def paint_rolls():
    roll_('rol', 5110); roll_('rl2', 5111, (20., 80.))
    p, c = new('bak', 5112, False, 1.2, HIDE); calm(c, .8); w, h = c.w, c.h; stitches(c, [(2, 2), (w - 2, 2), (w - 2, h - 2), (2, h - 2), (2, 2)], (0,), 2.6, 1.4, .4); lea(p, .98, .86)
    for n, sd, col in (('cor', 5113, CORE), ('wen', 5114, WEND)):          # ends of the scroll: y 0 = middle, 14 = out along the side
        p, c = new(n, sd, True, .8, col, 0); g = c.noise(9, .6); c.C = np.clip(c.C * (1 + (.05 * g)[..., None]), 0, 1); [ink(c, [(-2, y), (66, y + 1.6)], .28, .42) for y in ((2.4, 4.6, 6.8, 9.) if n == 'cor' else (5.4, 9.))]; c.D *= 1 - .3 * sstep(11, 14, c.y); clean(p, 1.02, .98, dirt=.06, rough=.8, pad=14, weave=0)
def paint_pouch51():
    p, c = new('pch', 5120, False, 1.5, HIDE); calm(c, 1.); w, h = c.w, c.h; stitches(c, [(1.9, -2), (1.9, h - 1.9), (w - 1.9, h - 1.9), (w - 1.9, -2)], (0,), 2.2, 1.2, .4); crease(c, 5, 17, 11, 14, .6, 1.7); crease(c, 23, 18, 18, 15, .5, 1.6); c.D *= 1 - .28 * sstep(15, 11.5, c.y); lea(p, 1.04, .92)
    p, c = new('pfl', 5121, False, 1.3, HIDE); calm(c, .9); w, h = c.w, c.h; stitches(c, [(1.7, -2), (1.7, h * .70), (4.2, h - 2.2), (w / 2, h - 1.8), (w - 4.2, h - 2.2), (w - 1.7, h * .70), (w - 1.7, -2)], (0,), 2.2, 1.2, .4); crease(c, 8, 4, 13, 6.5, .5, 1.7); lea(p, 1.08, 1.0)
def paint_bits():
    p, c = new('peg', 5130, True, .8, PEG, 0); g = c.noise(12, .55); c.H += .10 * g; c.C = np.clip(c.C * (1 + (.08 * g + .04 * c.noise(12, 1.6))[..., None]), 0, 1); clean(p, 1.05, .95, dirt=.06, rough=.68, pad=14, weave=0)
    p, c = new('irn', 5131, True, .8, IRON, 0); c.M[:] = 1; c.H += .05 * c.noise(.8, 2.4); p.done(dirt=.06, wear=.3, pad=14)
    C4.rope_('crd', 5132, CRD)
PAINTERS = [paint_belts, paint_rolls, paint_pouch51, paint_bits]
# ---------------------------------------------------------------- mesh
TS = [.03, .97, 1.03, 1.5, 2., 2.5, 2.97, 3.03, 3.97, 4.03, 5., 5.97, 6.03]
def girdle(M, pc, y, h, of, ob, os, slope=0., mid=1):
    """closed strap round the waist: of, ob, os = distance off the body in front, behind and at the side; slope = higher on the wearer's right"""
    p = P[pc]; w = p.w - 2; e = h * .09; uf = lambda t: np.abs((np.asarray(t, float) * 64 / w + 1) % 2 - 1) * w + 1; ys = [y + h / 2, y + h / 2 - e] + [y] * mid + [y - h / 2 + e, y - h / 2]
    def off(t, yy): t = np.asarray(t, float) % 6; return np.where((t < 1) | ((t > 3) & (t < 4)), os, np.where(t < 3, of, ob)) - .018 * (abs(np.mean(yy) - y) > h * .45)
    sheet(M, p, 1, .5, TS, ys, off, y + h / 2, gain=.3, tuck=(1, 1), kv=(p.h - 1) / (h * 64), uf=uf, mod=(lambda g, yy, t: g + np.stack([0 * g[:, 0], slope * g[:, 0], 0 * g[:, 0]], 1)) if slope else None)
def st_(M, pc, pts, nr, wd, th=.016, ends=False, rep=None): A.st(M, pc, pts, nr, wd, th, ends=ends, rep=rep)
def keeper(M, x, y, h, z, w=.075, pc='nar'):
    """narrow leather loop over a belt"""
    st_(M, pc, [(x, y + h / 2 + .012, z + .06), (x, y + h / 2 + .012, z - .012), (x, y - h / 2 - .012, z - .012), (x, y - h / 2 - .012, z + .06)], [(0, 1, 0), (0, .4, -1), (0, -.4, -1), (0, -1, 0)], w, .016)
Y7, H7, O7 = -.250, .285, .125
def broadbelt():
    """Sand 7: broad belt, iron ring; the leather end comes through the ring, folds back and lies on the belt"""
    M = Mesh('BroadBelt', 'Torso'); girdle(M, 'blt', Y7, H7, O7, O7, .100); z = -(.5 + O7); r = .128; c = A3(0, Y7, z - .034); A.ring3(M, 'irn', c, (1, 0, 0), (0, 1, 0), r, r, .021, 14, 5)
    st_(M, 'blt', [(.235, Y7, z + .004), (.170, Y7, z - .030), (r, Y7, z - .066), (r - .030, Y7, z - .034), (r + .01, Y7, z + .006)], [(.4, 0, -1), (.3, 0, -1), (0, 0, -1), (-1, 0, 0), (0, 0, 1)], [.165, .155, .120, .115, .115], .014)
    s = .10          # the end drops a little
    q = [(-r + .055, 0, .004), (-r + .028, 0, -.036), (-r, 0, -.068), (-r - .070, 0, -.044), (-.30, 0, -.034), (-.42, 0, -.030), (-.505, 0, -.022)]; st_(M, 'tng', [(x, Y7 + (x + r) * s, z + d) for x, _, d in q], [(1, 0, .2), (1, 0, -.4), (0, 0, -1), (-.2, 0, -1), (0, 0, -1), (0, 0, -1), (0, 0, -1)], [.115, .115, .120, .140, .145, .140, .030], .018, rep=40)
    keeper(M, -.300, Y7, H7, z - .036); return M.finish(50)
YS, SL = -.492, .066
def slantbelt():
    """Sand 7: narrow hip belt, higher on the wearer's right; stays above the hinge of the moving panels"""
    M = Mesh('SlantBelt', 'Torso'); o = .108; girdle(M, 'nar', YS, .085, o, o, .084, SL, 0); x0 = -.44; z = -(.5 + o); g = lambda x, d, dy=0.: (x, YS + SL * x + dy, z - d); r = .052; A.ring3(M, 'irn', A3(*g(x0, .024)), (1, SL, 0), (-SL, 1, 0), r, r, .013, 10, 4)
    st_(M, 'nar', [g(x0 + .13, -.002), g(x0 + .09, .018), g(x0 + r, .042), g(x0 + r - .018, .02)], [(.3, 0, -1), (.3, 0, -1), (0, 0, -1), (-1, 0, 0)], [.075, .070, .058, .056], .010)
    st_(M, 'nar', [g(x0 - r + .020, .01), g(x0 - r, .044), g(x0 - r - .05, .030), g(x0 - .21, .024), g(x0 - .27, .018)], [(1, 0, -.4), (0, 0, -1), (-.2, 0, -1), (0, 0, -1), (0, 0, -1)], [.056, .060, .070, .070, .016], .012); return M.finish(50)
def around(c, x, ry, rz, a, up=0.):
    """points and outward directions round a lying roll; a = 0 top, pi / 2 outside, pi below"""
    a = np.asarray(a, float); return [c + A3(x, np.cos(q) * (ry + up), np.sin(q) * (rz + up)) for q in a], [(0, np.cos(q) / ry, np.sin(q) / rz) for q in a]
def flatscroll():
    """Sand 7: flat leather roll at the back of the belt, two cords with wooden pegs; its own thin strap goes under the broad belt"""
    M = Mesh('FlatScroll', 'Torso'); girdle(M, 'nar', Y7, .085, .100, .100, .076, 0., 0); ry, rz, L = .160, .102, .74; c = A3(0, Y7 - .004, .5 + O7 + .008 + rz); k = rz / ry
    lathe(M, 'rol', c, [(L - .004, ry * .80), (L, ry * .94), (L - .025, ry), (0, ry), (-L + .025, ry), (-L, ry * .94), (-L + .004, ry * .80)], axis=(1, 0, 0), sq=(1, k), n=12)
    for s in (1, -1): lathe(M, 'cor', c, [(s * (L - .02), ry * .80), (s * (L + .040), ry * .74), (s * (L + .040), .004)], axis=(1, 0, 0), sq=(1, k), n=10, v0=13.6, v1=.4)
    for s in (1, -1):
        x = s * .42; [cord(M, 'crd', *around(c, x + d, ry, rz, [.15, .75, 1.25, 1.75, 2.3, 2.95]), .040, .022) for d in (.019, -.019)]
        t = c + A3(x, -.035, rz + .040); lathe(M, 'peg', t, [(.092, .008), (.086, .021), (-.086, .021), (-.092, .008)], axis=(1, .12 * s, 0), n=6); hs(M, 'crd', [t + A3(-.012, .055, -.022), t + A3(0, .0, .018), t + A3(.010, -.055, -.022)], .015); hs(M, 'crd', [t + A3(.008, -.05, -.020), t + A3(.016, -.115, -.040), t + A3(.012, -.185, -.052)], .014)
        st_(M, 'nar', [(s * .13, Y7 + .10, .5 + .088), (s * .13, Y7 + .148, .5 + .110), (s * .13, Y7 + .150, c[2] - .045), (s * .13, Y7 + .128, c[2] + .030)], [(0, .3, 1), (0, 1, .4), (0, 1, .1), (0, 1, .5)], .11, .014)
    return M.finish(52)
def doubleroll():
    """Sand 11: two leather rolls above each other on a leather back piece, tied with cord; the strap runs high, clear of the knot of the drape"""
    M = Mesh('DoubleRoll', 'Torso'); girdle(M, 'nar', -.150, .095, .172, .142, .100, 0., 0); pillow(M, P['bak'], A3(0, -.345, .5 + .085), (1.62, .485, .068), rot_y(180), (2, 2), .3, edge=.9); r, L = .112, .80; z = .5 + .150 + r; C_ = [A3(0, y, z) for y in (-.226, -.458)]
    for c in C_:
        lathe(M, 'rl2', c, [(L - .004, r * .76), (L, r * .95), (L - .03, r), (-L + .03, r), (-L, r * .95), (-L + .004, r * .76)], axis=(1, 0, 0), n=10)
        for s in (1, -1): lathe(M, 'wen', c, [(s * (L - .02), r * .70), (s * (L + .062), r * .66), (s * (L + .065), .004)], axis=(1, 0, 0), n=8, v0=13.6, v1=.4)
    a, an = around(C_[0], 0, r, r, [.1, .75, 1.4, 2.05]); b, bn = around(C_[1], 0, r, r, [1.05, 1.6, 2.25, 2.95])
    for d in (.021, -.021): cord(M, 'crd', [q + A3(d, 0, 0) for q in a + b], an + bn, .044, .024)
    k = A3(0, -.342, z + r - .012); lathe(M, 'crd', k, [(.050, .016), (.028, .046), (-.028, .046), (-.050, .016)], axis=(1, 0, 0), n=6)
    for s in (1, -1): hs(M, 'crd', [k + A3(s * .02, .01, .02), k + A3(s * .115, .045, .034), k + A3(s * .150, -.005, .030), k + A3(s * .09, -.030, .030), k + A3(s * .01, -.005, .030)], .015); hs(M, 'crd', [k + A3(s * .015, -.02, .025), k + A3(s * .050, -.105, .040), k + A3(s * .068, -.195, .022)], .015)
    return M.finish(52)
Y8, H8, O8 = -.370, .285, .098
def togglebelt():
    """Sand 48: broad belt that fits under the open coat; iron ring with a wooden toggle through a leather loop"""
    M = Mesh('ToggleBelt', 'Torso'); girdle(M, 'blt', Y8, H8, O8, O8, .084); z = -(.5 + O8); r = .112; c = A3(0, Y8, z - .028); A.ring3(M, 'irn', c, (1, 0, 0), (0, 1, 0), r, r, .020, 14, 5)
    ax = vg.un(A3(1, .42, 0)); lathe(M, 'peg', c + A3(0, 0, -.044), [(.172, .010), (.165, .029), (.05, .033), (-.05, .033), (-.165, .029), (-.172, .010)], axis=ax, n=8)
    u = vg.un(A3(-.42, 1, 0)); f = lambda a, d: c + u * a + A3(0, 0, -d); st_(M, 'nar', [f(.060, -.030), f(.056, .030), f(.034, .074), f(0, .086), f(-.034, .074), f(-.056, .030), f(-.060, -.030)], [u, u * .8 - A3(0, 0, .5), u * .4 - A3(0, 0, 1), (0, 0, -1), -u * .4 - A3(0, 0, 1), -u * .8 - A3(0, 0, .5), -u], .070, .010)          # leather loop round the toggle
    [keeper(M, s * .205, Y8, H8, z + .002, .080) for s in (1, -1)]; return M.finish(50)
YP = -.452
def pegpouches():
    """Sand 51: two small pouches with wooden pegs at the back of the waist, over the tie belt"""
    M = Mesh('PegPouches', 'Torso'); st_(M, 'nar', [(.80, YP, .5 + .07), (.74, YP, .5 + .128), (0, YP, .5 + .134), (-.74, YP, .5 + .128), (-.80, YP, .5 + .07)], [(.8, 0, 1), (.2, 0, 1), (0, 0, 1), (-.2, 0, 1), (-.8, 0, 1)], .105, .014); R = rot_y(180); W, H, D = .49, .318, .135
    fu = np.array([0, .13, .5, .87, 1.]); ed = np.array([.72, .98, 1., .98, .72]); fh = .205; p = P['pfl']
    for s in (1, -1):
        c = A3(s * .405, YP - .003, .5 + .112); pillow(M, P['pch'], c, (W, H, D), R, (4, 4), .5, edge=.86); top = c + A3(0, H / 2 + .010, 0); v = [(0, .02), (.06, D + .010), (.55, D + .026), (1., D + .022)]
        G = np.array([[top + A3((a - .5) * (W + .024) * -1 * -1, -max(0, k - .04) * e * fh, d - .016 * (abs(a - .5) == .5)) for a, e in zip(fu, ed)] for k, d in v]); n = np.broadcast_to(A3(0, .15, 1.), G.shape); A.shell(M, 'pfl', G, np.repeat((fu * 28.4 + .3)[None], 4, 0), np.array([k for k, _ in v])[:, None] * ed[None] * 13.2 + .4, n, .02)
        t = c + A3(0, -.012, D + .058); lathe(M, 'peg', t, [(.078, .008), (.070, .020), (0, .023), (-.070, .019), (-.078, .007)], axis=(.05 * s, 1, 0), n=6); hs(M, 'crd', [t + A3(.050, .006, -.034), t + A3(.026, .004, .012), t + A3(-.026, -.004, .012), t + A3(-.050, -.006, -.034)], .013)
    return M.finish(50)
BB = dict(BroadBelt=(broadbelt, Q), SlantBelt=(slantbelt, Q), FlatScroll=(flatscroll, Q), DoubleRoll=(doubleroll, Q), ToggleBelt=(togglebelt, Q), PegPouches=(pegpouches, Q))
if __name__ == '__main__': run('sand_acc_waist', {Q: (2048, 2048)}, PAINTERS, BB, [])
