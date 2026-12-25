"""pic_sau.py: progress/clothing/sand-acc-upper-wip.jpg from the drawings and checks/sau_*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\sau_'; F = ImageFont.truetype('arialbd.ttf', 17); D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'
cw, ch, dw = 288, 336, 420; o = Image.new('RGB', (dw + 7 * cw, 6 * (ch + 6) + 2 * (ch + 6)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=''):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def cell(n, k): i = Image.open(f'{K}{n}.jpg').convert('RGB'); return i.crop((k % 4 * 480, k // 4 * 560, k % 4 * 480 + 480, k // 4 * 560 + 560)).resize((cw, ch), Image.LANCZOS)
R = [('52', 52, 'Sand 52: layered plates', range(7)), ('49', 49, 'Sand 49: two plates', range(7)), ('09', 9, 'Sand 9: round caps, hanging cloth', range(7)), ('08', 8, 'Sand 8: laced guard', (0, 7, 2, 3, 4, 5, 6)), ('10', 10, 'Sand 10: head cloth and plate', (0, 1, 2, 3, 4, 5, 6)), ('53', 53, 'Sand 53: linen cap', range(7))]
for r, (n, nr, s, ks) in enumerate(R):
    y = r * (ch + 6); d = Image.open(f'{D}{nr}-hd.png').convert('RGB'); h = int(d.width * ch / dw); put(d.crop((0, 0, d.width, h)).resize((dw, ch), Image.LANCZOS), 0, y, s)
    for j, k in enumerate(ks): put(cell(n, k), dw + j * cw, y)
X = [('x1', 'Layered plates on 49'), ('x2', 'Round caps, head cloth on 52'), ('x3', 'Two plates, cap on 8'), ('x4', 'Guard, hanging cloth on 10')]
for i, (n, s) in enumerate(X):
    for k in range(4): put(cell(n, k), 60 + (i % 2) * 4 * cw + k * cw, (6 + i // 2) * (ch + 6), s if k == 0 else '')
o.save(W + r'\progress\clothing\sand-acc-upper-wip.jpg', quality=90); print(o.size)
