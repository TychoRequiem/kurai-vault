"""look.py <frames folder> <out.jpg> <columns> "<ms:slow:first:last:count[:x0,y0,x1,y1]>|...": contact sheet to judge a test. Times are test clock minus press; the crop is in the 1310 x 737 view."""
import sys,os,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFont
src,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sorted(glob.glob(src+"/*.jpg")); T=np.array([int(os.path.basename(f)[:-4]) for f in F]); font=ImageFont.truetype("arial.ttf",18); LAG=int(os.environ.get("LAG","0"))
cells=[]
for s in sys.argv[4].split("|"):
    q=s.split(":"); ms,slow,a,b,n=int(q[0]),float(q[1]),float(q[2]),float(q[3]),int(q[4]); box=tuple(int(v) for v in q[5].split(",")) if len(q)>5 else (0,0,1310,737)
    for t in np.linspace(a,b,n):
        i=int(np.abs(T-(ms+LAG+(t+.45)*slow*1000)).argmin()); im=Image.open(F[i]).convert("RGB").crop((11,222,1321,959)).crop(box); w=1900//cols; im=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS); ImageDraw.Draw(im).text((5,3),"%.2f"%t,font=font,fill="white",stroke_width=2,stroke_fill="black"); cells.append(im)
rows=[cells[i:i+cols] for i in range(0,len(cells),cols)]; H=sum(max(c.height for c in r) for r in rows); S=Image.new("RGB",(1900,H)); y=0
for r in rows:
    for i,c in enumerate(r): S.paste(c,(i*(1900//cols),y))
    y+=max(c.height for c in r)
S.save(out,quality=88); print(len(F),"frames",S.size)
