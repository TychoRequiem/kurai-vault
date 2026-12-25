"""6 Heel Drop: the torn sheet of air the heel drags behind it, three lengths, and its painted picture. Plain Python.
Studs, z up, y = where the heel points; the head of the sheet is at (0,R,0), the tail goes up and back over the shoulder. Writes roblox/heel_drop/tri/*.tri and air.png"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image
import water_lash as wl
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","heel_drop"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); ss=wl.ss; TAU=2*np.pi
R=3.0
def sheet(deg,wide,seed,n=44,m=14):
    """closed thin blade, bent across its width like a cupped hand; edge torn towards the tail"""
    r=np.random.default_rng(seed); s=np.linspace(0,1,n); a=np.radians(deg)*(1-s); w=wide*(.18+.82*ss(0,.75,s))*(1-.45*ss(.93,1,s)); t=.15*(.15+.85*s)*(1-.8*ss(.95,1,s))+.015
    tear=[gaussian_filter1d(r.standard_normal(n),1.6) for _ in range(2)]; tear=[q/np.abs(q).max()*(1-s)**.6*.34 for q in tear]; twist=.35*(1-s)**1.5
    V=[];UV=[];F=[]
    for i in range(n):
        for k in range(m+1):
            c,q=np.cos(TAU*k/m),np.sin(TAU*k/m); x=c*w[i]*(1+tear[0 if c>0 else 1][i]); rr=R+q*t[i]*(1-c*c)**.5+.30*w[i]*(1-c*c)+x*twist[i]+.5*(1-s[i])
            V.append((x+.5*np.sin(a[i])*(1-s[i]),rr*np.cos(a[i]),rr*np.sin(a[i]))); UV.append((s[i],.5+.5*c*.97))
    for i in range(n-1):
        for k in range(m): A,B=i*(m+1)+k,i*(m+1)+k+1; C,D=A+m+1,B+m+1; F+=[(A,B,C),(B,D,C)]
    for i in (0,n-1): o=len(V); V.append(np.mean(V[i*(m+1):i*(m+1)+m],0)); UV.append((s[i],.5)); F+=[(o,i*(m+1)+k,i*(m+1)+k+1) if i else (o,i*(m+1)+k+1,i*(m+1)+k) for k in range(m)]
    return V,F,UV
for i,(d,w) in enumerate(((48,.75),(105,1.0),(150,1.05))):
    V,F,UV=sheet(d,w,3+i); F=np.asarray(F)[:,::-1]; wl.save("arc%d"%i,V,F,UV)
# ------------ picture 1024 x 256: 0 = tail, 1024 = heel. Long strands, solid near the heel, open and torn at the tail
W,H=1024,256; g=np.random.default_rng(6); x=np.linspace(0,1,W)[None]; v=np.linspace(-1,1,H)[:,None]
def nz(su,sv): a=gaussian_filter(g.standard_normal((H,W)),(sv,su)); return a/a.std()
strand=.7*nz(150,5)+.5*nz(90,2.2)+.25*nz(40,1.2); lump=nz(60,26)
edge=1-np.abs(v)-.10*(1+nz(70,3))*(.5+1.2*(1-x)); body=ss(0,.16,edge)
cover=body*ss(-1.1,.6,strand+3.6*(x-.42)+.3*lump)*ss(0,.10,x)*(.35+.65*ss(.05,.7,x)); cover=np.clip(cover,0,1)*(1-.55*ss(.97,1,x))
light=np.clip(.80+.13*strand+.10*ss(.3,1,x)-.10*np.abs(v),0,1); shade=np.array([150,170,190])/255.; white=np.array([252,253,255])/255.; c=shade+(white-shade)*light[...,None]
im=np.dstack([c,cover]); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)[::-1]).save(os.path.join(OUT,"air.png"))
bg=np.array([.42,.36,.30]); Image.fromarray(((c*cover[...,None]+bg*(1-cover[...,None]))*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","heel_look.jpg"),quality=92)
