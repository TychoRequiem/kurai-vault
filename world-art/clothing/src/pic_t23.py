"""pic_t23.py: progress/clothing/stone-23-wip.jpg from the drawing, checks/t23.jpg (10 views, 4 across), t23z.jpg (close) and t23n.jpg (without sash)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
a, z, s_ = (Image.open(K + n).convert('RGB') for n in ('t23.jpg', 't23z.jpg', 't23s.jpg')); d, g = (Image.open(W + r'\clothing-drafts\2026-12-24-hd\23-hd' + e + '.png').convert('RGB') for e in ('', '-garments'))
H = 3 * (h + 8) - 8; dw = round((H - 8) / (d.height / d.width + g.height / g.width)); d, g = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d, 0, 0, 'Drawing'); put(g, 0, d.height + 8, 'Drawing, garments')
L = ['Standing, front', 'Side', 'Back', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Slide']
for k, s in enumerate(L): put(a.crop((k % 4 * w, k // 4 * h, k % 4 * w + w, k // 4 * h + h)), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
put(a.crop((w, 2 * h, 2 * w, 3 * h)), dw + 8, 2 * (h + 8), 'High kick'); put(s_.crop((0, 0, w, h)), dw + 8 + w, 2 * (h + 8), 'Shirt without the vest')
for k, n, s in ((2, 0, 'Close, front'), (3, 1, 'Close, back')): put(z.crop((n * 640 + 90, 0, n * 640 + 510, 640)), dw + 8 + k * w, 2 * (h + 8), s)
o.save(W + r'\progress\clothing\stone-23-wip.jpg', quality=88); print(o.size)
