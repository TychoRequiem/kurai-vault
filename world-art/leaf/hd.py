"""Leaf HD textures: realistic, tileable, tintable. Every map comes from one height field.
python hd.py [names]  -> hd/<name>_{color,normal,roughness}.png + hd/_sheet.jpg (lit preview)"""
import os, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
W=os.path.dirname(os.path.abspath(__file__)); O=W+'/hd/'; os.makedirs(O,exist_ok=True)
N=2048; F=np.float32
Y,X=np.mgrid[0:N,0:N].astype(F)/N           # y grows downwards
k=np.fft.fftfreq(N)*N; KX=np.fft.rfftfreq(N)*N
def noise(seed,lo,hi,p=1.0,ax=1.,ay=1.):
    """periodic noise, frequencies lo..hi cycles per tile, ax/ay>1 = finer along that axis"""
    r=np.random.default_rng(seed); f=np.sqrt((KX[None,:]/ax)**2+(k[:,None]/ay)**2)
    a=np.where(f>0,np.maximum(f,lo)**-(p+1),0)*np.exp(-(f/hi)**4)*(1-np.exp(-(f/lo)**4))
    s=np.fft.irfft2(np.fft.rfft2(r.normal(size=(N,N)))*a,s=(N,N)); return (s/s.std()).astype(F)
def blur(a,s): return gaussian_filter(a,s,mode='wrap')
def warp(a,dx,dy): return map_coordinates(a,[(Y+dy)*N,(X+dx)*N],order=1,mode='grid-wrap').astype(F)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def cells(seed,nx,ny,jit=.8,dx=0,dy=0,brick=0):
    """periodic cells: returns id, F1, edge distance (tile units)"""
    r=np.random.default_rng(seed); g=np.array([((i+.5+brick*(j%2)+(r.random()-.5)*jit)/nx%1,(j+.5+(r.random()-.5)*jit)/ny%1) for j in range(ny) for i in range(nx)])
    q=np.stack([(X+dx)%1,(Y+dy)%1],-1).reshape(-1,2); q=np.where(q>=1,0,q); s=nx/ny
    # stretch y so cells follow the nx:ny aspect
    t=cKDTree(g*[1,1/s if s else 1],boxsize=[1,1/s]); d,i=t.query(q*[1,1/s],k=3,workers=8)
    P=g*[1,1/s]; Q=q*[1,1/s]; e=np.full(len(Q),9.)
    for m in(1,2):
        a=P[i[:,0]]; b=P[i[:,m]]; box=np.array([1,1/s]); ab=(b-a+box/2)%box-box/2; aq=(Q-a+box/2)%box-box/2; L=np.linalg.norm(ab,axis=1)
        e=np.minimum(e,L/2-(aq*ab).sum(1)/L)
    return i[:,0].reshape(N,N),d[:,0].reshape(N,N).astype(F),e.reshape(N,N).astype(F)
def local(seed,nx,ny,jit,dx,dy,brick=0):
    # cells plus the offset from each cell centre, for tilted facets
    r=np.random.default_rng(seed); g=np.array([((i+.5+brick*(j%2)+(r.random()-.5)*jit)/nx%1,(j+.5+(r.random()-.5)*jit)/ny%1) for j in range(ny) for i in range(nx)],F)
    i,_,e=cells(seed,nx,ny,jit,dx,dy,brick); return i,e,((X+dx)-g[i,0]+.5)%1-.5,((Y+dy)-g[i,1]+.5)%1-.5
def rnd(ids,seed,lo=0,hi=1): return np.random.default_rng(seed).uniform(lo,hi,ids.max()+1).astype(F)[ids]
def ao(h,studs):
    """crevice darkening from the height field (h in studs)"""
    o=np.zeros_like(h)
    for r,w in((.04,.8),(.12,1),(.35,1)): s=r/studs*N; o+=w*np.clip((blur(h,s)-h)/r,0,1.2)
    return np.exp(-1.25*o)
def mix(a,b,t): return a+(np.asarray(b,F)-a)*t[...,None]
def flat(c): return np.ones((N,N,3),F)*np.asarray(c,F)
def out(name,col,h,rough,studs,strength=1.,size=1024):
    px=studs/N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px)*strength; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px)*strength
    n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    f=N//size; dn=lambda a:a.reshape(size,f,size,f,-1).mean((1,3))
    c=dn(np.clip(col,0,1)**2.2)**(1/2.2); n=dn(n); n/=np.linalg.norm(n,axis=-1,keepdims=True); r=dn(np.clip(rough,.05,1))[...,0]
    sv=lambda a,s:Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(f'{O}{name}_{s}.png',optimize=True)
    c=c*dict(tile=1.18,timber=1.12).get(name,1); sv(c,'color'); sv(n*.5+.5,'normal'); sv(r,'roughness'); print(name,'mean',c.mean((0,1)).round(3),'nz',n[...,2].mean().round(3),flush=True)

def plaster():
    S=22; wx,wy=noise(1,2,9,1.2)*.012,noise(2,2,9,1.2)*.012
    base=noise(3,2,8,1.4); tro=np.zeros((N,N),F); m0=noise(4,3,8,1)
    for i,(ax,ay) in enumerate(((1,5),(4,1.3),(1.4,4))): tro+=warp(noise(10+i,9,130,.75,ax,ay),wx,wy)*ss(-.8,.8,np.roll(m0,i*700,1))
    tro/=tro.std(); grit=noise(20,220,900,.2); pit=ss(2.1,3.0,noise(21,60,240,.3))
    _,_,e=cells(5,5,5,.95,noise(6,4,60,1.1)*.012,noise(7,4,60,1.1)*.012); ck=(1-ss(.0003,.0013,e))*ss(.9,1.5,noise(8,2,6,1.2))
    chip=ss(2.55,2.68,noise(9,5,60,.9)+.25*noise(19,40,200,.5))
    sm=ss(-1.2,1.0,noise(17,2,9,1.1)); soft=noise(18,10,90,1.15); h=base*.035+tro*.0035*sm+soft*.011+grit*.0016-pit*.012-ck*.035-chip*.04
    c=flat((.845,.835,.81))*(1+base[...,None]*.012+(tro*sm)[...,None]*.006+soft[...,None]*.013+grit[...,None]*.010)
    st=ss(.3,2.2,noise(11,2,40,.9,3.2,.6)); c=mix(c,(.70,.66,.58),st*.30)            # rain streaks run down
    c=mix(c,(.80,.74,.63),ss(.4,2,noise(12,2,14,1.1))*.35); c=mix(c,(.62,.56,.48),chip*.75); c=mix(c,(.42,.38,.33),ck*.7+pit*.35)
    out('plaster',c*(.55+.45*ao(h,S))[...,None],h,.86+grit*.02+chip*.08-tro*.015,S,1.5)

def timber():
    S=8; r=np.random.default_rng(3); w=r.uniform(.8,1.3,7); ed=np.concatenate([[0],np.cumsum(w)/w.sum()]); pid=np.clip(np.searchsorted(ed,X[0],side='right')-1,0,6); pid=np.broadcast_to(pid,(N,N))
    x0=ed[pid].astype(F); pw=(ed[pid+1]-ed[pid]).astype(F); u=(X-x0)/pw                                   # 0..1 across the board
    n1=noise(30,1,5,1.6,1,1); n2=noise(31,2,20,1.3,2,1); H=np.zeros((N,N),F); C=np.zeros((N,N,3),F); K=np.zeros((N,N),F)
    for b in range(7):
        m=pid==b; s=int(r.integers(N)); y=np.roll(Y,s,0); a=np.roll(n1,(s,b*290),(0,1)); a2=np.roll(n2,(s,b*170),(0,1))
        col=lambda z:np.broadcast_to(z[:,int((ed[b]+.5*w[b]/w.sum())*N)][:,None],(N,N))                    # changes along the board only
        cx=r.uniform(-.5,1.5); dep=.42+.085*col(a)+.006*a2; X_=(u-cx)*1.0+.035*col(a)+.008*col(a2)
        kn=np.zeros((N,N),F)
        for _ in range(int(r.integers(0,3))):
            kx,ky,ks=r.uniform(.25,.75),r.uniform(0,1),r.uniform(.05,.10); dy=(Y-ky+.5)%1-.5; q=np.hypot((u-kx),dy/pw*.62)/ks
            kn=np.maximum(kn,np.exp(-(q/1.0)**2)); X_=X_+ (u-kx)*1.6*np.exp(-(q/2.6)**2); dep=dep-.25*np.exp(-(q/2.2)**2)
        d=np.hypot(X_,dep)*r.uniform(11,17)+.05*a2; ph=d%1; late=ss(.25,.93,ph)*(1-ss(.93,1,ph)); var=np.interp(d.ravel(),np.arange(60),r.uniform(.45,1,60)).reshape(N,N).astype(F)
        H=np.where(m,late*var,H); K=np.where(m,kn,K); t=r.uniform(.86,1.1); wm=r.uniform(-.02,.02); C[m]=np.array([.70*t+wm,.645*t,.58*t-wm])
    fib=noise(32,60,900,.35,1,.035); fib2=noise(33,20,300,.6,1,.05); big=noise(34,2,9,1.2,1.5,1)
    chk=ss(1.75,2.4,noise(35,14,260,.55,1,.03)+.35*noise(36,2,10,1,1,1)-1.2*K)
    e=np.minimum(u,1-u)*pw*S+noise(37,3,60,1,1,.3)*.006; gap=1-ss(.012,.05,e); rnd_=np.clip(1-e/.13,0,1)**2
    ks=K>.55; h=H*.012+fib*.0032+fib2*.004-chk*.05-gap*.13-rnd_*.035+np.random.default_rng(5).uniform(-.012,.012,7).astype(F)[pid]+K*.012
    c=C*(1-.34*H[...,None]**1.3)*(1+fib[...,None]*.045+fib2[...,None]*.035); g=c.mean(-1,keepdims=True)
    gy=np.clip(.35+.22*big+.12*fib2,0,.8)[...,None]; c=c*(1-gy)+g*np.array([1.03,1.01,.98])*gy*1.03      # silvered by weather
    c=mix(c,(.27,.19,.13),np.clip(ss(.45,.95,K)*.8,0,1)); c=mix(c,(.17,.14,.115),np.clip(chk*.8+gap*.95,0,1)); c=mix(c,(.40,.34,.28),ss(.6,2.4,noise(38,2,60,.9,2,.35))*.35)
    for b in range(7):                                                                                     # nails, one pair per board
        yy=r.uniform(0,1)
        for uu in(.22,.78):
            q=np.hypot((X-(ed[b]+uu*w[b]/w.sum())),(Y-yy+.5)%1-.5)*S; hd=1-ss(.05,.062,q); c=mix(c,(.16,.14,.13),hd*.95); h=h-hd*.02; st=(1-ss(.05,.12,np.abs(X-(ed[b]+uu*w[b]/w.sum()))*S))*np.exp(-((Y-yy)%1)*S/.45)*(1-hd); c=mix(c,(.20,.17,.15),st*.5)
    out('timber',c*(.45+.55*ao(h,S))[...,None],h,.80-.10*H+fib*.02+gap*.1,S,1.7)

def tile():
    S=9; nx,ny=8,6; r=np.random.default_rng(9); cx=np.floor(X*nx).astype(int); jx=r.uniform(-1,1,(ny,nx)).astype(F)
    wob=noise(40,3,30,1.2)*.0006; v=(Y+wob)*ny; row0=np.floor(v).astype(int)
    off=r.uniform(-.022,.022,(ny,nx)).astype(F); f=v-row0-off[row0%ny,cx]; row=row0+np.floor(f).astype(int); f=f-np.floor(f); row%=ny; ids=row*nx+cx
    tw=rnd(ids,41,-1,1); u=(X*nx)%1-.5+tw*.012; a=np.abs(u)                                               # u=0 is the round cover tile
    R=.27; roll=np.where(a<R,np.sqrt(np.clip(1-(a/R)**2,0,1))*.30+.05,0); pan=np.where(a>=R,((.5-a)/(.5-R))**2*.055,0)
    seam=(1-ss(0,.030,np.abs(a-R)))*.05; tilt=(f-.5)*(.17+.03*tw)+rnd(ids,42,-.012,.012)
    lip=ss(.955,.995,f)*.04; h=roll+pan-seam+tilt-lip; h=np.maximum(blur(h,1.5),h-.02)
    fine=noise(43,150,900,.25); mid=noise(44,12,120,.8); low=noise(45,2,9,1.3); pit=ss(2.3,3.2,noise(46,90,300,.2)); chip=ss(.90,.985,f)*ss(1.55,1.7,noise(47,20,140,.7))
    h=h+fine*.0016+mid*.0035-pit*.012-chip*.05
    b=rnd(ids,48,.80,1.12)*(1+.03*low); c=flat((.655,.65,.645))*b[...,None]; wm=rnd(ids,49,-.022,.022)[...,None]; c=c+np.concatenate([wm,wm*.1,-wm],-1)
    c=c*(1+fine[...,None]*.02+mid[...,None]*.035); c=mix(c,(.40,.385,.36),ss(-.1,2.2,mid*.55+low*.7+(1-f)*.5)*.40)  # soot and dirt gather under the lap
    c=mix(c,(.80,.79,.765),ss(.80,.95,f)*(1-ss(.96,1,f))*.28); c=mix(c,(.55,.50,.45),chip*.7)
    li=ss(1.5,1.9,noise(50,22,160,.55)+.5*low); c=mix(c,(.72,.73,.66),li*.42)                              # pale lichen, no paint-like moss
    mo=ss(1.15,2.0,noise(51,14,200,.5)+.9*(1-ss(0,.10,np.abs(a-R)))+.7*(1-ss(0,.12,f))-.3); c=mix(c,(.32,.34,.24),mo*.45); h=h+mo*.008
    o=ao(h,S); con=1-.55*np.exp(-f/.045); out('tile',c*(.50+.50*o+np.where(a>=R,.24,0)*o)[...,None]*con[...,None],h,.60+.10*mo+.06*mid+li*.1,S,1.05)

def stone():
    S=16; dx=noise(60,3,40,1.2)*.0045; dy=noise(61,3,40,1.2)*.0045; ids,_,e=cells(62,6,9,.62,dx,dy,.5); e=e*S
    rk=np.zeros((N,N),F)
    for i in range(4): rk=np.where(ids%4==i,np.roll(noise(63,5,500,.95),(i*431,i*617),(0,1)),rk)
    cr=1-np.abs(np.clip(noise(64,6,300,.9),-1,1)); cr=ss(.95,1,cr)*ss(1.3,2.2,noise(65,3,12,1))*.6; gr=noise(66,200,900,.2)
    gxs,gys=rnd(ids,67,-1,1),rnd(ids,68,-1,1); dome=1-np.exp(-np.maximum(e,0)/.16); jw=noise(78,4,14,1)*.022; joint=1-ss(.02,.10,e+noise(69,30,300,.7)*.014-jw)
    face=noise(70,4,24,1.1)*np.where(ids%2==0,1,-1)
    h=dome*.24+rk*.030*(1-joint)+face*.02+rnd(ids,71,-.045,.045)*dome-cr*.035-joint*.14+gr*.003
    t=rnd(ids,72,.80,1.16); wm=rnd(ids,73,-.03,.035); c=flat((.60,.59,.57))*t[...,None]; c=c+np.stack([wm,wm*.35,-wm*.6],-1)
    c=c*(1+rk[...,None]*.055+gr[...,None]*.035); c=mix(c,(.42,.39,.35),ss(.3,2.2,noise(74,3,60,.9,2,.7))*.42)
    c=mix(c,(.74,.74,.68),ss(1.7,2.0,noise(75,16,200,.55)+.3*noise(76,2,6,1))*.50); c=mix(c,(.34,.31,.27),np.clip(joint*.75+cr*.45,0,1))
    mo=ss(.9,2.2,noise(77,6,160,.6)+1.3*np.exp(-np.maximum(e,0)/.13)-.55); c=mix(c,(.31,.34,.19)*np.array([1,1,1]),mo*.60); h=h+mo*(.012+gr*.006)
    out('stone',c*(.38+.62*ao(h,S))[...,None],h,.84+gr*.02+mo*.1,S,1.1)

def cobble():
    S=10; dx=noise(80,3,40,1.2)*.004; dy=noise(81,3,40,1.2)*.004; ids,_,e=cells(82,9,10,.72,dx,dy,.5); e=e*S
    rk=np.zeros((N,N),F); b=noise(83,8,600,.8)
    for i in range(4): rk=np.where(ids%4==i,np.roll(b,(i*431,i*617),(0,1)),rk)
    gr=noise(84,250,900,.2); jw=noise(85,4,20,1)*.018; joint=1-ss(.03,.13,e+noise(86,30,300,.7)*.012-jw); dome=1-np.exp(-np.maximum(e,0)/.15)
    sand=noise(87,60,900,.35); h=(dome*.15+rnd(ids,88,-.022,.022)*dome+rk*.010*(1-joint)+noise(89,3,16,1)*.012*dome)*(1-joint)+joint*(.018+sand*.008)+gr*.0016
    t=rnd(ids,90,.78,1.15); wm=rnd(ids,91,-.035,.045); c=flat((.60,.585,.56))*t[...,None]; c=c+np.stack([wm,wm*.3,-wm*.7],-1); c=c*(1+rk[...,None]*.05+gr[...,None]*.035)
    wear=ss(.02,.16,h)*ss(-.5,1.5,noise(92,2,10,1)); c=mix(c,(.72,.70,.66),wear*.16); c=mix(c,(.37,.32,.26),ss(.3,2.2,noise(93,3,40,1))*.35)
    sj=flat((.46,.40,.32))*(1+sand[...,None]*.10); c=c*(1-joint[...,None])+sj*joint[...,None]; mo=joint*ss(.6,1.7,noise(94,3,30,.9)); c=mix(c,(.29,.33,.17),mo*.7)
    out('cobble',c*(.45+.55*ao(h,S))[...,None],h,.74+joint*.2-wear*.10+gr*.02,S,1.2)

def dirt():
    S=16; low=noise(100,2,8,1.3); mid=noise(101,8,80,1.0); gr=noise(102,150,900,.25); ids,d,e=cells(103,84,84,.95,mid*.0008,gr*.0004); e=e*S
    dens=noise(104,2,14,1.0); big=rnd(ids,105); on=(big>.965-.05*ss(0,2,dens)); sz=rnd(ids,106,.35,1.0); r_=d*S; peb=np.where(on,np.sqrt(np.clip(1-(r_/(.085*sz+.02))**2,0,1)),0).astype(F)
    i2,d2,_=cells(107,210,210,.95); g2=np.where(rnd(i2,108)>.80-.12*ss(-1,2,dens),np.sqrt(np.clip(1-(d2*S/.030)**2,0,1)),0).astype(F)
    h=low*.05+mid*.014+gr*.0035+peb*.055*sz+g2*.014; c=flat((.66,.565,.455))*(1+low[...,None]*.035+mid[...,None]*.045+gr[...,None]*.04)
    c=mix(c,(.50,.41,.32),ss(.2,2.2,noise(109,3,40,1.0))*.5); c=mix(c,(.76,.68,.57),ss(.4,2.2,noise(110,2,30,1.0))*.35)
    pt=rnd(ids,111,.75,1.2); pc=flat((.60,.58,.54))*pt[...,None]*(1+gr[...,None]*.03); m=np.clip(peb*4,0,1)[...,None]; c=c*(1-m)+pc*m
    c=c*(1+(np.clip(g2*3,0,1)*(rnd(i2,112,-.18,.16)))[...,None]); out('dirt',c*(.5+.5*ao(h,S))[...,None],h,.92+gr*.02-peb*.12,S,1.3)

def cliff():
    S=44; w1=noise(120,2,10,1.2); w2=noise(121,6,120,1.0); h=noise(122,2,8,1.3)*.45; cr=np.zeros((N,N),F); tone=np.zeros((N,N),F)
    for sd,nx,ny,am,tl in((123,5,11,1.05,.55),(124,13,28,.42,.45),(125,34,66,.15,.35)):
        i,e,lx,ly=local(sd,nx,ny,.95,w1*.012+w2*.004,w1*.010+w2*.003,.5); f=rnd(i,sd+10,-.5,.5)*am+(lx*rnd(i,sd+20,-1,1)+ly*rnd(i,sd+30,-.5,1.3))*S*tl; h=h+f; tone+=rnd(i,sd+40,-1,1)*.4
        k_=(1-ss(0,.10*am+.05,e*S+noise(sd+50,40,400,.6)*.02))*ss(-.4,1.0,noise(sd+60,3,20,1)); cr=np.maximum(cr,k_*am**.5); h=h-k_*.30*am
    h=blur(h,1.2); fr=noise(180,12,700,.95); gr=noise(181,250,900,.2); h=h+fr*.055+gr*.008; lay=noise(182,3,60,.9,.35,3.0)
    c=flat((.585,.555,.52))*(1+tone[...,None]*.075+fr[...,None]*.045+gr[...,None]*.035+lay[...,None]*.045); c=mix(c,(.56,.44,.34),ss(.2,2.2,noise(183,2,24,1,.6,1.6))*.40)
    c=mix(c,(.33,.31,.29),ss(.5,2.3,noise(184,3,60,.9,3,.45))*.50); c=mix(c,(.76,.74,.69),ss(1.0,2.2,noise(185,8,160,.6))*.35); c=mix(c,(.17,.155,.14),np.clip(cr,0,1)*.65)
    out('cliff',c*(.42+.58*np.exp(-1.1*np.clip((blur(h,1.2/S*N)-h)/1.1,0,1.3))*ao(h*.35,S))[...,None],h,.88+gr*.02,S,.85)

def crag():
    """big steep rock faces, 80 studs per tile: tall uneven blocks, slanted joints, smooth planes, few fine cracks; no even layers"""
    S=80; w1=noise(320,2,9,1.3); w2=noise(321,5,90,1.0); h=noise(322,1.5,7,1.4)*.9; cr=np.zeros((N,N),F); tone=np.zeros((N,N),F)
    for sd,nx,ny,am,tl,sh in((323,6,4,1.7,.42,.16),(324,13,10,.7,.36,-.10),(325,31,27,.22,.30,.05)):
        i,e,lx,ly=local(sd,nx,ny,1.0,w1*.022+w2*.004+sh*np.sin(2*np.pi*Y)*.5,w1*.018+w2*.004+.10*np.sin(2*np.pi*X+1)*(sd==323)); f=rnd(i,sd+10,-.5,.5)*am+(lx*rnd(i,sd+20,-1.2,1.2)+ly*rnd(i,sd+30,-.3,1.0))*S*tl*.5; h=h+f; tone+=rnd(i,sd+40,-1,1)*(.5 if sd==323 else .3)
        k_=(1-ss(0,.10*am+.07,e*S+noise(sd+50,40,400,.6)*.03))*ss(-.1,1.1,noise(sd+60,3,20,1)); cr=np.maximum(cr,k_*min(1,am)**.6*.8); h=h-k_*.35*am
    h=blur(h,1.6); fr=noise(380,10,700,.95); gr=noise(381,250,900,.2); h=h+fr*.07+gr*.008
    c=flat((.575,.55,.52))*(1+tone[...,None]*.075+fr[...,None]*.05+gr[...,None]*.035); c=mix(c,(.55,.45,.36),ss(.3,2.2,noise(383,2,20,1.1))*.38)
    c=mix(c,(.36,.34,.32),ss(.6,2.4,noise(384,2,50,.9,3,.5))*.35); c=mix(c,(.74,.72,.67),ss(1.0,2.2,noise(385,8,160,.6))*.32); c=mix(c,(.19,.17,.155),np.clip(cr,0,1)*.55)
    out('crag',c*(.46+.54*np.exp(-1.0*np.clip((blur(h,1.6/S*N)-h)/1.5,0,1.3))*ao(h*.28,S))[...,None],h,.88+gr*.02,S,.85)

def bark():
    S=16; w1=noise(200,2,12,1.2); w2=noise(201,8,120,1.0); i,e,lx,ly=local(202,19,2,.98,w1*.016+w2*.004,w1*.05+w2*.01,.5); e=e*S
    i2,e2,_,_=local(203,40,9,.95,w1*.016+w2*.003,w1*.05+w2*.006,.5); e2=e2*S; pl=1-np.exp(-np.maximum(e,0)/.13); fur=1-ss(.02,.17,e+w2*.02); fib=noise(204,40,900,.45,1,.12); fr=noise(205,20,500,.7,1.6,.7); gr=noise(206,200,900,.2)
    h=pl*.24+rnd(i,207,-.05,.05)*pl-(1-ss(0,.06,e2))*.05*pl+fr*.018+fib*.011+gr*.002; t=rnd(i,208,.84,1.14)*(1+.10*rnd(i2,209,-1,1))
    c=flat((.52,.435,.355))*t[...,None]*(1+fr[...,None]*.07+fib[...,None]*.06); c=mix(c,(.60,.565,.51),ss(.0,2.0,noise(210,4,80,.8))*.45); c=mix(c,(.15,.115,.09),fur*.72)
    mo=ss(1.1,2.2,noise(211,5,140,.7)+.35*fur); c=mix(c,(.33,.36,.20),mo*.5); out('bark',c*(.40+.60*ao(h,S))[...,None],h,.92-fr*.01,S,1.1)

def linen():
    S=4; n=150; w1=noise(220,3,30,1.0)*.0006; w2=noise(221,3,30,1.0)*.0006; tx=np.sin(np.pi*n*(X+w1)); ty=np.sin(np.pi*n*(Y+w2)); ch=((np.floor(n*(X+w1))+np.floor(n*(Y+w2)))%2)
    slub=noise(222,3,300,.4,.05,1)*.5+noise(223,3,300,.4,1,.05)*.5; th=np.where(ch>0,np.abs(tx)**.6,np.abs(ty)**.6); fold=noise(224,2,8,1.3,2.2,.35)
    h=th*.0045+slub*.0022+fold*.035; c=flat((.80,.785,.755))*(1+(th-.7)[...,None]*.07+slub[...,None]*.035+fold[...,None]*.03); c=mix(c,(.60,.55,.47),ss(.5,2.3,noise(225,2,30,1))*.30)
    out('linen',c,h,.93-th*.04,S,.8)

def leaf():
    # twig cluster with an alpha edge: many small veined leaves in depth layers
    import math,random
    from PIL import ImageDraw,ImageFilter
    random.seed(11); S=2048; canvas=Image.new('RGBA',(S,S),(38,48,22,0)); tw=[(random.uniform(0,6.283),random.uniform(.80,1.0)) for _ in range(52)]
    for lay in range(4):
        L=Image.new('RGBA',(S,S),(38,48,22,0)); d=ImageDraw.Draw(L); lit=.48+.19*lay
        for a0,r0 in tw:
            a0+=lay*.37+random.uniform(-.1,.1); R=S/2*r0*(1-.075*lay); p=(S/2,S/2); cur=random.uniform(-.5,.5); m=22
            for i in range(1,m+1):
                t=i/m; q=a0+cur*t; x=S/2+math.cos(q)*R*t*.95; y=S/2+math.sin(q)*R*t*.95; d.line([p,(x,y)],fill=(int(72*lit),int(56*lit),int(40*lit),255),width=int(9*(1-t)+3)); p=(x,y)
                for sd in(-1,1):
                    a=q+sd*random.uniform(.45,1.2); l=random.uniform(50,92)*(1-.25*t); w=l*random.uniform(.20,.27); sh=lit*(.72+.34*t)*random.uniform(.78,1.2); hue=random.random(); b=(84+30*hue,120+8*hue,56-6*hue) if random.random()>.05 else (150,128,58)
                    c=[max(0,min(255,int(v*sh))) for v in b]; dx,dy=math.cos(a),math.sin(a); P=lambda u,s:(x+dx*l*u-dy*w*s,y+dy*l*u+dx*w*s); pr=[(0,.04),(.12,.5),(.32,.96),(.52,.94),(.74,.6),(.9,.22),(1,0)]
                    d.polygon([P(u,s) for u,s in pr]+[P(0,0)],fill=tuple(c)+(255,)); d.polygon([P(u,-s) for u,s in pr]+[P(0,0)],fill=tuple(int(v*.76) for v in c)+(255,)); v=tuple(min(255,int(z*1.28)) for z in c)+(255,); d.line([P(0,0),P(.96,0)],fill=v,width=3)
                    for u in(.25,.42,.6): d.line([P(u,0),P(u+.16,.62*(1-u*.6))],fill=tuple(min(255,int(z*1.12)) for z in c)+(255,),width=1); d.line([P(u,0),P(u+.16,-.62*(1-u*.6))],fill=tuple(int(z*.88) for z in c)+(255,),width=1)
        sh_=L.split()[3].filter(ImageFilter.GaussianBlur(16)); dk=Image.new('RGBA',(S,S),(10,14,6,255)); al=np.asarray(canvas.split()[3]).astype(float)/255*np.asarray(sh_).astype(float)*.62; canvas=Image.composite(dk,canvas,Image.fromarray(al.astype('uint8'))) if lay else canvas
        A=np.asarray(canvas).copy(); 
        if lay: A[...,3]=np.where(np.asarray(canvas)[...,3]>0,A[...,3],0); canvas=Image.fromarray(A)
        canvas.alpha_composite(L)
    a=np.asarray(canvas.resize((1024,1024),Image.LANCZOS)).astype(float); al=a[...,3:]/255; rgb=np.where(al>.03,a[...,:3],(52,64,30)); gr=np.random.default_rng(2).normal(size=(1024,1024,1))*3; Image.fromarray(np.concatenate([rgb*1.12+gr,np.where(al>.45,255,al*255*1.3)],-1).clip(0,255).astype('uint8')).save(O+'leaf_color.png'); print('leaf mean',(rgb*(al>.5)).sum((0,1))/(al>.5).sum())

ALL=dict(linen=linen,cobble=cobble,dirt=dirt,cliff=cliff,crag=crag,bark=bark,plaster=plaster,timber=timber,tile=tile,stone=stone)
if __name__=='__main__':
    names=sys.argv[1:] or list(ALL); names=[] if names==['sheet'] else names
    for n in names: globals()[n]()
    if 'leaf' in sys.argv: sys.exit()
    # lit preview: sun from the upper left, tinted like Leaf
    T=dict(plaster=(.95,.88,.76),timber=(.52,.38,.28),tile=(.34,.52,.62),stone=(.80,.79,.76),cobble=(1,.98,.94),cliff=(.9,.88,.86),crag=(.9,.88,.86),bark=(.8,.75,.7)); done=[n for n in ALL if os.path.exists(f'{O}{n}_color.png')]
    sh=Image.new('RGB',(1024*2,1024*((len(done)+1)//2)))
    L=np.array([-.55,.6,.58]); L/=np.linalg.norm(L); V=np.array([0,0,1.]); Hf=(L+V)/np.linalg.norm(L+V)
    for i,n in enumerate(done):
        rd=lambda s:np.asarray(Image.open(f'{O}{n}_{s}.png').convert('RGB')).astype(F)/255
        c=(rd('color')*np.array(T.get(n,(1,1,1))))**2.2; nn=rd('normal')*2-1; g=rd('roughness')[...,:1]; d=np.clip(nn@L,0,1)[...,None]; sp=np.clip(nn@Hf,0,1)[...,None]**(2/np.maximum(g,.1)**4)*(1-g)*.35
        im=np.clip((c*(d*np.array([2.1,1.95,1.7])+np.array([.42,.47,.56]))+sp),0,1)**(1/2.2); sh.paste(Image.fromarray((im*255).astype('uint8')),(i%2*1024,i//2*1024))
    sh.save(O+'_sheet.jpg',quality=90)
