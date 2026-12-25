import sys,glob,os
from PIL import Image,ImageDraw
src,out,cols,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); F=sorted(glob.glob(src+"/*.png"))
if len(sys.argv)>5: F=[f for f in F if int(os.path.basename(f)[:4]) in set(eval(sys.argv[5]))]
ims=[Image.open(f).convert("RGB") for f in F]; h=int(w*ims[0].height/ims[0].width); W=Image.new("RGB",(cols*w,-(-len(F)//cols)*h))
for i,(f,m) in enumerate(zip(F,ims)):
    m=m.resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),"%.2fs"%(int(os.path.basename(f)[:4])/60),fill=(255,255,255)); W.paste(m,(i%cols*w,i//cols*h))
W.save(out,quality=92)
