"""pic_4344.py: progress/clothing/leaf-43-44-moving-wip.jpg from checks/m43a, m43b, m44a, m44b (10 views each), m44c, m44d, m44e"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
S = {k: Image.open(K + k + '.jpg').convert('RGB') for k in ('m43a', 'm43b', 'm44a', 'm44b', 'm44c', 'm44d', 'm44e')}; cell = lambda k, n: S[k].crop((n % 5 * w, n // 5 * h, n % 5 * w + w, n // 5 * h + h)); V = ((0, 'front'), (1, 'side'), (2, 'back'), (4, 'sprint'), (5, 'sprint, side'), (6, 'sprint, behind'))
R_ = [[(k, n, f'{o} {s}, {v}') for n, v in V] for k, o, s in (('m43a', '43', 'BEFORE'), ('m43b', '43', 'NOW'), ('m44a', '44', 'BEFORE'), ('m44b', '44', 'NOW'))] + [[('m44c', 0, 'Dress, no apron'), ('m44c', 2, 'Same, sprint'), ('m44d', 0, 'Apron over Leaf 2'), ('m44d', 2, 'Same, sprint'), ('m43b', 7, '43 slide'), ('m44b', 7, '44 slide')]]
o = Image.new('RGB', (6 * w, 5 * (h + 8)), (28, 28, 30)); d = ImageDraw.Draw(o)
for r, L in enumerate(R_):
    for c, (k, n, s) in enumerate(L): x, y = c * w, r * (h + 8); o.paste(cell(k, n), (x, y)); q = d.textlength(s, font=F); d.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); d.text((x + 7, y + 4), s, font=F, fill='white')
o.save(W + r'\progress\clothing\leaf-43-44-moving-wip.jpg', quality=88); print(o.size)
