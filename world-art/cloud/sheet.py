import glob,os,sys
from PIL import Image
names=sys.argv[2].split(',')
ims=[(n,sorted(glob.glob(f'chk/_{n}_*.jpg'))[:int(sys.argv[3]) if len(sys.argv)>3 else 2]) for n in names]
fs=[f for n,l in ims for f in l]
c=6;w=340;h=235
o=Image.new('RGB',(c*w,-(-len(fs)//c)*h))
for i,f in enumerate(fs):
    try:o.paste(Image.open(f).resize((w,h)),((i%c)*w,(i//c)*h))
    except Exception as e:print(f,e)
o.save(sys.argv[1],quality=88);print([os.path.basename(f) for f in fs])
