import sys
from PIL import Image
for p in sys.argv[1:]:
    im = Image.open(p); b = Image.new("RGB", im.size, (40, 46, 58)); b.paste(im, (0, 0), im); b.save(p[:-4] + "_dusk.png")
    b = Image.new("RGB", im.size, (150, 185, 215)); b.paste(im, (0, 0), im); b.save(p[:-4] + "_day.png")
