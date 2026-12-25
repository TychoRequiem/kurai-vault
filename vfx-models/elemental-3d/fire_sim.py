# FIRE WALL flames: a real 2D buoyant fluid simulation per depth layer (mirror-FFT projection), saved as greyscale heat and smoke maps + ember tracks.
# usage: fire_sim.py [layer|preview]
import sys,os,math
import numpy as np, cv2
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy import fft as F
W=os.path.dirname(os.path.abspath(__file__)); OUT=W+r"\work\fsim"; os.makedirs(OUT,exist_ok=True)
FPS=30; NF=105; T_I=.42; T_E=2.12; NX,NZ=640,384; C=32.; SUB=2; dt=1/FPS/SUB            # ignite, flames cut; 20 x 12 studs
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def sim(L):
    R=np.random.default_rng(100+L); X,Z=np.meshgrid(np.arange(NX,dtype=np.float32),np.arange(NZ,dtype=np.float32),indexing='ij'); x=(X[:,0]/C-10); T=np.zeros((NX,NZ),np.float32); S=T.copy(); u=T.copy(); w=T.copy()
    kx=F.fftfreq(NX)[:,None]*2*np.pi; kz=F.rfftfreq(2*NZ)[None,:]*2*np.pi; k2=kx*kx+kz*kz; k2[0,0]=1; n=NF*SUB
    fine=gaussian_filter(R.normal(size=(n+80,NX)),(3.0,7)); wide=gaussian_filter(R.normal(size=(n+80,NX)),(9,30)); fine/=fine.std(); wide/=wide.std(); cool=gaussian_filter(R.normal(size=(NX,NZ)),26,mode='wrap'); cool/=cool.std()
    edge=ss(7.3,6.5,np.abs(x+.25*np.sin(x*3+L))); em=[]; E=np.zeros((0,6)); wob=gaussian_filter(R.normal(size=(2,NX,NZ)),(0,17,17),mode='wrap'); wob/=wob.std()
    def adv(q,bx,bz,o=1): return map_coordinates(q,(bx,bz),order=o,mode='nearest',prefilter=False).astype(np.float32)
    for s in range(n):
        t=s*dt; on=ss(T_I,T_I+.05,t)*(1-ss(T_E,T_E+.20,t)); fr=ss(0,.7,(t-T_I)*32-np.abs(x)+.3); burst=np.exp(-np.maximum(0,t-T_I-np.abs(x)/32)*7)
        a=np.clip(.86+.26*wide[s]+.16*fine[s],0,1.15)*edge*fr*on; d=ss(26,4,Z+7*fine[s][:,None])*1.; T=np.maximum(T,np.clip(a[:,None]*1.10*d*(1-.16*(fine[(s*3+17)%n][:,None]>.7)),0,1.12).astype(np.float32)); lift=(6+7*np.clip(wide[s]+.4*fine[s],-.6,2)+21*burst)*edge*fr*on; w+=d*(lift[:,None]-w)*.55*(a[:,None]>.1)
        S=np.maximum(S,(d*.55*edge[:,None]*ss(T_E-.1,T_E+.1,t)*(1-ss(T_E+.35,T_E+.7,t))*np.clip(.6+.4*wide[s],0,1)[:,None]).astype(np.float32))
        w+=dt*(40*T+9*S); wx,wz=np.gradient(w); ux,uz=np.gradient(u); om=wx-uz; g0,g1=np.gradient(np.abs(om)); m=np.hypot(g0,g1)+1e-3; ep=.20; u+=ep*(g1/m)*(-om)*dt*60*-1*.35; w+=ep*(g0/m)*(om)*dt*60*-1*.35
        sh=int(t*170)%NZ; u+=dt*62*np.roll(wob[0],sh,1)*(T+.35*S); w+=dt*30*np.roll(wob[1],sh,1)*(T+.35*S); u*=.955; w*=.965; u-=u.mean(0)*.2
        ue=np.concatenate([u,u[:,::-1]],1); we=np.concatenate([w,-w[:,::-1]],1); uh=F.rfft2(ue,workers=2); wh=F.rfft2(we,workers=2); dv=(kx*uh+kz*wh)/k2; u=F.irfft2(uh-kx*dv,s=ue.shape,workers=2)[:,:NZ].astype(np.float32); w=F.irfft2(wh-kz*dv,s=ue.shape,workers=2)[:,:NZ].astype(np.float32)
        W0=((9.5*(1+.22*wide[s])*edge*ss(0,1.2,(t-T_I)*32-np.abs(x)+.3)*(1+1.1*burst)*(1-.62*ss(T_E,T_E+.4,t)))[:,None]*(.55+.45*ss(0,50,Z))).astype(np.float32); w=w+W0; u=u-(.10*x[:,None]*ss(60,260,Z)).astype(np.float32)*6*dt; bx=X-u*dt*C*.5; bz=Z-w*dt*C*.5; um=adv(u,bx,bz); wm=adv(w,bx,bz); bx=X-um*dt*C; bz=Z-wm*dt*C
        f1=adv(T,bx,bz); b1=adv(f1,X+um*dt*C,Z+wm*dt*C); T1=f1+.32*(T-b1); lo=np.minimum(f1,adv(T,bx,bz))-.02; T=np.clip(T1,lo,f1+.10); S=adv(S,bx,bz); w=w-W0; u=adv(u,bx,bz); w=adv(w,bx,bz)
        off=ss(T_E,T_E+.35,t); dT=dt*(1.55+.75*wide[s][:,None]*-1*.35+1.5*ss(1.5,8.2,Z/C)+.70*np.roll(cool,int(t*C*11)%NZ,1)+1.7*off+.8*ss(6.5,10,Z/C)); old=T; T=np.clip(T-dT*(.62+.75*(1-T)),0,1.12); S=np.clip(S+.30*np.clip(old-T,0,1)*(old<.36)*(1+3.*off),0,1); S*=1-dt*(1.5+2.6*ss(2.55,3.3,t))
        if L==0:                                                                         # embers ride the flow: x,z,age,life,y,size
            k=R.poisson((3.2 if t<T_I+.25 else 1.3)*on+.8*ss(T_E,T_E+.1,t)*(1-ss(T_E+.3,T_E+.5,t)))
            if k: E=np.concatenate([E,np.stack([R.uniform(-6.9,6.9,k),R.uniform(.2,2.2,k),np.zeros(k),R.uniform(.5,1.5,k),R.uniform(-1.6,1.2,k),R.uniform(.02,.062,k)],1)])
            if len(E):
                p=((E[:,0]+10)*C,E[:,1]*C); E[:,0]+=dt*(map_coordinates(u,p,order=1)+1.5*np.sin(E[:,4]*9+t*9)); E[:,1]+=dt*(map_coordinates(w,p,order=1)*.8+9.); E[:,2]+=dt; E=E[(E[:,2]<E[:,3])&(E[:,1]<11.9)]
        if s%SUB==SUB-1:
            np.savez_compressed(OUT+f"\\L{L}_{s//SUB:03d}.npz",T=(np.clip(T/1.12,0,1)*65535).astype(np.uint16),S=(np.clip(S,0,1)*65535).astype(np.uint16),E=E.astype(np.float32))
def pack():
    for i in range(NF):
        Q=[np.load(OUT+f"\\L{l}_{i:03d}.npz") for l in range(3)]
        for k in "TS": a=np.stack([q[k].T[::-1] for q in Q][::-1],-1); cv2.imwrite(OUT+f"\\{k}{i:03d}.png",a)       # R=layer 0
        np.save(OUT+f"\\E{i:03d}.npy",Q[0]["E"])
def preview(fr,out,cols=4):
    st=[(.0,(28,26,34)),(.13,(96,16,14)),(.24,(196,36,12)),(.38,(250,98,16)),(.56,(255,172,36)),(.78,(255,236,150))]; I=[]
    for i in fr:
        T=cv2.imread(OUT+f"\\T{i:03d}.png",-1)[...,::-1]/65535.; S=cv2.imread(OUT+f"\\S{i:03d}.png",-1)[...,::-1]/65535.; im=np.zeros(T.shape); im[:]=(60,56,66)
        for l in (2,1,0):
            q=T[...,l]; al=ss(.10,.20,S[...,l])[...,None]*.75; im=im*(1-al)+np.array((34,28,30))*al
            for th,c in st[1:]: al=ss(th-.008,th+.008,q)[...,None]; im=im*(1-al)+np.array(c)*al
        I.append(cv2.resize(im.astype(np.uint8)[...,::-1],(560,336),interpolation=cv2.INTER_AREA))
    while len(I)%cols: I.append(I[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(I[k:k+cols]) for k in range(0,len(I),cols)]))
if __name__=="__main__":
    if sys.argv[1]=="pack": pack(); preview([13,15,18,22,28,36,44,52,60,65,70,76,82,88,94,100],W+r"\work\fsim.jpg")
    else: sim(int(sys.argv[1]))
