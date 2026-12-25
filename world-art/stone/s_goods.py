"""Stone Village: small wares that lie on the shop plates (origin = middle of the plate, 3.6 x 1.7 free, front -Y)
heavy.ps1 blender s_goods.py <log> prev|check|export <out> <names|all>"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mkit
mkit.PLAIN['steel'] = ((.30, .31, .33), .35, .8)
mkit.TILE['steel'] = 8
from s_props import *
def T(x, y, a, z=0): R = rz(a); return lambda u, v, w=0: V((x, y, z + w)) + R @ V((u, v, 0))
def blade_(k, P, L=1.15, w=.17, h=.10):
    """leaf-shaped knife with a wrapped grip and a ring"""
    a, b, l, r, u, d = P(-L * .30, 0, h), P(L * .62, 0, h), P(L * .02, w, h), P(L * .02, -w, h), P(L * .02, 0, h + .07), P(L * .02, 0, h - .05)
    for p, q, t in ((l, b, u), (b, r, u), (r, a, u), (a, l, u), (b, l, d), (r, b, d), (a, r, d), (l, a, d)): k.quad('steel', [p, q, t], 1.0)
    k.tube('cloth', [P(-L * .28, 0, h), P(-L * .72, 0, h)], .055, 7, .9, True, 1); k.tube('steel', [P(-L * .72 - .13 + .13 * math.cos(t), .13 * math.sin(t), h) for t in [i * math.pi / 5 for i in range(11)]], .03, 5, 1, True, 1)
def star(k, P, r=.42, h=.08):
    c, d = P(0, 0, h + .05), P(0, 0, h - .05); pts = [P((r if i % 2 == 0 else r * .3) * math.cos(i * math.pi / 4), (r if i % 2 == 0 else r * .3) * math.sin(i * math.pi / 4), h) for i in range(8)]
    for p, q in zip(pts, pts[1:] + pts[:1]): k.quad('steel', [p, q, c], 1); k.quad('steel', [q, p, d], .8)
def cloth_(k, mat='cloth', w=3.3, d=1.45): k.box(mat, (0, 0, .03), (w, d, .05), None, .01, .9)
def g(n): k = N('g_' + n); k.ground = 0; return k
def kunai(): k = g('kunai'); cloth_(k); blade_(k, T(.25, 0, 8), 2.2, .30, .14); return k
def kunais(): k = g('kunais'); cloth_(k); [blade_(k, T(-1.0 + .5 * i, .05 * (-1) ** i, 84 + 4 * i)) for i in range(5)]; return k
def shurikens(): k = g('shurikens'); cloth_(k, 'blue'); [star(k, T(x, y, a)) for x, y, a in ((-1.1, .1, 10), (-.25, -.25, 40), (.55, .2, 5), (1.2, -.2, 28))]; star(k, T(-.55, .3, 60), .42, .19); return k
def katana():
    k = g('katana'); [k.box('timber', (x, 0, .3), (.24, .9, .6), None, .04) for x in (-1.0, 1.0)]; k.box('timber', (0, 0, .08), (2.4, .7, .16), None, .04); P = lambda x, z: V((x, 0, .72 + z)); k.tube('coal', [P(-1.7, .10), P(-.8, .02), P(.2, .0), P(.75, .03)], [.05, .08, .085, .085], 8, 1, True, 1); k.disc('bronze', P(.80, .03), (1, 0, .05), .19, .06, 14); k.tube('cloth', [P(.83, .03), P(1.75, .10)], .075, 8, .9, True, 2); k.disc('bronze', P(1.77, .10), (1, 0, .05), .085, .05, 8); k.tube('rope', [(-.2, -.09, .72), (-.2, -.13, .45), (.1, -.13, .62)], .03, 5, 1, True, 1); return k
def explosive_kunais():
    k = g('explosive_kunais'); cloth_(k, 'rust')
    for i, x in enumerate((-.95, 0, .95)): P = T(x, 0, 82 + 7 * i); blade_(k, P, 1.2); k.box('sail', P(-.52, .0, .19), (.62, .26, .025), (0, 0, 82 + 7 * i), 0, 1.05); k.box('cloth', P(-.52, 0, .208), (.40, .06, .012), (0, 0, 82 + 7 * i), 0)
    return k
def smoke_bombs(): k = g('smoke_bombs'); k.ring('straw', [(0, 0), (.95, 0), (1.15, .35), (1.05, .35), (.9, .1), (0, .1)], 18, (0, 0), 1, [.6, .8, 1, .9, .6, .6]); [(lump(k, 'coal', (x, y, z), .27, .27, 8, i, .5), k.tube('rope', [(x, y, z + .2), (x + .08, y, z + .42)], .025, 4, 1, True, 1)) for i, (x, y, z) in enumerate(((-.5, -.2, .32), (.05, -.42, .32), (.55, -.1, .32), (.2, .38, .32), (-.4, .35, .32), (0, 0, .68)))]; return k
def chakra_paper(): k = g('chakra_paper'); k.box('timber', (0, 0, .06), (2.4, 1.4, .12), None, .03); [k.box('sail', (-.55 + .02 * i, .0, .14 + .035 * i), (.8, 1.05, .03), (0, 0, 3 * i - 6), 0, 1.05) for i in range(5)]; k.box('sail', (.62, 0, .15), (.8, 1.05, .04), (0, 0, -9), 0, 1.05); k.disc('coal', (.62, .3, .5), (0, 0, 1), .001, .001, 3) if False else None; k.tube('band', [(.62 + .24 * math.cos(t), .24 * math.sin(t), .18) for t in [i * math.pi / 6 for i in range(13)]], .018, 4, 1, True, 1); return k
def onigiri_(k, x, y, a, z=0):
    P = T(x, y, a, z); pr = [(-.42, 0), (.42, 0), (.46, .12), (.12, .72), (-.12, .72), (-.46, .12)]; f = [P(u, -.17, w) for u, w in pr]; b = [P(u, .17, w) for u, w in pr]; [k.quad('plaster', [q[i] for i in I_], 1.05) for q, I_ in ((f, (0, 1, 2, 5)), (f, (5, 2, 3, 4)), (b, (5, 2, 1, 0)), (b, (4, 3, 2, 5)))]
    for i in range(6): j = (i + 1) % 6; k.quad('plaster', [f[j], f[i], b[i], b[j]], 1.0)
    k.box('coal', P(0, 0, .16), (.34, .37, .33), (0, 0, a), .02)
def onigiri(): k = g('onigiri'); k.box('vegg', (0, 0, .025), (2.6, 1.3, .05), (0, 0, 4), 0); [onigiri_(k, x, y, a, .05) for x, y, a in ((-.75, .05, 8), (.1, -.05, -6), (.9, .1, 14))]; return k
def dango():
    k = g('dango'); k.ring('verdi', [(0, 0), (.75, 0), (1.25, .16), (1.2, .2), (.7, .07), (0, .07)], 20, (0, 0), 1, [.6, .8, 1, 1, .8, .8])
    for y, a in ((-.4, 4), (0, -3), (.42, 6)): P = T(0, y, a); k.tube('straw', [P(-1.15, 0, .3), P(1.0, 0, .3)], .03, 5, 1, True, 1); [k.ring(m, [(0, .1), (.16, .16), (.21, .3), (.16, .44), (0, .5)], 9, P(u, 0)[:2], 1, [.8, .9, 1, 1, 1]) for u, m in ((-.15, 'green'), (.27, 'plaster'), (.69, 'rust'))]
    return k
def pouch(n, m, s, extra=0):
    k = g(n); k.box(m, (0, 0, .42 * s), (1.35 * s, .75 * s, .84 * s), None, .14 * s); k.box(m, (0, -.06 * s, .70 * s), (1.45 * s, .84 * s, .42 * s), None, .12 * s, .8); k.disc('bronze', (0, -.5 * s, .60 * s), (0, -1, 0), .10 * s, .05, 10); [k.box('timber', (x * s, -.02 * s, .5 * s), (.14 * s, .9 * s, .95 * s), None, .03) for x in (-.42, .42)]
    if extra: [k.box(m, (sx * 1.0 * s, 0, .3 * s), (.55 * s, .6 * s, .6 * s), None, .1 * s, .9) for sx in (-1, 1)]
    if extra > 1: k.tube('rope', [(-.9 * s, .3 * s, .7 * s), (0, .45 * s, 1.25 * s), (.9 * s, .3 * s, .7 * s)], .05, 6, 1, True, 1)
    return k
def flak(): k = g('flak'); k.box('green', (0, 0, .22), (2.3, 1.4, .44), None, .1, .9); [k.box('green', (x, -.36, .5), (.86, .5, .2), None, .06, 1.1) for x in (-.55, .55)]; k.box('green', (0, .5, .6), (1.3, .36, .44), None, .1, 1); k.box('timber', (0, -.1, .47), (.08, 1.2, .04), None, 0); return k
def weighted_gear(): k = g('weighted_gear'); [(k.ring('timber', [(.42, 0), (.5, .06), (.5, .62), (.42, .68), (.36, .62), (.36, .06)], 14, (x, 0), 1, [.7, .9, 1, .9, .5, .4]), [k.box('steel', (x + .54 * math.cos(a), .54 * math.sin(a), .34), (.12, .2, .46), (0, 0, math.degrees(a)), .02) for a in [i * math.pi / 4 for i in range(8)]]) for x in (-.7, .7)]; return k
def fishing_rod(): k = g('fishing_rod'); [k.box('timber', (x, 0, .16), (.2, .8, .32), None, .03) for x in (-1.0, .9)]; k.tube('straw', [(-1.75, 0, .40), (-.4, 0, .38), (1.9, 0, .44)], [.085, .06, .02], 7, 1, True, 2); k.tube('cloth', [(-1.7, 0, .40), (-1.0, 0, .39)], .10, 8, .9, True, 1); k.disc('bronze', (-.8, -.12, .34), (0, 1, 0), .17, .12, 12); lump(k, 'cloth', (1.2, -.45, .0), .16, .2, 7, 1, .1); k.tube('rope', [(1.9, 0, .44), (1.7, -.35, .06), (1.25, -.45, .12)], .014, 4, 1, True, 1); return k
def spoon(): k = g('spoon'); cloth_(k, 'green', 2.8, 1.2); [(k.tube('trim', [T(x, 0, a)(-.75, 0, .11), T(x, 0, a)(.25, 0, .10)], [.05, .07], 6, 1, True, 1), k.ring('trim', [(0, .06), (.18, .06), (.27, .2), (.22, .2), (0, .11)], 12, T(x, 0, a)(.5, 0)[:2], 1, [.7, .8, 1, .9, .7])) for x, a in ((-.7, 80), (0, 92), (.7, 100))]; return k
def seal(n, m):
    k = g(n); k.box('timber', (0, 0, .07), (2.6, 1.1, .14), None, .04); k.tube('sail', [(-.95, 0, .42), (.95, 0, .42)], .27, 14, 1, True, 1); k.tube(m, [(-.35, 0, .42), (.35, 0, .42)], .285, 14, 1, True, 1); [k.tube('timber', [(s * .95, 0, .42), (s * 1.25, 0, .42)], [.12, .15], 9, 1, True, 1) for s in (-1, 1)]; k.disc('gold', (0, -.29, .44), (0, -1, 0), .15, .03, 12); return k
def scarf(): k = g('scarf'); [k.box('sail', (.04 * i, 0, .13 + .2 * i), (2.0 - .1 * i, 1.2 - .06 * i, .2), (0, 0, 2 * i - 3), .07, 1 + .03 * i) for i in range(3)]; k.box('sail', (.9, -.62, .1), (.8, .7, .1), (0, 0, 14), .03, 1.05); return k
def ingots(): k = g('ingots'); [k.box('steel', (x, y, z), (.8, .4, .26), (0, 0, a), .05) for x, y, z, a in ((-.5, -.25, .13, 4), (.45, -.2, .13, -5), (-.45, .3, .13, -3), (.5, .28, .13, 6), (0, 0, .4, 14))]; return k
def cookery():
    """open village kitchen: clay hearth with two fire mouths, hood and pots, a stone worktop with a tub, tiled lean-to roof (20 x 6, front -Y)"""
    k = N('cookery'); L = 20; k.box('stone', (0, 0, -.1), (L + 2, 8, .6), None, .12)
    for x in (-10.2, -3.4, 3.4, 10.2): k.beam('timber', (x, -3.2, .1), (x, -3.2, 9.4), .5, .5, .06); k.beam('timber', (x, 3.2, .1), (x, 3.2, 11.2), .5, .5, .06); k.beam('timber', (x, -4.8, 8.95), (x, 4.2, 11.48), .4, .5, .05); B(k, x, -3.2, 5, .6, .6, 9.6); B(k, x, 3.2, 5.6, .6, .6, 11)
    [k.beam('timber', (-11.2, y, z), (11.2, y, z), .5, .5, .05) for y, z in ((-3.2, 9.35), (3.2, 11.15))]; n = 7
    for i in range(n): y0, y1 = -5.0 + 9.4 * i / n, -5.0 + 9.4 * (i + 1) / n + .5; z = lambda y: 9.3 + (y + 5.0) * .28; k.box('tile', (0, (y0 + y1) / 2, (z(y0) + z(y1)) / 2 + .18), (23.6, y1 - y0, .3), (15.6 + 3, 0, 0), .04, .9 + .1 * (i % 2))
    k.box('clayb', (-6.2, .6, 1.7), (7.0, 4.4, 3.0), None, .25); k.box('stone', (-6.2, .55, 3.3), (7.5, 4.9, .4), None, .12); B(k, -6.2, .6, 1.8, 7.4, 4.8, 3.6)
    for x in (-7.9, -4.5): k.tube('coal', [(x, -1.63, 1.25), (x, -1.70, 1.25)], .85, 16, .6, True, 1); k.tube('stone', [(x + .95 * math.cos(t), -1.7, 1.25 + .95 * math.sin(t)) for t in [i * math.pi / 8 for i in range(17)]], .16, 6, 1, True, 1); [lump(k, 'ember' if j % 2 else 'coal', (x - .4 + .27 * j, -1.78, .55), .2, .28, 6, j, .1) for j in range(4)]
    k.ring('iron', [(0, 3.5), (.9, 3.5), (1.3, 4.1), (1.25, 4.8), (1.4, 4.95), (1.2, 4.95), (1.1, 4.7), (0, 4.65)], 16, (-7.9, .2), 1); k.ring('trim', [(0, 4.9), (1.2, 4.98), (0, 5.2)], 16, (-7.9, .2), 1); k.ring('trim', [(0, 5.1), (.2, 5.15), (.16, 5.4), (0, 5.45)], 8, (-7.9, .2), 1)
    k.ring('iron', [(0, 3.5), (.8, 3.5), (1.45, 3.95), (1.36, 3.98), (.75, 3.62), (0, 3.6)], 16, (-4.5, .2), 1); k.beam('timber', (-4.5, -1.0, 3.85), (-4.5, -2.7, 4.05), .16, .16, .02); k.ring('clayb', [(2.0, 3.4), (1.5, 6.0), (1.0, 8.0), (.9, 13.6), (1.15, 13.8), (1.15, 14.3), (.8, 14.3), (.7, 13.4), (0, 13.4)], 18, (-6.2, 2.0), 2, [.8, .9, 1, 1, 1, 1, .7, .4, .3])
    k.box('board', (3.4, .8, 1.6), (11.6, 3.6, 2.9), None, .06, 1, (0, 0, 1)); k.box('trim', (3.4, .7, 3.2), (12.4, 4.3, .36), None, .08); B(k, 3.4, .8, 1.8, 12.2, 4.2, 3.5); k.box('trim', (.2, .1, 3.46), (2.6, 1.5, .16), (0, 0, 6), .04, 1.1); k.box('steel', (.3, -.1, 3.58), (1.3, .34, .05), (0, 0, 24), 0); k.box('timber', (1.15, .28, 3.59), (.6, .16, .12), (0, 0, 24), .02)
    [lump(k, m, (x, y, 3.36), .3, .5, 8, i, .1) for i, (m, x, y) in enumerate((('veg', -.9, .9), ('veg', -.3, 1.2), ('vegg', .5, 1.3), ('vegg', 1.1, 1.1)))]; k.ring('verdi', [(0, 3.36), (.9, 3.36), (1.35, 4.1), (1.2, 4.1), (.9, 3.95), (0, 3.95)], 16, (4.0, .5), 1, [.6, .8, 1, .9, .8, .8]); [bowl(k, x, y, 3.38, .42, m) for x, y, m in ((6.2, -.2, 'plaster'), (7.2, .3, 'band'), (6.5, 1.1, 'verdi'))]; pot(k, 8.6, 1.0, 3.38, .62, 'clayb')
    k.beam('timber', (-2.6, 3.2, 7.4), (9.6, 3.2, 7.4), .3, .4, .04)
    for i, x in enumerate((-1.6, -.2, 1.2, 2.8, 4.6)): k.tube('iron', [(x, 3.15, 7.3), (x, 2.8, 7.1), (x, 2.75, 6.6)], .05, 5, 1, True, 1); (k.disc('iron', (x, 2.75, 6.75 - (.62 - .08 * (i % 3))), (0, 1, 0), .62 - .08 * (i % 3), .16, 14) if i < 3 else k.tube('straw', [(x, 2.8, 7.0), (x, 2.8, 6.3), (x, 2.8, 5.6)], [.08, .3, .06], 7, 1, True, 1))
    pot(k, -10.6, -1.2, .2, 1.3, 'band'); pot(k, 10.6, -.6, .2, 1.1, 'clayb'); k.at['fire'] = [[-7.9, -1.8, .8]]; return k
GK = dict(kunai=kunai, kunais=kunais, shurikens=shurikens, katana=katana, explosive_kunais=explosive_kunais, smoke_bombs=smoke_bombs, chakra_paper=chakra_paper, onigiri=onigiri, dango=dango, pouch1=lambda: pouch('pouch1', 'timber', .8), pouch2=lambda: pouch('pouch2', 'band', .95), pouch3=lambda: pouch('pouch3', 'timber', .95, 1), pouch4=lambda: pouch('pouch4', 'blue', 1.05, 2), flak=flak, weighted_gear=weighted_gear, fishing_rod=fishing_rod, spoon=spoon, seal1=lambda: seal('seal1', 'cloth'), seal2=lambda: seal('seal2', 'green'), seal3=lambda: seal('seal3', 'blue'), scarf=scarf, ingots=ingots)
GK = {'g_' + a: f for a, f in GK.items()}
if __name__ == '__main__': run({**GK, 'cookery': cookery, 'barber': barber, 'cart': cart})
