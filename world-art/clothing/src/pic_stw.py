"""pic_stw.py: progress/clothing/stone-acc-waist-wip.jpg from the accessory drawings, checks/stw_<nr>.jpg (8 views each) and stw_<nr>_big.jpg (4 close views)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\stw_'; F = ImageFont.truetype('arialbd.ttf', 18); w, h, cw, ch, bw, dw = 380, 520, 215, 294, 339, 620
R = [(19, 'Ring Coil (new), Toggle Pouch (Mist)'), (20, 'Rope Sack, Net Flask (new)'), (21, 'Horn Pouch (new)'), (22, 'Wooden Scroll Case (new)'), (23, 'Blanket Roll, Wooden Canteen (new)'), (24, 'Plaited Belt (new), Frame Pack (Leaf)'),
     (60, 'Pouch Belt, Round Shield (new)'), (61, 'Hip Flaps (new), Hip Gourd (Mist)'), (62, 'Wicker Basket (new), Drawstring Bag (Mist)'), (63, 'Walking Staff, Hip Roll (new)'), (64, 'Scroll Box, Map Case (new)'), (65, 'Mallet Belt (new), Drawstring Bag (Mist)')]
V = ((0, 'Front'), (1, 'Side'), (2, 'Back'), (3, 'Sprint'), (4, 'Sprint, behind'), (7, 'Slide')); B = ((0, 'Close, behind'), (1, 'Close, behind left'), (3, 'Close, front'))
o = Image.new('RGB', (dw + len(V) * (cw + 4) + len(B) * (bw + 4), len(R) * (ch + 6)), (28, 28, 30)); d = ImageDraw.Draw(o)
def put(i, x, y, s=None):
    o.paste(i, (x, y))
    if s: d.rectangle((x, y, x + d.textlength(s, font=F) + 12, y + 26), fill=(28, 28, 30)); d.text((x + 6, y + 3), s, font=F, fill='white')
for r, (n, t) in enumerate(R):
    y = r * (ch + 6); i = Image.open(W + rf'\clothing-drafts\2026-12-24-hd\{n}-hd-accessories.png').convert('RGB'); k = min((dw - 6) / i.width, (ch - 28) / i.height); i = i.resize((int(i.width * k), int(i.height * k)), Image.LANCZOS); o.paste(i, (0, y + 28)); d.text((8, y + 4), f'Stone {n}: {t}', font=F, fill='white')
    s = Image.open(K + f'{n}.jpg').convert('RGB'); x = dw
    for c, q in V: put(s.crop((c * w, 0, c * w + w, h)).resize((cw, ch), Image.LANCZOS), x, y, q if r == 0 else None); x += cw + 4
    s = Image.open(K + f'{n}_big.jpg').convert('RGB'); g = s.width // 4
    for c, q in B: put(s.crop((c * g, 0, c * g + g, s.height)).resize((bw, ch), Image.LANCZOS), x, y, q if r == 0 else None); x += bw + 4
o.save(W + r'\progress\clothing\stone-acc-waist-wip.jpg', quality=88); print(o.size)