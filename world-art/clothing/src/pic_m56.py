"""pic_m56.py: progress/clothing/mist-56-wip.jpg from the two drawings, checks/m56.jpg (9 views, 4 across), m56t.jpg (top alone) and m56z.jpg (close)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
S = {k: Image.open(K + k + '.jpg').convert('RGB') for k in ('m56', 'm56t', 'm56z')}; cell = lambda k, n, c=4: S[k].crop((n % c * w, n // c * h, n % c * w + w, n // c * h + h))
L = [('m56', 0, 'Standing, front'), ('m56', 1, 'Side'), ('m56', 2, 'Back'), ('m56', 3, 'Walk'), ('m56', 4, 'Sprint'), ('m56', 5, 'Sprint, side'), ('m56', 6, 'Sprint, low behind'), ('m56', 7, 'Slide'), ('m56t', 0, 'Top without apron'), ('m56t', 1, 'Back')]
d, g = (Image.open(W + r'\clothing-drafts\2026-12-24-hd\56-hd' + e + '.png').convert('RGB') for e in ('', '-garments')); H = 3 * (h + 8) - 8
dw = round((H - 8) / (d.height / d.width + g.height / g.width)); a, b = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(a, 0, 0, 'Drawing'); put(b, 0, a.height + 8, 'Drawing, garments')
for k, (i, n, s) in enumerate(L): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
for k, n, s in ((2, 1, 'Close, back'), (3, 2, 'Close, boots')): put(S['m56z'].crop((n % 2 * 640 + 110, n // 2 * 640, n % 2 * 640 + 530, n // 2 * 640 + 640)), dw + 8 + k * w, 2 * (h + 8), s)
o.save(W + r'\progress\clothing\mist-56-wip.jpg', quality=88); print(o.size)
