"""Before and after on one sheet: python picture_compare.py before.json after.json picture.jpg   (both from garments.js, 'Sand 7' in both, 'Sand 49' in the second)"""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', s)
SPRINT = [('our sprint', 1.40 + .05 * i, -65, 30) for i in range(4)]
ROWS = [('Sprint, before', A, 'Sand 7', SPRINT), ('Sprint, after', B, 'Sand 7', SPRINT)]
JUMP = [('our jump', t, -65, 5) for t in (2.05, 2.1, 2.15, 2.25)]; SWEEP = [('our sweep', t, 160, 25) for t in (.55, .8, .9, 1.0)]
ROWS += [('Jump, before', A, 'Sand 7', JUMP), ('Jump, after', B, 'Sand 7', JUMP), ('Sweep, before', A, 'Sand 7', SWEEP), ('Sweep, after', B, 'Sand 7', SWEEP)]
ROWS += [('Sand 49', B, 'Sand 49', [('our walk', 1.2, -65, 6), ('our sprint', 1.17, -65, 30), ('our sprint', 1.27, -65, 30), ('slide', 1.0, -65, -42)])]
W, H, S, LEFT = 250, 250, 56, 120
im = Image.new('RGB', (LEFT + W * 4, H * len(ROWS)), '#f4f2ee'); g = ImageDraw.Draw(im)
Lt = np.array((.35, .6, -.7)); Lt /= np.linalg.norm(Lt); COL = [(196, 178, 146), (150, 122, 92)]
def cube(cf, half):
    p, x, y, z = (np.array(v) for v in cf); f = []
    for a, b, c, h, i, j in ((x, y, z, half[0], half[1], half[2]), (y, z, x, half[1], half[2], half[0]), (z, x, y, half[2], half[0], half[1])):
        for s in (1, -1): q = p + a * s * h; f.append((np.array([q + b * i + c * j, q - b * i + c * j, q - b * i - c * j, q + b * i - c * j]), a * s))
    return f
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
for r, (title, D, name, cells) in enumerate(ROWS):
    y0 = H * r; g.line((0, y0, im.width, y0), fill='#d8d4cc'); g.text((8, y0 + 12), title, font=F(16), fill='#24262b')
    for c, (m, t, yaw, lean) in enumerate(cells):
        a = np.radians(yaw); R = np.array(((np.cos(a), 0, np.sin(a)), (0, 1, 0), (-np.sin(a), 0, np.cos(a)))); T = np.radians(8); R = np.array(((1, 0, 0), (0, np.cos(T), np.sin(T)), (0, -np.sin(T), np.cos(T)))) @ R
        l = -np.radians(lean); R = R @ np.array(((1, 0, 0), (0, np.cos(l), -np.sin(l)), (0, np.sin(l), np.cos(l)))) # the lean of the body
        f = min(D['film'][f'{name} {m}'], key=lambda f: abs(f['t'] - t)); P = []
        body = (((0, 0.15, 0), *I), (1.06, .85, .65)) if name == 'Sand 7' else (((0, 0, 0), *I), (1, 1, .5)) # the still dress as a box, down to the hinge
        for (cf, h), col in ((body, (176, 158, 126)), ((f['legs'][0], (.5, 1, .5)), (70, 72, 84)), ((f['legs'][1], (.5, 1, .5)), (110, 60, 60))):
            for q, n in cube(cf, h): P.append((q, n, col, 0))
        for k, pts in enumerate(f['pts']):
            V = np.array(pts)
            for i, j, e in np.array(D['tris'][name][k]).reshape(-1, 3): q = V[[i, j, e]]; n = np.cross(q[1] - q[0], q[2] - q[0]); n = n / (np.linalg.norm(n) + 1e-9); P.append((q, n, COL[k % 2], 1))
        big = []
        for q, n, col, cloth in P:
            v = q @ R.T; nv = R @ n
            if nv[2] > 0:
                if not cloth: continue
                nv = -nv; n = -n; col = tuple(int(k * .75) for k in col)
            col = tuple(int(k * (.5 + .5 * max(0, float(nv @ Lt)))) for k in col)
            if cloth: big.append((v[:, 2].mean(), v, col)); continue
            for i in range(16):
                for j in range(16): X = lambda u, w: (v[0] * (1 - u) + v[1] * u) * (1 - w) + (v[3] * (1 - u) + v[2] * u) * w; s = np.array([X(i / 16, j / 16), X((i + 1) / 16, j / 16), X((i + 1) / 16, (j + 1) / 16), X(i / 16, (j + 1) / 16)]); big.append((s[:, 2].mean(), s, col))
        for d, v, col in sorted(big, key=lambda k: -k[0]): g.polygon([(LEFT + W * c + W / 2 - x * S, y0 + H / 2 - 14 - (y + .9) * S) for x, y, _ in v], fill=col)
        g.text((LEFT + W * c + 6, y0 + H - 24), f'{t:.2f} s', font=F(13), fill='#777')
im.save(sys.argv[3], quality=90)
