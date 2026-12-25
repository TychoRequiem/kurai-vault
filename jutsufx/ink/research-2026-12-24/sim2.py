# offline test 2: one smooth round head sprite + camera-facing flame strips (Roblox Beam) that scroll, + soot strip behind + glow + few torn tongues
import re, numpy as np, cv2
S = r"C:\Users\matvo\AppData\Local\Temp\claude\s\720463893295\scratchpad"
O = S + r"\sim"
code = open(O + r"\sim.py").read().split("base = ren(1024")[0]
exec(code)
full = vol


def program(v):
    return ctx.program(
        vertex_shader='#version 330\nout vec2 uv;void main(){vec2 a=vec2(gl_VertexID%2,gl_VertexID/2);uv=a;gl_Position=vec4(2*a-1,0,1);}',
        fragment_shader='#version 330\nout vec4 color;\n' + v)


def sub(v, pairs):
    for a, b in pairs:
        assert a in v, a
        v = v.replace(a, b)
    return v


# HEAD: only the ball, no tail, no smoke, few big folds
headv = sub(full, [
    ("i<6;i++", "i<4;i++"),
    ("float tail=max(0.,-p.x);", "float tail=0.;"),
    ("float d=length(vec3(p.x>0.?p.x:p.x*.31,p.yz));", "float d=length(p);"),
    ("vec3 q=p*vec3(.89,1.51,1.51)+vec3(6.*u,-u*1.4,u*.23);", "vec3 q=p*1.05+vec3(6.*u,-u*1.4,u*.23);"),
    ("inside=1.48-body+(.72+.18*tail)*n;", "inside=1.62-length(p)+.50*n;"),
    ("float hot=max(inside,flow);", "float hot=inside;"),
    ("smoke=max(0.,min(1.2,2.1", "smoke=0.*max(0.,min(1.2,2.1"),
])
# STRIP: a column of flame that is the same along its length; streaks stretched along the flight
stripv = sub(full, [
    ("i<6;i++", "i<5;i++"),
    ("float tail=max(0.,-p.x);", "float tail=2.6;"),
    ("p.y-=tail*tail*.017;", ""),
    ("float d=length(vec3(p.x>0.?p.x:p.x*.31,p.yz));", "float d=length(p.yz);"),
    ("vec3 q=p*vec3(.89,1.51,1.51)+vec3(6.*u,-u*1.4,u*.23);", "vec3 q=p*vec3(.42,1.35,1.35)+vec3(6.*u,-u*1.4,u*.23);"),
    ("inside=1.48-body+(.72+.18*tail)*n;", "inside=-9.;"),
    ("float radius=hit==1?1.3+g*6.:6.9;", "float radius=30.;"),
    ("smoke=max(0.,min(1.2,2.1", "smoke=0.*max(0.,min(1.2,2.1"),
    ("heat*=1.-smoothstep(4.,8.,tail);", ""),
])
P = program(headv)
heads = [ren(256, 5.6, (0, 0, 0), (.25, -.12, -1), .30 + .035 * i, 0) for i in range(16)]
P = program(stripv)
W = 9.6
two = ren(1024, W, (0, 0, 0), (0, 0, -1), .4, 0)
# make it tile along its length: cross-fade the last quarter into the first
n = two.shape[1]
f = n // 4
ramp = np.linspace(0, 1, f)[None, :, None]
tile = two[:, :n - f].copy()
tile[:, :f] = two[:, :f] * ramp + two[:, n - f:] * (1 - ramp)
c = tile.shape[0] // 2
h2 = int(tile.shape[0] * 2.1 / W)
tile = cv2.resize(tile[c - h2:c + h2], (1024, 256), interpolation=cv2.INTER_AREA).astype('f4')
np.save(O + r"\tile.npy", tile)


def key(ks, x):
    ks = np.array(ks, float)
    return np.interp(x, ks[:, 0], ks[:, 1])


def beam(im, tex, x0, y0, x1, y1, w0, w1, scroll, reps, clear, bright, tint=None, add=0., curve=0., black=False):
    """Roblox Beam look: strip from 0 (head) to 1 (tail tip), width w0 to w1, texture scrolls, colour and transparency along the length"""
    h, w = im.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype('f4')
    d = np.array([x1 - x0, y1 - y0], float)
    L = np.hypot(*d)
    d /= L
    s = ((x - x0) * d[0] + (y - y0) * d[1]) / L
    v = (-(x - x0) * d[1] + (y - y0) * d[0]) - curve * np.sin(np.clip(s, 0, 1) * 4.2) * L * .08
    wd = w0 + (w1 - w0) * np.clip(s, 0, 1)
    vv = v / wd + .5
    U = np.mod((1 - s) * reps + scroll, 1.) * (tex.shape[1] - 1)
    q = cv2.remap(tex, U.astype('f4'), (vv * (tex.shape[0] - 1)).astype('f4'), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = (key(clear, np.clip(s, 0, 1)) * (s >= 0) * (s <= 1))[..., None]
    q = q * al
    rgb = q[..., :3] * bright
    if tint is not None:
        rgb = rgb * np.stack([key([(k, t[i]) for k, t in tint], np.clip(s, 0, 1)) for i in range(3)], -1)
    if black:
        rgb = rgb * 0 + q[..., 3:] * .012
    return rgb + im * (1 - q[..., 3:] * (1 - add))


yy, xx = np.mgrid[-1:1:256j, -1:1:256j]
rr = np.clip(1 - np.hypot(xx, yy), 0, 1)
soft = (rr * rr * (3 - 2 * rr)) ** 1.6
glow = np.dstack([soft, soft, soft, soft * 0]).astype('f4')
FADE = [(0, 1), (.45, 1), (.8, .55), (1, 0)]
TINT = [(0, (1.25, 1.25, 1.25)), (.4, (1, .85, .7)), (.75, (.8, .35, .22)), (1, (.5, .12, .08))]


def scene(kind, cx, cy, D, tailx, taily, T, withlight=True):
    im = bg(kind)
    if withlight:
        im = light(im, cx - 30, 430, 1.0)
    im = beam(im, tile, cx, cy, cx + tailx * 1.25, cy + taily * 1.35 - 12, D * .8, D * .95, T * 1.1 + .3, .8, [(0, 0), (.35, .15), (.7, .6), (1, 0)], 0, curve=1, black=True)
    im = over(im, glow * np.array([1., .24, .04, 1.]), cx, cy, D * 2.7, 0, .55, 1.)
    im = beam(im, tile, cx, cy, cx + tailx, cy + taily - 6, D * .95, D * .55, T * 1.6, .85, FADE, 1.0, TINT, .1, curve=1)
    im = beam(im, tile[::-1].copy(), cx, cy, cx + tailx * .72, cy + taily * .7 + 3, D * .80, D * .25, T * 2.3 + .45, .6, FADE, 1.3, TINT, .35, curve=.6)
    im = over(im, heads[int(T * 24) % 16], cx, cy, D * 5.6 / 3.1, 0, 1., 1.2, .1)
    im = over(im, glow * np.array([1., .55, .14, 1.]), cx, cy, D * .95, 0, .9, 1.)
    return tone(bloom(im))


D = 165
rows = []
for kind in ("day", "dusk"):
    rows.append(np.hstack([
        scene(kind, 640, 250, D, -430, -10, .20),
        scene(kind, 560, 250, D * 1.05, -240, 26, .37),
        scene(kind, 470, 250, D, -50, 36, .55)]))
t = [cv2.imread(S + r"\t\f_%04d.png" % i)[..., ::-1] / 255. for i in (22, 100, 135)]
rows.append(np.hstack([cv2.resize(x, (900, 506)) for x in t]))
cv2.imwrite(O + r"\cmp2.jpg", (np.clip(np.vstack(rows), 0, 1) * 255).astype('u1')[..., ::-1])
show = tone(np.vstack([tile[..., :3], np.hstack([cv2.resize(x, (128, 128))[..., :3] for x in heads[::2]])]))
cv2.imwrite(O + r"\parts2.jpg", (np.clip(show, 0, 1) * 255).astype('u1')[..., ::-1])
seq = np.vstack([np.hstack([cv2.resize(scene("dusk", 640, 250, D, -430, -10, .1 + (r * 4 + i) / 30), (450, 280)) for i in range(4)]) for r in range(2)])
cv2.imwrite(O + r"\seq2.jpg", (np.clip(seq, 0, 1) * 255).astype('u1')[..., ::-1])
print("ok", tile.shape)
