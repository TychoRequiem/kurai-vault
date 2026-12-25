# The Water Wave as real movement: 21 shapes played in order. rise0-5: a swell stands up; roll0-7: loops, crest forms, curls over and falls,
# water streams up the face; fall0-6: the crest plunges, it breaks. python wave_parts.py mesh|paint|spray|view   -> ingame/wave/*
import sys, os, json
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "fire_parts.py"), encoding="utf-8").read()
exec(compile(src.split("# ---- the core: radius 1")[0].replace('"ingame", "fire"', '"ingame", "wave"'), "head", "exec"))
TAU = np.pi * 2; NX, NS = 92, 34; DO = sys.argv[1:]
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
SEQ = [("rise%d" % k, k, 6) for k in range(6)] + [("roll%d" % k, k, 8) for k in range(8)] + [("fall%d" % k, k, 7) for k in range(7)]
def row(name, k): i = k % 8 if name != "rise" else (k + 2) % 8; return ("AB"[i // 4], i % 4)         # which picture and which quarter of it

def wave(kind, k):
    """2 wide (x), about 1 high (y), runs towards -z. s: 0 = foot at the back, .52 = top, 1 = tip of the curl"""
    ph = {"rise": k - 6, "roll": k, "fall": k + 8}[kind] / 8 * TAU; c, sn = np.cos(ph), np.sin(ph)
    up = ss(-1.2, 6, k) if kind == "rise" else 1.0; br = ss(0, 6.2, k + .6) if kind == "fall" else 0.0
    x = np.linspace(-1, 1, NX + 1); s = np.linspace(0, 1, NS + 1) ** .94; X, S = np.meshgrid(x, s, indexing="ij")
    n = lambda f, o, g=.55: noise(np.stack([X * f + o, np.full_like(X, c * g + o), np.full_like(X, sn * g)], -1))
    wide = (1 - np.abs(X) ** 2.8) ** .60 + 1e-3; tall = np.maximum(wide * (.90 + .20 * n(1.8, 3) + .11 * n(4.6, 8)), .015)
    # the crest is a row of fingers; each one forms, reaches over and falls at its own moment
    fr = X * 4.6 + .45 * n(2.1, 11); cell = np.floor(fr); tri = 1 - np.abs(2 * (fr - cell) - 1); own = np.modf(np.abs(np.sin(cell * 12.9898) * 43758.5))[0]
    beat = .5 + .5 * np.sin(ph + own * TAU); fr2 = X * 10.3 + .4 * n(3.3, 21); tri2 = 1 - np.abs(2 * (fr2 - np.floor(fr2)) - 1)
    claw = .54 + (.26 + .40 * beat) * tri ** 1.25 + .17 * tri2 ** 1.6; claw = claw * (.25 + .75 * up ** 1.6) + .55 * br * (.6 + .4 * tri)
    q = np.clip(S / .52, 0, 1); z = .66 - .80 * q ** .92; y = q ** 1.38 * .93                                    # the long back
    k1 = np.clip((S - .52) / .48, 0, 1); ang = k1 * 4.0 * np.clip(claw, .12, 1.5); rr = .30 * (1 - .30 * k1); lip = S > .52
    z = np.where(lip, -.14 - rr * np.sin(np.minimum(ang, 1.75)) - .13 * np.sin(np.clip(ang - .4, 0, 2)) * claw + .10 * np.clip(ang - 1.9, 0, 3), z)
    y = np.where(lip, .93 + .09 * np.sin(np.minimum(ang * 1.7, np.pi)) - rr * 1.05 * (1 - np.cos(np.minimum(ang, 2.7))) - .05 * np.clip(ang - 2.7, 0, 2), y)
    y = y * tall
    # water that streams up the back and through the lip: ridges that travel along s and close after eight moments
    a = TAU * (S * 2) - ph; flow = noise(np.stack([X * 7 + .5 * n(2, 40), np.cos(a) * .55 + 3, np.sin(a) * .55], -1)); fine = noise(np.stack([X * 17, np.cos(a) * .9 + 9, np.sin(a) * .9], -1)); long = noise(np.stack([X * 5.5, S * 1.1, X * 0 + 5], -1))
    fold = 1 - 2 * np.abs(noise(np.stack([X * 4.2 + .6 * n(1.5, 60), S * .9 + np.cos(a) * .12, X * 0 + 71], -1))); rip = (.062 * flow + .024 * fine + .052 * fold + .030 * long) * ss(0, .07, S) * tall; y = y + rip * .8; z = z + rip * .9
    z = z + .26 * X ** 2; z = z * (.14 + .86 * wide)
    if kind == "rise": y = y * (.10 + .90 * up); z = z * (.62 + .38 * up) + (1 - up) * .10
    if kind == "fall":
        z = z - br * (.42 * np.clip(y / .9, 0, 1.2) ** 1.4 + .10); y = y * (1 - .90 * br ** 1.35) + br * (1 - br) * .16 * flow * wide; z = np.where(lip, z - br * .28 * k1, z * (1 - .18 * br))
    y = np.maximum(y, .004 + .01 * S); P = np.stack([X * (1 + .10 * br), y, z], -1).reshape(-1, 3)
    pic, r = row(kind, k); pad = .006; UV = np.stack([(X + 1) / 2, (r + pad + (1 - 2 * pad) * S) / 4], -1).reshape(-1, 2); F = []
    for i in range(NX):
        for j in range(NS): a = i * (NS + 1) + j; b = a + NS + 1; F += [(a, b, b + 1), (a, b + 1, a + 1)]
    F = np.array(F); N = normals(P, F)
    if N[(NX // 2) * (NS + 1) + 8, 1] < 0: F = F[:, ::-1]; N = -N
    m = len(P); return np.concatenate([P, P - N * .010]), np.concatenate([N, -N]), np.concatenate([UV, UV]), np.concatenate([F, F[:, ::-1] + m])
if "mesh" in DO:
    for name, k, _ in SEQ: mesh(name, *wave(name[:4], k))
    json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print("tris", ABOUT["roll0"]["tris"])

# ---- paint: 2 pictures of 4 moments; 1024 x 256 each. Deep water, light through the thin crest, lace of foam that is carried up
def cells(U, V, seed, period):
    """distance to the edges between scattered points: the lace of sea foam. V closes after one period"""
    iu, iv = np.floor(U).astype(int), np.floor(V).astype(int); d1 = np.full(U.shape, 9.); d2 = d1.copy(); rg = np.random.default_rng(seed); J = rg.random((97, period, 2)) * .92 + .04
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b; j = J[cu % 97, cv % period]; d = np.hypot(cu + j[..., 0] - U, cv + j[..., 1] - V); d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
    return d2 - d1, d1
if "paint" in DO:
    W, H = 1024, 256; yy, xx = np.mgrid[0:H, 0:W]; u, s = (xx + .5) / W, (yy + .5) / H
    for pic in range(2):
        out = np.zeros((1024, 1024, 3))
        for r in range(4):
            t = (pic * 4 + r) / 8; a = TAU * (s * 2 - t)                                                          # everything that moves closes after 8 moments
            f = lambda fx, g, o: noise(np.stack([u * fx + o, np.cos(a) * g + o, np.sin(a) * g], -1))
            w1 = f(9, .8, 3.); w2 = f(24, 1.1, 8.); st = f(46, .35, 15.) ; big = noise(np.stack([u * 5, s * 1.3, u * 0 + 4], -1))
            deep = s * 1.02 + .20 * big + .11 * w1; rgb = ramp(deep, [(0, "0a2238"), (.20, "0f3a5c"), (.40, "165a84"), (.58, "1f7ea6"), (.74, "43adc4"), (.90, "9adbe0")], .06)
            rgb = rgb * (1.04 + .34 * np.clip(st, -1, 1) + .16 * w2)[..., None]
            ed, d1 = cells(u * 30 + .9 * w1 + .35 * w2, (s * 2 - t) * 4 + .5 * w1, 5, 4); ed2, _ = cells(u * 58 + 1.1 * w2, (s * 2 - t) * 7 + .5 * w1, 8, 7)
            much = np.clip(ss(.40, .95, s + .16 * w1) * .95 + .62 * ss(.02, .42, w1) * ss(.02, .30, s) + .85 * ss(.10, .0, s + .03 * w1), 0, 1.15)      # where foam lies: crest, streaks, foot
            lace = ss(.05 + .20 * much, .0 + .10 * much, ed) * ss(.05, .3, much); lace2 = ss(.04 + .16 * much, .02 + .06 * much, ed2) * ss(.25, .7, much); white = ss(.80, 1.02, s + .10 * w1 + .10 * w2 + .05 * st)
            fo = np.clip(np.maximum(np.maximum(lace * .92, lace2 * .7), white), 0, 1); fo = np.clip(fo + ss(.045, .012, s + .012 * w2), 0, 1); fc = ramp(.55 + .30 * w2 + .25 * st, [(0, "9fcfd8"), (.4, "d2edf0"), (.72, "f8fdfd")], .12)
            out[r * 256:r * 256 + 256] = rgb * (1 - fo[..., None]) + fc * fo[..., None]
        save("wave" + "AB"[pic], out.clip(0, 255))

# ---- spray: thousands of drops thrown up in clumps, with mist round them, 16 moments. spray = fan upwards, crash = low and wide
if "spray" in DO:
    for name, seed, vy, vx, g in (("spray", 3, 1.95, 1.05, 2.5), ("crash", 7, 1.45, 2.0, 2.5)):
        rg = np.random.default_rng(seed); nC, nD = 44, 190; big = cv2.resize; sheet = np.zeros((1024, 1024, 4)); L = 512
        ca = rg.normal(0, 1, nC); cvx = ca * vx * .55; cvy = vy * (.45 + .75 * rg.random(nC)) * np.exp(-ca * ca * .16); cz = rg.random(nC)
        px = rg.normal(0, .10, (nC, 1)) + rg.normal(0, .012, (nC, nD)); py = rg.normal(0, .02, (nC, nD)); sp = rg.random((nC, nD)); lag = sp ** 1.5
        dvx = cvx[:, None] * (1 - .55 * lag) + rg.normal(0, .045, (nC, nD)) * (1 + 2 * (rg.random((nC, nD)) > .86)); dvy = cvy[:, None] * (1 - .62 * lag) + rg.normal(0, .045, (nC, nD)); rad = np.exp(rg.normal(-.1, .60, (nC, nD))) * 1.55; drag = 1.0 + 1.5 * sp
        for k in range(16):
            t = (k + .8) / 16 * 1.05; e = (1 - np.exp(-drag * t)) / drag; X = px + dvx * e; Y = py + dvy * e * 1.15 - .5 * g * t * t * (.55 + .45 * (1 - np.exp(-2 * t))); vX = dvx * np.exp(-drag * t); vY = dvy * np.exp(-drag * t) - g * t * .8
            a = np.zeros((L, L), np.float32); m = np.zeros((L, L), np.float32); sx, sy = L / 2 + X * L * .42, L * .80 - Y * L * .62; ok = (sx > 6) & (sx < L - 6) & (sy > 6) & (sy < L - 6); life = 1 - ss(.55, 1.05, t + .35 * (sp - .5))
            for x, y, ux, uy, q, l in zip(sx[ok], sy[ok], vX[ok], vY[ok], rad[ok], life[ok]):
                if l < .05: continue
                h = .010; p0 = (int(x * 16), int(y * 16)); p1 = (int((x - ux * L * .42 * h * 2.2) * 16), int((y + uy * L * .62 * h * 2.2) * 16)); cv2.line(a, p0, p1, float(l), max(1, int(q * l + .5)), cv2.LINE_AA, 4)
            np.add.at(m, (sy[ok].astype(int), sx[ok].astype(int)), life[ok] * rad[ok]); m = cv2.GaussianBlur(m, (0, 0), 5 + 9 * t) * (24 + 60 * t) * .030 + cv2.GaussianBlur(m, (0, 0), 1.6) * .55 * (1 - ss(0, .6, t)); thick = np.clip(cv2.GaussianBlur(m, (0, 0), 3), 0, 3); mist = 1 - np.exp(-m * 1.1)
            tex = noise(np.stack([xx_ := np.mgrid[0:L, 0:L][1] / 38., np.mgrid[0:L, 0:L][0] / 38. + t * 3, np.full((L, L), seed + t * 2.)], -1)); mist = np.clip(mist * (1 + .55 * tex), 0, 1) * (1 - ss(.55, 1.02, t))
            al = 1 - (1 - np.clip(a, 0, 1)) * (1 - mist * .78); lit = np.clip(.74 - .30 * np.clip(thick * .5, 0, 1) + .30 * tex + .42 * np.clip(a - cv2.GaussianBlur(a, (0, 0), 2.5), -.5, .6) + .18 * (1 - np.mgrid[0:L, 0:L][0] / L), 0, 1); col = ramp(lit, [(0, "4f9dbb"), (.38, "9ed2de"), (.66, "dcf1f4"), (.86, "ffffff")], .14)
            p, q = divmod(k, 4); sheet[p * 256:p * 256 + 256, q * 256:q * 256 + 256] = np.dstack([cv2.resize(col, (256, 256), interpolation=cv2.INTER_AREA), cv2.resize(al, (256, 256), interpolation=cv2.INTER_AREA)])
        save(name, sheet[..., :3], sheet[..., 3])

# ---- a look at the movement: textured, lit
def look(kind, k, az, px=430, e=.30):
    P, N, UV, F = wave(kind, k); tex = cv2.imread(O + "/wave%s.png" % row(kind, k)[0])[..., ::-1].astype(np.float32); ca, sa = np.cos(az), np.sin(az); X = P[:, 0] * ca + P[:, 2] * sa; Z = -P[:, 0] * sa + P[:, 2] * ca
    Y = P[:, 1] * np.cos(e) - Z * np.sin(e); Dp = Z * np.cos(e) + P[:, 1] * np.sin(e); pt = np.stack([X * px * .43 + px / 2, px * .74 - Y * px * .43], -1); im = np.full((px, px, 3), (92., 80, 70), np.float32); sun = np.array([.45, .75, .48])
    for f in F[np.argsort(Dp[F].mean(1))]:
        q = pt[f]; a, b = q[1] - q[0], q[2] - q[0]
        if a[0] * b[1] - a[1] * b[0] >= 0: continue
        x0, y0 = np.floor(q.min(0)).astype(int); x1, y1 = np.ceil(q.max(0)).astype(int) + 1; x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, px), min(y1, px)
        if x1 <= x0 or y1 <= y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); d = a[0] * b[1] - a[1] * b[0]; w1 = ((gx - q[0, 0]) * b[1] - (gy - q[0, 1]) * b[0]) / d; w2 = ((gy - q[0, 1]) * a[0] - (gx - q[0, 0]) * a[1]) / d; on = (w1 >= -.02) & (w2 >= -.02) & (w1 + w2 <= 1.02)
        if not on.any(): continue
        uv = UV[f[0]] + w1[on][:, None] * (UV[f[1]] - UV[f[0]]) + w2[on][:, None] * (UV[f[2]] - UV[f[0]]); nn = N[f].mean(0); l = .62 + .50 * max(0, nn @ sun); im[y0:y1, x0:x1][on] = tex[np.clip((uv[:, 1] * 1024).astype(int), 0, 1023), np.clip((uv[:, 0] * 1024).astype(int), 0, 1023)] * l
    return im
if "view" in DO:
    A = [look("rise", 1, .55), look("rise", 4, .55), look("roll", 0, .55), look("roll", 3, .55), look("roll", 5, .55)]; B = [look("fall", 1, .55), look("fall", 3, .55), look("fall", 5, .55), look("roll", 0, 2.7), look("roll", 0, 1.35)]
    cv2.imwrite(os.path.join(O, "view.jpg"), np.vstack([np.hstack(A), np.hstack(B)])[..., ::-1].clip(0, 255).astype(np.uint8))
