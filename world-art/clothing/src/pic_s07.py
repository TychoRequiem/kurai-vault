"""pic_s07.py: progress/clothing/sand-07-wip.jpg from the drawing and checks/s07*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22)
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\7-hd.png').convert('RGB'); a, m, z = (Image.open(K + f).convert('RGB') for f in ('s07.jpg', 's07m.jpg', 's07z.jpg'))
top, bot, men = a.crop((0, 0, 1260, 640)), a.crop((0, 640, 1680, 1280)), m
H = 640 * 3 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 1680, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, t): o.paste(i, (x, y)); w = dr.textlength(t, font=F); dr.rectangle((x, y, x + w + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), t, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing'); x = dw + 8
put(top, x, 0, 'Sand 7, offline render: front, side, back'); put(a.crop((1260, 0, 1680, 640)), x + 1260, 0, 'Walk')
put(men, x, 648, 'Darker skin (man and woman share this body)'); put(z.crop((0, 0, 640, 480)).resize((420, 315), Image.LANCZOS), x + 1260, 648, 'Close, front'); put(z.crop((640, 0, 1280, 480)).resize((420, 315), Image.LANCZOS), x + 1260, 971, 'Close, back')
put(bot.crop((0, 0, 420, 640)), x, 1296, 'Sprint'); put(bot.crop((420, 0, 840, 640)), x + 420, 1296, 'Sprint, low behind'); put(bot.crop((840, 0, 1260, 640)), x + 840, 1296, 'Slide'); put(bot.crop((1260, 0, 1680, 640)), x + 1260, 1296, 'High kick')
o.save(W + r'\progress\clothing\sand-07-wip.jpg', quality=90); print(o.size)
