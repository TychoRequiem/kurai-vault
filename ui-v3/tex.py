"""Textures for the UI drafts (own work, numpy only). Run: python tex.py"""
import numpy as np, os
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter as gf, zoom
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "t"); os.makedirs(O, exist_ok=True)

def fbm(h, w, seed, sx=4, sy=4, oct=6):
    r = np.random.default_rng(seed); out = np.zeros((h, w)); a = 1; t = 0
    for i in range(oct):
        gh, gw = max(2, int(sy*2**i))+1, max(2, int(sx*2**i))+1
        if gh > h or gw > w: break
        g = zoom(r.random((gh, gw)), (h/gh, w/gw), order=1, grid_mode=True, mode="nearest")[:h, :w]
        out += a*g; t += a; a *= .5
    out /= t; return (out-out.min())/(out.max()-out.min())
ss = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def rgba(rgb, a, name):
    h, w = a.shape; im = np.zeros((h, w, 4), np.uint8)
    im[..., :3] = np.clip(np.broadcast_to(rgb, (h, w, 3)), 0, 255); im[..., 3] = np.clip(a*255, 0, 255)
    Image.fromarray(im).save(f"{O}/{name}.png")

def stroke(w, h, seed, name, dry=.55, col=(255, 255, 255), taper=.12):
    r = np.random.default_rng(seed); x = np.linspace(0, 1, w); y = np.linspace(-1, 1, h)[:, None]
    bend = (fbm(64, w, seed+1, 3, 1, 3)[20]-.5)*.22
    prof = (.86+.14*ss(0, .06, x))*(1-ss(1-taper*.6, 1, x)*.35) if taper < .2 else ss(0, taper, x)*(1-ss(1-taper*.6, 1, x)*.35)
    edge = .74*prof*(1+.12*(fbm(64, w, seed+2, 40, 1, 4)[20]-.5))
    d = edge-np.abs(y-bend)
    body = ss(-.02, .06, d+(fbm(h, w, seed+3, 60, 14, 3)-.5)*.14)
    br = gf(r.random((h, 1)), (1.1, 0)); br = (br-br.min())/(br.max()-br.min())
    br = np.clip(br+(fbm(h, w, seed+4, 7, h//4, 3)-.5)*.7, 0, 1)
    dryness = ss(dry, 1.02, x+(np.abs(y)**2)*.16)
    a = body*(1-ss(.0, .12, dryness*1.05-br))
    if taper < .2:  # the brush lands: blunt, uneven start
        st = .012+.035*fbm(h, 64, seed+7, 1, 7, 4)[:, :1]+.03*np.abs(y)**2; a *= ss(-.004, .004, x[None]-st)
    a *= .9+.1*fbm(h, w, seed+5, 30, 5, 3)
    rgba(col, a, name)

stroke(1400, 120, 3, "s1", .5); stroke(1400, 120, 11, "s2", .68); stroke(1200, 200, 21, "s3", .45); stroke(1400, 40, 31, "line", .7, taper=.3)

# ink wash: soft body, feathered wet edge
def wash(w, h, seed, name):
    x = np.linspace(0, 1, w); y = np.linspace(-1, 1, h)[:, None]
    n = fbm(h, w, seed, 5, 3, 7); n2 = fbm(h, w, seed+1, 24, 14, 4)
    d = 1.0-x-.0*y+(n-.5)*.62+(n2-.5)*.10-.22
    a = ss(-.05, .38, d); rim = np.exp(-((d-.02)/.03)**2)*.16
    rgba((8, 9, 12), np.clip(a*.94+rim, 0, .96), name)
wash(1200, 900, 5, "wash")
def blot(n, seed, name):
    y, x = np.mgrid[-1:1:n*1j, -1:1:n*1j]; r = np.hypot(x, y)
    d = .72-r+(fbm(n, n, seed, 5, 5, 6)-.5)*.42
    a = ss(-.02, .2, d)*(.62+.38*fbm(n, n, seed+1, 6, 6, 4)); rgba((255, 255, 255), a, name)
def patch(w, h, seed, name):
    x = np.linspace(-1, 1, w); y = np.linspace(-1, 1, h)[:, None]; r = (np.abs(x)**3.2+np.abs(y)**2.6)
    d = .74-r+(fbm(h, w, seed, 9, 4, 7)-.5)*.62; rgba((255, 255, 255), ss(-.03, .34, d), name)
patch(1200, 520, 61, "patch")
for i in range(6): blot(360, 50+i*3, f"blot{i}")

# wood, linen, leather, paper, gold, lacquer
def light(hm, k): gy, gx = np.gradient(hm); return 1+k*(-gx*.7-gy)
def wood(w, h, seed, name, dark, mid):
    warp = fbm(h, w, seed, 2, 5, 4); y = np.arange(h)[:, None]/h
    g = fbm(h, w, seed+1, 3, 70, 3); ring = .5+.5*np.sin((y*16+warp*5)*2*np.pi); fine = fbm(h, w, seed+2, 14, h//3, 2)
    v = .40*g+.32*ring*fbm(h, w, seed+3, 3, 9, 3)+.28*fine
    c = np.array(dark)+(np.array(mid)-np.array(dark))*v[..., None]
    c *= light(gf(v, .8), 1.6)[..., None]
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{O}/{name}.jpg", quality=92)
wood(1600, 900, 70, "wood", (20, 13, 9), (92, 60, 38)); wood(700, 220, 77, "plank", (54, 34, 21), (156, 108, 68))
def linen(n, seed, name, a, b, p=4):
    y, x = np.mgrid[0:n, 0:n]; r = np.random.default_rng(seed)
    wx = .5+.5*np.sin(x*2*np.pi/p); wy = .5+.5*np.sin(y*2*np.pi/p); ch = ((x//(p//2)+y//(p//2)) % 2)
    v = np.where(ch, wx, wy)*.45+gf(r.random((n, n)), (0, 5))*1.1+gf(r.random((n, n)), (5, 0))*1.1
    v = (v-v.min())/(v.max()-v.min()); v = v*.6+fbm(n, n, seed+2, 3, 3, 5)*.4
    c = np.array(a)+(np.array(b)-np.array(a))*v[..., None]
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{O}/{name}.jpg", quality=92)
linen(800, 90, "linen", (42, 44, 50), (96, 96, 98)); linen(800, 93, "indigo", (16, 24, 42), (48, 64, 92)); linen(500, 96, "band", (128, 116, 96), (206, 194, 168)); linen(500, 98, "redcloth", (66, 12, 12), (156, 40, 32))
def leather(n, seed, name, a, b):
    v = fbm(n, n, seed, 60, 60, 3); c = np.array(a)+(np.array(b)-np.array(a))*(v*.5+.5*fbm(n, n, seed+1, 3, 3, 4))[..., None]
    c *= light(gf(v, 1), 5)[..., None]; Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{O}/{name}.jpg", quality=92)
leather(600, 110, "leather", (38, 24, 16), (96, 62, 40))
def paper(w, h, seed, name):
    v = fbm(h, w, seed, 4, 3, 7); r = np.random.default_rng(seed); f = gf(r.random((h, w)), (.6, 5)); f = (f-f.mean())/f.std()
    c = np.array((214, 200, 170))*(.86+.18*v[..., None])+f[..., None]*3.2
    y, x = np.mgrid[-1:1:h*1j, -1:1:w*1j]; e = ss(.82, 1.02, np.maximum(np.abs(x), np.abs(y))+(v-.5)*.12)
    c *= (1-.28*e)[..., None]; Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{O}/{name}.jpg", quality=92)
paper(900, 1200, 120, "paper")
def gold(w, h, seed, name):
    r = np.random.default_rng(seed); q = 118; c = np.zeros((h, w));
    for y in range(0, h, q):
        for x in range(0, w, q): c[y:y+q, x:x+q] = r.uniform(-.09, .09)
    v = fbm(h, w, seed, 5, 5, 7); fl = fbm(h, w, seed+4, 60, 60, 3); t = np.clip(.5+c+(v-.5)*.75+(fl-.5)*.18, 0, 1)[..., None]
    col = np.where(t < .5, np.array((84, 54, 20))+(np.array((178, 128, 56))-np.array((84, 54, 20)))*t*2, np.array((178, 128, 56))+(np.array((246, 214, 140))-np.array((178, 128, 56)))*(t*2-1))
    seam = np.zeros((h, w)); seam[::q] = 1; seam[:, ::q] = 1; col = col*(1-.22*gf(seam, .8)[..., None])
    col *= light(gf(fl, 1), 2.2)[..., None]; Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).save(f"{O}/{name}.jpg", quality=92)
gold(1400, 900, 130, "gold")
v = fbm(900, 1400, 140, 3, 3, 5)[..., None]; sp = (np.random.default_rng(141).random((900, 1400)) > .9988).astype(float); sp = gf(sp, .7)[..., None]*3
Image.fromarray(np.clip(np.array((11, 9, 10))+v*np.array((16, 9, 9))+sp*np.array((190, 140, 70)), 0, 255).astype(np.uint8)).save(f"{O}/lacquer.jpg", quality=93)

# backdrops cut from the game's own pictures
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); B = lambda p: Image.open(os.path.join(R, p)).convert("RGB")
s = B("world-art/leaf/leaf-surroundings-2026-12-22.jpg"); k = s.width/2296
B2 = s.crop((int(975*k), int(36*k), int(2290*k), int(742*k))).resize((1920, 1031), Image.LANCZOS); c = Image.new("RGB", (1920, 1080)); c.paste(B2.resize((2012, 1080)), (-46, 0)); c.save(f"{O}/bg_day.jpg", quality=92)
for n in ("lone", "leaf_street", "leaf_gate", "rainplate", "splash"): B(f"branding/work/raw/{n}.png").save(f"{O}/bg_{n}.jpg", quality=92)
print(sorted(os.listdir(O)))
