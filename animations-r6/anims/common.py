"""Shared poses. Every combat animation starts from and returns to GUARD (fists) or KGUARD (katana).
Rule for legs: low hips need WIDE feet (hip-to-sole distance near 2 studs), otherwise the thigh pokes out of the torso."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rig import A, Anim

FEET = dict(LF=(-.55, 0, .95, 5), RF=(.7, 0, -.95, 42))
GUARD = dict(pel=(0, -.42, 0), rot=(13, -38, 0), head=(4, 6, 0), hilt=0,
             LA=A(-6, 8, roll=-20, ext=-.25, off=(-.25, -.1, .25)), RA=A(-34, -20, roll=20, ext=-.45, off=(-.1, -.1, .75)), **FEET)
KGUARD = dict(pel=(0, -.42, 0), rot=(10, -30, 0), head=(4, 6, 0), hilt=1,
              RA=A(-24, -30, ext=-.1, off=(-.3, -.15, .5), blade=(-8, 58)), LA=A(-60, -30, off=(-.2, -.1, .3)), **FEET)


def P(base=GUARD, **kw): return {**base, **kw}


def swing(th, out=0, **kw):
    """arm hanging down and swung th degrees forward (+) or back (-), torso space"""
    t, o = np.radians(th), np.radians(out); x, y, f = np.sin(o), -np.cos(t) * np.cos(o), np.sin(t) * np.cos(o)
    if 'blade' not in kw and 'roll' not in kw: kw['blade'] = (0, th) if -90 <= th <= 90 else (180, 180 - th)     # palm faces the way it swings, so an arm can pass straight up without flipping
    return A(np.degrees(np.arctan2(x, f)), np.degrees(np.arcsin(y)), sp='t', **kw)


def gait(speed, T, duty, pts, x, out, mid=0.):
    """foot path for a loop: on the ground it moves back at exactly `speed`; pts = [(fraction of swing, height, forward)]"""
    st = duty * T; a = speed * st / 2; sw = T - st
    k = [(0, 0., mid - a)] + [(u * sw, y, f) for u, y, f in pts] + [(sw, 0., mid + a)]; t = np.array([p[0] for p in k]); v = np.array([p[1:] for p in k]); m = np.zeros_like(v)
    m[0], m[-1] = (0, -speed), (0, -speed)
    for i in range(1, len(k) - 1):
        h0, h1 = t[i] - t[i - 1], t[i + 1] - t[i]; m[i] = ((v[i] - v[i - 1]) / h0 * h1 + (v[i + 1] - v[i]) / h1 * h0) / (h0 + h1)
    def f(p):
        s = (p % 1) * T
        if s <= st: return (x, 0., mid + a - speed * s, out)
        s -= st; i = min(int(np.searchsorted(t, s, 'right') - 1), len(k) - 2); h = t[i + 1] - t[i]; u = (s - t[i]) / h; u2, u3 = u * u, u ** 3
        r = (2 * u3 - 3 * u2 + 1) * v[i] + (u3 - 2 * u2 + u) * h * m[i] + (3 * u2 - 2 * u3) * v[i + 1] + (u3 - u2) * h * m[i + 1]
        return (x, max(0, r[0]), r[1], out)
    return f


def act(name, L, keys, **kw):
    """Anim where a control that is not listed HOLDS its last value, and a foot that moves along the floor lifts to get there."""
    out = []; cur = {}
    for k in keys:
        t, d, e = k if len(k) > 2 else (*k, 'auto'); new = {**cur, **d}; lift = {}
        for f in ('RF', 'LF'):
            if f in cur and f in new:
                a, b = np.array(cur[f], float), np.array(new[f], float); a, b = np.r_[a, [0] * (4 - len(a))], np.r_[b, [0] * (4 - len(b))]; dd = np.hypot(a[0] - b[0], a[2] - b[2])
                if a[1] < .05 and b[1] < .05 and dd > .12: m = (a + b) / 2; m[1] = min(.3, .1 + .16 * dd); lift[f] = tuple(m)
        if lift: out.append(((out[-1][0] + t) / 2, lift, 'auto'))
        out.append((t, new, e)); cur = new
    return kw.pop('cls', Anim)(name, round(L * 60) / 60, out, **kw)


def flip(d):
    """mirror a pose left <-> right"""
    o = {}
    for k, v in d.items():
        if k in ('RA', 'LA'): o['LA' if k == 'RA' else 'RA'] = {**v, 'roll': -v['roll']}
        elif k in ('RF', 'LF'): o['LF' if k == 'RF' else 'RF'] = (-v[0], *v[1:])
        elif k == 'pel': o[k] = (-v[0], v[1], v[2])
        elif k in ('rot', 'head'): o[k] = (v[0], -v[1], -v[2])
        else: o[k] = v
    return o
flips = lambda keys: [(k[0], flip(k[1]), *k[2:]) for k in keys]


def loop(name, L, keys, **kw): return act(name, L, [*keys, (L, keys[0][1])], loop=True, **kw)
def ch(s, el=-46, f=-.4): return A(2, el, roll=20 * s, ext=-.3, off=(.2, .1, f), sp='t')      # fist chambered beside the hip
CR, CL = ch(1), ch(-1)


def turn(d, deg):
    """the whole pose turned left about the spot it stands on; chain steps below 180 for spins"""
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg)); xf = lambda x, f: (x * c - f * s, x * s + f * c); o = dict(d)
    for k, v in d.items():
        if k == 'pel': x, f = xf(v[0], v[2]); o[k] = (x, v[1], f)
        elif k == 'rot': x, f = xf(v[2], v[0]); o[k] = (f, v[1] + deg, x)
        elif k == 'head': o[k] = (v[0], v[1] + deg, v[2])
        elif k in ('RF', 'LF'): x, f = xf(v[0], v[2]); o[k] = (x, v[1], f, (v[3] if len(v) > 3 else 0) + (-deg if k == 'RF' else deg))
        elif k in ('RA', 'LA') and v['sp'] == 'c': e = -deg if k == 'RA' else deg; o[k] = {**v, 'az': v['az'] + e, 'blade': v['blade'] and (v['blade'][0] + e, v['blade'][1])}
    return o


def strike(name, start, wind, hit, follow, guard, T=(.20, .45, .70), mid=None, marks=None, settle=.10, **kw):
    """wind-up, contact in 2-3 frames, overshoot, hold, settle. T = (Hit, ComboEnd, length)"""
    h, ce, L = T; w = h - max(.05, h * .2); k = [(0, start), (w * .75, wind, 'out'), (w, {}, 'io')] + ([((w + h) / 2, mid, 'lin')] if mid else [])
    return act(name, L, k + [(h, hit, 'lin' if mid else 'in'), (h + .05, follow, 'out'), (max(h + .15, ce - settle), {}, 'io'), (L, guard, 'io')], marks=marks or [(h, 'Hit'), (ce, 'ComboEnd')], **kw)
