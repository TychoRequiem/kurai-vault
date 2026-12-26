"""Cloud 70 in HD (70-hd.png), night operative, everything for everyone: black skirt to the knee, open in three places in front and behind, with a pale ash cloth in the openings; ash belt of three flat cords with a small bow. Sheet v70 (2048 x 1024).
Parts: CloudSlitSkirtFront and CloudSlitSkirtBack (whole panels with bones, SPEC below; the openings are deep folds in one skin, so a leg can never come through them), CloudAshBelt.
Reused: CloudServerBlouse and CloudServerSleeve (68) in charcoal, DuneCowl (Sand 8) in black, trousers, striped wraps and sandals of the shared set.
After cloud_68hd.py (panels) and cloud_30hd.py (belt, bow). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, seam_
from mist_17hd import soft
from stone_19hd import same, pk
from cloud_25hd import white
from cloud_26hd import files
from cloud_66hd import cool
S, KS = 'v70', 3.95; SIZE = (2048, 1024)
ASH = same('#9a9b9b')          # painted, not dyed: cloth in the openings, lining
YU, YJ, YB = -.40, -.47, -1.85          # still top edge under the belt, hinge, hem
WT, WB = -.13, -.478; WH = (WT - WB) * 64          # belt
PF, PB = [1.42, 2.0, 2.58], [4.42, 5.0, 5.58]; TF0, TB0 = 0., 3.; VS = lambda y: (YU + .02 - np.asarray(y, float)) * 64
OPEN_ = lambda y: S01((-.86 - np.asarray(y, float)) / .99) ** .9; W_ = lambda y: .006 + .135 * OPEN_(y); D_ = lambda y: .085 * S01((-.86 - np.asarray(y, float)) / .40)          # half width and depth of an opening
# ---------------------------------------------------------------- paint
def paint_skirt():
    H = float(VS(YB)); wd = 252
    for n, x0, t0, PL, seed in (('skf', 18, TF0, PF, 70021), ('skb', 1034, TB0, PB, 70022)):
        A, c = pnt(n, S, x0, 18, wd, H, KS, seed, smooth=2.2); c.ripple(.08, 11, 6); y = YU + .02 - c.y / 64; w = W_(y) * 64; lo = sstep(VS(-.50), VS(-.62), c.y); on_ = OPEN_(y) > 0
        for p in PL:
            z = c.x - 64 * (p - t0); a = np.abs(z); in_ = sstep(w + .15, w - .15, a) * on_
            c.layer(in_, ASH, 0., tint=0, keep=.4, shadow=0, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), in_)
            c.D *= 1 - in_ * (.34 * np.exp(-np.maximum(w - a, 0) / 1.3) + .30 * sstep(VS(-1.30), VS(-.86), c.y)).clip(0, .6)          # shade of the black edges, dark at the top
            c.D *= 1 - in_ * .12 * np.exp(-((a - w * .45) / .6) ** 2)          # two quiet folds in the pale cloth
            c.D *= 1 - .50 * np.exp(-((a - w) / .42) ** 2) * lo; c.H += 1.1 * np.exp(-np.maximum(a - w, 0) / 4.0) * (a >= w) * lo; dash(c, a - w - 1.9, c.y, lo * 1.)
        for t, d, a in ((.80, 1, .7), (1.16, -1, .7), (1.71, 1, .8), (2.29, -1, .8), (2.84, 1, .7), (3.2, -1, .7), (4.14, -1, .7), (4.71, 1, .8), (5.29, -1, .8), (5.86, 1, .7)):
            if t0 + .1 < t < t0 + 3.85: soft(c, (64 * (t - t0), VS(-.58)), (64 * (t - t0) + 2 * d, VS(-1.6)), .02, 5.0, 1.1 * a)
        for e in (c.x - 64 * .06, 64 * 3.94 - c.x): turned(c, e, 4.2, c.y)
        turned(c, H - c.y, 5.6, c.x); c.D *= 1 - .36 * sstep(VS(-.64), VS(-.51), c.y); calm(c, .12); fine(A, 1.06, .97, celshade=.16, dirt=.01, wear=.35)
    Q, c = pnt('lin', S, 1640, 560, 30, 30, 3, 70013, smooth=2, col=ASH, tint=0); c.Cl = 1 + 0 * c.H; c.ripple(.2, 5, 5); clean(Q, 1, 1, dirt=0, pad=10)
def paint_belt():
    U_, c = pnt('blt', S, 60, 470, 384, WH, 3.8, 70031, True, 1.6); c.ripple(.08, 3, 12); q = c.y / WH * 3 % 1
    c.H += 1.1 * np.sin(np.pi * q) ** .5; c.D *= 1 - .42 * np.exp(-(np.minimum(q, 1 - q) / .055) ** 2)
    for k in (.5, 1.5, 2.5): stitches(c, [(-2, k * WH / 3), (386, k * WH / 3)], (0,))
    calm(c, .2); fine(U_, 1.05, .98, celshade=.14, dirt=.01, wear=.35)
    C, c = pnt('crd', S, 60, 640, 60, 7, 6, 70032, smooth=.9); c.H += .7 * np.sin(np.pi * S01(c.y / 7)) ** .6; [stitches(c, [(0, y), (60, y)], (0,)) for y in (1.3, 5.7)]; calm(c, .2); fine(C, 1.05, 1., celshade=.1, dirt=.01)
    K, c = pnt('knt', S, 520, 640, 24, 24, 5, 70033, smooth=1.0); c.ripple(.2, 4, 4); [soft(c, (x, 1), (x + 2, 23), .1, 2., .9) for x in (7, 15)]; calm(c, .2); fine(K, 1.03, .95, celshade=.12, dirt=.01)
# ---------------------------------------------------------------- skirt
O_ = lambda y: pk([(YU, .066), (YJ, .080), (-.62, .118), (-1.0, .190), (-1.4, .264), (YB, .335)], y); OS = lambda y: pk([(YU, .048), (YJ, .058), (-.62, .092), (-1.0, .166), (-1.4, .246), (YB, .325)], y)
YP = [YU, YJ, -.58, -.72, -.86, -.98, -1.12, -1.30, -1.50, -1.68, YB]; ST = (-1, -.88, 0, .88, 1)
cols = lambda L, PL: [(q, s) for q in L for s in ((0,) if q not in PL else ST)]
CF_, CB_ = cols([.06, .5, .97, 1.03, 1.18, 1.42, 1.71, 2.0, 2.29, 2.58, 2.82, 2.97, 3.03, 3.5, 3.94], PF), cols([3.06, 3.5, 3.97, 4.03, 4.18, 4.42, 4.71, 5.0, 5.29, 5.58, 5.82, 5.97, 6.03, 6.5, 6.94], PB)
def panel_(name, back):
    """front or back: round both sides too, one closed skin (outside, turned edges, pale lining); the openings are real steps"""
    M = Mesh(name, 'Torso'); p = P['skb' if back else 'skf']; C, PL, t0 = (CB_, PB, TB0) if back else (CF_, PF, TF0); q, s = np.array([a for a, _ in C]), np.array([b for _, b in C], float)
    def off(t, y):
        t = np.asarray(t, float); d = np.min([np.abs(t - a) for a in PL], 0); o = np.where(side6(t % 6), OS(y) - (.056 if back else 0), O_(y)); return o - float(D_(np.mean(y))) * np.clip((1 - d / float(W_(np.mean(y)))) / .115, 0, 1)
    c_, up = (5, .24) if back else (2, .17); yf = lambda t, y: y + up * float(S01((YJ - y) / (YJ - YB))) ** 2 * S01((np.abs(np.asarray(t, float) - c_) - 1.45) / .49) ** 1.5          # hem rises towards the hidden side edge
    sheet(M, p, 1, .5, q + s * .001, YP, off, YU + .02, lambda T, y: q + s * float(W_(np.mean(y))), lambda y: .45 * float(S01((YJ - np.mean(y)) / .40)), .022, 11, ends=(1, 1), uf=lambda t: 64 * (np.asarray(t, float) - t0), med=MED(p), lp=P['lin'], yf=yf); return M.finish(50)
SPEC = dict(CloudSlitSkirtFront=dict(pre='NSF', x=(.55, 0., -.55), hinge=YJ, step=.36, rows=4, hem=YB, back=0), CloudSlitSkirtBack=dict(pre='NSB', x=(.55, 0., -.55), hinge=YJ, step=.36, rows=4, hem=YB, back=1)); TUNE = dict(CloudSlitSkirtFront=dict(Edge=.05, Margin=.24), CloudSlitSkirtBack=dict(Edge=.05, Air=.95, Margin=.24))
# ---------------------------------------------------------------- belt
def ribbon(M, pts, n, w):
    a = np.array(pts, float); p = P['crd']; u = p.uv(np.linspace(2, 58, len(a)), 0)[0]; d = np.gradient(a, axis=0); s = np.cross(d, n); s /= np.linalg.norm(s, axis=1, keepdims=True); g = np.stack([a - s * w / 2, a + s * w / 2]); v = p.uv(0, np.array([.4, 6.6]))[1]; face(M, g + n * .018, u, v, tuple(n)); face(M, g, u, v, tuple(-n))
def belt():
    M = Mesh('CloudAshBelt', 'Torso'); p = P['blt']; h = (WT - WB) / 3; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    WP = [(WT, .100), (WT - .016, .120), (WT - h / 2, .130), (WT - h, .114), (WT - 1.5 * h, .132), (WT - 2 * h, .116), (WT - 2.5 * h, .132), (WB + .016, .122), (WB, .104)]
    off = lambda t, y: pk(WP, y) - .030 * side6(np.asarray(t, float) % 6) + .010 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2); sheet(M, p, 1, .5, T, [y for y, _ in WP], off, WT, gain=.8, tuck=(1, 1))
    at = np.array([0, WT - 1.5 * h, -.5 - .148]); n = np.array([0, 0, -1.]); q = lambda a, b, c: tuple(at + np.array([a, b, 0]) + n * c)
    for s_ in (1, -1):
        ribbon(M, [q(0, .006, .014), q(s_ * .13, .085, .052), q(s_ * .25, .025, .042), q(s_ * .12, -.045, .016)], n, .095); ribbon(M, [q(s_ * .016, -.006, .034), q(s_ * .056, -.13, .036), q(s_ * .094, -.27, .030), q(s_ * .125, -.47 if s_ > 0 else -.43, .030)], n, .098)
    r = .066; g = np.array([[q(r * a * j, r * 1.25 * b * j, c) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))] for j, c in ((1.1, .0), (1., .050), (.05, .064))]); k = P['knt']; f = np.cross(g[1, 0] - g[0, 0], g[0, 1] - g[0, 0]) @ (g[0, 0] + g[0, 1] - 2 * at) > 0; M.grid(g, k.uv(np.linspace(1, 23, 5), 0)[0], k.uv(0, np.array([1., 12, 22]))[1], flip=not f); return M.finish(56)
B70 = dict(CloudAshBelt=(belt, S), CloudSlitSkirtFront=(lambda: panel_('CloudSlitSkirtFront', 0), S), CloudSlitSkirtBack=(lambda: panel_('CloudSlitSkirtBack', 1), S))
if __name__ == '__main__':
    ms = run('cloud70', {S: SIZE}, [paint_skirt, paint_belt], B70, []); 'paint' in sys.argv and (white(S), cool(S)); files(ms, 70, SPEC, {n: O_ for n in SPEC}, SIZE)
