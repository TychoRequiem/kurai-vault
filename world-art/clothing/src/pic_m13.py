"""pic_m13.py: progress/clothing/mist-13-wip.jpg from the drawing, checks/m13.jpg (8 views, 4 across), m13z.jpg (close) and m13n.jpg (jacket alone, white light)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22)
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\13-hd.png').convert('RGB'); a, z, n = (Image.open(K + f).convert('RGB') for f in ('m13.jpg', 'm13z.jpg', 'm13n.jpg')); cell = lambda i, k, c, w, h: i.crop((k % c * w, k // c * h, k % c * w + w, k // c * h + h))
H = 640 * 2 + 520 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * 420, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Slide')): put(cell(a, k, 4, 420, 640), dw + 8 + k % 4 * 420, k // 4 * 648, s)
x = dw + 8
for i, k, w, h, s in ((z, 0, 840, 700, 'Close, front'), (z, 1, 840, 700, 'Close, back'), (n, 0, 560, 700, 'Without wrap, white light')): c = cell(i, k, 2, w, h); q = w * 520 // h; put(c.resize((q, 520), Image.LANCZOS), x, 1296, s); x += q + 8
o.save(W + r'\progress\clothing\mist-13-wip.jpg', quality=90); print(o.size)
