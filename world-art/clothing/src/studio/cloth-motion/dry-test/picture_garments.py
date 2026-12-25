"""Contact sheet of all garments with their real meshes, simple shading. python picture_garments.py garments.json picture.jpg [yaw]"""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = json.load(open(sys.argv[1])); YAW = np.radians(float(sys.argv[3]) if len(sys.argv) > 3 else -50)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', s)
MOVES = [('stand', 1.), ('walk', 1.98), ('sprint', 1.92), ('stop', 2.2), ('slide', 1.0), ('slideout', 1.0), ('highkick', .75), ('sidekick', .75), ('jump', .75)]
W, H, S, TOP, LEFT = 200, 226, 50, 54, 92
sets = list(D['tris']); im = Image.new('RGB', (LEFT + W * len(MOVES), TOP + H * len(sets)), '#f4f2ee'); g = ImageDraw.Draw(im)
R = np.array(((np.cos(YAW), 0, np.sin(YAW)), (0, 1, 0), (-np.sin(YAW), 0, np.cos(YAW)))); T = np.radians(8); R = np.array(((1, 0, 0), (0, np.cos(T), np.sin(T)), (0, -np.sin(T), np.cos(T)))) @ R
L = np.array((.35, .6, -.7)); L /= np.linalg.norm(L); COL = [(196, 178, 146), (150, 122, 92), (120, 150, 170)]
def cube(cf, half):
    p, x, y, z = (np.array(v) for v in cf); f = []
    for a, b, c, h, i, j in ((x, y, z, half[0], half[1], half[2]), (y, z, x, half[1], half[2], half[0]), (z, x, y, half[2], half[0], half[1])):
        for s in (1, -1): q = p + a * s * h; f.append((np.array([q + b * i + c * j, q - b * i + c * j, q - b * i - c * j, q + b * i - c * j]), a * s))
    return f
for c, (m, _) in enumerate(MOVES): g.text((LEFT + W * c + 60, 28), m, font=F(16), fill='#24262b')
g.text((8, 4), 'All garments with bones, moved by the script outside Studio (own leg angles, bare R6 body without trousers). Seen from the front, the right leg kicks', font=F(16), fill='#24262b')
for r, name in enumerate(sets):
    y0 = TOP + H * r; g.line((0, y0, im.width, y0), fill='#d8d4cc'); g.text((8, y0 + 12), name, font=F(17), fill='#24262b')
    for c, (m, t) in enumerate(MOVES):
        f = min(D['film'][f'{name} {m}'], key=lambda f: abs(f['t'] - t)); P = []; I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
        for cf, h in ((((0, -.4, 0), *I), (1, .6, .5)), (f['legs'][0], (.5, 1, .5)), (f['legs'][1], (.5, 1, .5))):
            for q, n in cube(cf, h): P.append((q, n, (118, 120, 130), 0))
        for k, pts in enumerate(f['pts']):
            V = np.array(pts)
            for a, b, e in np.array(D['tris'][name][k]).reshape(-1, 3): q = V[[a, b, e]]; n = np.cross(q[1] - q[0], q[2] - q[0]); n = n / (np.linalg.norm(n) + 1e-9); P.append((q, n, COL[k % 3], 1))
        out = []
        for q, n, col, cloth in P:
            v = q @ R.T; nv = R @ n
            if nv[2] > 0: continue          # the camera looks along +Z
            out.append((v[:, 2].mean(), v, tuple(int(k * (.5 + .5 * max(0, float(n @ L)))) for k in col), cloth))
        # painter's order on small pieces: split the big faces of the body
        big = []
        for d, v, col, cloth in out:
            if cloth: big.append((d, v, col)); continue
            for i in range(10):
                for j in range(10): A = lambda u, w: (v[0] * (1 - u) + v[1] * u) * (1 - w) + (v[3] * (1 - u) + v[2] * u) * w; s = np.array([A(i / 10, j / 10), A((i + 1) / 10, j / 10), A((i + 1) / 10, (j + 1) / 10), A(i / 10, (j + 1) / 10)]); big.append((s[:, 2].mean(), s, col))
        for d, v, col in sorted(big, key=lambda k: -k[0]): g.polygon([(LEFT + W * c + W / 2 - x * S, y0 + H / 2 - 4 - (y + 1.35) * S) for x, y, _ in v], fill=col)
im.save(sys.argv[2], quality=90)
