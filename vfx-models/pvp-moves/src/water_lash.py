"""5 Water Lash: the whip as thick bodies of water for each stage of the sweep, the coil round the arm, the splash, and one painted picture (grey with cover: the part's own colour shows through).
Plain Python. Studs, z up, y = where the caster looks (the whip lies along +y, trailing to +x = where it came from). Writes roblox/water_lash/tri/*.tri, water.png, drop.png and out/water_look.jpg"""
import os
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(HERE),"roblox","water_lash"); TRI=os.path.join(OUT,"tri"); os.makedirs(TRI,exist_ok=True); TAU=2*np.pi
def ss(a,b,x): x=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return x*x*(3-2*x)
def wave(seed,n,sm,wrap=True): r=np.random.default_rng(seed); a=gaussian_filter1d(r.standard_normal(n),sm,mode="wrap" if wrap else "nearest"); return a/np.abs(a).max()
def save(name,V,F,UV):
    # smooth normals from the faces
    V=np.asarray(V,float); F=np.asarray(F,int); UV=np.asarray(UV,float); a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; fn=np.cross(b-a,c-a); N=np.zeros_like(V)
    key=np.round(V,3); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); acc=np.zeros((inv.max()+1,3)); [np.add.at(acc,inv[F[:,i]],fn) for i in range(3)]; N=acc[inv]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    np.savetxt(os.path.join(TRI,name+".tri"),np.hstack([V[F.ravel()],N[F.ravel()],UV[F.ravel()]]),"%.5f"); print(name,len(F),"tris",V.min(0).round(1),V.max(0).round(1))
def tube(P,Wd,Hh,skirt,seed,m=18,flute=.13,ushift=0.,ulen=3.,up=np.array([0,0,1.]),tw=9.):
    """P centre line (n,3); Wd half width along the motion, Hh half height, skirt = how far the trailing edge is torn out. angle 0 = front of the motion, 90 = top, 180 = trailing"""
    n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); side=np.cross(T,up); side/=np.maximum(np.linalg.norm(side,axis=1,keepdims=True),1e-6); U=np.cross(side,T); front=-side        # +side = +x when the line runs along +y, that is trailing
    r=np.random.default_rng(seed); lump=gaussian_filter(r.standard_normal((n,m)),(2.2,1.3),mode="wrap"); lump/=np.abs(lump).max(); fr=np.clip(gaussian_filter1d(r.standard_normal(n),1.5),0,None); fr/=max(fr.max(),1e-6); fr=fr**1.3
    V=[];UV=[];F=[]; s=np.linspace(0,1,n)
    for i in range(n):
        for k in range(m+1):
            a=TAU*k/m; c,sn=np.cos(a),np.sin(a); q=1+flute*np.cos(3*a-tw*TAU*s[i]/3)+.16*lump[i,k%m]
            back=max(0,-c)**2.2*skirt[i]*(.25+1.0*fr[i])                                                # the trailing edge: torn fingers
            thin=1-.55*max(0,-c)**1.5*min(1,skirt[i])
            V.append(P[i]+front[i]*(c*Wd[i]*q-back)+U[i]*(sn*Hh[i]*q*thin-.25*back)); UV.append((s[i]*ulen+ushift,k/m))
    for i in range(n-1):
        for k in range(m): a,b=i*(m+1)+k,i*(m+1)+k+1; c,d=a+m+1,b+m+1; F+=[(a,c,b),(b,c,d)]
    for i,e in ((0,0),(n-1,1)):                                                                          # closed ends
        o=len(V); V.append(P[i]+T[i]*(-.3 if e==0 else .5)*Hh[i]); UV.append((s[i]*ulen+ushift,.25)); b0=i*(m+1); F+=[((o,b0+k+1,b0+k) if e else (o,b0+k,b0+k+1))[::1] for k in range(m)]
    return V,F,UV
def drops(V,F,UV,where,seed):
    r=np.random.default_rng(seed); J=5; K=7
    for p,d,s in where:
        d=d/max(np.linalg.norm(d),1e-6); a=np.cross(d,[.3,.2,1.]); a/=np.linalg.norm(a); b=np.cross(d,a); o=len(V)
        for j in range(J+1):
            t=j/J; rr=s*np.sin(np.pi*min(1,t*1.02)**.7)*(1-.35*t)
            for k in range(K): V.append(p+d*(t-.3)*s*3.2+a*rr*np.cos(TAU*k/K)+b*rr*np.sin(TAU*k/K)); UV.append((.1+.5*t,.02+.16*k/K))
        for j in range(J):
            for k in range(K): q,w=o+j*K+k,o+j*K+(k+1)%K; F+=[(q,w,q+K),(w,w+K,q+K)]
def fix(V,F):
    # make every closed piece face outwards
    V=np.asarray(V); F=np.asarray(F); a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; return F if (a*np.cross(b,c)).sum()>0 else F[:,::-1]
# reach, lag in degrees at the tip, thickness, skirt, height at the tip, wobble, how many drops
STAGE=[(8.5,78,.72,.7,2.7,.5,4),(13.5,62,.92,1.1,2.4,.45,7),(16.3,46,1.,1.35,2.2,.4,9),(16.6,38,.95,1.6,2.1,.45,11),(16.6,44,.74,1.9,1.9,.6,14),(16.2,56,.46,1.5,1.6,.8,18)]
def line(R,lag,zt,wob,n,ph):
    s=np.linspace(0,1,n); r=1.2+(R-1.2)*s; a=np.radians(lag)*s**1.7; z=3.0*(1-s)**1.4+zt*(1-(1-s)**1.4)+wob*np.sin(s*TAU*1.35+ph)*s; return s,np.stack([r*np.sin(a),r*np.cos(a),z],1)
if __name__=="__main__":
    for k,(R,lag,th,sk,zt,wob,nd) in enumerate(STAGE):
        n=64; s,P=line(R,lag,zt,wob,n,k*1.1); body=(.26+1.05*ss(.02,.62,s))*(1-.86*ss(.84,1.,s)); pulse=1+.16*np.sin(s*TAU*2.6-k*1.9)
        V,F,UV=tube(P,th*body*pulse*.80,th*body*pulse*1.02,sk*ss(.12,.5,s)*(1-.6*ss(.9,1,s)),20+k,ushift=-.21*k); F=list(map(tuple,fix(V,F))); r=np.random.default_rng(60+k); w=[]
        for _ in range(nd):
            i=int(n*r.uniform(.35,.99)); t=P[min(n-1,i+1)]-P[i-1]; t/=np.linalg.norm(t); side=np.array([t[1],-t[0],0]); w.append((P[i]+side*(th*body[i]+sk*r.uniform(.6,1.7))+np.array([0,0,r.uniform(-.9,.5)]),side*1.+t*.4+np.array([0,0,-.2]),r.uniform(.07,.17)))
        V2,F2=[],[]; U2=[]; drops(V2,F2,U2,w,k); o=len(V); F+=[tuple(o+q for q in f) for f in fix(V2,F2)]; V+=V2; UV+=U2; save("lash%d"%k,V,F,UV); save("lashL%d"%k,np.asarray(V)*[-1,1,1],np.asarray(F)[:,::-1],UV)
    # the coil that gathers round the arm: arm along -z of the part (here z), two and a half turns, thick in the middle, a loose tail
    n=70; s=np.linspace(0,1,n); a=TAU*2.4*s; rad=.95+.45*s**2; P=np.stack([rad*np.cos(a),rad*np.sin(a),1.1-2.9*s],1); b=.34*np.sin(np.pi*np.clip(s,0.02,.985))**.6
    V,F,UV=tube(P,b,b*1.05,.35*ss(.5,.9,s),5,m=12,flute=.1,up=np.array([0.,0,1.]),tw=5); save("coil",V,fix(V,F),UV)
    # splash: tongues of water thrown out from the hit, two stages
    for k,(L,th,zz) in enumerate([(2.2,.62,.6),(3.3,.50,.5)]):
        r=np.random.default_rng(5); V,F,UV=[],[],[]; N=8
        for q in range(N):
            a=TAU*q/N+r.uniform(-.2,.2); el=r.uniform(-.35,.95); d=np.array([np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]); l=L*r.uniform(.6,1.15); n=12; s=np.linspace(0,1,n)
            P=np.outer(s*l,d)+np.outer(s**2,[0,0,-zz])+np.outer(np.sin(s*4+q)*.18*s,np.cross(d,[0,0,1.])); b=th*(.95-.35*s+.25*np.sin(s*5+q))*(1-.8*ss(.8,1,s))*r.uniform(.75,1.1)
            v,f,uv=tube(P,b,b,np.zeros(n),q,m=8,flute=.08,ushift=q*.13,ulen=.6,up=np.array([.05,.1,1.])); o=len(V); V+=v; UV+=uv; F+=[tuple(o+i for i in t) for t in fix(v,f)]
            if k: w=[(P[-1]+d*.55+np.array([0,0,-.1]),d,.13*r.uniform(.7,1.2))]; v,f,uv=[],[],[]; drops(v,f,uv,w,q); o=len(V); V+=v; UV+=uv; F+=[tuple(o+i for i in t) for t in fix(v,f)]
        save("splash%d"%k,V,F,UV)
    # ---------------- the picture: 1024 along (tiles), 512 round; 0 = front of the motion, 128 = top, 256 = trailing, 384 = under
    W,H=1024,512; rg=np.random.default_rng(3); v=np.arange(H)[:,None]/H; x=np.arange(W)[None]/W
    def nz(su,sv,twist=0):
        a=gaussian_filter(rg.standard_normal((H,W)),(sv,su),mode="wrap"); a/=a.std()
        if twist: a=gaussian_filter(np.stack([np.roll(a[:,i],int(round(twist*H*i/W))) for i in range(W)],1),(0,1.6),mode='wrap')
        return a
    big,mid,fine=nz(70,16,1),nz(38,6,1),nz(16,2.6,1); lace=np.abs(nz(9,7))-.55+.35*nz(4,3); top=np.cos(TAU*(v-.25)); edge0=np.abs((v+.5)%1-.5); edge1=np.abs(v-.5)
    L=np.zeros((H,W)); A=np.zeros((H,W))                                                                                     # value and cover, painted over each other
    def paint(val,a):
        global L,A
        a=np.clip(a,0,1); o=a+A*(1-a); L=np.where(o>1e-4,(val*a+L*A*(1-a))/np.maximum(o,1e-4),L); A=o
    paint(0.,.42*ss(.1,-.9,top+.25*big)); paint(0.,.24*ss(.55,.95,mid+.4*big)); paint(1.,.26*ss(-.1,.95,top+.3*big)); paint(1.,.40*ss(.75,1.05,mid*.7+fine*.6-.1)); paint(1.,.35*ss(1.2,1.5,fine))
    f0=.07+.035*nz(60,1)[:1]*1+.03*mid; f1=.082+.04*nz(50,1)[:1]+.04*mid                                                        # foam: along the front and along the torn edge
    for e,f in ((edge0,f0),(edge1,f1)): paint(0.,.30*ss(.075,.02,np.abs(e-f-.03))); m=ss(.012,-.012,e-f)*ss(-.42,-.25,lace+1.2*(f-e)/np.maximum(f,.02)*.6); paint(1.,.97*m)
    paint(1.,.9*ss(1.55,1.7,np.abs(nz(5,5))+.5*mid)*ss(.24,.1,np.minimum(edge0,edge1)))                                         # loose flecks near the foam
    # a see-through picture shows the ground, not the part's colour: so the water is painted in. value 0 = deep, .5 = the water itself, 1 = foam
    g=np.clip(.46*(1-A)+L*A+.06*top*(1-A),0,1); deep,sea,light,foam=[np.array(q)/255 for q in ((8,44,84),(24,112,168),(96,186,214),(244,251,253))]; t=g[...,None]; c=np.where(t<.46,deep+(sea-deep)*ss(0,.46,t),np.where(t<.74,sea+(light-sea)*ss(.46,.74,t),light+(foam-light)*ss(.74,.95,t))); im=(np.clip(gaussian_filter(c,(.6,.6,0)),0,1)*255).astype(np.uint8); Image.fromarray(im[::-1]).save(os.path.join(OUT,"water.png"))
    Image.fromarray(im).save(os.path.join(HERE,"out","water_look.jpg"),quality=92)
    # one falling drop for the particles: long, light at one side
    y,q=np.mgrid[-1:1:128j,-1:1:128j]; t=(y+1)/2; wd=.30*np.sin(np.pi*np.clip(t,0,1)**1.6)+1e-3; ins=ss(1.05,.8,np.abs(q)/wd)*ss(0,.06,t)*ss(1,.95,t); sh=.62+.38*ss(-.2,.7,-q/wd)-.25*ss(.4,1,q/wd)
    im=np.zeros((128,128,4),np.uint8); im[...,:3]=(np.clip(sh,0,1)*255)[...,None]; im[...,3]=ins*255; Image.fromarray(im).save(os.path.join(OUT,"drop.png"))