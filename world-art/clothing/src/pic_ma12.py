"""pic_ma12.py: progress/clothing/mist-acc12-wip.jpg from the drawings and checks/ma12_*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\ma12_'; F = ImageFont.truetype('arialbd.ttf', 17); D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'
cw, ch, dw = 288, 336, 420; gap = 6; o = Image.new('RGB', (dw + 6 * cw, 3 * (2 * ch + gap) + ch), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=''):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def cell(n, k, w=cw, h=ch): i = Image.open(f'{K}{n}.jpg').convert('RGB'); return i.crop((k % 4 * 480, k // 4 * 560, k % 4 * 480 + 480, k // 4 * 560 + 560)).resize((w, h), Image.LANCZOS)
R = [(59, 'Mist 59: straw rain cape, head cloth, scoop', 6, ''), (58, 'Mist 58: scroll tube, rolled cloak', 6, 'Pouch and gloves: the present ones'), (57, 'Mist 57: satchel, lunch box', 6, 'Headband: Tied Band of 16')]
for r, (nr, s, big, t) in enumerate(R):
    y = r * (2 * ch + gap); d = Image.open(f'{D}{nr}-hd.png').convert('RGB'); a = Image.open(f'{D}{nr}-hd-accessories.png').convert('RGB'); ah = a.height * dw // a.width; h = 2 * ch - ah; w = d.width * h // d.height; put(Image.new('RGB', (dw, h), d.getpixel((4, 4))), 0, y); put(d.resize((w, h), Image.LANCZOS), (dw - w) // 2, y); put(a.resize((dw, ah), Image.LANCZOS), 0, y + h); put(Image.new('RGB', (1, 1)), 0, y, s)
    for j, k in enumerate((0, 1, 2, 3)): put(cell(nr, k), dw + j * cw, y)
    for j, k in enumerate((4, 5, 6, 7)): put(cell(nr, k), dw + j * cw, y + ch)
    put(cell(nr, big, 2 * cw, 2 * ch), dw + 4 * cw, y, t)
y = 3 * (2 * ch + gap)
for k, (n, i, s) in enumerate((('59h', 0, '59 with the Woven Hat of 6'), ('59h', 1, ''), ('59h', 2, ''), ('59h', 3, 'Slide'), ('58g', 0, '58, Work Gloves of 47'), ('58g', 1, ''))): put(cell(n, i), dw + k * cw, y, s)
o.save(W + r'\progress\clothing\mist-acc12-wip.jpg', quality=89); print(o.size)
