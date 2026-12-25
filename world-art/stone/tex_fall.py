import numpy as np, cv2, os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); n=512; r=np.random.default_rng(5)
def wrap(sig): 
    a=r.random((n,n)).astype(np.float32); a=np.tile(a,(3,3)); a=cv2.GaussianBlur(a,(0,0),sigmaX=sig[0],sigmaY=sig[1]); a=a[n:2*n,n:2*n]; return (a-a.min())/(a.max()-a.min())
s=.5*wrap((2.2,60))+.3*wrap((6,110))+.2*wrap((1.2,24)); s=(s-s.min())/(s.max()-s.min()); s=np.clip((s-.30)/.45,0,1)
x=np.linspace(-1,1,n)[None,:]; e=np.clip((1-np.abs(x))/.35,0,1); e=e*e*(3-2*e); e=np.clip(e*1.25-(1-wrap((5,40)))*.45*(1-e),0,1)
a=np.clip((.42+.58*s)*e,0,1); c=np.clip(.72+.28*s,0,1)
Image.fromarray((np.dstack([c*.96,c,c,a])*255).astype(np.uint8),'RGBA').save(D+'/tex/fall.png')
bg=np.full((n,n,3),(.45,.33,.27)); Image.fromarray(((bg*(1-a[...,None])+c[...,None]*a[...,None])*255).astype(np.uint8)).save(D+'/chk/_fall.jpg')
