# River Jet (Kurai), both pictures from our own rendered water (ww_splash.py):
# waterJet: the straight middle of the Wellspring column, straightened and laid end to end without a seam, length down the picture (for a Beam)
# waterHead: a round head of foam, 16 pictures that go round without a jump
import numpy as np, sys
from PIL import Image
B=sys.argv[1]
def pm(n):
    a=np.asarray(Image.open(B+n+'.png').convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def save(p,n):
    al=p[...,3:]; c=np.where(al>1e-3,p[...,:3]/np.maximum(al,1e-3),np.array([.6,.72,.82]))
    Image.fromarray((np.clip(np.concatenate([c,al],-1),0,1)*255+.5).astype(np.uint8)).save(B+n+'.png')
s=pm('waterSpring'); W=256; strips=[]
for cell in (5,7,8,6):
    c=s[cell//4*512:cell//4*512+512,cell%4*512:cell%4*512+512]; rows=[]
    ys=np.where((c[...,3]>.5).sum(1)>20)[0]; bot=ys.max(); 
    for y in range(bot-250,bot-72):           # above the ring of foam, below the loose tips
        m=np.where(c[y,:,3]>.4)[0]; best=max(np.split(m,np.where(np.diff(m)>3)[0]+1),key=len); rows.append((y,best[0],best[-1]))
    rows=np.array(rows,float); k=np.ones(31)/31; pad=lambda v:np.convolve(np.pad(v,15,'edge'),k,'valid')
    l,r=pad(rows[:,1]),pad(rows[:,2]); mid,half=(l+r)/2,(r-l)/2*1.22
    X=mid[:,None]+half[:,None]*(np.linspace(-1,1,W))[None]; x0=np.clip(X.astype(int),0,510); f=(X-x0)[...,None]
    yy=rows[:,0].astype(int)[:,None]; t=c[yy,x0]*(1-f)+c[yy,x0+1]*f
    # nothing loose beside the body
    v=np.abs(np.linspace(-1,1,W))[None,:,None]; t=t*np.clip((.98-v)/.05,0,1); strips.append(t[::-1])
    print(cell,'half width',half.mean().round(1))
n,ov=len(strips[0]),46; step=n-ov; L=step*len(strips); out=np.zeros((L,W,4),np.float32)
w=np.minimum(1,np.minimum(np.arange(n)+.5,n-np.arange(n)-.5)/ov)[:,None,None]; w=w*w*(3-2*w)
wt=np.zeros((L,1,1),np.float32)
for i,t in enumerate(strips):
    idx=(np.arange(n)+i*step)%L; out[idx]+=t*w; wt[idx]+=w
out/=np.maximum(wt,1e-4)
im=np.stack([np.asarray(Image.fromarray(np.concatenate([out[-8:,:,c],out[:,:,c],out[:8,:,c]])).resize((W,int(1024*(L+16)/L)),Image.BICUBIC)) for c in range(4)],-1); cut=(im.shape[0]-1024)//2
im=im[cut:cut+1024]; k=np.hanning(23)[1:-1]; k/=k.sum(); e=np.clip((np.abs(np.linspace(-1,1,W))-.68)/.08,0,1)[None,:,None] # calm outline
im=im*(1-e)+sum(np.roll(im,i-10,0)*q for i,q in enumerate(k))*e; save(im,'waterJet')
f=pm('waterFoam'); order=[5,6,7,8,9,10,9,8,7,6,5,6,7,8,7,6]; out=np.zeros((1024,1024,4),np.float32)
def cell(k,ang,dx,dy,sc):
    c=f[k//4*512:k//4*512+512,k%4*512:k%4*512+512]; a=c[...,3]; ys,xs=np.where(a>.5); cy,cx=ys.mean(),xs.mean(); z=[]
    for ch in range(4):
        i=Image.fromarray(c[...,ch]); q=np.cos(ang)/sc,np.sin(ang)/sc
        z.append(np.asarray(i.transform((256,256),Image.AFFINE,(q[0]*2,q[1]*2,cx-(q[0]*(128+dx)+q[1]*(128+dy))*2,-q[1]*2,q[0]*2,cy-(-q[1]*(128+dx)+q[0]*(128+dy))*2),Image.BICUBIC)))
    return np.clip(np.stack(z,-1),0,1)
for n_,k in enumerate(order):
    p=np.zeros((256,256,4),np.float32)
    for j,(ang,dx,dy) in enumerate(((1.57,-14,4),(2.7,10,-22),(.45,12,20),(0.05,0,0))):
        q=cell(5+(k-5+j*2)%6,ang+.05*np.sin(n_/16*2*np.pi+j),dx,dy,.86); p=q+p*(1-q[...,3:])
    y,x=n_//4*256,n_%4*256; out[y:y+256,x:x+256]=p
save(out,'waterHead')
