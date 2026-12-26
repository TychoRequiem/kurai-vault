"""pic_m59.py: progress/clothing/mist-59-wip.jpg from the two drawings, checks/m59.jpg (8 views, 4 across), m59n.jpg (jacket without the sash) and m59c.jpg (close)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
S = {k: Image.open(K + k + '.jpg').convert('RGB') for k in ('m59', 'm59n', 'm59c')}; cell = lambda k, n, c=4: S[k].crop((n % c * w, n // c * h, n % c * w + w, n // c * h + h))
L = [('m59', 0, 'Standing, front'), ('m59', 1, 'Side'), ('m59', 2, 'Back'), ('m59', 3, 'Walk'), ('m59', 4, 'Sprint'), ('m59', 5, 'Sprint, side'), ('m59', 6, 'Sprint, low behind'), ('m59', 7, 'Slide'), ('m59n', 0, 'Jacket without sash')]
d, g = (Image.open(W + r'\clothing-drafts\2026-12-24-hd\59-hd' + e + '.png').convert('RGB') for e in ('', '-garments')); H = 3 * (h + 8) - 8
dw = round((H - 8) / (d.height / d.width + g.height / g.width)); a, b = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(a, 0, 0, 'Drawing'); put(b, 0, a.height + 8, 'Drawing, garments')
for k, (i, n, s) in enumerate(L): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
for k, n, s in ((1, 0, 'Close, neck'), (2, 3, 'Close, sash'), (3, 2, 'Close, sandals')): put(S['m59c'].crop((n % 2 * 640 + 110, n // 2 * 640, n % 2 * 640 + 530, n // 2 * 640 + 640)), dw + 8 + k * w, 2 * (h + 8), s)
o.save(W + r'\progress\clothing\mist-59-wip.jpg', quality=88); print(o.size)
