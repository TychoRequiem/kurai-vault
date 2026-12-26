"""Stone 22 in HD (22-hd.png): brown sleeveless jacket that closes on the wearer's right with a slanting front edge, stand-up collar, two flat wooden pegs in leather loops high on the chest, dark leather patches on the shoulders; it ends at the waist under the maroon wound sash (shared). From the sash one long maroon cloth hangs over the wearer's LEFT thigh, front and back. Everything for everyone. Sheet v22 (2048 x 1024).
Parts: StoneLoopJacket (nothing moves, hem y -.40), StoneDropFront and StoneDropBack (whole panels, moved by bones; still top edge hidden under the sash, which ends at y -.50).
Not here: sleeve (right arm), forearm wrap (left), sash, trousers, shin wraps and sandals are shared pieces.
After stone_19hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash, edgeband, collar13
from mist_18hd import turned, line_
from stone_19hd import same, pk, uf_
S, KV, KS = 'v22', 4.7, 5.9; SIZE = (2048, 1024); TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.40; TY = (.67, .35)                                       # hem of the jacket, heights of the two loops
EQ = [(1.02, -.085), (.985, -.070), (.90, .0), (.855, .17), (.815, .315), (.77, .400), (.70, .435), (.40, .520), (.0, .620), (HEM, .710)]
XE = lambda y: pk(EQ, y)                                          # x of the slanting front edge (+ = wearer's right)
YU, YJ, YB = -.42, -.49, -1.85                                    # panel: still top edge, hinge just inside the lower edge of the sash, hem
LEA, WOOD, THR = same('#3e2f2a'), same('#7d6a55'), '#8a7358'      # painted, not dyed
U = lambda x: 96 - 64 * x                                         # x on the front -> across the painting
# ---------------------------------------------------------------- paint
def paint_jacket():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 22001); c.ripple(.08, 9, 6)
    for q in ((37, V(.36), 60, V(.20), 1.0), (155, V(.36), 128, V(.18), 1.0), (229, V(.40), 262, V(.22), .9), (347, V(.40), 314, V(.22), .9)): crease(c, *q, 3.6, .11)
    # it bags a little over the sash: soft folds that run up from the waist
    for x, y, d, e, a in ((70, -.03, -22, .13, 1.3), (118, -.03, 26, .14, 1.4), (150, -.02, -16, .20, 1.1), (40, -.02, 10, .20, 1.0), (92, -.04, 4, .20, .9), (236, -.03, 24, .14, 1.3), (340, -.03, -24, .14, 1.3), (270, -.03, -8, .22, 1.0), (308, -.03, 9, .22, 1.0), (12, -.03, 5, .20, 1.0), (204, -.03, -5, .20, 1.0)): c.fold((x, V(y)), (x + d, V(y + e)), bend=.08, w=3.4, amp=a, taper=(.03, .03))
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    for x, d in ((250, 1), (326, -1), (142, 1)): seamline(c, [(x, V(.80)), (x + 1.5 * d, V(.30)), (x, H)], (1.7 * d,), .5, .75, .42)          # long seams, as on the garment drawing
    # shoulder patches: a second layer of leather, also over the side
    for s_, m0 in ((1, 96), (-1, 288)):
        for d in (1, -1):
            L = [(m0 - d * 64 * x, V(y)) for x, y in ((.45, 1.10), (.47, .855), (.98, .665), (1.10, .645), (1.56, .645), (1.56, 1.10))]; m = panel(c, L, 1.35, (), LEA, 0); inset(c, m, 1.9, col=THR)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.4 * d, V(.65)), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .44); stitches(c, [(x + 4.2 * d, V(.63)), (x + 4.2 * d, V(.34)), (x + 1.2 * d, V(.25))], (0,))          # armhole
    edgeband(c, H - c.y, 5.0); dash(c, H - c.y - 3.8, c.x * 382.2 / 384)
    # slanting front edge: a turned band and a row of stitches on the upper layer, shade on the lower
    y = TOP - c.y / 64; xe = np.interp(-y, [-a for a, _ in EQ], [b for _, b in EQ]); f = c.x < 192; ys = np.linspace(TOP, HEM - .05, 70); d, s = line_(c, [(U(XE(q)), V(q)) for q in ys], c.x > U(xe)); up = (f & (d > 0)) * 1.
    edgeband(c, np.where(f & (d > -.3), d, 99), 5.0, f * 1., 1.0); dash(c, d - 3.7, s, up)
    c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * f; c.D *= 1 - .34 * np.exp(-np.maximum(-d, 0) / 2.0) * f * (d < 0)
    k = f * sstep(V(.99), V(.90), c.y); c.D *= 1 - .25 * np.exp(-((c.x - 96) / 5) ** 2) * sstep(V(.90), V(.96), c.y) * f
    for q in TY:          # shade under loops and pegs; those are shapes
        u, v = U(XE(q)), V(q); c.D *= 1 - .42 * np.exp(-((np.hypot((c.x - u - 1) / 17.5, (c.y - v - 1.5) / 6.6)) ** 6)) * f; c.D *= 1 - .36 * np.exp(-((np.hypot((c.x - u + 2.2) / 4.4, (c.y - v - 1.4) / 10.5)) ** 4)) * f
    calm(c); fine(J, 1.03, .97, celshade=.22, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 830, 470, 200, 27, 3.6, 22007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 830, 596, 200, 20, 3.4, 22008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 830, 700, 42, 60, 3.6, 22009, smooth=2); c.ripple(.08, 7, 6); x0 = .455 / 1.014 * 40.5; m = panel(c, [(x0, -9), (60, -9), (60, 70), (x0, 70)], 1.35, (), LEA, 0); inset(c, m, 1.9, col=THR); ink(c, [(39.2, -2), (39.2, 62)], .5, .40); calm(c); fine(T, 1.02, 1.02); lining(S, 1030, 700, 22010, '#7d7974')
    B, c = pnt('tab', S, 1180, 700, 13, 11, 9, 22012, smooth=1.0, col=LEA, tint=0); c.ripple(.12, 5, 3); e = np.minimum(np.minimum(c.x, 13 - c.x), np.minimum(c.y, 11 - c.y)); inset(c, np.where(e > .2, 1., 0.), 1.7, 1.7, .9, col=THR); B.done(rough=.62, dirt=.08)
    C, c = pnt('crd', S, 1330, 700, 10, 34, 6, 22014, smooth=.8, col=LEA, tint=0); c.ripple(.12, 4, 6); C.done(rough=.62, dirt=.08)
    W, c = pnt('wod', S, 1420, 700, 9, 22, 8, 22013, smooth=.8, col=WOOD, tint=0); c.H += .3 * c.noise(4, .5); c.C = np.clip(c.C * (1 + .12 * np.sin(c.x * 1.7 + .7 * np.sin(c.y * .4)))[..., None], 0, 1); c.D *= 1 - .30 * np.exp(-((c.y - 2.6) / .5) ** 2) - .30 * np.exp(-((c.y - 19.4) / .5) ** 2); W.done(rough=.70, dirt=.1)
TA, BA = 1.03, 5.97; EX = lambda y: np.interp(-np.asarray(y, float), [-YU, 1.0, -YB], [.27, .255, .235])          # outer edge near the corner of the body; x of the inner edge
UF = lambda t: 64 * (np.asarray(t, float) - TA) + 3; UK = lambda t: 64 * (np.asarray(t, float) - BA) + 50; Y2 = lambda y: (YU + .02 - np.asarray(y, float)) * 64
def paint_panels():
    """right-hand side; the shapes are mirrored to the left"""
    H = float(Y2(YB))
    def fold_(c, x, y0, y1, d, a, w=3.0): q = S01((c.y - Y2(y0)) / (Y2(y1) - Y2(y0))); z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    for n, x0, back, seed in (('tpf', 18, 0, 22021), ('tpb', 424, 1, 22022)):
        A, c = pnt(n, S, x0, 455, 54, H, KS, seed, smooth=2.4); c.ripple(.08, 9, 6); y = YU + .02 - c.y / 64; s = -1 if back else 1; X = lambda a: float(UK(5 + a)) if back else float(UF(2 - a))
        ed = UK(5 + EX(y)) if back else UF(2 - EX(y)); e = (c.x - ed) if back else (ed - c.x); sd = (float(UK(BA)) - c.x) if back else (c.x - float(UF(TA)))
        turned(c, e, 4.6, c.y); turned(c, sd, 4.6, c.y); turned(c, H - c.y, 6.6, c.x)
        c.D *= 1 - .30 * np.exp(-((H - c.y - 8.6) / .4) ** 2) * (np.sin(c.x * 1.6) > -.3)          # second row of stitches above the hem
        for a, y0, y1, d, k in ((.82, -.44, -1.60, -3 * s, 1.3), (.62, -.44, -1.25, 2 * s, 1.1), (.44, -.44, -1.70, 3 * s, 1.2)): fold_(c, X(a), y0, y1, d, k)
        for a, d in ((.70, 3), (.40, -2)): m = c.poly([(X(a) - .5, Y2(-.46)), (X(a) + .5, Y2(-.46)), (X(a) - d * s + 2, H * .86), (X(a) - d * s - 2.4, H * .86)], .8); c.shade(m, .91)          # flat folds from the sash
        c.D *= 1 - .36 * sstep(Y2(-.60), Y2(-.505), c.y)          # shade of the sash
        c.H = c.blur(c.H, .12); calm(c, .2); fine(A, 1.05, .97, celshade=.30, dirt=.015, wear=.40)
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .112), (.72, .130, .118), (.40, .136, .120), (.14, .134, .120), (.02, .138, .128), (-.05, .124, .116), (-.10, .078, .076), (HEM, .064, .064)]          # bags over the sash (outside .108 at y -.08) and is flat under it
SQ = [(1.0, .052), (.62, .060), (.20, .062), (.02, .078), (-.05, .074), (-.10, .052), (HEM, .050)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); GN = lambda y: .80 if np.mean(y) > -.06 else .45
YS = [1.02, .985, .945, .90, .855, .815, .77, .70, .54, .38, .22, .10, .02, -.05, -.10, -.25, HEM + .012, HEM]
over = lambda t, y: bs(t, y) + .036 * S01(1 - (np.asarray(t, float) - (2 - XE(y)) - .10) / .34) * float(S01((np.mean(y) + .16) / .14) * .75 + .25)          # the upper layer lies on the lower along the edge
def jacket():
    M = Mesh('StoneLoopJacket', 'Torso'); p = P['jkt']; k = dict(tuck=(1, 0), uf=uf_, med=MED(p), lp=P['lin'])
    wo = lambda T, y: np.where(np.asarray(T, float) < 2.97, 2.97 - (2.97 - np.asarray(T, float)) * (.97 + XE(y)), T)          # T 2.97 .. 1.97 -> from the left corner to the slanting edge
    sheet(M, p, 1, .5, [3.5, 3.03, 2.97, 2.80, 2.62, 2.43, 2.24, 2.09, 1.97], YS, over, TOP, wo, GN, .034, 4, ends=(0, 1), **k)
    under = lambda y: XE(y) - .13 if np.mean(y) < .89 else -XE(y)          # above the crossing both edges make the small opening at the neck
    wu = lambda T, y: np.where(np.asarray(T, float) > 1.03, 1.03 + (np.asarray(T, float) - 1.03) * (.97 - under(y)), T)
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.28, 1.53, 1.78, 2.03], YS, lambda t, y: bs(t, y) - .004, TOP, wu, GN, .034, 4, ends=(0, 1), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], YS, bs, TOP, None, GN, .034, 4, **k)
    X = np.array([.075, .10, .30, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat((X / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    O = np.stack([np.stack([np.linspace(.10, -.10, 5), np.full(5, y), np.full(5, z)], 1) for y, z in ((.975, float(full(np.array([5.0]), 1.0)[0]) + .45), (1.03, .54), (1.036, .30))]); a_, b_ = s_.uv(np.linspace(4, 12, 5), 0)[0], s_.uv(0, np.array([50., 40., 30.]))[1]; face(M, O, a_, b_, (0, 1, .3))
    collar13(M, back=1.345, front=1.215, r0=(.595, .600), r1=(.690, .690), half=(165., 172.))
    for y in TY:          # leather tab, two straps round a flat peg, small tab on the lower layer
        e = XE(y); zo = lambda x, u: on(over, x, y, u)[2]; zu = lambda x, u: on(bs, x, y, u)[2]; q = zo(e - .02, .030)
        pillow(M, P['tab'], A3(e - .185, y, zo(e - .185, -.010)), (.180, .165, .050), n=(3, 3), gain=.6, edge=.8); pillow(M, P['tab'], A3(e + .165, y, zu(e + .165, -.010)), (.140, .165, .050), n=(3, 3), gain=.6, edge=.8)
        for d in (.034, -.034): rod(M, P['crd'], (e + .125, y + d, q + .006), (e - .125, y + d, zo(e - .125, .034)), .026, 5, None, 0, 1)
        rod(M, P['crd'], (e + .118, y + .050, q + .004), (e + .118, y - .050, q + .004), .026, 5, None, 0, 1)
        pillow(M, P['wod'], A3(e + .040, y, q - .004), (.074, .250, .046), n=(3, 5), gain=.5, edge=.62)
    return M.finish(56)
# ---------------------------------------------------------------- panels
OQ = [(YU, .074), (YJ, .080), (-.56, .094), (-.75, .114), (-1.0, .134), (-1.4, .168), (YB, .194)]; O_ = lambda y: pk(OQ, y)          # distance from the body; the sash is .104 to .124 there
YP = [YU, YJ] + list(np.linspace(YJ, YB, 13)[1:])
def drop(name, back):
    """one whole flat panel, 5 columns by 13 rows, one closed skin: outside, turned edges, lining"""
    M = Mesh(name, 'Torso'); p = P['tpb' if back else 'tpf']; T = np.array([0, .2, .4, .6, .8, 1.])
    w = (lambda T_, y: BA - np.asarray(T_) * (BA - 5 - float(EX(np.mean(y))))) if back else (lambda T_, y: TA + np.asarray(T_) * (2 - float(EX(np.mean(y))) - TA))
    sheet(M, p, 1, .5, T, YP, lambda t, y: 0 * np.asarray(t, float) + O_(y), YU + .02, w, lambda y: .60 * float(S01((YJ - np.mean(y)) / .30)), .026, 14, ends=(1, 1), uf=UK if back else UF, med=MED(p), lp=P['lin']); return mirror(M, name, 'Torso').finish(56)
SPEC = dict(StoneDropFront=dict(pre='SDF', x=(-.42, -.82), hinge=YJ, step=.34, rows=4, hem=YB, back=0), StoneDropBack=dict(pre='SDB', x=(-.42, -.82), hinge=YJ, step=.34, rows=4, hem=YB, back=1))
B22 = dict(StoneLoopJacket=(jacket, S), StoneDropFront=(lambda: drop('StoneDropFront', 0), S), StoneDropBack=(lambda: drop('StoneDropBack', 1), S))
if __name__ == '__main__':
    ms = run('stone22', {S: SIZE}, [paint_jacket, paint_panels], B22, [])
    import json, geo, moving_4344 as M4; at = np.array(SIZE, float); D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb', atlas=at) for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone22_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=at); np.savez(f'{R}/models/stone22_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))