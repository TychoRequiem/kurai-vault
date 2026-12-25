from PIL import Image,ImageDraw
import sys,os
R=os.path.dirname(os.path.abspath(__file__));out=sys.argv[1];suf=sys.argv[2];ns=sys.argv[3:];c=6;w=330
im=Image.new('RGB',(c*w,-(-len(ns)//c)*w));d=ImageDraw.Draw(im)
for i,n in enumerate(ns):im.paste(Image.open(f'{R}/prev/{n}_{suf}.png').convert('RGB').resize((w,w)),(i%c*w,i//c*w));d.text((i%c*w+6,i//c*w+6),n,fill=(200,0,0))
im.save(out)
