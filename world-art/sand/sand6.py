"""Sand village kit, sixth file (2026-12-22): walk-in training hall, tea house and clinic; puppet workshop, glassworks, wind shrine, practice ring.
heavy.ps1 blender sand6.py <log> prev <name> [camZ lookZ] <names> | export <file> <names>.   Interiors: <kind>in, same pivot as the house."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2, sand5
from sand5 import *
from sand import IN, balcony, catcher
TILE.update(glassa=8, glassb=8, glow=8)
def arcwall(k, c, R, ri, a0, a1, h=3.2):
    """low curved sill wall in an opening"""
    k.ring('adobe', [(R + .5, -1), (R + .45, h - .4), (R + .1, h), (ri - .1, h), (ri - .45, h - .4), (ri - .4, 0)], max(3, int((a1 - a0) / 7)), c, None, [.6, 1, 1, 1, .9, .6], math.radians(a0), math.radians(a1))
def spandrel(k, f, half, top, w, h, t, out=-1.2):
    """plaster behind the round portal: closes the square corners of the wall opening"""
    R = w / 2 + t; sp = h + t - R; X = [half * .3 + (half + .6 - half * .3) * i / 8 for i in range(9)]; b = lambda x: sp + math.sqrt(max(0, R * R - x * x)) - .5
    for s in (-1, 1):
        for x0, x1 in zip(X, X[1:]):
            if min(b(x0), b(x1)) < top + .5: q = [f(s * x0, out, min(b(x0), top + .5)), f(s * x1, out, min(b(x1), top + .5)), f(s * x1, out, top + .5), f(s * x0, out, top + .5)]; fq(k, 'adobe', q, f.n, .9); fq(k, 'adobe', [v - f.n * .4 for v in q], -f.n, .7)
def beams(k, c, r, z, n=3, sd=0):
    for i in range(n): a = pi * (i + .3) / n + sd; k.beam('timber', (c[0] - r * math.cos(a), c[1] - r * math.sin(a), z), (c[0] + r * math.cos(a), c[1] + r * math.sin(a), z), .8, .9, .1, .7)
def bp(n, sd, i, r):
    """point under beam i of beams(), so a lamp hangs from wood"""
    a = pi * (i + .3) / n + sd; return r * math.cos(a), r * math.sin(a)
def hanglamp(k, x, y, z0, z, s=1.0):
    k.beam('iron', (x, y, z0), (x, y, z + 2.2 * s), .08, .08, 0); k.ring('paper', [(.4 * s, z), (.8 * s, z + .5 * s), (.88 * s, z + 1.1 * s), (.7 * s, z + 1.8 * s), (.35 * s, z + 2.1 * s)], 12, (x, y), 1, [.85, 1, 1, 1, .9]); [k.ring('timber', [(0, q), (.45 * s, q), (.45 * s, q + .14), (0, q + .15)], 9, (x, y), 1, [.6] * 4) for q in (z - .1, z + 2.05 * s)]
def table(k, x, y, w=4.4, d=2.4, a=0, h=1.5, z=.24, cush=True):
    R = Matrix.Rotation(math.radians(a), 3, 'Z'); P = lambda u, v, q: V((x, y, z)) + R @ V((u, v, q)); k.box('timber', P(0, 0, h), (w, d, .26), R, .07); [k.box('timber', P(s * (w / 2 - .4), q * (d / 2 - .35), h / 2 - .1), (.32, .32, h), R, .04) for s in (-1, 1) for q in (-1, 1)]
    if cush: [k.box(random.choice(('cloth', 'ochre', 'linen')), P(u, s * (d / 2 + 1.3), .25), (1.7, 1.6, .5), R, .2) for s in (-1, 1) for u in ((-1.1, 1.1) if w > 4 else (0,))]
    return P
def shelf(k, f, w=8, h=9, rows=4, fill='jars'):
    [k.box('timber', f(s * w / 2, .6, h / 2), (.35, 1.6, h), f.R, .05) for s in (-1, 1)]; k.box('timber', f(0, -.12, h / 2), (w, .14, h - .4), f.R, 0, .5)
    for r in range(rows):
        z = 1.0 + r * (h - 1.6) / max(1, rows - 1); k.box('timber', f(0, .6, z), (w, 1.6, .2), f.R, .03); x = -w / 2 + .7
        while x < w / 2 - .5:
            q = f(x, .6, z + .1)
            if fill == 'jars': m = random.choice(('clayr', 'clayo', 'horn', 'adobe')); s = U(.32, .46)
            elif fill == 'glass': m = random.choice(('glassa', 'glassb', 'glassa')); s = U(.3, .48)
            else: m = random.choice(('clayr', 'horn', 'glassa', 'clayo')); s = U(.2, .32)
            if r < rows - 1: k.ring(m, [(0, q.z), (.6 * s, q.z), (s, q.z + .9 * s), (.85 * s, q.z + 1.9 * s), (.35 * s, q.z + 2.5 * s), (.5 * s, q.z + 2.9 * s), (0, q.z + 2.85 * s)], 8, (q.x, q.y), 1, [.6, .7, 1, 1, .85, 1, .5])
            x += 2.2 * s + .25
def fan(k, f, w, h, m='cloth', n=6):
    """flat hanging sign cloth with straight foot"""
    k.beam('timber', f(-w / 2 - .4, 1.5, 0), f(w / 2 + .4, 1.5, 0), .28, .28, .04); [k.beam('timber', f(s * w * .3, -.6, 0), f(s * w * .3, 1.6, 0), .22, .22, .03) for s in (-1, 1)]; G = lambda i, j: f(-w / 2 + w * i / n, 1.62 + .1 * math.sin(i * 1.3 + j) * j / 5, -h * j / 5); sheet(k, G, n, 5, m, .1)

# ---------- training hall
def dojo():
    """wide low drum with a raised light dome; big open door, trained sand ring inside"""
    k = Kit('dojo'); random.seed(31); t = Tw(k, 27, (0, 0), 48); t.body(25.6, 17, .9).lip(1.5, 2.3).step(20).body(19, 8.5, .5, 3).lip(1.2, 1.8).dome(6.5, 6); t.shell([(-104.5, -75.5)], 11.6, 22.6, 16.2); t.band(2.8, 1.0, .25); [t.slits(a, 8.4, 5, 1.3, 2.6) for a in (-150, -30, 0, 180)]; [t.slits(a, 8.4, 4, 1.3, 2.6) for a in (40, 140)]; t.slitrow(22.6, 4, 9, a0=-90, w=1.5, h=3.0); torons(k, t, 15.0, 22, L=2.2, r=.34)
    portal(k, t.fr(-90, 0), 9.4, 10.4, 2.1, 2.6, False, light=False); spandrel(k, t.fr(-90, 0), 6.6, 11.6, 9.4, 10.4, 2.1, -1.7); f = t.fr(-90, 0); [lamp(k, Fr(f(s * 8.4, .1, 9.5), f.n), .4) for s in (-1, 1)]; [flagcloth(k, t.fr(-90 + s * 27, 14.4), 3.8, 10, 'cloth') for s in (-1, 1)]
    k.beam('timber', (0, 0, t.z - .5), (0, 0, t.z + 7), .5, .5, .06); [k.ring('bronze', [(.1, t.z + q), (r, t.z + q + r * .6), (.1, t.z + q + r * 1.2)], 12, (0, 0), 1, [.7, 1, 1]) for q, r in ((1.2, 1.2), (3.6, .8))]
    for s in (-1, 1): but(k, s * 12.6, -25.4, 13, 2.2, 1.3, 2.6)
    k.box('clayr', (0, -31.6, .1), (15, 5, .7), bev=.1); k.box('clayr', (0, -35, -.15), (18, 5, .6), bev=.1); wob(k, .35, .03)
    I = Kit('dojoin'); random.seed(9); I.ring('trim', [(12.6, .1), (12.6, 1.0), (12.2, 1.15), (11.4, 1.15), (11.2, .9), (11.2, .3)], 44, (0, 0), 6, [.6, 1, 1, 1, .9, .5]); I.ring('dune', [(11.3, .62), (6, .78), (0, .7)], 40, (0, 0), 4, [.85, 1, 1])
    I.ring('clayr', [(22.7, .2), (12.2, .21)], 44, (0, 0), 7, [.55, .55])
    for r0, r1, n in ((12.65, 17.6, 26), (17.7, 22.5, 34)):
        for i in range(n): b0, b1 = 2 * pi * i / n + .04 / r1, 2 * pi * (i + 1) / n - .04 / r1; P = lambda r, b: V((r * math.cos(b), r * math.sin(b), .27)); fq(I, 'clayr', [P(r0, b0), P(r1, b0), P(r1, b1), P(r0, b1)], (0, 0, 1), U(.7, 1))
    W = lambda a, r=22.5: Fr(V((r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0)), (-math.cos(math.radians(a)), -math.sin(math.radians(a)), 0)); I.ring('trim', [(22.5, .2), (22.4, 4.0), (22.1, 4.1), (22.1, 4.6), (22.7, 4.65)], 44, (0, 0), round(2 * pi * 22.5 / TILE['trim']), [.6, .9, 1, 1, 1], math.radians(254), math.radians(-74))
    I.ring('adobe', [(22.6, .2), (22.6, 2.0), (20.4, 2.0), (20.2, 1.7), (20.2, .2)][::-1], 26, (0, 0), None, [.6, .95, 1, 1, .8], math.radians(38), math.radians(142))   # seat step along the back
    for a in (55, 72, 90, 108, 125): f = W(a, 21.4); I.box(random.choice(('cloth', 'ochre')), f(0, 0, 2.2), (2.6, 1.7, .45), f.R, .2)
    for a in (165, 15):   # rack with wooden swords and staffs
        f = W(a, 21.6); [I.box('timber', f(s * 3.8, .3, 3.4), (.4, .7, 6.4), f.R, .06) for s in (-1, 1)]; [I.box('timber', f(0, .35, z), (8.4, .4, .4), f.R, .06) for z in (1.6, 5.4)]
        for i in range(8): x = -3 + .86 * i; I.tube('timber' if i % 3 else 'trim', [f(x, .95, .5), f(x + U(-.1, .1), .55, U(6.2, 8.6))], [.16, .1], 6, U(.8, 1.1), True, 1)
    for a in (198, -18): f = W(a, 21.9); [(I.disc('timber', f(x, .3, 5.4), f.n, 1.7, .5, 18, .95), I.disc('linen', f(x, .58, 5.4), f.n, 1.25, .1, 18, 1), I.disc('cloth', f(x, .66, 5.4), f.n, .55, .1, 14, 1)) for x in (-2.3, 2.3)]
    for i, (x, y) in enumerate(((-15.8, 5.5), (-16.6, -1.5), (15.8, 5.5), (16.6, -1.5))):   # striking posts bound with rope
        I.tube('timber', [V((x, y, .1)), V((x, y, 6.6))], .55, 9, 1, True, 1); I.ring('rope', [(.6, 3.0), (.74, 3.2), (.74, 5.4), (.6, 5.6)], 12, (x, y), 1); s = 1 if x < 0 else -1; [I.tube('timber', [V((x, y, z)), V((x + s * 2.0 * math.cos(q), y + 2.0 * math.sin(q), z + .1))], .16, 6, .9, True, 1) for z, q in ((4.4, .5), (3.4, -.5), (5.6, 0))]
    beams(I, (0, 0), 22.4, 15.6, 5); [hanglamp(I, *bp(5, 0, i, 9.5), 15.4, 9.4, 1.1) for i in (1, 4, 6, 9)]; f = W(90, 22.2); f.p = f.p + UPZ * 13.6; flagcloth(I, f, 6, 8, 'ochre'); f = W(150, 21.0); I.disc('timber', f(0, 1.4, 3.2), f.d, 1.9, 3.0, 18, .9); I.disc('horn', f(1.52, 1.4, 3.2), f.d, 1.75, .1, 18, 1); I.disc('horn', f(-1.52, 1.4, 3.2), f.d, 1.75, .1, 18, 1); [I.box('timber', f(x, 1.4, .8), (.4, 2.6, 1.6), f.R, .06) for x in (-1, 1)]
    IN['dojo'] = I; return k

# ---------- tea house and inn
def tea():
    """tea room below with two wide window openings, guest rooms above behind a round balcony"""
    k = Kit('tea'); random.seed(14); t = Tw(k, 21.5, (0, 0), 44); t.body(20.4, 14.6, .8).lip(1.3, 2.0).step(15.6).body(14.6, 11.5, .7, 4).lip(1.0, 1.7).step(9).body(8.6, 5, .2, 3).lip(.7, 1.1).dome(4.5); holes = [(-100, -80), (-66, -34), (-146, -114)]; t.shell(holes, 9.8, 17.6, 13.6)
    for a, b in holes[1:]: arcwall(k, (0, 0), 20.9, 17.6, a - .5, b + .5)
    t.band(2.6, .8, .2) if False else None; [t.slits(a, 7.6, 5) for a in (20, 90, 160)]; [t.slits(a, 20.6, 3, 1.3, 2.4) for a in (-150, -30, 30, 90, 150)]; t.slitrow(32.4, 2, 5, a0=-90, h=1.6); torons(k, t, 26.0, 16)
    f = t.fr(-90, 0); portal(k, f, 5.0, 8.7, 1.5, 1.8, False, light=False); spandrel(k, f, 3.8, 9.8, 5.0, 8.7, 1.5); lamp(k, Fr(t.fr(-74, 8.6)(0, 0, 0), t.fr(-74, 8.6).n)); lamp(k, Fr(t.fr(-106, 8.6)(0, 0, 0), t.fr(-106, 8.6).n)); noren(k, Fr(f(0, 1.5, 7.9), f.n), 5.6, 2.8, 4, 'ochre')
    balcony(k, t, -90, 17.0, 96, 4.4, 3.0); portal(k, t.fr(-90, 17.0), 4.2, 7.0, .9, .8, cloth='cloth', light=True)
    for a, m in ((-50, 'cloth'), (-130, 'cloth')):   # striped awnings on props over the window openings
        f = t.fr(a, 11.2); w = 13; G = lambda i, j, f=f: f(-w / 2 + w * i / 8, -.2 + 6.6 * j / 4, -2.9 * j / 4 - .25 * math.sin(pi * j / 4) - (.35 if j == 4 and i % 2 else 0)); sheet(k, G, 8, 4, lambda i, j, m=m: m if i % 2 else 'linen', .1); [k.beam('timber', f(s * (w / 2 - .4), 6.3, -13), f(s * (w / 2 - .4), 6.2, -2.8), .4, .4, .05) for s in (-1, 1)]; k.beam('timber', f(-w / 2 + .2, 6.25, -2.95), f(w / 2 - .2, 6.25, -2.95), .3, .3, .04)
    for x, y, a in ((-13.5, -26.5, 20), (13.8, -26.8, -18), (0, -33, 0)): table(k, x, y, 4.6, 2.6, a, 1.6, .02)
    fan(k, t.fr(-90, 15.9), 5.4, 3.0, 'ochre'); pot(k, -9, 8, 16.6, 1.2); pot(k, -10.8, 10.4, 16.6, .9); wob(k, .3)
    I = Kit('teain'); random.seed(5); I.ring('adobe', [(3.4, .1), (3.3, 1.7), (2.9, 1.9), (2.2, 1.9), (2.0, 1.2), (0, 1.1)], 22, (0, 1), 1, [.6, 1, 1, .9, .4, .3]); I.ring('glow', [(1.5, 1.2), (.9, 1.5), (0, 1.6)], 10, (0, 1), 1, [.7, 1, 1]); [I.tube('timber', [V((1.7 * math.cos(a), 1 + 1.7 * math.sin(a), 1.3)), V((-.6 * math.cos(a + .5), 1 - .6 * math.sin(a + .5), 1.9))], .18, 6, .4, True, 1) for a in (0, 1.3, 2.6, 3.9, 5.2)]
    I.tube('iron', [(0, 1, 13.2), (0, 1, 4.6)], .08, 6); I.ring('iron', [(0, 2.7), (.9, 2.8), (1.2, 3.4), (1.0, 4.1), (.4, 4.4), (0, 4.5)], 14, (0, 1), 1); I.tube('iron', [V((1.0, 1, 3.4)), V((1.6, 1, 3.9)), V((1.8, 1, 4.3))], .14, 6); I.tube('iron', [V((-.8, 1, 4.1)), V((0, 1, 4.9)), V((.8, 1, 4.1))], .07, 5)
    I.ring('clayr', [(17.5, .25), (0, .26)], 44, (0, 0), 7, [.85, 1]); I.ring('cloth', [(8.2, .28), (8.2, .34), (0, .36)], 30, (0, 1), 3, [.8, 1, 1]); I.ring('ochre', [(7.6, .37), (5.8, .372)], 30, (0, 1), 3, [1, 1])
    for x, y, a in ((-10.4, -6.4, 32), (10.4, -6.4, -32), (-12.2, 3.4, 90), (12.2, 3.4, 90)): P = table(I, x, y, 4.4, 2.5, a, 1.5, .26); c = P(.4, .1, 1.63); I.ring('clayo', [(.2, c.z), (.42, c.z + .3), (.38, c.z + .6), (.15, c.z + .75), (0, c.z + .85)], 9, (c.x, c.y), 1); [I.ring('horn', [(.12, q.z), (.2, q.z + .3), (.14, q.z + .28), (0, q.z + .1)], 7, (q.x, q.y), 1) for q in (P(-1, .5, 1.63), P(1.4, -.6, 1.63))]
    f = Fr((0, 12.4, 0), (0, -1, 0)); I.box('timber', f(0, 0, 1.9), (13, 2.2, 3.3), f.R, .12, .85); I.box('timber', f(0, 0, 3.7), (13.8, 2.8, .32), f.R, .08); [I.ring('horn', [(.18, 3.86), (.3, 4.25), (.24, 4.2), (0, 3.95)], 8, (x, 12.0 + .3 * (i % 2)), 1) for i, x in enumerate((-5.6, -5.0, -4.4, -3.8, 3.4, 4.0, 4.6))]; vjar(I, 5.8, 12.4, 3.86, .42, 'ochre'); vjar(I, -1.2, 12.6, 3.86, .36, 'trim')
    for a, w in ((90, 8), (62, 7), (118, 7)): r = math.radians(a); shelf(I, Fr((17.0 * math.cos(r), 17.0 * math.sin(r), .2), (-math.cos(r), -math.sin(r), 0)), w, 8.6, 4)
    beams(I, (0, 0), 17.3, 13.1, 4, .2); [hanglamp(I, *bp(4, .2, i, q), 12.9, z, 1.0) for i, q, z in ((4, 11, 7.6), (7, 11, 7.6), (3, 11, 8.2), (0, 11, 8.2), (1, 9.4, 8.4))]; IN['tea'] = I; return k

# ---------- clinic
def clinic():
    """quiet white-curtained healer's house with a cool court of jars at the door"""
    k = Kit('clinic'); random.seed(23); t = Tw(k, 20, (0, 0), 42); t.body(19, 14.4, .7).lip(1.2, 1.9).flat(1.8); t.shell([(-100.5, -79.5)], 10.0, 16.4, 13.4); u = Tw(k, 9, (4, 5), 30, t.roof - .5); u.body(8.4, 9, .4, 4).lip(.8, 1.3).dome(4.2); u.done(); v = Tw(k, 6.6, (-17, 9), 26); v.body(6.0, 19, .3, 5).lip(.8, 1.2).dome(3.4); v.done()
    t.band(2.6, .8); [t.slits(a, 7.8, 5) for a in (-40, 10, 60, 110)]; t.slits(-143, 7.8, 4); u.slitrow(t.roof + 4.6, 3, 5, a0=-90); v.slits(180, 11, 3); v.slits(-110, 11, 3)
    f = t.fr(-90, 0); portal(k, f, 5.4, 8.9, 1.5, 1.8, False, light=False); spandrel(k, f, 3.7, 10.0, 5.4, 8.9, 1.5); noren(k, Fr(f(0, 1.5, 8.1), f.n), 6.0, 3.2, 4, 'linen'); [lamp(k, Fr(t.fr(-90 + s * 17, 8.4)(0, 0, 0), t.fr(-90 + s * 17, 8.4).n)) for s in (-1, 1)]
    P = [f(-9, 9.4, 9.2), f(9, 9.4, 9.2), f(9.4, -.4, 11.6), f(-9.4, -.4, 11.6)]; sheet(k, lambda i, j: P[0].lerp(P[1], i / 8).lerp(P[3].lerp(P[2], i / 8), j / 6) - UPZ * .8 * math.sin(pi * i / 8) * math.sin(pi * j / 6), 8, 6, 'linen', .1); [k.beam('timber', f(s * 9, 9.5, -1), f(s * 9, 9.4, 9.6), .45, .45, .06) for s in (-1, 1)]
    for s in (-1, 1): k.box('adobe', f(s * 9.6, 4.4, .8), (2.6, 7.4, 2.2), f.R, .4); vjar(k, *f(s * 7.0, 8.2, 0).xy, 0, .8, 'adobe' if s < 0 else 'trim')
    g = t.fr(-90, 15.4); fan(k, g, 4.6, 4.4, 'linen'); c = g(0, 1.86, -2.3); m = 14   # healer's mark: one red drop
    drop = [V((c.x, 0, c.z)) + g.d * (1.0 * math.sin(a) * (.55 + .45 * (1 - math.cos(a)) / 2 + .0)) + UPZ * (1.25 * math.cos(a)) for a in [2 * pi * i / m for i in range(m)]]; drop = [V((q.x, c.y - .05, q.z)) for q in drop]
    for i in range(m): q = [V((c.x, c.y - .05, c.z - .2)), drop[i], drop[(i + 1) % m]]; q = q if (q[1] - q[0]).cross(q[2] - q[0]).dot(g.n) > 0 else q[::-1]; k.poly('cloth', q, [(0, 0)] * 3, 1)
    pot(k, -8, -4, t.roof, 1.2); pot(k, -10, -1.6, t.roof, .9); wob(k, .3)
    I = Kit('clinicin'); random.seed(3); I.ring('clayr', [(16.3, .25), (0, .26)], 42, (0, 0), 6, [.85, 1]); I.ring('linen', [(5.2, .3), (0, .31)], 26, (0, -1), 2, [.9, 1])
    for i, a in enumerate((12, 46, 90, 134, 168)):   # five beds, heads to the wall, linen screens between
        r = math.radians(a); f = Fr((14.4 * math.cos(r), 14.4 * math.sin(r), .25), (-math.cos(r), -math.sin(r), 0)); I.box('timber', f(0, 2.4, 1.0), (3.6, 7.2, .5), f.R, .08); [I.box('timber', f(x, y, .4), (.4, .4, 1.0), f.R, .05) for x in (-1.5, 1.5) for y in (-.8, 5.6)]; I.box('timber', f(0, -1.1, 1.9), (3.8, .35, 2.4), f.R, .08); I.box('linen', f(0, 2.4, 1.5), (3.3, 6.8, .6), f.R, .2); I.box('linen', f(0, -.1, 2.0), (2.5, 1.3, .55), f.R, .22, .95); I.box(('cloth', 'ochre')[i % 2], f(0, 3.9, 1.72), (3.4, 3.6, .3), f.R, .1)
    for a in (29, 68, 112, 151): r = math.radians(a); f = Fr((11.4 * math.cos(r), 11.4 * math.sin(r), .25), (-math.sin(r), math.cos(r), 0)); [I.beam('timber', f(x, 0, 0), f(x, 0, 6.6), .24, .24, .03) for x in (-2.9, 2.9)]; I.beam('timber', f(-3.1, 0, 6.5), f(3.1, 0, 6.5), .2, .2, .03); sheet(I, lambda i, j, f=f: f(-2.8 + 5.6 * i / 6, .16 * math.sin(i * 1.9), 6.4 - 5.4 * j / 3), 6, 3, 'linen', .08)
    r = math.radians(200); shelf(I, Fr((15.7 * math.cos(r), 15.7 * math.sin(r), .2), (-math.cos(r), -math.sin(r), 0)), 7.4, 8.4, 5, 'med'); r = math.radians(-20); shelf(I, Fr((15.7 * math.cos(r), 15.7 * math.sin(r), .2), (-math.cos(r), -math.sin(r), 0)), 7.4, 8.4, 5, 'med')
    P = table(I, -8.4, -9.0, 5.0, 2.4, 35, 2.9, .25, False); [I.ring(m, [(.2, 3.28), (.34, 3.6), (.3, 4.0), (.12, 4.3), (.16, 4.5), (0, 4.5)], 8, tuple(P(x, .1 * (-1) ** i, 0).xy), 1) for i, (x, m) in enumerate(((-1.8, 'glassa'), (-1.1, 'clayr'), (-.4, 'glassb'), (1.0, 'horn')))]; P = table(I, 8.6, -9.0, 4.2, 2.6, -35, 2.7, .25, False); c = P(0, 0, 2.85); I.ring('horn', [(.6, c.z), (1.15, c.z + .7), (1.0, c.z + .7), (.6, c.z + .3), (0, c.z + .25)], 16, (c.x, c.y), 1, [.7, 1, 1, .7, .6]); I.ring('water', [(1.0, c.z + .55), (0, c.z + .56)], 14, (c.x, c.y), 1)
    beams(I, (0, 0), 16.2, 12.9, 4, .1); [hanglamp(I, *bp(4, .1, i, q), 12.7, 7.8, 1.0) for i, q in ((0, 0), (3, 9.3), (0, 9.3))]; I.beam('rope', (-9, -4.4, 11.8), (-1, -10.4, 11.8), .08, .08, 0) if False else None; IN['clinic'] = I; return k

# ---------- puppet workshop
def puppet_(k, x, y, z, s=1.0, a=0, seed=1):
    """hanging jointed wooden figure on strings from a cross of sticks"""
    rn = random.Random(seed); R = Matrix.Rotation(math.radians(a), 3, 'Z'); P = lambda u, v, w: V((x, y, z)) + R @ V((u * s, v * s, w * s)); k.ring('horn', [(.0, z - .52 * s), (.34 * s, z - .4 * s), (.48 * s, z), (.36 * s, z + .4 * s), (0, z + .52 * s)], 12, (x, y), 1); [k.box('dark', P(u, -.45, .06), (.13 * s, .1 * s, .08 * s), R) for u in (-.17, .17)]; k.box('dark', P(0, -.45, -.22), (.26 * s, .08 * s, .04 * s), R); k.box('trim', P(0, .02, -1.45), (1.2 * s, .7 * s, 1.5 * s), R, .2 * s); k.box('timber', P(0, .02, -2.45), (.95 * s, .6 * s, .5 * s), R, .12 * s); k.tube('timber', [P(0, 0, -.8), P(0, 0, -.4)], .13 * s, 6)
    for q in (-1, 1):
        b = rn.uniform(.1, .9); el = P(q * (.95 + .2 * b), -.1 - .3 * b, -1.75); ha = P(q * (.9 + .5 * b), -.55 - .5 * b, -2.3 + b * .9); k.tube('timber', [P(q * .68, 0, -.95), el], .15 * s, 6, 1, True, 1); k.tube('timber', [el, ha], .12 * s, 6, .9, True, 1); [k.ring('trim', [(0, c.z - .2 * s), (.2 * s, c.z), (0, c.z + .2 * s)], 7, (c.x, c.y), 1) for c in (el, ha, P(q * .68, 0, -.95))]; kn = P(q * .32, -.25 * b, -3.5); fo = P(q * .34, .1, -4.5); k.tube('timber', [P(q * .3, 0, -2.6), kn], .17 * s, 6, 1, True, 1); k.tube('timber', [kn, fo], .13 * s, 6, .9, True, 1); k.ring('trim', [(0, kn.z - .2 * s), (.2 * s, kn.z), (0, kn.z + .2 * s)], 7, (kn.x, kn.y), 1); k.box('trim', fo + R @ V((0, -.15 * s, 0)), (.3 * s, .6 * s, .2 * s), R, .05); k.beam('rope', ha, P(q * 1.0, 0, 2.6), .035, .035, 0)
    k.beam('rope', P(0, 0, .45), P(0, 0, 2.6), .035, .035, 0); k.beam('timber', P(-1.2, 0, 2.6), P(1.2, 0, 2.6), .12, .12, .02); k.beam('timber', P(0, -.6, 2.62), P(0, .6, 2.62), .12, .12, .02); return P(0, 0, 2.6)
def carrier(k, x, y, a):
    """half-built walking carrier: ribbed wooden shell on six jointed legs"""
    R = Matrix.Rotation(math.radians(a), 3, 'Z'); P = lambda u, v, w: V((x, y, 0)) + R @ V((u, v, w))
    for i in range(9):
        u = -3.6 + .9 * i; w = 2.3 * math.sqrt(max(.08, 1 - (u / 4.4) ** 2)); Q = [P(u, w * math.cos(b), 3.6 + w * .85 * math.sin(b)) for b in [pi * j / 8 for j in range(9)]]; k.tube('trim', Q, .15, 6, .9, True, 1)
    for i in range(7):
        b = pi * (i + .5) / 7
        for j in range(8 if i > 2 else 5): u0 = -3.6 + .9 * j; w0, w1 = [2.38 * math.sqrt(max(.08, 1 - (q / 4.4) ** 2)) for q in (u0, u0 + .9)]; db = pi / 7 * .46; q = [P(u0, w0 * math.cos(b - db), 3.6 + w0 * .87 * math.sin(b - db)), P(u0 + .9, w1 * math.cos(b - db), 3.6 + w1 * .87 * math.sin(b - db)), P(u0 + .9, w1 * math.cos(b + db), 3.6 + w1 * .87 * math.sin(b + db)), P(u0, w0 * math.cos(b + db), 3.6 + w0 * .87 * math.sin(b + db))]; [k.quad('timber', g, .95 if n else .6) for n, g in enumerate((q, q[::-1]))]
    k.beam('timber', P(-4.0, 0, 3.5), P(4.2, 0, 3.5), .7, .6, .1); [k.beam('timber', P(u, -2.2, 3.5), P(u, 2.2, 3.5), .4, .4, .06) for u in (-2.6, 0, 2.6)]
    for u in (-2.6, 0, 2.6):
        for s in (-1, 1): h, n, f = P(u, s * 2.2, 3.5), P(u * 1.2, s * 4.0, 4.6), P(u * 1.35, s * 5.0, 0); k.tube('timber', [h, n], .24, 7, 1, True, 1); k.tube('timber', [n, f], [.22, .1], 7, .9, True, 1); k.ring('iron', [(0, n.z - .34), (.34, n.z), (0, n.z + .34)], 8, (n.x, n.y), 1)
    c = P(4.7, 0, 3.7); k.ring('trim', [(0, c.z - .9), (.8, c.z - .5), (1.0, c.z), (.7, c.z + .6), (0, c.z + .8)], 12, (c.x, c.y), 1); [k.disc('horn', P(5.5, s * .42, 3.9), R @ V((1, 0, 0)), .24, .2, 9) for s in (-1, 1)]
def puppet():
    """puppet maker: thick earth walls, two wide arches to the street, figures hanging in the shade"""
    k = Kit('puppet'); random.seed(17); mudwall(k, (-19, 12.5), (19, 12.5), 14.5, 2.6, .2, 1); mudwall(k, (-19, 12.5), (-19, -11), 14.5, 2.6, .2, 4, ends=False); mudwall(k, (19, -11), (19, 12.5), 14.5, 2.6, .2, 7, ends=False); archrow(k, -11, 2.4, -19.4, 19.4, [(-9.3, 6.6, 4.6), (9.3, 6.6, 4.6)], 14.6); [but(k, x, y, 13.4, 2.4, 1.6, 2.6) for x in (-19.4, 19.4) for y in (-11.2, 12.4)]; but(k, 0, -12.0, 12.6, 1.8, 1.2, 2.2)
    k.box('adobe', (0, .7, 14.6), (40.5, 26.6, 1.7), bev=.6); [k.tube('timber', [V((x, -13.4, 12.9)), V((x, -9.4, 12.9))], .3, 6, .85, True, 1) for x in [-16.5 + 3.3 * i for i in range(11)]]
    for a, b in (((-18.6, -11), (18.6, -11)), ((18.6, 12.4), (-18.6, 12.4)), ((-18.6, 12.4), (-18.6, -11)), ((18.6, -11), (18.6, 12.4))): k.beam('adobe', (*a, 16.1), (*b, 16.1), 1.5, 2.2, .5)
    u = Tw(k, 7.4, (10, 4.5), 28, 14.8); u.body(6.8, 7.5, .3, 3).lip(.7, 1.1).dome(3.8); u.done(); u.slitrow(19.4, 3, 4, a0=-90, h=1.7); catcher(k, -11.5, 5.5, 15.2, 4.4, 11, 20); mudwall(k, (-19, 12.4), (19, 12.4), 14.4, .3, .1, 3) if False else None
    k.box('clayr', (0, .4, .02), (36.4, 22.6, .44), bev=0); [k.beam('timber', (x, -10.4, 12.2), (x, 12, 12.2), .9, 1.0, .1, .75) for x in (-13, -4.4, 4.4, 13)]; [k.beam('timber', (-17.8, y, 11.3), (17.8, y, 11.3), .5, .5, .06, .7) for y in (-5.5, 3.5)]
    for i, (x, y, s, a) in enumerate(((-14.4, -5.5, 1.0, 20), (-10.6, -5.5, 1.15, -15), (-6.8, -5.5, .95, 8), (3.4, 3.5, 1.0, -10), (-1.4, 3.5, 1.1, 12), (14.8, -5.5, 1.05, -30))): p = puppet_(k, x, y, 8.3 - .5 * (i % 3), s, a, i + 3); k.beam('rope', p, (x, y, 11.3), .05, .05, 0)
    carrier(k, 8.6, -2.6, -160)
    k.box('timber', (-10.6, 1.6, 3.2), (11, 3.2, .5), bev=.08); [k.box('timber', (-10.6 + x, 1.6 + y, 1.6), (.6, .6, 3.0), bev=.06) for x in (-4.8, 4.8) for y in (-1.1, 1.1)]; k.tube('timber', [V((-13.6, 1.2, 3.66)), V((-11.8, 1.9, 3.66))], .2, 7, 1, True, 1); k.ring('horn', [(0, 3.45), (.4, 3.6), (.5, 4.0), (.35, 4.4), (0, 4.5)], 11, (-9.4, 1.5), 1); k.box('trim', (-7.4, 1.8, 3.9), (1.4, .8, .8), (0, 0, 25), .15); [k.box('iron', (-10.4 + .5 * i, .6, 3.5), (.12, 1.0, .1), (0, 0, 10 * i), 0) for i in range(3)]
    f = Fr((-9.5, 10.9, 0), (0, -1, 0)); [k.box('timber', f(s * 6.6, .8, 4.6), (.4, 1.7, 9.2), f.R, .06) for s in (-1, 1)]
    for z in (1.6, 4.2, 6.8, 9.1):
        k.box('timber', f(0, .8, z), (13.2, 1.7, .25), f.R, .04)
        if z < 9:
            for i in range(9):
                x = -5.7 + 1.42 * i; q = f(x, .8, z + .13); w = (i + int(z)) % 3
                if w == 0: k.ring('horn', [(0, q.z), (.36, q.z + .15), (.44, q.z + .5), (.3, q.z + .9), (0, q.z + 1.0)], 10, (q.x, q.y), 1, U(.8, 1) if False else [.8, 1, 1, 1, 1])
                elif w == 1: [k.tube('timber', [f(x + .24 * j, .2, z + .3), f(x + .24 * j, 1.5, z + .3)], .12, 6, U(.8, 1.1), True, 1) for j in range(-1, 2)]
                else: k.box('trim', q + UPZ * .45, (.9, 1.0, .8), f.R, .15)
    for i in range(8): k.tube('timber', [V((14.6 + .55 * (i % 4), 9.6 - .3 * (i // 4), .2)), V((15.2 + .5 * (i % 4), 11.0, U(7, 9.4)))], .22, 6, U(.75, 1.1), True, 1)
    hanglamp(k, 0, -5.5, 11.3, 7.6, 1.1); hanglamp(k, 13, 5, 12.2, 7.4, 1.0); [lamp(k, Fr((x, -12.3, 9.6), (0, -1, 0))) for x in (-17.6, 17.6)]; k.box('timber', (0, -14.6, .9), (6.4, 1.6, .4), bev=.08); [k.box('timber', (x, -14.6, .35), (.5, 1.3, 1.0), bev=.05) for x in (-2.5, 2.5)]; k.cyl = []; k.bx = []; return wob(k, .2)

# ---------- glassworks
def glass():
    """glass maker: two furnaces under a slatted roof, shelves of blown vessels, clean sand in bins"""
    k = Kit('glass'); random.seed(19); X = [(-17, -8), (-6, -8.4), (6, -8.4), (17, -8), (17, 9), (6, 9.4), (-6, 9.4), (-17, 9)]; [k.beam('timber', (x, y, -1), (x, y, 11.2 if y < 0 else 13.2), .8, .8, .1) for x, y in X]; [k.beam('timber', (-18.4, y, z), (18.4, y, z), .8, .9, .1) for y, z in ((-8.2, 11.2), (9.2, 13.2))]; [k.beam('timber', (x, -10.6, 11.6), (x, 11.0, 14.1), .5, .6, .06) for x in [-17 + 4.25 * i for i in range(9)]]
    for i in range(27): y = -10.4 + 21.2 * i / 26; k.box('timber', (U(-.2, .2), y, 11.75 + 2.45 * (y + 10.6) / 21.6 + .2), (37 + U(-.8, .8), .52, .16), (6.6, 0, U(-.3, .3)), .03, U(.7, 1.1))
    for x, s in ((-8.6, 1.0), (4.6, .86)):   # furnaces with glowing mouths, chimneys through the roof
        k.ring('adobe', [(5.4 * s, -1), (5.2 * s, 2.0), (5.0 * s, 3.4), (4.2 * s, 5.8), (2.7 * s, 7.6), (1.7 * s, 8.6), (1.5 * s, 15.5), (1.8 * s, 15.9), (1.8 * s, 17.0), (1.2 * s, 17.0), (1.1 * s, 15.5)], 24, (x, 4.6), None, [.55, .9, 1, 1, 1, .9, .9, 1, 1, .5, .2]); f = Fr((x, 4.6 - 4.9 * s, 0), (0, -1, 0)); A = arch(3.0 * s, 3.4 * s, 8); k.box('dark', (x, 4.6 - 4.3 * s, 1.6 + 1.6 * s), (2.7 * s, 1.6, 2.7 * s)); k.box('glow', (x, 4.6 - 5.12 * s, 1.75 + .5 * s), (2.3 * s, .2, 1.1 * s), bev=.2); k.tube('adobe', [f(u, .15, 1.6 + z) for u, z in A], .6, 8, .95, True, 1); k.box('adobe', (x, 4.6 - 6.2 * s, .7), (6 * s, 2.6, 1.7), bev=.35); k.box('timber', (x + 3.3, 4.6 - 7.0 * s, 1.0), (1.9, 1.9, 2.0), bev=.1)
    shelf(k, Fr((14.6, 7.2, 0), (0, -1, 0)), 5.0, 9.0, 5, 'glass'); shelf(k, Fr((-15.6, -1.0, 0), (1, 0, 0)), 9.0, 7.6, 4, 'glass')
    P = table(k, 12.8, -3.0, 7.0, 3.0, 0, 2.9, .0, False)
    for i, (x, m, s) in enumerate(((-2.8, 'glassa', .6), (-1.5, 'glassb', .5), (-.2, 'glassa', .75), (1.3, 'glassb', .62), (2.7, 'glassa', .5))): c = P(x, .2 * (-1) ** i, 3.05); k.ring(m, [(.5 * s, c.z), (s, c.z + .9 * s), (.9 * s, c.z + 1.7 * s), (.3 * s, c.z + 2.4 * s), (.42 * s, c.z + 3.0 * s), (0, c.z + 2.9 * s)], 12, (c.x, c.y), 1)
    [k.tube('iron', [V((-1.6 + .5 * i, -5.6, .1)), V((-1.2 + .45 * i, -8.0, 7.8))], .09, 6) for i in range(5)]; k.beam('timber', (-2.2, -7.6, 6.4), (1.6, -7.6, 6.4), .25, .25, .03)
    k.ring('dune', [(3.6, .0), (2.2, 1.0), (.8, 1.9), (0, 2.1)], 18, (-12.6, -11.6), 1, [.9, 1, 1, 1]); [k.box('timber', (x, y, .8), (d, e, 1.7), bev=.08) for x, y, d, e in ((-16.6, -11.6, .35, 7), (-8.6, -11.6, .35, 7), (-12.6, -8.1, 8.3, .35))]
    for i in range(9):   # glass drops on strings along the eaves
        x = -14.5 + 3.6 * i; z = U(7.4, 8.8); k.beam('rope', (x, -8.7, 11.0), (x, -8.7, z), .04, .04, 0); k.ring('glassb' if i % 2 else 'glassa', [(0, z - .9), (.34, z - .5), (.22, z - .1), (0, z + .15)], 8, (x, -8.7), 1)
    hanglamp(k, -2.2, 0, 12.4, 7.8, 1.0); k.cyl = []; k.bx = []; return k

# ---------- wind shrine, practice ring
def shrine():
    """small open dome for the village's dead: a standing stone wrapped in cloth, bowls, wind pennants on tall poles"""
    k = Kit('shrine'); random.seed(29); [k.ring('adobe', [(r, -1.0), (r - .05, z - .15), (r - .3, z), (0, z + .01)], 36, (0, 0), None, [.6, .95, 1, .95]) for r, z in ((11.6, .55), (9.6, 1.2))]
    for i in range(6): a = 2 * pi * (i + .5) / 6; x, y = 7.4 * math.cos(a), 7.4 * math.sin(a); k.ring('adobe', [(1.35, 1.0), (1.25, 2.2), (.95, 2.6), (.9, 8.2), (1.4, 9.6), (1.4, 10.2)], 14, (x, y), None, [.6, .95, 1, 1, .85, .7]); k.ring('trim', [(.95, 3.0), (1.1, 3.05), (1.1, 3.6), (.95, 3.65)], 14, (x, y), None)
    k.ring('adobe', [(6.2, 10.0), (8.9, 10.0), (9.4, 10.5), (9.4, 11.9), (8.8, 12.4), (7.6, 12.6), (7.0, 14.6), (5.4, 16.7), (3.0, 18.0), (0, 18.5)], 36, (0, 0), None, [.45, .6, .85, 1, 1, .85, 1, 1, 1, 1]); k.ring('adobe', [(6.2, 10.0), (5.4, 13.0), (3.0, 15.4), (0, 16.4)][::-1], 30, (0, 0), None, [.3, .35, .45, .5]); k.beam('timber', (0, 0, 18), (0, 0, 24), .4, .4, .05); [k.ring('bronze', [(.1, q), (r, q + r * .6), (.1, q + r * 1.2)], 12, (0, 0), 1) for q, r in ((19, 1.0), (21, .7))]
    k.box('strata', (0, 0, 4.4), (2.6, 1.8, 7.0), (0, 0, 8), .5); [k.box(m, (0, 0, z), (2.85, 2.05, h), (0, 0, 8), .12) for z, h, m in ((4.0, .8, 'cloth'), (5.1, .5, 'ochre'), (3.1, .4, 'linen'))]
    for i in range(7): a = -pi / 2 + (i - 3) * .42; c = (3.4 * math.cos(a), 3.4 * math.sin(a)); k.ring(('clayr', 'horn', 'clayo')[i % 3], [(.25, 1.2), (.5, 1.6), (.42, 1.6), (.2, 1.4), (0, 1.38)], 9, c, 1)
    hanglamp(k, 0, -3.6, 13.6, 8.6, .9)
    for a in (30, 150, 270 - 38, 270 + 38):   # poles with small pennants
        r = math.radians(a); x, y = 14.5 * math.cos(r), 14.5 * math.sin(r); k.tube('timber', [V((x, y, -1.4)), V((x, y, 17))], [.32, .16], 7, 1, True, 1); k.ring('adobe', [(1.5, -.8), (1.2, 1.0), (.6, 1.5), (0, 1.55)], 12, (x, y), 1, [.6, .95, 1, 1]); n = V((math.cos(.5), math.sin(.5), 0))
        for j, m in enumerate(('cloth', 'linen', 'ochre', 'cloth', 'linen')): z = 15.8 - 1.9 * j; G = lambda i, q, z=z, x=x, y=y, n=n: V((x, y, z)) + n * (.1 + 2.6 * i / 4) + UPZ * (-(1.3 * q) - .25 * i / 4) + V((-n.y, n.x, 0)) * .22 * math.sin(i * 1.6 + j); sheet(k, G, 4, 1, m, .07)
    for i in range(12): a = 2 * pi * i / 12 + .1; s = U(.7, 1.2); k.box('strata', (13.0 * math.cos(a) * U(.98, 1.05), 13.0 * math.sin(a), .4 * s), (1.7 * s, 1.1 * s, 1.7 * s), (U(-8, 8), U(-8, 8), math.degrees(a) + 90), .3 * s, U(.85, 1))
    k.cyl = []; k.bx = []; return k
def ringyard():
    """outdoor practice ring: raised kerb, hopping posts, rack, striking dummies of rope and wood"""
    k = Kit('ringyard'); random.seed(41); k.ring('adobe', [(15.6, -1), (15.5, .9), (15.1, 1.25), (14.2, 1.25), (13.9, .9), (13.9, -.6)], 48, (0, 0), None, [.6, .95, 1, 1, .9, .6]); k.ring('dune', [(14.0, .42), (7, .55), (0, .5)], 44, (0, 0), 5, [.9, 1, 1])
    for i in range(9): a = .5 + i * .36; r = 10.4 + 1.2 * math.sin(i * 1.7); h = 2.2 + 1.1 * (i % 4); k.tube('timber', [V((r * math.cos(a), r * math.sin(a), -1)), V((r * math.cos(a), r * math.sin(a), h))], .75, 10, U(.8, 1.05), True, 1)
    for x, y in ((-7.5, -4), (6.5, -6), (0, -9.5)): k.tube('timber', [V((x, y, -1)), V((x, y, 6.4))], .5, 9, 1, True, 1); k.ring('rope', [(.55, 2.8), (.72, 3.0), (.72, 5.0), (.55, 5.2)], 12, (x, y), 1); [k.tube('timber', [V((x + 1.7 * q, y - .5, z)), V((x - 1.7 * q, y - .2, z + .15))], .15, 6, .9, True, 1) for q, z in ((1, 4.4), (-1, 3.4))]
    f = Fr((18.6, 6, 0), (-1, 0, 0)); [k.box('timber', f(s * 4, 0, 3.0), (.45, .6, 7.4), f.R, .06) for s in (-1, 1)]; [k.box('timber', f(0, .2, z), (8.8, .4, .4), f.R, .06) for z in (1.7, 5.4)]; [k.tube('timber' if i % 3 else 'trim', [f(-3.2 + .9 * i, 1.0, .1), f(-3.2 + .9 * i, .5, U(6.2, 8.4))], [.16, .1], 6, 1, True, 1) for i in range(8)]
    for x, y, a in ((-12.6, 15.0, 35), (-17.8, 8.6, 65)): R = Matrix.Rotation(math.radians(a), 3, 'Z'); k.box('timber', (x, y, 1.3), (7, 1.6, .4), R, .08); [k.box('timber', V((x, y, .5)) + R @ V((s * 2.7, 0, 0)), (.5, 1.3, 1.6), R, .06) for s in (-1, 1)]
    k.cyl = []; k.bx = []; return k
# ---------- market stalls (three trades), replace the ones borrowed from the Leaf kit
def basket(k, x, y, z, r, m, heap=.9):
    k.ring('rope', [(r * .78, z), (r * .95, z + .35 * r), (r, z + .75 * r), (r * 1.06, z + .8 * r), (r * 1.02, z + .92 * r), (r * .9, z + .86 * r), (r * .88, z + .6 * r)], 14, (x, y), 2, [.6, .8, 1, 1.1, 1, .7, .5]); k.ring(m, [(r * .9, z + .74 * r), (r * .55, z + (.8 + .38 * heap) * r), (r * .22, z + (.8 + .66 * heap) * r), (0, z + (.8 + .72 * heap) * r)], 14, (x, y), 1, [.75, 1, 1, 1])
def stallbase(k, w, d, m, sd, h0=8.0, h1=9.6):
    """clay counter, four crooked poles, sagging cloth roof with a loose front edge; front -Y"""
    random.seed(sd); k.box('adobe', (0, -d / 2 + 1.0, 1.35), (w, 2.0, 3.5), bev=.45); k.box('timber', (0, -d / 2 + 1.0, 3.2), (w + .7, 2.6, .28), (0, 0, U(-.6, .6)), .07); C = {}
    for sx in (-1, 1):
        for sy, h in ((-1, h0), (1, h1)): b = V((sx * (w / 2 + .35), sy * d / 2 + (-.7 if sy < 0 else 0), -.8)); e = V((b.x + U(-.2, .2), b.y + U(-.15, .15), h)); k.tube('timber', [b, b.lerp(e, .5) + V((U(-.12, .12), U(-.12, .12), 0)), e + UPZ * .5], [.24, .21, .17], 7, U(.8, 1.05), True, 1); C[sx, sy] = e
    [k.tube('timber', [C[-1, s] + V((-.7, 0, 0)), C[1, s] + V((.7, 0, 0))], .15, 6, .9, True, 1) for s in (-1, 1)]; q = [C[-1, 1], C[1, 1], C[1, -1], C[-1, -1]]
    def G(i, j):
        u, v = i / 10, min(1, j / 7); p = q[0].lerp(q[1], u).lerp(q[3].lerp(q[2], u), v) + UPZ * (.2 - .75 * math.sin(pi * u) * math.sin(pi * v)); return p if j < 8 else G(i, 7) + V((0, -.35, -1.25 - .22 * math.sin(i * 1.7 + sd)))
    sheet(k, G, 10, 8, m, .09); [k.tube('rope', [C[a, b], C[a, b] + UPZ * -.7], .22, 6, .8, False, 1) for a, b in C]
    k.tube('timber', [V((-w / 2 - .2, d / 2, 4.3)), V((w / 2 + .2, d / 2, 4.3))], .13, 6, .85, True, 1)
def bazaar_a():
    """spices and dried fruit in baskets"""
    k = Kit('bazaar_a'); stallbase(k, 10, 6.4, 'ochre', 3); [basket(k, -4.1 + 1.38 * i, -2.3 + .16 * (-1) ** i, 3.34, .66, ('clayo', 'dune', 'clayr', 'linen', 'clayo', 'dune', 'clayr')[i]) for i in range(7)]
    [basket(k, x, y, 0, r, m) for x, y, r, m in ((-3.4, 1.6, 1.15, 'clayr'), (-.8, 2.0, 1.3, 'dune'), (2.0, 1.7, 1.1, 'clayo'), (5.9, -4.2, 1.0, 'clayo'), (-5.6, -4.5, 1.1, 'dune'))]
    for i in range(7): x = -4 + 1.33 * i; k.tube('clayr' if i % 2 else 'clayo', [V((x, 3.0, 4.2)), V((x + .06, 2.95, 3.4)), V((x, 3.0, 2.5 + .3 * (i % 3)))], [.1, .26, .12], 7, 1, True, 1)
    k.cyl = []; k.bx = []; return k
def bazaar_b():
    """pottery and blown glass"""
    k = Kit('bazaar_b'); stallbase(k, 10, 6.4, 'cloth', 8)
    for i, (m, s) in enumerate((('clayr', .42), ('glassa', .4), ('clayo', .5), ('horn', .36), ('glassb', .4), ('clayr', .5), ('adobe', .44), ('glassa', .34))): x = -4.2 + 1.2 * i; y = -2.35 + .3 * (-1) ** i; z = 3.34; k.ring(m, [(0, z), (.62 * s, z), (1.1 * s, z + .95 * s), (1.0 * s, z + 1.9 * s), (.4 * s, z + 2.7 * s), (.6 * s, z + 3.1 * s), (.4 * s, z + 3.1 * s), (0, z + 2.6 * s)], 13, (x, y), 1, [.5, .7, 1, 1, .85, 1, .8, .3])
    shelf(k, Fr((-1.2, 3.1, 0), (0, -1, 0)), 7.0, 6.4, 3); vjar(k, 4.0, 1.6, 0, 1.0, 'trim'); vjar(k, 5.9, -4.3, 0, .8, 'adobe'); vjar(k, -5.9, -4.2, 0, .95, 'ochre'); vjar(k, -6.9, -2.6, 0, .6, 'trim'); k.cyl = []; k.bx = []; return k
def bazaar_c():
    """cloth seller: bolts, folded stacks, lengths over the rail"""
    k = Kit('bazaar_c'); stallbase(k, 10, 6.4, 'linen', 12); C = ('cloth', 'ochre', 'linen')
    for i in range(6): x = -4.0 + 1.5 * i; n = 3 + i % 3; [k.box(C[(i + j) % 3], (x + U(-.08, .08), -2.35, 3.5 + .32 * j), (1.25, 1.7, .3), (0, 0, U(-4, 4)), .1, U(.85, 1.05)) for j in range(n)]
    for i in range(3): x = -3.2 + 3.1 * i; m = C[i]; G = lambda a, b, x=x: V((x - 1.2 + 2.4 * a / 5, 3.2 - .26 - .1 * math.sin(a * 1.9) * b / 4, 4.5 - 3.6 * b / 4)); sheet(k, G, 5, 4, m, .08); k.tube(m, [V((x - 1.2, 3.2, 4.45)), V((x + 1.2, 3.2, 4.45))], .27, 8, 1, True, 1)
    for i in range(6): a = V((-1.6 + .55 * (i % 4) + .27 * (i // 4), -.2, .32 + .5 * (i // 4))); k.tube(C[i % 3], [a, a + V((0, 2.6, 0))], .27, 9, 1, True, 1); [k.disc('timber', a + V((0, q, 0)), (0, -1, 0), .12, .14, 7) for q in (-.04, 2.64)]
    k.box('rope', (4.0, 1.4, .8), (2.4, 2.2, 1.6), (0, 0, 12), .4); [k.box(C[j % 3], (4.0, 1.4, 1.75 + .3 * j), (1.6, 1.5, .3), (0, 0, 12 + 5 * j), .1) for j in range(3)]; k.cyl = []; k.bx = []; return k
S6 = dict(bazaar_a=bazaar_a, bazaar_b=bazaar_b, bazaar_c=bazaar_c, dojo=dojo, dojoin=lambda: IN['dojo'], tea=tea, teain=lambda: IN['tea'], clinic=clinic, clinicin=lambda: IN['clinic'], puppet=puppet, glass=glass, shrine=shrine, ringyard=ringyard)
sand.SAND.clear(); sand.SAND.update(S6)
_m1 = sand.mats
def mats6():
    M = _m1()
    for m, c, a in (('glassa', (.25, .62, .6), .5), ('glassb', (.85, .5, .18), .5), ('glow', (1, .35, .06), 1), ('water', (.2, .33, .35), 1)):
        q = bpy.data.materials.new('M_' + m); q.use_nodes = True; b = q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .15; M[m] = q; TILE[m] = 8
        if m == 'glow': b.inputs['Emission Color'].default_value = (1, .35, .06, 1); b.inputs['Emission Strength'].default_value = 3
    return M
sand.mats = mats6
if __name__ == '__main__': sand.run()
