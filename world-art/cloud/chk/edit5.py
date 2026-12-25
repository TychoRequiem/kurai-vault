def sub(f, prs):
    s = open(f, encoding='utf8').read()
    for a, b in prs: assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8', newline='\n').write(s)
sub('mkit.py', [("def lump(k, mat, p, r, h, seg=9", '''def leaf(k, x, y, z, a=0, w=.62, h=.88, n=1, ink=True, bend=.05):
    """written sheet(s) at real size: thin, ends lifting a little, ink columns; z = table top"""
    for q in range(n):
        R = rz(a + q * 11); P = lambda u, v, t=0: V((x + q * .07, y + q * .05, z + .012 + q * .02)) + R @ V((u * w, v * h, t)); e = (-.5, -.28, .28, .5); t = (bend, 0, 0, bend * 1.6)
        for i in range(3): p = [P(-.5, e[i], t[i]), P(.5, e[i], t[i]), P(.5, e[i + 1], t[i + 1]), P(-.5, e[i + 1], t[i + 1])]; k.poly('sail', p, [(v.x / 6, v.y / 6) for v in p], [.9, .9, 1, 1]); k.poly('sail', p[::-1], [(v.x / 6, v.y / 6) for v in p[::-1]], .6)
        if ink and q == n - 1: [k.quad('ink', [P(u - .035, v0, .012), P(u + .035, v0, .012), P(u + .035, .30, .012), P(u - .035, .30, .012)], 1) for u, v0 in ((-.3, -.24), (-.1, -.10), (.1, -.24), (.3, .02))]
def lump(k, mat, p, r, h, seg=9''')])
sub('challs.py', [("k.box('sail', (x - .5, y, g + 2.5), (1.0, 1.3, .1), (0, 0, 6 * (-1) ** (i + j)), 0); k.box(('rust', 'cloth', 'green')[(i + j) % 3], (x + 1.0, y + .1, g + 2.56), (.8, 1.1, .22), (0, 0, -8), .02)",
  "leaf(k, x - .5, y, g + 2.45, 6 * (-1) ** (i + j), n=1 + (i + j) % 2); k.box(('rust', 'cloth', 'green')[(i + j) % 3], (x + 1.0, y + .1, g + 2.53), (.58, .8, .16), (0, 0, -8), .02)"),
 ("[k.box('sail', (x, y, z + 3.5 + .07 * i), (1.6, 2.1, .1), (0, 0, a), 0) for i, (x, y, a) in enumerate(((-4.6, 22, 5), (-4.5, 22.1, -7), (.4, 21.6, 3)))]", "[leaf(k, x, y, z + 3.45, a, n=n_) for x, y, a, n_ in ((-4.6, 22, 5, 3), (-3.6, 21.5, -14, 1), (.3, 21.3, 3, 1), (-5.4, 21.3, 20, 1))]"),
 ("k.ring('sail', [(4.2, G + 2.98), (0, G + 2.98)], 20, (0, 0), 1); lump(k, 'stone', (1.4, .8, G + 2.96), .7, 1.4, 7, 2, .1); lump(k, 'moss', (-1.2, -.6, G + 2.96), 1.0, .6, 8, 5, .1)",
  "k.ring('gold', [(3.75, G + 2.94), (3.7, G + 3.12), (3.45, G + 3.14), (3.4, G + 3.0)], 32, (0, 0), 3, [.7, 1, 1, .7]); k.ring('moss', [(3.5, G + 3.0), (2.6, G + 3.06), (1.4, G + 3.0)], 32, (0, 0), 1, [.7, 1, .9]); k.ring('cloth', [(1.45, G + 2.99), (0, G + 2.99)], 24, (0, 0), 1, [1.3, 1.6]); [lump(k, 'stone', (2.75 * math.cos(a_ * .55), 2.75 * math.sin(a_ * .55), G + 2.98), .34 + .12 * (a_ % 3), .7 + .35 * (a_ * 7 % 4), 6, a_, .1) for a_ in range(11) if a_ not in (2, 7)]; k.ring('sail', [(.3, G + 3.0), (.26, G + 3.7), (.36, G + 3.8), (0, G + 4.3)], 10, (0, 2.0), 1); [leaf(k, 4.6 * math.cos(b), 4.6 * math.sin(b), G + 2.95, math.degrees(b) + 90, n=1 + i_ % 2) for i_, b in enumerate((.4, 2.2, 3.9, 5.3))]")])
sub('round2.py', [("k.box('sail', (11.4, 1.6, g + 2.96), (2.2, 1.2, .1), (0, 0, 9), 0)", "leaf(k, 11.4, 1.6, g + 2.92, 9, n=2)"),
 ("(k.box('sail', f(-1.2, 1.0, 3.9), (1.8, 1.2, .14), f.R, 0),", "(leaf(k, f(-1.2, 1.0, 3.84).x, f(-1.2, 1.0, 3.84).y, f(-1.2, 1.0, 3.84).z, a, n=2),"),
 ("k.box('sail', (x, -1.4, g + 2.06), (1.7, 2.3, .06), (0, 0, 8), 0)", "leaf(k, x, -1.4, g + 2.0, 8, n=2)")])
sub('halls_m.py', [("k.box('sail', (5.4, 3.3, g + 3.58), (1.7, 1.2, .1), (0, 0, 8), 0)", "leaf(k, 5.4, 3.3, g + 3.53, 8)"),
 ("[k.box('sail', (x, yd - .8, zt + 3.76), (1.5, 1.1, .16 + .1 * i), (0, 0, 12 * i - 8), 0) for i, x in enumerate((-3.6, -1.0, 2.0))]", "[leaf(k, x, yd - .8, zt + 3.7, 12 * i - 8, n=1 + i) for i, x in enumerate((-3.6, -1.0, 2.0))]")])
# ------------------------------------------------ garden pieces (item 7)
sub('cprops.py', [("T_ = {n: NA.guarded", '''def bedframe(k, w, d):
    """earth bed: split logs round it, raked soil with ridges"""
    for s in (-1, 1): k.tube('logb', [(-w / 2 - .3, s * d / 2, .22), (0, s * (d / 2 + .08), .30), (w / 2 + .3, s * d / 2, .24)], .34, 7, .9, True, 1); k.tube('logb', [(s * w / 2, -d / 2, .26), (s * w / 2, d / 2, .24)], .30, 7, .8, True, 1)
    n = max(2, round(d / 2.4)); ys = [-d / 2 + .2 + (d - .4) * i / (2 * n) for i in range(2 * n + 1)]
    for i in range(2 * n): z0, z1 = (.10, .52) if i % 2 == 0 else (.52, .10); fq(k, 'soil', [(-w / 2 + .2, ys[i], z0), (w / 2 - .2, ys[i], z0), (w / 2 - .2, ys[i + 1], z1), (-w / 2 + .2, ys[i + 1], z1)], (0, 0, 1), 1.0 if i % 2 == 0 else .8)
    k.col += [['b', 0, 0, .1, w + .6, d + .6, .9, 0]]; k.ground = .5; return [ys[2 * i + 1] for i in range(n)]
def rosette(k, x, y, z, s, mat, sd):
    """cabbage: two rings of cupped leaves round a head"""
    for r, h, m, o in ((1.0, .55, 6, 0), (.66, .72, 5, .5)):
        for i in range(m):
            a = 2 * math.pi * (i + o) / m + sd; d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); p = V((x, y, z)); A, B1, C1, E = p, p + d * r * s * .62 + t * .40 * s + UPZ * h * .45 * s, p + d * r * s + UPZ * h * s, p + d * r * s * .62 - t * .40 * s + UPZ * h * .45 * s
            for q in ((A, B1, C1, E), (E, C1, B1, A)): k.poly(mat, list(q), [(v.x / 3, v.y / 3) for v in q], [.45, .9, 1.15, .9])
    k.ring(mat, [(.34 * s, z), (.40 * s, z + .4 * s), (0, z + .74 * s)], 7, (x, y), 1, [.5, 1.1, 1.25])
def gplot_a():
    """vegetable bed: cabbages, onions and squash in rows"""
    k = NA.tree('gplot_a'); Y = bedframe(k, 13, 7.2)
    for j, y in enumerate(Y):
        for i in range(6 if j < 2 else 5):
            x = -5.3 + 2.1 * i + .5 * (j % 2)
            if j == 0: rosette(k, x, y, .42, .82, 'greenl', i)
            elif j == 1:
                for q in range(4): a = q * 1.6 + i; k.tube('greenl', [(x, y, .4), (x + .18 * math.cos(a), y + .18 * math.sin(a), 1.1), (x + .5 * math.cos(a), y + .5 * math.sin(a), 1.65)], [.07, .06, .01], 4, [.7, 1, 1.2], False, 1)
            else: clump(k, (x, y, .75), .85, .55, 'bush', 5, i); lump(k, 'veg', (x + .7, y - .55, .35), .34, .5, 7, i, .1)
    return k
def gplot_b():
    """bean rows on pole frames, a water tub and a hoe"""
    k = NA.tree('gplot_b'); bedframe(k, 13, 5.0)
    for i in range(5):
        x = -5.2 + 2.6 * i; [k.tube('cane', [(x, s * 1.5, .2), (x, -s * .22, 6.2)], .09, 5, 1, True, 1) for s in (-1, 1)]
        for s in (-1, 1): [clump(k, (x + .12 * s, s * (1.5 - 1.5 * t), .4 + 5.4 * t), .72 - .2 * t, .85, 'bush', 5, i * 3 + int(9 * t)) for t in ((.22, .62) if (i + (s > 0)) % 2 else (.40, .78))]
    k.tube('cane', [(-5.9, 0, 5.75), (5.9, 0, 5.75)], .10, 5, 1, True, 1); k.ring('trim', [(0, .0), (1.0, .0), (1.15, 1.5), (1.0, 1.5), (.95, .3), (0, .3)], 14, (8.4, .4), 1, [.6, .8, 1, .9, .5, .5]); k.ring('pane', [(.97, 1.2), (0, 1.21)], 14, (8.4, .4), 1); [k.ring('iron', [(1.06 + d_, z - .08), (1.10 + d_, z), (1.06 + d_, z + .08)], 14, (8.4, .4), 1) for z, d_ in ((.4, .0), (1.1, .06))]
    k.tube('timber', [(7.6, -2.0, -.1), (7.9, -.5, 5.0)], .10, 5, 1, True, 1); k.box('iron', (7.62, -1.9, .3), (.8, .1, .5), (10, 0, 0), .02); k.col += [['b', 0, 0, 3, 11.4, 1.4, 5.4, 0], ['c', 8.4, .4, 1.15, 0, 1.5]]; return k
def washline():
    """two lacquer posts with cross arms, a sagging line, cloths that hang in the wind and a basket"""
    k = N('washline'); L = 8.0
    for s in (-1, 1): k.ring('stone', [(.9, -.5), (.8, .4), (0, .5)], 9, (s * L, 0), 1, [.6, 1, 1]); k.beam('timber', (s * L, 0, .2), (s * L, 0, 8.6), .5, .5, .06); k.beam('timber', (s * L, -1.7, 8.1), (s * L, 1.7, 8.1), .34, .36, .04); k.col += [['b', s * L, 0, 4.2, .8, .8, 8.8, 0]]
    sag = lambda x: 8.05 - .75 * (1 - (x / L) ** 2)
    for y in (-1.4, 1.4): rope(k, (-L, y, 8.05), (L, y, 8.05), .75, .05, 8)
    for i, (x0, w, h, y, m) in enumerate(((-6.6, 2.6, 4.2, -1.4, 'sail'), (-3.4, 1.9, 2.6, -1.4, 'cloth'), (-.8, 3.2, 4.4, -1.4, 'rust'), (3.4, 2.2, 3.0, -1.4, 'sail'), (-5.2, 3.0, 3.6, 1.4, 'cloth'), (-1.4, 1.6, 2.2, 1.4, 'golds'), (1.2, 2.8, 4.6, 1.4, 'sail'), (4.8, 1.8, 3.2, 1.4, 'rust'))):
        n, mz = 4, 4; P = lambda a, b: V((x0 + w * a, y + (b ** 1.5) * (.55 * math.sin(a * 5 + i) + .5) + .02, sag(x0 + w * a) + .05 - h * b))
        for a in range(n):
            for b in range(mz):
                q = [P(a / n, b / mz), P((a + 1) / n, b / mz), P((a + 1) / n, (b + 1) / mz), P(a / n, (b + 1) / mz)]; uv = [(p.x / 4, p.z / 4) for p in q]; cc = [.86 + .14 * math.sin((a + d) * 1.7 + i) for d in (0, 1, 1, 0)]; k.poly(m, q[::-1], uv[::-1], cc[::-1]); k.poly(m, q, uv, [.8 * c for c in cc])
        [k.box('trim', (x0 + w * t, y, sag(x0 + w * t) + .02), (.10, .16, .34), None, 0) for t in (.12, .88)]
    basket(k, 5.6, 0, 0, 1.1, None, 1); lump(k, 'sail', (5.6, 0, .55), .8, .7, 8, 3, .1); return k
def toolshed():
    """open lean-to: firewood on one side, hoes, buckets and straw on the other"""
    k = N('toolshed'); slab(k, 'stone', 11.4, 6.8, -1, .45, batter=.2); [k.beam('timber', (x, y, .3), (x, y, z), .5, .5, .06) for x in (-5, 0, 5) for y, z in ((-2.7, 7.0), (2.7, 5.6))]; k.box('board', (0, 2.8, 3.0), (10.2, .24, 5.2), None, .02, 1, (0, 0, 1)); [k.box('board', (s * 5.05, 0, 2.6), (.24, 5.4, 4.3), None, .02, .9, (0, 0, 1)) for s in (-1, 1)]
    [k.beam('timber', (-5.6, y, z), (5.6, y, z), .42, .46, .04) for y, z in ((-2.7, 7.1), (2.7, 5.75))]; p0, p1 = V((0, -4.3, 7.75)), V((0, 4.0, 5.55)); up = (p1 - p0)
    for s_, m, c in ((.16, 'tileb', 1), (-.12, 'timber', .7)): q = [p0 + V((-6.7, 0, s_)), p0 + V((6.7, 0, s_)), p1 + V((6.7, 0, s_)), p1 + V((-6.7, 0, s_))]; fq(k, m, q, (0, 0, 1 if s_ > 0 else -1), c)
    [k.beam('timber', p + V((-6.8, 0, 0)), p + V((6.8, 0, 0)), .34, .44, .04) for p in (p0, p1)]; [k.beam('timber', p0 + V((s * 6.7, 0, 0)), p1 + V((s * 6.7, 0, 0)), .30, .46, .04) for s in (-1, 1)]; [k.tube('tileb', [p0 + V((x, 0, .2)), p1 + V((x, 0, .2))], .2, 6, 1, True, 1) for x in (-6.4, -4.8, -3.2, -1.6, 0, 1.6, 3.2, 4.8, 6.4)]
    [k.tube('logb', [(-4.6 + .78 * j + .39 * (i % 2), -1.6, .85 + .66 * i), (-4.6 + .78 * j + .39 * (i % 2), 2.4, .85 + .66 * i)], .37, 7, .8 + .05 * ((i * 3 + j) % 5), True, 1) for i in range(5) for j in range(6 - i % 2)]
    [(k.tube('timber', [(x, 1.6, .5), (x + .3, 2.55, 5.0)], .10, 5, 1, True, 1), k.box('iron', (x - .02, 1.5, .75), (w, .1, .6), (12, 0, 0), .02)) for x, w in ((1.2, .9), (2.4, 1.3))]; basket(k, 3.9, .9, .45, 1.1, 'veg', 3); k.ring('trim', [(0, .5), (.7, .5), (.85, 1.7), (.75, 1.7), (.65, .7), (0, .7)], 12, (1.6, -1.2), 1, [.6, .8, 1, .9, .5, .5]); lump(k, 'straw', (3.6, -1.4, .45), 1.3, 1.1, 9, 5, .05); B(k, 0, 0, 3.4, 11, 6.4, 7.4); k.col += [['b', 0, 0, .1, 11.8, 7.2, .8, 0]]; return k
def steps5():
    """five flat stepping stones, ten studs long, for a garden path"""
    k = N('steps5'); rr = random.Random(4)
    for i in range(5):
        c = (rr.uniform(-.7, .7), -4 + 2.05 * i); n = 8; rs = [(1.0 + .22 * math.sin(a * 2.3 + i) + rr.uniform(-.08, .08)) for a in range(n)]; P = lambda j, s_, z: V((c[0] + 1.12 * s_ * rs[j % n] * math.cos(2 * math.pi * j / n), c[1] + .82 * s_ * rs[j % n] * math.sin(2 * math.pi * j / n), z)); top = [P(j, .92, .16) for j in range(n)]
        k.poly('stone', top, [(v.x / 14, v.y / 14) for v in top], [.92 + .02 * i] * n)
        for j in range(n): q = [P(j, 1, -.5), P(j + 1, 1, -.5), P(j + 1, .92, .16), P(j, .92, .16)]; k.poly('stone', q, [((v.x + v.y) / 14, v.z / 14) for v in q], [.5, .5, .85, .85])
    k.ground = .2; return k
def stonelamp():
    """garden lantern of stone with a paper window, five studs high"""
    k = N('stonelamp'); k.ring('stone', [(1.3, -.5), (1.25, .35), (.75, .6), (.46, 1.0), (.42, 2.5), (.8, 2.8), (1.05, 3.05), (1.0, 3.2), (.72, 3.2)], 12, (0, 0), 2, [.6, .9, .8, .9, 1, 1, 1, 1, .9]); k.ring('paper', [(.56, 3.2), (.56, 4.2)], 12, (0, 0), 1); [k.box('stone', (.66 * math.cos(a), .66 * math.sin(a), 3.7), (.26, .26, 1.05), (0, 0, math.degrees(a)), .03) for a in (math.pi / 4 + i * math.pi / 2 for i in range(4))]; k.ring('stone', [(.6, 4.15), (1.5, 4.1), (1.45, 4.3), (.7, 4.85), (.26, 5.0), (.36, 5.25), (.2, 5.5), (0, 5.7)], 12, (0, 0), 2, [.5, .7, 1, 1, .9, 1, 1, 1]); k.at['light'] = [[0, 0, 3.7]]; k.col += [['c', 0, 0, .9, -.4, 5.2]]; return k
T_ = {n: NA.guarded'''), ("target=target, dummies=dummies)", "target=target, dummies=dummies, gplot_a=gplot_a, gplot_b=gplot_b, washline=washline, toolshed=toolshed, steps5=steps5, stonelamp=stonelamp)")])
