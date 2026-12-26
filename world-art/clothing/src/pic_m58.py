"""pic_m58.py: progress/clothing/mist-58-wip.jpg from the drawing and checks/m58.jpg, m58n.jpg (without vest), m58v.jpg (vest alone) and m58z.jpg (close)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\58-hd.png').convert('RGB'); a, b, z, v = (Image.open(K + n).convert('RGB') for n in ('m58.jpg', 'm58n.jpg', 'm58z.jpg', 'm58v.jpg')); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 3 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
L = [(a, 0, 'Standing, front'), (a, 1, 'Side'), (a, 2, 'Back'), (a, 3, 'Walk'), (a, 4, 'Sprint'), (a, 5, 'Sprint, side'), (a, 6, 'Sprint, low behind'), (a, 7, 'Slide'), (b, 1, 'Coat without vest'), (v, 0, 'Vest without coat')]
for k, (i, n, s) in enumerate(L): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
q = z.crop((0, 0, 640, 560)).resize((2 * w, 2 * w * 560 // 640), Image.LANCZOS); put(q.crop((0, (q.height - h) // 2, 2 * w, (q.height - h) // 2 + h)), dw + 8 + 2 * w, 2 * (h + 8), 'Close (headband = stand-in)')
o.save(W + r'\progress\clothing\mist-58-wip.jpg', quality=90); print(o.size)


