"""Makes drawn-looking frames out of a simulated (or filmed) 4x4 sheet with alpha. Belongs to stylised-vfx-guide.md, chapters 3 and 7.
  python stylised-vfx-example.py sheet   in.png out.png [hard|both]    -> 1024 x 1024, 4x4, ready for OneShot (with held drawings)
  python stylised-vfx-example.py compare in.png background.png out.jpg -> source, hard and both, on a background from the game
Needs numpy, scipy and Pillow. Offline only: it has not been seen in Roblox yet."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as blur, zoom

N, UP = 4, 3                 # cells per side; work 3x larger and scale down last: that keeps hard edges clean
SIMPLE = 2.4                 # bigger = fewer and larger shapes
DIE_FROM = .50               # part of the life after which holes open
# colour, and from which heat on. Fire; swap these four for another element.
RAMP = [((92, 20, 26), 0), ((226, 78, 28), .30), ((255, 160, 46), .56), ((255, 232, 150), .80)]
# which source frame stands in which of the 16 cells. The same number twice = a held drawing: quick at the start, slow at the end.
HOLDS = [1, 3, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 12, 13]


def noise(shape, seed, scales, tall):
    """Tall noise (flames stand up), evened out so that 10% progress removes 10% of the area."""
    r, n = np.random.default_rng(seed), 0
    for weight, s in zip((.7, .3), scales):
        k = blur(r.standard_normal(shape), (s * tall * UP / 3, s * UP / 3))
        n = n + weight * (k - k.min()) / (k.max() - k.min())
    order = n.ravel().argsort().argsort().reshape(shape)
    return order / order.max()


def step(v, at, width=.012):
    return np.clip((v - at) / width + .5, 0, 1)


def cell(sheet, i):
    c = sheet.shape[0] // N
    y, x = divmod(i, N)
    return sheet[y*c:(y+1)*c, x*c:(x+1)*c].copy()


def draw(source, i, both):
    size, age = source.shape[0], i / (N * N - 1)
    edge = np.minimum.outer(np.minimum(np.arange(size), np.arange(size)[::-1]), np.full(size, size))
    guard = np.clip(np.minimum(edge, edge.T) / (size * .05), 0, 1)       # nothing may touch the cell border
    a, light = source[..., 3] * guard, source[..., 0] * .35 + source[..., 1] * .65
    a, light = (blur(zoom(v, UP, order=1), SIMPLE * UP) for v in (a, light * a))
    heat = light / np.maximum(a, .05)
    lick = noise(a.shape, 11 + i // 2, (16, 7), 2.6)                      # bites C-shapes out of the outline, leaves points that aim up
    rim = 1 - np.clip(blur((a > .4).astype(np.float32), 7 * UP) * 1.6 - .5, 0, 1)
    a = a - rim * np.clip(lick - .45, 0, 1) * (.5 + .9 * min(i / 6, 1))
    gone = np.clip((age - DIE_FROM) / (1 - DIE_FROM), 0, 1) ** 1.3
    body = step(a, .42) * step(noise(a.shape, 5, (20, 8), 2.4), gone * 1.02 - .01)
    inside = np.clip(blur(body, 5 * UP) * 1.15, 0, 1)                     # so the inner bands follow the outline
    h = np.clip((heat - .28) / .5, 0, 1) * (.35 + .65 * inside) * (.98 - .42 * age)
    h = blur(h * (.74 + .46 * noise(a.shape, 31 + i // 3, (34, 15), 2.0)), 1.6 * UP)   # few large bands, no specks
    rgb = np.zeros(a.shape + (3,), np.float32)
    for colour, at in RAMP:
        k = step(h, at, .30 if both else .012)[..., None] if at else 1
        rgb = rgb * (1 - k) + np.array(colour, np.float32) / 255 * k
    small = lambda v: np.asarray(Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).resize((size, size), Image.LANCZOS), np.float32) / 255
    return np.dstack([small(rgb), small(body)])                           # colour also stands under the clear parts: no dark rims


def load(path, mode):
    return np.asarray(Image.open(path).convert(mode), np.float32) / 255


def save(v, path):
    Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).save(path, quality=86)


def main():
    kind, source = sys.argv[1], load(sys.argv[2], 'RGBA')
    if kind == 'sheet':
        both = len(sys.argv) < 5 or sys.argv[4] == 'both'
        made = {i: draw(cell(source, i), i, both) for i in sorted(set(HOLDS))}
        cells = [made[i] for i in HOLDS]
        save(np.vstack([np.hstack(cells[r*N:(r+1)*N]) for r in range(N)]), sys.argv[3])
        cover = [int(100 * made[i][..., 3].mean()) for i in sorted(made)]
        print('area covered per drawing, %:', cover)
        return
    size = source.shape[0] // N
    back = np.asarray(Image.open(sys.argv[3]).convert('RGB').resize((size, size), Image.LANCZOS), np.float32) / 255
    on = lambda c: back * (1 - c[..., 3:]) + c[..., :3] * c[..., 3:]
    pick = [1, 3, 5, 7, 9, 11, 13, 14]
    rows = [np.hstack([on(cell(source, i)) for i in pick])] + [np.hstack([on(draw(cell(source, i), i, b)) for i in pick]) for b in (False, True)]
    names = ['1  Simulation as it comes out (our own fire simulation)', '2  Same frames, drawn: simple outline, 4 hard tones, holes instead of fading',
             '3  A bit of both: hard outline and holes, soft glow inside']
    page, high = Image.new('RGB', (rows[0].shape[1], 3 * (size + 28)), (18, 18, 20)), size + 28
    pen, font = ImageDraw.Draw(page), ImageFont.truetype('arialbd.ttf', 19)
    for k, r in enumerate(rows):
        page.paste(Image.fromarray((np.clip(r, 0, 1) * 255).astype(np.uint8)), (0, k * high + 28))
        pen.text((8, k * high + 3), names[k], font=font, fill=(235, 235, 235))
    page.save(sys.argv[4], quality=86)


main()
