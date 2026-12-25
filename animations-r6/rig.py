"""Control rig: animate with readable controls, bake to R6 joint transforms.

Controls (character space: x = right, y = up, f = forward; studs and degrees)
  pel  (x, y, f)            pelvis offset from standing (hips drive everything)
  rot  (lean, twist, tilt)  torso: lean forward +, twist + brings the RIGHT shoulder forward, tilt right +
  head (down, yaw, tilt)    where the head looks, independent of the torso; yaw + = left
  RA / LA  A(az, el, ...)   arm aim. az 0 = forward, + = outward, - = across the body; el -90 = down, 90 = up
  RF / LF  (x, y, f, out)   sole position on the ground + toe-out. Legs solve themselves, so planted feet stay planted
  hilt 0..1                 left hand reaches for the sword hilt
Key = (time, {controls}, ease INTO this key). A control only gets a key where it is listed.
"""
import numpy as np
import r6
from r6 import rx, ry, rz, q_of, m_of, slerp, I3

FPS = 60
SHORT, LONG = 1.1, .42     # how far a leg may slide up into / stretch out of the hip (the R6 "knee bend")
Y = np.array([0., 1, 0])
TIPS = {'katana': (3.85,), 'great': (4.85,), 'dual': (2.45,), 'staff': (3.6, -2.5)}      # weapon ends, studs along the blade from the fist


def A(az, el, roll=0, ext=0, off=(0, 0, 0), blade=None, sp='c'):
    """ext pushes the arm out along itself, off=(out, up, f) shifts the shoulder (torso space),
    blade=(az, el) aims the sword (same az rule as the arm), sp 'c' character space / 't' torso space."""
    return dict(az=az, el=el, roll=roll, ext=ext, off=off, blade=blade, sp=sp)


def vec(az, el, side):
    a, e = np.radians(az), np.radians(el); return np.array([side * np.sin(a) * np.cos(e), np.sin(e), -np.cos(a) * np.cos(e)])


def minrot(a, b):
    v = np.cross(a, b); c = a @ b
    if c < -.99999: return rx(180)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return I3 + K + K @ K / (1 + c)


def arm(a, side, Rt):
    """-> rotation in torso space, shoulder offset in torso space"""
    d = vec(a['az'], a['el'], side)
    if a['blade'] is not None:
        b = vec(a['blade'][0], a['blade'][1], side); b = b - (b @ d) * d; b /= np.linalg.norm(b)
        R = np.stack([np.cross(b, -d), -d, -b], 1)
    else: R = minrot(-Y, d) @ ry(-side * a['roll'])
    if a['sp'] == 'c': R = Rt.T @ R
    o = a['off']; return R, np.array([side * o[0], o[1], -o[2]]) + R @ np.array([0, -a['ext'], 0])


def torso_R(lean, twist, tilt): return rx(-lean) @ rz(-tilt) @ ry(twist)
def head_R(down, yaw, tilt): return ry(yaw) @ rx(-down) @ rz(-tilt)


def rest():
    return dict(pom=-.55, pel=np.zeros(3), rot=q_of(I3), head=q_of(I3), hilt=np.zeros(1),
                RA=np.r_[q_of(I3), 0, 0, 0], LA=np.r_[q_of(I3), 0, 0, 0],
                RF=np.array([.5, 0, 0, 0.]), LF=np.array([-.5, 0, 0, 0.]))


def solve(s):
    """control state -> {joint: Transform}"""
    base = (I3, np.array([0, r6.HRP_Y, 0.])); Rt = m_of(s['rot'])
    pel = np.array([s['pel'][0], 2 + s['pel'][1], -s['pel'][2]]); T = (Rt, pel + Rt @ Y)
    out = {'RootJoint': r6.transform_for('RootJoint', base, T)}
    # head keeps its gaze; the neck gives at most ~80 degrees
    q = q_of(Rt.T @ m_of(s['head'])); ang = np.degrees(2 * np.arccos(min(1, abs(q[0]))))
    if ang > 80: q = slerp(q_of(I3), q, 80 / ang)
    n = m_of(q); out['Neck'] = r6.transform_for('Neck', T, r6.mul(T, (n, np.array([0, 1, 0]) + n @ np.array([0, .5, 0]))))
    hand = None
    for side, ch, jn in ((1, 'RA', 'Right Shoulder'), (-1, 'LA', 'Left Shoulder')):
        q, off = s[ch][:4], s[ch][4:]; R = m_of(q); sh = np.array([side * 1.5, .5, 0])
        if ch == 'LA' and s['hilt'][0] > .001:              # left hand to the pommel
            pom = hand[0] + hand[1] * s['pom']; sh = sh + np.array([.3, 0, -.5]) * s['hilt'][0]; off = off + np.array([-.3, 0, .5]) * s['hilt'][0] * 0; d = pom - sh; L = np.linalg.norm(d); d /= L
            q2 = q_of(minrot(-Y, d)); e = np.clip(L - 1.45, -.6, .6); w = s['hilt'][0]
            q = slerp(q, q2, w); off = off * (1 - w) + d * e * w; R = m_of(q)
        for z in s.get('wp', ()) if ch == 'RA' or s.get('dual') else ():      # weapon ends stay above the floor: pitch the arm up as little as needed
            for _ in range(3):
                P0 = T[1] + Rt @ (sh + off); v = Rt @ R @ np.array([0, -.5 - r6.GRIP, -z]); y = P0[1] + v[1]
                if y >= .1: break
                ln = np.linalg.norm(v); an = np.arcsin(np.clip((.12 - P0[1]) / ln, -1, 1)) - np.arcsin(v[1] / ln); ax = np.cross(v, Y); ax /= np.linalg.norm(ax)
                K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); R = Rt.T @ (I3 + np.sin(an) * K + (1 - np.cos(an)) * K @ K) @ Rt @ R
        c = sh + off + R @ np.array([0, -.5, 0])
        if ch == 'RA': hand = (c + R @ np.array([0, -r6.GRIP, 0]), R @ np.array([0, 0, -1.]))
        out[jn] = r6.transform_for(jn, T, r6.mul(T, (R, c)))
    ty = np.degrees(np.arctan2(-Rt[2, 0], Rt[0, 0]))         # feet pivot with the hips (soft limit 35 deg), so thighs stay behind the torso front
    for side, ch, jn in ((1, 'RF', 'Right Hip'), (-1, 'LF', 'Left Hip')):
        x, y, f, o = s[ch]; hip = T[0] @ np.array([side * .5, -1, 0]) + T[1]; tgt = np.array([x, y, -f]); rel = (-side * o - ty + 180) % 360 - 180; yaw = ry(ty + 35 * np.tanh(rel / 35))
        for _ in range(4):                                  # rest the lowest corner of the sole on the target height
            d = tgt - hip; L = np.linalg.norm(d); d /= L; R = minrot(-Y, d) @ yaw
            tgt[1] = y + .5 * (abs(R[1, 0]) + abs(R[1, 2]))
        L = np.clip(np.linalg.norm(tgt - hip), 2 - SHORT, 2 + LONG)
        out[jn] = r6.transform_for(jn, T, (R, hip + d * (L - 1)))
    return out


def thigh(pose):
    """how far a thigh sticks out of the front or back of the torso (studs)"""
    g = np.array([[x, y, z] for x in (-.5, .5) for y in (1, .8, .6, .4, .2, 0, -.2) for z in (-.5, .5)]); w = 0
    for j in ('Right Hip', 'Left Hip'):
        R, p = r6.mul(r6.mul(r6.C0[j], pose[j]), r6.inv(r6.C1[j])); q = g @ R.T + p; m = (q[:, 1] > -.9) & (abs(q[:, 0]) < 1) & ((q - [.5 if 'R' in j else -.5, -1, 0]) @ R[:, 1] > .05)   # only the part above the hip
        if m.any(): w = max(w, (abs(q[m, 2]) - .5).max())
    return w


# ---------------------------------------------------------------- weapon in the fist
REACH = {'katana': (5.4, -.6), 'great': (7.6, -1.4), 'dual': (4.6, -.9), 'staff': (4.2, -.8)}     # real ends in the game along the blade from the fist (GripWeld of the tools)


def turn_about(ax, an):
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return I3 + np.sin(an) * K + (1 - np.cos(an)) * K @ K


def grip(P, kind, hits=()):
    """Adds the Grip (LeftGrip) joint to 60 fps poses: the wrist lifts the blade just enough to clear the floor and the legs,
    and the edge (-Y of the grip) turns into the cut around every hit. hits = [(hit time, start of the settle)]"""
    L, butt = REACH[kind]; W = [r6.fk(p) for p in P]; n = len(P)
    for arm, g in (('Right Arm', 'Grip'), ('Left Arm', 'LeftGrip'))[:2 if kind == 'dual' else 1]:
        H = [w[arm][1] + w[arm][0] @ np.array([0, -r6.GRIP, 0]) for w in W]; B = [w[arm][0] @ np.array([0, 0, -1.]) for w in W]; zs = np.arange(1.2, L, .3)[:, None]
        def bent(i, an):
            ax = np.cross(B[i], Y); m = np.linalg.norm(ax); return I3 if m < .05 or an < 1e-4 else turn_about(ax / m, an)
        def bad(i, an):
            b = bent(i, an) @ B[i]; q = H[i] + b * zs; leg = 0
            for p in ('Right Leg', 'Left Leg'): leg = max(leg, (np.array(r6.SIZE[p]) / 2 - np.abs((q - W[i][p][1]) @ W[i][p][0])).min(1).max())
            return min(H[i][1] + b[1] * L, H[i][1] + b[1] * butt + .3) < .08 or leg > .06
        up = np.array([next((a for a in np.radians(np.arange(0, 61, 2)) if not bad(i, a)), 0.) for i in range(n)])
        k = np.pad(up, 7, 'edge'); k = np.array([k[i:i + 9].max() for i in range(len(k) - 8)]); up = np.convolve(k, np.ones(7) / 7, 'valid')
        roll = np.zeros(n)
        for h, rel in hits:
            i = round(h * FPS); w0, w1 = max(0, i - 1), min(n - 1, i + 1); tip = [H[j] + bent(j, up[j]) @ B[j] * L * .8 for j in (w0, w1)]; v = tip[1] - tip[0]; b = bent(i, up[i]) @ B[i]; vp = v - (v @ b) * b
            l = (bent(i, up[i]) @ W[i][arm][0]).T @ vp; psi = np.arctan2(l[0], -l[1])
            for j in range(n):
                t = j / FPS; u = min(np.clip((t - h + .15) / .10, 0, 1), np.clip(((n - 1) / FPS - t) / max(.1, (n - 1) / FPS - rel), 0, 1)); roll[j] += psi * u * u * (3 - 2 * u)
        for i in range(n):
            Ra = W[i][arm][0]; P[i][g] = (Ra.T @ bent(i, up[i]) @ Ra @ rz(np.degrees(roll[i])), np.zeros(3))
    return P


def tilt_R(tilt):
    """StarterCharacterScripts.Tilt: RootJoint.C0 * Angles(forward * 14, -right * 22, 0) while the character moves"""
    J = np.array(r6._ROOT, float); return J @ rx(tilt[1] * 14) @ ry(-tilt[0] * 22) @ J.T


def aimed(P, ts, aim, tilt=(0, 0), L=5.4):      # a (direction, roll) pair turns the edge as well
    """turns the wrist so the blade points where aim(t) says, edge down, whatever the arm and the lean do; the tip stays .2 above the floor"""
    T = tilt_R(tilt); root = np.array([0, r6.HRP_Y, 0.])
    for p, t in zip(P, ts):
        w = r6.fk(p); d = aim(t)
        for arm_, g in (('Right Arm', 'Grip'), ('Left Arm', 'LeftGrip')):
            if g not in d: continue
            Ra = T @ w[arm_][0]; h = root + T @ (w[g][1] - root); v, roll = d[g] if isinstance(d[g], tuple) else (d[g], 0); b = np.array(v, float); b /= np.linalg.norm(b)
            if h[1] + b[1] * L < .2:
                y = max(-.95, (.2 - h[1]) / L); f = np.array([b[0], 0, b[2]]); b = f / np.linalg.norm(f) * np.sqrt(1 - y * y) + Y * y
            u = Y - (Y @ b) * b; u /= np.linalg.norm(u); u = turn_about(b, np.radians(roll)) @ u; p[g] = (Ra.T @ np.stack([np.cross(u, -b), u, -b], 1), np.zeros(3))
    return P


# ---------------------------------------------------------------- interpolation
EASE = {'in': lambda u: u ** 2.2, 'out': lambda u: 1 - (1 - u) ** 2.6, 'io': lambda u: u * u * (3 - 2 * u), 'lin': lambda u: u,
        'back': lambda u: 1 + 2.5 * (u - 1) ** 3 + 1.5 * (u - 1) ** 2, 'hold': lambda u: 0. if u < 1 else 1.}
QUAT = {'rot', 'head', 'RA', 'LA'}


class Track:
    def __init__(self, keys, quat, loop=None):
        self.q = quat; self.loop = loop; keys = sorted(keys, key=lambda k: k[0]); self.t = np.array([k[0] for k in keys], float)
        v = [np.array(k[1], float) for k in keys]; self.e = [k[2] for k in keys]
        if quat:
            for i in range(1, len(v)):
                if v[i][:4] @ v[i - 1][:4] < 0: v[i][:4] *= -1
        self.v = np.array(v); n = len(v); self.m = np.zeros_like(self.v); sm = lambda i: self.e[i] == 'auto'
        for i in range(n):                                  # clamped Catmull-Rom tangents
            if 0 < i < n - 1:
                if not (sm(i) and sm(i + 1)): continue
                a, b, h0, h1 = self.v[i - 1], self.v[i + 1], self.t[i] - self.t[i - 1], self.t[i + 1] - self.t[i]
            elif loop and n > 2:
                a, b = self.v[-2].copy(), self.v[1].copy(); h0, h1 = self.t[-1] - self.t[-2], self.t[1] - self.t[0]
                if quat:
                    for z in (a, b):
                        if z[:4] @ self.v[i][:4] < 0: z[:4] *= -1
            else: continue
            s0, s1 = (self.v[i] - a) / h0, (b - self.v[i]) / h1; m = (s0 * h1 + s1 * h0) / (h0 + h1)
            lim = 3 * np.minimum(abs(s0), abs(s1)); self.m[i] = np.where(s0 * s1 <= 0, 0, np.clip(m, -lim, lim))

    def __call__(self, t):
        if len(self.t) == 1 or t <= self.t[0]: return self.v[0].copy()
        if t >= self.t[-1]: return self.v[-1].copy()
        i = int(np.searchsorted(self.t, t, 'right') - 1); h = self.t[i + 1] - self.t[i]; u = (t - self.t[i]) / h; a, b = self.v[i], self.v[i + 1]
        e = self.e[i + 1]
        if e == 'auto':
            u2, u3 = u * u, u ** 3; r = (2 * u3 - 3 * u2 + 1) * a + (u3 - 2 * u2 + u) * h * self.m[i] + (3 * u2 - 2 * u3) * b + (u3 - u2) * h * self.m[i + 1]
            if self.q: r[:4] /= np.linalg.norm(r[:4])
            return r
        p = EASE[e](u); r = a + (b - a) * p
        if self.q: r[:4] = slerp(a[:4], b[:4], p)
        return r


class Anim:
    """keys = [(t, {control: value} or a sampled state, ease)], fn(t) = extra procedural controls, lag = {control: seconds}"""
    def __init__(self, name, length, keys=(), prio='Action', loop=False, marks=(), lag=None, fn=None, joints=None, speed=0, note='', sword=False, pom=-.55, lift=True, edge=True, aim=None, tilt=(0, 0)):      # edge=False for thrusts: no wrist roll
        self.aim, self.tilt = aim, tilt      # aim(t) -> {'Grip': world direction of the blade, 'LeftGrip': ...}; tilt = (right, forward) part of the travel direction, the game leans the root by it
        self.edge = edge; self.pom, self.lift = pom, lift and not fn and not joints
        self.name, self.length, self.prio, self.loop, self.marks = name, length, prio, loop, list(marks)
        self.fn, self.joints, self.speed, self.note, self.sword = fn, joints, speed, note, sword
        ks = [(k[0], k[1], k[2] if len(k) > 2 else 'auto') for k in keys]; lag = lag or {}
        self.tr = {}
        for ch in ('pel', 'rot', 'head', 'hilt', 'RF', 'LF', 'RA', 'LA'):
            rows = []
            for t, d, e in ks:
                if ch not in d: continue
                v = self.conv(ch, d[ch], t); L = lag.get(ch, 0)
                if L and 0 < t < length: t = min(max(t + L, 1e-3), length - 1e-3)
                rows.append((t, v, e.get(ch, e.get('*', 'auto')) if isinstance(e, dict) else e))
            if rows: self.tr[ch] = Track(rows, ch in QUAT, loop)

    def conv(self, ch, v, t):
        if isinstance(v, np.ndarray): return v
        if ch == 'rot': return q_of(torso_R(*v))
        if ch == 'head': return q_of(head_R(*v))
        if ch in ('RA', 'LA'):
            R, o = arm(v, 1 if ch == 'RA' else -1, m_of(self.tr['rot'](t)) if 'rot' in self.tr else I3); return np.r_[q_of(R), o]
        if ch in ('RF', 'LF'): v = tuple(v) + (0,) * (4 - len(v))
        return np.atleast_1d(np.array(v, float))

    def state(self, t):
        s = rest(); s['pom'] = self.pom
        if self.sword: s['wp'] = TIPS['katana' if self.sword is True else self.sword]; s['dual'] = self.sword == 'dual'
        s.update({c: tr(t) for c, tr in self.tr.items()})
        if self.fn:
            d = self.fn(t)
            for ch in ('pel', 'rot', 'head', 'RF', 'LF', 'hilt'):
                if ch in d: s[ch] = self.conv(ch, d[ch], t)
            for ch in ('RA', 'LA'):
                if ch in d: R, o = arm(d[ch], 1 if ch == 'RA' else -1, m_of(s['rot'])); s[ch] = np.r_[q_of(R), o]
        return s

    def bake(self, tol_deg=.5, tol_pos=.012):
        """60 fps samples thinned to the fewest linear keys that stay inside the tolerance"""
        n = round(self.length * FPS); ts = [i / FPS for i in range(n + 1)]; ST = [self.state(t) for t in ts]; P = [solve(s) for s in ST]
        if self.lift:                                       # raise the hips just enough to keep thighs inside the torso
            up = np.zeros(n + 1)
            for i, s in enumerate(ST):
                best = (thigh(P[i]), 0)
                for h in np.arange(.05, .61, .05):
                    if best[0] <= .1: break
                    best = min(best, (thigh(solve({**s, 'pel': s['pel'] + [0, h, 0]})) + h * .15, h))
                up[i] = best[1]
            k = np.pad(up, 4, 'wrap' if self.loop else 'edge'); k = np.array([k[i:i + 5].max() for i in range(len(k) - 4)]); up = np.convolve(k, np.ones(5) / 5, 'valid')
            P = [solve({**s, 'pel': s['pel'] + [0, u, 0]}) if u > .005 else p for s, u, p in zip(ST, up, P)]
        elif not self.fn and not self.joints:               # lying / sitting / airborne: nothing may sink into the floor
            H = lambda q: min((p[1] - (np.abs(R[1]) * np.array(r6.SIZE[k]) / 2).sum()) for k, (R, p) in r6.fk(q).items() if k in r6.SIZE)
            up = np.array([max(0, -H(q)) for q in P]); k = np.pad(up, 2, 'edge'); up = np.maximum(up, np.convolve(k, np.ones(5) / 5, 'valid'))
            for _ in range(2): P = [solve({**s, 'pel': s['pel'] + [0, u, 0]}) if u > .003 else q for s, u, q in zip(ST, up, P)]; up = up + [max(0, -H(q)) for q in P]
        if self.sword and getattr(self, 'fixed', False):      # KuraiSlices 2026-12-23: the handle never moves in the fist
            for p in P: p['Grip'] = (I3, np.zeros(3))
        elif self.sword:
            hit = [t for t, m in self.marks if m == 'Hit']; ce = [t for t, m in self.marks if m == 'ComboEnd']
            P = grip(P, 'katana' if self.sword is True else self.sword, [] if self.loop or not self.edge else [(h, min([c for c in ce if c > h] + [self.length])) for h in hit])
        if self.aim: P = aimed(P, ts, self.aim, self.tilt)
        if self.loop: P[-1] = P[0]
        if self.joints: P = [{j: p[j] for j in (*self.joints, 'Grip', 'LeftGrip') if j in p} for p in P]
        Q = [{j: (q_of(c[0]), c[1]) for j, c in p.items()} for p in P]
        def err(a, b, i):
            u = (i - a) / (b - a); w = 0
            for j in Q[i]:
                q = slerp(Q[a][j][0], Q[b][j][0], u); d = np.degrees(2 * np.arccos(min(1, abs(q @ Q[i][j][0]))))
                w = max(w, d / tol_deg, np.linalg.norm(Q[a][j][1] + (Q[b][j][1] - Q[a][j][1]) * u - Q[i][j][1]) / tol_pos)
            return w
        mk = {}
        for t, m in self.marks: mk.setdefault(round(t * FPS), []).append(m)
        keep = {0, n} | set(mk)
        def split(a, b):
            if b - a < 2: return
            es = [err(a, b, i) for i in range(a + 1, b)]; k = int(np.argmax(es))
            if es[k] > 1: keep.add(a + 1 + k); split(a, a + 1 + k); split(a + 1 + k, b)
        ks = sorted(keep)
        for a, b in zip(ks, ks[1:]): split(a, b)
        return [(ts[i], P[i], mk.get(i, []), 'Linear') for i in sorted(keep)]
