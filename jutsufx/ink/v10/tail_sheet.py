# Raw simulated tail (.npy from tools/vfx/warp-fire/tail_v10.py) -> 4x4 sheet for Studio + look.jpg next to the reference. python tail_sheet.py in.npy name tag
import sys,os,numpy as np,cv2,subprocess
R=r"C:\Users\matvo\Documents\Claude Game"; sys.path.insert(0,R+r"\vfx-models\elemental-3d")
import fire_v10 as f
src,name,tag=sys.argv[1:4]; f.TAG=tag
X=np.load(src); F=[]
for a in X:
    s=f.finish(f.bloom(a,102)); y=1.6-(np.arange(256)+.5)/256*8.8; k=np.clip((.55-y)/1.7,0,1); s[...,3]*=(k*k*(3-2*k))[:,None]; F.append(s)              # the ball is 102 pixels wide in this picture (3.5 of 8.8 u)
G=f.grid(F); f.save(name,G); f.show(name,G)
# together with the head, flight to the right: head cell 7.4 u with its middle at -.55, tail cell 8.8 u from +1.6 to -7.2
H=np.load(f.OUT+r"\head.npy").astype('f4'); P=40; bg=np.array((.17,.20,.26),'f4')
def one(i):
    im=np.ones((8*P,12*P,3),'f4')*bg
    def lay(s,w,nose):
        n=int(w*P); s=cv2.resize(np.rot90(s,-1),(n,n)); x=int((8.8+nose)*P)-n; y=4*P-n//2
        x0,y0=max(x,0),max(y,0); t=s[y0-y:y0-y+min(n,8*P),x0-x:]; h,w2=t.shape[:2]; im[y0:y0+h,x0:x0+w2]=im[y0:y0+h,x0:x0+w2]*(1-t[...,3:])+t[...,:3]*t[...,3:]
    r,c=divmod(i,4); lay(H[r*256:r*256+256,c*256:c*256+256],7.4,3.15); lay(F[i],8.8,1.6)  # tail over the back of the ball: its rim must not show
    return im
out=np.vstack([np.hstack([one(r*3+c*1) for c in range(3)]) for r in (0,2,4)])
cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+rf"\look_{tag}.jpg",(np.clip(out,0,1)*255)[...,::-1].astype('u1'))
