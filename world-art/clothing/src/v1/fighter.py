"""Outfit 1: village fighter (classic shirt + pants)."""
import sys, os
from parts2d import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAL = {  # shirt, collar/trim, trousers, wraps, leather, glove
    'leaf':  dict(shirt='#484c4a', trim='#5b615c', leg='#4c5150', wrap='#c2b79d', leather='#4a3b2d', glove='#24282c'),
    'sand':  dict(shirt='#4b3b2e', trim='#5d4a38', leg='#55483a', wrap='#c6b48f', leather='#5a4027', glove='#3a2f27'),
    'mist':  dict(shirt='#2f3b46', trim='#3f4f5c', leg='#3a4650', wrap='#b4bcc0', leather='#3c3a3a', glove='#252d35'),
    'storm': dict(shirt='#2b2b31', trim='#3b3b44', leg='#36363d', wrap='#a7a6a5', leather='#3f3330', glove='#212126'),
    'whirl': dict(shirt='#40363a', trim='#54474a', leg='#494043', wrap='#c0b29c', leather='#4d3626', glove='#2a2224'),
    'snow':  dict(shirt='#535a60', trim='#69727a', leg='#5b646a', wrap='#d0d2d0', leather='#4a4038', glove='#343a3f'),
    'falls': dict(shirt='#3c4847', trim='#4e5d58', leg='#45514f', wrap='#b9b8a8', leather='#46392c', glove='#26302f'),
    'stone': dict(shirt='#3d302b', trim='#4f3d35', leg='#463a34', wrap='#b09c84', leather='#4d3626', glove='#2c2421'),
}
def shirt(p, path, seed=11, scale=1):
    t = Template(); c = Canvas(384, 128, seed); r = np.random.default_rng(seed)
    c.layer(np.ones_like(c.H), p['shirt'], 0)
    drape_torso(c, seed=seed)
    # wrapped front: the right panel crosses over the left
    over = c.poly([(60, -4), (131, -4), (138, 14), (160, 52), (171, 100), (171, 132), (60, 132)], .2)
    c.layer(over * c.rect(64, -4, 200, 132), p['shirt'], .9, keep=.92, shadow=.55)
    edge = [(131, 4), (139, 16), (161, 53), (172, 100), (172, 120)]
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
        c = Canvas(256, 128, sd); m = 1 - c.below(72); c.layer(m, p['shirt'], 1.4); drape_sleeve(c, 0, 70, seed=sd)
        c.seam([(-2, 7), (258, 7)], .6, stitch=True); c.seam([(160, 7), (160, 70)], .4, stitch=False)
        q = c.rect(-9, 68, 265, 74); c.layer(q, p['trim'], 1.0); c.hem(q, 1, .5)
        w = c.rect(-9, 74, 265, 103); c.wraps(74, 103, 4, p['wrap'], mask=w, th=.95); c.shade(c.rect(-9, 74, 265, 77.5), .66)
        hand(c, 113, p['glove'], p['leather'])
        if side == 'L': c.mirror()
        c.light(form=form_limb(c)); t.limb(c.image(), side, cap(p['shirt'], seed=sd))
    t.save(path, scale); return t

def pants(p, path, seed=31, scale=1):
    t = Template(); c = Canvas(384, 128, seed); r = np.random.default_rng(seed)
    m = c.below(97); c.layer(m, p['leg'], 1)
    for i in range(34): x = i * 11.5 + r.uniform(-3, 3); c.fold((x, 102), (x + r.uniform(-5, 5), 130), bend=r.uniform(-.1, .1), w=2, amp=1.0, mask=m, taper=(.35, .25))
    c.seam([(128, 106), (128, 130)], .6, stitch=True); c.seam([(320, 106), (320, 130)], .6, stitch=True)
    belt(c, 98, 107, p['leather'], '#8b8a86')
    c.light(form=form_torso(c)); t.torso(c.image(), None, cap(p['leg'], w=128, seed=8, tone=.62))
    for side, sd in (('R', 41), ('L', 42)):
        c = Canvas(256, 128, sd); c.wraps(66, 108, 5, p['wrap'], th=1.0); trouser_leg(c, p['leg'], 74, seed=sd)
        if side == 'R':   # weapon band on the right thigh
            b = c.poly([(-9, 27), (265, 27), (265, 34), (-9, 34)]); c.layer(b, p['wrap'], .9); c.wraps(26, 35, 2, p['wrap'], mask=b, th=.6)
        c.shade(c.rect(-9, 74, 265, 80), .72); sandal(c)
        if side == 'L': c.mirror()
        c.light(form=form_limb(c), dirt=.32); t.limb(c.image(), side, cap(p['leg'], seed=sd), cap('#17161a', seed=sd, tone=.8))
    t.save(path, scale); return t

if __name__ == '__main__':
    out = ROOT + '/templates'
    for v in (sys.argv[1:] or ['leaf']):
        shirt(PAL[v], f'{out}/fighter_{v}_shirt.png'); pants(PAL[v], f'{out}/fighter_{v}_pants.png')
        from preview import sheet
        sheet(f'{out}/fighter_{v}_shirt.png', f'{out}/fighter_{v}_pants.png', f'{ROOT}/checks/fighter_{v}.jpg')
