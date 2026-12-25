"""11 Mire: the strip of mud (six pieces that lie against each other, one height map), the rolling front of the surge (two shapes), the ring of mud round the feet, the mud that clings to a leg, and one painted picture. Plain Python.
Studs, z up, y = the way it shoots, 0 = the palm. Writes roblox/mire/tri/*.tri and mud<V>.png (new number when it changes: Studio keeps the old picture in memory)"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates
from PIL import Image
import water_lash as wl
VER=3
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","mire"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); ss=wl.ss; TAU=2*np.pi
XW,YL,COL=10.,38.,512; NY=2048; PX=NY/YL; NX=COL                                # x -5..5 over 512, y 0..38 over 2048; the picture has it in two columns
g=np.random.default_rng(21); sx,sy=NX/XW,NY/YL
def nz(a,b): q=gaussian_filter(g.standard_normal((NY,NX)),(b*sy,a*sx)); return q/q.std()      # a, b = size in studs across and along
y=(np.arange(NY)+.5)[:,None]/sy; x=(np.arange(NX)+.5)[None]/sx-XW/2
def n1(s): q=gaussian_filter1d(g.standard_normal(NY),s*sy); return (q/q.std())[:,None]
half=.9+2.75*ss(0,5.5,y)+.32*n1(1.1); L=half+.30*n1(.55); R=half+.30*n1(.55)
sd=np.minimum(np.where(x<0,L+x,R-x),(37.+.35*nz(.8,9)-y-.17*x*x)); sd=np.minimum(sd,y-.25+.1*x*0); sd=sd+.24*nz(.35,.5)+.10*nz(.12,.16)
# loose splats beside it
sp=np.full((NY,NX),-9.)
for _ in range(85):
    yy=g.uniform(2,37.2); s=g.choice([-1,1]); i=min(NY-1,int(yy*sy)); e=(L if s<0 else R)[i,0]; xx=s*(e+abs(g.normal(.28,.42))+.1); r=g.uniform(.06,.24); st=g.uniform(1,1.9)
    sp=np.maximum(sp,r-np.hypot(x-xx,(y-yy)/st))
wx,wy=.55*nz(.9,1.6)+.2*nz(.35,.5),.9*nz(1.2,1.5); JJ,II=np.meshgrid(np.arange(NX),np.arange(NY))
def warp(q): return map_coordinates(q,[II+wy*sy,JJ+wx*sx],order=1,mode="reflect")
fold=warp(nz(.42,1.9)); fold=1-np.abs(fold)*1.25; flow=1.5*np.clip(fold,-1,1)+.45*warp(nz(.2,.8)); lump=nz(.55,.75); low=nz(.9,1.8); fine=nz(.05,.07)
pool=ss(.75,1.25,-low)*ss(.5,1.1,sd)
h=.30*ss(0,.42,sd)**.6+.17*np.exp(-((sd-.52)/.34)**2)*(1+.5*lump)*(sd>0)+(.055*flow+.13*np.clip(lump,-.4,2.4)+.012*fine)*ss(.15,.9,sd); h=h*(1-pool)+.20*pool
h=np.clip(h,0,None)+.10*ss(0,.12,sp)*(sd<=0); h=gaussian_filter(h,2.0)
gy,gx=np.gradient(h,1/sy,1/sx); N=np.dstack([-gx,-gy,np.ones_like(h)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
body=np.maximum(ss(-.01,.05,sd),ss(-.01,.04,sp))
# the wet film on the stones round it: dark, thins out unevenly
wet=np.maximum(ss(-1.05,-.02,sd+.22*lump*.6),.9*ss(-.35,0,sp))*.62*(1-.25*ss(-.6,.8,fine))
sun=np.array([.42,.35,.84]); sun/=np.linalg.norm(sun); dif=np.clip(N@sun,0,1); half_=sun+np.array([0,-.5,.86]); half_/=np.linalg.norm(half_)
rough=N+np.dstack([.025*fine,.025*nz(.05,.07),0*fine]); rough/=np.linalg.norm(rough,axis=2,keepdims=True); spec=np.clip(rough@half_,0,1)
C=[np.array(q)/255. for q in ((25,20,16),(54,43,33),(86,71,55),(124,106,84))]; tone=np.clip(.34+.95*(dif-.72)+.9*(h-.30)+.055*nz(.25,.5),0,1)[...,None]
c=np.where(tone<.4,C[0]+(C[1]-C[0])*ss(0,.4,tone),np.where(tone<.72,C[1]+(C[2]-C[1])*ss(.4,.72,tone),C[2]+(C[3]-C[2])*ss(.72,1,tone)))
sky=np.array([198,212,226])/255.; glint=(.8*ss(.988,.9992,spec)+.0)*ss(.02,.2,sd)*ss(-.9,.9,nz(.3,.5))
c=c*(1-pool[...,None]*.35)+sky*pool[...,None]*(.10+.10*ss(-1,1,nz(.5,.25))[...,None]); c=c+(sky*1.02-c)*np.clip(glint,0,.85)[...,None]
a=np.maximum(body,wet)*ss(5.,4.45,np.abs(x))*ss(38.,37.4,y); film=np.array([24,17,12])/255.; k=body[...,None]; c=c*k+film*(1-k)
im=np.dstack([c,a]); im=np.concatenate([im[:NY//2],im[NY//2:]],1); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)[::-1]).save(os.path.join(OUT,"mud%d.png"%VER))
bg=np.array([.55,.47,.38]); look=np.dstack([c*a[...,None]+bg*(1-a[...,None])]); Image.fromarray((np.clip(np.rot90(look),0,1)*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","mire_look.jpg"),quality=92)
def uv(px,py):                                                                 # studs -> picture
    c=(py>=YL/2-1e-6)*1; return ((px+XW/2)/XW*.5+.5*c,np.clip((py-c*YL/2)/(YL/2),.002,.998))
def write(name,V,Nn,UV,F):
    F=np.asarray(F).ravel(); np.savetxt(os.path.join(wl.TRI,name+".tri"),np.hstack([np.asarray(V)[F],np.asarray(Nn)[F],np.asarray(UV)[F]]),"%.5f"); print(name,len(F)//3,"tris")
gs=2.2; hs=gaussian_filter(h,gs*3); gsy,gsx=np.gradient(hs,1/sy,1/sx)
def at(A,px,py): return map_coordinates(A,[np.clip(py*sy-.5,0,NY-1),np.clip((px+XW/2)*sx-.5,0,NX-1)],order=1,mode="nearest")
seg=YL/6; cx=np.linspace(-5,5,33); n=20
for s in range(6):
    cy=seg*s+np.linspace(0,seg,n); X,Y=np.meshgrid(cx,cy); px,py=X.ravel(),Y.ravel(); py_=np.minimum(py,YL-1e-3)
    z=at(hs,px,py_)+.035; nn=np.stack([-at(gsx,px,py_),-at(gsy,px,py_),np.ones_like(px)],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    al=gaussian_filter(a,6); co=1 if s>=3 else 0; U=np.stack([(px+5)/10*.496+.002+.5*co,np.clip((py-co*YL/2)/(YL/2),.002,.998)],1); F=[]; A=at(al,px,py_)
    for i in range(n-1):
        for j in range(32):
            q=(i*33+j,i*33+j+1,(i+1)*33+j,(i+1)*33+j+1)
            if max(A[list(q)])>.03: F+=[(q[0],q[1],q[2]),(q[1],q[3],q[2])]
    V=np.stack([px,py,z],1); write("strip%d"%s,V,nn,U,F)
# ------------- the front of the surge: a rolling lip of mud with torn fingers, thrown forward over itself
def wave(seed,wide=7.6,m=34):
    r=np.random.default_rng(seed); q=np.linspace(-1,1,m); f=gaussian_filter1d(r.standard_normal(m),1.9); f/=np.abs(f).max(); f2=gaussian_filter1d(r.standard_normal(m),2.6); f2/=np.abs(f2).max()
    H=1.9*(1-np.abs(q)**2.8)**.65*(1+.17*f+.20*f2)+.06; push=.9*(1-q*q)+.8*f; K=16;  V=[];UV=[];F=[]
    P=np.array([(-5.6,.05),(-4.4,.22),(-3.2,.42),(-2.1,.66),(-1.2,.88),(-.45,1.02),(.2,1.04),(.75,.94),(1.08,.76),(1.02,.60),(.72,.54),(.46,.44),(.42,.30),(.56,.16),(.70,.06),(.70,-.05)])
    lum=gaussian_filter(r.standard_normal((m,K)),(2.2,1.1)); lum/=np.abs(lum).max(); lum=np.sign(lum)*np.abs(lum)**.8
    for i in range(m):
        b=H[i]/2.0
        for j,(a_,z_) in enumerate(P):
            curl=ss(4,9,j); fl=.5+.5*abs(q[i])
            V.append((q[i]*wide/2*(1+.04*lum[i,j]),a_*(.55+.45*b)+push[i]*(.25+.75*curl)*.8,max(-.1,z_*H[i]+.26*lum[i,j]*b*(j>0)))); UV.append((.12+.26*(q[i]*.5+.5),.35+.30*j/(K-1)))
    for i in range(m-1):
        for j in range(K-1): A,B=i*K+j,i*K+j+1; C_,D=A+K,B+K; F+=[(A,C_,B),(B,C_,D)]
    return V,F,UV
for k in range(2):
    V,F,UV=wave(5+k*3); V=np.asarray(V); A,B,C_=[V[[t[i] for t in F]] for i in range(3)]; up=np.cross(B-A,C_-A)[:,2].sum(); wl.save("wave%d"%k,V,F if up>0 else [t[::-1] for t in F],UV)
# ------------- ring of mud round the feet of who stands in it
def ring(seed,m=30,K=8):
    r=np.random.default_rng(seed); f=gaussian_filter1d(r.standard_normal(m),1.2,mode="wrap"); f/=np.abs(f).max(); V=[];UV=[];F=[]
    P=[(.62,.05),(.70,.52),(.86,.70),(1.06,.62),(1.30,.36),(1.62,.16),(2.0,.05),(2.3,-.02)]
    for i in range(m):
        a_=TAU*i/m
        for j,(q,z_) in enumerate(P): rr=q*(1+.16*f[i]*(j>1)); V.append((rr*np.cos(a_)*1.25,rr*np.sin(a_),z_*(1+.55*f[(i*3)%m]))); UV.append((.25+.05*rr*np.cos(a_),.55+.03*rr*np.sin(a_)))
    for i in range(m):
        for j in range(K-1): A,B=i*K+j,i*K+j+1; C_,D=((i+1)%m)*K+j,((i+1)%m)*K+j+1; F+=[(A,B,C_),(B,D,C_)]
    return V,F,UV
wl.save("ring",*ring(3))
def boot(seed,m=20,K=7):                                                       # round an R6 leg, 1 x 1 studs; 0 = the sole
    r=np.random.default_rng(seed); V=[];UV=[];F=[]; f=gaussian_filter1d(r.standard_normal(m),1.0,mode="wrap"); f/=np.abs(f).max(); lum=gaussian_filter(r.standard_normal((m,K)),(.9,.8),mode="wrap"); lum/=np.abs(lum).max()
    for i in range(m):
        a_=TAU*i/m; c_,s_=np.cos(a_),np.sin(a_); sq=1/(abs(c_)**5+abs(s_)**5)**.2
        for j in range(K):
            t=j/(K-1); rr=.5*sq*(1+.0)+(.13+.07*lum[i,j])*np.sin(np.pi*min(1,.25+.75*(1-t)**.7))**.8*(1-t**6)+.01; V.append((rr*c_,rr*s_,t*(1.02+.42*f[i])-.04)); UV.append((.16+.18*i/m,.42+.1*t))
    for i in range(m):
        for j in range(K-1): A,B=i*K+j,i*K+j+1; C_,D=((i+1)%m)*K+j,((i+1)%m)*K+j+1; F+=[(A,C_,B),(B,C_,D)]
    return V,F,UV
wl.save("boot",*boot(8))