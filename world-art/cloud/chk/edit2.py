s = open('dress.py', encoding='utf8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep("out = {k: [] for k in 'BCFTUP'}", "out = {k: [] for k in 'BCFTUPS'}; R2 = random.Random(202)")
a = s.index("for z, sd, m, s in ((384, -1"); b = s.index("for m, x, z, s in (('mount_a', -930")
s = s[:a] + """for z, sd, m in ((386, -1, 'pass_a'), (436, -1, 'pass_b'), (485, -1, 'pass_a'), (388, 1, 'pass_b'), (437, 1, 'pass_a'), (484, 1, 'pass_b')):
    t = math.atan2(Gx(z + 12) - Gx(z - 12), 24); nx, nz = math.cos(t) * sd, -math.sin(t) * sd; o = 31; add('C', m, Gx(z) + nx * o, 0, z + nz * o, 90 - math.degrees(math.atan2(nz, nx)), 1.0)
for i, a_ in enumerate((157, 164.5, 176.5, 184, 191.5, 199, 206.5)): r_ = P.rb(a_) + 17; add('C', ('brink_a', 'brink_b')[i % 2], r_ * math.cos(math.radians(a_)), 2, r_ * math.sin(math.radians(a_)), 90 - a_, 1.0)
""" + s[b:]
rep("tz, 1.4, y, rd=.1)", "tz, 1.4, y, rd=.1)")
rep("in enumerate(along(n, 58, 1.7, sd,", "in enumerate(along(n, 58, 1.7 if n in ('market', 'north', 'top', 'gate') else .3, sd,")
rep("s = [(float(Sx(z)) + 14, z) for z in range(400, 541, 20)] + [(float(Sx(540)) + 14, 556), (float(Sx(540)) - 14, 556)] + [(float(Sx(z)) - 14, z) for z in range(540, 399, -20)]", "s = [(float(Sx(z)) + 14, z) for z in range(400, 515, 19)] + [(-60 + 22.3 * math.cos(math.radians(b)), 538 + 20.3 * math.sin(math.radians(b))) for b in range(-48, 229, 23)] + [(float(Sx(z)) - 14, z) for z in range(514, 399, -19)]      # round the landing at the outer end")
rep("# ---------------------------------------------------------------- colliders and marks per kit piece", """# ---------------------------------------------------------------- outer landing and clouds
add('P', 'passgate', -60.6, 0, 514, 0); [add('P', m, -60 + r_ * math.cos(math.radians(b)), 5.2, 538 + r_ * .92 * math.sin(math.radians(b)), P.face(-60 + math.cos(math.radians(b)), 538 + math.sin(math.radians(b)), -60, 538)) for m, r_, b in (('lampc', 19.4, 22), ('lampc', 19.4, 158), ('bench_', 18, -8), ('bench_', 18, 188), ('banner', 19, 48), ('banner', 19, 132))]
[add('T', m, x, y, z, 40 * i, s_) for i, (m, x, y, z, s_) in enumerate((('pine_a', -72, 16.6, 706, .8), ('pine_c', -44, 16.6, 694, .9), ('pine_b', -56, 16.4, 716, .8)))]; [add('P', 'lampc', x, 16.8, 682, 180) for x in (-68, -52)]
out['S'] = [[*v, 0] for v in json.load(open(D + '/exp/sky_place.json'))] + [[f'sheet{i}{j}', 0, 0, 0, 0, 1.0, 0] for i in range(3) for j in range(2)]
# ---------------------------------------------------------------- colliders and marks per kit piece""")
open('dress.py', 'w', encoding='utf8', newline='\n').write(s)
