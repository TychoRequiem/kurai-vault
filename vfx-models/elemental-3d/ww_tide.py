# RISING TIDE: a rolling wall of water. Wide even front, a crest that curls forward over a hollow face and runs along sideways.
# 21 shapes in order like wave_parts.py (rise0-5, roll0-7 loops, fall0-6) and 2 pictures of 4 moments. python ww_tide.py [mesh] [paint] [view]
import sys, os
E = os.path.dirname(os.path.abspath(__file__)); GO = sys.argv[1:]; sys.argv = ["x"]
wsrc = open(E + r"\wave_parts.py", encoding="utf-8").read().replace("/wave%s.png\" % row(kind, k)", "/tide%s_small.png\" % row(kind, k)"); exec(compile(wsrc, "wave", "exec"))
O = E + r"\ingame\wwsrc\tide"; os.makedirs(O, exist_ok=True); NX, NS = 96, 48
# cross sections (z forward is minus, y up): eleven points from the foot at the back, over the crest, round the lip, into the hollow, to the foot in front
SWELL = np.array([(1.00, 0), (.62, .22), (.30, .60), (.08, .90), (-.10, .98), (-.24, .88), (-.31, .72), (-.36, .54), (-.43, .34), (-.55, .12), (-.74, 0)])
CURL = np.array([(1.00, 0), (.62, .20), (.30, .56), (.02, .90), (-.30, 1.02), (-.66, .90), (-.80, .62), (-.52, .76), (-.24, .50), (-.30, .16), (-.70, 0)])
DOWN = np.array([(1.00, 0), (.62, .12), (.26, .27), (-.12, .42), (-.54, .46), (-.92, .30), (-1.06, .03), (-.96, .08), (-.86, .08), (-.86, .03), (-.92, 0)])
def spline(C, s):
    """C: (..., 11, 2) points, s: (NS+1) places 0..1 -> smooth curve through them"""
    q = s * 10; i = np.clip(np.floor(q).astype(int), 0, 9); f = (q - i)[None, :, None]; g = lambda j: C[:, np.clip(i + j, 0, 10)]
    a, b, c, d = g(-1), g(0), g(1), g(2); return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
def run(X, ph): return np.sin(X * 3.1 - ph), np.sin(X * 6.4 - 2 * ph + 1.1)
def wave(kind, k):
    ph = {"rise": k - 6, "roll": k, "fall": k + 8}[kind] / 8 * TAU; c, sn = np.cos(ph), np.sin(ph); x = np.linspace(-1, 1, NX + 1); s = np.linspace(0, 1, NS + 1)
    up = ss(-1.4, 6, k) if kind == "rise" else 1.0; br = ss(-.4, 5.4, k) if kind == "fall" else 0.0; g1, g2 = run(x, ph)
    n = lambda f, o, g=.6: noise(np.stack([x * f + o, np.full_like(x, c * g + o), np.full_like(x, sn * g)], -1))
    wide = np.clip(1 - np.abs(x) ** 5, 0, 1) ** .55; curl = np.clip(.60 + .34 * g1 + .12 * g2, .1, 1) * (.15 + .85 * wide) * ss(.35, 1, up)
    C = SWELL[None] * (1 - curl[:, None, None]) + CURL[None] * curl[:, None, None]
    own = np.clip(br * 1.25 + .16 * g1 * br * (1 - br) * 4, 0, 1)[:, None, None]; C = C * (1 - own) + DOWN[None] * own
    C[:, 5:8, 0] -= ((.05 * n(8, 5) + .035 * n(17, 9)) * curl)[:, None] * np.array([.6, 1, .5]); C[:, 5:8, 1] -= (.05 * n(11, 31) * curl)[:, None] * np.array([.3, 1, .3])
    P = spline(C, s); Z, Y = P[..., 0], P[..., 1]; X = np.repeat(x[:, None], NS + 1, 1); S = np.repeat(s[None], NX + 1, 0)
    a = TAU * S * 2 - ph; tilt = X + .10 * S
    rip = .020 * noise(np.stack([tilt * 6, np.cos(a) * .5 + 3, np.sin(a) * .5], -1)) + .012 * noise(np.stack([tilt * 15, np.cos(a) * .8 + 9, np.sin(a) * .8], -1)) + .030 * noise(np.stack([X * 2.6, S * 2.2 + c * .3, X * 0 + sn * .3], -1)); rip = rip * ss(0, .08, S) * ss(1, .92, S)
    dz, dy = np.gradient(Z, axis=1), np.gradient(Y, axis=1); m = np.hypot(dz, dy) + 1e-6; Z = Z + rip * dy / m * 1.6; Y = Y - rip * dz / m * 1.6
    tall = (.94 + .05 * g1 + .025 * g2)[:, None] * np.maximum(wide, .02)[:, None]; Y = Y * tall; Z = Z * (.25 + .75 * wide)[:, None] + (.34 * np.abs(x) ** 3 + .035 * np.sin(x * 2.3 + .7))[:, None]
    Y = Y * (.07 + .93 * up); Z = Z * (.70 + .30 * up) + (1 - up) * .1
    if kind == "fall": Y = Y * (1 - .93 * ss(2.4, 6.6, k)); Z = Z - .30 * br
    Y = np.maximum(Y, .003 + .006 * np.sin(np.pi * S)); P = np.stack([X * (1 + .06 * br), Y, Z], -1).reshape(-1, 3); pic, r = row(kind, k); pad = .006
    UV = np.stack([(X + 1) / 2, (r + pad + (1 - 2 * pad) * S) / 4], -1).reshape(-1, 2); i, j = np.meshgrid(np.arange(NX), np.arange(NS), indexing="ij"); a = (i * (NS + 1) + j).ravel(); b = a + NS + 1
    F = np.concatenate([np.stack([a, b, b + 1], 1), np.stack([a, b + 1, a + 1], 1)]); N = normals(P, F)
    if N[(NX // 2) * (NS + 1) + 8, 1] < 0: F = F[:, ::-1]; N = -N
    return P, N, UV, F
if "mesh" in GO:
    ABOUT.clear(); [mesh("t" + name, *wave(name[:4], k)) for name, k, _ in SEQ]; json.dump(ABOUT, open(O + "/about.json", "w")); print("tris", ABOUT["troll0"]["tris"], ABOUT["troll0"])
if "paint" in GO:
    W, H = 2048, 512; yy, xx = np.mgrid[0:H, 0:W]; u, s = (xx + .5) / W, (yy + .5) / H; X = 2 * u - 1
    for pic in range(2):
        out = np.zeros((2048, 2048, 3))
        for r in range(4):
            t = (pic * 4 + r) / 8; ph = t * TAU; g1, g2 = run(X, ph); a = TAU * (s * 2 - t); v = u + .05 * s + .012 * g1
            f = lambda fx, g, o: noise(np.stack([v * fx + o, np.cos(a) * g + o, np.sin(a) * g], -1))
            still = lambda fx, fs, o: noise(np.stack([v * fx + o, s * fs + .35 * np.cos(ph), s * 0 + .35 * np.sin(ph) + o], -1))
            w1 = f(8, .5, 3.); w2 = f(22, .8, 8.); w3 = f(56, 1.2, 15.); big = still(4, 1.4, 4.)
            back = ss(.02, .40, s); front = ss(1.0, .62, s); light = np.where(s < .5, back ** 1.5, .18 + .82 * front ** 1.4)          # light falls through the thin top
            tone = light * .95 + .13 * big + .09 * w1 + .05 * w2
            rgb = ramp(tone, [(0, "123a66"), (.18, "17497c"), (.36, "1d5d94"), (.54, "2a78ab"), (.72, "4a9cc4"), (.90, "86c4da")], .10) * (1 + .10 * w2 + .06 * w3)[..., None]
            # streaks: thin lines of foam drawn out along the curl, long and tapered, few of them low down, more towards the lip
            line = lambda q, wd: ss(wd, wd * .35, np.abs(q)); near_lip = np.exp(-((s - .47) / .20) ** 2)
            st = line(still(13, .8, 21.) + .10 * w3, .022 + .065 * near_lip) * ss(-.02, .30, still(6, 1.7, 33.) + .55 * near_lip) * (.35 + .6 * near_lip); st2 = line(still(27, 1.0, 51.), .02 + .05 * near_lip) * near_lip * .6
            # the lip: foam only where the crest turns over; its lower edge is torn; it is thick where the curl is far
            c0 = .425 + .02 * g1; end = ss(.93, .66, np.abs(X) + .05 * noise(np.stack([s * 9, u * 0 + t, u * 0], -1))); hw = (.072 + .032 * g1 + .012 * g2) * (.15 + .85 * end) - .05 * (1 - end); torn = .040 * w1 + .030 * w2 + .016 * w3 + .03 * big; lip = ss(-.012, .012, hw - np.abs(s - c0 - .05) + np.where(s < c0 + .05, 1.9, 1.0) * torn)
            foot = np.maximum(ss(.012, .0, s - .012 - .018 * w2 - .02 * w1), ss(.968, .982, s + .02 * w2 + .016 * w1)) * ss(-.06, .10, w1 + .4 * w2 + .06) * end
            fo = np.clip(np.maximum.reduce([st, st2, lip, foot * .92]), 0, 1); near = cv2.GaussianBlur(fo, (0, 0), 9); rgb = rgb * (1 - .22 * np.clip(near - fo, 0, 1))[..., None]
            fc = ramp(np.clip(.60 + .42 * w2 + .34 * w3 + .16 * w1 - .30 * (1 - ss(0, .7, near)), 0, 1), [(0, "78aec6"), (.28, "a3cbda"), (.50, "c8e0e7"), (.72, "e2eef1"), (.9, "eff6f7")], .15)
            out[r * 512:r * 512 + 512] = rgb * (1 - fo[..., None]) + fc * fo[..., None]
        save("tide" + "AB"[pic], out.clip(0, 255))
    for q in "AB": cv2.imwrite(O + "/tide%s_small.png" % q, cv2.resize(cv2.imread(O + "/tide%s.png" % q), (1024, 1024), interpolation=cv2.INTER_AREA))
if "view" in GO:
    rows = []
    for yaw in (.35, 1.45, 2.75): rows.append(np.hstack([look(n, k, yaw) for n, k in (("rise", 3), ("roll", 0), ("roll", 3), ("roll", 6), ("fall", 2), ("fall", 4))]))
    v = np.vstack(rows)[..., ::-1].clip(0, 255).astype(np.uint8); cv2.imwrite(O + "/view.jpg", v); print(v.shape)
