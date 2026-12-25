"""Painter: turns baked helper maps into worn steel, riveted mail, woven cloth and leather. P = N x 3 world studs, o = dict of masks."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from lib import fbm, noise, step, line


def around(c, hx, hy, z, phis, n=5):
    r = []
    for p in phis:
        C, S = np.cos(np.radians(p)), np.sin(np.radians(p)); k = (abs(C) ** n + abs(S) ** n) ** (-1 / n); r.append((c[0] + C * k * hx, c[1] + S * k * hy, z(p) if callable(z) else z))
    return r


def dots(pts, r=.03, h=.022, kind='rivet'):
    pts = np.asarray(pts, float)
    def f(P, o):
        for p in pts:
            w = np.nonzero((np.abs(P - p) < r * 3.2).all(1))[0]
            if not len(w): continue
            q = p + (P[w] - p)[np.argmin(np.linalg.norm(P[w] - p, axis=1))]  # snap onto the surface
            d = np.linalg.norm(P[w] - q, axis=1); k = np.clip(1 - (d / r) ** 2, 0, 1)
            if kind == 'cav': o['cav'][w] = np.maximum(o['cav'][w], step(.1, .5, k)); o['h'][w] -= h * np.sqrt(k); continue
            o['h'][w] += h * np.sqrt(k); o['cav'][w] = np.maximum(o['cav'][w] * (k < .1), line(d - r * 1.15, r * .45)); o['edge'][w] = np.maximum(o['edge'][w], step(.45, .95, k) * .8); o['rivet'][w] = np.maximum(o['rivet'][w], (k > .02) * 1.)
    return f


SLOTS = ((.165, 4.44, 4.72), (.285, 4.46, 4.73), (.405, 4.49, 4.74))  # x, bottom, top of the holes cut through the face plate


def face_slots(P, o):
    """rubbed rim round the upright slots; the holes themselves are cut out of the mesh"""
    x, y, z = P.T; f = (y > .30) & (z < 4.84) & (z > 4.36)
    for cx, z0, z1 in SLOTS:
        dx = np.abs(np.abs(x) - cx); dz = np.maximum(np.maximum(z0 + .03 - z, z - z1 + .03), 0); d = np.hypot(dx, dz); o['h'] += f * .008 * line(d - .046, .014); o['edge'] = np.maximum(o['edge'], f * line(d - .042, .014) * .8)


def breaths(P, o):
    x, y, z = P.T; f = (y > .45) & (z < 4.80); row = np.round((z - 4.44) / .085); ox = np.abs(x) - .13 - .042 * (row % 2); col = np.round(ox / .085)
    ok = f & (row >= 0) & (row <= 3) & (col >= 0) & (col <= 3 - (row == 0) - (row == 3)); d = np.hypot(ox - col * .085, z - 4.44 - row * .085)
    hole = ok * (1 - step(.018, .024, d)); o['black'] = np.maximum(o['black'], hole); o['h'] += -.03 * hole + ok * .007 * line(d - .031, .012); o['edge'] = np.maximum(o['edge'], ok * line(d - .030, .010) * .7)


def toe_grooves(P, o):
    x, y, z = P.T; c = o['is']('leather') * (z < .02); o['cav'] = np.maximum(o['cav'], c * .5)


def finger_grooves(P, o):
    x, y, z = P.T; c = o['is']('leather2') * (x > 1.3) * (z < 2.30); g = c * line((y * 4 + .5) % 1 - .5, .07); o['h'] -= .02 * g; o['cav'] = np.maximum(o['cav'], g)


def binding(P, o):
    """dark sewn edge on the surcoat"""
    x, y, z = P.T; c = o['is']('cloth'); u, v = o['gu'], o['gv']; low = P[:, 2] < 2.3
    e = np.maximum(line(v - .10, .075) * low, line(np.minimum(np.abs(u), np.abs(o['gmax'] - u)) - .05, .06) * low); o['trim'] = np.maximum(o['trim'], c * step(.3, .6, e)); o['h'] += c * .006 * step(.3, .6, e)


def _seg(X, Z, a, b):
    a, b = np.array(a), np.array(b); d = b - a; t = np.clip(((X - a[0]) * d[0] + (Z - a[1]) * d[1]) / d.dot(d), 0, 1); return np.hypot(X - a[0] - t * d[0], Z - a[1] - t * d[1])


def _poly(X, Z, pts):
    r = np.zeros(len(X), bool); n = len(pts)
    for i in range(n):
        (x0, z0), (x1, z1) = pts[i], pts[(i + 1) % n]
        if z0 == z1: continue
        r ^= ((z0 > Z) != (z1 > Z)) & (X < (x1 - x0) * (Z - z0) / (z1 - z0) + x0)
    return r


def stag(cx, cz, s):
    """own emblem: a stag's head seen from the front"""
    def f(P, o):
        x, y, z = P.T; w = np.nonzero((o['is']('cloth') > 0) & (y > .3) & (np.abs(x - cx) < s * 1.3) & (np.abs(z - cz) < s * 1.3))[0]
        if not len(w): return
        X, Z = np.abs(x[w] - cx) / s, (z[w] - cz) / s
        X = X + .012 * (noise(P[w], 30, 4) - .5)
        m = _poly(X, Z, [(-.01, -1.0), (.12, -.96), (.17, -.82), (.15, -.58), (.23, -.28), (.27, -.05), (.17, .10), (-.01, .14)]) | _poly(X, Z, [(.21, .02), (.56, .14), (.44, -.07), (.25, -.12)])
        for a, b, t0, t1 in (((.10, .10), (.20, .34), .055, .05), ((.20, .34), (.46, .52), .05, .045), ((.46, .52), (.60, .80), .045, .04), ((.60, .80), (.54, 1.06), .04, .02), ((.20, .34), (.17, .68), .04, .018), ((.36, .45), (.38, .80), .04, .018), ((.46, .52), (.86, .60), .042, .018), ((.59, .78), (.88, .98), .036, .016)):
            d = _seg(X, Z, a, b); L = np.array(b) - np.array(a); t = np.clip(((X - a[0]) * L[0] + (Z - a[1]) * L[1]) / L.dot(L), 0, 1); m |= d < t0 + (t1 - t0) * t
        m &= ~(np.hypot((X - .145) / .05, (Z + .20) / .028) < 1); m &= ~((np.hypot((X - .07) / .03, (Z + .84) / .035) < 1))
        o['ink'][w] = np.maximum(o['ink'][w], m)
    return f


def lerp(a, b, k): return a + (b - a) * np.clip(k, 0, 1)[:, None]


def paint(P, mid, MN, o, ao, C):
    """returns colour (linear), roughness, metalness, height"""
    N = len(P); G = lambda v: np.repeat(np.asarray(v, np.float32)[None], N, 0); is_ = lambda n: mid == MN.index(n); C = {k: np.array(v, np.float32) for k, v in C.items()}
    big, mids, fine = fbm(P, 1.9, 4, 1), fbm(P, 6.5, 5, 5), fbm(P, 38, 3, 9)
    col = np.zeros((N, 3), np.float32); ro = np.full(N, .8, np.float32); me = np.zeros(N, np.float32); h = o['h'].copy()
    U, V = o['gu'], o['gv']
    grime = np.clip(o['cav'] * .95 + step(.72, .22, ao) * .55, 0, 1); wear = np.clip(o['edge'] * step(.32, .62, mids + .10) * 1.2, 0, 1)
    scr = 0
    for k, ax in enumerate(((70, 70, 5), (6, 80, 52), (56, 7, 80), (90, 40, 9))):
        q = noise(P, ax, 31 + k); scr = np.maximum(scr, line(q - .5, .030) * step(.50, .64, fbm(P, 3.6, 2, 50 + k)))
    def put(w, cc, rr, mm, hh=0):
        if not w.any(): return
        col[w] = cc[w]; ro[w] = np.broadcast_to(rr, N)[w]; me[w] = np.broadcast_to(mm, N)[w]; h[w] += np.broadcast_to(hh, N)[w]
    # --- ground plate: smooth satin steel that catches the light, faint cloudy patina, fine scratches, bright rubbed edges, dirt only in the creases
    def steel(c, ox=1., seed=0):
        patina = step(.46, .74, fbm(P * np.array([1, 1, .8]), 1.7, 4, 21 + seed) * .7 + mids * .3) * ox; spot = step(.70, .77, fbm(P, 24, 3, 33 + seed)) * step(.50, .66, patina * .5 + mids * .5) * ox
        grind = fbm(P, (120, 120, 9), 2, 63 + seed) - .5; hair = 0
        for k, ax in enumerate(((95, 95, 4), (9, 120, 60), (70, 8, 110))): hair = np.maximum(hair, line(noise(P, ax, 91 + k + seed) - .5, .022) * step(.46, .62, fbm(P, 4.4, 2, 97 + k)))
        cre = np.clip(grime * 1.15 - .18, 0, 1); dk = np.clip(patina * .34 + spot * .5, 0, 1) * (1 - .9 * wear)
        cc = c[None] * (.90 + .20 * big + .10 * grind)[:, None]; cc = lerp(cc, G(C['dark'] * 2.2), dk * .62)
        cc = lerp(cc, G(C['edge']), np.clip(wear * .85 + scr * .22 + hair * .20, 0, 1)); cc = lerp(cc, G((.022, .018, .014)), cre * .80)
        rust = step(.60, .78, fbm(P, 5.2, 4, 77 + seed) * .60 + cre * .50) * step(.10, .45, cre) * .6; cc = lerp(cc, G((.105, .050, .025)), rust * .6)
        rr = .27 + .15 * dk + .10 * (big - .5) + .09 * (mids - .5) + .05 * grind + .34 * cre + .25 * rust - .07 * wear + .07 * hair; dent = -.010 * step(.58, .95, fbm(P, 2.6, 2, 25)) + .0006 * (mids - .5)
        return cc, np.clip(rr, .20, .92), np.clip(1 - .12 * dk - .5 * rust - .55 * cre, .05, 1), dent + .0003 * grind - .0008 * scr - .0004 * hair - .0006 * spot
    put(is_('steel'), *steel(C['steel'])); put(is_('iron'), *steel(C['iron'], .6, 5))
    # --- mail: interlinked rings, each row turned against the next
    if is_('mail').any():
        p = .074; ht = np.zeros(N); tone = np.zeros(N)
        for k, (ou, ov, tw) in enumerate(((0, 0, 1), (.5, .5, -1))):
            fu, fv = (U / p + ou) % 1 - .5, (V / (p * .82) + ov) % 1 - .5; d = np.hypot(fu, fv); ring = np.sqrt(np.clip(1 - ((d - .40) / .125) ** 2, 0, 1)); lift = ring * (.60 + .55 * tw * fu + .25 * fv); better = lift > ht; ht = np.where(better, lift, ht); tone = np.where(better, ring, tone)
        worn = step(.42, .62, mids); cc = C['mail'][None] * ((.10 + 1.15 * ht) * (.62 + .75 * big))[:, None]; cc = lerp(cc, cc * np.array([.70, .52, .40]), step(.55, .75, fbm(P, 4.4, 3, 88)) * .8); cc = lerp(cc, G((.012, .011, .010)), (1 - step(.02, .22, ht)) * .93); cc = lerp(cc, cc * .35, grime * .7)
        put(is_('mail'), cc, .42 + .22 * worn + .3 * (ht < .1), .9 * step(.03, .2, ht), .020 * ht)
    # --- woven cloth: visible threads, folds, stains and mud climbing from the hem
    def cloth(c, pitch=.026):
        a, b = U / pitch, V / pitch; over = ((np.floor(a) + np.floor(b)) % 2); fa, fb = a % 1 - .5, b % 1 - .5; th = np.where(over > 0, np.sqrt(np.clip(1 - (fb * 1.9) ** 2, 0, 1)) * (1 - .55 * (2 * fa) ** 2), np.sqrt(np.clip(1 - (fa * 1.9) ** 2, 0, 1)) * (1 - .55 * (2 * fb) ** 2))
        slub = noise(P, (3, 3, 90), 61) * .5 + noise(P, (90, 90, 3), 62) * .5; cc = c[None] * ((.74 + .26 * th) * (.66 + .60 * big) * (.86 + .28 * slub) * (.88 + .24 * mids))[:, None]
        inkm = np.clip(o['ink'] * step(.30, .44, mids + .25 * fine + .06), 0, 1); cc = lerp(cc, C['ink'][None] * (.6 + .8 * th)[:, None], inkm * .95); cc = lerp(cc, C['trim'][None] * (.55 + .7 * th)[:, None], o['trim'])
        mud = step(1.95, .85, P[:, 2] + .9 * (fbm(P, 3.3, 4, 41) - .5)); spl = step(.60, .70, fbm(P, 9, 3, 43)) * step(3.4, 1.4, P[:, 2]); stain = step(.56, .78, fbm(P, 2.3, 4, 45)) * .42
        cc = lerp(cc, cc * np.array([.58, .47, .36]), stain); cc = lerp(cc, np.array([.062, .043, .028])[None] * (.6 + .6 * th)[:, None], np.clip(mud * .62 + spl * .28, 0, .8)); cc = lerp(cc, cc * np.array([.55, .46, .38]), step(.50, .72, fbm(P * np.array([1, 1, .22]), 3.4, 4, 47)) * .40); cc = lerp(cc, cc * .38, grime * .8); cc = lerp(cc, cc * 1.35 + .02, wear * .5)
        return cc, .93, 0, .0045 * th + .024 * (fbm(P * np.array([1, 1, .35]), 5, 3, 3) - .5)
    put(is_('cloth'), *cloth(C['cloth']))
    # --- padded arming cloth, stitched in channels
    if is_('gamb').any():
        fu = (U / .20) % 1 - .5; puff = np.sqrt(np.clip(1 - (2 * fu) ** 2, 0, 1)); cc, rr, mm, hh = cloth(C['gamb'], .030); seam = line(np.abs(fu) - .5, .10); cc = cc * (.55 + .6 * puff)[:, None]; put(is_('gamb'), cc, rr, mm, hh + .045 * puff - .01 * seam)
    def hide(c, sheen=.50):
        cr = fbm(P, 21, 4, 13); crack = line(noise(P, (22, 22, 9), 15) - .5, .05) * step(.45, .65, mids); cc = c[None] * ((.55 + .85 * big) * (.75 + .5 * cr))[:, None]; cc = lerp(cc, G(c * 3.0 + .01), wear * .75 + scr * .22); cc = lerp(cc, cc * .35, crack * .7); cc = lerp(cc, cc * .25, grime)
        return cc, np.clip(sheen + .22 * (cr - .4) - .10 * wear + .2 * grime + .12 * (mids - .5), .28, .95), 0, .006 * cr - .005 * crack
    for m in ('leather', 'leather2'):
        cc, rr, mm, hh = hide(C[m]); d = np.minimum(np.abs(V - .11), np.abs(o['gvmax'] - V - .11)); st = line(d, .010) * (((U * 16) % 1) > .38) * (m == 'leather') * (P[:, 2] > 2.3) * (P[:, 2] < 2.7); cc = lerp(cc, G((.13, .09, .055)), st * .8); put(is_(m), cc, rr, mm, hh + .005 * st)
    # --- diamond-quilted leather coat
    if is_('quilt').any():
        q = .30; a, b = ((U * .8 + V) / q) % 1 - .5, ((U * .8 - V) / q) % 1 - .5; da, db = .5 - np.abs(a), .5 - np.abs(b); e = np.minimum(da, db); puff = 1 - np.exp(-e * 7.0); rope = np.sqrt(np.clip(1 - (e / .060) ** 2, 0, 1)); tw = .5 + .5 * np.sin((U * 1.3 + V * 2.1) * 95)
        cc, rr, mm, hh = hide(C['quilt'], .42); cc = cc * (.62 + .50 * puff)[:, None]; cc = lerp(cc, cc * 1.9 + .006, rope * (.4 + .4 * tw)); mud = step(1.75, .75, P[:, 2] + .9 * (fbm(P, 3.3, 4, 41) - .5)); cc = lerp(cc, G((.058, .042, .028)), mud * .7)
        put(is_('quilt'), cc, np.clip(rr + .35 * mud, 0, .95), 0, hh + .040 * puff + .022 * rope * (.75 + .25 * tw))
    # mud on metal and leather below the knee
    low = step(.46, .10, P[:, 2] + .55 * (fbm(P, 5, 4, 91) - .5)) * (is_('steel') | is_('leather') | is_('leather2') | is_('mail') | is_('iron')); col = lerp(col, np.array([.070, .049, .032])[None] * (.6 + .8 * fine)[:, None], low * .60); ro = ro + (.80 - ro) * low * .7; me = me * (1 - .6 * low); h += .006 * low * mids
    bk = np.maximum(o['black'], is_('void'))[:, None]; col = col * (1 - bk) + .003 * bk; me *= 1 - bk[:, 0]; ro = ro * (1 - bk[:, 0]) + .95 * bk[:, 0]
    col *= (.38 + .62 * step(.05, .85, ao))[:, None]
    return np.clip(col, 0, 1), np.clip(ro, .05, 1), np.clip(me, 0, 1), h
