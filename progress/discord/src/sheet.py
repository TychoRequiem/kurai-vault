import sys,glob,os
from PIL import Image,ImageDraw
p=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]); w=int(sys.argv[4])
fs=[]
for a in sys.argv[5:]: fs+=sorted(glob.glob(os.path.join(p,a)))
ims=[]
for f in fs:
    i=Image.open(f).convert('RGB'); s=i.size; h=int(w*s[1]/s[0]); i=i.resize((w,min(h,w)) if h<=w else (int(w*s[0]/s[1]),w))
    ims.append((i,os.path.basename(f)+' %dx%d'%s))
H=max(i.height for i,_ in ims)+16
c=Image.new('RGB',(cols*w,H*((len(ims)+cols-1)//cols)))
d=ImageDraw.Draw(c)
for k,(i,n) in enumerate(ims):
    x,y=k%cols*w,k//cols*H; c.paste(i,(x,y+14)); d.text((x+2,y+1),n,fill='white')
c.save(out,quality=88)
