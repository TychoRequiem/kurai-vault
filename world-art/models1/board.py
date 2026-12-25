"""Notice board (missions and training). Origin = middle of the old panel, front = -Y (Roblox +Z), ground at z = GZ, posts at x = +-5.25.
Pieces: board, scroll (origin = middle of a Click part), tag (origin = middle of the rank text)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(17); g = Geo('board'); GZ = -6.42
# posts on stone feet
for s in (-1, 1):
    x = s * 5.25; box(g, 'wood', (x, 0, (GZ - .3 + 2.35) / 2), (.56, .56, 2.35 - GZ + .3), (0, 0, s * 1.5), .07, .02, .22)
    for e in (-1, 1):
        w = .62 + U(-.05, .08); hexa(g, 'stone', [(x - w, e * .84 - .56, GZ - .3), (x + w, e * .84 - .56, GZ - .3), (x - w, e * .84 + .54, GZ - .3), (x + w, e * .84 + .54, GZ - .3), (x - w * .84, e * .78 - .44, GZ + .62 + U(-.06, .06)), (x + w * .8, e * .78 - .44, GZ + .60), (x - w * .84, e * .78 + .42, GZ + .66), (x + w * .8, e * .78 + .42, GZ + .62)], .12, .04, skip='z')
        beam(g, 'wood', (x, e * 1.18, GZ + .5), (x, e * .20, GZ + 2.35), .26, .24, .04, .015, (1, 0, 0), .35)     # struts front and back
    lashing(g, (x, 0, GZ + 2.05), (0, 0, 1), .33, .055, 4, 5, 8, (1.12, 1.12), (1, 1, 0))
    box(g, 'iron', (x, 0, 2.0), (.62, .62, .16), (0, 0, s * 1.5), .02, .006); [rivet(g, 'iron', (x + o, -.315, 2.0), (0, -1, 0), .05, .04) for o in (-.17, .17)]
# rails with the tenon through the post and a wedge
for z, h in ((-3.12, .36), (1.72, .34)):
    box(g, 'wood', (0, .0, z), (12.0, .32, h), (0, U(-.15, .15), 0), .045, .015, .30)
    for s in (-1, 1): box(g, 'wood', (s * 5.72, 0, z), (.12, .52, .17), (0, 0, 0), .02, .01, .9)
# panel: painted planks, each a little different
z = -2.94; HH = [.66, .52, .72, .58, .63, .55, .66]; k = (1.55 + 2.94) / sum(HH)
for i, h in enumerate(HH):
    h *= k; box(g, 'paint', (U(-.02, .02), U(-.012, .012) + .03, z + h / 2), (10.02, .15, h - .006), (0, U(-.05, .05), 0), .025, .006, k=1.15); z += h
for x in (-3.3, 0, 3.3): box(g, 'wood', (x, .17, -.7), (.34, .13, 4.4), (0, U(-.6, .6), 0), .03, .012, k=.6)
for x in (-4.72, 4.72): box(g, 'wood', (x, -.09, -.70), (.30, .11, 4.46), (0, 0, 0), .03, .012, .5)
for x in (-4.72, 4.72):
    for z in (-2.6, -1.35, .0, 1.2): rivet(g, 'iron', (x, -.145, z), (0, -1, 0), .055, .04)
# shelf with rolled scrolls, an ink pot and a box for the reports
box(g, 'wood', (.2, -.42, -2.62), (8.6, .66, .11), (0, 0, 0), .03, .012, .65)
for x in (-3.6, .2, 4.0): beam(g, 'wood', (x, -.12, -3.05), (x, -.62, -2.68), .16, .13, .02, .008, (1, 0, 0), .3)
def roll(x, y, z, L, r, rot, seal=False):
    c, s = cos(rot), sin(rot); d = V((c, s, 0)); p = V((x, y, z)); log(g, p - d * L / 2, p + d * L / 2, r, r, 9, int(x * 31) + 7, 'paper', 'paper', 2, .02, .0); tube(g, 'rope', [p + V((-s, c, 0)) * cos(2 * pi * j / 8) * (r + .012) + V((0, 0, 1)) * sin(2 * pi * j / 8) * (r + .012) for j in range(8)], .022, 4, False, closed=True)
    if seal: rivet(g, 'seal', p + V((0, -r * .7, r * .72)), (0, -1, 1), .07, .03, 8)
g.t_paper = None
for a in ((-3.2, -.36, -2.43, 1.15, .125, .06, True), (-2.95, -.60, -2.45, 1.05, .11, -.10, False), (-3.1, -.45, -2.24, 1.10, .115, .02, True), (-1.75, -.45, -2.46, .95, .105, .5, False)): roll(*a)
box(g, 'wood', (2.75, -.42, -2.30), (1.3, .52, .54), (0, 0, 3), .03, .01, .15); box(g, 'wood', (2.75, -.43, -1.99), (1.42, .60, .10), (0, 0, 3), .025, .01, .75); box(g, 'iron', (2.75, -.70, -2.08), (.17, .05, .28), (0, 0, 3), .01, .004)
lathe(g, 'iron', [(0, 0), (.13, 0), (.17, .08), (.15, .17), (.09, .20), (.09, .24), (.0, .22)], 10, (1.25, -.45, -2.565), .3); tube(g, 'wood', [(1.27, -.45, -2.45), (1.40, -.47, -2.05)], .018, 5, tint=.9)
# old notices in the corners, small and torn, each on one nail
def note(cx, cz, w, h, rot, seed):
    rnd = random.Random(seed); c, s = cos(rot), sin(rot); E = [rnd.uniform(-.05, .05) for _ in range(5)]
    def P(u, v): x = (u - .5) * w; zz = (v - 1) * h + (E[min(4, int(u * 4.01))] if v == 0 else 0); y = -.075 - .10 * (1 - v) ** 2 * (.4 + u); return (cx + x * c - zz * s, y, cz + x * s + zz * c)
    cloth(g, 'paper', P, 4, 4, .2, True, .012, 1.3); rivet(g, 'iron', (cx - .06 * s, -.085, cz - .06), (0, -1, 0), .035, .035)
note(-4.15, 1.20, .52, .70, .05, 3); note(4.12, .10, .50, .74, -.06, 5); note(-4.10, -.75, .50, .56, -.08, 8)
# roof: brackets, two slopes of shingles, ridge
g.add([(-5, .10, -2.9), (5, .10, -2.9), (5, .10, 1.5), (-5, .10, 1.5)], [[3, 2, 1, 0]], 'wood', .1, k=.3)
RZ, EZ, RY = 3.42, 2.32, 1.75
for x in (-5.25, 0, 5.25):
    for s in (-1, 1): beam(g, 'wood', (x, 0, RZ - .34), (x, s * (RY - .05), EZ - .28), .24, .22, .04, .012, (1, 0, 0), .25)
    if x: beam(g, 'wood', (x, -1.15, 2.22), (x, 1.15, 2.22), .22, .24, .04, .012, (0, 0, 1), .4)
    else: beam(g, 'wood', (x, 0, 1.8), (x, 0, RZ - .3), .26, .26, .04, .012, (0, 1, 0), .4)
for s in (-1, 1):
    n = V((0, s * (RZ - EZ), RY)).normalized(); d = V((0, s * RY, EZ - RZ)).normalized(); L = hypot(RY, RZ - EZ); a = V((0, 0, RZ - .13))
    for t in (.42, 1.80): p = a + d * t - n * .02; beam(g, 'wood', p - V((6.05, 0, 0)), p + V((6.05, 0, 0)), .16, .14, .025, .01, n, .2)
    q = [V((-6.2, 0, 0)) + a + n * .05, V((6.2, 0, 0)) + a + n * .05]; e = d * (L + .02); vs = [q[0], q[1], q[1] + e, q[0] + e]; f = [0, 1, 2, 3] if (q[1] - q[0]).cross(e).dot(n) < 0 else [3, 2, 1, 0]; g.add(vs, [f], 'wood', .1, k=.5)   # boards seen from below
    R = 5; NT = 13
    for r in range(R):
        t0 = L * r / R - .06; w = 12.5 / NT
        for i in range(NT + (r % 2)):
            x0 = -6.25 + (i - (.5 if r % 2 else 0)) * w; x1 = x0 + w; x0 = max(-6.28, x0); x1 = min(6.28, x1); jw = .018; l = L / R + .16 + U(-.035, .05); h0, h1 = .06, .17 + U(-.02, .03); P = []
            for x, hh in ((x0 + jw, 1), (x1 - jw, 1)): P += [a + V((x, 0, 0)) + d * t0 + n * (.05 + h0), a + V((x, 0, 0)) + d * (t0 + l) + n * (.05 + h1 + U(-.012, .012)), a + V((x, 0, 0)) + d * (t0 + l) + n * .05]
            fs = [[0, 1, 4, 3], [1, 2, 5, 4], [0, 2, 1], [3, 4, 5]]; ok = (P[1] - P[0]).cross(P[4] - P[0]).dot(n) > 0; fs = fs if ok else [f[::-1] for f in fs]; g.add(P, fs, 'tile', None, None, None, .82)
x = -6.4
for i in range(8): w = 12.8 / 8; lathe(g, 'tile', [(.21, 0), (.24, .08), (.215, .16), (.205, w + .03)], 9, (x, 0, RZ + .06), None, 1.0, Matrix.Rotation(pi / 2, 3, 'Y')); x += w
for s in (-1, 1): lathe(g, 'tile', [(.0, .0), (.30, .0), (.33, .06), (.30, .16), (.21, .20)] if s < 0 else [(.21, -.20), (.30, -.16), (.33, -.06), (.30, .0), (.0, .0)], 12, (s * 6.52, 0, RZ + .06), .3, 1.0, Matrix.Rotation(pi / 2, 3, 'Y'))
print('board', g.tris())
# ---- one hanging scroll, origin = middle of the click plate (1.10 x 1.35)
s_ = Geo('scroll'); random.seed(3)
def P(u, v): return ((u - .5) * 1.02 * (1 + .015 * sin(v * 9)), -.05 - .05 * sin(v * pi) - .05 * (1 - v) ** 3 + .012 * sin(u * 6), -.53 + v * 1.10)
cloth(s_, 'script', P, 4, 7, .9, False)
for z, r, w in ((.60, .070, 1.24), (-.56, .085, 1.24)): log(s_, (-w / 2, -.06, z), (w / 2, -.06, z), r, r, 8, int(z * 50) + 90, 'wood', 'endgrain', 1, .01, 0)
for z, r in ((.60, .10), (-.56, .115)):
    for e in (-1, 1): lathe(s_, 'seal', [(0, -.05), (r * .8, -.05), (r, -.02), (r, .03), (r * .7, .055), (0, .055)], 9, (e * .635, -.06, z), .5, 1, Matrix.Rotation(pi / 2, 3, 'Y'))
lathe(s_, 'paper', [(.112, -.50), (.112, .50)], 9, (0, -.06, -.56), .1, 1, Matrix.Rotation(pi / 2, 3, 'Y'))
tube(s_, 'rope', [(-.52, -.06, .66), (-.25, -.05, .80), (0, -.05, .89), (.25, -.05, .80), (.52, -.06, .66)], .024, 5, tint=.5); rivet(s_, 'iron', (0, -.03, .895), (0, -1, 0), .05, .07, 7); rivet(s_, 'seal', (.30, -.115, -.30), (0, -1, .1), .11, .035, 9)
s_.parts = [(p0, p1, k_ * 1.9) for p0, p1, k_ in s_.parts]; print('scroll', s_.tris())
t_ = Geo('tag'); random.seed(5); box(t_, 'wood', (0, 0, 0), (1.72, .085, .46), (0, 0, 0), .03, .012, .06, k=1.5)
for e in (-1, 1): rivet(t_, 'iron', (e * .77, -.045, .0), (0, -1, 0), .04, .03, 6)
print('tag', t_.tris())
if __name__ == '__main__':
    B = run('board', [g, s_, t_], {'a': ((4.5, -17, -1.6), (0, 0, -1.6), 34), 'left': ((-13, -12, .5), (0, 0, -1.6), 34), 'back': ((9, 15, -1), (0, 0, -1.6), 34), 'close': ((1.2, -5.2, -.6), (.6, 0, -.3), 26), 'roof': ((5, -10, 6.5), (0, 0, 1.8), 34)}, ('mist', 'leaf'), copies=True, floor=GZ)
