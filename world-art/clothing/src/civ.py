"""Civilian shirts and pants. C2 = colours per outfit and version."""
import sys
from fighter import *
SOCK = '#a39c8a'
C2 = {  # robe, collar band, under shirt, trousers; end = sleeve end (px of 128)
    'shopkeeper':   dict(robe='#4b5257', band='#7e7a70', under='#a39c8a', leg='#403f40', end=52, cord='#8a7f6b'),
    'shopkeeper_b': dict(robe='#5d4a3b', band='#85796a', under='#a39c8a', leg='#423a34', end=52, cord='#7c8078'),
    'cook':         dict(robe='#a29d90', band='#8b867a', under='#77736a', leg='#3f4246', end=56, cord='#5a6068'),
    'elder':        dict(robe='#5b5549', band='#7d7564', under='#a39c8a', leg='#4a463e', end=100),
    'elder_b':      dict(robe='#4a4650', band='#6f6a74', under='#a39c8a', leg='#3f3c44', end=100),
    'villager_a':   dict(robe='#6b6046', band='#4b4434', under='#a39c8a', leg='#4c463b', end=84),
    'villager_a2':  dict(robe='#4b5a5c', band='#354042', under='#a39c8a', leg='#40464a', end=84),
    'villager_a3':  dict(robe='#6a4c43', band='#463530', under='#a39c8a', leg='#4a403c', end=84),
    'villager_b':   dict(robe='#4c5a50', band='#39443d', under='#968f7e', leg='#5a5140', end=50, open=1),
    'villager_b2':  dict(robe='#66543f', band='#4a3e30', under='#968f7e', leg='#45474a', end=50, open=1),
    'child':        dict(robe='#7a6a45', band='#54492f', under='#a39c8a', leg='#4f4a40', end=44, bare=1),
    'child_b':      dict(robe='#536670', band='#3a4950', under='#a39c8a', leg='#4d463e', end=44, bare=1),
}
def shirt2(p, path, seed=51):
    t = Template(); c = Canvas(384, 128, seed); f = np.ones_like(c.H); c.layer(f, p['robe'], 0); drape_torso(c, seed=seed)
    v = c.poly([(110, -4), (146, -4), (128, 34)] if not p.get('open') else [(108, -4), (148, -4), (138, 60), (137, 132), (119, 132), (118, 60)], .3); c.layer(v, p['under'], -.6, shadow=.2); c.woven(v, 1.6, .2)
    lines = ([(108, -4), (128, 33)], [(148, -4), (129, 33), (100, 80), (92, 104), (90, 132)]) if not p.get('open') else ([(106, -4), (116, 60), (117, 132)], [(150, -4), (140, 60), (139, 132)])
    for ln in lines:
        d, _, _ = c.dist(ln); b = sstep(4.4, 3.8, np.abs(d)) * c.rect(64, -4, 192, 132); c.layer(b, p['band'], 1.3, shadow=.6); c.hem(b, 1.1, .5)
    if p.get('open'): [c.layer(c.rect(120, y, 136, y + 2.2), p['band'], .8) for y in (72, 88)]
    c.seam([(320, 8), (320, 122)], .5, stitch=False)
    if p.get('cord'):                                        # the cord that ties the sleeves back, crossed behind
        for ln in ([(262, -4), (320, 52), (384, 92)], [(378, -4), (320, 52), (256, 92)], [(70, -4), (66, 50), (62, 92)], [(186, -4), (190, 50), (194, 92)]):
            d, _, _ = c.dist(ln); b = sstep(2.6, 2.1, np.abs(d)); c.layer(b, p['cord'], 1.3, shadow=.7); c.hem(b, .8, .4)
    high_collar(c, p['band'], 7, 128)
    for x in range(0, 400, 24): c.fold((x + 4, 108), (x + 7, 130), w=2.4, amp=1.1, taper=(.4, .2))
    c.light(form=form_torso(c)); t.torso(c.image(), cap(p['robe'], w=128, seed=5, collar=p['band'], hole=True), cap(p['robe'], w=128, seed=6, tone=.7))
    for side, sd in (('R', 61), ('L', 62)):
        c = Canvas(256, 128, sd); e = p['end']; m = 1 - c.below(e); c.layer(m, p['robe'], 1.6, shadow=.6); drape_sleeve(c, 0, e - 2, seed=sd); n = 3 if e < 60 else 1
        for i in range(n): q = c.rect(-9, e - 7 + i * 3.6 if n > 1 else e - 6, 265, e - 2 + i * 3.6 if n > 1 else e + 1); c.layer(q, p['band'] if n == 1 else p['robe'], 1.1, shadow=.5); c.hem(q, 1.1, .5)
        hand(c, 113, None, '#4a3b2d')
        if side == 'L': c.mirror()
        c.light(form=form_limb(c)); t.limb(c.image(), side, cap(p['robe'], seed=sd))
    t.save(path); return t
def pants2(p, path, seed=71):
    t = Template(); c = Canvas(384, 128, seed); m = c.below(97); c.layer(m, p['leg'], 1); c.light(form=form_torso(c)); t.torso(c.image(), None, cap(p['leg'], w=128, seed=8, tone=.62))
    for side, sd in (('R', 81), ('L', 82)):
        c = Canvas(256, 128, sd); y1 = 62 if p.get('bare') else 100; trouser_leg(c, p['leg'], y1, seed=sd); s = c.below(98)
        if not p.get('bare'): c.layer(s, SOCK, .5); c.shade(c.rect(-9, 98, 265, 102), .7); c.H -= 1.0 * np.exp(-((c.x % 64 - 26) / 1.0) ** 2) * s * (c.y > 108)     # split-toe sock
        q = c.rect(-9, 110, 265, 114.5); c.layer(q, '#776643', 1.2, shadow=.6); c.D *= 1 - .3 * (np.abs((c.x / 3.0 + c.y / 6) % 1 - .5) < .16) * q      # straw strap
        if side == 'L': c.mirror()
        c.light(form=form_limb(c), dirt=.3); t.limb(c.image(), side, cap(p['leg'], seed=sd), cap('#6b5c3c', seed=sd, tone=.8))
    t.save(path); return t
if __name__ == '__main__':
    for n in sys.argv[1:] or C2: shirt2(C2[n], f'{ROOT}/templates/{n}_shirt.png'); pants2(C2[n], f'{ROOT}/templates/{n}_pants.png'); print(n, flush=True)