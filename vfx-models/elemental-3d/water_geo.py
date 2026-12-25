# WATER BALL liquid: every frame all water (ball, tail, strands, crowns, droplets) is one smooth-merged distance field, meshed with surface nets.
# Per vertex: th = liquid thickness along the view ray, fm = foam, flow = coordinates the surface lines ride on.  usage: water_geo.py [frames a:b:s] [procs]
import sys,os,math,json,struct
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from water_path import *
W=os.path.dirname(os.path.abspath(__file__)); OUT=W+r"\work\wgeo"; TAU=2*math.pi
def unit(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def rotv(ax,a,v):
    ax=np.asarray(ax,float); ax=ax/np.linalg.norm(ax); c=np.cos(a)[...,None] if np.ndim(a) else math.cos(a); s=np.sin(a)[...,None] if np.ndim(a) else math.sin(a)
    return v*c+np.cross(ax,v)*s+ax*(v@ax)[...,None]*(1-c)
def glb(path):
    b=open(path,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]; D={}
    def acc(i):
        a=J["accessors"][i]; v=J["bufferViews"][a["bufferView"]]; k={"SCALAR":1,"VEC3":3}.get(a["type"],1); ty={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a["componentType"]]
        return np.frombuffer(B,ty,a["count"]*k,v.get("byteOffset",0)+a.get("byteOffset",0)).reshape(-1,k)
    for nd in J["nodes"]:
        if "mesh" in nd and nd.get("name","").startswith("drop"):
            p=J["meshes"][nd["mesh"]]["primitives"][0]; v=acc(p["attributes"]["POSITION"]).astype(float); ext=np.ptp(v,axis=0); v=v if ext[2]>ext[1] else np.stack([v[:,0],-v[:,2],v[:,1]],1)
            f=acc(p["indices"]).reshape(-1,3).astype(int); u,inv=np.unique(np.round(v,4),axis=0,return_inverse=True); D[nd["name"]]=(u,inv.reshape(-1)[f])
    return [D[k] for k in sorted(D)]
class P:
    """tapered capsules"""
    def __init__(s): s.a=[];s.b=[];s.ra=[];s.rb=[];s.f=[]
    def add(s,a,b,ra,rb,f=0.):
        a=np.atleast_2d(a); n=len(a); s.a.append(a); s.b.append(np.atleast_2d(b)); [l.append(np.broadcast_to(np.asarray(v,float),(n,)).copy()) for l,v in ((s.ra,ra),(s.rb,rb),(s.f,f))]
    def chain(s,p,r,f=0.):
        f=np.broadcast_to(np.asarray(f,float),(len(p),)); s.add(p[:-1],p[1:],r[:-1],r[1:],(f[:-1]+f[1:])/2)
    def get(s,mn=.022):
        if not s.a: return None
        A,B,ra,rb,f=[np.concatenate(q) for q in (s.a,s.b,s.ra,s.rb,s.f)]; k=np.maximum(ra,rb)>mn; return A[k],B[k],np.maximum(ra[k],.012),np.maximum(rb[k],.012),f[k]
# ---------------- crowns: a ballistic sheet that fingers, tears and breaks into drops ----------------
def crown(seed,O,ax,n,ns,vr,vf,t0,r0,npk,g=24.,k=1.9,rb=.18,r00=.35,tb=(.66,.36),keep=.34,rd=(.045,.14),amp=.75,sf=.55):
    R=np.random.default_rng(seed); ax=np.array(ax,float); ax/=np.linalg.norm(ax); e1=unit(np.cross(ax,[.31,.2,.93] if abs(ax[2])<.8 else [1,.2,0])); e2=np.cross(ax,e1)
    ph=TAU*(np.arange(n)+R.uniform(-.55,.55,n))/n; A=.62+sum(R.uniform(.03,.10)*np.sin(m*ph+R.uniform(0,TAU)) for m in (2,3,5,7))
    for i in range(npk): c=TAU*(i+R.uniform(-.38,.38))/npk; d=(ph-c+math.pi)%TAU-math.pi; A=A+R.uniform(.12,amp)*np.exp(-(d/R.uniform(.05,.13))**2)
    s=np.linspace(0,1,ns); rad=np.cos(ph)[:,None]*e1+np.sin(ph)[:,None]*e2
    sp=(rb+(1-rb)*s**.9); V=rad[:,None,:]*(vr*A[:,None]*sp)[...,None]+ax*(vf*(.55+.45*A[:,None])*s[None,:]**sf)[...,None]+R.normal(0,.030*(vr+vf),(n,ns,3))*s[None,:,None]
    h=sum(np.sin(np.outer(ph,[m]).ravel()[:,None]*1.+s[None,:]*w+R.uniform(0,TAU)) for m,w in ((5,6),(9,-8),(14,11),(4,-13)))/4
    return dict(O=np.array(O,float),V=V,rad=rad,r00=r00,t0=t0,r0=r0,s=s,g=g,k=k,hole=np.clip(h*1.5,0,1),tb=(tb[0]+(tb[1]-tb[0])*s[None,:])*R.uniform(.78,1.28,(n,ns)),keep=R.random((n,ns))<keep,rd=R.uniform(*rd,(n,ns))**1.0,A=A)
def crown_prims(c,t,out,shrink=1.):
    a=t-c["t0"]
    if a<0 or a>1.6: return
    e=(1-math.exp(-c["k"]*a))/c["k"]; p=c["O"]+c["rad"][:,None,:]*c["r00"]*min(1,.4+a*6)+c["V"]*e; p[...,2]-=.5*c["g"]*a*a*.86
    v=c["V"]*math.exp(-c["k"]*a); v=v+np.array([0,0,-c["g"]*a*.86]); s=c["s"][None,:]
    r=c["r0"]*(1-.52*s)*(.45+.55/(1+2.6*a))*np.clip(1.22-c["hole"]*a*3.2,0,1); r[:,-1]*=1.55; r=r*shrink*(1-ss(.50,.80,a))
    low=p[...,2]<.05; bro=(a>c["tb"]); ok=~bro; r=np.where(low,r*.55,r); q=p.copy(); q[...,2]=np.maximum(q[...,2],.05)
    fo=np.clip(s**3.2*.85+np.clip((.055-r)/.055,0,1)*.65*(a>.08),0,1)*np.ones_like(r)
    L=np.linalg.norm(q[:,1:]-q[:,:-1],axis=-1); m=ok[:,1:]&ok[:,:-1]&(L<1.5)
    if m.any(): out.add(q[:,:-1][m],q[:,1:][m],r[:,:-1][m],r[:,1:][m],((fo[:,1:]+fo[:,:-1])/2)[m])
    d=bro&c["keep"]&~low
    if d.any():
        rr=c["rd"][d]*shrink*(1-ss(.55,1.35,a)); x=p[d]; vv=v[d]*.018; out.add(x+vv,x-vv*1.6,rr,rr*.45,.30)
# ---------------- one-off random sets ----------------
RG=np.random.default_rng(12)
ST=[]                                                                                    # drops drawn in
for i in range(58):
    d=unit(RG.normal(size=3)); d[2]*=.8; q=d*RG.uniform(2.3,4.4); q[2]=max(q[2],-3.3); q[0]=q[0]*.9+.4; ST.append((RG.uniform(.0,.60),RG.uniform(.26,.42),q,RG.uniform(.045,.125),RG.uniform(1.0,2.3)))
TD=[(unit(np.array(a,float)),ph,ln,w,o) for a,ph,ln,w,o in (((.5,-.5,.8),.3,3.4,.13,1.9),((-.7,-.6,.35),2.4,2.6,.10,1.35),((.1,.8,.6),4.4,3.9,.085,2.3),((.9,-.2,-.35),5.5,2.2,.11,1.6))]
RAX=unit(np.array([.62,-.70,.36])); TEETH=[]; x=0
while x<TAU-.10: g=RG.uniform(.13,.38); TEETH.append((x,g,RG.uniform(.05,.42)*RG.uniform(.5,1),RG.uniform(.05,.10),RG.uniform(0,TAU))); x+=g
C1=crown(3,HITP+[.05,0,0],(1,-.10,.16),150,14,20.5,8.5,T_H,.135,15,k=2.7,tb=(.58,.30),amp=.62,rb=.12)
C2=crown(8,HITP+[.35,0,.1],(1,.05,.30),84,11,9.5,15.5,T_H,.12,11,k=2.5,tb=(.50,.28),amp=.6)
C3=crown(5,HITP+[-.3,0,.2],(-1,-.15,.55),66,8,11.,6.,T_H+.01,.085,10,k=2.9,tb=(.40,.20),amp=.8)
C4=crown(21,BASE,(0,0,1),120,12,6.4,11.6,T_G,.125,15,g=27,k=1.0,rb=.52,r00=.8,tb=(.62,.44),amp=.36,sf=.75)
C5=crown(33,(-5.0,.75,3.45),(1,0,.05),60,6,8.2,2.6,T_L+.005,.055,12,k=4.2,tb=(.17,.09),amp=.7,g=14,keep=.22,rd=(.03,.08))
SP=[]                                                                                    # fine spray, drawn with the Sculta drops: t0,p,v,life,r,drag
def spray(t0,p,v,life,r,k=1.6): SP.append((t0,*p,*v,life,r,k,RG.integers(3)))
for i in range(330):
    f=RG.uniform(0,TAU); u=RG.random(); sp=RG.uniform(4,21); d=np.array([.25+.75*u,0,0])+np.array([0,math.cos(f),math.sin(f)])*(1.05-.55*u); spray(T_H+RG.uniform(0,.05),HITP+d*.7,unit(d)*sp,RG.uniform(.45,1.1),RG.uniform(.02,.062)*(1.2-sp/40),2.2)
for i in range(130):
    f=RG.uniform(0,TAU); d=np.array([math.cos(f),math.sin(f),0]); spray(T_G+RG.uniform(0,.12),BASE+d*RG.uniform(.6,1.5)+[0,0,.1],d*RG.uniform(2,6.5)+[0,0,RG.uniform(5,14)],RG.uniform(.4,.9),RG.uniform(.02,.055),.9)
for i in range(120):
    t0=RG.uniform(T_L+.02,T_H-.01); c,r,_=ball(t0); d=unit(RG.normal(size=3)); spray(t0,c+d*r*.85+[-.5,0,0],d*RG.uniform(.6,3.2)+[RG.uniform(1,8),0,.8],RG.uniform(.35,.85),RG.uniform(.022,.085),1.4)
for i in range(60):
    f=RG.uniform(0,TAU); d=np.array([RG.uniform(.1,.9),math.cos(f),math.sin(f)]); spray(T_L+RG.uniform(0,.04),np.array([-4.6,.75,3.45])+d*.8,d*RG.uniform(2,8),RG.uniform(.3,.6),RG.uniform(.02,.055),2.4)
E1=unit(np.cross(RAX,[0,0,1.])); E2=np.cross(RAX,E1)
for i in range(74):
    t0=RG.uniform(.36,T_H-.05); c,r,_=ball(t0); f=RG.uniform(0,TAU); n=E1*math.cos(f)+E2*math.sin(f); tg=np.cross(RAX,n); spray(t0,c+n*r*1.22,tg*RG.uniform(2.5,5.5)+n*RG.uniform(.8,2.6)+(np.array([14.,0,0]) if t0>T_L else 0),RG.uniform(.20,.42),RG.uniform(.018,.050),2.0)
SP=np.array(SP,float); DR=None
def prims(t):
    o=P(); c,R,sx=ball(t); a=t-T_H
    if t<T_L+.05:
        for t0,du,q,r,tw in ST:
            u=(t-t0)/du
            if not 0<u<1: continue
            us=np.clip(u-np.arange(4)*.055,0,1); e=us**1.7; pts=np.array([c+rotv(RAX,tw*(1-x),q[None])[0]*(1-x) for x in e]); o.chain(pts,r*min(1,u*5)*np.array([1,.8,.5,.2]),.15)
    en=ss(.10,.28,t)*(1-ss(.70,.92,t))
    if en>0:
        for ax,ph,ln,w,op in TD:
            s=np.linspace(0,1,22); e=unit(np.cross(ax,[.2,.3,.93])); pts=c+rotv(ax,ph+s*ln-t*7.5,np.repeat(e[None],22,0))*(R*.9+s**1.2*op*(1.15-ss(.2,.85,t)))[:,None]+ax*(s*.5*np.sin(s*5+ph))[:,None]; o.chain(pts,w*en*(1-s)**.7*(1+.35*np.sin(s*17+t*9+ph)),.10+.5*s)
    if t<T_H+.001 and R>.12:
        ro=ss(.32,.62,t)
        if ro>0:
            sq=np.array([sx,1,1])
            f=np.linspace(0,TAU,57); n=np.cos(f)[:,None]*E1+np.sin(f)[:,None]*E2; o.chain(c+n*(R*(1.03+.025*np.sin(5*f+t*6)))[:,None]*sq,ro*(.070+.030*np.sin(3*f-t*9)+.014*np.sin(11*f)),1.)
            for th,g,h,w,p0 in TEETH:
                h2=h*(.65+.45*math.sin(t*11+p0)); s=np.array([0,.4,.75,1.]); f=th+t*8.5+g*.4-s*(g*1.25+.10); n=np.cos(f)[:,None]*E1+np.sin(f)[:,None]*E2; o.chain(c+n*(R*(1.04+h2*ro*s**1.5))[:,None]*sq,ro*w*(1-s)**.8+.008,1.)
    if t>T_L and a<.10:
        T=min(t-T_L,.23); m=16; s=np.linspace(0,1,m); hist=np.array([ball(min(t,T_H)-x*T)[0] for x in s]); k=ss(0,.09,t-T_L)*(1-ss(0,.10,a)); grow=min(1,(t-T_L)/.23)
        off=np.stack([0*s,np.sin(s*7-t*21),np.cos(s*6-t*17)],1)*(.20*s)[:,None]; o.chain(hist+off,R*.80*(1-s)**1.15*k,.08+.35*s**2)
        for j in range(6):
            T2=min(t-T_L,(.17,.30,.22,.34,.26,.19)[j]); s=np.linspace(0,1,20); hist=np.array([ball(min(t,T_H)-x*T2)[0] for x in s]); f=j*1.13+s*(3.0+.5*j)+t*13; q=R*(.80-.35*s+.25*s*math.sin(j*2.1)); o.chain(hist+np.stack([0*s,np.cos(f)*q,np.sin(f)*q],1),(.15-.012*j)*(1-s)**.8*k*(1+.3*np.sin(s*15+j)),.25+.5*s)
    for C in (C1,C2,C3,C4,C5): crown_prims(C,t,o)
    if T_H+.25<t<T_H+1.35:                                                                # drips off the dummy's bar and body
        R2=np.random.default_rng(4)
        for i in range(14):
            t0=T_H+R2.uniform(.28,.85); y=R2.uniform(-1.8,1.8); z=3.15 if abs(y)>.8 else R2.uniform(1.2,2.6); u=t-t0; hang=.16
            if u<0: r=.05*ss(-.18,0,u); o.add([DX-.1,y,z-.05],[DX-.1,y,z-.05-.10*ss(-.18,0,u)],r*.7,r,.1)
            else:
                zz=z-.2-.5*26*u*u
                if zz>.06: o.add([DX-.1,y,zz],[DX-.1,y,zz+.12+u*.5],.062,.015,.1)
    return o.get()
def field(t,h):
    pr=prims(t); c,R,sx=ball(t); a=t-T_H; useball=(R>.05 and a<.13); lo=[];hi=[]
    if pr is not None: m=np.maximum(pr[2],pr[3])[:,None]+.4; lo+=[np.minimum(pr[0],pr[1])-m]; hi+=[np.maximum(pr[0],pr[1])+m]
    if useball: lo+=[(c-R*1.7)[None]]; hi+=[(c+R*1.7)[None]]
    if not lo: return None
    lo=np.maximum(np.concatenate(lo).min(0),[-10,-7,-.35]); hi=np.minimum(np.concatenate(hi).max(0),[14,7,11.]); N=np.ceil((hi-lo)/h).astype(int)+1
    while N.prod()>5.2e6: h*=1.08; N=np.ceil((hi-lo)/h).astype(int)+1
    K=17.; cut=.36; F=np.full(N,math.exp(-K*cut),np.float32); Q=np.zeros(N,np.float32); ax=[lo[i]+np.arange(N[i])*h for i in range(3)]
    if useball:
        i0=np.clip(((c-R*1.6-lo)/h).astype(int),0,N); i1=np.clip(((c+R*1.6-lo)/h).astype(int)+2,0,N); X,Y,Z=np.meshgrid(*[ax[i][i0[i]:i1[i]]-c[i] for i in range(3)],indexing='ij',sparse=True)
        fl=ss(0,.09,a) if a>0 else 0; s1=sx*(1-.62*fl); s2=(1/math.sqrt(sx))*(1+.45*fl); q=np.stack(np.broadcast_arrays(X/s1,Y/s2,Z/s2),-1); d=np.linalg.norm(q,axis=-1); u=q/np.maximum(d,1e-6)[...,None]; am=.026+.05*(1-ss(.35,.85,t))+.05*math.exp(-abs(t-T_L)*9); dr=0
        for kx,ky,kz,w,p in ((2.1,1.3,.7,7,0),(-1.2,2.4,1.1,-9,1.7),(.8,-1.6,2.6,11,3.1),(3.1,-.6,-2.2,-8,4.4),(-2.6,-2.8,1.4,13,5.2)): dr=dr+am*np.sin((u[...,0]*kx+u[...,1]*ky+u[...,2]*kz)*1.5+w*t+p)
        dd=d-R*(1+dr)*(1-.55*fl); F[i0[0]:i1[0],i0[1]:i1[1],i0[2]:i1[2]]+=np.exp(-K*np.maximum(dd,-1.4))
    if pr is not None:
        A,B,ra,rb,fo=pr; mr=np.maximum(ra,rb)+cut; I0=np.clip(((np.minimum(A,B)-mr[:,None]-lo)/h).astype(int),0,N); I1=np.clip(((np.maximum(A,B)+mr[:,None]-lo)/h).astype(int)+2,0,N); D=B-A; L2=np.maximum((D*D).sum(1),1e-9)
        for j in range(len(A)):
            a0,a1=I0[j],I1[j]
            if (a1<=a0).any(): continue
            x=(ax[0][a0[0]:a1[0]]-A[j,0])[:,None,None]; y=(ax[1][a0[1]:a1[1]]-A[j,1])[None,:,None]; z=(ax[2][a0[2]:a1[2]]-A[j,2])[None,None,:]
            u=np.clip((x*D[j,0]+y*D[j,1]+z*D[j,2])/L2[j],0,1); d=np.sqrt((x-u*D[j,0])**2+(y-u*D[j,1])**2+(z-u*D[j,2])**2)-(ra[j]+(rb[j]-ra[j])*u)
            e=np.where(d<cut,np.exp(-K*np.maximum(d,-1.)),0).astype(np.float32); sl=(slice(a0[0],a1[0]),slice(a0[1],a1[1]),slice(a0[2],a1[2])); F[sl]+=e; Q[sl]+=e*fo[j]
    return gaussian_filter(-np.log(F)/K,.62 if a<0 else 1.0),Q/F,lo,h
CO=np.array([(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(0,1,1),(1,1,1)]); ED=[(0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)]
def nets(S,lo,h):
    I=S<0; n=sum(I[x:I.shape[0]-1+x,y:I.shape[1]-1+y,z:I.shape[2]-1+z].astype(np.uint8) for x,y,z in CO); idx=np.argwhere((n>0)&(n<8)); V=np.zeros((len(idx),3)); C=np.zeros(len(idx)); val=[S[tuple((idx+c).T)] for c in CO]
    for a,b in ED:
        x=(val[a]<0)!=(val[b]<0); u=np.where(x,val[a]/np.where(x,val[a]-val[b],1),0)[:,None]; V+=x[:,None]*(CO[a]+u*(CO[b]-CO[a])); C+=x
    id_=np.full(n.shape,-1,np.int32); id_[tuple(idx.T)]=np.arange(len(idx)); G=(idx+V/C[:,None]); Fc=[]
    for d in range(3):
        u,v=(d+1)%3,(d+2)%3; s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None); e=np.argwhere(I[tuple(s0)]!=I[tuple(s1)]); e=e[(e[:,u]>0)&(e[:,v]>0)&(e[:,u]<S.shape[u]-1)&(e[:,v]<S.shape[v]-1)]
        eu=np.eye(3,dtype=int)[u]; ev=np.eye(3,dtype=int)[v]; q=np.stack([id_[tuple(x.T)] for x in (e,e-eu,e-eu-ev,e-ev)],1); fl=I[tuple(e.T)]; q[~fl]=q[~fl][:,::-1]; Fc.append(q)
    return G,np.concatenate(Fc)
def frame(i):
    global DR
    if DR is None: DR=glb(W+r"\work\water_kit.glb")
    t=i/FPS; eye,_=cam(t); c,R,sx=ball(t); a=t-T_H; VV=[];FF=[];TH=[];FM=[];FL=[]; nv=0; r=field(t,.052 if a<0 else .070)
    if r is not None:
        S,Q,lo,h=r; G,q=nets(S,lo,h)
        if len(q):
            v=G*h+lo; fm=map_coordinates(Q,G.T,order=1); d=unit(v-eye); th=np.zeros(len(v))
            for k in range(18): x=((v+d*(k+.5)*.15)-lo)/h; th+=.15*np.clip(.5-map_coordinates(S,x.T,order=1,cval=1.)/h*.5,0,1)
            if a<0:
                p=v-c; p[:,0]=np.where(p[:,0]<0,p[:,0]*.42,p[:,0]); fw=rotv(RAX if t<T_L else (1,0,0),-t*3.2,p)/1.2
            else:
                O=HITP if t<T_G else HITP; p=v-O; rr=np.hypot(p[:,1],p[:,2]); f=np.arctan2(p[:,2],p[:,1]); L=.9+3.2*(1-math.exp(-2.5*a)); fw=np.stack([np.cos(f)*2.1,np.sin(f)*2.1,rr/L*.9+p[:,0]*.12],1)
            VV.append(v);FF.append(q);TH.append(th);FM.append(fm);FL.append(fw);nv=len(v)
    g=t-SP[:,0]; m=(g>0)&(g<SP[:,7])
    for s,gg in zip(SP[m],g[m]):
        k=s[9]; e=(1-math.exp(-k*gg))/k; p=s[1:4]+s[4:7]*e; p[2]-=11.*gg*gg; v=s[4:7]*math.exp(-k*gg)-np.array([0,0,22*gg]); q=gg/s[7]; rd=s[8]*(1-ss(.55,1,q))*min(1,gg*20)
        if p[2]<.03 or rd<.006: continue
        dv,df=DR[int(s[10])]; z=unit(-v); x=unit(np.cross(z,[.3,.9,.2])); y=np.cross(z,x); sp=min(1.9,.75+np.linalg.norm(v)*.055)
        VV.append(p+rd*(dv[:,:1]*x+dv[:,1:2]*y+dv[:,2:]*z*sp)); FF.append(np.c_[df,-np.ones(len(df),int)-nv]+nv); n=len(dv); TH.append(np.full(n,rd*1.3)); FM.append(np.full(n,.42)); FL.append(np.tile(s[1:4],(n,1))); nv+=n
    if VV: V,F,TH,FM,FL=[np.concatenate(x) for x in (VV,FF,TH,FM,FL)]
    else: V=np.zeros((0,3));F=np.zeros((0,4),int);TH=FM=np.zeros(0);FL=V
    np.savez(OUT+f"\\{i:03d}.npz",v=V.astype('f4'),f=F.astype('i4'),th=TH.astype('f4'),fm=FM.astype('f4'),fl=FL.astype('f4')); return i,len(V),len(F)
if __name__=="__main__":
    import multiprocessing as mp,time
    os.makedirs(OUT,exist_ok=True); A=sys.argv[1] if len(sys.argv)>1 else f"0:{NF}:1"; fr=range(*map(int,A.split(":"))) if ":" in A else [int(x) for x in A.split(",")]; t0=time.time()
    with mp.Pool(int(sys.argv[2]) if len(sys.argv)>2 else 8) as p: r=p.map(frame,list(fr),chunksize=1)
    print("frames",len(r),"max verts",max(x[1] for x in r),"sec",round(time.time()-t0,1))
