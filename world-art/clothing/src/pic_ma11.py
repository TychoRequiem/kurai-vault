"""pic_ma11.py: progress/clothing/mist-acc11-wip.jpg from the drawings and checks/ma11_*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\ma11_'; F = ImageFont.truetype('arialbd.ttf', 17); D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'
cw, ch, dw = 288, 336, 420; gap = 6; hd = 150; o = Image.new('RGB', (dw + 6 * cw, 3 * (2 * ch + gap) + ch), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=''):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def cell(n, k): i = Image.open(f'{K}{n}.jpg').convert('RGB'); return i.crop((k % 4 * 480, k // 4 * 560, k % 4 * 480 + 480, k // 4 * 560 + 560)).resize((cw, ch), Image.LANCZOS)
R = [(55, 'Mist 55: iron plates with strap, shin guards', (0, 1, 2, 3, 4, 5, 6, 7), 'Belt pouch: the present one'), (54, 'Mist 54: mask, capsule belt, splint bracers', (0, 1, 2, 3, 4, 5, 6, 7), 'Whistle: the present one of Leaf 42'), (56, 'Mist 56: fish tray, towel', (0, 1, 2, 3, 4, 5, 6, 7), 'Head scarf of Leaf 44, bag of Mist 14')]
for r, (nr, s, ks, t) in enumerate(R):
    y = r * (2 * ch + gap); d = Image.open(f'{D}{nr}-hd.png').convert('RGB'); a = Image.open(f'{D}{nr}-hd-accessories.png').convert('RGB'); ah = a.height * dw // a.width; h = 2 * ch - ah; w = d.width * h // d.height; put(Image.new('RGB', (dw, h), d.getpixel((4, 4))), 0, y); put(d.resize((w, h), Image.LANCZOS), (dw - w) // 2, y); put(a.resize((dw, ah), Image.LANCZOS), 0, y + h); put(Image.new('RGB', (1, 1)), 0, y, s)
    for j, k in enumerate(ks[:4]): put(cell(nr, k), dw + j * cw, y)
    for j, k in enumerate(ks[4:]): put(cell(nr, k), dw + j * cw, y + ch)
    big = Image.open(f'{K}{nr}.jpg').convert('RGB'); k = {55: 5, 54: 4, 56: 6}[nr]; z = big.crop((k % 4 * 480, 560, k % 4 * 480 + 480, 1120)).resize((2 * cw, 2 * ch), Image.LANCZOS); put(z, dw + 4 * cw, y, t)
y = 3 * (2 * ch + gap)
for k, s in enumerate(('55, left arm up', 'Mask without hood', 'Mask, behind', '55, slide')): put(cell('55x', k), dw + k * cw, y, s)
o.save(W + r'\progress\clothing\mist-acc11-wip.jpg', quality=89); print(o.size)
