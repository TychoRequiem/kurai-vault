def sub(f, prs):
    s = open(f, encoding='utf8').read()
    for a, b in prs: assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8', newline='\n').write(s)
sub('q.py', [("[[.40, .52, .74]]", "[[.52, .62, .78]]")])
sub('sky.py', [("y = np.where(e > -130, np.minimum(y, -14 - 10 * P.sm((e + 130) / 90)), y)", "kn = P.sm((e + 210) / 90) * (1 - f); y = y - kn * (.34 * (46 * big + 15 * sm_)) + 3 * kn"),
 ("np.clip(-.06 + .74 * big + .40 * sm_ + .06 * f, 0, 1)", "np.clip((.66 * big + .34 * sm_ - .34) / .50, 0, 1) ** 1.2"),
 ("> -.42]", "> -.80]"), ("0, .72) * 255", "0, .85) * 255"),
 ("round(R.uniform(.8, 1.4), 2)])", "round(R.uniform(1.0, 1.7), 2)])"),
 ("- R.uniform(4, 22), 1)", "- R.uniform(30, 60), 1)"),
 ("    json.dump(o, open(P.D + '/exp/sky_place.json'", "    for a, e, s in ((150, -190, .7), (156, -90, .42), (161, -170, .8), (166, -110, .5), (172, -210, .9), (178, -80, .4), (181, -160, .7), (186, -260, 1.0), (190, -100, .5), (196, -190, .8), (201, -90, .45), (207, -150, .7), (212, -230, .9), (218, -110, .55)): x, z = pol(a, e); o.append(['puff_' + 'abcd'[int(a) % 4], round(x, 1), round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - 10 * s, 1), round(z, 1), round(a * 7.0 % 360, 1), s])\n    json.dump(o, open(P.D + '/exp/sky_place.json'")])
sub('round2.py', [(s_ := "k.ring('timber', [(0, zz + .02), (.42 * s, zz + .02), (.42 * s, zz - .2), (0, zz - .2)][::-1], 8, (x, y), 1); k.ring('paper', [(0, zz - 2.3 * s), (.42 * s, zz - 2.2 * s), (.92 * s, zz - 1.65 * s), (1.0 * s, zz - 1.2 * s), (.92 * s, zz - .72 * s), (.40 * s, zz - .18 * s)], 10, (x, y), 1); k.ring('timber', [(0, zz - 2.42 * s), (.42 * s, zz - 2.42 * s), (.42 * s, zz - 2.2 * s), (0, zz - 2.2 * s)], 8, (x, y), 1)",
 "k.ring('timber', [(0, zz + .02), (.42 * s, zz + .02), (.42 * s, zz - .2), (0, zz - .2)][::-1], 14, (x, y), 1); n = 13; pr = []\n    for i in range(n): t = math.pi * (.13 + .74 * i / (n - 1)); pr.append((math.sin(t) * s * (1.0 if i % 2 else .955), zz - 1.2 * s - math.cos(t) * 1.12 * s))\n    k.ring('paper', pr, 20, (x, y), 1, [1.0 if i % 2 else .74 for i in range(n)]); k.ring('timber', [(0, zz - 2.42 * s), (.42 * s, zz - 2.42 * s), (.42 * s, zz - 2.2 * s), (0, zz - 2.2 * s)], 14, (x, y), 1)")])
s = open('mkit.py', encoding='utf8').read(); a = s.index("    k.ring('iron', [(0, z - .95 * s), (.62"); b = s.index("    for i in range(4): a = pi / 4", a)
s = s[:a] + """    k.ring('iron', [(0, z - .95 * s), (.62 * s, z - .95 * s), (.18 * s, z - .55 * s), (0, z - .55 * s)][::1], 14, (x, y), 1); k.ring('paper', [((.44 + .07 * math.sin(pi * i / 8)) * s * (1 if i % 2 else .96), z - (2.5 - 1.57 * i / 8) * s) for i in range(9)], 16, (x, y), 1, [1.0 if i % 2 else .76 for i in range(9)])
    k.ring('iron', [(0, z - 2.72 * s), (.56 * s, z - 2.72 * s), (.56 * s, z - 2.48 * s), (0, z - 2.48 * s)], 14, (x, y), 1)
""" + s[b:]
open('mkit.py', 'w', encoding='utf8', newline='\n').write(s)
