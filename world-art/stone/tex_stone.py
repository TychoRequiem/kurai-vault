"""Stone village textures (tileable, 1024): dry, sun-bleached, warm. Light and neutral enough to tint per building.
python tex_stone.py [names|sheet] -> tex/<name>_{color,normal,roughness}.png + chk/_tex.jpg"""
from tex_mist import *
import texlib as hd
W = os.path.dirname(os.path.abspath(__file__)); O = W + '/tex/'; hd.O = O

def clay():
    """hand-smoothed clay: flat trowel arcs, drying cracks, sun-bleached fields, a few spots down to the straw mud"""
    S = 20; wx, wy = noise(11, 2, 9, 1.2) * .012, noise(12, 2, 9, 1.2) * .012; base = noise(13, 2, 7, 1.4); m0 = noise(14, 3, 8, 1); tro = np.zeros((N, N), F)
    for i, (ax, ay) in enumerate(((.25, 5), (.5, 3), (1.6, 3.5))): tro += warp(noise(15 + i, 8, 120, .8, ax, ay), wx, wy) * ss(-.8, .8, np.roll(m0, i * 700, 0))
    tro /= tro.std(); gr = noise(20, 220, 900, .2); pit = ss(2.0, 3.0, noise(21, 60, 260, .3)); _, _, e = cells(22, 7, 7, .95, noise(23, 4, 60, 1.1) * .012, noise(24, 4, 60, 1.1) * .012); ck = (1 - ss(.0003, .0014, e)) * ss(.6, 1.5, noise(25, 2, 7, 1.2))
    nf = noise(26, 3, 34, 1.2) + .14 * noise(27, 40, 200, .5); gone = ss(2.75, 2.85, nf); rim = ss(2.45, 2.75, nf) * (1 - gone); straw = noise(28, 50, 700, .4, .12, 1) + noise(29, 50, 700, .4, 1, .15)
    h = (base * .05 + tro * .0045 + gr * .0016 - pit * .012 - ck * .035 - rim * .015) * (1 - gone) + gone * (-.09 + straw * .005)
    c = flat((.765, .700, .620)) * (1 + base[..., None] * .022 + tro[..., None] * .016 + gr[..., None] * .012); c = mix(c, (.86, .81, .74), ss(.3, 2.0, noise(30, 2, 30, 1.0, 1, 2.2)) * .50); c = mix(c, (.60, .50, .42), ss(.3, 2.2, noise(31, 3, 60, .9, 4.0, .30)) * .42); c = mix(c, (.66, .52, .42), ss(.9, 2.2, noise(32, 2, 14, 1)) * .35)
    c = mix(c, (.46, .37, .30), np.clip(ck * .75 + pit * .35 + rim * .30, 0, 1)); lc = flat((.55, .43, .33)) * (1 + straw[..., None] * .07); g = gone[..., None]; c = c * (1 - g) + lc * g
    out('clay', c * (.58 + .42 * ao(h, S))[..., None], h, .86 + gr * .02, S, 1.35)

def bed():
    """layered canyon rock: long weathered beds of uneven thickness, split faces, only here and there an upright break, tan and mauve bands"""
    S = 60; w1 = noise(40, 2, 8, 1.2); w2 = noise(41, 5, 120, 1.05); wob = w1 * .010 + w2 * .0050; ids, dx, dy, u, v = courses(42, 8, 1, 2, wob); id2, dx2, dy2, u2, v2 = courses(43, 27, 1, 2, wob * 1.05 + noise(39, 8, 90, 1) * .0018)
    str1 = ss(-1.2, .8, noise(44, 2, 14, 1)); str2 = ss(-.2, 1.2, noise(38, 3, 20, 1)); k1 = (1 - ss(.0, .75, dy * S + w2 * .10)) * str1; k2 = (1 - ss(.0, .26, dy2 * S + w2 * .05)) * str2
    h = w1 * .3; cr = np.zeros((N, N), F); tone = np.zeros((N, N), F)
    for sd, nx, ny, am, tl in ((52, 5, 13, 1.1, .12), (53, 12, 30, .50, .14), (54, 30, 74, .18, .16)):      # split faces, flat and wide
        i, e, lx, ly = local(sd, nx, ny, .96, w1 * .014 + w2 * .010, w1 * .010 + w2 * .0045, .5); h = h + rnd(i, sd + 10, -.5, .5) * am + (lx * rnd(i, sd + 20, -.7, .7) + ly * rnd(i, sd + 30, -.8, 1.0)) * S * tl; tone += rnd(i, sd + 40, -1, 1) * .5; k_ = (1 - ss(0, .10 * am + .04, e * S + noise(sd + 50, 40, 400, .6) * .04)) * ss(.0, 1.4, noise(sd + 60, 3, 20, 1)); cr = np.maximum(cr, k_ * am ** .6); h = h - k_ * .24 * am
    row = np.where(ids >= 0, np.floor((Y + wob) % 1 * 8), 0); fr = noise(47, 8, 700, .95, .7, 1.6); lam = warp(noise(48, 14, 600, .7, .10, 4.5), 0 * X, wob); gr = noise(49, 250, 900, .2); prof = np.sqrt(np.clip(v * (1 - v) * 4, 0, 1)); prof2 = np.sqrt(np.clip(v2 * (1 - v2) * 4, 0, 1))
    h = h + prof * 1.0 + prof2 * .28 * str2 - k1 * .55 - k2 * .14 + lam * .06 + fr * .07 + gr * .008; h = blur(h, 1.3); band = np.sin(2 * np.pi * (Y + wob * 1.4) * 3 + 1.2 * np.sin(2 * np.pi * (Y + wob) * 7)) * .5 + .5
    c = flat((.610, .505, .420)) * (1 + tone[..., None] * .075 + lam[..., None] * .05 + fr[..., None] * .06 + gr[..., None] * .035); c = mix(c, (.545, .415, .375), band * .50); c = mix(c, (.75, .655, .54), ss(.55, 1.0, 1 - band) * .42); c = mix(c, (.80, .73, .63), ss(1.0, 2.4, noise(50, 5, 140, .8, .8, 1.6)) * .35)
    c = mix(c, (.38, .285, .245), ss(.5, 2.2, noise(51, 3, 60, .9, 5.0, .28)) * .40); c = mix(c, (.285, .205, .175), np.clip(k1 * .50 + k2 * .30 + cr * .55, 0, .85))
    out('bed', c * (.42 + .58 * np.exp(-1.0 * np.clip((blur(h, 1.2 / S * N) - h) / 1.1, 0, 1.3)) * ao(h * .35, S))[..., None], h, .84 + gr * .03 + k1 * .05, S, .9)
def rtile():
    """rows of thick rounded clay tiles, sun-faded, edges chipped (neutral, tinted per roof)"""
    S = 8; nx, ny = 9, 7; w = noise(60, 3, 30, 1.2) * .0010; wx = noise(61, 3, 20, 1) * .0012; vv = (Y + w) * ny; ids = np.zeros((N, N), int); U2 = np.zeros((N, N), F); F2 = np.zeros((N, N), F); ED = np.full((N, N), 9., F); base = np.floor(vv).astype(int)
    for k in (1, 0, -1):
        row = base + k; f = vv - row; ux = (X + wx) * nx + .5 * (row % 2); cx = np.floor(ux).astype(int); uu = (ux - cx - .5) * 2; end = 1.0 + .26 * np.sqrt(np.clip(1 - (uu * .97) ** 2, 0, 1)); on = (f >= 0) & (f < end); ids = np.where(on, (row % ny) * nx + cx % nx, ids); U2 = np.where(on, uu, U2); F2 = np.where(on, f, F2); ED = np.where(on, end - f, ED)
    gr = noise(62, 220, 900, .2); rk = pick(ids, noise(63, 8, 400, .9)); side = 1 - ss(.0, .10, 1 - np.abs(U2)); lip = np.exp(-(ED / .06) ** 2); chip = ss(2.6, 3.0, pick(ids, noise(64, 20, 160, .7)) + 1.6 * np.exp(-ED / .08))
    h = F2 * .13 + (1 - U2 ** 2) * .055 - side * .07 + rk * .006 + rnd(ids, 65, -.018, .018) - chip * .035 + gr * .001; sh = np.clip((blur(h, 14) - h) / .06, 0, 1)
    t = rnd(ids, 66, .76, 1.16); wm = rnd(ids, 67, -.028, .028); c = flat((.700, .675, .650)) * t[..., None] + np.stack([wm, 0 * wm, -wm], -1); c = c * (1 + rk[..., None] * .06 + gr[..., None] * .03); c = mix(c, (.88, .85, .81), ss(.5, 2.1, noise(68, 4, 140, .8)) * .38); c = mix(c, (.90, .87, .83), lip * .28); c = mix(c, (.42, .38, .36), ss(.7, 2.2, noise(69, 3, 60, .9)) * .38); c = mix(c, (.80, .72, .64), chip * .55); c = mix(c, (.20, .17, .16), side * .55); c = c * (1 - .55 * sh)[..., None]
    out('rtile', c * (.48 + .52 * ao(h, S))[..., None], h, .80 + rk * .03 + gr * .02, S, 1.1)

def pave():
    """uneven sandstone slabs, worn hollow, joints filled with blown dust"""
    S = 16; wx, wy = noise(80, 4, 60, 1.2) * .0022, noise(81, 4, 60, 1.2) * .0022; ids, e, lx, ly = local(82, 5, 6, .80, wx, wy, .5); e = e * S; rk = pick(ids, noise(83, 5, 500, 1.0)); gr = noise(84, 220, 900, .2); jn = 1 - ss(.05, .20, e + noise(85, 30, 300, .7) * .02); dome = ss(.05, .40, e); crk = np.zeros((N, N), F); _, _, e2 = cells(86, 11, 11, .95, wx * 2, wy * 2); crk = (1 - ss(.0004, .0018, e2)) * ss(.5, 1.4, noise(87, 2, 9, 1.2)) * (1 - jn)
    lev = rnd(ids, 88, -.035, .035); h = dome * .11 + rk * .012 * (1 - jn) + (lev + lx * rnd(ids, 89, -.3, .3) + ly * rnd(ids, 90, -.3, .3)) * dome - crk * .03 + gr * .0016; dust = np.clip(jn + ss(.6, 2.0, noise(91, 3, 40, 1.0)) * .55, 0, 1)
    t = rnd(ids, 92, .84, 1.12); wm = rnd(ids, 93, -.022, .022); c = flat((.640, .555, .470)) * t[..., None] * (1 + rk[..., None] * .05 + gr[..., None] * .04) + np.stack([wm, 0 * wm, -wm], -1); c = mix(c, (.76, .69, .60), ss(.7, 2.3, noise(94, 8, 120, .7)) * .30); c = mix(c, (.36, .29, .24), crk * .7); c = mix(c, (.68, .575, .455), dust * .55); c = mix(c, (.40, .32, .26), np.exp(-((e - .20) / .07) ** 2) * .50)
    out('pave', c * (.52 + .48 * ao(h, S))[..., None], h, .86 + gr * .02, S, 1.15)

def dust():
    """trodden earth with small stones, foot-worn"""
    S = 16; w = noise(100, 4, 60, 1) * .003; low = noise(101, 2, 9, 1.3); mid = noise(102, 8, 120, .9); gr = noise(103, 220, 900, .25); h = low * .05 + mid * .014 + gr * .003; c = flat((.625, .520, .405)) * (1 + low[..., None] * .045 + mid[..., None] * .045 + gr[..., None] * .05); c = mix(c, (.72, .63, .51), ss(.2, 2, low + .4 * mid) * .45); c = mix(c, (.47, .375, .29), ss(.5, 2.2, noise(104, 3, 50, .95)) * .45)
    for sd, n, am, thr in ((105, 80, .03, .80), (106, 36, .07, .86), (107, 17, .13, .90)):
        i, d, e = cells(sd, n, n, .92, w, w); on = rnd(i, sd + 30) > thr; rad = rnd(i, sd + 40, .22, .42) / n; p = np.sqrt(np.clip(1 - (d / rad) ** 2, 0, 1)) * on; m = np.clip(p * 4, 0, 1)[..., None]; pc = flat((.64, .56, .48)) * rnd(i, sd + 50, .72, 1.2)[..., None]; c = c * (1 - m) + pc * m; h = np.where(p > 0, np.maximum(h, h * .4 + p * am), h)
    out('dust', c * (.52 + .48 * ao(h, S))[..., None], h, .92 + gr * .02, S, 1.1)

def block():
    """hand-cut sandstone blocks for footings, walls and stairs"""
    S = 18; w = noise(120, 3, 40, 1.2) * .0010; ids, dx, dy, u, v = courses(121, 8, 4, 7, w); e = np.minimum(dx, dy) * S; ex = np.sqrt(np.maximum(.24 - dx * S, 0) ** 2 + np.maximum(.24 - dy * S, 0) ** 2); rk = pick(ids, noise(122, 5, 500, .95)); tool = pick(ids, noise(123, 40, 500, .5, 1, .35)); gr = noise(124, 220, 900, .2); jn = 1 - ss(.02, .12, e + noise(125, 30, 300, .7) * .018); dome = 1 - ss(0, .24, ex); chip = ss(1.6, 1.9, noise(126, 18, 160, .7) + 1.2 * (1 - ss(0, .28, e)))
    h = dome * .15 + rk * .022 * (1 - jn) + tool * .007 + rnd(ids, 127, -.05, .05) * dome - jn * .12 - chip * .05 + gr * .002; t = rnd(ids, 128, .80, 1.16); wm = rnd(ids, 129, -.025, .025); c = flat((.640, .545, .455)) * t[..., None] + np.stack([wm, 0 * wm, -wm], -1); c = c * (1 + rk[..., None] * .055 + tool[..., None] * .03 + gr[..., None] * .04); c = mix(c, (.77, .69, .59), ss(.9, 2.4, noise(130, 5, 90, .8)) * .40); c = mix(c, (.42, .325, .27), ss(.4, 2.2, noise(131, 3, 60, .9, 4.0, .35)) * .45); c = mix(c, (.33, .255, .205), np.clip(jn * .75 + chip * .15, 0, 1))
    out('block', c * (.46 + .54 * ao(h, S))[..., None], h, .86 + gr * .03, S, 1.15)

ALL = dict(clay=clay, bed=bed, rtile=rtile, pave=pave, dust=dust, block=block)
if __name__ == '__main__':
    for n in ([] if sys.argv[1:] == ['sheet'] else sys.argv[1:] or ALL): ALL[n]()
    L = np.array([-.5, .62, .6]); L /= np.linalg.norm(L); done = [n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh = Image.new('RGB', (480 * 3, 480 * ((len(done) + 2) // 3)))
    for i, n in enumerate(done):
        rd = lambda s: np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F) / 255
        c = rd('color') ** 2.2; nn = rd('normal') * 2 - 1; d = np.clip(nn @ L, 0, 1)[..., None]; im = np.clip(c * (d * np.array([1.9, 1.6, 1.3]) + np.array([.42, .44, .50])), 0, 1) ** (1 / 2.2); sh.paste(Image.fromarray((im * 255).astype('uint8')).resize((480, 480), Image.LANCZOS), (i % 3 * 480, i // 3 * 480))
    sh.save(W + '/chk/_tex.jpg', quality=86)
