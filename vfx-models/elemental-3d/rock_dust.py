# Soft dust for the thrown boulder, like the haze behind the rock of Reel.py: neutral, tinted in the game. 4x4, one cloud that opens and thins out. python rock_dust.py
import numpy as np, cv2, os
from scipy.ndimage import gaussian_filter
H=os.path.dirname(os.path.abspath(__file__)); O=H+r"\ingame\boulder"; rg=np.random.default_rng(4); M=256; N=192
def vol(s,seed): return gaussian_filter(np.random.default_rng(seed).normal(size=(N,)*3),s,mode="wrap")
n=sum(a*v/v.std() for a,v in ((.55,vol(17,1)),(.30,vol(8,2)),(.16,vol(4,3)),(.08,vol(2,4))))
B=[(0,.02,0,1.),(-.34,-.12,.1,.62),(.33,-.16,-.1,.66),(.08,-.36,.05,.58),(-.2,.27,.1,.6),(.27,.25,0,.56),(-.52,.12,0,.36),(.55,.08,0,.38)]
def lobes(x,y,z): return -np.log(sum(np.exp(-7*np.sqrt((x-a)**2+(y-b)**2+(z-c)**2)/k) for a,b,c,k in B))/7
g=(np.arange(N)+.5)/N*2-1; z,y,x=np.meshgrid(g,g,g,indexing="ij"); L=np.array([-.45,-.75,.35]); L/=np.linalg.norm(L); cells=[]
for f in range(16):
    u=f/15; R=.42+.26*(1-(1-u)**2.2); r=lobes(x,y,z)/R; k=np.roll(n,(int(5*u),-int(9*u),int(7*u)),(0,1,2)); d=np.clip(1.05-r+.30*k-.25*u,0,1)**1.2*(6.5*(1-u)**1.35+.05)
    sh=np.zeros_like(d)                                    # light from above left: how much dust lies between
    for i in range(1,7): sh+=np.roll(d,tuple(int(round(-c*i*7)) for c in (L[2],L[1],L[0])),(0,1,2))*7/N*2
    lit=.50+.50*np.exp(-sh*.75); a=1-np.exp(-d*2/N*2.4); T=np.cumprod(np.concatenate([np.ones((1,N,N)),1-a[:-1]]),0); A=(T*a).sum(0); C=(T*a*lit).sum(0)/np.maximum(A,1e-4)
    e=np.minimum(np.arange(N),np.arange(N)[::-1])/(N*.07); A*=np.clip(np.minimum.outer(e,e),0,1); cells.append((cv2.resize(C,(M,M)),cv2.resize(np.clip(A-.02,0,1),(M,M))))
G=lambda i:np.vstack([np.hstack([cells[r*4+c][i] for c in range(4)]) for r in range(4)]); C,A=G(0),G(1)
cv2.imwrite(O+r"\rockDust.png",(np.dstack([C,C,C,A]).clip(0,1)*255).round().astype(np.uint8))
t=np.array([.62,.72,.84]); bg=np.where(((np.arange(1024)//128)%2<1)[None,:,None],np.array([.92,.78,.60]),np.array([.15,.17,.24])); cv2.imwrite(O+r"\rockDust.jpg",((C[...,None]*t*A[...,None]+bg*(1-A[...,None]))*255).clip(0,255).astype(np.uint8)); print(A.max(),A.mean())
# the haze behind the stone: runs from bottom to top without a seam, soft at both sides; a Trail draws it
W2,H2=256,512; q=np.random.default_rng(9); mk=lambda s,k:(lambda v:v/v.std())(gaussian_filter(np.random.default_rng(k).normal(size=(H2,W2)),s,mode="wrap"))
m=.6*mk((34,20),1)+.32*mk((15,9),2)+.16*mk((6,4),3); X=(np.arange(W2)+.5)/W2*2-1; bend=.16*mk((40,400),5)[:,:1]*.5; wide=.52+.10*mk((26,400),6)[:,:1]; p=np.clip(1-np.abs((X[None]-bend)/wide)**1.7,0,1)
A=np.clip(p*(.72+.26*m),0,1)**1.15*np.clip((1-np.abs(X))*6,0,1)[None]; A=gaussian_filter(A,(1.5,1.5),mode=("wrap","nearest")); C=np.clip(.80+.10*m-.10*X[None],.5,1)
cv2.imwrite(O+r"\rockHaze.png",(np.dstack([C,C,C,A]).clip(0,1)*255).round().astype(np.uint8)); A2,C2=np.vstack([A,A]),np.vstack([C,C]); bg=np.array([.15,.17,.24]); cv2.imwrite(O+r"\rockHaze.jpg",((C2[...,None]*t*A2[...,None]+bg*(1-A2[...,None]))*255).clip(0,255).astype(np.uint8))
