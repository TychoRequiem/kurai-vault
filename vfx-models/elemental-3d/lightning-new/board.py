# progress/jutsu/lightning-new-looks.jpg : v2 for scale, then A, B, C. v2 cells are scaled so the caster is as wide as in ours.
import cv2,numpy as np,os
from post import grade,lab,LAB,R
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","progress","jutsu"); W=384; rows=[]
def bar(t,s=""):
    b=np.full((34,1920,3),24,np.uint8); cv2.putText(b,t,(10,24),cv2.FONT_HERSHEY_DUPLEX,.72,(255,255,255),1,cv2.LINE_AA); x=cv2.getTextSize(t,cv2.FONT_HERSHEY_DUPLEX,.72,1)[0][0]+26; cv2.putText(b,s,(x,23),cv2.FONT_HERSHEY_SIMPLEX,.5,(200,200,200),1,cv2.LINE_AA); return b
v=cv2.imread(os.path.join(P,"lightning-v2-studio.jpg")); cw,h=320,240
cells=[(0,0),(2,0),(3,0),(4,1),(4,2)]; rows+=[bar("NOW (v2)","from the game, same caster size"),np.hstack([cv2.resize(v[r*h+2:(r+1)*h-2,c*cw:(c+1)*cw],(W,288)) for c,r in cells])]
for t,n,s in (("A","A  TORN SKY","storm coil, braided 3D trunk, roots leap over the ground, climb back, go out strand by strand"),("B","B  INK THUNDER","one brush stroke slammed down from the sky, white-hot crack, the black after-image flakes off"),("C","C  SPEAR RING","six needles strike in a ring, their arcs meet, one massive bolt answers, ground slabs lift")):
    c=[lab(cv2.resize(cv2.imread(f"{R}/{t}_{k}.jpg"),(W,216),interpolation=cv2.INTER_AREA),LAB[k]) for k in LAB]; rows+=[bar(n,s),np.hstack(c[:5]),np.hstack(c[5:])]
cv2.imwrite(os.path.join(P,"lightning-new-looks.jpg"),np.vstack(rows),[1,92])
