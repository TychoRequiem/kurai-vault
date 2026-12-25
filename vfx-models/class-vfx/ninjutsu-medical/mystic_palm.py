"""Medical: Mystic Palm. hands light up -> steady flow into the patient (exact 2 s loop) -> soft settle."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fx import *
FPS, DUR = 60, 4.0
L, H0, H1 = 2.0, 0.8, 2.8                   # loop length, hold start, hold end
floor = stage(cam_lens=50, bg=((0.010, 0.013, 0.015), (0.026, 0.033, 0.035)), floor=0.045); floor.light_col.default_value = (0.05, 0.85, 0.34, 1)
fig, st, bu = load('figure2'), load('strips'), load('burst'); S_, C_ = st['strip'], st['card']
heal = Figure(fig, 'heal', (0.085, 0.095, 0.120), (0.40, 0.42, 0.46), (0.55, 0.52, 0.50), (0.10, 0.85, 0.40))
pat = Figure(fig, 'pat', (0.30, 0.27, 0.25), (0.16, 0.145, 0.14), (0.46, 0.42, 0.39), (0.10, 0.85, 0.40))
HX, PX = -0.56, 0.38
TAU = 2 * np.pi
def c(v): return np.asarray(v)[:, None]
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

g_gr = G('ground'); x, y, z = g_gr.world(); x = x - PX; r = (x * x + y * y).sqrt(); a = y.atan2(x)
ph, env, rip, ripA, sR = (g_gr.knob(k) for k in ('ph', 'env', 'rip', 'ripA', 'sR'))
def ring(R, w): return (1.0 - ((r - R) / w).abs()).max(0.0)
d1 = ring(0.66 * sR, 0.014) * ((a * 3.0 + ph).sin()).ss(-0.75, -0.2)
d2 = ring(0.72 * sR, 0.007) * ((a * 5.0 - ph * 1.0).sin()).ss(0.1, 0.5) * 0.8
sw = ((a * 2.0 + r * 34.0 + ph).sin() * 0.5 + 0.5) ** 9.0 * ((a * 3.0 - r * 7.0 - ph).sin() * 0.5 + 0.5).ss(0.15, 0.7)
d3 = sw * r.ss(0.20, 0.34) * (1.0 - r.ss(0.42, 0.63 )) * 0.62
rr = ring(rip, 0.020) * ripA
d = (d1.max(d2).max(d3)) * env
gr = add('ground', bu['disc'], g_gr.energy(d.max(rr), MINT, edge=0.30, hot=1.6, body=1.0)); gr.scale = (3, 3, 1); gr.location = (PX, 0, 0.008)

NH, NT, NC, NR, NM = 5, 14, 6, 3, 44
hand = Strips('hand', S_, NH * 2, m_ribbon(GREEN, 'hand', 1.6, 2.2), 1)
flow = Strips('flow', S_, NT, m_ribbon(GREEN, 'flow', 1.7, 4.5), 2)
wrap = Strips('wrap', S_, NC, m_ribbon(GREEN, 'wrap', 2.6, 2.4), 3)
fine = Strips('fine', S_, NR, m_line(MINT, 'fine', 1.0), 4)
thread = Strips('thread', S_, 10, m_line(MINT, 'thread', 3.0), 9)
mote = Cards('mote', C_, NM, m_dot(GREEN, 'mote', 4.0), 5)
star = Cards('star', C_, 9, m_star(GREEN, 'star', 4.0), 6)
orb = Cards('orb', C_, 1, m_dot(MINT, 'orb', 2.2), 8)
glow = Cards('glow', C_, 3, m_glow((0.02, 0.50, 0.20), 'glow'), 7)
l1 = lamp('l1', (0.20, 1.0, 0.48), 0.10); l2 = lamp('l2', (0.20, 1.0, 0.48), 0.35)

HB = dict(pel=(0, 0, .50), prot=(0, 14, 0), crot=(0, 6, 0), hrot=(0, 4, 0), hL=(-.20, .30, .62), hR=(.20, .34, .62), eL=(-1, -.2, -.7), eR=(1, -.2, -.7), hdL=(.1, 1, -.1), hdR=(-.1, 1, -.1), pnL=(.2, 0, -1), pnR=(-.2, 0, -1), fL=(-.13, -.40, 0.02), fR=(.27, .33, 0), fyL=0, fyR=6, fpL=52, fpR=0, kL=(0, .6, -1), kR=(.1, 1, .6))
HH = dict(HB, prot=(0, 20, 0), crot=(0, 10, 0), hrot=(0, 0, 0), hL=(-.105, .585, .555), hR=(.095, .60, .555), hdL=(.12, .30, 1), hdR=(-.12, .30, 1), pnL=(0, 1, -.25), pnR=(0, 1, -.25))
PB = dict(pel=(0, 0, .25), prot=(0, 6, 0), crot=(0, 12, 0), hrot=(0, 26, 0), hL=(-.13, .16, .245), hR=(.13, .16, .245), eL=(-1, -.4, .1), eR=(1, -.4, .1), hdL=(.15, 1, -.25), hdR=(-.15, 1, -.25), pnL=(0, 0, -1), pnR=(0, 0, -1), fL=(-.10, -.035, -.015), fR=(.10, -.035, -.015), fyL=-6, fyR=6, fpL=150, fpR=150, kL=(-.12, 1, 0), kR=(.12, 1, 0))
PG = dict(PB, prot=(0, 0, 0), crot=(0, 0, 0), hrot=(0, -4, 0))

R = rng(3); hp = R.rand(NH * 2, 5); tp = R.rand(NT, 6); wp = R.rand(NC, 5); rp = R.rand(NR, 4); mp = R.rand(NM, 7); sp = R.rand(9, 5); xp = R.rand(10, 5)
def body(ang, zz, k=1.0):
    """point on the patient's silhouette (ellipse that follows shoulders, waist, lap and head)"""
    prof = np.interp(zz, [0.0, 0.18, 0.32, 0.45, 0.62, 0.74, 0.84, 1.05, 1.2], [0.42, 0.38, 0.27, 0.215, 0.245, 0.235, 0.15, 0.135, 0.10])
    dep = np.interp(zz, [0.0, 0.18, 0.32, 0.45, 0.62, 0.74, 0.84, 1.05, 1.2], [0.34, 0.30, 0.22, 0.165, 0.175, 0.165, 0.14, 0.14, 0.10])
    lean = np.interp(zz, [0, .3, .7, 1.1], [0.02, 0.0, -.10, -.21])
    return np.stack([PX + lean * 0.8 + np.cos(ang) * (dep + .035) * k, np.sin(ang) * (prof + .035) * k, zz], -1)
def out(P, tilt):
    q = P - np.array([PX - .03, 0, 0]); q[..., 2] = 0; q /= np.linalg.norm(q, axis=-1, keepdims=True) + 1e-6; q[..., 2] = -tilt; return q
def life(p, a=.16, b=.72): return ss(0, a, p) * (1 - ss(b, 1, p))

def update(t):
    e_hand = float(ss(0.18, 0.62, t) * (1 - ss(H1 + .05, H1 + .55, t))); e_flow = float(ss(0.42, H0, t) * (1 - ss(H1, H1 + .50, t))); e_wrap = float(ss(0.50, H0, t) * (1 - ss(H1 + .15, H1 + .80, t)))
    fin = t - H1; per = t / L; br = math.sin(TAU * per)
    look((0.55 + 0.06 * (1 - float(ss(0, H0, t))) - 0.08 * float(ss(0, 1.1, fin)), 4.55 + 0.25 * (1 - float(ss(0, H0, t))) - 0.15 * float(ss(0, 1.1, fin)), 1.16), (0.03, 0, 0.60))
    k = float(ss(0.02, 0.60, t)) * (1 - float(ss(H1 + .35, H1 + 1.0, t)))
    p = blend(HB, HH, k); p['pel'] = (0, 0.004 * br, .50 + .003 * br); heal.pose(p, (HX, -.03, 0), -84)
    g = float(ss(H1 + .20, H1 + .95, t)); q = blend(PB, PG, g); q['crot'] = (0, q['crot'][1] - 1.2 * br * (1 - g), 0); pat.pose(q, (PX, 0, 0), 74)
    glowk = e_wrap * (0.75 + 0.12 * br); settle = float(bump(fin, 0.20, 0.55, 0.60, 1.15))
    pat.rim(0.12 + glowk * 1.0 + settle * 1.5); heal.rim(0.12 + 0.35 * e_hand)
    HL, HR = heal.w['hL'], heal.w['hR']; mid = (HL + HR) / 2; K = np.array([PX - 0.26, 0, 0.62])
    # ribbons twisting around each forearm and off the palms
    ph1 = (per * 2 + np.arange(NH * 2) / NH + (np.arange(NH * 2) >= NH) * 0.37) % 1.0; E0 = np.where((np.arange(NH * 2) < NH)[:, None], heal.w['eL'], heal.w['eR']); E1 = np.where((np.arange(NH * 2) < NH)[:, None], HL, HR); ES = np.where((np.arange(NH * 2) < NH)[:, None], heal.w['sL'], heal.w['sR'])
    ax = E1 - E0; ln = np.linalg.norm(ax, axis=1, keepdims=True); ax /= ln; n1 = np.cross(ax, [0, 0, 1.0]); n1 /= np.linalg.norm(n1, axis=1, keepdims=True); n2 = np.cross(ax, n1); sg = np.where(np.arange(NH * 2) < NH, 1, -1)
    def hrad(u):
        s = c(-0.35 + 1.05 * ph1) + 1.35 * (u - .5); an = c(hp[:, 0] * TAU) + c(sg) * (2.9 * s + c(1.2 * ph1)); return np.cos(an)[..., None] * n1[:, None] + np.sin(an)[..., None] * n2[:, None]
    def hf(u):
        s = c(-0.35 + 1.05 * ph1) + 1.35 * (u - .5); an = c(hp[:, 0] * TAU) + c(sg) * (2.9 * s + c(1.2 * ph1)); rad = (0.066 + 0.026 * c(hp[:, 1])) * (1 - 0.75 * ss(0.95, 1.35, s))
        up_ = np.clip(-s, 0, 1)[..., None]; return E0[:, None] + ax[:, None] * (np.maximum(s, 0) * ln)[..., None] + (ES[:, None] - E0[:, None]) * up_ + (np.cos(an) * rad)[..., None] * n1[:, None] + (np.sin(an) * rad)[..., None] * n2[:, None]
    hand.path(hf, lambda u: c(0.012 + 0.013 * hp[:, 2]) * np.sin(np.pi * u) ** .7 + 1e-4, alpha=life(ph1) * e_hand, heat=0.36 + 0.22 * hp[:, 3], cut=0.35 * (1 - life(ph1)), extra=1.5 * ph1, norm=hrad)
    # flow: leaves the palms as a twisted stream, meets the chest, opens over the body
    ph2 = (per + np.arange(NT) / NT) % 1.0; up = np.where(np.arange(NT) % 3 == 0, -1.0, 1.0); sd = np.where(np.arange(NT) % 2 == 0, 1.0, -1.0)
    def flowp(s, tp_, up_, sd_):
        w = np.clip(s / 0.36, 0, 1); an = c(tp_[:, 0] * TAU) + 6.0 * s; rad = 0.050 * (1 - 0.6 * w) + 0.02 * np.sin(np.pi * w); hy = c(np.where(np.arange(len(tp_)) % 2 == 0, HL[1], HR[1]))
        A = np.stack([mid[0] - 0.10 + (K[0] + 0.02 - mid[0] + 0.10) * w, hy * (1 - w) + np.cos(an) * rad, K[2] - 0.03 + np.sin(an) * rad * 0.9 + (mid[2] - K[2] + .05) * (1 - w)], -1)
        v = np.clip((s - 0.28) / 0.72, 0, 1); zz = 0.60 + c(np.where(up_ > 0, 0.34 + 0.24 * tp_[:, 1], -0.30 - 0.12 * tp_[:, 1])) * v ** 1.15; B = body(np.pi + 0.2 + (4.6 + 0.9 * c(tp_[:, 3])) * v + c(0.5 * (tp_[:, 2] - .5)), np.clip(zz, .10, 1.18), 1.08 + 0.16 * c(tp_[:, 4]) + 0.35 * v * v)
        m = sm((s - 0.24) / 0.20)[..., None]; return A * (1 - m) + B * m
    def ff(u): return flowp(np.clip(c(-0.12 + 0.95 * ph2) + 0.40 * u, 0, 1.25), tp, up, sd)
    flow.path(ff, lambda u: (0.018 + 0.030 * c(tp[:, 5]) + 0.048 * c(ph2)) * np.sin(np.pi * u) ** .75 + 1e-4, alpha=life(ph2, .12, .66) * e_flow, heat=0.66 - 0.26 * ph2, cut=0.45 * ss(.5, 1, ph2), extra=2.2 * ph2, norm=lambda u: out(ff(u), .25))
    ph5 = (per * 2 + np.arange(10) / 10) % 1.0
    def tf(u): return flowp(np.clip(c(-0.05 + 1.0 * ph5) + 0.20 * u, 0, 1.25), xp, np.where(np.arange(10) % 2, 1., -1.), np.where(np.arange(10) % 4 < 2, 1., -1.)) 
    thread.path(tf, lambda u: 0.0065 * np.sin(np.pi * u) + 1e-4, alpha=life(ph5, .1, .7) * e_flow, heat=0.5)
    # wide slow veil turning around the patient, drawn into the body at the end
    ph3 = (per + np.arange(NC) / NC) % 1.0; pull = 1 - 0.42 * float(ss(H1 + .05, H1 + .75, t))
    def wf(u):
        an = c(wp[:, 0] * TAU) + c(2.4 * ph3) + 3.7 * u; zz = c(0.03 + 0.50 * ph3) + (0.52 + 0.18 * c(wp[:, 1])) * u; rad = (0.50 + 0.07 * c(wp[:, 2]) - 0.17 * zz) * pull
        return np.stack([PX - 0.04 - 0.06 * zz + np.cos(an) * rad, np.sin(an) * rad, zz], -1)
    wrap.path(wf, lambda u: c(0.060 + 0.060 * wp[:, 3]) * np.sin(np.pi * u) ** .8 + 1e-4, alpha=life(ph3, .22, .62) * e_wrap * 0.70, heat=0.28 + 0.10 * wp[:, 4], cut=0.40 * (1 - life(ph3, .3, .6)), extra=1.8 * ph3, norm=lambda u: out(wf(u), .75))
    ph4 = (per + np.arange(NR) / NR) % 1.0
    def nf(u):
        an = c(rp[:, 0] * TAU) + c(3.6 * ph4) + 4.6 * u; rad = (0.60 - 0.16 * c(ph4)) * pull; X_, Y_ = np.cos(an) * rad, np.sin(an) * rad
        return np.stack([PX - 0.03 + X_, Y_, np.maximum(c(0.06 + 0.78 * ph4) + X_ * c(rp[:, 1] - .5) * .5 + 0.05 * u, .02)], -1)
    fine.path(nf, lambda u: 0.0085 * np.sin(np.pi * u) + 1e-4, alpha=life(ph4, .2, .6) * e_wrap * .85, heat=0.20)
    # motes drift up; a few small glints
    n = 1 + (mp[:, 0] > .5); ph6 = (per * n + mp[:, 1]) % 1.0; an = mp[:, 2] * TAU + 1.3 * ph6 * (mp[:, 3] - .3); rad = 0.20 + 0.50 * mp[:, 4]; fade = float(ss(0.45, H0, t) * (1 - ss(H1 + .5, H1 + 1.15, t)))
    P = np.stack([PX - .05 + np.cos(an) * rad, np.sin(an) * rad, 0.05 + 0.75 * mp[:, 5] + (0.32 + .25 * mp[:, 6]) * ph6 + 0.10 * max(fin, 0)], -1)
    mote.place(P, (0.007 + 0.010 * mp[:, 3] ** 2) * np.sin(np.pi * ph6) ** .6 * fade + 1e-5, alpha=(fade > 0.01) * np.ones(NM), heat=0.6)
    ph7 = (per + sp[:, 0]) % 1.0; tw = bump(ph7, 0, .10, .14, .34) * fade; an = sp[:, 1] * TAU; P = body(an, 0.25 + 0.80 * sp[:, 2], 1.5 + .5 * sp[:, 3]); star.place(P, (0.035 + 0.035 * sp[:, 4]) * tw + 1e-5, alpha=(tw > .01) * 1.0)
    orb.place(((mid + K) / 2 + [0.03, 0, 0])[None], 1e-5 + (0.040 + 0.004 * br) * e_flow, alpha=float(e_flow > .01), heat=0.45)
    glow.place(np.array([HL, HR, K + [0.05 + 0.16 * settle, 0, 0]]), np.array([.24, .24, .55]) * (1 + 0.05 * br), alpha=np.array([.55 * e_hand, .55 * e_hand, .42 * e_flow + .20 * settle]))
    g_gr.set(ph=TAU * per, env=e_wrap, sR=0.86 + 0.14 * float(ss(.5, H0, t)), rip=0.34 + 0.62 * float(expo(fin - .30, 2.6)), ripA=0.62 * float(ss(.30, .42, fin) * (1 - ss(.55, 1.12, fin))))
    floor.set(R=0.0, W=0.9, A=0.0, C=0.0); l1.location = (mid[0] + 0.03, 0.02, mid[2] + 0.03); l1.data.energy = (7 + .8 * br) * e_hand; l2.location = (PX - .1, 0.75, 0.75); l2.data.energy = (9 + br) * e_wrap + 7 * settle
run(update, FPS, int(FPS * DUR), 'palm')
