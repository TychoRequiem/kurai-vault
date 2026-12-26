"""pic_maw.py: progress/clothing/mist-acc-waist-wip.jpg from the accessory drawings and checks/maw_<nr>.jpg (8 views each)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\maw_'; F = ImageFont.truetype('arialbd.ttf', 18); w, h = 380, 520; cw, ch = 300, 330; dw = 660
R = [(13, 'Toggle Pouch, Cane Flask'), (14, 'Drawstring Bag, Banded Scroll'), (15, 'Bandage Roll, Bamboo Scroll Tube'), (16, 'Toggle Pouch, Rope Coil'), (17, 'Toggle Pouch, Hip Gourd'), (18, 'Paper Umbrella, Reed Mat, Medicine Case')]
VN = ('Front', 'Side', 'Back', 'Sprint', 'Sprint, behind', 'Close, front', 'Close, back', 'Slide'); o = Image.new('RGB', (dw + 8 * (cw + 4), len(R) * (ch + 6)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=None):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 26), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
for r, (n, t) in enumerate(R):
    y = r * (ch + 6); s = Image.open(K + f'{n}.jpg').convert('RGB'); i = Image.open(W + rf'\clothing-drafts\2026-12-24-hd\{n}-hd-accessories.png').convert('RGB'); i = i.resize((dw - 6, i.height * (dw - 6) // i.width), Image.LANCZOS); put(i, 0, y + (ch - i.height) // 2 + 12); dr.text((8, y + 4), f'Mist {n}: {t}', font=F, fill='white')
    for c in range(8):
        i = s.crop((c * w, 0, c * w + w, h)); i = i.crop((0, 40, w, 40 + w * ch // cw)).resize((cw, ch), Image.LANCZOS); put(i, dw + c * (cw + 4), y, VN[c] if r == 0 else None)
o.save(W + r'\progress\clothing\mist-acc-waist-wip.jpg', quality=90); print(o.size)
