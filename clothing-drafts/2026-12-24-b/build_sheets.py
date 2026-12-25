# Sheets, single drawings and overview from raw/*.png (drafts 42-71): python build_sheets.py
# raw/acc-<village>.png (loose accessories, see ACC) becomes accessories-<village>.png, labels in ACC.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'raw')
W, H = 1536, 864
F = lambda s, b=True: ImageFont.truetype('C:/Windows/Fonts/' + ('segoeuib.ttf' if b else 'segoeui.ttf'), s)
INK, PAPER = (38, 34, 32), (226, 220, 212)
FIRST = 42
SHEETS = [  # file, title, [(raw picture, labels)]
    ('leaf', 'Leaf', [('leaf-women', ['Scout, half cape', 'Senior, vest, long skirt', 'Tea house owner']),
                      ('leaf-men', ['Night operative, hood', 'Beginner, open jacket', 'Carpenter'])]),
    ('sand', 'Sand', [('sand-women', ['Traveller, hooded cloak', 'Fighter, wide jumpsuit', 'Market seller']),
                      ('sand-men', ['Scout, cropped jacket', 'Senior, long closed coat', 'Potter'])]),
    ('mist', 'Mist', [('mist-women', ['Night operative, hood', 'Heavy fighter, half skirt', 'Fish seller']),
                      ('mist-men', ['Beginner, funnel neck', 'Senior, split coat', 'Boatman, straw cape'])]),
    ('stone', 'Stone', [('stone-women', ['Scout, jumpsuit', 'Heavy fighter, thigh plates', 'Farmer']),
                        ('stone-men', ['Traveller, side cape', 'Senior, vest, long robe', 'Stonecutter'])]),
    ('cloud', 'Cloud', [('cloud-women', ['Beginner, hooded top', 'Senior, long tabard', 'Tea house server']),
                        ('cloud-men', ['Heavy fighter, big shoulders', 'Night operative, split skirt', 'Noodle cook'])]),
]
ACC = {  # village: (columns, rows, [(numbers, name)]), reading order; raw/acc-<village>.png
    'leaf': (4, 3, [('42 43', 'Headband'), ('42 43', 'back'), ('44', 'Kerchief'), ('44', 'back'), ('47', 'Towel'), ('47', 'back'),
                    ('45', 'Face mask'), ('42', 'Belt pouch'), ('45', 'Thigh pouch'), ('46', 'Waist plate'), ('47', 'Tool belt'), ('47', 'back')]),
    'sand': (5, 2, [('48 51', 'Headband'), ('48 51', 'back'), ('49 52', 'Neck plate'), ('49 52', 'back'), ('48', 'Buckle belt'),
                    ('50', 'Head cloth'), ('50', 'back'), ('53', 'Cloth cap'), ('53', 'back'), ('51', 'Belt pouches')]),
    'mist': (5, 2, [('55 57', 'Headband'), ('55 57', 'back'), ('58', 'Neck plate'), ('58', 'back'), ('55', 'Shoulder guard'),
                    ('56', 'Kerchief'), ('56', 'back'), ('59', 'Towel'), ('59', 'back'), ('55', 'back')]),
    'stone': (5, 2, [('60 63', 'Headband'), ('60 63', 'back'), ('61 64', 'Neck plate'), ('61 64', 'back'), ('60', 'Belt'),
                     ('62', 'Head cloth'), ('62', 'back'), ('65', 'Head cloth'), ('65', 'back'), ('61', 'Plate belt')]),
    'cloud': (5, 2, [('66 69', 'Headband'), ('66 69', 'back'), ('67', 'Neck plate'), ('67', 'back'), ('69', 'Shoulder plates'),
                     ('70', 'Head cloth'), ('70', 'back'), ('70', 'Face mask'), ('71', 'Head cloth'), ('71', 'back')]),
}

def spans(im):
    """Left and right edge of each figure, from columns that differ from the background."""
    a = np.asarray(im).astype(int); bg = a[4:40, :].reshape(-1, 3).mean(0)
    on = (abs(a[40:-20] - bg).sum(2) > 90).sum(0) > 1
    runs, s = [], None
    for x, v in enumerate(list(on) + [False]):
        if v and s is None: s = x
        if not v and s is not None:
            if x - s > 60: runs.append([s, x])
            s = None
    return runs

def raw(name):
    """Raw picture with small paint fixes; the files in raw/ stay as they came out."""
    p = Image.open(os.path.join(R, name + '.png')).convert('RGBA')  # some came out with a transparent background
    p = Image.alpha_composite(Image.new('RGBA', p.size, (207, 199, 186, 255)), p).convert('RGB').resize((W, H), Image.LANCZOS); S = 4
    def paint(box, polys):  # smooth polygons: [(points, fill, outline points)]
        c = p.crop(box).resize(((box[2] - box[0]) * S, (box[3] - box[1]) * S), Image.LANCZOS); d = ImageDraw.Draw(c)
        t = lambda q: [((x - box[0]) * S, (y - box[1]) * S) for x, y in q]
        for pts, fill, line in polys:
            d.polygon(t(pts), fill=fill)
            if line: d.line(t(line), fill=(24, 20, 20), width=5)
        p.paste(c.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS), box[:2])
    if name == 'sand-women':  # 49: undershirt closes the low neckline
        paint((590, 195, 630, 235), [([(594, 201), (624, 201), (609, 230)], (92, 34, 40), [(594, 201), (609, 202.5), (624, 201)])])
    if name == 'stone-women':  # 60, back view: stray black cuff on the bare right hand
        skin = (238, 200, 176)
        paint((410, 385, 452, 425), [([(419, 398.5), (435, 395), (442, 411), (434, 413), (424, 409), (419, 406)], skin, [(418.5, 398.5), (435, 394.8)]),
                                     ([(435, 395), (436, 397), (441.5, 411), (440, 411)], skin, [(435.3, 395), (442.5, 412)]), ([(419, 399), (420, 399), (419, 406)], skin, [(419, 399), (418.4, 407)])])
    return p

def label(d, x, yy, t, lab):
    tw = d.textlength(t, font=F(32)); lw = d.textlength(lab, font=F(24, False)); w = tw + 38 + lw
    x0 = min(max(12, x - w / 2), W - 12 - w)
    d.rounded_rectangle((x0, yy, x0 + tw + 26, yy + 46), 10, fill=INK); d.text((x0 + 13, yy), t, font=F(32), fill=PAPER)
    d.text((x0 + tw + 38, yy + 7), lab, font=F(24, False), fill=INK)

if __name__ == '__main__':
    n, made = FIRST, []
    for file, title, rows in SHEETS:
        if not all(os.path.exists(os.path.join(R, r[0] + '.png')) for r in rows): n += 6; print('skipped', file); continue
        im = Image.new('RGB', (W, 96 + (H + 76) * 2), PAPER); d = ImageDraw.Draw(im)
        d.text((36, 18), title, font=F(46), fill=INK); y = 96; first = n
        for name, labels in rows:
            p = raw(name); im.paste(p, (0, y))
            r = spans(p)
            if len(r) != 6: print('  check', name, 'figures found:', r); r = [[k * 256 + 8, k * 256 + 248] for k in range(6)]
            for k, lab in enumerate(labels):
                a, b = r[2 * k][0], r[2 * k + 1][1]; label(d, (a + b) / 2, y + H + 14, f'{n}', lab)
                lo = 0 if k == 0 else (r[2 * k - 1][1] + a) // 2; hi = W if k == 2 else (b + r[2 * k + 2][0]) // 2
                p.crop((lo, 0, hi, H)).save(os.path.join(D, f"{n}-{file}-{lab.lower().replace(',', '').replace(' ', '-')}.png")); n += 1
            y += H + 76
        im.save(os.path.join(D, f'sheet-{file}-2.png')); made.append(im); print(f'sheet-{file}-2.png', first, '-', n - 1)
        q = os.path.join(R, f'acc-{file}.png')
        if file in ACC and os.path.exists(q):
            cols, rws, items = ACC[file]; h = H // rws; w = W // cols; p = raw(f'acc-{file}')
            o = Image.new('RGB', (W, 96 + rws * (h + 66)), PAPER); d = ImageDraw.Draw(o); d.text((36, 18), title + ': accessories', font=F(46), fill=INK)
            for k, (t, lab) in enumerate(items):
                r, c = divmod(k, cols); yy = 96 + r * (h + 66)
                if c == 0: o.paste(p.crop((0, r * h, W, (r + 1) * h)), (0, yy))
                label(d, w * c + w / 2, yy + h + 9, t, lab)
            o.save(os.path.join(D, f'accessories-{file}.png')); print(f'accessories-{file}.png')
    if len(made) > 1:
        cw = 1000; th = [m.resize((cw, m.height * cw // W), Image.LANCZOS) for m in made]; h = th[0].height
        o = Image.new('RGB', (3 * cw + 32, 2 * h + 16), (60, 55, 52))
        for k, t in enumerate(th): o.paste(t, ((k % 3) * (cw + 16), (k // 3) * (h + 16)))
        o.save(os.path.join(D, 'overview-2.jpg'), quality=88); print('overview', o.size)
