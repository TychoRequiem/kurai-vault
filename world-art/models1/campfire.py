"""Campfire: ring of worn river stones, ash bed, burnt logs, kettle on a forked green-wood frame. Floor z=0, about 5 studs across."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(4); g = Geo('fire'); set_soot(1.75)
# ring: every stone its own size, one gap where the ash is raked out
t = .35; i = 0; end = .35 + 2 * pi - .42
W_ = [.62, .50, .70, .46, .58, .74, .48, .64, .52, .68, .44, .60]
while t < end - .1:
    w = W_[i % len(W_)]; r0 = w * .5 * 1.98; c = t + w / 2; hgt = (.40, .52, .36, .47, .58, .39, .50, .43, .55, .37, .48, .42)[i % 12]; R = 1.98 + U(-.07, .09)
    stone(g, 'stone', (cos(c) * R, sin(c) * R, hgt * .62), (.40 + U(-.04, .06), r0 * 1.12, hgt), seed=11 + i, cuts=13, sub=3, rot=c + U(-.12, .12), bury=-hgt * .52, tint=U(0, 1), lim=300); t += w; i += 1
n = i
# a few small stones that rolled out
for x, y, r in ((2.62, .55, .20), (-2.42, 1.42, .17), (1.52, -2.48, .22), (2.42, -.62, .13), (-1.05, 2.60, .14)): stone(g, 'stone', (x, y, r * .45), (r * 1.2, r, r * .8), seed=int(x * 90) + 400, cuts=7, sub=1, bury=-r * .5, tint=U(0, 1))
# ash: low heap with a rim, runs out through the gap
M = 26; rings = [(.0, .34), (.5, .33), (.95, .24), (1.35, .13), (1.72, .05), (1.98, -.03)]; vs = [V((0, 0, .34))]; gap = .14
for r, z in rings[1:]:
    for j in range(M): q = 2 * pi * j / M; d = abs((q - gap + pi) % (2 * pi) - pi); rr = r * (1 + (.42 * ss(.42, .0, d) if r > 1.5 else 0) + U(-.03, .03)); vs.append(V((cos(q) * rr, sin(q) * rr, z + (U(-.035, .035) if r < 1.9 else 0))))
fs = [[0, 1 + j, 1 + (j + 1) % M] for j in range(M)] + [[1 + a * M + j, 1 + (a + 1) * M + j, 1 + (a + 1) * M + (j + 1) % M, 1 + a * M + (j + 1) % M] for a in range(4) for j in range(M)]
g.add(vs, fs, 'ash', .5, None, [[(vs[i][0], vs[i][1]) for i in f] for f in fs])
# logs leaning together, burnt inside
L = [(.15, 1.62, .26, .20, .17), (1.32, 1.50, .22, .17, .30), (2.62, 1.68, .28, .22, .20), (3.86, 1.52, .23, .18, .34), (5.08, 1.62, .25, .20, .22)]
for k, (an, R, r0, r1, z0) in enumerate(L):
    p = V((cos(an) * R, sin(an) * R, z0 + r0 + .10)); q = V((cos(an + pi + .35) * .20, sin(an + pi + .35) * .20, 1.02 + .07 * k)); log(g, p, q, r0, r1, 11, 30 + k, 'firelog', 'endgrain' if k % 2 == 0 else 'firelog', 7, .07, .09)
log(g, (-1.15, -.75, .42), (.95, -.62, .46), .19, .17, 8, 51, 'firelog', 'firelog', 4)
for i in range(16): a = U(0, 6.28); r = U(.25, 1.45); lump(g, 'coal', (cos(a) * r, sin(a) * r, .30 - .10 * r + U(0, .04)), U(.10, .20), (1.15, 1, .7), .25, k=.6)
print('fire', n, 'stones', g.tris())
# frame with kettle
f = Geo('frame'); H = 3.5
for s in (-1, 1):
    x = s * 2.62; base = V((x, .10 * s, -.15)); top = V((x - s * .10, -.04, H - .30)); log(f, base, top, .115, .095, 7, 60 + s, 'bark', 'endgrain', 5, .06, .012)
    for e, L_ in ((-1, .52), (1, .46)): log(f, top - V((0, 0, .06)), top + V((s * .04, e * .27, L_)), .088, .062, 6, 63 + s + e * 3, 'bark', 'endgrain', 2, .05, .02)
    stone(f, 'stone', (x + s * .06, .36, .10), (.24, .20, .20), seed=70 + s, cuts=8, sub=1, bury=-.1, tint=.3); stone(f, 'stone', (x - .04, -.30, .09), (.22, .18, .17), seed=75 + s, cuts=8, sub=1, bury=-.08, tint=.7); lashing(f, top - V((0, 0, .10)), top - base, .115, .032, 4, 4, 7)
log(f, (-3.02, .02, H - .05), (3.05, .02, H + .02), .082, .070, 7, 81, 'bark', 'endgrain', 7, .05, .006)
zk = 1.86   # bottom of the kettle
K = [(.0, .0), (.30, .0), (.47, .05), (.60, .18), (.65, .36), (.61, .54), (.48, .68), (.40, .73), (.40, .79), (.36, .79)]; lathe(f, 'iron', K, 20, (0, 0, zk), .4)
lathe(f, 'iron', [(.41, .775), (.40, .82), (.26, .89), (.08, .925), (.0, .93)], 18, (0, 0, zk), .7); tube(f, 'iron', [(0, 0, zk + .92), (0, 0, zk + .99)], [.04, .05], 6, tint=.6); lump(f, 'iron', (0, 0, zk + 1.02), .085, (1, 1, .8), .05, .6)
tube(f, 'iron', [(.56, 0, zk + .30), (.76, 0, zk + .42), (.88, 0, zk + .62), (.99, 0, zk + .70)], [.135, .10, .075, .070], 8, tint=.5)
B = [(cos(pi * j / 10) * .53, 0, zk + .66 + sin(pi * j / 10) * .62) for j in range(11)]; tube(f, 'iron', [(p[0] * 0 + .02 * 0, p[0], p[2]) for p in B], .030, 5, tint=.6)
for s in (-1, 1): ring3(f, 'iron', (0, s * .52, zk + .66), (0, 1, 0), .07, .026, 8, 4)
# hook of the kettle: iron S on the bar
hz = zk + 1.27; pts = [(0, -.05, hz - .02), (0, 0, hz - .075), (0, .07, hz - .02), (0, .05, hz + .10), (0, -.01, H - .30), (0, -.02, H - .10), (0, -.10, H + .0), (0, -.05, H + .115), (0, .05, H + .125), (0, .12, H + .03)]; tube(f, 'iron', pts, .032, 5, tint=.5)
print('frame', f.tris())
# glowing pieces
e = Geo('embers'); random.seed(9)
for i in range(16): a = U(0, 6.28); r = U(.05, .95); lump(e, 'glow', (cos(a) * r, sin(a) * r, .39 - .10 * r + U(0, .05)), U(.07, .15), (1.1, 1, .75), .25)
run('campfire', [g, f, e], {'a': ((5.2, -7.2, 4.2), (0, 0, 1.35), 40), 'left': ((-7.6, -3.6, 3.6), (0, 0, 1.4), 40), 'back': ((3.0, 8.2, 3.8), (0, 0, 1.4), 40), 'close': ((2.3, -4.1, 2.9), (0, -.1, .75), 34)}, ('mist', 'leaf'), plain=('embers',))
