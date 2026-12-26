"""pic_nose.py face : checks/mau_face.png, a face of the game on skin (faces/png) for look_mau.py ("face")
pic_nose.py      : progress/clothing/mist-16-nosecloth.jpg from checks/mau_16n.jpg and the drawing"""
import sys
from PIL import Image, ImageDraw
W = r'C:\Users\matvo\Documents\Claude Game'; C = W + r'\world-art\clothing\checks'
if 'face' in sys.argv:
    o = Image.new('RGBA', (512, 512), '#e0a985')
    e = ImageDraw.Draw(o)
    for x in (152, 360): e.ellipse((x - 48, 176, x + 48, 220), fill='#e8e6e2'); e.ellipse((x - 21, 168, x + 21, 220), fill='#2c2f3a')          # white and iris are separate layers in the game: drawn simply here
    for n in ('Eye_M_sharp_Left', 'Eye_M_sharp_Right', 'Mouth_M_flat'): o.alpha_composite(Image.open(f'{W}/faces/png/{n}.png').convert('RGBA'))
    o.convert('RGB').save(C + r'\mau_face.png')
else:
    i = Image.open(C + r'\mau_16n.jpg'); d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\16-hd.png').convert('RGB'); d = d.crop((130, 0, 400, 315)).resize((480, 560), Image.LANCZOS)
    o = Image.new('RGB', (480 + i.width, 560)); o.paste(d, (0, 0)); o.paste(i.crop((0, 0, i.width, 560)), (480, 0)); o = o.resize((o.width * 2 // 3, o.height * 2 // 3), Image.LANCZOS); o.save(W + r'\progress\clothing\mist-16-nosecloth.jpg', quality=90); print(o.size)
