# RISING TIDE, second shape (after ww_tide.py): highest in the middle, thin foaming ends that trail behind, a round back, foam over the crest and
# along the whole foot. 21 shapes in order (rise0-5, roll0-7 loops, fall0-6), 2 pictures of 4 moments. python ww_tide2.py [mesh] [paint] [view] [all]
import sys, os
E = os.path.dirname(os.path.abspath(__file__)); GO = sys.argv[1:]; sys.argv = ["x"]
exec(compile(open(E + r"\wave_parts.py", encoding="utf-8").read(), "wave", "exec"))
O = E + r"\ingame\wwsrc\tide2"; os.makedirs(O, exist_ok=True); NX, NS = 104, 52; NP = 12
# cross sections (z forward is minus, y up): a flat rim of foam behind, the round back, the crest (5), the lip (7), the hollow, a flat rim in front
SWELL = np.array([(1.14, 0), (1.00, .030), (.84, .27), (.57, .62), (.22, .89), (-.06, .98), (-.22, .92), (-.32, .76), (-.38, .56), (-.46, .34), (-.58, .13), (-.74, .030), (-.90, 0)])
CURL = np.array([(1.14, 0), (1.00, .030), (.87, .29), (.60, .66), (.20, .95), (-.22, 1.05), (-.60, .95), (-.80, .66), (-.55, .78), (-.27, .52), (-.29, .18), (-.58, .030), (-.84, 0)])
DOWN = np.array([(1.14, 0), (1.00, .028), (.76, .17), (.38, .32), (-.06, .43), (-.50, .47), (-.90, .32), (-1.06, .05), (-.98, .09), (-.90, .09), (-.90, .05), (-1.00, .025), (-1.16, 0)])
def spline(C, s):
    q = s * NP; i = np.clip(np.floor(q).astype(int), 0, NP - 1); f = (q - i)[None, :, None]; g = lambda j: C[:, np.clip(i + j, 0, NP)]
    a, b, c, d = g(-1), g(0), g(1), g(2); return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
def run(X, ph): return np.sin(X * 3.1 - ph), np.sin(X * 6.4 - 2 * ph + 1.1)
def wave(kind, k):
    ph = {"rise": k - 6, "roll": k, "fall": k + 8}[kind] / 8 * TAU; c, sn = np.cos(ph), np.sin(ph); x = np.linspace(-1, 1, NX + 1); s = np.linspace(0, 1, NS + 1)
    up = ss(-1.4, 6, k) if kind == "rise" else 1.0; br = ss(-.4, 5.4, k) if kind == "fall" else 0.0; g1, g2 = run(x, ph)
    n = lambda f, o, g=.6: noise(np.stack([x * f + o, np.full_like(x, c * g + o), np.full_like(x, sn * g)], -1))
    m = np.abs(x); m_ = np.abs(x + .07 * (1 - x * x)) / .93; dome = .93 * np.clip(1 - m_ ** 2.7, 0, 1) ** .84; dome = np.sqrt(dome ** 2 + (.15 * np.clip(1 - m ** 5, 0, 1)) ** 2); dome = dome * (1 + (.045 * n(1.9, 7) + .035 * n(5.5, 17)) * ss(1, .5, m) - .05 * m)      # the line of the crest from behind
    curl = np.clip(.66 + .28 * g1 + .10 * g2, .1, 1) * ss(.10, .75, dome) * ss(.35, 1, up)
    C = SWELL[None] * (1 - curl[:, None, None]) + CURL[None] * curl[:, None, None]
    own = np.clip(br * 1.25 + .16 * g1 * br * (1 - br) * 4, 0, 1)[:, None, None]; C = C * (1 - own) + DOWN[None] * own
    C[:, 6:9, 0] -= ((.05 * n(8, 5) + .035 * n(17, 9)) * curl)[:, None] * np.array([.6, 1, .5]); C[:, 6:9, 1] -= (.05 * n(11, 31) * curl)[:, None] * np.array([.3, 1, .3])
    C[:, 0, 0] += .13 * n(5, 41) + .08 * n(13, 47); C[:, 1, 0] += .05 * n(5, 41); C[:, 12, 0] -= .10 * n(6, 53) + .07 * n(14, 59); C[:, 11, 0] -= .04 * n(6, 53)                             # the rims of foam run out in tongues
    P = spline(C, s); Z, Y = P[..., 0], P[..., 1]; X = np.repeat(x[:, None], NS + 1, 1); S = np.repeat(s[None], NX + 1, 0)
    a = TAU * S * 2 - ph; tilt = X + .10 * S
    rip = .022 * noise(np.stack([tilt * 6, np.cos(a) * .5 + 3, np.sin(a) * .5], -1)) + .013 * noise(np.stack([tilt * 15, np.cos(a) * .8 + 9, np.sin(a) * .8], -1)) + .034 * noise(np.stack([X * 2.6, S * 2.2 + c * .3, X * 0 + sn * .3], -1)); rip = rip * ss(.07, .16, S) * ss(.94, .86, S)
    dz, dy = np.gradient(Z, axis=1), np.gradient(Y, axis=1); w = np.hypot(dz, dy) + 1e-6; Z = Z + rip * dy / w * 1.6; Y = Y - rip * dz / w * 1.6
    Y = Y * (np.maximum(dome, .0) * (.97 + .03 * g1))[:, None]; deep = (.10 + .90 * np.clip(dome, 0, 1) ** .62)
    Z = Z * deep[:, None] + (.40 * m ** 2.4 + .035 * np.sin(x * 2.3 + .7))[:, None]
    Y = Y * (.09 + .91 * up); Z = Z * (.72 + .28 * up) + (1 - up) * .1
    if kind == "fall": Y = Y * (1 - .93 * ss(2.4, 6.6, k)); Z = Z - .30 * br
    Y = np.maximum(Y, .004 + .010 * np.sin(np.pi * S)); P = np.stack([X * (1.14 + .06 * br), Y, Z], -1).reshape(-1, 3); pic, r = row(kind, k); pad = .006
    UV = np.stack([(X + 1) / 2, (r + pad + (1 - 2 * pad) * S) / 4], -1).reshape(-1, 2); i, j = np.meshgrid(np.arange(NX), np.arange(NS), indexing="ij"); a = (i * (NS + 1) + j).ravel(); b = a + NS + 1
    F = np.concatenate([np.stack([a, b, b + 1], 1), np.stack([a, b + 1, a + 1], 1)]); N = normals(P, F)
    if N[(NX // 2) * (NS + 1) + 14, 1] < 0: F = F[:, ::-1]; N = -N
    return P, N, UV, F
if "mesh" in GO:
    ABOUT.clear(); [mesh("t" + name, *wave(name[:4], k)) for name, k, _ in SEQ]; json.dump(ABOUT, open(O + "/about.json", "w")); print("tris", ABOUT["troll0"]["tris"], ABOUT["troll0"])
if "paint" in GO:
    W, H = 2048, 512; yy, xx = np.mgrid[0:H, 0:W]; u, s = (xx + .5) / W, (yy + .5) / H; X = 2 * u - 1
    for pic in range(2 if "all" in GO else 1):
        out = np.zeros((2048, 2048, 3))
        for r in range(4):
            t = (pic * 4 + r) / 8; ph = t * TAU; g1, g2 = run(X, ph); a = TAU * (s * 2 - t); v = u + .05 * s + .012 * g1
            f = lambda fx, g, o: noise(np.stack([v * fx + o, np.cos(a) * g + o, np.sin(a) * g], -1))
            still = lambda fx, fs, o: noise(np.stack([v * fx + o, s * fs + .35 * np.cos(ph), s * 0 + .35 * np.sin(ph) + o], -1))
            w1 = f(8, .5, 3.); w2 = f(22, .8, 8.); w3 = f(56, 1.2, 15.); big = still(4, 1.4, 4.)
            back = ss(.06, .42, s); front = ss(.96, .62, s); light = np.where(s < .5, back ** 1.0, .18 + .82 * front ** 1.4)
            tone = light * .95 + .13 * big + .09 * w1 + .05 * w2
            rgb = ramp(tone, [(0, "0c2f63"), (.18, "0f3d7c"), (.36, "134f98"), (.54, "1b69b2"), (.72, "3590cb"), (.90, "78bfdf")], .10) * (1 + .10 * w2 + .06 * w3)[..., None]
            line = lambda q, wd: ss(wd, wd * .35, np.abs(q)); near_lip = np.exp(-((s - .46) / .20) ** 2); rimmed = ss(.80, 1.0, np.abs(X) + .10 * w1 + .06 * w2)
            st = line(still(13, .8, 21.) + .10 * w3, .022 + .065 * near_lip) * ss(-.02, .30, still(6, 1.7, 33.) + .55 * near_lip) * (.35 + .6 * near_lip); st2 = line(still(27, 1.0, 51.), .02 + .05 * near_lip) * near_lip * .6
            # foam over the crest: solid at the lip, on the back it runs down in torn fingers of different length
            top = .372 - .105 * np.abs(np.clip(1.8 * still(4.2, .25, 61.), -1, 1)) ** .7 - .045 * np.abs(np.clip(2 * still(12, .3, 67.), -1, 1)) + .012 * still(24, 5., 111.); low = .600 + .03 * g1 + .030 * w1 + .020 * w2
            side = ss(.18, .70, np.abs(X)); top = top + .050 * side; low = low - .062 * side                      # seen from the side the band of foam is narrow: blue back below it
            lip = ss(-.010, .012, s - top) * ss(.012, -.010, s - low); arcs = np.zeros_like(s)
            # four lines of foam over the back, each its own length: they start thin low at the side, are drawn up along with the water and run out before the crest
            for xa, xb, sa, sb, th, o in ((-.97, -.02, .125, .330, .0200, 91.), (-.62, .55, .092, .285, .0150, 95.), (.10, .93, .088, .215, .0120, 99.)):
                p = np.clip((X - xa) / (xb - xa), 0, 1); sway = .5 - .5 * np.cos(np.pi * p); mid = sa + (sb - sa) * (.55 * sway + .45 * p ** 2.2) + (.050 * still(2.2, .10, o) + .016 * still(6, .2, o + 2)) * np.sin(np.pi * p)
                full = th * np.sin(np.pi * np.clip(p ** .8, 0, 1)) ** .9 * np.clip(.80 + .9 * still(3.4, .15, o + 5), .25, 1.5)
                arcs = np.maximum(arcs, ss(full, full * .10 - .0005, np.abs(s - mid) + .004 * np.abs(w2)) * (full > .0012))
            calm = np.where(s > .5, ss(.70, .60, s), .25 + .75 * ss(.30, .40, s)); st = st * calm; st2 = st2 * calm
            holes = ss(.04, .20, np.abs(still(8, 3.6, 71.)) + .30 * np.clip(1 - np.abs(s - .47) / .12, 0, 1) + .05 * w3); lip = lip * (.35 + .65 * holes) * (1 - .55 * side * ss(.0, .35, still(5, 1.6, 171.)))
            # the foot: a broken line of foam behind and in front; the ends: foam all over
            tb = .060 + .030 * w1 + .024 * w2 + .012 * w3; tf = .932 - .026 * w1 - .022 * w2 - .012 * w3; foot = np.maximum(ss(.008, -.008, s - tb), ss(-.008, .008, s - tf)) * ss(-.42, -.18, w1 + .7 * w2 + .5 * rimmed)
            ends = rimmed * ss(-.20, .12, w2 + .7 * w3 + 1.1 * rimmed - .55)
            fo = np.clip(np.maximum.reduce([st * .8, st2 * .8, lip, arcs * .92, foot * .95, ends * .9]), 0, 1); near = cv2.GaussianBlur(fo, (0, 0), 9); rgb = rgb * (1 - .22 * np.clip(near - fo, 0, 1))[..., None]
            fc = ramp(np.clip(.56 + .42 * w2 + .30 * w3 + .20 * w1 + .10 * big - .30 * (1 - ss(0, .7, near)), 0, 1), [(0, "62a2c8"), (.28, "8dbfd8"), (.50, "b3d5e3"), (.72, "d0e4eb"), (.9, "e4eff2")], .15)
            out[r * 512:r * 512 + 512] = rgb * (1 - fo[..., None]) + fc * fo[..., None]
        save("tide" + "AB"[pic], out.clip(0, 255)); cv2.imwrite(O + "/tide%s_small.png" % "AB"[pic], cv2.resize(cv2.imread(O + "/tide%s.png" % "AB"[pic]), (1024, 1024), interpolation=cv2.INTER_AREA))
if "view" in GO:                                                                                    # 16 x 9 x 6.7 studs, seen as in the game: behind the caster, from the side, from the front
    sys.path.append(os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu\.renderlibs")); import moderngl as gl
    g = gl.create_standalone_context(); pr = g.program(vertex_shader="#version 330\nin vec3 p,n;in vec2 t;uniform mat4 M;out vec3 N;out vec2 T;void main(){N=n;T=t;gl_Position=M*vec4(p,1);}",
        fragment_shader="#version 330\nin vec3 N;in vec2 T;uniform sampler2D x;uniform float soil;out vec4 c;void main(){float l=.62+.42*max(0.,dot(normalize(N),normalize(vec3(.45,.75,.48))));c=vec4(mix(texture(x,T).rgb*l,vec3(.23,.15,.12),soil),1);}")
    def cam(eye, at, fov=70, asp=16 / 9):
        eye, at = np.array(eye, float), np.array(at, float); fw = at - eye; fw /= np.linalg.norm(fw); rt = np.cross(fw, (0, 1, 0)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw); V = np.eye(4); V[0, :3], V[1, :3], V[2, :3] = rt, up, -fw; V[:3, 3] = -V[:3, :3] @ eye
        q = 1 / np.tan(np.radians(fov) / 2); a, b = .3, 400; Pm = np.array([[q / asp, 0, 0, 0], [0, q, 0, 0], [0, 0, -(b + a) / (b - a), -2 * a * b / (b - a)], [0, 0, -1, 0]]); return Pm @ V
    def shot(kind, k, eye, at, w=960, h=540):
        P, N, UV, F = wave(kind, k); P = P * np.array([8, 9, 6.66]); im = cv2.imread(O + "/tide%s.png" % row(kind, k)[0])[..., ::-1]; tx = g.texture((im.shape[1], im.shape[0]), 3, im.copy().tobytes()); tx.build_mipmaps(); tx.use(0)
        fb = g.framebuffer([g.texture((w * 2, h * 2), 3)], g.depth_renderbuffer((w * 2, h * 2))); fb.use(); fb.clear(.52, .72, .88); g.enable(gl.DEPTH_TEST | gl.CULL_FACE); pr["M"].write(cam(eye, at).T.astype("f4").tobytes())
        G = np.array([[-200, 0, -200], [-200, 0, 200], [200, 0, 200], [-200, 0, -200], [200, 0, 200], [200, 0, -200]], float); V = np.concatenate([G, G * 0 + [0, 1, 0], G[:, :2] * 0], 1).astype("f4"); pr["soil"].value = 1; g.vertex_array(pr, [(g.buffer(V.tobytes()), "3f 3f 2f", "p", "n", "t")]).render()
        V = np.concatenate([P, N, UV], 1)[F.ravel()].astype("f4"); pr["soil"].value = 0; g.vertex_array(pr, [(g.buffer(V.tobytes()), "3f 3f 2f", "p", "n", "t")]).render()
        return cv2.resize(np.frombuffer(fb.read(), np.uint8).reshape(h * 2, w * 2, 3)[::-1], (w, h), interpolation=cv2.INTER_AREA)
    BEHIND, SIDE_, QUART = ((2.5, 8, 24), (0, 4, -6)), ((21, 7, -1), (0, 4, -1)), ((14, 7, -17), (0, 4, 0))
    if "all" in GO: rows = [np.hstack([shot(n, k, *v, 480, 270) for n, k in (("rise", 1), ("rise", 3), ("roll", 0), ("roll", 3), ("roll", 6), ("fall", 2), ("fall", 4))]) for v in (BEHIND, SIDE_, QUART)]
    else: rows = [np.hstack([shot("roll", 0, *BEHIND), shot("roll", 0, *SIDE_)]), np.hstack([shot("roll", 2, *BEHIND), shot("roll", 2, *QUART)])]
    v = np.vstack(rows)[..., ::-1]; cv2.imwrite(O + "/view.jpg", v); print(v.shape)