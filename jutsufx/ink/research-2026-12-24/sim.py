# offline test: (A) whole picture baked in one 256px cell, (B) same at 512px, (C) layered fire puffs left behind in the world.
# Fire maths = the project's own Pyre.py. Writes only to the scratchpad.
import sys, numpy as np, cv2
D = r"C:\Users\matvo\Documents\Codex\2026-12-20\make-vfx-for-jutsu"
sys.path.insert(0, D + r"\.renderlibs")
import moderngl as gl
S = r"C:\Users\matvo\AppData\Local\Temp\claude\s\720463893295\scratchpad"
O = S + r"\sim"
src = open(D + r"\Pyre.py").read()
vol = src.split('vol=shader("""')[1].split('""")')[0]
ctx = gl.create_standalone_context()
rng = np.random.default_rng(42)
rng.random((440, 8))
nz = ctx.texture3d((128, 128, 128), 1, rng.integers(0, 256, (128, 128, 128), dtype='u1').tobytes())
nz.filter = (gl.LINEAR, gl.LINEAR)
swaps = [
    ("vec3 rd=normalize(cam*vec3((uv-.5)*vec2(1.77778,1.),1.48));", "vec3 rd=cam*vec3(0,0,1);"),
    ("vec3 ro=eye-ball;", "vec3 ro=eye-ball+cam*vec3((uv-.5)*W,0.);"),
    ("uniform float time;", "uniform float time;uniform float W;"),
    ("vec3 base=texture(ground,uv).rgb;", "vec3 base=vec3(0);"),
    ("uniform sampler2D ground;", ""),
    ("color=vec4(base,1)", "color=vec4(0)"),
    ("if(rd.y<0.)hi=min(hi,-eye.y/rd.y);", ""),
    ("color=vec4(sum+transmit*base,1)", "color=vec4(sum,1.-transmit)"),
    ("i<184", "i<320"),
]
for a, b in swaps:
    assert a in vol, a
    vol = vol.replace(a, b)
P = ctx.program(
    vertex_shader='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a;gl_Position=vec4(2*a-1,0,1);}',
    fragment_shader='#version 330\nout vec4 color;\n' + vol)


def put(k, v):
    if k in P:
        P[k].value = v


def ren(px, W, mid, fw, t, hit):
    fw = np.array(fw, float)
    fw /= np.linalg.norm(fw)
    rt = np.cross(fw, [0, 1, 0])
    rt /= np.linalg.norm(rt)
    up = np.cross(rt, fw)
    eye = np.array(mid, float) - fw * 20
    fb = ctx.simple_framebuffer((px * 2, px * 2), 4, dtype='f4')
    fb.use()
    fb.clear()
    P['cam'].write(np.array([rt, up, fw], 'f4').tobytes())
    put('eye', tuple(eye)); put('ball', (0., 0., 0.)); put('time', t); put('hit', hit); put('W', W)
    nz.use(2)
    put('tex', 2)
    ctx.vertex_array(P, []).render(gl.TRIANGLE_STRIP, vertices=4)
    a = np.frombuffer(fb.read(components=4, dtype='f4'), 'f4').reshape(px * 2, px * 2, 4)[::-1]
    fb.release()
    return cv2.resize(a, (px, px), interpolation=cv2.INTER_AREA)


def tone(x):
    return np.power(1 - np.exp(-1.25 * np.maximum(x, 0)), .5)


def inv(y):
    return -np.log(1 - np.clip(np.asarray(y, float), 0, .985) ** 2) / 1.25


def bg(kind, w=900, h=560):
    if kind == "day":
        sky, soil = np.array([.62, .82, .93]), np.array([.36, .23, .18])
    else:
        sky, soil = np.array([.16, .19, .27]), np.array([.21, .23, .27])
    im = np.zeros((h, w, 3))
    im[:int(h * .52)] = sky
    im[int(h * .52):] = soil
    return inv(cv2.GaussianBlur(im, (0, 0), 3))


def bloom(x):
    b = np.maximum(x - 1.0, 0)
    return x + sum(cv2.GaussianBlur(b, (0, 0), s) * k for s, k in ((6, .16), (18, .12), (45, .08)))


def light(im, cx, cy, k):
    h, w = im.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    g = np.exp(-(((x - cx) / 260) ** 2 + ((y - cy) / 70) ** 2)) * (y > h * .52)
    return im + g[..., None] * k * np.array([.55, .13, .03])


def over(im, s, cx, cy, size, rot=0, al=1., bright=1., add=0.):
    h = s.shape[0]
    M = cv2.getRotationMatrix2D((h / 2, h / 2), rot, size / h)
    M[:, 2] += np.array([cx, cy]) - h / 2
    q = cv2.warpAffine(s, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR) * al
    return q[..., :3] * bright + im * (1 - q[..., 3:] * (1 - add))


def baked(s):  # 8 bit colours, nothing brighter than white, as in v7 to v9
    a = np.clip(s[..., 3:], 1e-3, 1)
    c = np.clip(tone(s[..., :3] / a), 0, 1)
    return np.dstack([inv(np.clip(c, 0, .93)) * a, s[..., 3:]])


base = ren(1024, 11.5, (-3.2, .2, 0), (0, -.1, -1), .62, 0)
A = cv2.resize(base, (256, 256), interpolation=cv2.INTER_AREA)
B = cv2.resize(base, (512, 512), interpolation=cv2.INTER_AREA)
puffs = [ren(256, 9.4, (0, .7 + 1.6 * u, 0), (.2 * np.sin(i), -.1, -1), u, 1) for i, u in enumerate(np.linspace(.04, .72, 16))]
soot = puffs[13] * np.array([0., 0., 0., 1.])
rows = []
for kind in ("day", "dusk"):
    row = []
    for s in (baked(A), baked(B)):
        row.append(tone(over(bg(kind), s, 430, 250, 620)))
    r = np.random.default_rng(3)
    im = light(bg(kind), 560, 400, 1.2)
    N = 26
    order = sorted((((i + .5) / N, i) for i in range(N)), reverse=True)
    for age, i in order:
        if age > .35 and i % 2 == 0:
            im = over(im, soot, 600 - age * 430 + r.normal(0, 8), 250 - age * 34 + r.normal(0, 8), 150 + 60 * age, r.uniform(0, 360), .55 * (1 - age))
    for age, i in order:
        f = puffs[min(15, int(2 + age * 12))]
        im = over(im, f, 600 - age * 390 + r.normal(0, 5), 250 - age * 26 + 15 * np.sin(i * .8) * age + r.normal(0, 5), 300 - 120 * age, r.uniform(0, 360), .85 * (1 - age ** 3), 1.15, .25)
    for i in range(3):
        im = over(im, puffs[3 + i], 604 + r.normal(0, 4), 250 + r.normal(0, 4), 290, r.uniform(0, 360), .9, 1.25, .35)
    row.append(tone(bloom(im)))
    rows.append(np.hstack(row))
t = [cv2.imread(S + r"\t\f_%04d.png" % i)[..., ::-1] / 255. for i in (100, 22)]
tr = np.hstack([cv2.resize(x, (900, 506)) for x in t] + [np.zeros((506, 900, 3))])
cv2.imwrite(O + r"\cmp.jpg", (np.clip(np.vstack(rows + [tr]), 0, 1) * 255)[..., ::-1])
cv2.imwrite(O + r"\puffs.jpg", (np.clip(tone(np.hstack([p[..., :3] + (1 - p[..., 3:]) * .05 for p in puffs[::2]])), 0, 1) * 255)[..., ::-1])
print("ok", float(base[..., :3].max()), float(base[..., 3].max()))
