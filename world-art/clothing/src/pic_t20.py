"""pic_t20.py: progress/clothing/stone-20-wip.jpg from the drawings, checks/t20.jpg (8 views), t20c.jpg (4, tunic without cape) and t20z.jpg (6 close views)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22)
a, z, q = (Image.open(K + f).convert('RGB') for f in ('t20.jpg', 't20z.jpg', 't20c.jpg')); d, g = (Image.open(D + f).convert('RGB') for f in ('20-hd.png', '20-hd-garments.png')); cell = lambda i, n, c, w, h: i.crop((n % c * w, n // c * h, n % c * w + w, n // c * h + h))
LW = 1180; d = d.resize((LW, d.height * LW // d.width), Image.LANCZOS); g = g.resize((LW, g.height * LW // g.width), Image.LANCZOS); H = 648 * 3 + 480; o = Image.new('RGB', (LW + 8 + 4 * 420, max(H, d.height + 8 + g.height)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); w = dr.textlength(s, font=F); dr.rectangle((x, y, x + w + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d, 0, 0, 'Drawing'); put(g, 0, d.height + 8, 'Drawing, garments')
for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Slide')): put(cell(a, k, 4, 420, 640), LW + 8 + k % 4 * 420, k // 4 * 648, s)
for k, s in enumerate(('Without cape', 'Without cape, back', 'Without cape, sprint', 'Without cape, high kick')): put(cell(q, k, 4, 420, 640), LW + 8 + k * 420, 1296, s)
for j, (k, s) in enumerate(((0, 'Close, front'), (4, 'Close, back'), (2, 'Close, sprint'))): put(cell(z, k, 3, 700, 600).resize((560, 480), Image.LANCZOS), LW + 8 + j * 560, 1944, s)
o.save(W + r'\progress\clothing\stone-20-wip.jpg', quality=88); print(o.size)
