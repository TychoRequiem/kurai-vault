"""CPU previewer: ray-cast shaded R6 boxes, posed ONLY from the exported .rbxmx files."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
from functools import lru_cache
import r6
from r6 import I3, slerp, q_of, m_of

HERE = os.path.dirname(os.path.abspath(__file__)); EXPORT = os.path.join(HERE, 'export'); F = np.float32
LIGHT = np.array([.45, .85, -.42]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
CAMS = {'q': ((8.9, 5.2, -12.4), (0, 2.5, -.5)), 'side': ((16.5, 3.8, -.9), (0, 2.6, -.9)), 'front': ((0, 3.6, -15.2), (0, 2.6, 0)),
        'back': ((-8.6, 6.2, 11.6), (0, 2.55, 0)), 'top': ((.01, 17, .02), (0, 2, -.4))}
SKIN, DARK, NAVY, VEST, WRAP, METAL = [np.array(c, F) for c in ((.93, .70, .53), (.10, .11, .15), (.17, .21, .33), (.30, .42, .33), (.88, .86, .80), (.72, .77, .84))]
RED, BLUE, HAIR, STEEL, SOLE = [np.array(c, F) for c in ((.86, .22, .16), (.20, .50, .90), (.13, .10, .12), (.86, .90, .96), (.07, .07, .09))]


WEAPON = {'katana': (('grip', -.1, (.12, .14, .5)), ('guard', .42, (.26, .32, .05)), ('blade', 2.95, (.045, .15, 2.45))),
          'great': (('grip', -.2, (.13, .15, .75)), ('guard', .6, (.2, .5, .08)), ('blade', 4.1, (.07, .6, 3.5))),
          'dual': (('grip', 0, (.12, .14, .4)), ('guard', .42, (.2, .24, .05)), ('blade', 2.5, (.045, .13, 2.1))),
          'staff': (('grip', 1.7, (.11, .11, 2.5)), ('guard', 4.1, (.15, .15, .1)), ('guard', -.7, (.15, .15, .1)))}
TIP = {'katana': 5.4, 'great': 7.6, 'dual': 4.6, 'staff': 4.2}      # as in the game


def boxes(world, sword):
    b = [(p, *world[p], np.array(r6.SIZE[p]) / 2) for p in r6.PARTS]
    for arm in (() if not sword else ('Right Arm', 'Left Arm') if sword == 'dual' else ('Right Arm',)):
        R, p = world[r6.HELD[arm]]
        for kind, z, h in WEAPON['katana' if sword is True else sword]: b.append((kind, R, p + R @ np.array([0, 0, -z]), np.array(h)))
    return b


def hit(o, d, h):
    """slab test; o (3)|(M,3), d (M,3)|(3) in box space -> (tnear, tfar)"""
    lo, hi = F(-1e9), F(1e9)
    for a in range(3):
        da = d[..., a]; oa = o[..., a]; i = 1 / np.where(np.abs(da) < 1e-7, F(1e-7), da); x = (-h[a] - oa) * i; y = (h[a] - oa) * i
        lo = np.maximum(lo, np.minimum(x, y)); hi = np.minimum(hi, np.maximum(x, y))
    return lo, hi


def paint(kind, L, h, n):
    """colour from the box-local hit point; +x right, -z front"""
    x, y, z = L[:, 0], L[:, 1], L[:, 2]; front = n[:, 2] < -.5; back = n[:, 2] > .5
    c = np.empty_like(L); put = lambda m, col: c.__setitem__(m, col)
    if kind == 'Torso':
        c[:] = VEST; put((np.abs(x) < .05) & front, DARK); put(y < -.72, DARK); put((y < -.72) & front & (np.abs(x) < .22), METAL)
        put(front & (y > -.1) & (y < .32) & (np.abs(np.abs(x) - .5) < .3), VEST * F(.74)); put((y > .82), NAVY)
        r = np.hypot(x, y - .1); put(back & (r < .55) & (r > .36), WRAP)
    elif kind == 'Head':
        c[:] = SKIN; put((y > .32) | (n[:, 1] > .5), HAIR); put(~front & (y > -.25) & (z > -.32), HAIR); put((y > .12) & (y < .36), NAVY)
        put(front & (y > .14) & (y < .34) & (np.abs(x) < .34), METAL)
        put(front & (np.abs(np.abs(x) - .22) < .07) & (y < .05) & (y > -.16), DARK); put(front & (np.abs(x) < .12) & (np.abs(y + .34) < .02), DARK)
    elif 'Arm' in kind:
        c[:] = NAVY; put(y < -.05, SKIN); put((y < -.05) & (y > -.13), DARK); put((y < -.42) & (y > -.72), WRAP)
        put((y > .38) & (y < .62), RED if 'Right' in kind else BLUE)
    elif 'Leg' in kind:
        c[:] = NAVY * F(.72); put((y < -.3) & (y > -.72), WRAP); put(y < -.8, DARK); put(y < -.93, SOLE)
        put((y > .1) & (y < .2), RED * F(.8) if 'Right' in kind else BLUE * F(.8))
    else: c[:] = {'grip': DARK, 'guard': np.array([.75, .6, .25], F), 'blade': STEEL}[kind]
    if kind in r6.SIZE:                                    # thin darker edge so overlapping limbs separate
        e = np.sort(h - np.abs(L), -1)[:, 1]; c *= np.where(e < .035, F(.62), F(1))[:, None]
    return c


def shadow_map(bs, n=128, ext=8.):
    g = np.linspace(-ext, ext, n, dtype=F); P = np.stack([np.tile(g, (n, 1)), np.zeros((n, n), F), np.tile(g[:, None], (1, n))], -1).reshape(-1, 3); acc = np.zeros(n * n, F)
    for dx, dz in ((0, 0), (.09, .03), (-.08, .05), (.02, -.09)):
        l = LIGHT + (dx, 0, dz); l = (l / np.linalg.norm(l)).astype(F); m = np.zeros(n * n, bool)
        for _, R, p, h in bs:
            a, b = hit((P - p.astype(F)) @ R.astype(F), (l @ R).astype(F), h.astype(F)); m |= (b > a) & (b > 0)
        acc += m
    im = Image.fromarray((acc * 63).astype(np.uint8).reshape(n, n)).filter(ImageFilter.GaussianBlur(1.3)); return np.asarray(im, F) / 252, ext


@lru_cache(maxsize=4)
def camera(cam, W, H, ss, fov):
    """everything that does not change from frame to frame"""
    eye, at = map(np.array, CAMS[cam]); W2, H2 = W * ss, H * ss; f = at - eye; f = f / np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); k = np.tan(np.radians(fov / 2)) / (min(H2, W2 * 1.05) / 2)
    f, r, u, eye = f.astype(F), r.astype(F), u.astype(F), eye.astype(F)
    rays = lambda w, h, q: f + (((np.arange(w) + .5 - w / 2) * q).astype(F))[None, :, None] * r + (((h / 2 - np.arange(h) - .5) * q).astype(F))[:, None, None] * u
    D = rays(W2, H2, k); D1 = rays(W, H, k * ss).reshape(-1, 3); v = np.repeat(np.linspace(0, 1, H, dtype=F), W)[:, None]
    sky = np.array([.60, .68, .78], F) * (1 - v) + np.array([.84, .85, .84], F) * v
    g = np.nonzero(D1[:, 1] < -.004)[0]; t = -eye[1] / D1[g, 1]; P = eye + D1[g] * t[:, None]; dist = np.hypot(P[:, 0], P[:, 2])
    return eye, f, r, u, k, D, sky, g, P, (k * ss * t * 1.1).astype(F), np.clip((dist - 9) / 22, 0, 1).astype(F)[:, None]


def view(world, cam='q', W=640, H=720, ss=2, scroll=0., sword=False, fov=33.):
    eye, f, r, u, k, D, sky, g, P, px, fade = camera(cam, W, H, ss, fov); W2, H2 = W * ss, H * ss; bs = boxes(world, sword); sm, ext = shadow_map(bs)
    # ground at 1x (its lines are anti-aliased already), enlarged to the box resolution afterwards
    img = sky.copy(); zz = P[:, 2] - F(scroll); lum = np.where((np.floor(P[:, 0] / 2) + np.floor(zz / 2)) % 2 == 0, F(1), F(.955))
    near = lambda a, s: np.abs(a / s - np.round(a / s)) * s
    for s, w, dk in ((1, .012, .88), (4, .03, .68)): lum *= np.where((near(P[:, 0], s) < w + px / 2) | (near(zz, s) < w + px / 2), F(dk), F(1))
    n = sm.shape[0]; q = np.nonzero((np.abs(P[:, 0]) < ext * .98) & (np.abs(P[:, 2]) < ext * .98))[0]; ix = (P[q, 0] + ext) / (2 * ext) * (n - 1); iz = (P[q, 2] + ext) / (2 * ext) * (n - 1)
    a, b = ix.astype(int), iz.astype(int); fa, fb = ix - a, iz - b
    lum[q] *= 1 - .55 * ((sm[b, a] * (1 - fa) + sm[b, a + 1] * fa) * (1 - fb) + (sm[b + 1, a] * (1 - fa) + sm[b + 1, a + 1] * fa) * fb)
    img[g] = np.array([.66, .68, .66], F) * lum[:, None] * (1 - fade) + img[g] * fade
    img = img.reshape(H, W, 3).repeat(ss, 0).repeat(ss, 1); depth = np.full((H2, W2), 1e9, F); who = np.full((H2, W2), -1, np.int8)
    # boxes, each only inside its screen rectangle
    for i, (kind, R, p, h) in enumerate(bs):
        c = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]) * h @ R.T + p - eye
        w = c @ f; X = c @ r / w / k + W2 / 2; Yp = H2 / 2 - c @ u / w / k
        x0, x1, y0, y1 = max(0, int(X.min()) - 1), min(W2, int(X.max()) + 2), max(0, int(Yp.min()) - 1), min(H2, int(Yp.max()) + 2)
        if x0 >= x1 or y0 >= y1: continue
        d = D[y0:y1, x0:x1].reshape(-1, 3) @ R.astype(F); a, b = hit(((eye - p) @ R).astype(F), d, h.astype(F))
        z = depth[y0:y1, x0:x1].reshape(-1); m = (b > a) & (a > 0) & (a < z); z = z.copy(); z[m] = a[m]
        depth[y0:y1, x0:x1] = z.reshape(y1 - y0, -1); wv = who[y0:y1, x0:x1].reshape(-1).copy(); wv[m] = i; who[y0:y1, x0:x1] = wv.reshape(y1 - y0, -1)
    for i, (kind, R, p, h) in enumerate(bs):
        yy, xx = np.nonzero(who == i)
        if not len(yy): continue
        P = eye + D[yy, xx] * depth[yy, xx][:, None]; Rf = R.astype(F); L = (P - p.astype(F)) @ Rf; q = np.abs(L) / h.astype(F); ax = q.argmax(-1)
        nl = np.zeros_like(L); idx = np.arange(len(L)); nl[idx, ax] = np.sign(L[idx, ax]); N = nl @ Rf.T; c = paint(kind, L, h.astype(F), nl)
        dif = np.clip(N @ LIGHT.astype(F), 0, 1); Q = P + N * F(.02); lit = np.ones(len(P), bool)
        for j, (_, R2, p2, h2) in enumerate(bs):
            if j == i: continue
            a, b = hit((Q - p2.astype(F)) @ R2.astype(F), (LIGHT @ R2).astype(F), h2.astype(F)); lit &= ~((b > a) & (b > .02) & (a > -.02))
        V = -D[yy, xx]; V = V / np.linalg.norm(V, axis=1, keepdims=True); ao = .72 + .28 * np.clip(P[:, 1] / 2.5, 0, 1)
        s = (.42 + .15 * N[:, 1]) * ao + .56 * dif * lit + .16 * np.clip(1 - np.abs((N * V).sum(1)), 0, 1) ** 2
        c = c * s[:, None] * np.array([1.02, 1., .97], F)
        if kind == 'blade': c = c + .35 * np.clip((N * V).sum(1), 0, 1)[:, None] ** 6
        img[yy, xx] = c
    im = np.clip(img, 0, 1) ** F(.92)
    if ss > 1: im = im.reshape(H, ss, W, ss, 3).mean((1, 3))
    return (im * 255).astype(np.uint8)


_clips = {}
def clip(name):
    if name not in _clips: _clips[name] = r6.Clip(os.path.join(EXPORT, name + '.rbxmx'))
    return _clips[name]


def blend(a, b, u):
    out = dict(a)
    for j in b: out[j] = r6.lerp(a.get(j, (I3, np.zeros(3))), b[j], u)
    return out


def play(seq, t):
    """seq = [(start, clip name, clip start time, fade)], later clips play on top with a cross-fade like AnimationTrack:Play(fade)"""
    pose = {}
    for st, name, off, fade in seq:
        if t < st - 1e-9: break
        c = clip(name); lt = t - st + off
        if not c.loop and lt > c.length: continue
        w = min(1, (t - st) / fade) if fade else 1
        if not c.loop and fade and c.length - lt < .1: w = min(w, (c.length - lt) / .1)
        pose = blend(pose, c.pose(lt), w)
    return pose


def font(s): return ImageFont.truetype(r'C:\Windows\Fonts\seguisb.ttf', s)


def frame(job):
    """job: dict(seq, t, label, cams, W, H, ss, scroll, sword)"""
    world = r6.fk(play(job['seq'], job['t'])); n = len(job['cams'])
    ims = [view(world, c, job['W'] // n, job['H'], job.get('ss', 2), job.get('scroll', 0), job.get('sword', False), job.get('fov', 33)) for c in job['cams']]
    im = Image.fromarray(np.concatenate(ims, 1)); d = ImageDraw.Draw(im)
    if job.get('label'):
        s = job.get('fs', 26); d.text((job['W'] / 2, job['H'] - s * 1.1), job['label'], font=font(s), fill=(25, 28, 36), anchor='mm')
    return np.asarray(im)


def pool(): return Pool(6, maxtasksperchild=200)


def video(jobs, path, pl, fps=30):
    W, H = jobs[0]['W'], jobs[0]['H']; tmp = path + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for im in pl.imap(frame, jobs, chunksize=2): p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)


def sheet(cells, path, pl, cols=8, tile=(300, 320), cams=('q',), ss=2, pick=None):
    """cells = [(seq, t, label, sword, scroll)] -> one contact sheet"""
    jobs = [dict(seq=s, t=t, label=l, sword=sw, scroll=sc, cams=cams, W=tile[0], H=tile[1], ss=ss, fs=15) for s, t, l, sw, sc in cells]
    ims = pl.map(frame, jobs); rows = -(-len(ims) // cols); out = Image.new('RGB', (cols * tile[0], rows * tile[1]), 'white')
    for i, im in enumerate(ims): out.paste(Image.fromarray(im), (i % cols * tile[0], i // cols * tile[1]))
    out.save(path)
