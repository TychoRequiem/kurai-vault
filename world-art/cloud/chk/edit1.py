import re
def sub(f, prs):
    s = open(f, encoding='utf8').read()
    for a, b in prs: assert s.count(a) == 1, (f, s.count(a), a[:60]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8', newline='\n').write(s)
# cloud colours: blue-grey hollows to white heads
sub('q.py', [("put(np.repeat(c[:, None], 4, 1).astype(np.float32) * np.array([1, 1, 1, 0], np.float32)", "put((np.concatenate([np.array([[.56, .66, .81]]) * (1 - c[:, None]) + c[:, None], c[:, None]], 1) if m == 'cloud' else np.repeat(c[:, None], 4, 1)).astype(np.float32) * np.array([1, 1, 1, 0], np.float32)"), ("navy=8, iron=8, col=8)", "navy=8, iron=8, col=8, mist=100, tile=10)")])
s = open('land.py', encoding='utf8').read()
a = s.index("    cre = np.array([r.uniform(-1, 1) for _ in range(N)]); clf"); b = s.index("    # dressed rim: overhanging"); s = s[:a] + "    low = name in ('east', 'lord', 'lordb', 'west'); base = -72 if low else base; K3.wall(k, r, [(q[0], q[1]) for q in B], [(q[2], q[3]) for q in B], y - 1.0, base, mat, *((.5, .8) if tight else (1.4, 1.2) if m['rim'] < 5 else (3.2, 2.0)))\n" + s[b:]
a = s.index("k = M('peak'); r = random.Random(8)"); b = s.index("    k.hull([(x + 29.4 *"); s = s[:a] + """k = M('peak'); r = random.Random(8); x, z = P.PEAK['c']; A = [(x + 29.8 * math.cos(-i * pi / 18), z + 29.8 * math.sin(-i * pi / 18)) for i in range(36)][::-1]; K3.wall(k, r, A, [((p[0] - x) / 29.8, (p[1] - z) / 29.8) for p in A], 124, 40, 'rock', .5, .9)
    K3.column(k, r, x, z, 58, 57, 186, y0=121, ns=8, step=9, mat='rock', waist=.05, foot=0, lean=0, setb=(.04, .10), brk=2, even=.45, crack=.07); K3.column(k, r, x + 5, z - 5, 36, 34, 238, y0=140, step=10, mat='rock', waist=.10, foot=0, lean=.02, brk=3, even=.4, taper=.5); K3.column(k, r, x - 15, z + 3, 19, 21, 205, y0=140, step=10, mat='rock', waist=.10, foot=0, lean=.03, brk=2, taper=.45)
""" + s[b:]
s = s.replace("import q as Q, plan as P, stackrock as S", "import q as Q, plan as P, stackrock as S, rocks3 as K3")
a = s.index("def clouds():"); b = s.index("KINDS = dict("); s = s[:a] + '''def passend():
    """outer end of the pass: a stone landing on its own pillar, the travel gate, and the red bridge that leaves over the clouds"""
    x, z, y = -60, 538, P.L0; k = M('passrock'); r = random.Random(71); A = [(x + 23 * math.cos(-i * pi / 14), z + 21 * math.sin(-i * pi / 14)) for i in range(28)][::-1]; n = lambda p: ((p[0] - x) / math.hypot(p[0] - x, p[1] - z), (p[1] - z) / math.hypot(p[0] - x, p[1] - z)); NN = [n(p) for p in A]; K3.wall(k, r, A, NN, y - .7, -72, 'rock', 4.0, 2.2, tile=44)
    E = [(p[0], y, p[1], *m) for p, m in zip(A, NN)]; sweep(k, 'stone', E, [(-1.4, -1.5), (.45, -1.5), (.55, -1.3), (.55, .02), (.35, .16)], True, c=[.55, .6, .85, 1, 1]); sweep(k, 'stone', E, [(.35, .16), (-3.4, .16), (-3.6, .05), (-6, .05)], True, c=[1, .95, .8, .8]); k.hull([(p[0], h, p[1]) for p in A for h in (y - 6, y + .06)])
    F = [(p[0] - m[0] * .55, y + .1, p[1] - m[1] * .55, *m) for p, m in zip(A, NN)]; g = lambda e: abs(e[0] - x) < 8.6; st = next(i for i in range(28) if g(F[i]) and not g(F[(i + 1) % 28])); run = []
    for i in range(1, 29):
        e = F[(st + i) % 28]
        if not g(e): run.append(e)
        elif run: fence(k, run); run = []
    if run: fence(k, run)
    disc('pass', x, z, 18.5, y)
    red('out', dict(P=[(x, y + .1, z + 19.5), (x, 17, z + 136)], w=10, k='red', legs=[]))
    k = M('passfar'); K3.column(k, r, x + 2, z + 163, 62, 58, 16.5, y0=-74, ns=7, step=10, mat='rockb', name='passfar', lean=0, brk=2, even=.97, foot=.25, grass=.5, waist=.08, setb=(.02, .06)); K3.column(k, r, x - 34, z + 176, 30, 28, 74, y0=-74, step=11, mat='rock', lean=.04, brk=3, waist=.16, taper=.3); K3.column(k, r, x + 38, z + 170, 24, 26, 46, y0=-74, step=11, mat='rockb', lean=.04, brk=2, grass=.6)
    # the gate: two red pillars on stone feet, twin beams, blue tiled roof, name board without letters
    k = M('passgate'); gy = y + .2; W = 9.6
    for s in (-1, 1):
        k.box('stone', (s * W, gy + .9, 0), (3.6, 2.4, 3.6), 0, .95); k.box('stone', (s * W, gy + 2.4, 0), (2.9, .7, 2.9), 0, 1.0); k.beam('red', (s * W, gy + 2.2, 0), (s * W * .97, gy + 21, 0), 1.9, 1.9, 1, (0, 0, 1)); k.box('gold', (s * W * .995, gy + 3.2, 0), (2.2, .6, 2.2)); k.box('gold', (s * W * .975, gy + 16.6, 0), (2.2, .5, 2.2)); k.hbox((s * W, gy + 9, 0), (3.0, 20, 3.0))
        for t in (-1, 1): k.beam('red', (s * W, gy + 2.7, t * 1.2), (s * W, gy + 9.5, t * .7), .8, .8, .85)
        k.beam('red', (s * (W - .6), gy + 13.2, 0), (s * (W - 3.6), gy + 16.6, 0), .8, .8, .9)
    k.beam('red', (-W - 2.6, gy + 17.4, 0), (W + 2.6, gy + 17.4, 0), 1.2, 1.5); k.beam('red', (-W - .4, gy + 13.4, 0), (W + .4, gy + 13.4, 0), .9, 1.1); k.beam('timber', (-W - 4, gy + 20.6, 0), (W + 4, gy + 20.6, 0), 1.1, 1.1); [k.box('gold', (s * (W + 2.7), gy + 17.4, 0), (.5, 1.8, 1.5)) for s in (-1, 1)]
    for i in range(9): u = -W - 3.4 + (2 * W + 6.8) * i / 8; [k.beam('timber', (u, gy + 22.2, 0), (u, gy + 19.4, t * 4.4), .45, .5, .8) for t in (-1, 1)]
    N = 12; L = W + 5.2; cu = lambda u: 1.7 * abs(u) ** 2.6; prof = [(0, 23.0), (1.5, 21.9), (3.2, 20.75), (5.2, 19.9)]
    for t in (-1, 1):
        for i in range(N):
            u0, u1 = -1 + 2 * i / N, -1 + 2 * (i + 1) / N
            for (d0, h0), (d1, h1) in zip(prof, prof[1:]):
                q = [(u0 * L, gy + h0 + cu(u0), t * d0), (u1 * L, gy + h0 + cu(u1), t * d0), (u1 * L, gy + h1 + cu(u1), t * d1), (u0 * L, gy + h1 + cu(u0), t * d1)]; v = [math.hypot(d0, 23 - h0) / 10, math.hypot(d1, 23 - h1) / 10]; uv = [(u0 * L / 10, v[0]), (u1 * L / 10, v[0]), (u1 * L / 10, v[1]), (u0 * L / 10, v[1])]; k.quad('tile', q if t < 0 else q[::-1], uv if t < 0 else uv[::-1], 1.0 if d0 else .95); q2 = [(a, b - .35, c) for a, b, c in q]; k.quad('timber', q2[::-1] if t < 0 else q2, None, .6)
            e0, e1 = (u0 * L, gy + 19.72 + cu(u0), t * 5.2), (u1 * L, gy + 19.72 + cu(u1), t * 5.2); k.beam('timber', e0, e1, .5, .6, .85)
    for i in range(N): u0, u1 = -1 + 2 * i / N, -1 + 2 * (i + 1) / N; k.beam('navy', (u0 * L, gy + 23.15 + cu(u0), 0), (u1 * L, gy + 23.15 + cu(u1), 0), .9, .8)
    for s in (-1, 1): k.box('gold', (s * L, gy + 23.5 + cu(1), 0), (.8, 1.5, 1.2)); [k.beam('timber', (s * L, gy + a[1] + cu(1) - .25, t * a[0]), (s * L, gy + b[1] + cu(1) - .25, t * b[0]), .55, .7, .9) for t in (-1, 1) for a, b in zip(prof, prof[1:])]
    k.box('blue', (0, gy + 15.4, -.75), (8.2, 3.0, .4)); [k.box('gold', (0, gy + 15.4 + o, -.8), (8.6, .3, .5)) for o in (-1.6, 1.6)]; [k.tri('plaster', [(c - w, gy + 14.5, -.98), (c, gy + 14.5 + h, -.98), (c + w, gy + 14.5, -.98)], [(0, 0), (.05, .1), (.1, 0)], 1.0) for c, w, h in ((-.7, .9, 1.9), (.75, .65, 1.3))]
''' + s[b:]
s = s.replace("peak(); gallery(); clouds(); save('land'); M.all.clear()", "peak(); gallery(); passend(); save('land'); M.all.clear()").replace("    if 'rock' in what: rocks(); save('rock')\n", "").replace("what = sys.argv[1:] or ['land', 'rock']", "what = sys.argv[1:] or ['land']      # rocks: rocks3.py, clouds: sky.py")
open('land.py', 'w', encoding='utf8', newline='\n').write(s)
# columns: tapering broken heads, picture scale kept on slim ones, slanting tops
sub('rocks3.py', [("name=None, hull=False, mid=2, even=.62):", "name=None, hull=False, mid=2, even=.62, taper=None):"),
 ("    J = max(5, round(H / step)); ang, sec, kind = [], [], []", "    taper = (.12 if grass else r.uniform(.28, .5)) if taper is None else taper; tl_, ta_ = (r.uniform(.10, .22) if grass else r.uniform(.25, .6)), r.uniform(0, 6.28)\n    J = max(5, round(H / step)); ang, sec, kind = [], [], []"),
 (" - .10 * max(0, t - .5)\n", " - .10 * max(0, t - .5) - taper * max(0, (t - .70) / .30) ** 1.6\n"),
 ("        Y[:, i] = np.minimum(y, h + .02 * H); O[:, i] = off", "        y = np.minimum(y, h + .02 * H); Y[:, i] = y + np.clip((y - (h - .3 * H)) / (.3 * H), 0, 1) * tl_ * math.cos(ang[i] - ta_) * R; O[:, i] = off"),
 ("for q, up in ((.72, .035), (.36, .05)):", "for q, up in (((.74, .06), (.38, .12)) if grass else ((.70, .10), (.34, .26))):"),
 ("V.append([c[0], c[1] + R * .06, c[2]])", "V.append([c[0], c[1] + R * (.14 if grass else .32), c[2]])"),
 ("per = round(2 * pi * R * .95 / tile) or 1; U = {};", "per = round(2 * pi * R * .95 / tile) or 1; tile = 2 * pi * R * .95 / per; U = {};"),
 ("def cliff(n, sd, W, D_, h0, h1, mat, deep=-84, st=13):", "def cliff(n, sd, W, D_, h0, h1, mat, deep=-76, st=17):"),
 ("lean=.03, grass=.55 if H_[i] < .75 else 0, brk=3))", "lean=.03, step=15, grass=.55 if H_[i] < .65 else 0, brk=3))"),
 ("column(k, r, x, z, w, w * r.uniform(.86, 1.05), h, y0=-22,", "column(k, r, x, z, w, w * r.uniform(.86, 1.05), h, y0=-42 if n != 'spire_c' else -22,"),
 ("        for i in range(4): a = 1.57 * i + r.uniform(0, 1); s = r.uniform(5, 9);", "        for i in range(4 if n == 'spire_c' else 0): a = 1.57 * i + r.uniform(0, 1); s = r.uniform(5, 9);"),
 ("    for n, sd, R_, H_, m, mat in (('mount_a'", """    for n, sd, mat in (('brink_a', 81, 'rockb'), ('brink_b', 83, 'rock')):       # low rocks along the open west side: heads just above the lawn, roots in the clouds
        k = M(n); r = random.Random(sd)
        for i in range(4): w = r.uniform(17, 23); column(k, r, -27 + 18 * i + r.uniform(-2, 2), r.uniform(-1, 4), w, w * .8, (6.5, 2.5, 8.5, 4)[(i + sd) % 4], y0=-70, yaw=r.uniform(0, 360), step=11, mat=mat, name=n, grass=.5 if i % 2 else 0, taper=.15, lean=.02, brk=2, tile=44, waist=.08)
        for i in range(2): s = r.uniform(3, 5.5); boulder(k, r, r.uniform(-26, 26), 3.5, -11, s * 1.3, s, s * .8, mat, 40, .97, hull=False)
    for n, sd, R_, H_, m, mat in (('mount_a'""")])
