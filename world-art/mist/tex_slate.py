"""Slate for the Mist cliffs: split rock in long flat plates, fine bedding, wet runs, moss on the small lips. python tex_slate.py -> tex/slate_{color,normal,roughness}.png"""
from tex_mist import *
def slate():
    S = 60; w1 = noise(920, 2, 8, 1.2); w2 = noise(921, 6, 110, 1.0); h = noise(922, 2, 6, 1.3) * .35; cr = np.zeros((N, N), F); tone = np.zeros((N, N), F)
    for sd, nx, ny, am, tl in ((923, 5, 11, 1.25, .16), (924, 11, 30, .62, .20), (925, 26, 84, .22, .20)):
        i, e, lx, ly = local(sd, nx, ny, .96, w1 * .016 + w2 * .005, w1 * .012 + w2 * .0045, .5); h = h + rnd(i, sd + 10, -.5, .5) * am + (lx * rnd(i, sd + 20, -.8, .8) + ly * rnd(i, sd + 30, -.6, 1.6)) * S * tl; tone += rnd(i, sd + 40, -1, 1) * .5; k_ = (1 - ss(0, .10 * am + .05, e * S + noise(sd + 50, 40, 400, .6) * .03)) * ss(-.9, .8, noise(sd + 60, 3, 20, 1)); cr = np.maximum(cr, k_ * am ** .6); h = h - k_ * .26 * am
    h = blur(h, 1.3); wy = w1 * .012 + w2 * .003; lam = warp(noise(926, 10, 500, .7, .10, 5.0), 0 * X, wy); fr = noise(927, 10, 700, .95, .8, 1.5); gr = noise(928, 250, 900, .2); h = h + lam * .075 + fr * .05 + gr * .008; lo = blur(h, 1.2 / S * N); gy = np.roll(lo, 6, 0) - np.roll(lo, -6, 0)
    up = ss(.5, 2.0, -gy / gy.std() + .35 * noise(929, 20, 200, .7)); run = ss(.2, 2.0, noise(930, 3, 60, .9, 4.0, .30)); c = flat((.355, .39, .415)) * (1 + tone[..., None] * .085 + lam[..., None] * .06 + fr[..., None] * .06 + gr[..., None] * .04); c = mix(c, (.19, .22, .24), run * .55); c = mix(c, (.55, .58, .58), ss(1.2, 2.4, noise(931, 5, 160, .7, 1.4, .8)) * .32); c = mix(c, (.38, .35, .31), ss(.9, 2.3, noise(932, 2, 16, 1)) * .22); c = mix(c, (.075, .09, .10), np.clip(cr, 0, 1) * .74)
    mo = np.clip(up * ss(-.4, 1.0, noise(933, 2, 20, 1.0)) * .9 + ss(1.6, 2.6, noise(934, 4, 160, .75)) * .35, 0, 1); c = mix(c, (.19, .26, .16), mo * .78); c = mix(c, (.30, .36, .19), mo * ss(.3, 2, noise(935, 30, 400, .6)) * .4); h = h + mo * (.04 + gr * .012)
    out('slate', c * (.40 + .60 * np.exp(-1.0 * np.clip((blur(h, 1.2 / S * N) - h) / 1.1, 0, 1.3)) * ao(h * .35, S))[..., None], h, .54 + mo * .32 + gr * .03 - run * .15, S, .85)
if __name__ == '__main__':
    slate(); Image.open(O + 'slate_color.png').resize((700, 700)).save(W + '/chk/_slate.jpg', quality=88)
