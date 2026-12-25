"""Stone village, second look (owner: "stone looks just like sand"): cold mountain stone. Tileable 1024.
python tex_rock.py [names|sheet] -> tex/<name>_{color,normal,roughness}.png + chk/_rock.jpg"""
from tex_mist import *
import texlib as hd
from scipy.ndimage import distance_transform_edt as _d
W = os.path.dirname(os.path.abspath(__file__)); O = W + '/tex/'; hd.O = O
def joints(seed, n, wob, lean=.0):
    """upright breaks: id of the column, distance to its edge (tile units), place inside 0..1"""
    r = np.random.default_rng(seed); w = r.uniform(.45, 1.7, n); e = np.concatenate([[0], np.cumsum(w) / w.sum()]); x = (X + wob) % 1; i = np.clip(np.searchsorted(e, x.ravel(), side='right') - 1, 0, n - 1).reshape(N, N); a, b = e[i], e[i + 1]; return i, np.minimum(x - a, b - x).astype(F), ((x - a) / (b - a)).astype(F)
def crag():
    """hard mountain rock: upright joints, split angular faces, dark wet runs, lichen; no beds"""
    S = 60; w1 = noise(740, 2, 7, 1.2); w2 = noise(741, 6, 160, 1.1); sx = noise(742, 1, 5, 1.2, .6, 1.4) * .0065 + w2 * .0015; h = w1 * .35; cr = np.zeros((N, N), F); tone = np.zeros((N, N), F)
    for sd, n, am, st in ((750, 5, 1.5, 1.0), (751, 13, .70, .8)):
        i, e, u = joints(sd, n, sx); on = ss(-.7, .5, noise(sd + 5, 2, 9, 1, 1.5, .5)) * st; h = h + rnd(i, sd + 1, -.5, .5) * am + (u - .5) * rnd(i, sd + 2, -1, 1) * am * .9; tone += rnd(i, sd + 3, -1, 1) * .55; k = (1 - ss(0, .16 * am + .05, e * S + noise(sd + 6, 30, 300, .7) * .05)) * on; cr = np.maximum(cr, k); h = h - k * .55 * am
    for sd, nx, ny, am, tl in ((760, 7, 4, 1.0, .16), (761, 17, 10, .48, .20), (762, 40, 26, .18, .22), (763, 90, 60, .06, .20)):      # split faces, taller than wide, sharp
        i, e, lx, ly = local(sd, nx, ny, .98, sx * .8 + w2 * .003, w2 * .004, .5); h = h + rnd(i, sd + 10, -.5, .5) * am + (lx * rnd(i, sd + 20, -1, 1) + ly * rnd(i, sd + 30, -.9, .5)) * S * tl; tone += rnd(i, sd + 40, -1, 1) * (.55 if am > .1 else .3); k = (1 - ss(0, .07 * am + .03, e * S + noise(sd + 50, 40, 400, .6) * .03)) * ss(-.3, 1.2, noise(sd + 60, 3, 20, 1)); cr = np.maximum(cr, k * am ** .7); h = h - k * .22 * am
    fr = noise(770, 10, 800, .9); gr = noise(771, 260, 900, .2); h = blur(h + fr * .06 + gr * .010, .9); hol = np.clip((blur(h, 22) - h) / .7, -1, 1)
    c = flat((.455, .462, .470)) * (1 + tone[..., None] * .085 + fr[..., None] * .060 + gr[..., None] * .045); c = mix(c, (.385, .355, .330), ss(.1, 1.9, noise(772, 2, 16, 1.1)) * .55); c = mix(c, (.62, .635, .640), ss(.7, 2.2, noise(773, 6, 200, .8) - hol * .6) * .42)
    run = ss(.45, 2.0, noise(774, 3, 70, .95, 6.0, .20) + .35 * cr); c = mix(c, (.185, .190, .200), run * .60); li = ss(1.35, 1.75, noise(775, 9, 160, .75) + .35 * noise(776, 2, 6, 1)) * (1 - run); c = mix(c, (.60, .625, .52), li * .55); mo = ss(1.1, 2.1, noise(777, 4, 200, .75) + hol * .9); c = mix(c, (.245, .295, .185), mo * .72); c = mix(c, (.115, .118, .125), np.clip(cr * .80, 0, .9))
    out('crag', c * (.40 + .60 * np.exp(-.9 * np.clip((blur(h, 1.2 / S * N) - h) / 1.0, 0, 1.4)) * ao(h * .4, S))[..., None], h, .80 - run * .30 + mo * .12 + gr * .03, S, .95)
def _blocks(name, S, sd, ny, lo, hi, base, jw, rough, moss, var, neutral):
    w = noise(sd, 3, 60, 1.1) * .0022; ids, dx, dy, u, v = courses(sd + 1, ny, lo, hi, w); wx = noise(sd + 2, 5, 90, 1) * .0022; e0 = np.minimum(dx + wx, dy + wx[::-1] * .8) * S; r_ = S / ny * .22; ex = np.sqrt(np.maximum(r_ - (dx + wx) * S, 0) ** 2 + np.maximum(r_ - (dy + wx[::-1] * .8) * S, 0) ** 2)
    rk = pick(ids, noise(sd + 3, 5, 500, .9)); fac = pick(ids, noise(sd + 4, 10, 60, 1.3)); gr = noise(sd + 5, 220, 900, .2); jn = 1 - ss(jw * .3, jw * 1.5, e0 + noise(sd + 6, 30, 300, .7) * jw * .22); dome = 1 - ss(0, r_, ex); tilt = (u - .5) * rnd(ids, sd + 7, -1, 1) + (v - .5) * rnd(ids, sd + 8, -1, .4); chip = ss(1.5, 1.85, noise(sd + 9, 18, 160, .7) + 1.2 * (1 - ss(0, r_, e0)))
    h = dome * rough * 1.6 + (fac * .34 + rk * .16) * rough * (1 - jn) + tilt * rough * .9 * dome + rnd(ids, sd + 10, -.6, .6) * rough * dome - jn * rough * 1.3 - chip * rough * .5 + gr * .002; t = rnd(ids, sd + 11, 1 - var, 1 + var); wm = rnd(ids, sd + 12, -.020, .020); c = flat(base) * t[..., None] + np.stack([wm, wm * .1, -wm], -1); c = c * (1 + rk[..., None] * .065 + fac[..., None] * .045 + gr[..., None] * .04)
    c = mix(c, tuple(min(.95, q * 1.30) for q in base), ss(1.0, 2.4, noise(sd + 13, 5, 90, .8)) * .40); c = mix(c, tuple(q * .52 for q in base), ss(.4, 2.2, noise(sd + 14, 3, 60, .9, 4.0, .30)) * .50); c = mix(c, tuple(q * .30 for q in base), np.clip(jn * .88 + chip * .15, 0, 1)); mo = ss(.8, 1.9, noise(sd + 15, 4, 150, .75) + 1.5 * jn - .5 + .35 * (1 - v)) * moss; c = mix(c, neutral, np.clip(mo, 0, .85)); h = h + mo * (.02 + gr * .008)
    out(name, c * (.42 + .58 * ao(h, S))[..., None], h, .86 + mo * .1 + gr * .03 - .12 * ss(.6, 2.2, noise(sd + 14, 3, 60, .9, 4.0, .30)), S, 1.15)
def wall(): _blocks('wall', 20, 800, 11, 5, 9, (.600, .600, .590), .10, .085, .38, .20, (.30, .335, .235))
def hewn(): _blocks('hewn', 18, 830, 8, 4, 7, (.520, .525, .530), .08, .095, .55, .19, (.255, .30, .19))
def slabs(): _blocks('slabs', 16, 860, 6, 3, 6, (.500, .500, .495), .11, .055, .95, .17, (.235, .285, .165))
def gravel():
    """packed grey-brown earth full of broken stone, moss in the hollows"""
    S = 16; w = noise(900, 4, 60, 1) * .003; low = noise(901, 2, 9, 1.3); mid = noise(902, 8, 120, .9); gr = noise(903, 220, 900, .25); h = low * .05 + mid * .016 + gr * .004; c = flat((.350, .325, .295)) * (1 + low[..., None] * .06 + mid[..., None] * .07 + gr[..., None] * .07); c = mix(c, (.44, .43, .41), ss(.2, 2, low + .5 * mid) * .55); c = mix(c, (.235, .215, .195), ss(.5, 2.2, noise(904, 3, 50, .95)) * .55)
    for sd, n, am, thr in ((905, 120, .025, .40), (906, 64, .05, .52), (907, 34, .10, .66), (908, 15, .16, .86)):
        i, e, lx, ly = local(sd, n, n, .95, w, w); on = rnd(i, sd + 30) > thr; k = np.clip(e * n * rnd(i, sd + 40, 2.2, 5.0) - rnd(i, sd + 41, .15, .7), 0, 1) * on; m = np.clip(k * 3, 0, 1)[..., None]; g = rnd(i, sd + 50, .72, 1.28)[..., None]; pc = flat((.475, .478, .480)) * g * (1 + (lx * rnd(i, sd + 51, -1, 1) + ly * rnd(i, sd + 52, -1, 1))[..., None] * n * .3 + gr[..., None] * .05); c = c * (1 - m) + pc * m; h = np.where(k > 0, np.maximum(h, h * .4 + k * am + (lx * rnd(i, sd + 53, -1, 1) + ly * rnd(i, sd + 54, -1, 1)) * n * am * .5), h)
    mo = ss(1.0, 2.0, noise(909, 3, 160, .85) - np.clip(h, 0, .2) * 3); c = mix(c, (.255, .300, .180), mo * .70); out('gravel', c * (.46 + .54 * ao(h, S))[..., None], h, .92 + gr * .02, S, 1.1)
def slate():
    """split slates in rows, thick broken edges (neutral, tinted per roof)"""
    S = 8; ny = 8; ids, dx, dy, u, v = courses(920, ny, 7, 10, noise(921, 3, 40, 1.1) * .0008); drop = rnd(ids, 922, -.09, .09) + pick(ids, noise(923, 14, 90, .8)) * .018; g = pick(ids, noise(924, 6, 400, .95)); fl = pick(ids, noise(925, 10, 60, 1.4)); gr = noise(926, 220, 900, .2); gap = 1 - ss(.010, .04, dx * S + noise(927, 20, 200, .8) * .012); lap = ss(.915 + drop * .5, .955 + drop * .45, v); lev = np.floor(fl * 1.6) / 1.6
    h = (v - .5) * .12 * (1 + rnd(ids, 928, -.4, .4)) + rnd(ids, 929, -.025, .025) + (u - .5) * rnd(ids, 930, -.05, .05) + lev * .010 + g * .004 - gap * .11 - lap * .17 + gr * .001; t = rnd(ids, 931, .70, 1.26); wm = rnd(ids, 932, -.022, .022); c = flat((.560, .570, .585)) * t[..., None] + np.stack([wm, wm * .1, -wm], -1); c = c * (1 + g[..., None] * .06 + lev[..., None] * .045 + gr[..., None] * .03); c = mix(c, (.80, .81, .82), ss(.70, .90, v) * (1 - lap) * .28); c = mix(c, (.30, .31, .32), (1 - ss(0, .35, v)) * .45); c = mix(c, (.12, .125, .135), np.clip(gap * .85 + lap * .85, 0, 1)); mo = ss(1.2, 2.1, noise(933, 5, 160, .7) + .8 * (1 - ss(0, .30, v)) + .4 * gap); c = mix(c, (.36, .42, .28), mo * .60)
    out('slate', c * (.45 + .55 * ao(h, S))[..., None], h, .62 + mo * .25 + g * .03, S, 1.05)
ALL = dict(crag=crag, wall=wall, hewn=hewn, slabs=slabs, gravel=gravel, slate=slate)
if __name__ == '__main__':
    for n in ([] if sys.argv[1:] == ['sheet'] else sys.argv[1:] or ALL): ALL[n]()
    L = np.array([-.5, .62, .6]); L /= np.linalg.norm(L); done = [n for n in ALL if os.path.exists(f'{O}{n}_color.png')]; sh = Image.new('RGB', (420 * 3, 420 * ((len(done) + 2) // 3)))
    for i, n in enumerate(done):
        rd = lambda s: np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB').resize((512, 512))).astype(F) / 255
        c = rd('color') ** 2.2; nn = rd('normal') * 2 - 1; d = np.clip(nn @ L, 0, 1)[..., None]; im = np.clip(c * (d * np.array([1.7, 1.6, 1.5]) + np.array([.42, .46, .52])), 0, 1) ** (1 / 2.2); sh.paste(Image.fromarray((im * 255).astype('uint8')).resize((420, 420)), (i % 3 * 420, i // 3 * 420))
    sh.save(W + '/chk/_rock.jpg', quality=88)
