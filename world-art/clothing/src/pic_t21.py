"""pic_t21.py: progress/clothing/stone-21-wip.jpg from checks/t21.jpg, t21z.jpg and t21a.jpg, with the drawing beside them"""
from PIL import Image, ImageDraw, ImageFont
W = 'C:/Users/matvo/Documents/Claude Game'; C = W + '/world-art/clothing/checks/'; F = ImageFont.truetype('arialbd.ttf', 19); w, h, g = 420, 640, 8
a, z, u = (Image.open(C + n + '.jpg').convert('RGB') for n in ('t21', 't21z', 't21a')); d = Image.open(W + '/clothing-drafts/2026-12-24-hd/21-hd.png').convert('RGB')
o = Image.new('RGB', (6 * (w + g) - g, 3 * (h + g) - g), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, c, r, s): x, y = c * (w + g), r * (h + g); o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 28), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
v = lambda i: a.crop((i % 4 * w, i // 4 * h, i % 4 * w + w, i // 4 * h + h))
def fit(i, W_, H_): k = min(W_ / i.width, H_ / i.height); q = i.resize((int(i.width * k), int(i.height * k)), Image.LANCZOS); b = Image.new('RGB', (W_, H_), i.getpixel((2, 2))); b.paste(q, ((W_ - q.width) // 2, (H_ - q.height) // 2)); return b
put(fit(d.crop((0, 0, 512, 1510)), w, h), 0, 0, 'Drawing 21'); put(fit(d.crop((520, 0, 1024, 1510)), w, h), 1, 0, 'Drawing, back')
for k, (i, s) in enumerate(((0, 'Front'), (2, 'Back'), (3, 'Right side'), (1, 'Left side'))): put(v(i), 2 + k, 0, s)
for k, (i, s) in enumerate(((4, 'Walk'), (5, 'Sprint'), (6, 'Sprint, left'), (7, 'Sprint, behind'), (8, 'Sprint, right'), (9, 'Sprint, behind right'))): put(v(i), k, 1, s)
put(v(10), 0, 2, 'Slide'); put(v(11), 1, 2, 'High kick')
for k, (x, y, s) in enumerate(((110, 0, 'Close, front'), (750, 0, 'Close, back'), (750, 640, 'Belt'))): put(z.crop((x, y, x + 420, y + 640)), 2 + k, 2, s)
put(fit(u.crop((0, 0, 420, 480)), w, h), 5, 2, 'High-neck top alone'); o.save(W + '/progress/clothing/stone-21-wip.jpg', quality=88); print(o.size)
