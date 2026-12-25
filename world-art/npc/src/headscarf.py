"""Sun scarf for the Sand: one cloth over the head, face open, rolled band, hangs down the back. Head space: middle of the head = 0, face = -z, studs.
python headscarf.py -> headscarf.glb (texture inside) + headscarf_tex.png + a small preview"""
import numpy as np, json, struct, os, io
from PIL import Image, ImageFilter, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(4)
V, U, F = [], [], []; n0 = 0
def grid(P, UV, flip=False, wrap=False):
    global n0
    r, c = P.shape[:2]; f = []
    for j in range(r - 1):
        for i in range(c - 1):
            a, b, d, e = j * c + i, j * c + i + 1, (j + 1) * c + i + 1, (j + 1) * c + i; t = [(a, d, b), (a, e, d)]
            f += [x[::-1] for x in t] if flip else t
    V.append(P.reshape(-1, 3)); U.append(UV.reshape(-1, 2)); F.append(np.array(f) + n0); n0 += r * c
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
C = 45; az = np.linspace(-180, 180, C); A = np.abs(az); s = np.radians(az)
# lowest edge round the head: forehead, down past the cheeks, over the shoulders, down the back
hem = .25 - .73 * sm(A, 40, 62) - .52 * sm(A, 122, 158) + .025 * np.sin(s * 7) * sm(A, 60, 90)
rows = 13; P = np.zeros((rows, C, 3))
for j, t in enumerate(np.linspace(0, 1, rows)):
    if t <= .42:  # the crown
        q = t / .42 * np.pi / 2 * .9; r = .705 * np.sin(q) ** .86; y = .1 + .665 * np.cos(q) ** .8 * np.ones(C); r = r * np.ones(C)
    else:
        k = (t - .42) / .58; top = .1 + .665 * np.cos(np.pi / 2 * .9) ** .8; y = top + (hem - top) * k; drop = np.clip(-y, 0, 2)
        fold = (.022 * np.sin(s * 11 + 1) + .016 * np.sin(s * 17)) * sm(np.full(C, k), .1, 1) * sm(A, 45, 80)
        r = .705 + .02 * k + .11 * drop * sm(A, 50, 120) + fold - .05 * sm(-y, .05, .45) * (1 - sm(A, 60, 100))
    back = 1 + .07 * (1 - np.cos(s)) / 2
    P[j] = np.stack([np.sin(s) * r * (1 - .02), y, -np.cos(s) * r * back + .02], -1)
u = (az + 180) / 360; v = np.linspace(.01, .8, rows); UV = np.dstack(np.meshgrid(u, v))
grid(P, UV)
ce = np.array([0, 0, .02]); I = P.copy(); d = I - ce; d[..., 1] *= .3; d /= np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; I = I - d * .035
grid(I, UV * [1, .5] + [0, .3], flip=True)
grid(np.stack([P[-1], I[-1]]), np.stack([UV[-1], UV[-1] - [0, .02]]))
# the roll that keeps it on: higher at the back
m = 7; R = np.zeros((C, m, 3)); w = np.zeros((C, m, 2))
for i in range(C):
    o = np.array([np.sin(s[i]), 0, -np.cos(s[i])]); c = o * [.70, 0, .70 * (1 + .07 * (1 - np.cos(s[i])) / 2)] + [0, .34 + .07 * (1 - np.cos(s[i])) / 2, .02]; k = .062 + .008 * np.sin(s[i] * 13)
    for g in range(m): h = 2 * np.pi * g / (m - 1); R[i, g] = c + o * np.cos(h) * k + np.array([0, 1, 0]) * np.sin(h) * k * 1.15; w[i, g] = (u[i], .84 + .14 * g / (m - 1))
grid(R, w)
v_, uv, f = np.vstack(V), np.vstack(U), np.vstack(F)
nr = np.zeros_like(v_); fn = np.cross(v_[f[:, 1]] - v_[f[:, 0]], v_[f[:, 2]] - v_[f[:, 0]])
if (fn[:200] * (v_[f[:200, 0]] - ce)).sum() < 0: f = f[:, ::-1]; fn = -fn
key = {}; vk = np.array([key.setdefault((*np.round(p, 3), i >= C * rows, i >= 2 * C * rows), len(key)) for i, p in enumerate(v_)]); acc_ = np.zeros((len(key), 3))
for q in range(3): np.add.at(acc_, vk[f[:, q]], fn)
nr = acc_[vk]; nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9
# texture: pale cloth, soft folds that deepen to the hem, a woven stripe at the edge
S = 256; yy, xx = np.mgrid[0:S, 0:S] / S; a = (xx * 2 - 1) * np.pi; k = np.clip((yy - .3) / .5, 0, 1)
t = .86 + (.055 * np.sin(a * 11 + 1) + .04 * np.sin(a * 17) + .03 * np.sin(a * 31 + 2)) * k - .10 * np.exp(-((yy - .335) / .03) ** 2)
t += .02 * np.sin(yy * S * np.pi / 2) * .5 + rng.normal(0, .012, (S, S)); st = (yy > .735) & (yy < .75) | (yy > .765) & (yy < .772); t[st] *= .72
b = yy > .82; t[b] = (.80 + .1 * np.sin((xx * 40 + (yy - .84) * 14) * 2 * np.pi))[b]
im = Image.fromarray((np.clip(t, 0, 1)[..., None] * np.array([1, .985, .955]) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(.5)); im.save(os.path.join(D, 'headscarf_tex.png'))
buf = io.BytesIO(); im.save(buf, 'PNG'); png = buf.getvalue(); blob = b''; views, acc = [], []
def put(x, tg, ty, ct):
    global blob
    blob += b'\0' * (-len(blob) % 4); y = x.tobytes(); views.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(y), target=tg)); blob += y
    q = dict(bufferView=len(views) - 1, componentType=ct, count=x.size if ty == 'SCALAR' else len(x), type=ty)
    if ty == 'VEC3': q['min'], q['max'] = x.min(0).tolist(), x.max(0).tolist()
    acc.append(q); return len(acc) - 1
at = dict(POSITION=put(v_.astype('<f4'), 34962, 'VEC3', 5126), NORMAL=put(nr.astype('<f4'), 34962, 'VEC3', 5126), TEXCOORD_0=put(uv.astype('<f4'), 34962, 'VEC2', 5126)); ix = put(f.reshape(-1).astype('<u4'), 34963, 'SCALAR', 5125)
blob += b'\0' * (-len(blob) % 4); views.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(png))); blob += png; blob += b'\0' * (-len(blob) % 4)
j = json.dumps(dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name='SunScarf', mesh=0)], meshes=[dict(name='SunScarf', primitives=[dict(attributes=at, indices=ix, material=0)])],
    images=[dict(bufferView=len(views) - 1, mimeType='image/png')], textures=[dict(source=0)], materials=[dict(name='cloth', pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=.95))],
    accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(blob))])).encode(); j += b' ' * (-len(j) % 4)
open(os.path.join(D, 'headscarf.glb'), 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(blob)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(blob), 0x004E4942) + blob)
c = (v_.min(0) + v_.max(0)) / 2; print('tris', len(f), 'centre', c.round(4), 'size', (v_.max(0) - v_.min(0)).round(4))
# preview: painter's order, front and back
W = 300; out = Image.new('RGB', (W * 3, W), (90, 100, 110)); dr = ImageDraw.Draw(out)
for n, g in enumerate((180, 135, 20)):
    g = np.radians(g); M = np.array([[np.cos(g), 0, np.sin(g)], [0, 1, 0], [-np.sin(g), 0, np.cos(g)]]); p = v_ @ M.T; q = nr @ M.T; o = np.argsort(p[f].mean(1)[:, 2])
    for t in o:
        a, b, c_ = p[f[t]]; fnz = np.cross(b - a, c_ - a)[2]
        if fnz <= 0: continue
        l = int(60 + 170 * max(0, q[f[t]].mean(0) @ np.array([.4, .6, .69]))); dr.polygon([(W * n + 150 + x[0] * 120, 130 - x[1] * 120) for x in (a, b, c_)], fill=(l, l, l - 10))
out.save(os.path.join(D, 'headscarf_view.png'))
