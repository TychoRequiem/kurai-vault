"""Tiny software renderer: own blocky village scene (day / night) used only as a mock backdrop."""
import numpy as np, cv2, os, sys
from brush import noise
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, SS = 1920, 1080, 1.5
T = []   # tris: (verts3x3, normal, color, emissive, texId)
def hexc(c): return np.array([int(c[i:i+2], 16) / 255 for i in (1, 3, 5)]) ** 2.2
def quad(a, b, c, d, col, em=0, tex=0):
    a, b, c, d = map(np.array, (a, b, c, d)); n = np.cross(b - a, d - a).astype(float); n /= np.linalg.norm(n) + 1e-9
    T.append((np.array([a, b, c], float), n, hexc(col), em, tex)); T.append((np.array([a, c, d], float), n, hexc(col), em, tex))
def box(x, y, z, w, h, d, col, em=0, tex=0, ry=0, tw=1, td=1, rx=0):
    """x,z centre, y bottom; tw/td taper of the top"""
    w2, d2 = w / 2, d / 2
    v = np.array([[-w2, 0, -d2], [w2, 0, -d2], [w2, 0, d2], [-w2, 0, d2], [-w2 * tw, h, -d2 * td], [w2 * tw, h, -d2 * td], [w2 * tw, h, d2 * td], [-w2 * tw, h, d2 * td]], float)
    if rx: c, s = np.cos(rx), np.sin(rx); v = v @ np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
    c, s = np.cos(ry), np.sin(ry); v = v @ np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]) + [x, y, z]
    for f in ((0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 7, 6, 5), (0, 1, 2, 3)): quad(*[v[i] for i in f], col, em, tex)
def roof(x, y, z, w, d, h, col, ry=0): box(x, y, z, w, .5, d, '#3a2a22', ry=ry); box(x, y + .5, z, w, h, d, col, tex=2, ry=ry, tw=.62, td=.18); box(x, y + .5 + h, z, w * .66, .5, .9, '#2c2320', ry=ry)
def house(x, z, w, d, h, wall, rf, ry=0, fl=2, lit=0):
    box(x, 0, z, w, h, d, wall, tex=3, ry=ry); c, s = np.cos(ry), np.sin(ry)
    q = lambda u, o: (x + c * u + s * o, z + s * u - c * o)          # u along the front, o outward (front faces -z)
    for f in range(fl):
        y = 2 + f * h / fl; n = int(w // 7)
        for i in range(n):
            u = (i + .5) / n * w - w / 2; on = lit and (i + f) % 2
            X, Z = q(u, d / 2 + .05); box(X, y + 1.6, Z, 3.6, 3.2, .3, '#4a3023', ry=ry)
            X, Z = q(u, d / 2 + .2); box(X, y + 1.9, Z, 3, 2.6, .2, '#ffcf7a' if on else '#2a3540' if lit else '#e9dcc0', em=1.0 if on else 0, ry=ry)
            for k in (-.7, .1, .8): X, Z = q(u + k, d / 2 + .35); box(X, y + 1.9, Z, .16, 2.6, .1, '#4a3023', ry=ry)
        X, Z = q(0, d / 2); box(X, max(y - .8, 0), Z, w + .4, .5, .7, '#5d3a28', ry=ry)
        if f: X, Z = q(0, d / 2 + 1.4); box(X, y - .6, Z, w, .4, 3, rf, tex=2, ry=ry, td=.4)
    roof(x, h, z, w + 3.4, d + 3.4, 4.2, rf, ry)
def tree(x, z, s, leaf):
    box(x, 0, z, 1.5 * s, 9 * s, 1.5 * s, '#4b3526', tw=.7, td=.7)
    for i, (a, b, c, e) in enumerate([(0, 7, 0, 8), (3, 9, 1, 5.5), (-3, 9.4, -1, 6), (.5, 12, .5, 6)]): box(x + a * s, b * s, z + c * s, e * s, 4.4 * s, e * s, leaf, ry=i * .6, tw=.7, td=.7)
def ninja(x, z, ry, top, pants, hair, cloth, skin='#e0b48e', sword=0, pose=0):
    """faces +z at ry=0 (we see the back)"""
    c, s = np.cos(ry), np.sin(ry)
    def b(u, y, v, w, h, d, col, rx=0, rr=0): box(x + c * u - s * v, y, z + s * u + c * v, w, h, d, col, ry=ry + rr, rx=rx)
    b(-.55, 0, .3 * pose, .96, 2, .98, pants, rx=.25 * pose); b(.55, 0, -.5 * pose, .96, 2, .98, pants, rx=-.4 * pose)
    b(-.55, 0, .3 * pose, 1.0, .35, 1.1, '#23201f'); b(.55, 0, -.5 * pose, 1.0, .35, 1.1, '#23201f'); b(-.55, .7, .2 * pose, 1.0, .5, 1.02, '#d8d0c0'); b(.55, .7, -.3 * pose, 1.0, .5, 1.02, '#d8d0c0')
    b(0, 2, 0, 2.1, 2, 1.04, top); b(0, 2, 0, 2.16, .28, 1.1, cloth); b(0, 3.2, 0, 1.7, .7, 1.14, '#1f1c1c')
    b(-1.55, 2.05, 0, .94, 1.95, .96, top, rx=.2 * pose); b(1.55, 2.05, .4 * pose, .94, 1.95, .96, top, rx=-.7 * pose)
    b(-1.55, 1.85, 0, .9, .5, .9, skin, rx=.2 * pose); b(1.55, 1.9, .5 * pose, .9, .5, .9, skin, rx=-.7 * pose)
    b(0, 4.05, 0, 1.2, 1.15, 1.15, skin); b(0, 4.55, -.06, 1.36, .85, 1.34, hair); b(-.3, 5.2, -.2, .8, .5, .8, hair, rx=.4); b(.35, 5.15, -.1, .7, .6, .7, hair, rx=-.2, rr=.5); b(0, 4.42, 0, 1.4, .30, 1.38, cloth)
    b(.35, 3.9, -.82, .26, .8, .10, cloth); b(-.05, 3.5, -.86, .26, 1.1, .10, cloth)
    if sword:
        for i in range(9): b(-1.3 + i * .32, 2.2 + i * .24, -.72, .36, .3, .2, '#2b1d1a' if i < 7 else '#b9402c')

def build(night):
    T.clear(); L = night
    quad((-160, 0, -40), (-160, 0, 220), (160, 0, 220), (160, 0, -40), '#5b5a55' if night else '#d9b17a', tex=1)
    w1, w2, w3 = ('#6f6a68', '#5e5a62', '#6a605c') if night else ('#efe3c8', '#e6d2b0', '#f2ead8'); r1, r2, r3 = ('#3b4a5c', '#5c3230', '#33443e') if night else ('#b8462e', '#3f6f8f', '#4b7a55')
    house(-29, 30, 22, 16, 17, w1, r1, ry=.30, lit=L); house(28, 34, 20, 16, 15, w2, r2, ry=-.32, lit=L)
    house(-24, 60, 20, 16, 20, w2, r3, ry=.12, fl=3, lit=L); house(27, 66, 24, 18, 18, w3, r1, ry=-.14, lit=L)
    box(0, 0, 104, 22, 14, 14, w3, tex=3); roof(0, 14, 104, 28, 20, 5, r1); box(0, 19, 104, 14, 9, 9, w3, tex=3); roof(0, 28, 104, 20, 15, 6, r1); house(-32, 98, 24, 16, 16, w1, r2, lit=L); house(34, 104, 24, 16, 18, w1, r3, lit=L)
    for x, z, s in [(-46, 78, 1.7), (47, 84, 1.8), (-15, 84, 1.0), (15, 84, 1.0), (-52, 44, 1.5), (50, 48, 1.6), (-70, 110, 2.6), (70, 120, 2.6)]: tree(x, z, s, '#24382f' if night else '#5f9a3e')
    for i, x in enumerate((-110, -60, 0, 66, 116)): box(x, 0, 205, 70, 44 + 14 * (i % 3), 20, '#2a3440' if night else '#8fb09a', tw=.4, td=.5)
    red = '#702a22' if night else '#b63a26'
    for sx in (-1, 1): box(sx * 10, 0, 50, 1.6, 15, 1.6, red)
    box(0, 14, 50, 27, 1.4, 1.8, red); box(0, 11, 50, 21, 1, 1.2, red); box(0, 15.4, 50, 30, .7, 2.4, '#2c2320')
    for x in (-6.5, -2.2, 2.2, 6.5): box(x, 8.8, 50, 1.5, 1.9, 1.5, '#ff9a3c' if night else '#e8542e', em=1.6 if night else .1)
    for x, z, a in [(-13.5, 20, .3), (-11.8, 21.5, .1), (14, 24, -.4), (15.8, 23, .2)]: box(x, 0, z, 2.2, 2.2, 2.2, '#8a5a34', ry=a, tex=3)
    box(-12.6, 2.2, 20.6, 1.8, 1.8, 1.8, '#9b683e', ry=.6, tex=3)
    ninja(0, 0, 0, '#262833', '#2d3140', '#2a1f1c', '#c8402a', sword=1); ninja(4.6, 19, np.pi + .25, '#4a5a4e', '#33383a', '#c9b48a', '#3f78a8', pose=1); ninja(-6.8, 30, np.pi - .5, '#7a5a3e', '#4a3b33', '#2b2b30', '#d8a030')

def raster(P, w, h):
    """P: projected tris (3x3: x,y,q) keeps largest q. returns q buffer, tri id"""
    zb = np.zeros((h, w), np.float32); ib = np.full((h, w), -1, np.int32)
    for i, p in enumerate(P):
        x0, y0 = np.maximum(np.floor(p[:, :2].min(0)), 0).astype(int); x1 = min(int(np.ceil(p[:, 0].max())), w - 1); y1 = min(int(np.ceil(p[:, 1].max())), h - 1)
        if x1 < x0 or y1 < y0: continue
        (ax, ay, az), (bx, by, bz), (cx, cy, cz) = p; ar = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(ar) < 1e-6: continue
        X = np.arange(x0, x1 + 1)[None] + .5; Y = np.arange(y0, y1 + 1)[:, None] + .5
        u = ((bx - X) * (cy - Y) - (cx - X) * (by - Y)) / ar; v = ((cx - X) * (ay - Y) - (ax - X) * (cy - Y)) / ar; t = 1 - u - v
        q = u * az + v * bz + t * cz; m = (u >= -1e-4) & (v >= -1e-4) & (t >= -1e-4) & (q > zb[y0:y1+1, x0:x1+1])
        zb[y0:y1+1, x0:x1+1][m] = q[m]; ib[y0:y1+1, x0:x1+1][m] = i
    return zb, ib

def render(night, out):
    build(night); w, h = int(W * SS), int(H * SS); eye = np.array([0, 8.6, -14.5]); at = np.array([0, 5.2, 8.]); f = at - eye; f /= np.linalg.norm(f)
    r = np.cross([0, 1, 0], f); r /= np.linalg.norm(r); up = np.cross(f, r); M = np.array([r, up, f]); foc = h / 2 / np.tan(np.radians(62) / 2)
    def clip(v):
        n = .5
        if (v[:, 2] > n).all(): return [v]
        poly = []
        for i in range(3):
            a, b = v[i], v[(i + 1) % 3]
            if a[2] > n: poly.append(a)
            if (a[2] > n) != (b[2] > n): poly.append(a + (b - a) * (n - a[2]) / (b[2] - a[2]))
        return [np.array([poly[0], poly[i], poly[i + 1]]) for i in range(1, len(poly) - 1)]
    P, src = [], []
    for i, t in enumerate(T):
        for v in clip((t[0] - eye) @ M.T): P.append(np.c_[w / 2 + v[:, 0] / v[:, 2] * foc, h / 2 - v[:, 1] / v[:, 2] * foc, 1 / v[:, 2]]); src.append(i)
    zb, ib = raster(P, w, h); src = np.array(src + [0]); tid = src[ib]; hit = ib >= 0; z = np.where(hit, 1 / np.maximum(zb, 1e-6), 400.)
    X, Y = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5); d = (((X - w / 2) / foc)[..., None] * r - ((Y - h / 2) / foc)[..., None] * up + f); pos = eye + d * z[..., None]
    sun = np.array([-.55, .75, -.42]) if not night else np.array([.5, .8, -.3]); sun /= np.linalg.norm(sun)
    a = np.cross(sun, [0, 1, 0]); a /= np.linalg.norm(a); b = np.cross(a, sun); n2 = 2048; sc = n2 / 150; cen = np.array([0, 0, 40.])
    SP = [np.c_[(t[0] - cen) @ a * sc + n2 / 2, (t[0] - cen) @ b * sc + n2 / 2, 1000 + (t[0] - cen) @ sun] for t in T]; sz, _ = raster(SP, n2, n2)
    q = pos - cen; sh = np.zeros((h, w), np.float32)
    for ox, oy in ((0, 0), (1, .5), (-1, -.5), (.5, -1), (-.5, 1)):
        sx = np.clip((q @ a * sc + n2 / 2 + ox), 0, n2 - 1).astype(int); sy = np.clip((q @ b * sc + n2 / 2 + oy), 0, n2 - 1).astype(int); sh += (sz[sy, sx] < 1000 + q @ sun + .22) / 5
    N = np.array([t[1] for t in T])[tid]; N *= -np.sign((N * d).sum(-1))[..., None]; C = np.array([t[2] for t in T])[tid]; E = np.array([t[3] for t in T])[tid]; tx = np.where(hit, np.array([t[4] for t in T])[tid], 0)
    rg = np.random.default_rng(4); tn = noise(1024, 1024, 3, 3, rg); big = noise(1024, 1024, 26, 26, rg)
    smp = lambda tex, u, v, s: tex[(v * s).astype(int) % 1024, (u * s).astype(int) % 1024]; hor = np.where(np.abs(N[..., 0]) > np.abs(N[..., 2]), pos[..., 2], pos[..., 0])
    det = np.ones((h, w)); g = tx == 1
    gx, gz = pos[..., 0][g] / 1.9, pos[..., 2][g] / 1.9; f1 = np.full(gx.shape, 9.); f2 = f1.copy(); idn = np.zeros(gx.shape)   # cobbles
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cx, cz = np.floor(gx) + i, np.floor(gz) + j; h1 = np.sin(cx * 127.1 + cz * 311.7) * 43758.5; h2 = np.sin(cx * 269.5 + cz * 183.3) * 43758.5; h1 -= np.floor(h1); h2 -= np.floor(h2)
            dd = np.hypot(cx + .15 + h1 * .7 - gx, cz + .15 + h2 * .7 - gz); nw = dd < f1; f2 = np.where(nw, f1, np.minimum(f2, dd)); idn = np.where(nw, h1, idn); f1 = np.where(nw, dd, f1)
    fade = np.clip(1 - z[g] / 90, 0, 1); det[g] = 1 + fade * ((idn - .5) * .22 - .34 * np.clip(1 - (f2 - f1) / .09, 0, 1))
    k = tx == 2; det[k] *= (.80 + .28 * (np.abs(((hor[k] * 1.1) % 1) - .5) * 2)); k = tx == 3; det[k] *= 1 - .12 * ((pos[..., 1][k] % 1) < .08)
    det *= .9 + .2 * smp(tn, hor + 999, pos[..., 1] + pos[..., 2] + 999, 14); det *= .84 + .32 * smp(big, pos[..., 0] + 999, pos[..., 2] + pos[..., 1] + 999, 9)
    ndl = np.clip(N @ sun, 0, 1); S, Am = (np.array([1.9, 1.62, 1.22]), np.array([.36, .43, .56])) if not night else (np.array([.16, .21, .36]), np.array([.045, .060, .105]))
    col = C * det[..., None] * (ndl[..., None] * sh[..., None] * S + Am * (.75 + .35 * N[..., 1:2]))
    if night:
        for lx, ly, lz, p in [(-6.5, 9, 49, 40), (6.5, 9, 49, 40), (-13, 7, 20, 22), (15, 7, 24, 18), (0, 9, 47, 24), (0, 9, -6, 9)]:
            v = np.array([lx, ly, lz]) - pos; dd = (v ** 2).sum(-1); col += C * det[..., None] * (np.clip((N * v).sum(-1) / np.sqrt(dd), 0, 1) * p / (dd + 14))[..., None] * np.array([1.2, .62, .24])
    col += C * E[..., None] * np.array([1.5, 1.05, .6])
    fog = (np.array([.62, .77, .90]), 1 / 330.) if not night else (np.array([.030, .044, .085]), 1 / 130.); fa = (1 - np.exp(-(z * fog[1]) ** 1.3))[..., None]; col = col * (1 - fa) + fog[0] * fa
    t = np.clip(Y / h / .55, 0, 1)[..., None]; sky = np.array([.13, .38, .78]) * (1 - t) + np.array([.78, .88, .95]) * t if not night else np.array([.007, .010, .026]) * (1 - t) + np.array([.045, .055, .11]) * t
    cl = np.clip((cv2.resize(noise(270, 480, 9, 34, rg), (w, h), interpolation=cv2.INTER_CUBIC) - .55) * 4, 0, 1)[..., None]; sky = sky * (1 - cl * .8) + (np.array([1., 1, 1]) if not night else np.array([.05, .06, .10])) * cl * .8
    col = np.where(hit[..., None], col, sky)
    col += cv2.GaussianBlur(np.clip(col - .8, 0, 3), (0, 0), 14 * SS) * .55
    col = np.clip(col * 1.7, 0, 9); col = np.clip(col * (2.51 * col + .03) / (col * (2.43 * col + .59) + .14), 0, 1) ** (1 / 2.2) if night else np.clip(col / 1.7, 0, 1) ** (1 / 2.2)
    o = cv2.resize((col * 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA); cv2.imwrite(out, o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])

if __name__ == '__main__':
    render(0, os.path.join(HERE, 'bg_day.jpg')); render(1, os.path.join(HERE, 'bg_night.jpg'))
