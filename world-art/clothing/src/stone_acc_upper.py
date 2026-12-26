"""stone_acc_upper 2026-12-26: head, neck, chest, shoulder, arm and hand accessories of the Stone outfits (19 to 24, 60 to 65). One new sheet: painted at 2048, 1024 in the game.
build_stau.ps1 [-Paint] [-Looks ..]      tools: mist_acc11.py (iron, leather edge), sand_acc_upper.py (plates), acc_46.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ. Clearances measured with surf_mau.py.
Parts: HandPlateR/L (19, over the Work Gloves), RingCloth (20), BonePin + StoneBangleL (21), RivetShoulderL (22), StoneNecklace (23), BronzeRingL (24), IronForearmR/L (61), FieldHat (62), CordWhistle (60), StoneBeadsL (64), DustCloth (65). The laced guard for the left arm (22) = stone_laceguard.py
Cloth, leather and the strap of the hat take the dye; iron, stone, bone, bronze, straw and cord have their own colour. c.Cl = 1: undyed, but cloth."""
import mist_acc11 as MA
from mist_acc11 import *
SU = MA.SU; A = SU.A; Q = A.Q = 'stone_acc_upper'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(hpl=(30, 18, 10), ker=(128, 40, 6.6), ktl=(26, 40, 7), knt=(24, 24, 6), bon=(32, 60, 5), sto=(128, 16, 7), bea=(32, 16, 7), lb1=(92, 52, 6.6), ir1=(88, 38, 6.6), ir2=(84, 26, 6.6), stp=(64, 9, 6.6), str=(150, 9, 7), lop=(24, 9, 8), rng=(20, 20, 5), riv=(20, 20, 5),
                     brz=(128, 13, 6.6), fps=(50, 54, 9), shb=(24, 24, 5), crd=(96, 6, 7), wov=(200, 70, 5.4), web=(150, 8, 7), msk=(128, 58, 6.6), whi=(32, 40, 7))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
STONE, BONE, BRONZE, STRAW, CORD, WHI = '#4f5a67', '#cfc7b4', '#7a5f35', '#978562', '#6b573f', '#9c7b50'
IRON = '#4b586a'          # a little less blue than the iron of Mist 55 (#40536e); the light of the game makes it warmer: #59626f came out beige there
# ---------------------------------------------------------------- paint
def rivets(c, pts, r=1.5):
    for x, y in pts: SU.rivp(c, x, y, r)
def paint_plates():
    p, c = new('hpl', 7001, False, 1.0, IRON, 0); w, h = c.w, c.h; iron(c); scratch(c, 6, 71, 4, w - 8, 3, h - 3); e = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); c.D *= 1 - .30 * np.exp(-((e - .9) / .4) ** 2); c.D *= .97 + .09 * np.exp(-((c.x - w * .42) / 6) ** 2); rivets(c, [(x, y) for x in (3.6, w - 3.6) for y in (3.8, h - 3.8)], 1.25); done_iron(p, 1.10, .98)
    # shoulder: x 0 = middle of the outside, right edge = front and back edge (mirrored)
    p, c = new('lb1', 7002, False, 1.3, HIDE); calm(c, .5); w, h = c.w, c.h; SU.edge_(c, [(w, -4), (w, h), (-4, h)]); stitches(c, [(w - 3.4, -4), (w - 3.4, h - 3.4), (-4, h - 3.4)], (0,), 2.6, 1.5, .42); lea(p, 1.05, .94)
    for n, sd in (('ir1', 7003), ('ir2', 7004)):
        p, c = new(n, sd, False, 1.3, IRON, 0); w, h = c.w, c.h; iron(c); scratch(c, 8, sd, 4, w - 12, 5, h - 4); c.D *= .96 + .09 * np.exp(-((c.x - 18) / 16) ** 2); e = np.minimum(w - c.x, h - c.y); c.H += .5 * sstep(.3, 1.6, e); c.D *= 1 - .30 * np.exp(-((e - 1.7) / .4) ** 2); c.D *= 1 + .10 * np.exp(-((e - .7) / .5) ** 2); rivets(c, SU.RIV[n]); done_iron(p, 1.08, .97)
    p, c = new('stp', 7005, False, 1.0, HIDE); A.hide(c, .5); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (66, y)], (0,), 2.6, 1.4, .4) for y in (1.6, c.h - 1.6)]; lea(p, 1.05, .95)
    p, c = new('str', 7006, False, 1.0, HIDE); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .34) for y in (1.5, c.h - 1.5)]; lea(p, 1.04, .96)
    p, c = new('lop', 7007, False, 1.0, HIDE); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; stitches(c, [(1.7, 1.6), (9.5, 1.6), (9.5, h - 1.6), (1.7, h - 1.6), (1.7, 1.6)], (0,), 2.2, 1.3, .5); lea(p, 1.10, 1.02)
    for n in ('rng', 'riv'): p, c = new(n, 7008, False, .8, DULL, 0); c.M[:] = 1; c.H += .05 * c.noise(3, 3); p.done(dirt=.10, wear=.3, pad=14)
WX = 24.         # place on the whistle that looks to the front
SHF = [(0, .60), (.03, .78), (.09, .92), (.20, .97), (.36, .90), (.50, .85), (.64, .90), (.80, .97), (.91, .92), (.97, .78), (1, .60)]          # forearm guard: (down, half width)
def paint_forearm():
    """leather, waisted; an iron plate of the same shape on it"""
    p, c = new('fps', 7010, False, 1.4, HIDE); w, h = c.w, c.h; A.hide(c, .7); ol = lambda a, t, b: [(w * (.5 + s * .5 * k * a), h * lerp(t, b, v)) for s, L in ((1, SHF), (-1, SHF[::-1])) for v, k in L]
    o = ol(1, 0, 1); e = np.abs(c.dist(o + [o[0]])[0]); d, t, L = c.dist(o + [o[0]]); ink(c, o + [o[0]], .8, .3); dashes(c, e - 2.3, t * L)
    i = ol(.70, .13, .87); m = c.poly(i, .25); c.layer(m, IRON, 1.6, tint=0, shadow=.7, sr=1.6); k = np.where(m > .5, np.abs(c.dist(i + [i[0]])[0]), 0); iron(c, m); c.D *= 1 - .34 * m * np.exp(-((k - 1.5) / .4) ** 2); c.D *= 1 + m * (.13 * np.exp(-((c.x - w * .46) / 4.5) ** 2) - .03); c.H += 1.2 * m * np.cos(np.clip((c.x - w / 2) / 17, -1, 1) * np.pi / 2)
    for x in (w * .5 - 13.2, w * .5 + 13.2):
        for y in (h * .13 + 6.6, h * .87 - 6.6): SU.rivp(c, x, y, 1.15)
    done_iron(p, 1.06, .95)
    p, c = new('shb', 7011, False, 1.2, '#3a322f', 0); A.hide(c, .4); lea(p, .85, .75)
    p, c = new('crd', 7012, True, .8, CORD, 0); c.Cl = 1; q = (c.x / 4.8 + c.y / 7) % 1; c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)) + .7 * np.sin(np.pi * q) ** .6; c.D *= 1 - .36 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); quiet(c); fine(p, 1.04, .98, twill=0, celshade=0, wear=.3, dirt=.02)
def paint_stone():
    for n, sd, k in (('sto', 7020, .55), ('bea', 7021, .8)):          # broad cut faces, a little speckle, a hairline or two; no shine
        p, c = new(n, sd, True, .9, STONE, 0); w, h = c.w, c.h; c.C = np.clip(c.C * (1 + (.055 * c.noise(6, 5) + .045 * c.noise(1.1, 1.1))[..., None]), 0, 1); c.H += k * .30 * c.noise(5, 4) + .05 * c.noise(.8, .8); r = np.random.default_rng(sd)
        [ink(c, [(x, y), (x + r.uniform(3, 8), y + r.uniform(-4, 4))], .16, .30) for x, y in zip(r.uniform(0, w, 12 if n == 'sto' else 3), r.uniform(2, h - 2, 12))]
        if n == 'sto': e = np.minimum(c.y, h - c.y); c.D *= 1 + .16 * np.exp(-((e - 2.4) / .7) ** 2); c.D *= 1 - .18 * np.exp(-((e - 1.2) / .6) ** 2)
        else: c.D *= 1 - .45 * sstep(2.6, .4, np.minimum(c.y, h - c.y))
        cel(c, .16); p.done(weave=0, dirt=.05, wear=.5, sun=.14, relief=1.3, rough=.80, pad=14)
    p, c = new('bon', 7022, True, .8, BONE, 0); g = c.noise(24, 1.); c.C = np.clip(c.C * (1 + (.035 * g + .03 * c.noise(20, 3))[..., None]), 0, 1); c.H += .06 * g; [c.shade(np.exp(-((c.y - y) / .7) ** 2), .35) for y in (12.6,)]; clean(p, 1.05, .95, dirt=.06, rough=.62, pad=14, weave=0)
    p, c = new('whi', 7024, True, .8, WHI, 0); g = c.noise(14, .6); c.C = np.clip(c.C * (1 + (.09 * g + .04 * c.noise(20, 1.6))[..., None]), 0, 1); c.H += .12 * g; w, h = c.w, c.h; [ink(c, [(-2, y), (34, y)], .4, .45) for y in (4., h - 4.)]; s = c.rect(WX - 3.2, h * .60, WX + 3.2, h * .60 + 6, .5); c.layer(s, '#1c1713', -1.4, tint=0, shadow=0); c.hem(1 - s, .8, .5); clean(p, 1.05, .95, dirt=.08, rough=.66, pad=14, weave=0)
    p, c = new('brz', 7023, True, .8, BRONZE, 0); h = c.h; c.M[:] = .45; c.H += .08 * c.noise(4, 4); c.C = np.clip(c.C * (1 + (.05 * c.noise(7, 6))[..., None]), 0, 1); e = np.minimum(c.y, h - c.y); c.D *= 1 - .36 * np.exp(-((e - 2.2) / .4) ** 2); c.H -= .5 * np.exp(-((e - 2.2) / .5) ** 2); c.D *= 1 + .10 * np.exp(-((e - 1.2) / .5) ** 2); p.done(weave=0, dirt=.10, wear=.4, sun=.12, rough=.58, pad=14)
def paint_cloth():
    # neck cloth: x 0 = middle of the back, 128 = the ring; y 0 = inner edge at the neck
    p, c = new('ker', 7030, False, 2.3); c.ripple(.14, 9, 9); w, h = c.w, c.h
    for x, y, x1, y1, b, a in ((-4, 9, 60, 7, .05, 1.4), (-4, 22, 74, 18, -.05, 1.6), (30, 32, 100, 26, .05, 1.5), (54, 12, 126, 16, -.05, 1.6), (82, 6, 128, 11, .04, 1.1), (74, 35, 126, 23, -.04, 1.4)): c.fold((x, y), (x1, y1), bend=b, w=2.3, amp=a, taper=(.15, .10))
    [stitches(c, [(-2, y), (130, y)], (0,)) for y in (h - 2.6,)]; MA.quiet(c, .3); fine(p, 1.05, .93, twill=.024, celshade=.22, dirt=.02, wear=.35)
    p, c = new('ktl', 7031, False, 1.5); [c.fold((13 + q * .3, 0), (13 + q, 34), w=2.0, amp=1.3, taper=(.4, .1)) for q in (-6, 5)]; stitches(c, [(2, 2), (2, 38), (24, 38), (24, 2)], (0,)); MA.quiet(c, .3); fine(p, 1.0, 1.02, twill=.024, celshade=.18, dirt=.02, wear=.35)
    p, c = new('knt', 7032, False, 1.4); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.5, amp=1., taper=(.2, .2)) for q in (5, 12, 19)]; MA.quiet(c, .3); fine(p, 1.06, .92, celshade=.14, dirt=.015)
    # dust cloth: x 0 = side, 128 = nose, mirrored; y 0 = upper edge, 58 = the point
    p, c = new('msk', 7033, False, 2.0); c.ripple(.10, 10, 9); w, h = c.w, c.h
    for x, y, x1, y1, b, a in ((2, 10, 92, 15, -.10, 1.5), (2, 18, 100, 27, -.12, 1.7), (4, 28, 104, 39, -.12, 1.6), (12, 38, 108, 49, -.10, 1.3)): c.fold((x, y), (x1, y1), bend=b, w=2.4, amp=a, taper=(.05, .45))
    [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2.2, h - 2.6)]; c.D *= 1 - .12 * np.exp(-((w - c.x) / .7) ** 2); MA.quiet(c); fine(p, 1.04, .95, twill=.034, celshade=.20, dirt=.015, wear=.3)
def paint_hat():
    """straw laid from the top to the rim; x = round the hat, y 0 = top. HV = seam of the crown"""
    p, c = new('wov', 7040, True, .8, STRAW, 0); w, h = c.w, c.h; g = c.noise(12, .55); g2 = c.noise(16, 1.5); c.C = np.clip(c.C * (1 + (.075 * g + .055 * g2)[..., None]), 0, 1); c.H += .14 * g
    q = np.abs((c.x + 2.5) % 5 - 2.5); c.D *= 1 - .26 * np.exp(-(q / .28) ** 2) * sstep(4, 14, c.y); q = np.abs((c.x + 5) % 20 - 10); m = sstep(1.0, .7, q) * (c.y > HV); c.layer(m, '#86744f', .7, tint=0, shadow=.4, keep=.4)
    for y, r in ((HV, 1.7), (h - 2.0, 2.0)): m = sstep(r + .2, r - .1, np.abs(c.y - y)); c.layer(m, '#87754f', 1.2, tint=0, shadow=.6, keep=.3); c.D *= 1 - .34 * m * np.exp(-(np.abs((c.x / 2.5 + c.y * .25) % 1 - .5) / .12) ** 2)
    c.D *= 1 - .22 * np.exp(-((c.y - HV - 3.2) / 1.6) ** 2); clean(p, 1.05, .97, dirt=.06, rough=.84, pad=14, weave=0)
    p, c = new('web', 7041, False, 1.2); [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .34) for y in (1.4, c.h - 1.4)]; MA.quiet(c); fine(p, 1.04, .97, celshade=.10, dirt=.02)
SU.RIV.update(ir1=((79, 31), (79, 17), (50, 31)), ir2=((75, 19), (48, 19)))
HATP = [(1.015, .02), (1.0, .20), (.945, .36), (.850, .465), (.800, .490), (.655, .80), (.505, 1.11), (.425, 1.265), (.395, 1.262)]          # hat: height, radius
_h = np.array(HATP); _s = np.r_[0, np.cumsum(np.hypot(*np.diff(_h, axis=0).T))]; HATV = .4 + _s / _s[-1] * 69.2; HV = float(HATV[3])
PAINTERS = [paint_plates, paint_forearm, paint_stone, paint_cloth, paint_hat]
# ---------------------------------------------------------------- 19: plate on the back of the hand, over the Work Glove (.136 off there)
def handplate(M): pillow(M, P['hpl'], A3(.5 + .120, -.800, 0), (.48, .245, .046), rot_y(-90), (4, 3), 0., edge=.84)
# ---------------------------------------------------------------- 20: neck cloth with a ring, over the hood of the cape
KS = [0, .25, .42, .58, .67, .77, 1]
KR = [(1, [(0, 1.18, .745), (.55, 1.17, .600), (.755, 1.15, .22), (.73, 1.12, -.28), (.62, 1.10, -.52), (.44, .92, -.70), (.03, .66, -.76)]), (4, [(0, 1.31, .800), (.59, 1.30, .645), (.83, 1.27, .22), (.81, 1.24, -.34), (.69, 1.20, -.58), (.49, 1.00, -.77), (.035, .70, -.79)]),
      (11, [(0, 1.30, .890), (.65, 1.28, .715), (.915, 1.24, .22), (.89, 1.23, -.41), (.76, 1.17, -.67), (.55, .96, -.85), (.045, .67, -.83)]), (20, [(0, 1.17, .915), (.695, 1.18, .765), (.985, 1.18, .25), (.955, 1.19, -.49), (.815, 1.10, -.74), (.61, .86, -.89), (.05, .62, -.84)]),
      (30, [(0, 1.02, .885), (.70, 1.07, .785), (1.01, 1.14, .31), (.975, 1.15, -.57), (.835, 1.02, -.79), (.625, .74, -.905), (.055, .57, -.83)]), (38.5, [(0, .90, .860), (.665, .98, .790), (.99, 1.11, .35), (.95, 1.11, -.62), (.81, .95, -.80), (.60, .655, -.89), (.06, .535, -.81)])]
def over(G, sets, gap=.028):
    """pushes a cloth out of the clothes that lie under it: up on the shoulders, forward and back on chest and back"""
    import surf_mau as S
    T = np.concatenate([S.tris(*q) for q in sets]); G = G.copy()
    for i in range(1, G.shape[0]):
        for j in range(G.shape[1]):
            x, y, z = G[i, j]
            if abs(z) < .60: t = S.reach(T, x, z, ax=1, s=1, uv=(0, 2)); G[i, j, 1] = y if np.isnan(t) else max(y, t + gap)
            else: s = np.sign(z); t = S.reach(T, x, y, ax=2, s=s); G[i, j, 2] = z if np.isnan(t) else s * max(abs(z), t + gap)
    return G
RY20 = .60
def ringcloth():
    from scipy.interpolate import PchipInterpolator as Pc
    M = Mesh('RingCloth', 'Torso'); p = P['ker']; u = np.array([0, .13, .26, .37, .47, .57, .67, .78, .89, 1.]); G = np.array([Pc(KS, np.array(k))(u) for _, k in KR]); V = np.array([v for v, _ in KR]); X = u * 127.4 + .3; G = over(G, [('v20', 'stone20', 'StoneCape'), ('v20', 'stone20', 'StoneWrapTunic')])
    n = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9; n *= np.sign((n[3] * G[3]).sum()); rl = np.array([p.rel(X, np.full(len(X), v)) for v in V]) - MED(p); rl[[0, -1]] = 0; G = G + n * np.maximum(rl * .8, -.004)[..., None]; H = np.concatenate([G, (G[-1] - n[-1] * .030)[None]]); VV = np.r_[V, 37.]
    for s in (1, -1): m = A3(s, 1, 1); K = H * m; i, j = 3, 6; g = np.cross(K[i, j] - K[i, j - 1], K[i, j] - K[i - 1, j]); M.grid(K, p.uv(X, 0)[0], p.uv(0, VV)[1], flip=bool(g @ (n[3, 6] * m) > 0) != vg.FL)
    zf = float(np.abs(G[2, -1, 2])); A.st(M, 'ktl', [(0, RY20 + .12, -zf + .02), (0, RY20 + .02, -zf - .045), (.015, RY20 - .10, -zf - .050), (.030, RY20 - .32, -.775), (.045, RY20 - .53, -.735)], [(0, .3, -1), (0, .1, -1), (0, 0, -1), (0, 0, -1), (0, 0, -1)], [.20, .14, .22, .34, .05], .026, ends=False)
    A.ring3(M, 'rng', A3(0, RY20 + .015, -zf - .030), vg.un((1, 0, 0)), vg.un((0, 1, -.12)), .125, .125, .027, 14, 5); return M.finish(60)
# ---------------------------------------------------------------- 21
def bonepin():
    """bone pin through the hair at the back of the head, knob up on the wearer's right"""
    M = Mesh('BonePin', 'Head'); lathe(M, 'bon', A3(.02, .290, .715), [(.675, .006), (.660, .042), (.620, .060), (.578, .052), (.548, .030), (.520, .027), (.0, .025), (-.46, .015), (-.69, .003)], axis=vg.un((.80, .60, .03)), n=8); return M.finish(50)
RT12 = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]
def stonebangle(M):
    """wide stone ring round the wrist, above a half glove"""
    f = limb_off([(-.135, .050), (-.150, .088), (-.195, .108), (-.325, .108), (-.370, .088), (-.385, .050)], .9); sheet(M, P['sto'], .5, .5, RT12, [-.135, -.150, -.195, -.325, -.370, -.385], f, -.135, gain=.5, kv=15.4 / (.25 * 64), v0=.3, uf=lambda t: np.asarray(t, float) * 32 - .6)
# ---------------------------------------------------------------- 22: shoulder guard, left
def rivetshoulder(M):
    """leather with two riveted iron plates, the upper one over the lower one; strap with a ring in front. Belongs to the ARM and stays outside x -.5, as LayerPlates"""
    plate(M, 'lb1', [(1.165, .060, .52, .0, 0, 1), (1.150, .066, .82, .58, 0, 14), (1.070, .092, .985, .95, 0, 23), (.90, .112, 1, 1, 0, 32), (.440, .140, 1, 1, .05, 51.6)], 1.42)
    b = plate(M, 'ir2', [(.840, .124, 1, 1, .02, .4), (.70, .160, 1, 1, .03, 13), (.520, .184, 1, 1, .05, 25.6)], 1.24, cols=9); SU.studs(M, b, 'ir2')
    a = plate(M, 'ir1', [(1.150, .085, .66, .30, 0, .4), (1.128, .118, .86, .66, 0, 9), (1.060, .150, .985, .95, 0, 17), (.93, .182, 1, 1, .01, 25), (.760, .210, 1, 1, .04, 37.6)], 1.30, cols=9); SU.studs(M, a, 'ir1')
    sheet(M, P['stp'], .5, .5, [1.60, 1.97, 2.03, 2.97, 3.03, 3.40], [.56, .44], limb_off([(.56, .055), (.44, .055)], .55), .56, gain=0, kv=8.4 / (.12 * 64), v0=.3, uf=lambda t: np.clip((np.asarray(t, float) - 1.6) / 1.8, 0, 1) * 62 + 1)          # strap under the arm
    x = .02; zz = lambda q: -.5 - q; A.st(M, 'str', [(x, .56, zz(.118)), (x, .42, zz(.105)), (x, .30, zz(.085))], [(0, 0, -1)] * 3, .135, .024, ends=False); A.ring3(M, 'rng', A3(x, .225, zz(.105)), (1, 0, 0), (0, 1, 0), .088, .088, .022, 10, 4)
    A.st(M, 'lop', [(x, .175, zz(.080)), (x, .135, zz(.142)), (x, .060, zz(.120)), (x, -.020, zz(.090))], [(0, .6, -.6), (0, 0, -1), (0, 0, -1), (0, 0, -1)], [.100, .115, .120, .115], .018, ends=False, rep=30)
# ---------------------------------------------------------------- 23, 64: stone beads
def bead(M, c, d, r, sides=6, k=0.):
    p = P['bea']; d = vg.un(d); u = vg.un(np.cross(d, (.05, 1, .03) if abs(d[1]) < .9 else (0, 0, 1))); w = np.cross(u, d); a = np.linspace(0, 2 * np.pi, sides + 1); G = [c + d * np.sin(b) * r + r * (.05 if abs(b) > 1 else np.cos(b)) * (np.cos(a + k)[:, None] * u + np.sin(a + k)[:, None] * w) for b in (-1.45, -.52, .52, 1.45)]
    vg.flat(M, G, p.uv(np.linspace(1, 31, sides + 1), 0)[0], p.uv(0, np.linspace(1., 15., 4))[1], G[1][2] - c)
def along(pts, n=400):
    """curve through the points: place and direction at a distance"""
    from scipy.interpolate import CubicSpline
    q = np.asarray(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; C_ = CubicSpline(s, q)(np.linspace(0, s[-1], n)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C_, axis=0), axis=1))]; at = lambda d: np.array([np.interp(d, L, C_[:, i]) for i in range(3)]); return at, L[-1]
def stonenecklace():
    """nine stones on a leather cord: inside the collar of the vest of 23 behind (.65), in its opening in front (up to .29 beside the middle), on a close shirt"""
    M = Mesh('StoneNecklace', 'Torso'); h = [(.30, 1.105, .555), (.52, 1.135, .355), (.625, 1.130, .02), (.555, 1.105, -.32), (.405, 1.055, -.525), (.285, .955, -.625)]; hose(M, 'crd', [(0, 1.09, .630)] + h, .021, 4, sub=0); hose(M, 'crd', [(0, 1.09, .630)] + [(-x, y, z) for x, y, z in h], .021, 4, sub=0)
    at, L = along([(.285, .955, -.625), (.262, .80, -.640), (.155, .655, -.645), (0, .600, -.645), (-.155, .655, -.645), (-.262, .80, -.640), (-.285, .955, -.625)]); R_ = np.array([.056, .064, .074, .084, .092, .084, .074, .064, .056]); g = (L - 2 * R_.sum()) / 9; e = np.r_[0, np.cumsum(2 * R_ + g)] + g / 2
    for i, r in enumerate(R_): q = e[i] + r; bead(M, at(q), at(q + .03) - at(q - .03), r * .99, 7, i * .7)
    return M.finish(75)
def cordwhistle():
    """wooden whistle on a cord that lies outside a stand collar (.62 to .65 at its foot) and over knots and toggles"""
    M = Mesh('CordWhistle', 'Torso'); h = [(.36, 1.080, .560), (.60, 1.082, .290), (.668, 1.082, 0), (.605, 1.080, -.31), (.480, 1.050, -.535), (.415, .955, -.640), (.215, .720, -.690), (.030, .545, -.695)]; b = [(0, 1.075, .672)]
    for s in (1, -1): hose(M, 'crd', b + [(s * x, y, z) for x, y, z in h], .021, 4, sub=0)
    e = A3(0, .500, -.700); lathe(M, 'crd', e, [(.060, .018), (.040, .042), (-.040, .042), (-.060, .018)], n=6); lathe(M, 'whi', e - A3(0, .235, .010), [(.190, .004), (.188, .046), (.170, .058), (-.170, .058), (-.188, .046), (-.190, .004)], n=10); return M.finish(56)
def stonebeads(M):
    """bracelet round the wrist, over a long sleeve (built on the right arm, mirrored)"""
    n = 17; f = np.linspace(0, 4, 801); x, z = outline(f, .5, .5, rnd(f, .100, .8)); L = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; g = lambda q: A3(np.interp(q % L[-1], L, x), -.800, np.interp(q % L[-1], L, z))
    for i in range(n): q = (i + .5) / n * L[-1]; bead(M, g(q), g(q + .04) - g(q - .04), .122, 6, i * .6)
# ---------------------------------------------------------------- 24: bronze ring round the bare upper arm, open behind
def bronzering(M):
    T = np.array([-.36, -.03, .03, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.36]); y0, H = .665, .265; o = [(y0, .040), (y0 - .014, .062), (y0 - H + .014, .062), (y0 - H, .040)]; sheet(M, P['brz'], .5, .5, T, [y for y, _ in o], limb_off(o, .9), y0, gain=.25, th=.04, ends=(1, 1), kv=12.4 / (H * 64), v0=.3, uf=lambda t: (np.asarray(t, float) + .5) * 31)
# ---------------------------------------------------------------- 61: iron forearm guards
def ironforearm(M):
    """waisted leather guard with an iron plate on the outside of the forearm, over a wound bandage (.062 off); two cords round the arm"""
    T0, H, W = .130, .860, .800; R = rot_y(-90); v = np.array([k for k, _ in SHF]); hw = np.array([k for _, k in SHF]) * W / 2; u = np.array([-1, -.74, -.36, 0, .36, .74, 1.]); ys = T0 - v * H; base = .158
    G = np.array([np.stack([a * u, 0 * u + y, -(.5 + base) + .052 * (a * u / .39) ** 2], 1) for a, y in zip(hw, ys)]) @ R.T; p = P['fps']; X = np.stack([(.5 + a / W * u) * p.w for a in hw]); Y = np.repeat(v[:, None] * p.h, len(u), 1); x, y = p.uv(np.clip(X, .5, p.w - .5), np.clip(Y, .5, p.h - .5)); face(M, G, x, y, (1, 0, 0))
    o = np.concatenate([G[0], G[1:, -1], G[-1, ::-1][1:], G[::-1][1:, 0]]); q = P['shb']; X = 2 + 20 * np.abs(np.linspace(0, 6, len(o)) % 2 - 1); c = o.mean(0); I = o - [.052, 0, 0]; a = np.array([o, I]); fo = np.cross(a[1, 9] - a[0, 9], a[0, 10] - a[0, 9]) @ (o[9] - c); M.grid(a, q.uv(X, 0)[0], q.uv(0, np.array([1., 5.]))[1], flip=fo > 0)
    for yc in (-.045, -.555):
        sheet(M, P['crd'], .5, .5, [.82, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.18], [yc + .028, yc, yc - .028], lambda t, y: rnd(np.asarray(t, float) % 4, .084 + .036 * (abs(np.mean(y) - yc) < .01), .85), yc + .028, gain=0, kv=5.4 / (.056 * 64), v0=.3, uf=lambda t: np.abs((np.asarray(t, float) * 64 / 95 + 1) % 2 - 1) * 94 + 1); w = float(np.interp(yc, ys[::-1], hw[::-1]))
        for s in (1, -1): lathe(M, 'crd', A3(.5 + base - .058, yc, s * w), [(.050, .014), (.0, .046), (-.050, .014)], axis=(0, 1, 0), n=6)
        for s, L in ((1, .125), (-1, .155)): SU.cord(M, 'crd', [(.5 + base - .050, yc - .02, -w - .030), (.5 + base - .045 + s * .018, yc - .02 - L, -w - .034 - .010 * s)], [(.35, 0, -1)] * 2, .045, .024)
# ---------------------------------------------------------------- 62: straw hat
def fieldhat():
    """low crown, wide rim that slopes down; cloth strap tied under the chin"""
    M = Mesh('FieldHat', 'Head'); p = P['wov']; n = 20; a = np.linspace(0, 2 * np.pi, n + 1); X = p.uv(np.linspace(.2, 199.8, n + 1), 0)[0]; ln = lambda y, r: np.stack([np.sin(a) * r, 0 * a + y, np.cos(a) * r], 1); face(M, [ln(*q) for q in HATP], X, p.uv(0, np.clip(HATV, .4, 69.6))[1], 'c')
    I = [ln(.395, 1.262), ln(.610, .74), ln(.470, .612)]; vg.flat(M, I, X, p.uv(0, np.array([66., 46, 34]))[1], -I[1][n // 2] * [1, 0, 1] - [0, 2, 0])
    for s in (1, -1): A.st(M, 'web', [(s * .628, .50, .02), (s * .632, .05, -.06), (s * .612, -.30, -.16), (s * .50, -.545, -.36), (s * .26, -.640, -.55), (0, -.660, -.62)], [(s, 0, 0), (s, 0, 0), (s, -.1, -.2), (s * .7, -.5, -.6), (s * .3, -.5, -.8), (0, -.4, -1)], .100, .016, ends=False)
    pillow(M, P['knt'], A3(0, -.655, -.640), (.12, .12, .07), E3, (3, 3), .4); [A.st(M, 'web', [(s * .02, -.685, -.68), (s * .05, -.78, -.705), (s * .08, -.90, -.715)], [(0, .1, -1), (0, 0, -1), (0, 0, -1)], [.07, .10, .11], .014, ends=False) for s in (1, -1)]; return M.finish(44)
# ---------------------------------------------------------------- 65: dust cloth
def dustcloth():
    """folded linen over nose and mouth, the point hangs in front of the chin; knotted at both sides, a narrow band goes round the back"""
    M = Mesh('DustCloth', 'Head'); p = P['msk']; D = np.array([0, 9, 21, 36, 52, 68, 82.]); d = np.radians(np.r_[-D[::-1], D[1:]]); k = np.abs(np.degrees(d)); X = np.clip(128 - k / 82 * 127.6, .3, 127.7)
    top = np.interp(k, D, [.075, .045, .000, -.015, -.040, -.080, -.125]); low = np.interp(k, D, [-.90, -.80, -.64, -.50, -.41, -.34, -.27]); G = []; Y = np.array([.4, 1.4, 9, 19, 30, 41, 56.4, 57.6])
    for v, o in zip(Y, (-.028, .014, .026, .034, .036, .034, .026, -.004)):
        q = (v - .4) / 57.2; y = lerp(top, low, q); nose = .046 * np.exp(-(k / 13) ** 2) * np.interp(y, [-.30, -.17, -.09, .02, .11], [0, .5, 1, .62, .30]); r = .622 + o + nose + .075 * S01((-.40 - y) / .30) * np.exp(-(k / 45) ** 2) + (p.rel(X, np.full(len(d), v)) - MED(p)) * .7 * (.05 < q < .95); G.append(np.stack([-np.sin(d) * r, y, -np.cos(d) * r + .01], 1))
    G = np.array(G); x, yy = p.uv(X, 0)[0], p.uv(0, Y)[1]; vg.flat(M, G, x, yy, (0, 0, -1)); c = slice(4, 9); face(M, (G[4:7] - np.stack([-np.sin(d), 0 * d, -np.cos(d)], 1) * .022)[:, 3:10], x[3:10], yy[4:7], (0, 0, 1))          # inside of the point
    e = np.radians(np.array([84, 112, 146, 180.])); s_ = lambda s, t, r, y: A3(s * np.sin(t) * r, y, -np.cos(t) * r + .01)
    for s, L in ((1, .36), (-1, .31)):
        A.st(M, 'ktl', [s_(s, t, .616, y) for t, y in zip(e, (-.195, -.165, -.130, -.120))], [s_(s, t, 1, 0) for t in e], [.12, .10, .10, .10], .016, ends=False); q = s_(s, np.radians(83), .640, -.205); n = vg.un(q * [1, 0, 1]); g = np.cross((0, 1, 0), n); pillow(M, P['knt'], q, (.13, .15, .075), np.stack([-g, A3(0, 1, 0), -n], 1), (3, 3), .4)
        for t, l in ((.0, L), (1, L - .09)): b = g * s * (.02 + .075 * t); A.st(M, 'ktl', [q + n * .035 + A3(0, -.04, 0), q + n * .055 + b * .7 + A3(0, -.04 - l * .5, 0), q + n * .050 + b * 1.2 + A3(0, -.04 - l, 0)], [n, n, n], [.06, .125, .05], .016, ends=False)
    return M.finish(58)
L_ = lambda n, f, cr=58: {n + 'L': two(Q, n, 'Arm', f, cr=cr)[n + 'L']}
BB = dict(**two(Q, 'HandPlate', 'Arm', handplate, cr=45), RingCloth=(ringcloth, Q), BonePin=(bonepin, Q), **L_('StoneBangle', stonebangle, 50), **L_('RivetShoulder', rivetshoulder, 55), StoneNecklace=(stonenecklace, Q), CordWhistle=(cordwhistle, Q), **L_('BronzeRing', bronzering, 50), **two(Q, 'IronForearm', 'Arm', ironforearm, cr=50), FieldHat=(fieldhat, Q), **L_('StoneBeads', stonebeads, 75), DustCloth=(dustcloth, Q))
if __name__ == '__main__': run('stone_acc_upper', {Q: (2048, 2048)}, PAINTERS, BB, [])
