import sys
from PIL import Image
out,cols,wd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
ims=[Image.open(f).convert("RGB") for f in fs]; h=int(wd*ims[0].height/ims[0].width)
o=Image.new("RGB",(cols*wd,-(-len(ims)//cols)*h))
for i,m in enumerate(ims): o.paste(m.resize((wd,h),Image.LANCZOS),((i%cols)*wd,(i//cols)*h))
o.save(out,quality=93)
