"""pic_saw.py: progress/clothing/sand-acc-waist-wip.jpg from the drawings and checks/saw_<name>.jpg (7 views each)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\saw_'; F = ImageFont.truetype('arialbd.ttf', 18); w, h = 380, 520; cw, ch = 300, 330; dw = 560
R = [('a7', '7', 'Sand 7: Ring Belt, Slant Belt, Flat Scroll Case'), ('b11', '11', 'Sand 11: Double Scroll Rolls'), ('c48', '48', 'Sand 48: Toggle Belt'), ('d51', '51', 'Sand 51: Peg Pouches'), ('e_plain', None, 'Plain shirt: the three of 7'), ('f_dress', None, 'Dress of 7: Ring Belt + Double Scroll Rolls'), ('g_tunic', None, 'Tunic of 48: Toggle Belt + Peg Pouches')]
o = Image.new('RGB', (dw + 7 * (cw + 4), len(R) * (ch + 6)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=None):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 26), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
for r, (n, d, t) in enumerate(R):
    y = r * (ch + 6); s = Image.open(K + n + '.jpg').convert('RGB')
    if d: i = Image.open(W + rf'\clothing-drafts\2026-12-24-hd\{d}-hd.png').convert('RGB'); k = 1024 * ch // dw; y0 = 270; put(i.crop((0, y0, 1024, y0 + k)).resize((dw - 6, ch), Image.LANCZOS), 0, y, t)
    else: dr.text((10, y + ch // 2 - 10), t, font=F, fill='white')
    for c in range(7):
        i = s.crop((c * w, 0, c * w + w, h)); i = i.crop((0, 40, w, 40 + w * ch // cw)).resize((cw, ch), Image.LANCZOS); put(i, dw + c * (cw + 4), y, ('Front', 'Side', 'Back', 'Sprint', 'Sprint, behind', 'Close, front', 'Close, back')[c] if r == 0 else None)
o.save(W + r'\progress\clothing\sand-acc-waist-wip.jpg', quality=90); print(o.size)
