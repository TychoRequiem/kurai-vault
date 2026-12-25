import sys
from PIL import Image
a=sys.argv; im=Image.open(a[1]).convert('RGB'); w=int(a[3]) if len(a)>3 else 2200
if im.width>w: im=im.resize((w,im.height*w//im.width),Image.LANCZOS)
im.save(a[2],quality=90); print(im.size)
