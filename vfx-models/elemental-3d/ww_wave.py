# THE WAVE repainted in the look of the water ball: clear deep blue, broad white strands that run up the face, a thick soft crest and foot of foam.
# python ww_wave.py  -> ingame/wwsrc/waveA.png, waveB.png + view.jpg   (shapes stay those of wave_parts.py)
import sys, os
E = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["x"]
wsrc = open(E + r"\wave_parts.py", encoding="utf-8").read(); exec(compile(wsrc.replace("/wave%s.png\" % row(kind, k)", "/wave%s_small.png\" % row(kind, k)"), "wave", "exec"))
O = E + r"\ingame\wwsrc"; W, H = 2048, 512; yy, xx = np.mgrid[0:H, 0:W]; u, s = (xx + .5) / W, (yy + .5) / H
for pic in range(2):
    out = np.zeros((2048, 2048, 3))
    for r in range(4):
        t = (pic * 4 + r) / 8; a = TAU * (s * 2 - t); f = lambda fx, g, o: noise(np.stack([u * fx + o, np.cos(a) * g + o, np.sin(a) * g], -1))
        w1 = f(7, .75, 3.); w2 = f(17, 1.1, 8.); w3 = f(40, 1.5, 15.); big = noise(np.stack([u * 5, s * 1.2, u * 0 + 4], -1))
        deep = s * .98 + .16 * big + .10 * w1
        rgb = ramp(deep, [(0, "0a4a9c"), (.22, "0d5cb0"), (.42, "1275c4"), (.60, "1c96da"), (.78, "45bdea"), (.94, "a8e8f8")], .09) * (1 + .13 * w2 + .07 * w3)[..., None]
        # broad strands: they run up the face, split and join, wider towards the crest
        ph = u * 40 + 3.4 * w1 + .9 * w2 + 1.6 * s; band = np.sin(ph) + .34 * w3 + .5 * big; room = ss(.10, .30, s)
        st = ss(.94 - .55 * s, 1.10 - .50 * s, band) * room * ss(-.25, .15, w1 + .7 * big + .55 * (s - .35))
        thin = ss(.040, .010, np.abs(w2 + .35 * w3)) * ss(-.05, .2, big + .3 * w1) * .34 * room
        wav = .13 * w1 + .060 * w2 + .030 * w3; crest = np.maximum(ss(.74, .80, s + wav), ss(.455, .50, s + .55 * wav + .03 * big) * ss(.66, .60, s - .9 * wav - .05 * np.sin(ph * .5)))
        x1 = u * 19 + 1.3 * w1; x2 = u * 31 + 1.0 * w1 + .4; bub = lambda q: np.sqrt(np.clip(1 - (2 * (q - np.floor(q)) - 1) ** 2, 0, 1)); foot = ss(.010, -.010, s - (.012 + .034 * np.maximum(bub(x1), .8 * bub(x2)) + .018 * w2))
        fo = np.clip(np.maximum(np.maximum(st * .96, thin), np.maximum(crest, foot)), 0, 1); near = cv2.GaussianBlur(fo, (0, 0), 9); rgb = rgb * (1 - .30 * np.clip(near - fo, 0, 1))[..., None]
        fc = ramp(np.clip(.60 + .34 * w2 + .30 * w3 - .30 * (1 - ss(.0, .7, near)), 0, 1), [(0, "7cc6e6"), (.30, "c4ecf8"), (.55, "eefaff"), (.8, "ffffff")], .16)
        out[r * 512:r * 512 + 512] = rgb * (1 - fo[..., None]) + fc * fo[..., None]
    save("wave" + "AB"[pic], out.clip(0, 255))
for q in "AB": cv2.imwrite(O + "/wave%s_small.png" % q, cv2.resize(cv2.imread(O + "/wave%s.png" % q), (1024, 1024), interpolation=cv2.INTER_AREA))
A = [look("rise", 1, .55), look("rise", 4, .55), look("roll", 0, .55), look("roll", 3, .55), look("roll", 5, .55)]; B = [look("fall", 1, .55), look("fall", 3, .55), look("fall", 5, .55), look("roll", 0, 2.7), look("roll", 0, 1.35)]
cv2.imwrite(os.path.join(O, "waveview.jpg"), np.vstack([np.hstack(A), np.hstack(B)])[..., ::-1].clip(0, 255).astype(np.uint8))

