# Sheets of finished HD drawings: python sheets.py [village ...]
import os, sys
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); BG, PAPER, INK = (203, 193, 180), (226, 220, 212), (38, 34, 32)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', s)
SETS = {'leaf': [range(1, 7), range(42, 48)], 'sand': [range(7, 13), range(48, 54)], 'mist': [range(13, 19), range(54, 60)],
        'stone': [range(19, 25), range(60, 66)], 'cloud': [range(25, 31), range(66, 72)]}
def tag(d, x, y, n, s=40):
    w = d.textlength(str(n), font=F(s)); d.rounded_rectangle((x, y, x + w + 28, y + s + 16), 10, fill=INK); d.text((x + 14, y + 1), str(n), font=F(s), fill=PAPER)
for v in sys.argv[1:] or SETS:
    for k, nums in enumerate(SETS[v], 1):
        if not all(os.path.exists(os.path.join(D, f'{n}-hd.png')) for n in nums): print('not complete:', v, k); continue
        w, h = 800, 1200; o = Image.new('RGB', (3 * w, 2 * h + 90), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), f'{v.capitalize()} HD {k}', font=F(48), fill=INK)
        for i, n in enumerate(nums):
            im = Image.open(os.path.join(D, f'{n}-hd.png')).convert('RGB').resize((w, h), Image.LANCZOS); x, y = i % 3 * w, 90 + i // 3 * h; o.paste(im, (x, y)); tag(d, x + w // 2 - 30, y + h - 66, n)
        o.save(os.path.join(D, f'sheet-{v}-hd-{k}.jpg'), quality=90)
        a = [(n, os.path.join(D, f'{n}-hd-accessories.png')) for n in nums]; a = [(n, Image.open(p).convert('RGB')) for n, p in a if os.path.exists(p)]
        w = 1200; a = [(n, i.resize((w, i.height * w // i.width), Image.LANCZOS)) for n, i in a]; col = [90, 90]; pos = []
        for n, i in a: c = col.index(min(col)); pos.append((c * (w + 8), col[c])); col[c] += i.height + 8
        o = Image.new('RGB', (2 * w + 8, max(col)), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), f'{v.capitalize()} HD {k}: accessories', font=F(48), fill=INK)
        for (n, i), (x, y) in zip(a, pos): o.paste(i, (x, y)); tag(d, x + 8, y + 8, n, 30)
        o.save(os.path.join(D, f'accessories-{v}-hd-{k}.jpg'), quality=90); print(v, k, 'done')
