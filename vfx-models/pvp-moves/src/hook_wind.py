"""9 Hook Wind: the sickle of air (two shapes that take turns, so it lives), the coil of air round the arm, the cut at the hit, and one painted picture (a new file name when it changes: Studio keeps the old one in memory) in the white and clear green of the game's own wind. Plain Python.
Studs, z up, y = the way it flies; the sickle stands upright here, the code lays it into the bend. Writes roblox/hook_wind/tri/*.tri and wind2.png, wake2.png"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image
import water_lash as wl
OUT=os.path.join(os.path.dirname(wl.HERE),"roblox","hook_wind"); wl.TRI=os.path.join(OUT,"tri"); os.makedirs(wl.TRI,exist_ok=True); ss=wl.ss; TAU=2*np.pi
def noise1(r,n,s): a=gaussian_filter1d(r.standard_normal(n),s); return a/np.abs(a).max()
def sickle(R,span,back,thick,seed,n=56,m=11,cup=.55,fray=.55,sag=0.,flare=0.):
    """leading edge = a bow in the yz plane, bulging to +y; behind it a thin sheet that tears into wisps"""
    r=np.random.default_rng(seed); th=np.radians(np.linspace(-span,span,n)); q=np.linspace(-1,1,n); f=noise1(r,n,1.7); g=noise1(r,n,4); bend=noise1(r,n,5)
    long=back*(1-.55*np.abs(q)**2.2)*(1+fray*f+.25*g); long=np.clip(long,.35,None); tip=1-np.abs(q)**5
    V=[];UV=[];F=[]
    for side in (1,-1):
        for i in range(n):
            e=np.array([-sag*(1-np.cos(th[i]))/(1-np.cos(th[0])),R*np.cos(th[i])-R-.9*q[i]**4,R*np.sin(th[i])]); away=np.array([flare,-1,.42*np.sin(th[i])]); away/=np.linalg.norm(away)      # wisps leave straight back, the outer ones spread a little
            for j in range(m):
                u=j/(m-1); t=thick*tip[i]*(np.sin(np.pi*min(1,u*3.2+.02)/2) if u<.31 else 1)*(1-u)**.8
                p=e+away*long[i]*u+np.array([side*t+cup*u*u*(1+.6*bend[i])+.22*np.sin(u*5+i*.35)*u,0,0]); V.append(p); UV.append((.012+.85*u,.5+.5*q[i]*.985))
    N=n*m
    for i in range(n-1):
        for j in range(m-1):
            a,b,c,d=i*m+j,i*m+j+1,(i+1)*m+j,(i+1)*m+j+1; F+=[(a,b,c),(b,d,c),(N+a,N+c,N+b),(N+b,N+c,N+d)]
        a,c=i*m,(i+1)*m; F+=[(a,c,N+a),(N+a,c,N+c)]                                        # the front edge is closed
    F=np.asarray(F); v=np.asarray(V); A,B,C=v[F[:,0]],v[F[:,1]],v[F[:,2]]
    return V,(F if (A*np.cross(B,C)).sum()>0 else F[:,::-1]),UV
def flatcoil(turns,r0,r1,z0,z1,w,seed,n=72):
    s=np.linspace(0,1,n); a=TAU*turns*s; rad=r0+(r1-r0)*s; P=np.stack([rad*np.cos(a),rad*np.sin(a),z0+(z1-z0)*s],1); b=w*np.sin(np.pi*np.clip(s,.02,.98))**.7
    V,F,UV=wl.tube(P,b*.22,b,np.zeros(n),seed,m=10,flute=.05,up=np.array([0.,0,1.]),tw=3); UV=[(.05+.9*abs(2*(v%1)-1),u/3) for u,v in UV]; return V,wl.fix(V,F),UV
if __name__=="__main__":
    for k in range(2): wl.save("bow%d"%k,*sickle(3.1,74,4.6,.2,11+k,cup=.7,sag=1.5,flare=.38))
    wl.save("slash",*sickle(5.2,40,1.5,.13,31,n=40,m=8,cup=.1,fray=.3))
    V,F,UV=flatcoil(2.3,.8,1.45,.9,-1.5,.36,4); V2,F2,UV2=flatcoil(1.6,1.25,1.0,-1.2,.7,.22,9); o=len(V); wl.save("wound",list(V)+list(V2),np.vstack([F,np.asarray(F2)+o]),list(UV)+list(UV2))
    # ---------------- picture 512 x 512: x = 0 front edge .. 1 end of the wisps, y = along the bow
    N=512; g=np.random.default_rng(9); x=np.linspace(0,1,N)[None]; y=np.linspace(-1,1,N)[:,None]
    def nz(su,sv): a=gaussian_filter(g.standard_normal((N,N)),(sv,su)); return a/a.std()
    long=.65*nz(80,5)+.55*nz(55,2.4)+.25*nz(26,1.2); wide=nz(50,22)
    cover=ss(-.9,.75,long+.35*wide+2.7*(.52-x)); cover*=1-ss(.62,1.,x+.10*nz(20,6)); cover*=1-.35*ss(.12,.5,x); cover=np.maximum(cover,ss(.10,.045,x)*.98); cover*=ss(1,.93,np.abs(y))*ss(.84,.70,x)
    edge=ss(.17,.04,x+.03*long); lit=np.clip(.52+.24*long+.10*wide-.42*x,0,1)
    deep,sea,pale,white=[np.array(q)/255. for q in ((58,150,132),(118,206,182),(196,244,228),(250,255,253))]; t=np.clip(np.maximum(lit,edge),0,1)[...,None]
    c=np.where(t<.33,deep+(sea-deep)*ss(0,.33,t),np.where(t<.62,sea+(pale-sea)*ss(.33,.62,t),pale+(white-pale)*ss(.62,.92,t)))
    im=np.dstack([c,np.clip(cover,0,1)]); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)[::-1]).save(os.path.join(OUT,"wind2.png"))
    # the wake on the curve, 1024 x 256: 0 = tail, 1 = right behind the sickle
    W,H=1024,256; u=np.linspace(0,1,W)[None]; v=np.linspace(-1,1,H)[:,None]
    def n2(su,sv): a=gaussian_filter(g.standard_normal((H,W)),(sv,su)); return a/a.std()
    st=.75*n2(170,4)+.5*n2(110,1.8)+.2*n2(50,1.); al=ss(.05,1.25,st+1.1*(u-.5)-.5*np.abs(v)**3)*ss(0,.45,u)*ss(1,.9,u)*ss(1,.8,np.abs(v)); tt=np.clip(.45+.28*st,0,1)[...,None]
    cc=np.where(tt<.33,deep+(sea-deep)*ss(0,.33,tt),np.where(tt<.62,sea+(pale-sea)*ss(.33,.62,tt),pale+(white-pale)*ss(.62,.92,tt)))
    Image.fromarray((np.dstack([cc,al*.92])*255).astype(np.uint8)).transpose(Image.Transpose.ROTATE_90).save(os.path.join(OUT,"wake2.png")); Image.fromarray(((cc*al[...,None]+np.array((.42,.36,.30))*(1-al[...,None]))*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","wake_look.jpg"),quality=92)
    for n,bg in (("brown",(.42,.36,.30)),): Image.fromarray(((c*cover[...,None]+np.array(bg)*(1-cover[...,None]))*255).astype(np.uint8)).save(os.path.join(wl.HERE,"out","wind_look.jpg"),quality=92)
