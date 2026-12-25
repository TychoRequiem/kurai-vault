"""Ninjutsu: Chakra Pulse. gather inward -> hold -> clean expanding push."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fx import *
FPS, DUR = 60, 2.35
T0 = 0.80                                   # release
floor = stage(cam_lens=36, bg=((0.013, 0.015, 0.021), (0.036, 0.041, 0.052)), floor=0.052); floor.light_col.default_value = (0.05, 0.30, 1.0, 1)
fig, st, bu = load('figure2'), load('strips'), load('burst')
me_strip, me_card = st['strip'], st['card']
hero = Figure(fig, 'hero', (0.085, 0.095, 0.120), (0.40, 0.42, 0.46), (0.55, 0.52, 0.50))
foes = [Figure(fig, f'foe{i}', (0.30, 0.27, 0.25), (0.16, 0.145, 0.14), (0.42, 0.39, 0.37)) for i in range(2)]
FOE = [(math.radians(158), 1.75, 1.95), (math.radians(14), 1.95, 1.75)]    # azimuth, start radius, push distance

# ---- shells
g_dome = G('dome'); x, y, z = g_dome.obj()
a = y.atan2(x); e = z.min(0.999).asin(); tw, cut, inner = g_dome.knob('tw'), g_dome.knob('cut'), g_dome.knob('inner'); a2 = a + e * 1.15 + tw
def flow(k, ez, s): return g_dome.noise(a2.cos() * k, a2.sin() * k, e * ez + s, 1.0, 2.0, 0.55)
n1 = flow(5.0, 0.45, 3.0); n2 = flow(13.0, 0.8, 9.0)
strand = (1.0 - (n1 * 2.0 - 1.0).abs()).max(0.0) ** 3.0
fr = g_dome.facing(0.5)
rim = fr ** 3.2
d = rim * 1.25 + strand * (0.62 + rim * 0.5) * (0.45 + n2 * 1.0) + z.ss(0.30, 0.0) * 0.30 * (0.4 + n2) - 0.16 + inner * 0.5 - cut * (0.55 + n2 * 1.5) - g_dome.back() * (1.0 - rim) * 0.13
dome = add('dome', strip_faces(bu['dome'], lambda f: f.calc_center_median().z > 1e-4), g_dome.energy(d, BLUE, edge=0.07, hot=2.6, body=1.25))

g_wave = G('wave'); x, y, z = g_wave.obj(); a = y.atan2(x); tw, cut = g_wave.knob('tw'), g_wave.knob('cut'); a2 = a + tw; h = z / 0.415
n1 = g_wave.noise(a2.cos() * 9.0, a2.sin() * 9.0, h * 0.5 + 2.0, 1.0, 2.0, 0.5); n2 = g_wave.noise(a2.cos() * 26.0, a2.sin() * 26.0, h * 0.9 + 7.0, 1.0, 2.0, 0.5)
d = (1.0 - h) * 0.80 + (n1 * 0.8 + n2 * 0.6 - 0.70) * 1.15 - cut * 1.5
wave = add('wave', strip_faces(bu['wave'], lambda f: math.hypot(f.calc_center_median().x, f.calc_center_median().y) > 0.70 + 0.62 * f.calc_center_median().z or f.calc_center_median().z > 0.36), g_wave.energy(d, BLUE, edge=0.07, hot=3.0, body=1.3))

# ---- ground decal: contracting swirl, wavefront, trailing scour lines
g_gr = G('ground'); x, y, z = g_gr.world(); r = (x * x + y * y).sqrt(); a = y.atan2(x)
gR, gA, wR, wA, wC, spin = (g_gr.knob(k) for k in ('gR', 'gA', 'wR', 'wA', 'wC', 'spin'))
def ring(R, w): return (1.0 - ((r - R) / w).abs()).max(0.0)
a3 = a + r * 0.9 + spin; ns = g_gr.noise(a3.cos() * 3.2, a3.sin() * 3.2, r * 0.8, 1.0, 1.0)
gather = (ring(gR, 0.035) * ns.ss(0.35, 0.55) + ring(gR * 0.62, 0.022) * ns.ss(0.62, 0.45)) * gA
nr = g_gr.noise(a.cos() * 16.0, a.sin() * 16.0, r * 0.30, 1.0, 2.0, 0.6); nr2 = g_gr.noise(a.cos() * 46.0, a.sin() * 46.0, r * 0.22, 1.0, 1.0, 0.5)
back = (wR - r) / (wR * 0.75 + 0.05)
trail = back.ss(0.0, 0.03) * (1.0 - back).max(0.0) ** 1.4
front = ring(wR + (nr - 0.5) * 0.035, 0.045 + nr * 0.085) * 1.2 + ring(wR - 0.24, 0.035) * nr.ss(0.35, 0.6) * 0.8
scour = ((nr * 0.55 + nr2 * 0.6) - 0.62 - wC * 0.55) * 2.2 * trail
d = gather.max((front - wC * (0.5 + nr * 1.2)).max(scour) * wA)
gr = add('ground', bu['disc'], g_gr.energy(d, BLUE, edge=0.10, hot=2.0, body=1.1)); gr.scale = (6.5, 6.5, 1); gr.location.z = 0.012

# ---- strips and cards
arcs = Strips('arcs', me_strip, 16, m_line(PALE, 'arc', 1.6), 1)
wisps = Strips('wisps', me_strip, 7, m_ribbon(BLUE, 'wisp', 2.2, 4.0), 2)
spears = Strips('spears', me_strip, 26, m_feather(BLUE, 'spear', 1.5, 1.4, 0.95, 3.2), 3)
hoops = Strips('hoops', me_strip, 7, m_line(PALE, 'hoop', 3.0), 4)
flecks = Strips('flecks', me_strip, 46, m_line(BLUE, 'fleck', 5.0), 5)
motes = Strips('motes', me_strip, 30, m_line(BLUE, 'mote', 5.0), 6)
glow = Cards('glow', me_card, 2, m_glow((0.03, 0.16, 0.85), 'glow'), 7)
orb = Cards('orb', me_card, 1, m_dot(BLUE, 'orb', 7.0), 8)
stars = Cards('stars', me_card, 16, m_star(BLUE, 'star'), 9)
light = lamp('light', (0.18, 0.48, 1.0), 0.5)

# ---- dust and grit
dust_mat = m_dust('dust', (0.07, 0.13, 0.29), (0.34, 0.44, 0.63), (0.03, 0.22, 0.95))
R = rng(5); ND = 28; dust = [add(f'd{i}', bu['puff'], dust_mat, True) for i in range(ND)]
da = (np.arange(ND) + R.rand(ND) * 0.8) / ND * 2 * np.pi; ds = 0.06 + 0.065 * R.rand(ND) ** 1.3; dl = 0.40 + 0.45 * R.rand(ND); dk = R.rand(ND); dr = R.rand(ND, 3) * 6
NC = 34; grit_mat = m_solid('grit', (0.15, 0.155, 0.17), 0.9).mat; chips = [add(f'c{i}', bu['chip_a' if i % 2 else 'chip_b'], grit_mat, True) for i in range(NC)]
ca = R.rand(NC) * 2 * np.pi; cs = 0.035 + 0.075 * R.rand(NC) ** 2; cv = 4.5 + 5.5 * R.rand(NC); cz = 1.4 + 3.2 * R.rand(NC); cr = 0.5 + 0.9 * R.rand(NC); cw = (R.rand(NC, 3) - .5) * 26

# ---- poses
IDLE = dict(pel=(0, 0, .965), prot=(12, 2, 0), crot=(-6, 2, 0), hrot=(-6, 0, 0), hL=(-.27, .06, .90), hR=(.27, .06, .90), eL=(-.5, -1, 0), eR=(.5, -1, 0), hdL=(-.05, .15, -1), hdR=(.05, .15, -1), pnL=(1, 0, 0), pnR=(-1, 0, 0), fL=(-.13, .06, 0), fR=(.14, -.06, 0), fyL=8, fyR=-14)
GATH = dict(IDLE, pel=(0, -.05, .80), prot=(8, 16, 0), crot=(0, 18, 0), hrot=(0, 6, 0), hL=(-.075, .36, 1.05), hR=(.075, .36, 1.05), eL=(-1, -.2, -.5), eR=(1, -.2, -.5), hdL=(.5, .15, .9), hdR=(-.5, .15, .9), pnL=(1, .1, -.4), pnR=(-1, .1, -.4), fL=(-.24, .10, 0), fR=(.25, -.10, 0), fyL=18, fyR=-26)
CLENCH = dict(GATH, pel=(0, -.06, .74), prot=(8, 22, 0), crot=(0, 24, 0), hL=(-.05, .33, .98), hR=(.05, .33, .98))
BURST = dict(GATH, pel=(0, .02, .83), prot=(8, -4, 0), crot=(0, -12, 0), hrot=(0, -6, 0), hL=(-.62, .16, 1.13), hR=(.62, .16, 1.13), eL=(-.3, -1, -.6), eR=(.3, -1, -.6), hdL=(-.55, .15, .85), hdR=(.55, .15, .85), pnL=(-1, .15, -.4), pnR=(1, .15, -.4))
def hero_pose(t):
    p = blend(IDLE, GATH, ss(0.06, 0.48, t)); p = blend(p, CLENCH, ss(0.56, T0 - 0.03, t)); p = blend(p, BURST, expo(t - T0 + 0.02, 22))
    return blend(p, IDLE, ss(1.50, 2.2, t) * 0.92)
GUARD = dict(IDLE, pel=(0, -.02, .86), prot=(20, 8, 0), crot=(0, 6, 0), hrot=(-14, 4, 0), hL=(-.14, .34, 1.18), hR=(.16, .28, 1.12), eL=(-.7, -.3, -1), eR=(.7, -.3, -1), hdL=(.15, .3, 1), hdR=(-.15, .3, 1), fL=(-.17, .20, 0), fR=(.18, -.22, 0), fyL=10, fyR=-30, pnL=(0, -1, 0), pnR=(0, -1, 0))
SHOVED = dict(GUARD, pel=(0, -.20, .74), prot=(8, 30, 0), crot=(0, 22, 0), hrot=(0, -18, 0), hL=(.06, .30, 1.13), hR=(-.05, .34, 1.02), hdL=(.8, .1, .6), hdR=(-.8, .1, .6), fL=(-.22, .34, 0), fR=(.24, -.36, 0))

arcp = rng(21).rand(16, 6); wp = rng(22).rand(7, 5); sp = rng(23).rand(26, 6); hp = rng(24).rand(7, 6); fp = rng(25).rand(46, 6); mp = rng(26).rand(30, 6); qp = rng(27).rand(16, 6)
CORE = np.array([0, 0.33, 1.02])
def c(v): return v[:, None]
def update(t):
    q = t - T0; on = q >= 0
    # camera: slow drift in, one short kick
    k = max(q, 0); kick = math.exp(-9 * k) * (k > 0) * 0.055
    az = math.radians(66 + 5.0 * t); D = 10.7 - 0.35 * ss(0, T0, t) + 0.55 * expo(k, 5) 
    cam = (D * math.cos(az), D * math.sin(az), 3.25); look((cam[0], cam[1], cam[2] + kick * math.sin(k * 95)), (0, 0, 1.10 + kick * math.cos(k * 80)), kick * 0.12 * math.sin(k * 70))
    pose = hero_pose(t); hero.pose(pose); core = (hero.w['hL'] + hero.w['hR']) / 2 if not on else CORE
    ch = ss(0.18, T0, t) * (not on)
    hero.rim(0.15 + 1.3 * ch + 2.6 * math.exp(-5 * k) * on)
    for F, (fa, r0, push) in zip(foes, FOE):
        arrive = 0.03 + r0 / 26; s = q - arrive; mv = expo(s, 4.6); rr = r0 + push * float(mv)
        sh = float(expo(s, 26) * (1 - 0.75 * ss(0.55, 1.35, s))); p = blend(GUARD, SHOVED, sh)
        F.pose(p, (rr * math.cos(fa), rr * math.sin(fa), 0), math.degrees(fa) + 90); F.rim(0.1 + 2.2 * math.exp(-5 * max(s, 0)) * (s > 0))
    # ---- shells
    Rd = 0.42 + 3.25 * float(expo(q, 6.2)); vis = on and q < 0.88
    dome.hide_render = not vis; dome.scale = (Rd, Rd, Rd * 0.80); dome.location = (0, 0, 0.0)
    g_dome.set(tw=-0.9 * float(expo(q, 4)), cut=1.30 * float(ss(0.16, 0.86, q)), inner=math.exp(-30 * k))
    Rw = 0.45 + 3.80 * float(expo(q - 0.015, 5.2)); wave.hide_render = not (on and q < 0.95)
    wave.scale = (Rw, Rw, 1.9 * float(bump(q, -0.01, 0.10, 0.22, 1.0)) + 0.25); g_wave.set(tw=0.5 * float(expo(q, 4)), cut=1.15 * float(ss(0.10, 0.80, q)))
    g_gr.set(gR=2.9 * (1 - float(ss(0.10, T0, t))) ** 1.2 + 0.05, gA=float(bump(t, 0.10, 0.28, T0 - 0.08, T0)), spin=-3.4 * t * t, wR=Rw * 1.03, wA=float(on) * (1 - float(ss(0.75, 1.05, q))), wC=float(ss(0.10, 1.15, q)) * 1.6)
    floor.set(R=max(Rw * 0.9, 0.1), W=0.55 + 0.25 * Rw, A=0.6 * on * math.exp(-3.6 * k), C=0.12 * ch + 0.45 * on * math.exp(-8 * k))
    light.location = (0, 0.25, 1.15); light.data.energy = 90 * ch ** 2 + on * 1100 * math.exp(-9 * k)
    # ---- gather: arcs spiralling in, every strip is its own path seen at delayed times
    def spiral(p, span):
        def fn(u):
            st = c(0.02 + p[:, 0] * 0.34); life = c(0.34 + 0.10 * p[:, 1]); tt = t - (1 - u) * span
            w = np.clip((tt - st) / life, 0, 1); w2 = w ** 1.7; rad = c(1.5 + 1.5 * p[:, 2]) * (1 - w2) + 0.10
            an = c(p[:, 3] * 2 * np.pi) - 4.6 * w ** 1.8 - 0.4 * w; tl = c((p[:, 4] - .5) * 1.5); ta = c(p[:, 5] * 2 * np.pi)
            X_, Y_ = np.cos(an) * rad, np.sin(an) * rad; Z_ = (X_ * np.cos(ta) + Y_ * np.sin(ta)) * np.sin(tl)
            P = np.stack([X_, Y_, np.maximum(Z_ + 1.0, 0.06)], -1); P[..., 1] += 0.33 * w; return P, w
        return fn
    fn = spiral(arcp, 0.11); _, w = fn(np.ones((1, 1)))
    arcs.path(lambda u: fn(u)[0], lambda u: 0.024 * np.sin(np.pi * u ** 1.9) * (0.35 + 1.0 * arcp[:, 2:3]) + 1e-4, alpha=(bump(w[:, 0], 0.0, 0.10, 0.93, 1.0) * (not on)), heat=0.32)
    fm = spiral(mp, 0.045); _, w = fm(np.ones((1, 1)))
    motes.path(lambda u: fm(u)[0], lambda u: 0.017 * np.sin(np.pi * u ** 1.6) + 1e-4, alpha=bump(w[:, 0], 0.0, 0.1, 0.9, 1.0) * (not on), heat=0.6)
    # wisps wrap the body as it charges, then are thrown off
    def wf(u):
        an = c(wp[:, 0] * 6.28) - 5.0 * t - 2.3 * u - 3.0 * ch * ch; zz = c(0.15 + 1.35 * wp[:, 1]) + 0.55 * (u - .5) * c(wp[:, 2] - .3) * 2
        rad = c(0.48 + 0.42 * wp[:, 3]) * (1.35 - 0.55 * ch); return np.stack([np.cos(an) * rad, np.sin(an) * rad + 0.05, np.maximum(zz, .08)], -1)
    wisps.path(wf, lambda u: c(0.09 + 0.10 * wp[:, 4]) * np.sin(np.pi * u) ** 0.8 + 1e-4, alpha=float(ss(0.30, 0.55, t)) * (not on) * 0.9, heat=0.28 + 0.34 * ch, cut=0.25 * (1 - ch), extra=-3.0 * t, side=lambda u: np.array([[[0, 0, 1.0]]]))
    # ---- burst streaks
    s0 = c(sp[:, 0] * 0.05); lf = c(0.26 + 0.30 * sp[:, 1]); az2 = c((np.arange(26) + sp[:, 2] * 0.8) / 26 * 2 * np.pi); el = c(np.where(np.arange(26) % 3 == 0, 0.22 + 0.36 * sp[:, 3], 0.02 + 0.16 * sp[:, 3]))
    far = c(2.9 + 1.3 * sp[:, 4]); w = np.clip((q - s0) / lf, 0, 1); hd = 0.9 + far * expo(q - s0, 8.5); ln = far * 0.42 * (1 - w) ** 0.8 + 0.25
    def sf(u):
        rr = np.maximum(hd - ln * (1 - u), 0.75); return np.stack([np.cos(az2) * np.cos(el) * rr, np.sin(az2) * np.cos(el) * rr, 0.35 * np.exp(-rr) + 0.12 + np.sin(el) * rr * 0.9], -1)
    spears.path(sf, lambda u: c(0.045 + 0.07 * sp[:, 5]) * (1 - w * 0.5) * np.minimum(u * 2.2, 1) * np.minimum((1 - u) * 4.2, 1) ** 0.8 + 1e-4, alpha=((on & (w < 1))[:, 0] & (np.abs(np.sin(az2[:, 0] - math.radians(70))) > 0.30)).astype(float), heat=0.45 - 0.2 * w[:, 0], cut=0.75 * ss(0.35, 1.0, w[:, 0]))
    # ---- thin pale air rings riding outside the shell
    hs = c(hp[:, 0] * 0.10); hw = np.clip((q - hs) / c(0.42 + 0.30 * hp[:, 1]), 0, 1); hr = 0.7 + c(2.9 + 0.9 * hp[:, 2]) * expo(q - hs, 5.0)
    def hf(u):
        an = c(hp[:, 3] * 6.28) + 3.2 * expo(q - hs, 3) + u * c(1.7 + 1.6 * hp[:, 4]) * (1 - 0.6 * hw); tl = c((hp[:, 5] - .5) * 0.55); X_, Y_ = np.cos(an) * hr, np.sin(an) * hr
        return np.stack([X_, Y_, np.maximum(c(0.35 + 0.28 * np.arange(7)) + X_ * np.sin(tl) + 0.3 * hw, 0.08)], -1)
    hoops.path(hf, lambda u: 0.022 * np.sin(np.pi * u) * (1 - hw * 0.7) + 1e-4, alpha=(on & (hw < 1))[:, 0].astype(float), heat=0.45, cut=0.75 * hw[:, 0])
    # ---- flecks: what the shell breaks into
    f0 = c(0.02 + 0.30 * fp[:, 0]); fl = c(0.45 + 0.75 * fp[:, 1]); fa = c(fp[:, 2] * 6.28); fe = c(1.35 * fp[:, 3] ** 1.4)
    def ff(u):
        tt = np.maximum(q - (1 - u) * 0.055, 0); rr = 0.5 + (3.0 + 1.8 * c(fp[:, 4])) * expo(tt, 4.2) ; sw = 0.45 * expo(tt, 2)
        return np.stack([np.cos(fa + sw) * np.cos(fe) * rr, np.sin(fa + sw) * np.cos(fe) * rr, np.maximum(0.15 + np.sin(fe) * rr * 0.78 - 0.25 * tt * tt, 0.04)], -1)
    fw = np.clip((q - f0) / fl, 0, 1); flecks.path(ff, lambda u: c(0.014 + 0.022 * fp[:, 5]) * np.sin(np.pi * u) * (1 - fw) + 1e-4, alpha=(on & (fw > 0) & (fw < 1))[:, 0].astype(float), heat=0.6)
    # ---- core
    pul = 1 + 0.12 * math.sin(t * 60); so = 0.15 * float(ss(0.28, 0.66, t)) * (1 - 0.72 * float(ss(T0 - 0.10, T0 - 0.02, t))) * pul
    orb.place(core[None], so if not on else 1e-4, alpha=float(so > 0.01 and not on), heat=0.6)
    glow.place(np.array([core, [0, 0.1, 1.0]]), np.array([0.9 * ch + 1e-4, 0.6 + 3.2 * float(expo(q, 12))]), alpha=np.array([0.75 * ch, 1.0 * on * math.exp(-11 * k)]))
    # stars: one big anticipation glint, flash, then a few twinkles left on the shell line
    C = np.zeros((16, 3)); sx = np.full(16, 1e-4); al = np.zeros(16)
    b = float(bump(t, T0 - 0.10, T0 - 0.035, T0 - 0.01, T0 + 0.065)); C[0] = core; sx[0] = 1.9 * b + 1e-4; al[0] = b > 0.01
    ta = qp[1:, 0] * 6.28; te = 0.15 + 0.95 * qp[1:, 1]; tr = 2.2 + 1.9 * qp[1:, 2]; tb = 0.10 + 0.55 * qp[1:, 3]; tw_ = bump(q - tb, 0, 0.06, 0.10, 0.34 + 0)
    C[1:] = np.stack([np.cos(ta) * np.cos(te) * tr, np.sin(ta) * np.cos(te) * tr, 0.2 + np.sin(te) * tr * 0.85], -1); sx[1:] = (0.13 + 0.24 * qp[1:, 4] ** 2) * tw_ + 1e-4; al[1:] = tw_ > 0.01
    stars.place(C, sx * np.where(np.arange(16) == 0, 1.25, 1.45), sx, alpha=al)
    # ---- dust rolls out behind the wave, slows, is eaten away
    for i, o in enumerate(dust):
        s = q - 0.03 - 0.05 * dk[i]; w = s / dl[i]
        if s <= 0 or w >= 1.25: o.hide_render = True; continue
        o.hide_render = False; rr = 0.7 + (2.5 + 1.0 * dk[i]) * float(expo(s, 4.4)); z = ds[i] * 1.7 * float(expo(s, 9)) * (1 + 0.9 * w)
        o.location = (math.cos(da[i]) * rr, math.sin(da[i]) * rr, z * 0.45 + 0.18 * w); o.scale = (z * 1.25, z * 1.15, z * 0.9)
        o.rotation_euler = (0.5 * dr[i, 0] / 6, 0.25 * float(expo(s, 3)), dr[i, 2]); o.color = (dk[i], float(ss(0.10, 1.15, w)) * 1.0, 1.6 * math.exp(-3.5 * s), 1)
    for i, o in enumerate(chips):
        if q <= 0: o.hide_render = True; continue
        o.hide_render = False; tf = 2 * cz[i] / 13.0; tt = min(q, tf); slide = 0.55 * float(expo(q - tf, 5)) if q > tf else 0.0
        rr = cr[i] + cv[i] * (1 - math.exp(-1.7 * tt)) / 1.7 + slide; z = max(cz[i] * tt - 6.5 * tt * tt, 0) + cs[i] * 0.3
        sc = cs[i] * (1 - float(ss(1.2, 1.9, q))); o.hide_render = bool(sc < 1e-3); o.scale = (sc,) * 3; o.location = (math.cos(ca[i]) * rr, math.sin(ca[i]) * rr, z); o.rotation_euler = [w * (tt + slide) for w in cw[i]]
run(update, FPS, int(FPS * DUR), 'pulse')
