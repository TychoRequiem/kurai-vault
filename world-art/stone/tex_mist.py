"""Mist village textures (tileable, 1024). Everything is wet, cold and a little overgrown.
python tex_mist.py [names] -> tex/<name>_{color,normal,roughness}.png + tex/_sheet.jpg"""
import os, sys
import texlib as hd
from texlib import *
W = os.path.dirname(os.path.abspath(__file__)); O = W + '/tex/'; os.makedirs(O, exist_ok=True); hd.O = O

def courses(seed, ny, lo, hi, wob=0.0):
    """rows of blocks with uneven lengths: id, distance to the block edge along x and y (tile units), u 0..1, v 0..1"""
    r = np.random.default_rng(seed); th = r.uniform(.8, 1.25, ny); ed = np.concatenate([[0], np.cumsum(th) / th.sum()]); y = (Y + wob) % 1
    row = np.clip(np.searchsorted(ed, y.ravel(), side='right') - 1, 0, ny - 1).reshape(N, N); ids = np.zeros((N, N), int); dx = np.zeros((N, N), F); u = np.zeros((N, N), F); c = 0
    for j in range(ny):
        n = int(r.integers(lo, hi + 1)); w = r.uniform(.7, 1.4, n); e = np.concatenate([[0], np.cumsum(w) / w.sum()]); m = row == j; x = (X[m] + r.random()) % 1; i = np.clip(np.searchsorted(e, x, side='right') - 1, 0, n - 1); ids[m] = c + i; dx[m] = np.minimum(x - e[i], e[i + 1] - x); u[m] = (x - e[i]) / (e[i + 1] - e[i]); c += n
    dy = np.minimum(y - ed[row], ed[row + 1] - y); v = (y - ed[row]) / (ed[row + 1] - ed[row]); return ids, dx, dy.astype(F), u, v.astype(F)

def pick(ids, base, k=4):
    a = np.zeros((N, N), F)
    for i in range(k): a = np.where(ids % k == i, np.roll(base, (i * 431, i * 617), (0, 1)), a)
    return a

def ashlar():
    """big hand-dressed granite blocks, black with wet, moss in the joints, lime runs"""
    S = 18; w = noise(300, 3, 40, 1.2) * .0009; ids, dx, dy, u, v = courses(301, 7, 4, 6, w); e = np.minimum(dx, dy) * S; ex = np.sqrt(np.maximum(.22 - dx * S, 0) ** 2 + np.maximum(.22 - dy * S, 0) ** 2)
    rk = pick(ids, noise(302, 5, 500, .95)); tool = pick(ids, noise(303, 40, 500, .5, 1, .35)); gr = noise(304, 220, 900, .2); jn = 1 - ss(.02, .11, e + noise(305, 30, 300, .7) * .016); dome = 1 - ss(.0, .22, ex)
    chip = ss(1.6, 1.9, noise(306, 18, 160, .7) + 1.2 * (1 - ss(0, .25, e))); h = dome * .15 + rk * .020 * (1 - jn) + tool * .006 + rnd(ids, 307, -.045, .045) * dome - jn * .13 - chip * .05 + gr * .002
    t = rnd(ids, 308, .78, 1.2); wm = rnd(ids, 309, -.018, .018); c = flat((.44, .475, .50)) * t[..., None] + np.stack([-wm, wm * .2, wm], -1); c = c * (1 + rk[..., None] * .05 + tool[..., None] * .03 + gr[..., None] * .04)
    run = ss(.2, 2.2, noise(310, 3, 60, .9, 4.0, .35)); c = mix(c, (.245, .275, .295), run * .55); c = mix(c, (.66, .69, .68), ss(1.25, 2.4, noise(311, 4, 70, .8, 4.0, .30)) * .42); c = mix(c, (.16, .185, .195), np.clip(jn * .85, 0, 1))
    mo = ss(.8, 2.0, noise(312, 5, 160, .7) + 1.4 * np.exp(-e / .16) - .35 + .45 * (1 - v)); c = mix(c, (.215, .285, .185), mo * .72); h = h + mo * (.014 + gr * .007)
    out('ashlar', c * (.40 + .60 * ao(h, S))[..., None], h, .60 - .20 * run + mo * .30 + gr * .03 + jn * .1, S, 1.15)

def flag():
    """worn quay paving, slightly dished stones that hold a film of water"""
    S = 16; w = noise(320, 3, 40, 1.2) * .0012; ids, dx, dy, u, v = courses(321, 6, 3, 5, w); e = np.minimum(dx, dy) * S; ex = np.sqrt(np.maximum(.16 - dx * S, 0) ** 2 + np.maximum(.16 - dy * S, 0) ** 2)
    rk = pick(ids, noise(322, 5, 500, 1.0)); gr = noise(323, 220, 900, .2); jn = 1 - ss(.02, .10, e + noise(324, 30, 300, .7) * .014); dome = 1 - ss(0, .16, ex); dish = np.exp(-((u - .5) ** 2 + (v - .5) ** 2) * 6) * .05
    lev = rnd(ids, 325, -.03, .03); h = dome * .10 + rk * .010 * (1 - jn) + lev * dome - dish * dome - jn * .08 + gr * .0016; pool = ss(.15, 1.0, noise(326, 2, 18, 1.2) + dish * 16 - lev * 14 - .3) * (1 - jn * .5)
    t = rnd(ids, 327, .82, 1.17); c = flat((.475, .50, .51)) * t[..., None] * (1 + rk[..., None] * .05 + gr[..., None] * .04); wm = rnd(ids, 328, -.02, .02); c = c + np.stack([wm, wm * .2, -wm], -1)
    c = mix(c, (.27, .30, .315), pool * .55); c = mix(c, (.60, .61, .59), ss(.8, 2.4, noise(329, 8, 120, .7)) * .22); c = mix(c, (.19, .205, .20), jn * .82); mo = ss(.9, 2.0, noise(330, 4, 120, .75) + 1.3 * np.exp(-e / .12) - .45); c = mix(c, (.22, .275, .175), mo * .62); h = h + mo * (.010 + gr * .005)
    out('flag', c * (.48 + .52 * ao(h, S))[..., None], h, .62 - pool * .36 + mo * .25 + gr * .02 + jn * .1, S, 1.1)

def damp():
    """sea-washed lime plaster: salt bloom, long rain runs, mildew creeping up, places where the skin has let go of the lath"""
    S = 22; wx, wy = noise(340, 2, 9, 1.2) * .012, noise(341, 2, 9, 1.2) * .012; base = noise(342, 2, 8, 1.4); tro = np.zeros((N, N), F); m0 = noise(343, 3, 8, 1)
    for i, (ax, ay) in enumerate(((1, 5), (4, 1.3), (1.4, 4))): tro += warp(noise(344 + i, 9, 130, .75, ax, ay), wx, wy) * ss(-.8, .8, np.roll(m0, i * 700, 1))
    tro /= tro.std(); gr = noise(350, 220, 900, .2); pit = ss(2.0, 3.0, noise(351, 60, 260, .3)); _, _, e = cells(352, 6, 6, .95, noise(353, 4, 60, 1.1) * .012, noise(354, 4, 60, 1.1) * .012); ck = (1 - ss(.0003, .0012, e)) * ss(.9, 1.6, noise(355, 2, 7, 1.2))
    nf = noise(356, 3, 34, 1.2) + .14 * noise(357, 40, 200, .5); gone = ss(3.35, 3.42, nf); rim = ss(3.05, 3.35, nf) * (1 - gone)
    lv = (Y * 26) % 1; lath = ss(.0, .14, np.minimum(lv, 1 - lv)); lid = np.floor(Y * 26).astype(int); fib = noise(358, 40, 700, .4, .04, 1)
    skin = base * .045 + tro * .0022 + gr * .0016 - pit * .012 - ck * .03 - rim * .018; h = skin * (1 - gone) + gone * (-.12 + lath * .05 + fib * .004)
    c = flat((.68, .70, .705)) * (1 + base[..., None] * .014 + tro[..., None] * .005 + gr[..., None] * .010); run = ss(.1, 2.1, noise(359, 3, 70, .9, 4.2, .30)); c = mix(c, (.41, .46, .485), run * .52); c = mix(c, (.82, .85, .85), ss(.7, 2.3, noise(360, 2, 40, 1.0, 2.0, .6)) * .40)
    mil = ss(.7, 2.0, noise(361, 3, 180, .85) + .35 * noise(362, 1, 3, 1)); c = mix(c, (.33, .385, .36), mil * .42); c = mix(c, (.36, .345, .32), np.clip(ck * .7 + pit * .3 + rim * .35, 0, 1))
    lc = flat((.36, .345, .325)) * rnd(lid, 363, .8, 1.2)[..., None] * (1 + fib[..., None] * .08); lc = mix(lc, (.12, .125, .13), 1 - lath); g = gone[..., None]; c = c * (1 - g) + lc * g
    out('damp', c * (.55 + .45 * ao(h, S))[..., None], h, .80 - .14 * run + gr * .02, S, 1.35)

def shingle():
    """split cedar shingles gone silver, three layers deep, moss pads in the laps (neutral, tinted per roof)"""
    S = 9; ny = 8; ids, dx, dy, u, v = courses(370, ny, 9, 12, noise(371, 3, 40, 1.1) * .0008); drop = rnd(ids, 373, -.10, .10)
    g = pick(ids, noise(374, 60, 900, .4, 1, .04)); g2 = pick(ids, noise(375, 12, 200, .7, 1, .06)); gr = noise(376, 220, 900, .2); gap = 1 - ss(.012, .05, dx * S + noise(377, 6, 90, 1) * .010); lap = ss(.90 + drop * .5, .965 + drop * .35, v)
    split = ss(2.0, 2.5, pick(ids, noise(378, 10, 200, .5, 1, .03))) * ss(.35, .9, v); h = (v - .5) * .14 * (1 + rnd(ids, 379, -.3, .3)) + rnd(ids, 380, -.02, .02) + g * .004 + g2 * .008 - gap * .12 - lap * .17 - split * .06 + gr * .001
    t = rnd(ids, 381, .74, 1.2); wm = rnd(ids, 382, -.02, .02); c = flat((.62, .625, .62)) * t[..., None] + np.stack([wm, wm * .1, -wm], -1); c = c * (1 + g[..., None] * .06 + g2[..., None] * .06 + gr[..., None] * .02); c = mix(c, (.86, .87, .86), ss(.6, .9, v) * (1 - lap) * .25); c = mix(c, (.30, .305, .305), (1 - ss(0, .35, v)) * .50); c = mix(c, (.12, .125, .13), np.clip(gap * .85 + lap * .8 + split * .7, 0, 1))
    mo = ss(1.0, 2.0, noise(383, 6, 160, .65) + .9 * (1 - ss(0, .30, v)) + .5 * gap + .4 * noise(384, 1, 5, 1) - .25); c = mix(c, (.33, .43, .26), mo * .66); h = h + mo * (.026 + gr * .008)
    out('shingle', c * (.45 + .55 * ao(h, S))[..., None], h, .70 + mo * .22 + g * .02 - .08 * (1 - v), S, 1.0)

def verdi():
    """copper plates gone green, overlapped like scales, each with a rolled lower lip and dark runs below the nails"""
    S = 12; nx, ny = 6, 8; w = noise(390, 3, 30, 1.2) * .0007; wx = noise(391, 3, 20, 1) * .001; vv = (Y + w) * ny; ids = np.zeros((N, N), int); U2 = np.zeros((N, N), F); F2 = np.zeros((N, N), F); ED = np.full((N, N), 9., F); base = np.floor(vv).astype(int)
    # every row hangs over the row below it, a plate ends in a half circle; the topmost plate covering a pixel wins
    for k in (1, 0, -1):
        row = base + k; f = vv - row; ux = (X + wx) * nx + .5 * (row % 2); cx = np.floor(ux).astype(int); uu = (ux - cx - .5) * 2
        end = .90 + .42 * np.sqrt(np.clip(1 - (uu * .98) ** 2, 0, 1)); on = (f >= 0) & (f < end); ids = np.where(on, (row % ny) * nx + cx % nx, ids); U2 = np.where(on, uu, U2); F2 = np.where(on, f, F2); ED = np.where(on, end - f, ED)
    gr = noise(392, 220, 900, .2); ham = pick(ids, noise(393, 14, 60, .8)); mid = noise(394, 8, 160, .8); lip = np.exp(-(ED / .07) ** 2); nail = np.zeros((N, N), F); run = np.zeros((N, N), F)
    for s in (-.5, .5): q = np.hypot((U2 - s) * S / nx / 2, (F2 - .62) * S / ny); nail = np.maximum(nail, 1 - ss(.045, .08, q)); run = np.maximum(run, (1 - ss(.03, .13, np.abs(U2 - s))) * ss(.62, .66, F2) * np.exp(-(F2 - .62) / .35))
    h = F2 * .10 + lip * .035 + ham * .006 + rnd(ids, 395, -.012, .012) + nail * .03 + gr * .001; sh = np.clip((blur(h, 14) - h) / .05, 0, 1)
    t = rnd(ids, 396, .82, 1.16); c = flat((.355, .545, .525)) * t[..., None] * (1 + ham[..., None] * .03 + mid[..., None] * .06 + gr[..., None] * .025); c = mix(c, (.53, .70, .665), ss(.4, 2.2, noise(397, 5, 120, .8)) * .45); c = mix(c, (.265, .235, .19), ss(.75, 2.1, noise(398, 3, 90, .85, 3.0, .45)) * .62)
    c = mix(c, (.62, .78, .74), lip * .35); c = mix(c, (.20, .235, .215), run * .5); c = mix(c, (.15, .18, .165), nail * .7); c = c * (1 - .55 * sh)[..., None]
    out('verdi', c * (.50 + .50 * ao(h, S))[..., None], h, .50 + mid * .05 + run * .15 + gr * .02, S, 1.0)

def drift():
    """sea-bleached boards: raised grain, iron stains round the nails, green at the ends"""
    S = 8; r = np.random.default_rng(400); n = 7; w = r.uniform(.75, 1.25, n); ed = np.concatenate([[0], np.cumsum(w) / w.sum()]); i = np.clip(np.searchsorted(ed, X.ravel(), side='right') - 1, 0, n - 1).reshape(N, N); pw = (w / w.sum()).astype(F)[i]; u = ((X - ed[i]) / pw).astype(F)
    fib = pick(i, noise(401, 70, 900, .35, 1, .03)); ring = pick(i, noise(402, 8, 120, .9, 1, .07)); big = noise(403, 2, 9, 1.2, 1.5, 1); chk = ss(1.7, 2.3, pick(i, noise(405, 12, 260, .55, 1, .025)) + .3 * big); e = np.minimum(u, 1 - u) * pw * S + noise(406, 3, 60, 1, 1, .3) * .008; gap = 1 - ss(.015, .06, e); rn = np.clip(1 - e / .12, 0, 1) ** 2
    kn = np.zeros((N, N), F)
    for q in range(9): ky = r.random(); b = int(r.integers(0, n)); kx = ed[b] + w[b] / w.sum() * r.uniform(.3, .7); d = np.hypot((X - kx) * S * 1.5, ((Y - ky + .5) % 1 - .5) * S); kn = np.maximum(kn, np.exp(-(d / r.uniform(.10, .19)) ** 2))
    h = fib * .0045 + ring * .010 - chk * .05 - gap * .14 - rn * .03 + r.uniform(-.014, .014, n).astype(F)[i] + kn * .015; t = r.uniform(.80, 1.15, n).astype(F)[i]; c = flat((.50, .495, .475)) * t[..., None] * (1 + fib[..., None] * .07 + ring[..., None] * .085); c = mix(c, (.66, .665, .65), ss(.2, 2.0, big + fib * .3) * .35); c = mix(c, (.30, .275, .24), ss(.4, 2.1, noise(407, 2, 60, .95, 1.6, .4)) * .50); c = mix(c, (.18, .16, .14), np.clip(kn * .75 + chk * .7 + gap * .95, 0, 1))
    for b in range(n):
        yy = r.random()
        for uu in (.2, .8): qx = (X - (ed[b] + uu * w[b] / w.sum())) * S; qy = ((Y - yy + .5) % 1 - .5) * S; q = np.hypot(qx, qy); hd_ = 1 - ss(.05, .065, q); st = (1 - ss(.04, .15, np.abs(qx))) * np.exp(-((Y - yy) % 1) * S / .7); c = mix(c, (.30, .19, .12), st * .55); c = mix(c, (.13, .11, .10), hd_ * .95); h = h - hd_ * .02
    mo = ss(1.2, 2.3, noise(408, 5, 160, .7) + .7 * gap); c = mix(c, (.255, .31, .21), mo * .55); out('drift', c * (.45 + .55 * ao(h, S))[..., None], h, .72 + fib * .03 + mo * .15 + gap * .1, S, 1.6)

def basalt():
    """cliff of tall split columns, wet black in the clefts, moss and fern-green on every small ledge"""
    S = 48; w1 = noise(420, 2, 10, 1.2); w2 = noise(421, 6, 120, 1.0); h = noise(422, 2, 7, 1.3) * .40; cr = np.zeros((N, N), F); tone = np.zeros((N, N), F)
    for sd, nx, ny, am, tl in ((423, 9, 5, 1.10, .42), (424, 22, 13, .46, .34), (425, 52, 34, .17, .28)):
        i, e, lx, ly = local(sd, nx, ny, .92, w1 * .010 + w2 * .003, w1 * .016 + w2 * .004, .5); f = rnd(i, sd + 10, -.5, .5) * am + (lx * rnd(i, sd + 20, -1.2, 1.2) + ly * rnd(i, sd + 30, -.9, .5)) * S * tl; h = h + f; tone += rnd(i, sd + 40, -1, 1) * .4; k_ = (1 - ss(0, .10 * am + .05, e * S + noise(sd + 50, 40, 400, .6) * .02)) * ss(-.6, .9, noise(sd + 60, 3, 20, 1)); cr = np.maximum(cr, k_ * am ** .5); h = h - k_ * .32 * am
    h = blur(h, 1.2); fr = noise(489, 12, 700, .95, 1.5, .8); gr = noise(481, 250, 900, .2); h = h + fr * .05 + gr * .008; lo = blur(h, 1.4 / S * N); gy = np.roll(lo, 6, 0) - np.roll(lo, -6, 0)   # up-facing where the surface falls back going up
    up = ss(.4, 1.9, -gy / gy.std() + .35 * noise(482, 20, 200, .7)); run = ss(.1, 2.0, noise(483, 3, 70, .9, 4.0, .30)); c = flat((.375, .405, .425)) * (1 + tone[..., None] * .10 + fr[..., None] * .055 + gr[..., None] * .04); c = mix(c, (.215, .245, .265), run * .62); c = mix(c, (.55, .57, .56), ss(1.1, 2.4, noise(484, 5, 160, .7, 2.4, .5)) * .40); c = mix(c, (.40, .36, .30), ss(.7, 2.3, noise(485, 2, 20, 1)) * .25); c = mix(c, (.09, .105, .115), np.clip(cr, 0, 1) * .72)
    mo = np.clip(up * ss(-.7, .9, noise(486, 2, 24, 1.0)) * .9 + ss(1.5, 2.6, noise(487, 4, 160, .75)) * .4, 0, 1); c = mix(c, (.195, .265, .165), mo * .74); c = mix(c, (.30, .36, .19), mo * ss(.3, 2, noise(488, 30, 400, .6)) * .4); h = h + mo * (.03 + gr * .012)
    out('basalt', c * (.40 + .60 * np.exp(-1.1 * np.clip((blur(h, 1.2 / S * N) - h) / 1.1, 0, 1.3)) * ao(h * .35, S))[..., None], h, .56 + mo * .32 + gr * .03 - run * .14, S, .85)

def moss():
    """thick moss and short sedge over stone, for rock tops, banks and yards"""
    S = 14; low = noise(500, 2, 10, 1.2); pad = noise(501, 6, 60, .9); tuft = noise(502, 60, 400, .4); gr = noise(503, 220, 900, .15); ids, d, e = cells(504, 60, 60, .95, noise(505, 10, 90, 1) * .003, noise(506, 10, 90, 1) * .003); star = np.exp(-(d * S / .10) ** 2) * rnd(ids, 507, .2, 1); nd = noise(508, 120, 900, .3, 1.8, .6) + noise(509, 120, 900, .3, .6, 1.8)
    h = low * .06 + pad * .055 + tuft * .016 + star * .045 + nd * .004; c = flat((.265, .335, .205)) * (1 + pad[..., None] * .10 + tuft[..., None] * .13 + nd[..., None] * .05); c = mix(c, (.42, .46, .24), np.clip(star * .75 + ss(.4, 2, pad) * .25, 0, 1) * .55); c = mix(c, (.165, .22, .155), ss(.1, 2, -pad) * .6); c = mix(c, (.34, .30, .22), ss(.6, 2.2, noise(510, 3, 50, .9)) * .38); c = mix(c, (.38, .41, .42), ss(2.0, 2.5, noise(511, 5, 70, .8)) * .6)
    out('moss', c * (.45 + .55 * ao(h, S))[..., None], h, .90 + gr * .02 - ss(.1, 2, -pad) * .12, S, 1.0)

def shore():
    """wet dark gravel and crushed shell at the waterline"""
    S = 14; w = noise(520, 4, 60, 1) * .002; h = noise(521, 2, 8, 1.3) * .05; c = flat((.30, .31, .31)) * (1 + noise(522, 20, 300, .7)[..., None] * .07); gr = noise(523, 220, 900, .2)
    for sd, n, am, thr in ((524, 95, .035, .35), (525, 46, .075, .55), (526, 22, .15, .72)):
        i, d, e = cells(sd, n, n, .92, w, w); on = rnd(i, sd + 30) > thr; rad = rnd(i, sd + 40, .28, .48) / n; p = np.sqrt(np.clip(1 - (d / rad) ** 2, 0, 1)) * on; pc = flat((.46, .475, .48)) * rnd(i, sd + 50, .55, 1.3)[..., None]; wm = rnd(i, sd + 60, -.04, .04); pc = pc + np.stack([wm, 0 * wm, -wm], -1); m = np.clip(p * 4, 0, 1)[..., None]; c = c * (1 - m) + pc * m * (1 + gr[..., None] * .04); h = np.where(p > 0, np.maximum(h, h * .4 + p * am + .01), h)
    wet = ss(-.3, 1.4, noise(527, 2, 12, 1.2)); c = c * (1 - .28 * wet)[..., None]; c = mix(c, (.21, .25, .17), ss(1.1, 2.3, noise(528, 4, 120, .8)) * .5); out('shore', c * (.42 + .58 * ao(h, S))[..., None], h + gr * .002, .66 - wet * .30 + gr * .02, S, 1.1)

ALL = dict(ashlar=ashlar, flag=flag, damp=damp, shingle=shingle, verdi=verdi, drift=drift, basalt=basalt, moss=moss, shore=shore)
if __name__ == '__main__':
    for n in ([] if sys.argv[1:] == ['sheet'] else sys.argv[1:] or ALL): ALL[n]()
    L = np.array([-.5, .62, .6]); L /= np.linalg.norm(L); Hf = L + np.array([0, 0, 1.]); Hf /= np.linalg.norm(Hf); done = [n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh = Image.new('RGB', (640 * 3, 640 * ((len(done) + 2) // 3)))
    for i, n in enumerate(done):
        rd = lambda s: np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F) / 255
        c = rd('color') ** 2.2; nn = rd('normal') * 2 - 1; g = np.clip(rd('roughness')[..., :1], .1, 1); d = np.clip(nn @ L, 0, 1)[..., None]; sp = np.clip(nn @ Hf, 0, 1)[..., None] ** (2 / g ** 4) * (1 - g) * .5
        im = np.clip(c * (d * np.array([1.5, 1.6, 1.7]) + np.array([.55, .62, .70])) + sp, 0, 1) ** (1 / 2.2); sh.paste(Image.fromarray((im * 255).astype('uint8')).resize((640, 640), Image.LANCZOS), (i % 3 * 640, i // 3 * 640))
    sh.save(O + '_sheet.jpg', quality=88)
