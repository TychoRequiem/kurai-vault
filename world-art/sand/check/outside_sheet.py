"""numbered before/after sheet of everything built outside the Sand village"""
from PIL import Image, ImageDraw, ImageFont
import glob, os
T = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results'
def g(k): return glob.glob(f'{T}\\*{k}*')[0]
P = [('R1  two old rock arches over the canyon', 'o35m9s', 'REMOVED: hollow, copies of each other', 1),
     ('2  span A, natural rock arch', '0zt6jv', 'KEEP (new): grown into both walls, frames the gate', 0),
     ('R3  seven far rocks + old cliff blocks', '9hgi44', 'REMOVED: hollow, not joined to the ground', 1),
     ('3  span B, natural rock arch', 'l038e5', 'KEEP (new): marks the way out', 0),
     ('R4  canyon before', '1mjyts', 'empty, no reason to stop', 1),
     ('1  village gate', '5uhl76', 'KEEP (new): same clay, colours and mark as the hall', 0),
     ('4  water traders, red tent', '8d1dtu', 'KEEP (new): well trough and pack bales on the trade road', 0),
     ('5  water traders, ochre tent', 'hche1x', 'KEEP (new): other layout than 4, cloth toned down', 0),
     ('6  road edge: 4 lamps, 2 banners, carpet rack', 'jxn0jj', 'KEEP: on clay feet along the paving', 0),
     ('7  seven table mountains in the desert', 'hbyo84', 'KEEP (new): landscape, closes the horizon', 0)]
W, H, pad = 620, 261, 46; cols = 2; rows = (len(P) + 1) // 2
S = Image.new('RGB', (cols * (W + 10) + 10, rows * (H + pad) + 10), (24, 22, 20)); d = ImageDraw.Draw(S)
f = ImageFont.truetype('arialbd.ttf', 15); f2 = ImageFont.truetype('arial.ttf', 14)
for i, (a, k, v, old) in enumerate(P):
    x, y = 10 + i % 2 * (W + 10), 10 + i // 2 * (H + pad); S.paste(Image.open(g(k)).convert('RGB').resize((W, H), Image.LANCZOS), (x, y))
    d.text((x + 2, y + H + 3), a + ('   (before)' if old else ''), font=f, fill=(235, 225, 205)); d.text((x + 2, y + H + 22), v, font=f2, fill=(225, 140, 110) if old else (165, 200, 150))
S.save(r'C:\Users\matvo\Documents\Claude Game\world-art\sand\outside-buildings-2026-12-22.jpg', quality=86); print('ok', S.size)

