"""Chalk drawings for the first lesson at the academy: 4 sheets of 1024x512, white chalk on nothing. python chalk.py
1 villages and their promises · 2 one stands, one lies · 3 the promise wiped out, war · 4 cast out: a scratched plate and a price"""
import os, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K = 2; W, H = 1024 * K, 512 * K
rng = np.random.default_rng(7)

def fresh(): return np.zeros((H, W), np.float32)

def stroke(a, pts, w=9, press=1.0, closed=False, shake=1.6):
    """one chalk line through the points (1024x512), a little unsteady, thinner and lighter where the hand is quick"""
    p = np.array(pts + ([pts[0]] if closed else []), np.float32) * K
    seg = np.hypot(*np.diff(p, axis=0).T); t = np.concatenate([[0], np.cumsum(seg)]); n = max(8, int(t[-1] / 5))
    s = np.linspace(0, t[-1], n); x, y = np.interp(s, t, p[:, 0]), np.interp(s, t, p[:, 1])
    def wob(k):
        c = max(4, n // k); v = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, c), rng.normal(size=c)); return v
    x += wob(14) * shake * K; y += wob(14) * shake * K
    ws = np.clip(w * (1 + .16 * wob(9)), 2, 40) * K; al = np.clip(press * (.93 + .1 * wob(11)), .2, 1)
    lay = np.zeros_like(a)
    for i in range(n - 1):
        cv2.line(lay, (int(x[i] * 8), int(y[i] * 8)), (int(x[i + 1] * 8), int(y[i + 1] * 8)), float(al[i]), max(1, int(ws[i])), cv2.LINE_AA, 3)
    np.maximum(a, lay, out=a)

def arc(cx, cy, r, a0=0, a1=360, ry=None, n=40):
    ry = ry or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def ring(a, x, y, r=54): stroke(a, arc(x, y, r, -100, 268), 8)

def smear(a, x0, y0, x1, y1, w=70, amount=.86):
    """a sleeve over the board: takes the chalk away and leaves a haze"""
    m = np.zeros_like(a); cv2.line(m, (int(x0 * K), int(y0 * K)), (int(x1 * K), int(y1 * K)), 1.0, int(w * K), cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 9 * K); haze = cv2.GaussianBlur(a, (0, 0), sigmaX=26 * K, sigmaY=9 * K)
    a[:] = a * (1 - m * amount) + haze * m * .8

def save(a, name):
    grain = cv2.resize(rng.random((H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    fine = rng.random((H, W)).astype(np.float32); board = cv2.GaussianBlur(grain * .6 + fine * .4, (0, 0), .9); board = (board - board.mean()) / board.std()
    hit = np.clip(a * 1.25 + board * .2 * (a > .02) - .12, 0, 1)            # chalk only takes on the high spots of the board
    dust = cv2.GaussianBlur(a, (0, 0), 7 * K) * .16
    al = np.clip(np.maximum(hit, dust), 0, 1); al = cv2.resize(al, (1024, 512), interpolation=cv2.INTER_AREA)
    out = np.zeros((512, 1024, 4), np.uint8); out[..., :3] = (226, 238, 242); out[..., 3] = (al * 255).astype(np.uint8)
    cv2.imwrite(os.path.join(HERE, name + '.png'), out); return out

# ---------------------------------------------------------------- the five marks
V = dict(leaf=(512, 256), sand=(180, 130), mist=(850, 135), stone=(190, 392), cloud=(845, 392))
def marks(a, but=()):
    for name, (x, y) in V.items():
        if name in but: continue
        ring(a, x, y, 66 if name == 'leaf' else 54)
    x, y = V['leaf']; stroke(a, [(x - 34, y + 34), (x - 30, y - 4), (x - 4, y - 32), (x + 38, y - 40), (x + 34, y + 2), (x + 8, y + 30), (x - 34, y + 34)], 7); stroke(a, [(x - 44, y + 44), (x + 20, y - 20)], 6)
    x, y = V['sand']; stroke(a, [(x - 24, y - 30), (x + 24, y - 30), (x - 22, y + 30), (x + 24, y + 30), (x - 24, y - 30)], 7); stroke(a, [(x - 10, y + 20), (x + 12, y + 20)], 6)
    x, y = V['mist']
    for d in (-18, 2, 22): stroke(a, [(x - 34 + i * 4, y + d + 7 * math.sin(i * .75)) for i in range(18)], 7)
    x, y = V['stone']; stroke(a, [(x - 38, y + 24), (x - 14, y - 26), (x + 2, y + 2), (x + 14, y - 12), (x + 38, y + 24), (x - 38, y + 24)], 7)
    x, y = V['cloud']; stroke(a, arc(x - 18, y + 8, 16, 90, 280) + arc(x + 2, y - 10, 19, 190, 350) + arc(x + 24, y + 8, 14, 270, 450) + [(x - 18, y + 24)], 7)

def link(a, p, q, w=9):
    (x0, y0), (x1, y1) = V[p], V[q]; d = math.hypot(x1 - x0, y1 - y0); r0, r1 = (80 if p == 'leaf' else 68), (80 if q == 'leaf' else 68)
    f = lambda r: (x0 + (x1 - x0) * r / d, y0 + (y1 - y0) * r / d); stroke(a, [f(r0), f(d / 2), f(d - r1)], w)

def man(a, x, y, h, w=11):
    """standing, seen from behind, with a headband that hangs"""
    s = h / 200; q = lambda px, py: (x + px * s, y + py * s)
    stroke(a, arc(x, y - 172 * s, 25 * s), w); stroke(a, [q(-24, -178), q(24, -178)], w * .8); stroke(a, [q(22, -178), q(48, -160), q(62, -166)], w * .7)
    stroke(a, [q(0, -146), q(-2, -70)], w); stroke(a, [q(-2, -70), q(-26, 0)], w); stroke(a, [q(-2, -70), q(24, 0)], w)
    stroke(a, [q(0, -132), q(-34, -108), q(-38, -66)], w); stroke(a, [q(0, -132), q(34, -106), q(44, -62)], w)

def lying(a, x, y, h, w=11):
    s = h / 200; q = lambda px, py: (x + px * s, y + py * s)
    stroke(a, arc(x, y - 24 * s, 25 * s), w); stroke(a, [q(8, -48), q(12, -2)], w * .8); stroke(a, [q(26, -20), q(104, -14)], w)
    stroke(a, [q(104, -14), q(150, -36), q(182, -4)], w); stroke(a, [q(104, -14), q(178, -2)], w); stroke(a, [q(40, -18), q(22, 6), q(-14, 8)], w)

def ground(a, x0, x1, y):
    stroke(a, [(x0, y), (x1, y)], 7, .8)
    for i in range(int((x1 - x0) / 46)): stroke(a, [(x0 + 20 + i * 46, y + 7), (x0 + 6 + i * 46, y + 24)], 5, .55)

def main():
    a = fresh(); marks(a); link(a, 'leaf', 'sand'); link(a, 'stone', 'cloud'); link(a, 'leaf', 'mist'); one = save(a, 'chalk-1')
    a = fresh(); ground(a, 210, 850, 430); man(a, 370, 424, 290, 12); lying(a, 560, 424, 250, 12); two = save(a, 'chalk-2')
    a = fresh(); marks(a); link(a, 'stone', 'cloud'); link(a, 'leaf', 'mist'); link(a, 'leaf', 'sand'); smear(a, 262, 158, 432, 224)
    mx, my = 347, 190                                                                     # two blades where the promise was
    for s in (-1, 1):
        stroke(a, [(mx - s * 58, my + 58), (mx + s * 58, my - 62)], 11); stroke(a, [(mx - s * 50, my + 30), (mx - s * 26, my + 52)], 9)
    three = save(a, 'chalk-3')
    a = fresh(); x, y = 400, 220                                                          # the plate, scratched through
    stroke(a, [(x - 150, y - 58), (x + 150, y - 58), (x + 162, y), (x + 150, y + 58), (x - 150, y + 58), (x - 162, y), (x - 150, y - 58)], 11)
    stroke(a, [(x - 162, y - 24), (x - 250, y - 40)], 10); stroke(a, [(x - 162, y + 24), (x - 250, y + 16)], 10); stroke(a, [(x + 162, y - 24), (x + 246, y - 6), (x + 300, y + 70)], 10); stroke(a, [(x + 162, y + 24), (x + 214, y + 54), (x + 250, y + 122)], 10)
    stroke(a, [(x - 30, y + 28), (x - 26, y - 4), (x - 2, y - 28), (x + 34, y - 34), (x + 30, y + 2), (x + 6, y + 26), (x - 30, y + 28)], 7)
    for d in (0, 7): stroke(a, [(x - 176, y + 16 + d), (x - 40, y + 2 + d), (x + 178, y - 22 + d)], 9, 1, shake=2.4)
    for i in range(4): stroke(a, arc(790, 404 - i * 24, 64, 4, 176, 24), 8)                # the price: a pile of coins with a square hole
    stroke(a, arc(790, 308, 64, -100, 268, 24), 8); stroke(a, [(726, 312), (727, 404)], 7); stroke(a, [(854, 312), (853, 404)], 7)
    stroke(a, [(777, 301), (804, 301), (806, 315), (775, 315)], 5, closed=True)
    four = save(a, 'chalk-4')
    bg = np.zeros((512, 1024, 3), np.float32); bg[:] = (38, 50, 40); rows = []
    for o in (one, two, three, four): k = o[..., 3:].astype(np.float32) / 255; rows.append((bg * (1 - k) + o[..., :3] * k).astype(np.uint8))
    sheet = np.vstack([np.hstack(rows[:2]), np.hstack(rows[2:])]); cv2.imwrite(os.path.join(HERE, 'chalk-sheet.jpg'), cv2.resize(sheet, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
main()
