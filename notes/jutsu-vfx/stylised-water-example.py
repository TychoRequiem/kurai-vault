"""Draws water pictures with few, broad shapes and sets them next to our present ones. Belongs to stylised-vfx-guide.md, chapter 5 (Water).
  python stylised-water-example.py sheets  out_folder [hard|both]                    -> drawn_swirl.png and drawn_wave.png, 1024, tile in both directions
  python stylised-water-example.py compare present_folder background.png out.jpg      -> now, drawn, a bit of both; each on a ball, a wall and a dome
present_folder holds real_color/normal/rough.png and wave_*.png, made by vfx-models/elemental-3d/water-new/real.py (swirl, wave).
Same layout as those: swirl = along the water, foam at v 0 and .5; wave = up the face, foam at lip and foot. So the drawn ones fit the same models.
Needs numpy, scipy and Pillow. Offline only: not seen in Roblox yet."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, label, map_coordinates

S = 1024
# deep, body, light, pale, foam shadow, foam. Pale enough to read as drawn, muted enough for our world.
DEEP, BODY, LIGHT, PALE, SHADE, FOAM = [np.array(c, np.float32) / 255 for c in
    ((24, 74, 104), (46, 116, 146), (88, 158, 180), (142, 198, 210), (168, 206, 220), (238, 246, 247))]


def ss(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def whole(b, least):
    """Leaves out scraps: only pieces of at least so many pixels stay."""
    names, _ = label(b)
    size = np.bincount(names.ravel())
    size[0] = 0
    return size[names] >= least


class Sheet:
    def __init__(self, seed, along):
        self.r, self.along = np.random.default_rng(seed), along          # along = 'x' or 'y': the way the water runs
        self.y, self.x = np.mgrid[0:S, 0:S].astype(np.float32)

    def noise(self, long, wide):
        """Even noise 0..1 that tiles, stretched along the water."""
        sig = (wide, long) if self.along == 'x' else (long, wide)
        k = gaussian_filter(self.r.standard_normal((S, S)).astype(np.float32), sig, mode='wrap')
        order = np.empty(S * S, np.float32)
        order[k.ravel().argsort()] = np.linspace(0, 1, S * S, dtype=np.float32)
        return order.reshape(S, S)

    def move(self, a, dx=0, dy=0):
        return map_coordinates(a, [(self.y + dy) % S, (self.x + dx) % S], order=1, mode='grid-wrap')


def draw(kind, both):
    m = Sheet(*((5, 'x') if kind == 'swirl' else (30, 'y')))
    v = m.y / S
    if kind == 'swirl':                                                  # everything winds round once over a tile, as in our present picture
        bend = (m.noise(90, 90) - .5) * 46
        flow = lambda a: m.move(a, 0, m.x + bend)
        lip = foot = 0
    else:
        bend = (m.noise(150, 90) - .5) * 150 + (m.noise(60, 40) - .5) * 26
        flow = lambda a: m.move(a, bend, 0)
    # 1. large, calm light and dark. Soft in 'both', two steps in 'hard'
    calm = flow(m.noise(150, 62))
    light = .30 + .42 * calm
    if kind == 'wave':
        light += .22 * ss(.62, .12, v) - .20 * ss(.55, .95, v)            # light up at the lip, deep at the foot
    edge = lambda x, at, soft: ss(at - soft, at + soft, x)
    soft = .20 if both else .006
    col = DEEP + (BODY - DEEP) * edge(light, .26, soft)[..., None]
    col = col + (LIGHT - col) * edge(light, .56, soft)[..., None]
    # 2. three or four long patches one step darker, with hard edges, pointed at the ends
    dark = flow(m.noise(75, 17) * .8 + m.noise(24, 7) * .2)
    col = col + (DEEP * .92 - col) * (edge(dark, .80, .005) * .8)[..., None]
    # 3. a few long pale bands
    pale = flow(m.noise(110, 13))
    col = col + (PALE - col) * (edge(pale, .905, .006) * (.75 if both else .9))[..., None]
    # 4. a few foam ribbons along the water: from a thread to broad and back, forking here and there
    strip = whole(flow(m.noise(105, 10) * .85 + m.noise(34, 6) * .15) > .875, 1500)
    # 5. broad foam where water meets air: round lobes, a few holes, its own shadow
    if kind == 'swirl':
        gap = np.minimum(np.abs((v + .5) % 1 - .5), np.abs(v - .5))
        lobe = flow(m.noise(46, 18)) * .7 + m.noise(11, 11) * .2 + m.noise(90, 30) * .45
        cap = gap < .012 + .070 * ss(.45, 1.05, lobe)
    else:
        lobe = flow(m.noise(46, 16)) * .7 + m.noise(11, 11) * .2 + m.noise(30, 90) * .45
        gap = np.minimum(v, np.abs(v - .5) * 1.5)
        gap = np.minimum(gap, (1 - v) * 1.2)
        cap = gap < .014 + .115 * ss(.45, 1.10, lobe)
    holes = (m.noise(10, 10) > .93) & (gap > .022)
    foam = (strip | cap) & ~(holes & cap)
    drops = (m.noise(5, 5) > .988) & (gap < .15) & ~foam                  # small drops only beside the foam
    smooth = lambda b, s: ss(.42, .58, gaussian_filter(b.astype(np.float32), s, mode='wrap'))
    foam, drops = smooth(foam, 3.2), smooth(drops, 1.6)
    under = np.roll(foam, 7, 0)                                           # the foam throws a small shadow: gives it thickness
    col = col + (DEEP - col) * (np.clip(under - foam, 0, 1) * .45)[..., None]
    lit = edge(gaussian_filter(foam, 9, mode='wrap') + .35 * (m.noise(16, 16) - .5), .60, .10 if both else .01)
    fcol = SHADE + (FOAM - SHADE) * np.maximum(lit, smooth(strip, 2.4) * .8)[..., None]
    white = np.maximum(foam, drops)[..., None]
    return np.clip(col + (fcol - col) * white, 0, 1)


# ---- simple render, only to compare -------------------------------------------------------------------------------------------------
def tex(img, u, v):
    p = [(v % 1) * S, (u % 1) * S]
    return np.dstack([map_coordinates(img[..., i], p, order=1, mode='grid-wrap') for i in range(img.shape[2])])


def light_it(col, nrm, bump, rough, wet, rim):
    """bump: tilt from the normal picture. wet: strength of the shine. rim: dark line at the outline."""
    n = nrm + bump
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    sun = np.array([-.45, .72, .53]); half = (sun + [0, 0, 1]) / np.linalg.norm(sun + [0, 0, 1])
    lam = .62 + .46 * np.clip(n @ sun, -.3, 1)
    shine = wet * np.clip(n @ half, 0, 1) ** 60 * (1 - rough)
    out = col * lam[..., None] + shine[..., None]
    if rim:
        k = ss(.34, .20, nrm[..., 2])[..., None]
        out = out * (1 - k) + np.array([16, 48, 74]) / 255 * k
    return out


def scene(kind, sheets, size, wet, rim, tilt):
    W, H = size
    y, x = np.mgrid[0:H, 0:W].astype(float)
    zero = np.zeros((H, W, 3))
    if kind in ('ball', 'dome'):
        r = H * (.43 if kind == 'ball' else .80)
        cx, cy = W / 2, H * (.5 if kind == 'ball' else .93)
        px, py = (x - cx) / r, -(y - cy) / r
        if kind == 'dome':
            px = px * .92
        rr = px * px + py * py
        pz = np.sqrt(np.clip(1 - rr, 0, 1))
        cover = np.clip((1 - np.sqrt(rr)) * r, 0, 1)
        n = np.dstack([px, py, pz])
        c, s = np.cos(.5), np.sin(.5)
        if kind == 'ball':                                               # lies on its side, a little turned
            ax, ay = px * c + py * s, -px * s + py * c
            u, v = np.arcsin(np.clip(ax, -1, 1)) / np.pi * .9, np.arctan2(ay, pz) / (2 * np.pi) * 1.35 + .25
            sheet = 'real'
        else:                                                            # stands; its foot is the foam at v = .5
            u, v = np.arctan2(px, pz + .15) / np.pi * .85, .5 - np.arcsin(np.clip(py, 0, 1)) / np.pi * .92
            cover *= (y < cy + H * .035 * np.cos(np.clip(px, -1, 1) * 1.57) + 3 * np.sin(x / 11))
            sheet = 'real'
    else:                                                                # wall: a slab that bulges slowly
        u, v = (x - W * .06) / (W * .88), (y - H * .07) / (H * .86)
        bow = .10 * np.sin(u * 9) + .06 * np.sin(u * 21 + 1)
        n = np.dstack([bow * 2.2, .12 + 0 * x, np.ones_like(x)])
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        top = .02 + .035 * np.sin(u * 13) + .02 * np.sin(u * 37 + 2)
        cover = ((u > .012 * np.sin(v * 17)) & (u < 1 + .012 * np.sin(v * 15 + 1)) & (v > top) & (v < 1 + .012 * np.sin(u * 40))).astype(float)
        cover = gaussian_filter(cover, .7)
        u, v = u * 1.5, .015 + (v - top) * .47
        sheet = 'wave'
    col = tex(sheets[sheet], u, v)
    bump, rough = zero, np.full((H, W), .25)
    if sheet + '_n' in sheets and tilt:
        b = tex(sheets[sheet + '_n'], u, v) * 2 - 1
        bump = np.dstack([b[..., 0], b[..., 1], 0 * x]) * tilt
        rough = tex(sheets[sheet + '_r'], u, v)[..., 0]
    out = light_it(col, n, bump, rough, wet, rim and kind != 'wall')
    return np.clip(out, 0, 1), cover * (.86 if kind == 'dome' else 1)


def load(path, mode='RGB', size=None):
    im = Image.open(path).convert(mode)
    return np.asarray(im.resize(size, Image.LANCZOS) if size else im, np.float32) / 255


def save(a, path):
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(path, quality=88)


def main():
    if sys.argv[1] == 'sheets':
        both = len(sys.argv) < 4 or sys.argv[3] == 'both'
        for k in ('swirl', 'wave'):
            save(draw(k, both), f'{sys.argv[2]}/drawn_{k}.png')
        return
    where, back, out = sys.argv[2:5]
    now = {k: load(f'{where}/{k}_color.png') for k in ('real', 'wave')}
    for k in ('real', 'wave'):
        now[k + '_n'], now[k + '_r'] = load(f'{where}/{k}_normal.png'), load(f'{where}/{k}_rough.png')
    rows = [('1  Now: our present picture (offline render, not the game)', now, .5, False, .4)]
    for both in (False, True):
        d = {'real': draw('swirl', both), 'wave': draw('wave', both)}
        if both:                                                         # keep a little of the present ripples: wet, not flat
            for k in ('real', 'wave'):
                d[k + '_n'], d[k + '_r'] = np.dstack([gaussian_filter(now[k + '_n'][..., i], 11, mode='wrap') for i in range(3)]), now[k + '_r'] * .6
        rows.append((('3  A bit of both: same shapes, soft light and a wet shine inside' if both else '2  Drawn: few broad bands, calm middle, foam as clear shapes'),
                     d, .5 if both else 0, True, 1.1 if both else 0))
    H, wide, bar = 380, (380, 380, 560, 640), 30
    page = Image.new('RGB', (sum(wide), 3 * (H + bar)), (18, 18, 20))
    pen, font = ImageDraw.Draw(page), ImageFont.truetype('arialbd.ttf', 19)
    ground = Image.open(back).convert('RGB')
    for j, (name, sheets, wet, rim, tilt) in enumerate(rows):
        y0, x0 = j * (H + bar), 0
        pen.text((8, y0 + 4), name, font=font, fill=(235, 235, 235))
        for kind, w in zip(('sheet', 'ball', 'wall', 'dome'), wide):
            if kind == 'sheet':
                pic = np.asarray(Image.fromarray((sheets['wave'] * 255).astype(np.uint8)).resize((w, H), Image.LANCZOS), np.float32) / 255
            else:
                g = ground.resize((int(H * ground.width / ground.height), H), Image.LANCZOS)
                if g.width < w:
                    g = ground.resize((w, int(w * ground.height / ground.width)), Image.LANCZOS)
                g = np.asarray(g, np.float32)[-H:, :w] / 255
                col, a = scene(kind, sheets, (w * 2, H * 2), wet, rim, tilt)
                shrink = lambda q: np.asarray(Image.fromarray((np.clip(q, 0, 1) * 255).astype(np.uint8)).resize((w, H), Image.LANCZOS), np.float32) / 255
                a = shrink(a)[..., None]
                pic = g * (1 - a) + shrink(col) * a
            page.paste(Image.fromarray((np.clip(pic, 0, 1) * 255).astype(np.uint8)), (x0, y0 + bar))
            x0 += w
    page.save(out, quality=88)
    print(page.size)


main()
