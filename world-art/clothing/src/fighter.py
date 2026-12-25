"""Outfit 1: village fighter (classic shirt + pants)."""
import sys, os
from parts2d import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAL = {  # shirt, collar/trim, trousers, wraps, leather, glove; sleeves: (kind, end)
    'leaf':  dict(shirt='#3f4341', trim='#50554f', leg='#434746', wrap='#a59b84', leather='#4a3b2d', glove='#24282c'),
    'sand':  dict(shirt='#8a7857', trim='#6d5a40', leg='#55483a', wrap='#a8987a', leather='#5a4027', glove='#3a2f27', sleeveR=('bare', 0), sleeveL=('bare', 0), wrist=62, gloves=0, wrapbody=('#6d5a40', '#a39371')),
    'mist':  dict(shirt='#39434b', trim='#4a565f', trim2='#76828a', leg='#363f46', wrap='#949b9d', leather='#3c3a3a', glove='#252d35', sleeveR=('stripe', 86), sleeveL=('stripe', 86), legwrap=40),
    'storm': dict(shirt='#2c2c31', trim='#46464d', leg='#33333a', wrap='#8d8b89', leather='#3f3330', glove='#212126', sleeveR=('bare', 0), sleeveL=('long', 80), wrist=68),
    'stone': dict(shirt='#4a3d35', trim='#5d4d42', leg='#3f3630', wrap='#94836e', leather='#4d3626', glove='#2c2421', sleeveL=('long', 100), sleeveR=('short', 26), wrist=66),
    'whirl': dict(shirt='#453a3b', trim='#574a4a', leg='#40383a', wrap='#a09481', leather='#4d3626', glove='#2a2224', sleeveR=('short', 48), sleeveL=('short', 48), wrist=68),
    'snow':  dict(shirt='#4c5256', trim='#7d8488', leg='#4a5156', wrap='#aaaca9', leather='#4a4038', glove='#343a3f', sleeveR=('long', 88), sleeveL=('long', 88)),
    'falls': dict(shirt='#3a4442', trim='#4b5752', leg='#3f4846', wrap='#98978a', leather='#46392c', glove='#26302f', sleeveR=('short', 60), sleeveL=('short', 60), wrist=70),
}
def shirt(p, path, seed=11, scale=1):
    t = Template(); c = Canvas(384, 128, seed); r = np.random.default_rng(seed)
    c.layer(np.ones_like(c.H), p['shirt'], 0)
    drape_torso(c, seed=seed)
    # wrapped front: the right panel crosses over the left
    if 'wrapbody' in p:
        for k, (pts, col) in enumerate((([(192, -6), (196, 26), (60, 88), (56, 60)], p['wrapbody'][0]), ([(60, -6), (56, 28), (196, 96), (200, 66)], p['wrapbody'][1]))):
            m = c.poly(pts, .25) * c.rect(60, -4, 196, 104); c.layer(m, col, 1.3, shadow=.6); folds.add(c, ('slA', 'slB')[k], 0, .6, m, 40, 104, soft=1.3); c.hem(m, 1.1, .5)
    over = (0 if 'wrapbody' in p else 1) * c.poly([(60, -4), (131, -4), (138, 14), (160, 52), (171, 100), (171, 132), (60, 132)], .2)
    c.layer(over * c.rect(64, -4, 200, 132), p['shirt'], .9, keep=.92, shadow=.55)
    edge = [(131, 4), (139, 16), (161, 53), (172, 100), (172, 120)]
    if 'wrapbody' not in p:
        d, tt, _ = c.dist(edge); band = sstep(5.4, 4.8, np.abs(d + 2.2)) * c.rect(64, -4, 200, 130)
        c.layer(band, p['trim'], .8, keep=.5); c.seam([(x - 6.3, y) for x, y in edge], .3, stitch=True, off=1.2); c.seam([(x + 1, y) for x, y in edge], .5, .5, False)
    c.seam([(66, 27), (126, 24)], .45, stitch=True); c.seam([(258, 25), (320, 29), (382, 25)], .6, stitch=True, both=True)       # yokes
    for x in (0, 256): c.seam([(x + 32, 8), (x + 32 + (0 if x == 0 else 0), 120)] if x == 0 else [(224, 8), (224, 120)], .55, stitch=True)
    high_collar(c, p['trim'], 9, 133)
    # cloth sash
    m = c.poly([(-9, 99), (393, 99), (393, 116), (-9, 116)]); c.layer(m, p['leather'], 1.5)
    c.ripple(1.0, 1.5, 15, m); c.hem(m, 1.2, .5)
    c.shade(c.rect(-9, 116, 393, 121), .7)
    for x in range(0, 400, 24): c.fold((x + 4, 117), (x + 7, 130), w=2.4, amp=1.1, taper=(.4, .2))
    c.light(form=form_torso(c)); t.torso(c.image(), cap(p['shirt'], w=128, seed=5, collar=p['trim'], hole=True), cap(p['shirt'], w=128, seed=6, tone=.7))
    for side, sd in (('R', 21), ('L', 22)):
        c = Canvas(256, 128, sd); kind, end = p.get('sleeve' + side, ('long', 72)); g = p['glove'] if p.get('gloves', 1) else None
        if kind == 'bare': wr = p.get('wrist', 70); c.wraps(wr, 104, max(2, (104 - wr) // 8), p['wrap'], th=.95); hand(c, 113, g, p['leather'])
        else:
            if end < 72:
                wr = p.get('wrist', 74); c.wraps(wr, 104, max(2, (104 - wr) // 8), p['wrap'], th=.95)
            m = 1 - c.below(end); c.layer(m, p['shirt'], 1.6, shadow=.6)
            if kind == 'stripe':
                for y in range(12, int(end) - 4, 14): c.paint(c.rect(-9, y, 265, y + 6.5), p['trim2'])
            drape_sleeve(c, 0, end - 2, seed=sd); c.seam([(-2, 7), (258, 7)], .6, stitch=True); c.seam([(160, 7), (160, end - 2)], .4, stitch=False)
            q = c.rect(-9, end - 4, 265, end + 2); c.layer(q, p['trim'], 1.0); c.hem(q, 1, .5)
            if end >= 72 and end < 98: w = c.rect(-9, end + 2, 265, 103); c.wraps(end + 2, 103, max(1, int((101 - end) / 7)), p['wrap'], mask=w, th=.95); c.shade(c.rect(-9, end + 2, 265, end + 6), .66)
            hand(c, 113, g, p['leather'])
        if side == 'L': c.mirror()
        c.light(form=form_limb(c)); t.limb(c.image(), side, None if kind == 'bare' else cap(p['shirt'], seed=sd))
    t.save(path, scale); return t

def pants(p, path, seed=31, scale=1):
    t = Template(); c = Canvas(384, 128, seed); r = np.random.default_rng(seed)
    m = c.below(97); c.layer(m, p['leg'], 1)
    for i in range(34): x = i * 11.5 + r.uniform(-3, 3); c.fold((x, 102), (x + r.uniform(-5, 5), 130), bend=r.uniform(-.1, .1), w=2, amp=1.0, mask=m, taper=(.35, .25))
    c.seam([(128, 106), (128, 130)], .6, stitch=True); c.seam([(320, 106), (320, 130)], .6, stitch=True)
    belt(c, 98, 107, p['leather'], '#8b8a86')
    c.light(form=form_torso(c)); t.torso(c.image(), None, cap(p['leg'], w=128, seed=8, tone=.62))
    for side, sd in (('R', 41), ('L', 42)):
        lw = p.get('legwrap', 74); c = Canvas(256, 128, sd); c.wraps(lw - 8, 108, int((116 - lw) / 8), p['wrap'], th=1.0); trouser_leg(c, p['leg'], lw, seed=sd)
        if side == 'R' and lw > 60:   # weapon band on the right thigh
            b = c.poly([(-9, 27), (265, 27), (265, 34), (-9, 34)]); c.layer(b, p['wrap'], .9); c.wraps(26, 35, 2, p['wrap'], mask=b, th=.6)
        c.shade(c.rect(-9, lw, 265, lw + 6), .72); sandal(c)
        if side == 'L': c.mirror()
        c.light(form=form_limb(c), dirt=.32); t.limb(c.image(), side, cap(p['leg'], seed=sd), cap('#17161a', seed=sd, tone=.8))
    t.save(path, scale); return t

if __name__ == '__main__':
    out = ROOT + '/templates'
    for v in (sys.argv[1:] or ['leaf']):
        shirt(PAL[v], f'{out}/fighter_{v}_shirt.png'); pants(PAL[v], f'{out}/fighter_{v}_pants.png')
        from preview import sheet
        sheet(f'{out}/fighter_{v}_shirt.png', f'{out}/fighter_{v}_pants.png', f'{ROOT}/checks/fighter_{v}.jpg')
