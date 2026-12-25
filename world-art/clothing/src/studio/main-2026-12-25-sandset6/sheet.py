"""contact sheet of a clothing set: python sheet.py out.jpg "Label|picture.jpg|top" ...   (pictures of screen_capture, 1425 wide; top = first line kept)"""
import sys
from PIL import Image, ImageDraw, ImageFont
W, H, GAP = 1425, 585, 6
F = ImageFont.truetype('arialbd.ttf', 22)
rows = [a.split('|') for a in sys.argv[2:]]
im = Image.new('RGB', (W, len(rows) * (H + GAP) - GAP), (28, 28, 30))
d = ImageDraw.Draw(im)
for i, (label, file, top) in enumerate(rows):
    y, t = i * (H + GAP), int(top)
    im.paste(Image.open(file).convert('RGB').crop((0, t, W, t + H)), (0, y))
    w = d.textlength(label, font=F)
    d.rectangle((0, y, w + 20, y + 34), fill=(28, 28, 30))
    d.text((10, y + 5), label, font=F, fill=(255, 255, 255))
im.save(sys.argv[1], quality=92)
print(im.size)
