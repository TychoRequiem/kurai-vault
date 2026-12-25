import sys; sys.path.insert(0,r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d")
import fire_v10 as f, numpy as np, cv2
OUT=sys.argv[1]
old=np.load(f.OUT+r"\burst2.npy").astype('f4')
R=lambda u,**k: f.finish(f.bloom(f.render(256,256,(0,-.16,-1),(0,1,0),(0,1.15,0),13.2,u,2,**{'haze':.12,**k}),110))
bg=np.array((.17,.20,.26)); C=[]
print("unburnt same:",np.abs(R(.02+.91*25/29)-old[512:768,768:]).max())
for j in range(16):
    u,b,c,z=f.BURN(j); s=R(u,burn=b,cool=c,haze=z); im=s[...,:3]*s[...,3:]+bg*(1-s[...,3:]); im=(np.clip(im,0,1)*255)[...,::-1].astype('u1').copy(); cv2.putText(im,"%d u%.2f b%.2f"%(j,u,b),(6,20),0,.5,(255,255,255),1,cv2.LINE_AA); C.append(im)
cv2.imwrite(OUT,np.vstack([np.hstack(C[:8]),np.hstack(C[8:])]))
