"""Outfits 2-7: classic shirt + pants templates. Colours are the design colours; cloth.pre() makes the upload version."""
import sys, os
from fighter import *

def body(p, seed, sim, folds_amp=.8, waist=101, top=None):
    c = Canvas(384, 128, seed); c.layer(np.ones_like(c.H), p, 0); drape_torso(c, seed=seed, sim=sim, amp=folds_amp, waist=waist); return c
def sash2d(c, y0, y1, col):
    m = c.rect(-9, y0, 393, y1); c.layer(m, col, 1.5); c.ripple(1.0, 1.4, 14, m); c.hem(m, 1.2, .5); c.shade(c.rect(-9, y1, 393, y1 + 5), .72)
def limbs(t, fn, topcol, seeds, form_dirt=.22, bottom=None):
    for side, sd in zip('RL', seeds):
        c = Canvas(256, 128, sd); fn(c, sd, side)
        if side == 'L': c.mirror()
        c.light(form=form_limb(c), dirt=form_dirt); t.limb(c.image(), side, cap(topcol, seed=sd) if topcol else None, cap(bottom, seed=sd, tone=.8) if bottom else None)
def fingers(c, y=112): hand(c, y, None)

# ---- 2 academy student: short jacket over light mesh, shorts
def student(out):
    J, T_, S, N = '#8a7a5c', '#4a463f', '#45484a', '#26262a'
    t = Template(); c = body(J, 2, 'toB'); c.cut(c.poly([(112, -4), (144, -4), (129.5, 22), (126.5, 22)], .2)); v = c.poly([(110, -4), (146, -4), (129.5, 25), (126.5, 25)], .2)
    c.A *= 1; c.H *= 1; ne = Canvas(384, 128, 3); ne.netting(np.ones_like(ne.H), 5, N); k = v[..., None]; c.C = lerp(c.C, ne.C, k); c.A = lerp(c.A, ne.A, v); c.H = lerp(c.H, ne.H, v); c.D = lerp(c.D, .85, v)
    for a, b in (((107, -4), (126, 27)), ((149, -4), (130, 27))): d, _, _ = c.dist([a, b]); m = sstep(3.4, 2.8, np.abs(d)) * (c.y < 30); c.layer(m, T_, 1.0); c.seam([a, b], .3, .4, True, 0)
    m = c.rect(124.5, 24, 131.5, 130); c.layer(m, T_, 1.0); c.hem(m, 1, .4); c.seam([(128, 26), (128, 128)], .8, .5, False)
    yk = c.poly([(-9, 7), (107, 7), (109, 14), (64, 24), (-9, 24)], .2); c.seam([(64, 26), (114, 22)], .5, .5, True, 1.2, True); c.seam([(142, 22), (192, 26)], .5, .5, True, 1.2, True); c.seam([(258, 24), (320, 28), (382, 24)], .5, .5, True, 1.2, True)
    for x in (74, 150): m = c.rect(x, 78, x + 32, 97, 1.5); c.layer(m, J, 1.1); c.hem(m, 1, .4); c.layer(c.rect(x - 1, 76, x + 33, 82.5, 1), T_, 1.0)
    m = c.rect(-9, 112, 393, 134); c.layer(m, T_, 1.0); c.hem(m, 1, .5); c.H += .5 * np.sin(c.x / 2.4 * 2 * np.pi) * m; c.light(form=form_torso(c)); t.torso(c.image(), cap(J, w=128, seed=5, collar=T_, hole=True), cap(T_, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        c.netting(c.rect(-9, 40, 265, 74), 5, N); m = 1 - c.below(46); c.layer(m, J, 1.6, shadow=.5); folds.add(c, ('slA', 'slB')[sd % 2], 0, .8, m, 0, 47); q = c.rect(-9, 42, 265, 48); c.layer(q, T_, .9); c.hem(q, 1, .5); c.seam([(-2, 7), (258, 7)], .5, .5, True, 1.2)
        q = c.rect(-9, 72, 265, 76); c.layer(q, N, .8); c.hem(q, .8, .4); w = c.rect(-9, 94, 265, 108); c.wraps(94, 108, 2, '#c2b79d', mask=w, th=.9); fingers(c, 114)
    limbs(t, arm, J, (51, 52)); t.save(out + 'student_shirt.png')
    t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, S, 1); folds.add(c, 'lgA', 97, .6, m, 0, 140); belt(c, 98, 107, '#5a4330', '#8b8a86'); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(S, w=128, seed=8, tone=.62))
    def leg(c, sd, side):
        c.netting(c.rect(-9, 48, 265, 74), 5, N); c.wraps(74, 108, 4, '#c2b79d', th=1.0); m = 1 - c.below(54); c.layer(m, S, 1.8, shadow=.55); folds.add(c, ('lgA', 'lgB')[sd % 2], 0, .75, m, 0, 55); q = c.rect(-9, 49.5, 265, 55); c.layer(q, S, .7); c.hem(q, .9, .5); c.seam([(0, 0), (0, 50)], .5, .5, True, 1.2); sandal(c)
    limbs(t, leg, S, (61, 62), .3, '#17161a'); t.save(out + 'student_pants.png')

# ---- 3 elite guard: sleeveless, long gloves
def guard2d(out):
    K, K2, G, W_ = '#34363a', '#45484d', '#2a2a2d', '#5b5a5a'
    t = Template(); c = body(K, 4, 'toA', .6); c.H += .30 * np.sin(c.x / 3.2 * 2 * np.pi) * (c.rect(40, 9, 88, 101) + c.rect(168, 9, 216, 101) + c.rect(232, 9, 280, 101) + c.rect(360, 9, 400, 101))
    for x in (88, 168, 280, 360): c.seam([(x, 9), (x, 101)], .6, .5, True, 1.2, True)
    high_collar(c, K2, 10, 128); belt(c, 100, 110, '#3a2d22', '#94938e'); c.shade(c.rect(-9, 110, 393, 114), .75); c.light(form=form_torso(c)); t.torso(c.image(), cap(K, w=128, seed=5, collar=K2, hole=True), cap(K, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        m = 1 - c.below(lambda x: 9 + 1.0 * np.sin(x / 256 * 4 * np.pi)); c.layer(m, K, 1.4); q = c.rect(-9, 6, 265, 11); c.layer(q, K2, .9); c.hem(q, .9, .5)
        m = c.rect(-9, 50, 265, 114); c.layer(m, G, 1.2, shadow=.35); folds.add(c, ('slA', 'slB')[sd % 2], 50, .55, m, 0, 114); q = c.rect(-9, 49, 265, 55); c.layer(q, '#3a2d22', .9); c.hem(q, .9, .4); c.layer(c.rect(28, 50, 36, 54, .8), '#94938e', .7, metal=1); c.seam([(160, 55), (160, 112)], .5, .5, True, 1.2); c.layer(c.rect(74, 103, 118, 110, 2), '#3a2d22', .8); fingers(c, 113)
    limbs(t, arm, K, (71, 72), .12); t.save(out + 'guard_shirt.png')
    t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, K, 1); folds.add(c, 'lgB', 97, .6, m, 0, 140); belt(c, 98, 107, '#3a2d22', '#94938e'); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(K, w=128, seed=8, tone=.62))
    def leg(c, sd, side):
        c.wraps(66, 108, 5, W_, th=1.0); trouser_leg(c, K, 72, seed=sd); q = c.poly([(64 + 8, 40), (120, 40), (118, 58), (96, 63), (74, 58)], .2); c.layer(q, K2, 1.4); c.hem(q, 1.3, .7); c.seam([(74, 47), (118, 47)], .5, .5, True, 1.1); sandal(c)
    limbs(t, leg, K, (73, 74), .28, '#17161a'); t.save(out + 'guard_pants.png')

# ---- 4 desert fighter: layered linen
def desert(out):
    L1, L2, L3, B = '#b7a57f', '#8f7753', '#cdbf9d', '#5a4330'
    t = Template(); c = body(L1, 3, 'toB', .85)
    for k, (pts, col) in enumerate((([(192, -6), (196, 26), (60, 88), (56, 60)], L2), ([(60, -6), (56, 28), (196, 96), (200, 66)], L3))):       # crossed layers
        m = c.poly(pts, .25) * c.rect(60, -4, 196, 104); c.layer(m, col, 1.3, shadow=.6); folds.add(c, ('slA', 'slB')[k], 0, .65, m, 40, 104); c.hem(m, 1.1, .5)
    m = c.poly([(252, 20), (388, 58), (388, 84), (252, 46)], .25) * c.rect(256, -4, 384, 104); c.layer(m, L2, 1.2, shadow=.55); c.ripple(.9, 2, 16, m); c.hem(m, 1, .5)
    high_collar(c, L3, 8, 140); sash2d(c, 98, 114, B); c.light(form=form_torso(c), dirt=.3); t.torso(c.image(), cap(L1, w=128, seed=5, collar=L3, hole=True), cap(L1, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        c.wraps(70, 109, 5, L3, th=1.05); m = 1 - c.below(74); c.layer(m, L1, 1.8); drape_sleeve(c, 0, 73, seed=sd, amp=.85); q = c.rect(-9, 26, 265, 33); c.layer(q, L2, 1.0); c.ripple(.8, 1.2, 10, q); c.hem(q, .9, .4); c.shade(c.rect(-9, 74, 265, 78), .7); c.layer(c.rect(-9, 106, 265, 110), B, .8); fingers(c, 111)
    limbs(t, arm, L1, (81, 82), .3); t.save(out + 'desert_shirt.png')
    P = '#75664e'; t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, P, 1); folds.add(c, 'lgA', 97, .6, m, 0, 140); sash2d(c, 98, 108, B); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(P, w=128, seed=8, tone=.62))
    def leg(c, sd, side): c.wraps(68, 108, 5, L3, th=1.0); trouser_leg(c, P, 76, seed=sd, amp=.95); c.shade(c.rect(-9, 76, 265, 81), .72); sandal(c, '#4a3a2b', '#231b15')
    limbs(t, leg, P, (83, 84), .4, '#231b15'); t.save(out + 'desert_pants.png')

# ---- 5 wanderer: long dark coat with wide sleeves
def wanderer(out):
    K, K2, I = '#4c4a4e', '#3b393d', '#66605a'
    t = Template(); c = body(I, 5, 'toA', .7); high_collar(c, K2, 9, 130); belt(c, 99, 108, '#3a2d22', '#94938e'); c.light(form=form_torso(c)); t.torso(c.image(), cap(K, w=128, seed=5, collar=K2, hole=True), cap(K, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        m = c.rect(-9, 98, 265, 113); c.layer(m, '#2a282a', .4); c.wraps(100, 113, 2, '#8d8577', mask=c.rect(-9, 100, 265, 113)); m = 1 - c.below(103); c.layer(m, K, 2.2, shadow=.75, sr=2.4); drape_sleeve(c, 0, 104, seed=sd, amp=.95); q = c.rect(-9, 97, 265, 104); c.layer(q, K2, .9); c.hem(q, 1.1, .6); c.seam([(-2, 7), (258, 7)], .6, .5, True, 1.2); c.seam([(224, 7), (224, 97)], .5, .5, True, 1.2); fingers(c, 113)
    limbs(t, arm, K, (91, 92), .3); t.save(out + 'wanderer_shirt.png')
    P = '#3d3b3e'; t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, P, 1); folds.add(c, 'lgB', 97, .6, m, 0, 140); belt(c, 98, 107, '#3a2d22', '#94938e'); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(P, w=128, seed=8, tone=.62))
    def leg(c, sd, side): c.wraps(66, 108, 5, '#7b7468', th=1.0); trouser_leg(c, P, 74, seed=sd); sandal(c)
    limbs(t, leg, P, (93, 94), .4, '#17161a'); t.save(out + 'wanderer_pants.png')

# ---- 6 medic: pale coat sleeves over a muted green shirt
def medic(out):
    W, W2, G, P = '#bfbaad', '#a9a497', '#5c6b62', '#4b4f50'
    t = Template(); c = body(G, 6, 'toB', .75); c.seam([(128, 9), (128, 100)], .8, .5, True, 1.4, True); high_collar(c, '#48554d', 9, 128); sash2d(c, 100, 114, '#6f7f73'); c.light(form=form_torso(c)); t.torso(c.image(), cap(G, w=128, seed=5, collar='#48554d', hole=True), cap(G, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        c.wraps(92, 110, 2, '#d8d2c2', mask=c.rect(-9, 92, 265, 110)); m = 1 - c.below(94); c.layer(m, W, 1.8, shadow=.6); drape_sleeve(c, 0, 95, seed=sd, amp=.75); q = c.rect(-9, 84, 265, 95); c.layer(q, W, 1.0); c.hem(q, 1.1, .5); c.seam([(-2, 86), (258, 86)], .4, .5, True, 0); c.seam([(-2, 7), (258, 7)], .5, .5, True, 1.2)
        q = c.rect(-9, 30, 265, 38); c.layer(q, G, 1.0); c.hem(q, 1.0, .5); fingers(c, 112)
    limbs(t, arm, W, (95, 96), .12); t.save(out + 'medic_shirt.png')
    t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, P, 1); folds.add(c, 'lgA', 97, .6, m, 0, 140); belt(c, 98, 107, '#5a4330', '#94938e'); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(P, w=128, seed=8, tone=.62))
    def leg(c, sd, side): c.wraps(66, 108, 5, '#c9c4b6', th=1.0); trouser_leg(c, P, 74, seed=sd); sandal(c)
    limbs(t, leg, P, (97, 98), .28, '#17161a'); t.save(out + 'medic_pants.png')

# ---- 7 training: loose shirt, mesh sleeves, wrapped forearms
def training(out):
    S, S2, P, N = '#8f918c', '#5c5e5c', '#464748', '#232327'
    t = Template(); c = body(S, 7, 'toA', .95); v = c.poly([(110, -4), (146, -4), (130, 17), (126, 17)], .2); ne = Canvas(384, 128, 3); ne.netting(np.ones_like(ne.H), 5, N); c.C = lerp(c.C, ne.C, v[..., None]); c.A = lerp(c.A, ne.A, v); c.H = lerp(c.H, ne.H, v)
    for a, b in (((107, -4), (127, 19)), ((149, -4), (129, 19))): d, _, _ = c.dist([a, b]); m = sstep(2.6, 2.0, np.abs(d)) * (c.y < 20); c.layer(m, S2, .9)
    c.seam([(128, 19), (128, 36)], .8, .5, True, 1.4, True); [c.layer(c.rect(121, y, 135, y + 1.7, .5), S2, .7) for y in (23, 29)]; c.seam([(258, 22), (320, 26), (382, 22)], .5, .5, True, 1.2)
    sash2d(c, 99, 113, '#4a3b30'); c.light(form=form_torso(c), dirt=.32); t.torso(c.image(), cap(S, w=128, seed=5, collar=S2, hole=True), cap(S, w=128, seed=6, tone=.7))
    def arm(c, sd, side):
        c.netting(c.rect(-9, 30, 265, 72), 5, N); m = 1 - c.below(lambda x: 37 + 1.2 * np.sin(x / 256 * 6 * np.pi)); c.layer(m, S, 1.9, shadow=.6); folds.add(c, ('slB', 'slA')[sd % 2], 0, .85, m, 0, 39); c.seam([(-2, 34), (258, 34)], .4, .5, True, 0); c.seam([(-2, 6), (258, 6)], .5, .5, True, 1.2); w = c.rect(-9, 70, 265, 110); c.wraps(70, 110, 5, '#bdb39d', mask=w, th=1.05); fingers(c, 111)
    limbs(t, arm, S, (101, 102), .25); t.save(out + 'training_shirt.png')
    t = Template(); c = Canvas(384, 128, 9); m = c.below(97); c.layer(m, P, 1); folds.add(c, 'lgB', 97, .7, m, 0, 140); sash2d(c, 98, 108, '#4a3b30'); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(P, w=128, seed=8, tone=.62))
    def leg(c, sd, side): c.wraps(66, 108, 5, '#bdb39d', th=1.0); trouser_leg(c, P, 78, seed=sd, amp=1.0); q = c.poly([(74, 40), (112, 37), (116, 58), (78, 60)], .2) if side == 'R' else 0; (c.layer(q, '#5d5a52', .9), c.hem(q, .8, .3), c.seam([(76, 42), (110, 39), (114, 56), (80, 58), (76, 42)], .3, .4, True, 0)) if side == 'R' else 0; sandal(c)
    limbs(t, leg, P, (103, 104), .4, '#17161a'); t.save(out + 'training_pants.png')

ALL = dict(student=student, guard=guard2d, desert=desert, wanderer=wanderer, medic=medic, training=training)
if __name__ == '__main__':
    o = ROOT + '/templates/'
    for n in sys.argv[1:] or ALL:
        if n in PAL: shirt(PAL[n], o + f'fighter_{n}_shirt.png'); pants(PAL[n], o + f'fighter_{n}_pants.png')
        else: ALL[n](o)
        print(n, flush=True)
