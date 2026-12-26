"""Sneak peeks of Leaf and Sand from pictures that already existed: crop and calm grade only, nothing painted in."""
import os, shutil; from brand import *
D = OUT + 'sneak-peeks\\villages\\'; os.makedirs(D, exist_ok=True)
G = r'progress\gallery-2026-12-24' + '\\'
MISSION = r'progress\missions\raw' + '\\'
REF = r'world-art\sand\sand-village-refined-2026-12-22.jpg'
WEST = r'progress\villages\sand-look-west.jpg'
# name: (file, x, y, w, h of the cut, width, height of the picture, grade)
P = {
    'leaf-2-street-by-day': (G + '04-leaf-street-by-day.jpg', 214, 28, 811, 456, 1600, 900, dict(sat=.9, red=.72, con=1.04, exp=1.05, vig=.25)),
    'leaf-3-classroom': (G + '05-leaf-academy-classroom.jpg', 60, 0, 1358, 764, 1600, 900, dict(sat=.8, red=.72, con=1.04, exp=.94, vig=.35)),
    'leaf-4-mountain-shrine': (MISSION + 'shrine.jpg', 262, 0, 906, 510, 1600, 900, dict(sat=.95, red=.82, con=1.04, exp=1.32, vig=.2)),
    'leaf-5-east-road-at-night': (MISSION + 'lamp-lit.jpg', 330, 60, 838, 471, 1600, 900, dict(sat=.95, red=.85, con=1.05, exp=1.12, vig=.25)),
    'sand-1-market-street': (G + '07-sand-market-street.jpg', 0, 0, 1358, 764, 1600, 900, dict(sat=.98, red=.78, con=1.06, exp=1.05, vig=.18)),
    'sand-2-from-above': (G + '08-sand-from-above.jpg', 250, 24, 1386, 780, 1600, 900, dict(sat=.98, red=.8, con=1.1, exp=1.04, vig=.2)),
    'sand-3-canyon-village': (REF, 60, 4, 1330, 368, 1920, 531, dict(sat=1.0, red=.8, con=1.12, exp=1.04, vig=.15)),
    'sand-4-stone-arch': (REF, 1440, 772, 1330, 368, 1920, 531, dict(sat=.88, red=.75, con=1.06, exp=.98, vig=.25)),
    'sand-5-tea-house': (WEST, 816, 36, 752, 423, 1600, 900, dict(sat=.92, red=.78, con=1.08, exp=1.02, vig=.25)),
}
shutil.copy(OUT + r'sneak-peeks\peek-2-lantern-street.jpg', D + 'leaf-1-lantern-street.jpg')
for n, (f, x, y, w, h, W, H, g) in P.items():
    a = load(f); assert x + w <= a.shape[1] and y + h <= a.shape[0], (n, a.shape)
    a = calm(crop(a, x, y, w, h, W, H), **g)
    k = W / w                                     # small sources get a light sharpening after enlarging
    if k > 1.15: a = np.clip(a + .45 * (a - cv2.GaussianBlur(a, (0, 0), k * .7)), 0, 1)
    Image.fromarray((a * 255 + .5).astype(np.uint8)).save(D + n + '.jpg', quality=93, subsampling=0)
    print(n, W, H, 'enlarged %.2f' % k)
names = sorted(os.listdir(D)); names = [n for n in names if n.endswith('.jpg')]
cw, ch, gap = 800, 450, 12
s = Image.new('RGB', (cw * 2 + gap * 3, (ch + gap) * 5 + gap), (11, 11, 13))
for col, v in enumerate(('leaf', 'sand')):
    for row, n in enumerate([m for m in names if m.startswith(v)]):
        im = Image.open(D + n); im.thumbnail((cw, ch), Image.LANCZOS)
        s.paste(im, (gap + col * (cw + gap), gap + row * (ch + gap) + (ch - im.height) // 2))
s.save(OUT + 'village-peeks-sheet.jpg', quality=88)
