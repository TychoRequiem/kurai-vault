"""pic_t63.py <63|64|65>: progress/clothing/stone-<nr>-wip.jpg from the drawings, checks/t<nr>.jpg (12 views, 4 across), t<nr>z.jpg (6 close, 3 across) and, if it is there, t<nr>c.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
nr = sys.argv[1]; W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
a, z = (Image.open(K + f't{nr}{e}.jpg').convert('RGB') for e in ('', 'z')); c = Image.open(K + f't{nr}c.jpg').convert('RGB') if os.path.exists(K + f't{nr}c.jpg') else None; d, g = (Image.open(W + rf'\clothing-drafts\2026-12-24-hd\{nr}-hd' + e + '.png').convert('RGB') for e in ('', '-garments'))
L = {'63': (('Standing, front', 'Free side', 'Back', 'Cloak side', 'Walk', 'Sprint', 'Sprint, free side', 'Sprint, low behind', 'Sprint, other leg', 'Sprint, behind', 'Slide', 'High kick'), (('Close, front', 0), ('Close, back', 1), ('Sprint, close', 2), ('From above', 3)), ('Without cloak', 'Without cloak, back', 'Without cloak, sprint', 'Without cloak, side')),
     '64': (('Standing, front', 'Side with dark sleeve', 'Back', 'Side with maroon sleeve', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Sprint, other leg', 'Sprint, behind', 'Slide', 'High kick'), (('Close, front', 0), ('Close, back', 1), ('Pegs', 2), ('From above', 3)), ()),
     '65': (('Standing, front', 'Side', 'Back', 'Other side', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Sprint, other leg', 'Sprint, behind', 'Slide', 'High kick'), (('Close, front', 0), ('Close, back', 1), ('Boots', 2), ('Boots, behind', 3)), ('Without apron', 'Without apron, back', 'Without apron, sprint', 'Without apron, side'))}[nr]
R = 4 + bool(c); H = R * (h + 8) - 8; dw = min(round((H - 8) / (d.height / d.width + g.height / g.width)), 1240); d, g = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d, 0, 0, 'Drawing'); put(g, 0, d.height + 8, 'Drawing, garments'); cell = lambda i, n, cols, w, h: i.crop((n % cols * w, n // cols * h, n % cols * w + w, n // cols * h + h))
for k, s in enumerate(L[0]): put(cell(a, k, 4, w, h), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
for k, (s, n) in enumerate(L[1]): put(cell(z, n, 3, 640, 640).crop((110, 0, 530, 640)), dw + 8 + k * w, 3 * (h + 8), s)
if c: [put(cell(c, k, 4, w, h), dw + 8 + k * w, 4 * (h + 8), s) for k, s in enumerate(L[2])]
o.save(W + rf'\progress\clothing\stone-{nr}-wip.jpg', quality=86); print(o.size)
