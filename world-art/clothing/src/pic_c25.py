"""pic_c25.py <25|26|27>: progress/clothing/cloud-<nr>-wip.jpg from the drawings, checks/c<nr>.jpg (12 views, 4 across) and c<nr>z.jpg (close, 640 x 640)"""
import sys; from PIL import Image, ImageDraw, ImageFont
nr = sys.argv[1]; W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
LAB = {'25': ([(0, 'Front'), (1, 'Left side'), (2, 'Back'), (3, 'Right side'), (4, 'Walk'), (5, 'Sprint'), (6, 'Sprint, side'), (7, 'Sprint, low behind'), (9, 'Sprint, behind'), (10, 'Slide')], [(0, 90, 'Close, front'), (1, 180, 'Close, back')]),
       '26': ([(0, 'Front'), (1, 'Left side'), (2, 'Back'), (4, 'Walk'), (5, 'Sprint'), (6, 'Sprint, side'), (7, 'Sprint, low behind'), (9, 'Sprint, behind'), (10, 'Slide'), (11, 'High kick')], [(0, 110, 'Close, front'), (1, 110, 'Close, back')]),
       '27': ([(0, 'Front'), (1, 'Left side'), (2, 'Back'), (4, 'Walk'), (5, 'Sprint'), (6, 'Sprint, side'), (7, 'Sprint, low behind'), (9, 'Sprint, behind'), (10, 'Slide'), (11, 'High kick')], [(0, 110, 'Close, front'), (1, 110, 'Close, back')])}[nr]
a, z = (Image.open(K + n).convert('RGB') for n in (f'c{nr}.jpg', f'c{nr}z.jpg')); d, g = (Image.open(W + rf'\clothing-drafts\2026-12-24-hd\{nr}-hd' + e + '.png').convert('RGB') for e in ('', '-garments'))
H = 3 * (h + 8) - 8; dw = round((H - 8) / (d.height / d.width + g.height / g.width)); d, g = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d, 0, 0, f'Drawing {nr}'); put(g, 0, d.height + 8, 'Drawing, garments')
for k, (n, s) in enumerate(LAB[0]): put(a.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h)), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
for k, (n, x, s) in enumerate(LAB[1]): put(z.crop((n % 3 * 640 + x, n // 3 * 640, n % 3 * 640 + x + 420, n // 3 * 640 + 640)), dw + 8 + (k + 2) * w, 2 * (h + 8), s)
o.save(W + rf'\progress\clothing\cloud-{nr}-wip.jpg', quality=88); print(o.size)
