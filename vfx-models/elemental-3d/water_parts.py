# Water Wave pieces for Roblox, painted like the wall and the fireball. python water_parts.py -> ingame/water/*
# wave0..3: four moments of one curling crest (shown in turn, so the water moves like drawn animation); sheets: foam, curls; puddle
import sys, os, json
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "fire_parts.py"), encoding="utf-8").read()
exec(compile(src.split("# ---- the core: radius 1")[0].replace('"ingame", "fire"', '"ingame", "water"'), "head", "exec"))
exec(compile("CACHE = {}" + src.split("CACHE = {}")[1].split("S = {")[0], "sheets", "exec"))

# ---- the wave: 2 wide (x), about 1 high (y), runs towards -z. s: 0 = foot at the back, 1 = tip of the curl
NX, NS = 104, 30; W, H = 1024, 512
def wave(phase):
    c, sn = np.cos(phase), np.sin(phase)
    x = np.linspace(-1, 1, NX + 1); s = np.linspace(0, 1, NS + 1); X, S = np.meshgrid(x, s, indexing="ij")
    n = lambda f, o: noise(np.stack([X * f + o, np.full_like(X, c * .55 + o), np.full_like(X, sn * .55)], -1))
    tall = (1 - np.abs(X) ** 2.6) ** .62 * (.90 + .16 * n(1.7, 3)); tall = np.maximum(tall, .02)
    fr = X * 4.3 + .55 * n(2.1, 11) + .10 * sn; tri = 1 - np.abs(2 * (fr - np.floor(fr)) - 1); fr2 = X * 9.1 + .5 * n(3.3, 21) - .12 * c; tri2 = 1 - np.abs(2 * (fr2 - np.floor(fr2)) - 1); claw = .50 + .52 * tri ** 1.3 + .20 * tri2 ** 1.6                       # how far each finger of the crest reaches over
    # profile: a long back, a steep face, the crest rolls over
    t = S; back = np.clip(t / .55, 0, 1); z = .62 - .74 * back ** .9; y = back ** 1.45 * .92
    k = np.clip((t - .55) / .45, 0, 1); ang = k * 3.7 * np.clip(claw, .35, 1.2); r = .27 * (1 - .55 * k)
    z = np.where(t > .55, -.12 - .27 * np.sin(np.minimum(ang, 9)) * (1 - .30 * k) - .10 * k, z); y = np.where(t > .55, .92 + .27 * (np.cos(ang) - 1) * (1 - .30 * k) + .20 * np.sin(np.minimum(ang, 1.57)), y)
    z = z - .22 * (1 - X ** 2) + .22; y = y * tall; z = z * (.12 + .88 * tall)
    rip = noise(np.stack([X * 6, S * 5 - c * .4, np.full_like(X, sn * .5)], -1)) * .022; y = y + rip * (S > .02); z = z + rip
    P = np.stack([X, y, z], -1).reshape(-1, 3); UV = np.stack([(X + 1) / 2, S], -1).reshape(-1, 2); F = []
    for i in range(NX):
        for j in range(NS): a = i * (NS + 1) + j; b = a + NS + 1; F += [(a, b, b + 1), (a, b + 1, a + 1)]
    F = np.array(F); N = normals(P, F)
    if N[(NX // 2) * (NS + 1) + 8, 1] < 0: F = F[:, ::-1]; N = -N
    m = len(P); return np.concatenate([P, P - N * .012]), np.concatenate([N, -N]), np.concatenate([UV, UV]), np.concatenate([F, F[:, ::-1] + m])
for k in range(4): mesh("wave%d" % k, *wave(k * np.pi / 2))
yy, xx = np.mgrid[0:H, 0:W]; u, s = (xx + .5) / W, (yy + .5) / H
warp = noise(np.stack([u * 7, s * 2.2, u * 0 + 2], -1)); line = noise(np.stack([u * 30 + 1.6 * warp, s * 2.4 + .5 * warp, u * 0 + 7], -1)); big = noise(np.stack([u * 9 + warp, s * 1.6, u * 0 + 13], -1))
rgb = ramp(s * .95 + .16 * big + .10 * line, [(0, "0d2f55"), (.22, "14497a"), (.44, "1f6fa6"), (.66, "3aa0cb"), (.84, "8fd6e6")], .02)
vein = np.clip((np.abs(line + .25 * big) - .05) / .03, 0, 1); vein = (1 - vein) * np.clip((s - .12) * 3, 0, 1) * np.clip((noise(np.stack([u * 5, s * 4, u * 0 + 31], -1)) + .18) * 6, 0, 1); rgb = rgb * (1 - vein[..., None]) + hexa("bfeaf2") * vein[..., None]
foam = np.clip((s + .13 * line + .09 * big - .86) / .03, 0, 1) + np.clip((.07 + .035 * line - s) / .02, 0, 1); edge = np.clip((np.abs(u - .5) * 2 + .06 * line - .93) / .03, 0, 1); foam = np.clip(foam + edge, 0, 1)[..., None]
fc = ramp(.5 + .5 * line + .3 * big, [(0, "a9dbe8"), (.36, "d6f1f5"), (.60, "fbffff")], .03); save("wave", rgb * (1 - foam) + fc * foam)

# ---- sheets
FOAM = [(0, ("5fb4d2", "9fd8e8", "d9f3f7", "ffffff")), (.5, ("3f93bd", "82c8df", "c4eaf2", "fafeff")), (1, ("5fa9c9", "9fd4e4", "d2eff5", "ffffff"))]
BLUE = [(0, ("14497a", "2a80b3", "63bfdc", "e9fbff")), (.6, ("123f6d", "2373a8", "56b2d4", "dcf6fb")), (1, ("1a5688", "3a90bd", "7ccbe2", "f0fcff"))]
S_ = {"wpuffA": sheet("wpuffA", 0, 3, 56, 1, FOAM), "wpuffB": sheet("wpuffB", 3, 3, 56, 1, FOAM), "wcurlA": sheet("wcurlA", 6, 4, 60, 1, BLUE), "wcurlB": sheet("wcurlB", 8, 4, 60, 1, BLUE)}
# ---- wet ground
y, x = np.mgrid[0:512, 0:512]; X, Y = (x - 255.5) / 256, (y - 255.5) / 256; r = np.hypot(X, Y); n = noise(np.stack([X * 3, Y * 3, X * 0 + 4], -1)); m = noise(np.stack([X * 7, Y * 7, X * 0 + 9], -1)); q = r + .26 * n + .10 * m
a = np.clip((.62 - q) / .03, 0, 1) * .42; glint = np.clip((m - .42) / .05, 0, 1) * np.clip((.5 - q) / .05, 0, 1); save("puddle", ramp(glint, [(0, "14202c"), (.5, "9fc4d4")], .2), np.maximum(a, glint * .6))
json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print(ABOUT)
over = lambda im, bg: im[..., :3] * (im[..., 3:] / 255) + np.array(bg) * (1 - im[..., 3:] / 255)
# ---- a quick look at the shape: flat-shaded, from the front quarter
def look(phase, az, px=520):
    P, N, UV, F = wave(phase); tex = cv2.imread(O + "/wave.png")[..., ::-1].astype(float); ca, sa = np.cos(az), np.sin(az); Q = P.copy(); Q[:, 0], Q[:, 2] = P[:, 0] * ca + P[:, 2] * sa, -P[:, 0] * sa + P[:, 2] * ca
    e = .32; Yv = Q[:, 1] * np.cos(e) - (-Q[:, 2]) * np.sin(e) * -1 * -1; dep = -Q[:, 2] * np.cos(e) + Q[:, 1] * np.sin(e); pt = np.stack([Q[:, 0] * px * .42 + px / 2, px * .72 - Yv * px * .42], -1); im = np.full((px, px, 3), (92., 96, 104))
    for f in F[np.argsort(dep[F].mean(1))]:
        a, b, c = pt[f]; nn = np.cross(np.append(b - a, 0), np.append(c - a, 0))[2]
        if nn > 0: continue
        t = UV[f].mean(0); col = tex[min(H - 1, int(t[1] * H)), min(W - 1, int(t[0] * W))] * (.8 + .25 * N[f].mean(0)[1]); cv2.fillConvexPoly(im, pt[f].round().astype(np.int32), col.clip(0, 255).tolist())
    return im
T = [cv2.resize(over(S_[k], (92, 82, 74)), (520, 520), interpolation=cv2.INTER_AREA) for k in ("wpuffA", "wcurlA")] + [look(0, .5), look(1.57, -.5), look(3.14, 2.6), cv2.resize(cv2.imread(O + "/wave.png")[..., ::-1], (520, 520)).astype(float)]
cv2.imwrite(os.path.join(O, "view.jpg"), np.vstack([np.hstack(T[:3]), np.hstack(T[3:])])[..., ::-1].clip(0, 255).astype(np.uint8))
