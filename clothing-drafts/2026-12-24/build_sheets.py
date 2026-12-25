# Numbered sheets from raw/*.png. Add rows to SHEETS and run again: python build_sheets.py
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'raw')
W, H = 1536, 864
F = lambda s, b=True: ImageFont.truetype('C:/Windows/Fonts/' + ('segoeuib.ttf' if b else 'segoeui.ttf'), s)
INK, PAPER = (38, 34, 32), (226, 220, 212)

def raw(n):
    im = Image.open(os.path.join(R, n + '.png')).convert('RGB').resize((W, H))
    if n == 'leaf-men':  # the generator drew the middle back view twice: cut the second one out
        a, b = im.crop((0, 0, 848, H)), im.crop((1029, 0, W, H)); gap = W - a.width - b.width
        out = Image.new('RGB', (W, H)); g = gap // 3
        def fill(x, w, src): out.paste(im.crop((src, 0, src + 2, H)).resize((w, H)), (x, 0))
        fill(0, g, 2); out.paste(a, (g, 0)); fill(g + a.width, g, 206); out.paste(b, (2 * g + a.width, 0)); fill(2 * g + a.width + b.width, W - (2 * g + a.width + b.width), W - 3)
        return out
    if n == 'sand-women':  # small curl on the shoulder guard: painted out, no marks on the clothes
        d = ImageDraw.Draw(im)
        for box, at in (((1204, 197, 1221, 219), (1200, 212)), ((1326, 203, 1347, 226), (1322, 226))): d.ellipse(box, fill=im.getpixel(at))
    return im

P3 = [(250, 0), (750, 0), (1275, 0)]           # three people, front and back
G8 = [(192 + 384 * c, r) for r in (0, 1) for c in range(4)]  # 4 x 2 loose pieces
SHEETS = [  # file, title, [(raw picture, places, labels)]
    ('leaf', 'Leaf', [('leaf-women', P3, ['Zip jacket', 'Open vest', 'Wrap top']), ('leaf-men', P3, ['Hooded jacket', 'Strapped vest', 'Long coat'])]),
    ('sand', 'Sand', [('sand-women', P3, ['Long split dress', 'Cowl and drape', 'Vest and long skirt']), ('sand-men', P3, ['Vest and head cloth', 'Drape and scrolls', 'Open robe'])]),
    ('mist', 'Mist', [('mist-women', P3, ['High neck', 'Short kimono jacket', 'Vest and camouflage']), ('mist-men', P3, ['Vest and face mask', 'Crossed straps', 'Wrap coat'])]),
    ('stone', 'Stone', [('stone-women', P3, ['One sleeve and vest', 'Tunic and hooded cape', 'Half kimono']), ('stone-men', P3, ['One sleeve and vest', 'Open jacket', 'Half robe and apron'])]),
    ('cloud', 'Cloud', [('cloud-women', P3, ['One-strap vest', 'Wrap top, wide trousers', 'Short jacket']), ('cloud-men', P3, ['One-strap vest', 'Open white jacket', 'Long black coat'])]),
    ('existing-uniforms-1', 'Existing: fighter uniform', [('existing-uniforms-1', P3, ['Leaf', 'Sand', 'Mist'])]),
    ('existing-tops', 'Existing: shirts', [('existing-tops', G8, ['Field Shirt', 'School Shirt', 'Training Shirt', 'Loose Shirt', 'One Sleeve', 'Desert Shirt', 'Medic Shirt', 'Road Shirt'])]),
]
n, made = 1, []
for file, title, rows in SHEETS:
    if not all(os.path.exists(os.path.join(R, r[0] + '.png')) for r in rows): print('skipped', file); continue
    hs = [H + 76 for r in rows]; im = Image.new('RGB', (W, 96 + sum(hs)), PAPER); d = ImageDraw.Draw(im)
    d.text((36, 18), title, font=F(46), fill=INK); y = 96; first = n
    for name, places, labels in rows:
        im.paste(raw(name), (0, y)); loose = places is G8
        for (x, r), lab in zip(places, labels):
            t = f'{n}'; tw = d.textlength(t, font=F(32)); lw = d.textlength(lab, font=F(24, False))
            x0 = x - (tw + 26 + 12 + lw) / 2; yy = (y + (r + 1) * H // 2 - 42) if loose else y + H + 14
            d.rounded_rectangle((x0, yy, x0 + tw + 26, yy + 46), 10, fill=INK); d.text((x0 + 13, yy), t, font=F(32), fill=PAPER)
            d.text((x0 + tw + 38, yy + 7), lab, font=F(24, False), fill=INK); n += 1
        y += H + 76
    im.save(os.path.join(D, f'sheet-{file}.png')); made.append(im); print(f'sheet-{file}.png', first, '-', n - 1)
cw = 1100; th = [m.resize((cw, m.height * cw // W), Image.LANCZOS) for m in made]
col = [0, 0, 0]; pos = []
for t in th:
    c = col.index(min(col)); pos.append((c, col[c])); col[c] += t.height + 16
o = Image.new('RGB', (3 * cw + 32, max(col)), (60, 55, 52))
for t, (c, y) in zip(th, pos): o.paste(t, (c * (cw + 16), y))
o.save(os.path.join(D, 'overview.png')); print('overview', o.size)
