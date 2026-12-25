"""python tiles.py VIDEO OUT:FOV [OUT:FOV...]  rebuild sharp 1920x1080 pictures from 2x2 in-game tile shots (known angles, tile fov 36)"""
import sys,os,cv2,numpy as np
W=os.path.dirname(os.path.abspath(__file__));c=cv2.VideoCapture(sys.argv[1]);F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f)
sm=[cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(96,54)).astype(np.float32) for f in F];d=[np.abs(sm[i+1]-sm[i]).mean() for i in range(len(F)-1)]
cuts=[0]+[i+1 for i,x in enumerate(d) if x>6]+[len(F)];seg=[(a,b) for a,b in zip(cuts,cuts[1:]) if b-a>=4];jobs=[a.rsplit(':',1) for a in sys.argv[2:]];print(len(F),'frames',c.get(5),'fps segments',seg)
seg=seg[-4*len(jobs):] if len(seg)>=4*len(jobs) else sys.exit('missing tiles')
def look(v):
    z=-np.array(v,float);z/=np.linalg.norm(z);x=np.cross((0,1,0),z);x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z],1)   # columns right, up, back
for j,(out,fov) in enumerate(jobs):
    f=540/np.tan(np.radians(float(fov)/2));acc=np.zeros((1080,1920,3),np.float32);ws=np.zeros((1080,1920,1),np.float32);ref=None
    for k,t in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
        a,b=seg[j*4+k];im=F[b-2].astype(np.float32);h,w=im.shape[:2];ft=h/2/np.tan(np.radians(18));Rt=look((t[0]*480/f,t[1]*270/f,-1))
        Kt=np.array([[ft,0,w/2],[0,-ft,h/2],[0,0,-1.]]);Kd=np.array([[f,0,960],[0,-f,540],[0,0,-1.]]);Kt[:,2]*=-1;Kt[2,2]=-1;Kt=np.array([[ft,0,-w/2],[0,-ft,-h/2],[0,0,-1.]]);Kd=np.array([[f,0,-960],[0,-f,-540],[0,0,-1.]])
        H=Kd@Rt@np.linalg.inv(Kt);p=cv2.warpPerspective(im,H,(1920,1080),flags=cv2.INTER_AREA);m=np.zeros((h,w),np.float32);m[6:-6,6:-6]=1;m=cv2.distanceTransform((m*255).astype(np.uint8),cv2.DIST_L2,3)[:h,:w];m=np.clip(m/60,0,1);m=cv2.warpPerspective(m,H,(1920,1080))[...,None]**2+0
        acc+=p*m;ws+=m
    r=acc/np.maximum(ws,1e-6);print(out,'uncovered',int((ws[...,0]<1e-4).sum()));cv2.imwrite(f'{W}/raw/{out}.png',np.clip(r,0,255).astype(np.uint8))
