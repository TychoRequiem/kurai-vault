"""Overlay decals that fit every family and age. Not tinted; each line carries its own light or dark edge, so it reads on any skin.
Scars: 7 places x 3 stages (Fresh, Stitched, Healed). Markings: see warpaint.py. All stay clear of both eyes."""
from families import *


# ------------------------------------------------------------------ SCARS   place: (flip to the character's right side?, [paths], width)
PLACE = {
    "Brow": (False, [[(327, 84), (318, 104), (306, 122)]], 4.2),
    "Eye": (True, [[(300, 90), (296, 106), (290, 121)], [(270, 202), (263, 218), (252, 236)]], 4.0),      # right eye, slanted, broken by the eye
    "Cheek": (False, [[(300, 214), (322, 226), (352, 232)]], 4.0),
    "Nose": (False, [[(198, 178), (209, 186), (224, 203)]], 3.4),                                          # slanted over the bridge
    "Lip": (True, [[(229, 256), (226, 270), (229, 284), (225, 297)]], 3.4),
    "Jaw": (False, [[(288, 304), (322, 292), (352, 266)]], 4.2),
    "Slash": (True, [[(256, 212), (290, 232), (322, 262), (344, 288)]], 4.6),                              # long one, cheekbone to jaw
}


def tang(c, k):
    d = c[min(k + 4, 159)] - c[max(k - 4, 0)]; d = d / max(np.hypot(*d), 1e-3)
    return d, np.array([-d[1], d[0]])


def scar(place, stage):
    fl, paths, w = PLACE[place]
    f = Face(sum(map(ord, place + stage))); f.flip = fl
    for p in paths:
        c = spline(p); L = float(np.hypot(*np.diff(c, axis=0).T).sum()); n = len(p)
        W = lambda a, b: [a] + [b] * (n - 2) + [a * .6]
        if stage == "Healed":                                   # raised pale line, shadow under it, a few pulls to the side
            f.wash(f.stroke_mask(p, W(2, w * 2.2), .2), (128, 56, 50), .28, 1.6)
            f.stroke([(x + .7, y + 1.7) for x, y in p], W(1.4, w * 1.25), (92, 40, 38), a=.9, rough=.3)
            f.stroke(p, W(1, w * .95), (236, 184, 164), rough=.35)
            for i in range(int(L / 13)):
                k = int(f.rng.uniform(.12, .88) * 159); d, m = tang(c, k); s = 1 if i % 2 else -1
                q = c[k] + m * s * w * .4; e = q + m * s * f.rng.uniform(2.6, 5) + d * f.rng.uniform(-2, 2)
                f.stroke([tuple(q + (.5, 1)), tuple(e + (.5, 1))], [1.5, .4], (96, 44, 42), a=.6); f.stroke([tuple(q), tuple(e)], [1.4, .3], (232, 178, 158), a=.85)
        elif stage == "Fresh":                                  # open cut: swollen edge, dark inside, wet light, one or two short runs
            f.wash(f.stroke_mask(p, W(5, w * 4.2), .15), (168, 40, 36), .42, 2.6)
            rim(f, p, W(1.4, w * 1.25), .5, off=(.8, 2), grow=3)
            f.stroke(p, W(1.6, w * 1.55), (150, 30, 30), rough=.28); f.stroke(p, W(.8, w * .85), (62, 10, 14), rough=.3)
            f.stroke([(x - .6, y - .9) for x, y in p], [.2] + [.9] * (n - 2) + [.2], (236, 150, 138), a=.75)
            for i in range(1 if L < 34 else 2):
                q = c[int((.46 if i == 0 else .74) * 159)]; l = f.rng.uniform(8, 13)
                f.stroke([tuple(q), (q[0] + .5, q[1] + l * .55), (q[0] + .2, q[1] + l)], [2, 1.7, 2.5], (128, 20, 22))
        else:                                                   # stitched: closed, sore, thread with short tails
            f.wash(f.stroke_mask(p, W(4, w * 3.6), .15), (160, 58, 52), .40, 2.2)
            rim(f, p, W(1.2, w * .9), .45, grow=2.6)
            f.stroke(p, W(1, w * .72), (84, 22, 24), rough=.3)
            m_ = max(3, round(L / 9.5))
            for i in range(m_):
                k = int((.10 + .80 * i / (m_ - 1)) * 159); d, m = tang(c, k); h = w * 1.35 + f.rng.uniform(-.4, .6)
                a, b = c[k] - m * h - d * .8, c[k] + m * h + d * .8
                f.stroke([tuple(a + (.6, 1.2)), tuple(b + (.6, 1.2))], [2.6, 2.6], RIM, a=.5); f.stroke([tuple(a), tuple(b)], [1.6, 1.7], INK, rough=.2)
                f.lay(f.circle(*a, 1.1), INK); f.lay(f.circle(*b, 1.1), INK)
    return f.png()


# Markings live in warpaint.py; the first set is in faces/markings-old-2026-12-22.
from warpaint import MARK, marking
