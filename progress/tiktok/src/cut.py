"""Cuts the TikToks from progress/tiktok/bank (1080x1920, 30 fps, no text in it). The texts lie in EDITS below, separate from the pictures: change a line, run again.
cut.py            all videos       cut.py 2 6        only numbers 2 and 6       cut.py look 2     only the look sheet (scratch look-2.jpg), quick
Clean stretches: 2_pov_run 1.34 to 2.85 (people before and after), B_street_dawn from 1.4, 3_run_one 0.3 to 2.7, H_shrine from 1.2, I_forest_night from 1.4.
A shot: (clip, second it starts in the clip, length in beats, speed, [(zoom, x 0..1, y 0..1)]). One beat = 18 frames = 0.6 s. A text: (from beat, to beat, [lines], height of the middle, size)."""
import sys, os, subprocess, wave, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
R = r'C:\Users\matvo\Documents\Claude Game'; O = R + r'\progress\tiktok'; BANK = O + r'\bank'; S = os.path.expandvars(r'%TEMP%\claude\s\495601763662\scratchpad')
W, H, FPS, BEAT = 1080, 1920, 30, 18
FONT = R + r'\branding\fonts\AccanthisADFStd-Regular.otf'; SR = 48000
LOW = 1370
END = ['Kurai: The Return']
DEAL = ['Invite 5 people.', 'Get wave 0 access.']
BIO = ['Discord in bio']
def title(a, b, sub='closed testing now', y=1330): return [(a, b, END, y, 118), (a + .5, b, [sub], y + 115, 76)]
def deal(a, b, y=1300): return [(a, b, DEAL, y, 112), (a + .7, b, BIO, y + 165, 78)]
LARP = [('2_pov_run', 1.36, 3, .82), ('D_roofs_gold', 2.1, 3, 1), ('V_fire_away', 1.0, 3, 1), ('E_follow', .4, 4, 1), ('A_street_night', 1.7, 4, 1)]
def larp(who): return dict(shots=LARP, texts=[(0, 5.7, ['Have you always', 'wanted to larp'] + who, 1320, 126), (6.2, 12.7, ['Here is a whole village', 'to do it in.'], LOW, 104)] + title(13.3, 17), pulse=1)
EDITS = {
 '1': ('the-village', dict(pulse=1, shots=[('D_roofs_gold', 1.7, 4, 1), ('B_street_dawn', 1.42, 4, 1), ('K_canal', .5, 3, 1), ('E_follow', 1.2, 3, 1), ('H_shrine', 1.5, 3, 1), ('A_street_night', 1.2, 4, 1), ('I_forest_night', 2.2, 3, 1), ('W_bolt', 1.25, 3, 1), ('F_gate_dusk', .9, 5, 1)],
      texts=[(0, 3.8, ['Welcome home,', 'shinobi.'], LOW, 132)] + title(27.5, 32))),
 '2': ('invite-5', dict(pulse=0, shots=[('G_lantern_close', .4, 4, 1), ('F_gate_dusk', .75, 10, .55)], texts=[(0, 3.9, ['Wave 0 is open.'], LOW, 126), (4.3, 9.2, ['Invite 5 people', 'to our Discord.'], LOW, 118), (9.7, 14, ["You're in."], LOW - 50, 160), (10.5, 14, BIO, LOW + 85, 80)])),
 '3': ('bring-your-squad', dict(pulse=1, shots=[('P_squad_front', .3, 5, 1), ('N_road_squad', 1.4, 4, 1, (1.34, .5, .40)), ('R_squad_back', .9, 4, 1), ('G_lantern_close', .3, 6, 1)],
      texts=[(0, 4.7, ['Bring your', 'squad.'], 1390, 156), (5.2, 8.8, ['You need', 'five others.'], 1330, 116), (9.2, 12.8, ['Walk in together.'], 1430, 110)] + deal(13.3, 19))),
 '4': ('you-start-as-nobody', dict(pulse=0, shots=[('Q_alone', .2, 5, 1), ('I_forest_night', 1.4, 4.5, 1), ('R_squad_back', 1.2, 5, 1), ('P_squad_front', .6, 6, 1)],
      texts=[(0, 4.8, ['You start', 'as nobody.'], 1390, 164), (5.3, 9.3, ['What you become', 'is up to you.'], LOW, 108), (9.9, 14.3, ["You don't have to", 'go alone.'], 1410, 108)] + deal(14.8, 20.5, 1310))),
 '5': ('what-testers-do', dict(pulse=1, shots=[('H_shrine', 1.25, 4, 1), ('E_follow', .8, 4, 1), ('X_wall', .75, 4, 1), ('B_street_dawn', 1.42, 3, 1), ('D_roofs_gold', 1.75, 4, 1), ('U_fire_front', .6, 5, 1)],
      texts=[(0, 3.8, ['What do', 'testers do?'], LOW, 160), (4.2, 7.8, ['Walk it first.'], 1410, 116), (8.2, 11.8, ['Break it.'], LOW, 124), (12.2, 14.8, ['Tell us.'], LOW, 124), (15.1, 18.9, ['What you say', 'shapes the game.'], LOW, 108), (19.3, 24, ['Closed testing now'], 1370, 112), (20, 24, BIO, 1480, 78)])),
 '6': ('five-lanterns', dict(pulse=0, lamps=(.5, 1.4, 2.3, 3.2, 4.1), shots=[('S_five', .5, 12, 1), ('F_gate_dusk', .65, 6, 1)],
      texts=[(0, 4.4, ['Five friends.'], 470, 160), (8.4, 11.7, ['One way in.'], 470, 128), (12.3, 18, ['Wave 0'], 1230, 156), (12.9, 18, ['Invite 5 people. Get in.'], 1355, 88), (13.5, 18, BIO, 1465, 74)])),
 '7': ('three-jutsu', dict(pulse=2, shots=[('U_fire_front', 1.35, 3, 1), ('W_bolt', 1.12, 3, 1), ('X_wall', .95, 3, 1), ('V_fire_away', 1.5, 2, 1), ('W_bolt', 1.5, 1, 1), ('U_fire_front', 1.65, 1, 1), ('X_wall', 1.25, 1, 1), ('A_street_night', 1.0, 5, 1)],
      texts=[(0, 2.8, ['Fireball'], 1400, 160), (3, 5.8, ['Thunderbolt'], 1440, 156), (6, 8.8, ['Earth Wall'], 1430, 160)] + title(14.4, 19))),
 '8a': ('larp-naruto', larp(['being in naruto?'])),
 '8b': ('larp-ninja-anime', larp(['being in a', 'ninja anime?'])),
 '9': ('first-morning', dict(pulse=0, shots=[('1_pov_walk', .2, 5, 1), ('K_canal', .8, 3, 1), ('B_street_dawn', 1.42, 4, 1), ('C_root_dawn', .6, 6, 1)],
      texts=[(0, 4.8, ['POV: your', 'first morning', 'in the village'], 1340, 124), (8.2, 11.8, ['Everybody is', 'already up.'], 1390, 108)] + title(13.4, 18))),
 '10': ('arms-behind-your-back', dict(pulse=1, shots=[('3_run_one', .3, 4, 1), ('2_pov_run', 1.36, 3, .82), ('4_run_squad', .5, 5, 1), ('R_squad_back', 1.2, 5, 1)],
      texts=[(0, 6.7, ['POV: you spent', 'your childhood', 'running with your', 'arms behind your back'], 1310, 106), (7.2, 11.8, ['It was training.'], 1400, 120)] + title(12.4, 17, y=1370))),
 '11': ('ninja-squad', dict(pulse=1, shots=[('4_run_squad', 1.3, 4, 1), ('N_road_squad', 1.8, 3, 1, (1.34, .5, .40)), ('X_wall', .85, 4, 1), ('V_fire_away', .95, 3, 1), ('P_squad_front', 1.2, 5, 1)],
      texts=[(0, 3.9, ['You and your', 'friends as a', 'ninja squad'], 1330, 130), (4.2, 6.8, ['One has a plan.'], 1350, 108), (7.2, 10.8, ['One is a wall.'], LOW, 108), (11.1, 13.9, ['One sets things', 'on fire.'], LOW, 108)] + deal(14.4, 19, 1310))),
}
# colour: (exposure, contrast, saturation, tint r g b)
GRADE = {k: (1.06, .14, .90, (1.0, 1.0, 1.0)) for k in 'A F G P Q I S U V W'.split()}
GRADE.update({'U': (.84, .10, .9, (1, 1, 1)), 'Q': (1.45, .12, .85, (1, 1, 1)), 'S': (1.2, .1, .82, (1, 1, 1)), '4': (1.38, .02, .84, (1.02, 1, .97)), '3': (1.14, .1, .84, (1.02, 1, .97)), '2': (1.16, .1, .84, (1.02, 1, .97)), 'E': (1.24, .1, .88, (1.02, 1, .97)), 'R': (1.2, .06, .92, (1.02, 1, .97)), 'H': (1.35, .06, .9, (1.02, 1, .98)), 'X': (.92, .1, .86, (1, .99, .95)), 'W': (1.12, .14, .95, (1, 1, 1)), 'K': (.94, .1, .82, (1.03, 1, .96)), 'N': (1.22, .06, .86, (1.02, 1, .97)), 'C': (.97, .16, .95, (1.01, 1, .98)), 'B': (1.02, .14, .95, (1.01, 1, .98)), 'I': (1.12, .12, .9, (1, 1, 1))})
DAY = (1.04, .12, .88, (1.02, 1, .97))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1 - .24 * np.clip(((xx / W - .5) ** 2 * 1.6 + (yy / H - .5) ** 2 * 2.0) / .9, 0, 1) ** 1.2)[..., None]
FLOOR = (1 - .14 * np.clip((yy - 1000) / 900, 0, 1))[..., None]        # a little calmer below, where words and TikTok's own text lie
def curve(g):
    x = np.linspace(0, 1, 256); out = np.zeros((256, 1, 3), np.uint8)
    for c in range(3):
        y = np.clip(x * g[0] * g[3][c], 0, 1.4); y = np.where(y > .82, .82 + (1 - np.exp(-(y - .82) / .18)) * .18, y); s = y * y * (3 - 2 * y); y = y * (1 - g[1]) + s * g[1]; out[:, 0, 2 - c] = np.clip(y * 255 + .5, 0, 255)
    return out
def grade(a, key):
    g = GRADE.get(key, DAY); a = cv2.LUT(a, curve(g)).astype(np.float32)
    if key == 'X':                                                      # the thin white streaks of the wall's dust: dust colour instead of glaring white
        u = cv2.resize(np.clip(a, 0, 255).astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_AREA); m = cv2.dilate((u.min(2) > 172).astype(np.uint8) * 255, np.ones((7, 7), np.uint8)); m[:350] = 0
        if m.any(): v = cv2.resize(cv2.inpaint(u, m, 6, cv2.INPAINT_TELEA), (W, H)).astype(np.float32); m = cv2.GaussianBlur(cv2.resize(m, (W, H)), (0, 0), 4)[..., None].astype(np.float32) / 255 * .85; a = a * (1 - m) + v * m
    if key == '4': a = a + 26 * np.exp(-a.mean(2, keepdims=True) / 38) * (a / (a.mean(2, keepdims=True) + 8))      # faces and dark clothes a little lighter
    l = a @ np.array((.114, .587, .299), np.float32); a = l[..., None] + (a - l[..., None]) * g[2]
    s = cv2.resize(a, (W // 8, H // 8), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(s - 150, 0, 255), (0, 0), 7); a = a + cv2.resize(b, (W, H)) * .28
    return np.clip(a * VIG * FLOOR, 0, 255)
# the leaf sign on the tower and over the gate: no signs in the videos (owner). Where it stands in a picture follows from the camera of the shot (points, look, view, seconds; as in rig.luau)
CAM = {'A': ([(1.5, 301.6, 24240), (0, 303.4, 24206)], [(0, 309, 24130)], 44, 4.3), 'B': ([(-15.5, 303.4, 24248), (-7.5, 303.4, 24246)], [(2, 307, 24150)], 46, 4.3), 'C': ([(-3, 302.5, 24136), (-1, 303.5, 24100)], [(0, 326, 24030), (0, 318, 24000)], 60, 4.3),
 'E': ([(3.6, 305, 24252), (2.6, 304.8, 24223)], [(.4, 304, 24230), (0, 304, 24199)], 42, 4.3), 'F': ([(4, 302.2, 24318), (0, 303, 24282)], [(0, 306, 24200)], 46, 4.3), 'N': ([(3, 304.6, 24449), (2, 305, 24436)], [(0, 313, 24340)], 46, 4.3),
 'Q': ([(-2.4, 302.2, 24242), (-1, 302.8, 24226)], [(0, 305, 24180)], 44, 4.3), 'R': ([(1, 302.4, 24150), (0, 303.6, 24122)], [(0, 315, 24060), (0, 313, 24040)], 58, 4.3), 'S': ([(0, 312.5, 24248), (0, 310.5, 24241)], [(0, 303.2, 24208), (0, 304.2, 24203)], 48, 8),
 'U': ([(3.4, 301.9, 24199), (2.8, 302.2, 24196)], [(-.5, 304.2, 24176)], 46, 3.8), 'V': ([(5.2, 302.8, 24241), (4.8, 303, 24238.5)], [(.6, 304.6, 24196)], 50, 4.2), 'W': ([(4.6, 302, 24108), (3.8, 302.2, 24104.5)], [(-.8, 312, 24062)], 62, 4.3),
 'X': ([(5.5, 302, 24244), (4.6, 302.4, 24240.5)], [(.5, 306, 24206)], 52, 4.2), '1': ([(1, 304.9, 24262), (-.6, 304.9, 24238)], [(2, 307, 24200), (-1, 308, 24170)], 64, 4.3),
 '2': ([(1.5, 304.6, 24250), (-2, 304.6, 24215), (1.5, 304.7, 24176), (0, 304.6, 24138)], [(0, 306, 24200), (0, 306, 24170), (0, 307, 24120), (0, 312, 24060)], 74, 4)}
def along(p, k):
    p = [np.array(x, float) for x in p]
    if len(p) == 1: return p[0]
    x = min(max(k, 0), 1) * (len(p) - 1); i = min(int(x), len(p) - 2); u = x - i; b, c = p[i], p[i + 1]; a = p[i - 1] if i else b * 2 - c; d = p[i + 2] if i + 2 < len(p) else c * 2 - b
    return .5 * (b * 2 + (c - a) * u + (a * 2 - b * 5 + c * 4 - d) * u * u + (b * 3 - a - c * 3 + d) * u ** 3)
def nosign(a, key, frame):
    if key not in CAM: return a
    p, l, fov, dur = CAM[key]; k = frame / FPS / dur; e = along(p, k); f = along(l, k) - e; f /= np.linalg.norm(f); r = np.cross(f, (0, 1, 0)); r /= np.linalg.norm(r); u = np.cross(r, f); a = a.copy()
    for P, size, op in ((np.array((-.5, 362.5, 23760)), 6.6, cv2.MORPH_CLOSE), (np.array((.4, 323.5, 24264)), 2.4, cv2.MORPH_OPEN)):
        q = P - e; z = q @ f
        if z < 6: continue
        s = 975.6 / np.tan(np.radians(fov) / 2) / z; x, y, rad = int(543.4 + q @ r * s), int(990.5 - q @ u * s), int(size * s); m = rad + 26; x0, x1, y0, y1 = max(0, x - m), min(W, x + m), max(0, y - m), min(H, y + m)
        if x1 - x0 < 8 or y1 - y0 < 8: continue
        c = a[y0:y1, x0:x1]; n = max(9, int(rad * .5)) | 1; v = cv2.GaussianBlur(cv2.morphologyEx(c, op, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))), (0, 0), 3)
        g = np.clip((rad + 4 - np.hypot(xx[y0:y1, x0:x1] - x, yy[y0:y1, x0:x1] - y)) / 8, 0, 1)[..., None]; a[y0:y1, x0:x1] = (c * (1 - g) + v * g).astype(np.uint8)
    return a
CACHE = {}
def clip(n):
    if n not in CACHE:
        if len(CACHE) > 2: CACHE.pop(next(iter(CACHE)))
        c = cv2.VideoCapture(BANK + '\\' + n + '.mp4'); f = []
        while True:
            ok, a = c.read()
            if not ok: break
            f.append(a)
        CACHE[n] = f
    return CACHE[n]
flow = cv2.DISOpticalFlow_create(2)
def between(A, B, t):
    if t < .02: return A
    s = [cv2.cvtColor(cv2.resize(x, (W // 2, H // 2)), 6) for x in (A, B)]; F, G = (cv2.resize(flow.calc(p, q, None), (W, H)) * 2 for p, q in (s, s[::-1]))
    return cv2.addWeighted(cv2.remap(A, xx - t * F[..., 0], yy - t * F[..., 1], 1, borderMode=1), 1 - t, cv2.remap(B, xx - (1 - t) * G[..., 0], yy - (1 - t) * G[..., 1], 1, borderMode=1), t, 0)
def words(lines, y, size):
    im = Image.new('L', (W, H)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, size)
    while max(d.textlength(l, font=f) for l in lines) > 800: size -= 2; f = ImageFont.truetype(FONT, size)
    for i, l in enumerate(lines): d.text((W / 2, y + (i - (len(lines) - 1) / 2) * size * 1.1), l, font=f, fill=255, anchor='mm', stroke_width=1)
    a = np.asarray(im, np.float32) / 255; near = cv2.GaussianBlur(a, (0, 0), 6); far = cv2.resize(cv2.GaussianBlur(cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 11), (W, H))
    return a[..., None], np.clip(near * 1.1 + far * 2.6, 0, .84)[..., None]
def frames(e, only=None):
    n = 0; tx = [(round(a * BEAT), round(b * BEAT), words(l, y, s)) for a, b, l, y, s in e['texts']]
    for name, t0, beats, speed, *crop in e['shots']:
        f = clip(name); m = round(beats * BEAT); last = t0 * FPS + (m - 1) * speed; assert last <= len(f) - 1 + .01, (name, 'too short', len(f), last)
        for i in range(m):
            if only is None or n in only:
                p = t0 * FPS + i * speed; k = min(int(p), len(f) - 1); a = f[k] if speed == 1 else between(f[k], f[min(k + 1, len(f) - 1)], p - k); a = nosign(a, name[0], p)
                if crop: z, cx, cy = crop[0]; w, h = W / z, H / z; a = cv2.warpAffine(a, np.array([[z, 0, -(W - w) * cx * z], [0, z, -(H - h) * cy * z]], np.float32), (W, H), flags=cv2.INTER_CUBIC)
                a = grade(a, name[0])
                for t1, t2, (al, sh) in tx:
                    if t1 <= n < t2:
                        q = min(1, (n - t1 + (8 if t1 == 0 else 1)) / 8, (t2 - n) / 6 if t2 < sum(x[2] for x in e['shots']) * BEAT - 1 else 1); a = a * (1 - sh * q); a = a * (1 - al * q) + np.array((220, 238, 246), np.float32) * al * q
                yield n, a.astype(np.uint8)
            n += 1
# ---------------------------------------------------------------- sound: made here from noise and sines, nothing recorded, nothing of others
def band(x, lo, hi):
    F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * np.exp(-(np.maximum(0, lo - q) / (lo * .4)) ** 2) * np.exp(-(np.maximum(0, q - hi) / (hi * .4)) ** 2), len(x))
def sound(e, total, path):
    N = int(total / FPS * SR); rng = np.random.default_rng(5); t = np.arange(N) / SR; out = np.zeros(N + SR * 4)
    def put(s, at, v): i = int(max(0, at) * SR); s = s[:len(out) - i]; out[i:i + len(s)] += s * v
    wind = band(rng.standard_normal(N), 120, 700); wind /= np.abs(wind).max(); put(wind * (.6 + .4 * np.sin(t * .9 + 1)), 0, .10)
    drone = sum(np.sin(2 * np.pi * f * t + p) * v for f, p, v in ((55, 0, 1), (82.5, 1, .55), (110.3, 2, .35), (164.8, 1, .12))); put(drone * np.minimum(1, t / 1.5) * (.8 + .2 * np.sin(t * 1.3)), 0, .055)
    def drum(v=1., low=52):
        u = np.arange(int(1.3 * SR)) / SR; k = np.sin(2 * np.pi * (low * u + 38 * (1 - np.exp(-u * 22)) / 22)) * np.exp(-u * 4.2); h = band(rng.standard_normal(len(u)), 200, 1500); return (k + h / np.abs(h).max() * .35 * np.exp(-u * 38)) * v
    def noise(d, lo, hi, shape): u = np.linspace(0, 1, int(d * SR)); x = band(rng.standard_normal(len(u)), lo, hi); return x / np.abs(x).max() * shape(u)
    def crack():
        s = noise(2.6, 45, 420, lambda u: np.minimum(1, u * 60) * np.exp(-u * 4.5)) * .9; c = noise(.35, 900, 7000, lambda u: np.exp(-u * 9)) * .55; s[:len(c)] += c; return s
    n = 0; night = 0
    for name, t0, beats, speed, *_ in e['shots']:
        at = n / FPS; k = name[0]
        if n == 0 or e['pulse']: put(drum(), at, .34 if n else .42)
        if e['pulse'] == 2 and beats > 1: put(drum(.7, 60), at + .6, .22)
        if k == 'W': put(crack(), at + max(0, (47 / 30 - t0)), .55)
        if k in 'VU': put(noise(1.0, 90, 900, lambda u: np.sin(np.pi * u) ** 1.3), at + max(0, 1.0 - t0), .32)
        if k == 'V': put(noise(1.6, 45, 500, lambda u: np.minimum(1, u * 40) * np.exp(-u * 5)), at + max(0, 1.95 - t0), .6)
        if k == 'X': put(noise(1.7, 40, 320, lambda u: np.minimum(1, u * 14) * np.exp(-u * 4)), at + max(0, 1.3 - t0), .6)
        if k in 'AFGPQIS': u = np.arange(int(beats * BEAT / FPS * SR)) / SR; put(np.sin(2 * np.pi * 4150 * u) * (np.sin(2 * np.pi * 21 * u) > .2) * (np.sin(2 * np.pi * .8 * u) > .1) * np.minimum(1, u * 5), at, .010)
        n += round(beats * BEAT)
    for x in e.get('lamps', ()): put(drum(.8, 66), x, .30); put(noise(.7, 700, 4200, lambda u: np.minimum(1, u * 30) * np.exp(-u * 7)), x, .10)
    if e.get('lamps'): put(drum(1.2, 48), 4.9, .45)
    fin = n / FPS - 2.4; put(drum(1, 46), fin, .30) if e['pulse'] == 0 else None
    out = out[:N]; out *= np.minimum(1, np.arange(N) / (SR * .02)) * np.minimum(1, (N - np.arange(N)) / (SR * .5)); out = np.tanh(out * 1.3) * .75; pan = np.stack([out, np.roll(out, 340)], 1)
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((pan * 32767).astype('<i2').tobytes()); w.close()
def make(k, look=False):
    name, e = EDITS[k]; total = sum(round(s[2] * BEAT) for s in e['shots']); pick = None; small = []
    if look: pick = set(range(4, total, 15))
    base = f'{O}\\tiktok-{k}-{name}'
    if not look:
        sound(e, total, f'{S}\\{k}.wav')
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', f'{S}\\{k}.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', '24M', '-bufsize', '48M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', base + '.mp4'], stdin=subprocess.PIPE)
    for n, a in frames(e, pick):
        if not look: p.stdin.write(a.tobytes())
        if n % 15 == 4: small.append(cv2.resize(a, (216, 384), interpolation=cv2.INTER_AREA))
    if not look: p.stdin.close(); p.wait()
    while len(small) % 10: small.append(np.zeros((384, 216, 3), np.uint8))
    cv2.imwrite(f'{S}\\look-{k}.jpg', np.vstack([np.hstack(small[i:i + 10]) for i in range(0, len(small), 10)]), [1, 88]); print(k, name, total, 'frames', round(total / FPS, 1), 's', flush=True)
if __name__ == '__main__':
    a = sys.argv[1:]; look = 'look' in a; a = [x for x in a if x != 'look'] or list(EDITS)
    for k in a: make(k, look)
