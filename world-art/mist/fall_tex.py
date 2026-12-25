"""Waterfall textures for the Mist: broken streaks, soft ragged edges, tiles top to bottom. python fall_tex.py -> tex/fall2_a.png (sheet) tex/fall2_b.png (strands)"""
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/tex/'; W,H=512,1024; rng=np.random.default_rng(5)
X=np.arange(W)[None,:]; Y=np.arange(H)[:,None]
def per(n,amp,k=5):   # periodic noise over the height
    y=np.arange(H)/H*2*np.pi; s=np.zeros(H)
    for i in range(1,n+1): s+=np.sin(y*i+rng.uniform(0,6.28))*rng.uniform(.3,1)/i**.6
    return s/np.abs(s).max()*amp
def streaks(n,wr,lr,mid=.5,sp=.23,lo=.2,hi=1.):
    a=np.zeros((H,W),np.float32)
    for _ in range(n):
        x=rng.normal(mid,sp)*W; 
        if not 20<x<W-20: continue
        w=rng.uniform(*wr); L=rng.uniform(*lr); y0=rng.uniform(0,H); v=rng.uniform(lo,hi); dr=rng.uniform(-6,6)
        dy=((Y-y0+H/2)%H)-H/2; t=dy/L; e=np.where(np.abs(t)<1,(1-t*t)**2,0); xs=x+dr*t[:,0]+2*np.sin(np.arange(H)/H*2*np.pi*rng.integers(1,4)+rng.uniform(0,6))
        x0=int(max(0,x-w*4-9)); x1=int(min(W,x+w*4+9)); a[:,x0:x1]+=(v*e*np.exp(-((X[:,x0:x1]-xs[:,None])/w)**2)).astype(np.float32)
    return a
def env(l,r,soft,wob):
    L=l*W+per(9,wob); R=r*W+per(9,wob); f=lambda q:np.clip(q,0,1)**2*(3-2*np.clip(q,0,1)); return f((X-L[:,None])/soft)*f((R[:,None]-X)/soft)
def save(name,a,s,lo,hi):
    a=np.clip(a,0,1); s=np.clip(s,0,1)[...,None]; c=np.array(lo)*(1-s)+np.array(hi)*s; Image.fromarray((np.dstack([c,a])*255).clip(0,255).astype(np.uint8),'RGBA').save(D+name); print(name,round(float(a.mean()),3))
fine=streaks(900,(1.2,3.5),(50,330)); big=streaks(130,(5,15),(130,480),lo=.15,hi=.6); gaps=streaks(120,(3,11),(60,300),lo=.3,hi=1.)
e=env(.13,.87,74,20); lum=.24*fine+.42*big; save('fall2_a.png',(.30+.24*big+.28*fine-.42*np.clip(gaps,0,1))*e,lum,(.58,.70,.74),(.95,.985,.99))
fine=streaks(330,(1.3,4),(60,280),sp=.26,lo=.4); big=streaks(38,(6,14),(90,320),sp=.24,lo=.3,hi=.8); e=env(.10,.90,90,26)
save('fall2_b.png',(.62*fine+.50*big)*e,.5+.5*fine,(.80,.88,.90),(1,1,1))
