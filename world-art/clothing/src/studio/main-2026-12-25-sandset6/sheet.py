"""contact sheet of a clothing set: python sheet.py out.jpg "Label|picture.jpg|top|height" ...   (pictures of screen_capture, 1425 wide; an empty label = the picture has one already)"""
import sys
from PIL import Image, ImageDraw, ImageFont
W, GAP = 1425, 6
F = ImageFont.truetype('arialbd.ttf', 22)
rows = [a.split('|') for a in sys.argv[2:]]
im = Image.new('RGB', (W, sum(int(r[3]) + GAP for r in rows) - GAP), (28, 28, 30))
d, y = ImageDraw.Draw(im), 0
for label, file, top, high in rows:
    t, h = int(top), int(high)
    im.paste(Image.open(file).convert('RGB').crop((0, t, W, t + h)), (0, y))
    if label:
        d.rectangle((0, y, d.textlength(label, font=F) + 20, y + 34), fill=(28, 28, 30))
        d.text((10, y + 5), label, font=F, fill=(255, 255, 255))
    y += h + GAP
im.save(sys.argv[1], quality=92)
print(im.size)
