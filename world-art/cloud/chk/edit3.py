def sub(f, prs):
    s = open(f, encoding='utf8').read()
    for a, b in prs: assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8', newline='\n').write(s)
sub('rocks3.py', [
 ("tile, ru=0.0, U=None, cos=.72, flatuv=.66):", "tile, ru=0.0, U=None, cos=.72, flatuv=.66, G=None):"),
 ("    for i, f in enumerate(F):\n        N = []", "    G = None if G is None else np.asarray(G, float)[ok]; dif = lambda a, b: abs((a - b + pi) % (2 * pi) - pi)\n    for i, f in enumerate(F):\n        N = []"),
 ("        if U is None or abs(n[i][1]) > flatuv:", "        fa = math.atan2(n[i][2], n[i][0]); side = G is not None and abs(n[i][1]) <= flatuv and (U is None or dif(fa, G[i]) > .9)\n        if side:                                      # flat picture along the face group: no stretching on the flanks of cracks\n            q_ = G[i] if dif(fa, G[i]) <= .9 else round(fa / (pi / 4)) * pi / 4; uv = [((-math.sin(q_) * q[0] + math.cos(q_) * q[2]) / tile + ru, q[1] / tile) for q in p]\n        elif U is None or abs(n[i][1]) > flatuv:"),
 ("    F += [(JJ * n + i, len(V) - 1, JJ * n + (i + 1) % n) for i in range(n)]", "    G = [(th[sec[i]] + th[sec[i] + 1]) / 2 - ya for j in range(JJ) for i in range(n) for _ in (0, 1)] + [0] * n; F += [(JJ * n + i, len(V) - 1, JJ * n + (i + 1) % n) for i in range(n)]"),
 ("finish(k, V, F, mat, C, tile, r.random(), U)\n    if hull:", "finish(k, V, F, mat, C, tile, r.random(), None, G=G)\n    if hull:"),
 ("U['per'] = per * tile; finish(k, V, F, mat, C, tile, r.random(), U)\nif __name__", "U['per'] = per * tile; finish(k, V, F, mat, C, tile, r.random(), U, G=[math.atan2(NN[i][1], NN[i][0]) for j in range(J) for i in range(N) for _ in (0, 1)])\nif __name__")])
sub('q.py', [("[[.56, .66, .81]]", "[[.40, .52, .74]]")])
sub('sky.py', [
 ("def sheet():\n", "def height(gx, gz):\n    big, sm_ = bubbles(gx, gz, 104, 66, 100, 1), bubbles(gx, gz, 58, 34, 54, 2); far = np.maximum(np.abs(gx) / BX, np.abs(gz) / BZ); rr = np.clip((np.hypot(gx / BX, gz / BZ) - .80) / .20, 0, 1); f = np.maximum(P.sm((far - .78) / .20), P.sm(rr)); return P.CLOUD - 26 + 46 * big + 15 * sm_ + f * (112 + 95 * P.nz(gx, gz, .0045) + 44 * big + 16 * sm_), big, sm_, f\ndef sheet():\n"),
 ("    big, sm_ = bubbles(gx, gz, 120, 90, 130, 1), bubbles(gx, gz, 62, 40, 62, 2); e = P.edgev(gx, gz); far = np.maximum(np.abs(gx) / BX, np.abs(gz) / BZ); rr = np.clip((np.hypot(gx / BX, gz / BZ) - .80) / .20, 0, 1); f = np.maximum(P.sm((far - .80) / .18), P.sm(rr)) \n    y = P.CLOUD - 16 + 30 * big + 11 * sm_ + f * (118 + 95 * P.nz(gx, gz, .0045) + 34 * big + 14 * sm_); near", "    e = P.edgev(gx, gz); y, big, sm_, f = height(gx, gz); y = np.where(e > -130, np.minimum(y, -14 - 10 * P.sm((e + 130) / 90)), y); near"),
 ("y = y + 9 * near * big; y = np.where(e > -20, P.CLOUD - 20, y)", "y = np.where(e > -20, P.CLOUD - 20, y)"),
 ("np.clip(.18 + .56 * big + .30 * sm_ + .12 * f, 0, 1)", "np.clip(-.06 + .74 * big + .40 * sm_ + .06 * f, 0, 1)"),
 ("for f in F if max(V[v][1] for v in f) > -.12]", "for f in F if max(V[v][1] for v in f) > -.42]"),
 ("c = np.clip(.12 + .66 * h + .30 * cr * (.4 + .6 * h), 0, 1)", "c = np.clip(.02 + .62 * h + .40 * cr * (.35 + .65 * h), 0, 1)"),
 ("round(P.CLOUD - 8, 1), round(z, 1)", "round(P.CLOUD - 4, 1), round(z, 1)"),
 ("round(R.uniform(10, 70), 1), round(z, 1)", "round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - R.uniform(4, 22), 1), round(z, 1)")])
