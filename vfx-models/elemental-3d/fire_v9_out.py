# fire_v9 sheets -> PNG for Roblox. plain, or turned back for the game's grading (grade_inv.npy, Brightness 1.5, LightEmission 0). python fire_v9_out.py <tag>
import numpy as np,cv2,os,sys
from scipy.ndimage import map_coordinates
H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,"ingame","fire9"); DST=r"C:\Users\matvo\AppData\Local\Roblox\Versions\version-f4c79f07a7ec40d0\content\n2r\fire9"; os.makedirs(DST,exist_ok=True)
tag=sys.argv[1]; inv=np.load(os.path.join(H,"grade_inv.npy")); N=inv.shape[0]
def save(n,c,a): cv2.imwrite(os.path.join(DST,n+".png"),np.clip(np.dstack([c[...,::-1],a])*255,0,255).round().astype('u1'))
def back(C): i=C*(N-1); return np.stack([map_coordinates(inv[...,c],[i[...,j] for j in range(3)],order=1) for c in range(3)],-1)
for k in ("side","quarter","behind","burst","smoke"):
    s=np.load(os.path.join(O,k+".npy")).astype('f4'); C,A=np.clip(s[...,:3],0,1),s[...,3]
    save(f"{k}_{tag}p",C,A); save(f"{k}_{tag}g",back(C),A)
y,x=np.mgrid[-1:1:256j,-1:1:256j]; r=np.hypot(x,y); g=np.clip(1-r,0,1)**2*np.exp(-2.2*r*r); g/=g.max()
save(f"glow_{tag}",np.ones((256,256,3)),g); print(sorted(os.listdir(DST)))
