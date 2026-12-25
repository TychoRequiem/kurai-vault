"""Cloud village textures (tileable, 1024): dry, bright, high-mountain. Neutral ones are tinted per use.
python tex_cloud.py [names] -> tex/<name>_{color,normal,roughness}.png + tex/_sheet.jpg"""
import os, sys
import texlib as hd
from texlib import *
W = os.path.dirname(os.path.abspath(__file__)); O = W + '/tex/'; os.makedirs(O, exist_ok=True); hd.O = O

def courses(seed, ny, lo, hi, wob=0.0):
    r = np.random.default_rng(seed); th = r.uniform(.8, 1.25, ny); ed = np.concatenate([[0], np.cumsum(th) / th.sum()]); y = (Y + wob) % 1
    row = np.clip(np.searchsorted(ed, y.ravel(), side='right') - 1, 0, ny - 1).reshape(N, N); ids = np.zeros((N, N), int); dx = np.zeros((N, N), F); u = np.zeros((N, N), F); c = 0
    for j in range(ny):
        n = int(r.integers(lo, hi + 1)); w = r.uniform(.7, 1.4, n); e = np.concatenate([[0], np.cumsum(w) / w.sum()]); m = row == j; x = (X[m] + r.random()) % 1; i = np.clip(np.searchsorted(e, x, side='right') - 1, 0, n - 1); ids[m] = c + i; dx[m] = np.minimum(x - e[i], e[i + 1] - x); u[m] = (x - e[i]) / (e[i + 1] - e[i]); c += n
    dy = np.minimum(y - ed[row], ed[row + 1] - y); v = (y - ed[row]) / (ed[row + 1] - ed[row]); return ids, dx, dy.astype(F), u, v.astype(F)
def pick(ids, base, k=4):
    a = np.zeros((N, N), F)
    for i in range(k): a = np.where(ids % k == i, np.roll(base, (i * 431, i * 617), (0, 1)), a)
    return a

def lime():
    """burnished white lime plaster: trowel arcs, hair cracks, sun-warm patches, thin grey runs"""
    S = 20; b = noise(600, 2, 8, 1.4); wx, wy = noise(601, 2, 9, 1.2) * .02, noise(602, 2, 9, 1.2) * .02; tr = np.zeros((N, N), F); m0 = noise(603, 3, 8, 1)
    for i, (ax, ay) in enumerate(((1.2, 4), (4, 1.4), (1.6, 3.5))): tr += warp(noise(604 + i, 8, 110, .8, ax, ay), wx, wy) * ss(-.8, .8, np.roll(m0, i * 700, 0))
    tr /= tr.std(); gr = noise(610, 220, 900, .2); _, _, e = cells(612, 5, 5, .95, noise(613, 4, 60, 1.1) * .014, noise(614, 4, 60, 1.1) * .014); ck = (1 - ss(.0002, .0009, e)) * ss(.8, 1.6, noise(615, 2, 7, 1.2)); chip = ss(3.0, 3.1, noise(616, 14, 90, 1.0))
    h = b * .035 + tr * .0035 + gr * .0014 - ck * .025 - chip * .05; c = flat((.83, .815, .785)) * (1 + b[..., None] * .016 + tr[..., None] * .011 + gr[..., None] * .008)
    c = mix(c, (.93, .915, .885), ss(.3, 2, noise(617, 3, 40, 1)) * .45); c = mix(c, (.60, .60, .60), ss(.6, 2.4, noise(618, 3, 70, .9, 4.4, .28)) * .42); c = mix(c, (.76, .66, .54), ss(1.0, 2.4, noise(619, 2, 18, 1.1)) * .35); c = mix(c, (.50, .47, .43), np.clip(ck * .55 + chip * .8, 0, 1))
    out('lime', c * (.65 + .35 * ao(h, S))[..., None], h, .78 - tr * .02 + chip * .1, S, 1.3)

def granite():
    """mountain granite: tall broken blocks with upright joints, warm grey, rust and pale lichen, dry"""
    S = 60; w1 = noise(630, 2, 9, 1.2); w2 = noise(631, 6, 140, 1.0); h = noise(632, 2, 6, 1.3) * .5; cr = np.zeros((N, N), F); tone = np.zeros((N, N), F)
    for sd, nx, ny, am, tl in ((633, 7, 3, 1.5, .36), (634, 15, 8, .75, .34), (635, 36, 24, .26, .30)):
        i, e, lx, ly = local(sd, nx, ny, .9, w1 * .012 + w2 * .003, w1 * .010 + w2 * .003, .5); f = rnd(i, sd + 10, -.5, .5) * am + (lx * rnd(i, sd + 20, -1.3, 1.3) + ly * rnd(i, sd + 30, -.7, .7)) * S * tl; h = h + f; tone += rnd(i, sd + 40, -1, 1) * .42
        k_ = (1 - ss(0, .09 * am + .06, e * S + noise(sd + 50, 40, 400, .6) * .03)) * ss(-.8, .8, noise(sd + 60, 3, 20, 1)); cr = np.maximum(cr, k_ * min(1, am) ** .5); h = h - k_ * .35 * am
    h = blur(h, 1.2); fr = noise(640, 12, 700, .95); gr = noise(641, 250, 900, .2); h = h + fr * .06 + gr * .009
    c = flat((.60, .575, .545)) * (1 + tone[..., None] * .10 + fr[..., None] * .06 + gr[..., None] * .045); c = mix(c, (.44, .42, .41), ss(.2, 2.0, noise(642, 3, 60, .9, 4.0, .32)) * .5); c = mix(c, (.66, .50, .36), ss(.5, 2.2, noise(643, 2, 34, 1.0, 1.8, .7)) * .42); c = mix(c, (.76, .75, .70), ss(1.0, 2.4, noise(644, 5, 200, .7)) * .5)
    c = mix(c, (.45, .47, .34), ss(1.5, 2.6, noise(645, 5, 180, .7) + .4 * noise(646, 2, 8, 1)) * .5); c = mix(c, (.20, .185, .175), np.clip(cr, 0, 1) * .72)
    out('granite', c * (.42 + .58 * np.exp(-1.1 * np.clip((blur(h, 1.4 / S * N) - h) / 1.3, 0, 1.3)) * ao(h * .35, S))[..., None], h, .82 + gr * .03, S, .85)

def lacq():
    """painted timber, neutral: brush lines, flaked edges showing dark wood (tint red, blue, gold)"""
    S = 8; n = 5; r = np.random.default_rng(650); w = r.uniform(.85, 1.15, n); ed = np.concatenate([[0], np.cumsum(w) / w.sum()]); i = np.clip(np.searchsorted(ed, X.ravel(), side='right') - 1, 0, n - 1).reshape(N, N); pw = (w / w.sum()).astype(F)[i]; u = ((X - ed[i]) / pw).astype(F)
    fib = pick(i, noise(651, 60, 900, .4, 1, .03)); br = pick(i, noise(652, 14, 200, .7, 1, .06)); e = np.minimum(u, 1 - u) * pw * S + noise(653, 3, 60, 1, 1, .3) * .008; gap = 1 - ss(.012, .045, e); rn = np.clip(1 - e / .10, 0, 1) ** 2
    fl = ss(1.9, 2.05, noise(654, 6, 170, .75, 1, .35) + 1.2 * rn); gr = noise(655, 220, 900, .2); h = fib * .003 + br * .003 - gap * .10 - rn * .02 - fl * .014 + gr * .0008
    t = r.uniform(.93, 1.07, n).astype(F)[i]; c = flat((.80, .80, .80)) * t[..., None] * (1 + br[..., None] * .035 + fib[..., None] * .02); c = mix(c, (.93, .93, .93), ss(.6, 2.2, noise(656, 3, 60, .9, 1.4, .5)) * .35); c = mix(c, (.56, .54, .53), ss(.5, 2.2, noise(657, 2, 50, .95, 2, .4)) * .4); c = mix(c, (.30, .25, .22), np.clip(fl * .85 + gap * .9, 0, 1))
    out('lacq', c * (.55 + .45 * ao(h, S))[..., None], h, .46 + fl * .35 + gap * .2 + fib * .02, S, 1.5)

def glaze():
    """glazed ceramic roof and wall tiles: small upright tongues in staggered rows, neutral with depth in the glaze"""
    S = 10; nx, ny = 10, 8; w = noise(660, 3, 30, 1.2) * .0006; wx = noise(661, 3, 20, 1) * .0008; vv = (Y + w) * ny; ids = np.zeros((N, N), int); U2 = np.zeros((N, N), F); F2 = np.zeros((N, N), F); ED = np.full((N, N), 9., F); base = np.floor(vv).astype(int)
    for k_ in (1, 0, -1):
        row = base + k_; f = vv - row; ux = (X + wx) * nx + .5 * (row % 2); cx = np.floor(ux).astype(int); uu = (ux - cx - .5) * 2; end = 1.02 + .20 * np.sqrt(np.clip(1 - (uu * .99) ** 2, 0, 1)); on = (f >= 0) & (f < end); ids = np.where(on, (row % ny) * nx + cx % nx, ids); U2 = np.where(on, uu, U2); F2 = np.where(on, f, F2); ED = np.where(on, end - f, ED)
    gr = noise(662, 220, 900, .2); po = pick(ids, noise(663, 6, 60, 1)); arch = np.sqrt(np.clip(1 - (U2 * .97) ** 2, 0, 1)); h = F2 * .11 + arch * .09 + po * .004 + rnd(ids, 664, -.012, .012); side = 1 - ss(.0, .10, 1 - np.abs(U2)); h = h - side * .05
    t = rnd(ids, 665, .80, 1.12); c = flat((.72, .72, .72)) * t[..., None] * (1 + po[..., None] * .05); c = mix(c, (.95, .95, .95), np.exp(-(ED / .10) ** 2) * .45); c = mix(c, (.42, .42, .43), (1 - ss(0, .45, F2)) * .45); c = mix(c, (.18, .18, .19), side * .7); br = rnd(ids, 666) > .965; c = mix(c, (.60, .52, .44), br * .6); c = mix(c, (.60, .60, .56), ss(1.5, 2.6, noise(667, 4, 140, .8)) * .45)
    sh = np.clip((blur(h, 12) - h) / .05, 0, 1); c = c * (1 - .5 * sh)[..., None]; out('glaze', c * (.5 + .5 * ao(h, S))[..., None], h, .30 + br * .3 + side * .3 + gr * .02 + ss(1, 2.4, noise(668, 4, 100, .8)) * .25, S, 1.0)

def plate():
    """beaten sheet metal in upright strips with folded seams, neutral (tint bronze, plum, teal)"""
    S = 12; n = 6; u = (X * n) % 1; i = np.floor(X * n).astype(int) % n; o = np.array([0, .37, .71, .18, .55, .86], F)[i]; vv = (Y + o) * 3; j = np.floor(vv).astype(int) % 3; v = vv % 1; ids = i * 3 + j; ex = np.minimum(u, 1 - u) * S / n; ey = np.minimum(v, 1 - v) * S / 3
    seam = np.exp(-(ex / .085) ** 2); lap = np.exp(-(ey / .05) ** 2); ham = pick(ids, noise(670, 10, 46, .9)); fine = noise(671, 60, 500, .5); gr = noise(672, 220, 900, .2); h = seam * .16 + lap * .025 + ham * .012 * (1 - seam) + fine * .0015
    t = rnd(ids, 673, .84, 1.12); c = flat((.66, .66, .66)) * t[..., None] * (1 + ham[..., None] * .05 + fine[..., None] * .03); c = mix(c, (.90, .90, .90), seam * .35 + ss(.9, 2.4, noise(674, 4, 120, .8)) * .3); c = mix(c, (.40, .39, .38), ss(.3, 2.1, noise(675, 3, 90, .9, 4.2, .3)) * .5); c = mix(c, (.30, .28, .27), np.clip(lap * .6 + np.exp(-((ex - .17) / .06) ** 2) * .45, 0, 1))
    out('plate', c * (.55 + .45 * ao(h, S))[..., None], h, .48 + ss(.3, 2, noise(676, 3, 90, .9)) * .2 + gr * .02, S, 1.0)

def pave():
    """pale street paving: fitted polygon slabs, sand in the joints, worn centre"""
    S = 18; w = noise(680, 3, 60, 1.1) * .0022; w2 = noise(681, 3, 60, 1.1) * .0022; ids, d, e = cells(682, 7, 7, .72, w, w2); e = e * S; gr = noise(683, 220, 900, .2); rk = pick(ids, noise(684, 5, 500, 1.0)); jn = 1 - ss(.03, .12, e + noise(685, 30, 300, .7) * .016); dome = ss(0, .26, e)
    h = dome * .09 + rk * .010 * (1 - jn) + rnd(ids, 686, -.022, .022) * dome - jn * .06 + gr * .0016; t = rnd(ids, 687, .84, 1.12); wm = rnd(ids, 688, -.028, .028); c = flat((.665, .635, .585)) * t[..., None] * (1 + rk[..., None] * .045 + gr[..., None] * .03) + np.stack([wm, wm * .3, -wm], -1)
    c = mix(c, (.80, .775, .73), ss(.5, 2.2, noise(689, 6, 90, .8)) * .3); c = mix(c, (.47, .45, .43), ss(.7, 2.2, noise(690, 3, 60, .9)) * .35); c = mix(c, (.43, .37, .28), jn * .75); mo = ss(1.5, 2.4, noise(691, 4, 120, .75) + 1.1 * np.exp(-e / .1) - .4); c = mix(c, (.36, .41, .23), mo * .55)
    out('pave', c * (.55 + .45 * ao(h, S))[..., None], h, .80 + jn * .1 + gr * .02, S, 1.1)

def block():
    """squared pale blocks for footings, stairs and parapets, chisel-dressed, dry"""
    S = 14; w = noise(700, 3, 40, 1.2) * .0008; ids, dx, dy, u, v = courses(701, 6, 3, 5, w); e = np.minimum(dx, dy) * S; ex = np.sqrt(np.maximum(.18 - dx * S, 0) ** 2 + np.maximum(.18 - dy * S, 0) ** 2); rk = pick(ids, noise(702, 5, 500, .95)); tool = pick(ids, noise(703, 40, 500, .5, .35, 1)); gr = noise(704, 220, 900, .2); jn = 1 - ss(.02, .09, e + noise(705, 30, 300, .7) * .013); dome = 1 - ss(0, .18, ex)
    h = dome * .11 + rk * .014 * (1 - jn) + tool * .006 + rnd(ids, 706, -.03, .03) * dome - jn * .09; t = rnd(ids, 707, .84, 1.13); wm = rnd(ids, 708, -.022, .022); c = flat((.63, .615, .59)) * t[..., None] * (1 + rk[..., None] * .05 + tool[..., None] * .03 + gr[..., None] * .03) + np.stack([wm, wm * .2, -wm], -1)
    c = mix(c, (.44, .43, .42), ss(.4, 2.2, noise(709, 3, 60, .9, 4, .35)) * .45); c = mix(c, (.78, .77, .73), ss(1, 2.4, noise(710, 5, 120, .8)) * .4); c = mix(c, (.30, .28, .26), jn * .75); mo = ss(1.4, 2.4, noise(711, 5, 160, .7) + 1.2 * np.exp(-e / .13) - .4); c = mix(c, (.40, .44, .27), mo * .5)
    out('block', c * (.5 + .5 * ao(h, S))[..., None], h, .80 + gr * .02 + jn * .1, S, 1.15)

ALL = dict(lime=lime, granite=granite, lacq=lacq, glaze=glaze, plate=plate, pave=pave, block=block)
if __name__ == '__main__':
    for n in ([] if sys.argv[1:] == ['sheet'] else sys.argv[1:] or ALL): ALL[n]()
    L = np.array([-.5, .62, .6]); L /= np.linalg.norm(L); done = [n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh = Image.new('RGB', (420 * 4, 420 * 2)); T = dict(lacq=(.72, .16, .13), glaze=(.16, .40, .72), plate=(.52, .34, .27))
    for i, n in enumerate(done):
        rd = lambda s: np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F) / 255
        c = (rd('color') * np.array(T.get(n, (1, 1, 1)))) ** 2.2; nn = rd('normal') * 2 - 1; d = np.clip(nn @ L, 0, 1)[..., None]; im = np.clip(c * (d * np.array([1.7, 1.6, 1.5]) + np.array([.45, .52, .62])), 0, 1) ** (1 / 2.2); sh.paste(Image.fromarray((im * 255).astype('uint8')).resize((420, 420), Image.LANCZOS), (i % 4 * 420, i // 4 * 420))
    sh.save(O + '_sheet.jpg', quality=88)
