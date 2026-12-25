"""Reusable garment pieces drawn on body strips. Torso strip: R 0-64, F 64-192, L 192-256, B 256-384. Limb: outer 0-64, F 64-128, inner 128-192, B 192-256."""
import numpy as np
from cloth import *
import folds

def form_torso(c, top=1.10, bot=.84, edge=.13):
    x = c.x; d = np.minimum.reduce([np.abs(x - e) for e in (0, 64, 192, 256, 384)])
    return lerp(top, bot, c.y / c.h) * (1 - edge * np.exp(-(d / 7) ** 2)) * np.where((x < 64) | ((x > 192) & (x < 256)), .93, 1)
def form_limb(c, top=1.10, bot=.86, edge=.12):
    d = np.minimum.reduce([np.abs(c.x - e) for e in (0, 64, 128, 192, 256)])
    return lerp(top, bot, c.y / c.h) * (1 - edge * np.exp(-(d / 6) ** 2)) * np.where((c.x > 128) & (c.x < 192), .90, 1)

def cap(col, kind='arm', w=64, h=64, seed=0, hole=None, collar=None, tone=1.06, stripe=None):
    """top/bottom faces"""
    c = Canvas(w, h, seed, wrap=False); c.layer(np.ones_like(c.H), col, 0); c.ripple(.5, 5, 9, sharp=.6)
    if stripe: c.seam([(w / 2, 0), (w / 2, h)], .5)
    if collar is not None:
        r = np.hypot((c.x - w / 2) / 27, (c.y - h / 2) / 25); ring = sstep(1.22, 1.12, r)
        c.layer(ring, collar, 1.6); inn = sstep(.95, .88, r); c.D *= 1 - .75 * inn; c.H -= 2 * inn
        if hole: c.cut(inn)
    c.light(form=np.full(c.H.shape, tone), dirt=0); return c.image()

def drape_torso(c, y0=0, waist=101, amp=.8, seed=1, sim=None, shift=0, mask=None):
    folds.add(c, sim or ('toA', 'toB')[seed % 2], y0, amp, mask, shift, waist)

def drape_sleeve(c, y0, y1, amp=.8, seed=2, sim=None, shift=0):
    m = 1 - c.below(y1); folds.add(c, sim or (('slA', 'slB') if y1 < 90 else ('alA', 'alB'))[seed % 2], y0, amp, m, shift, y1)

def hand(c, y=112, glove=None, leather='#2b2622', skinlines=True):
    """fingers stay see-through so the skin tone shows; only soft lines are painted"""
    if glove:
        g = c.rect(-9, y - 12, c.w + 9, y + 3); c.layer(g, glove, .9); c.hem(g, 1.2, .5)
        c.layer(c.rect(74, y - 9, 118, y - 1, 2.5), leather, .7); c.seam([(76, y - 5), (116, y - 5)], .3, stitch=True, off=2.6, both=True)
    if skinlines:
        a = np.zeros_like(c.H)
        for x0 in (64, 192):                                    # finger gaps on the front and back faces of the fist
            for i in (1, 2, 3): a += .50 * np.exp(-((c.x - x0 - i * 16) / .8) ** 2) * sstep(y + 3, y + 7, c.y)
        a += .34 * np.exp(-((c.y - y - 3.6) / 1.6) ** 2)          # contact shadow under the glove
        a += .22 * sstep(121, 128, c.y)
        low = c.A < .5; a = np.clip(a, 0, .6) * low
        c.C = np.where(low[..., None], rgb('#3a2018'), c.C); c.A = np.maximum(c.A, a)

def sandal(c, col='#26272b', sole='#17161a', y=104):
    """open toe: skin stays free on the front face"""
    m = c.rect(-9, y, c.w + 9, 129); c.layer(m, col, 1.0)
    toe = c.poly([(68, 131), (68, 119), (73, 114.5), (119, 114.5), (124, 119), (124, 131)], .3)
    c.H -= 1.0 * toe; c.cut(toe); c.D *= 1 - .35 * np.clip(c.blur(toe, 1.1) - toe, 0, 1)
    low = toe > .5; a = np.zeros_like(c.H)
    for i, x in enumerate((84, 94, 103, 112)): a += .55 * np.exp(-((c.x - x) / .75) ** 2) * sstep(117, 121, c.y)
    a += .45 * np.exp(-((c.y - 115) / 2.2) ** 2)
    for x in (76, 89, 98.5, 107.5, 117): a += -.0 * x
    c.C = np.where(low[..., None], rgb('#3a2018'), c.C); c.A = np.where(low, np.clip(a, 0, .6), c.A)
    s = c.rect(-9, 124.6, c.w + 9, 130); c.layer(s, sole, .7)
    c.seam([(-2, 122.4), (258, 122.4)], .35, stitch=True, off=-1.2)
    c.layer(c.rect(58, 107, 134, 111.5, 1), '#1d1c20', .6)
    c.seam([(224, y + 2), (224, 122)], .5, stitch=True, both=True)

def trouser_leg(c, col, y1=74, seed=3, amp=.8, sim=None, shift=0, wavy=1.6):
    m = 1 - c.below(lambda x: y1 + wavy * np.sin(x / 256 * 6 * np.pi + seed))
    c.layer(m, col, 1.8); folds.add(c, sim or (('lgA', 'lgB') if y1 < 90 else ('llA', 'llB'))[seed % 2], 0, amp, m, shift, y1 + 1)
    c.seam([(0, 0), (0, y1)], .5, stitch=True)
    c.shade(m * sstep(y1 - 8, y1, c.y), .78)
    return m

def belt(c, y0, y1, col, buckle=None, x=128):
    m = c.rect(-9, y0, c.w + 9, y1); c.layer(m, col, 1.4); c.hem(m, .9, .5)
    c.seam([(-2, y0 + 1.5), (c.w + 2, y0 + 1.5)], .25, .4, True, .0); c.seam([(-2, y1 - 1.5), (c.w + 2, y1 - 1.5)], .25, .4, True, .0)
    if buckle:
        c.layer(c.rect(x - 8, y0 - 1.5, x + 8, y1 + 1.5, 1.5), buckle, 1.2, metal=1); c.layer(c.rect(x - 4.5, y0 + 1.5, x + 4.5, y1 - 1.5, 1), '#1b1a1c', .1)
        c.layer(c.rect(x - 1, y0, x + 1, y1, .4), buckle, 1.0, metal=1)

def high_collar(c, col, h=9, split=134, th=1.8):
    m = c.rect(-9, -2, c.w + 9, h); c.layer(m, col, th); c.hem(m, 1.3, .6)
    c.seam([(-2, h - 2.2), (c.w + 2, h - 2.2)], .3, .4, True, 0)
    c.seam([(split, -1), (split - 2, h)], 1.4, .8, False)
