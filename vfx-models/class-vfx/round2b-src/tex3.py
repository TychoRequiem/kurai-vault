"""Sheets in the look of the game: village materials for solid things, painted wet ink with volume for the energy. python tex3.py <skill>"""
import sys
from rtex2b import *
from scipy.ndimage import map_coordinates,zoom
G=os.path.abspath(HERE+"/../../.."); MAT=G+"/world-art/materials/"
def mat(n,k): return np.asarray(Image.open(f"{MAT}{n}/{n}_{k}.png").convert("RGB"),float)/255
def savec(sk,name,rgb,al=None,data=False):
    a=np.clip(rgb*255,0,255).astype(np.uint8); im=Image.fromarray(np.dstack([a,np.clip(al*255,0,255).astype(np.uint8)]) if al is not None else a); assert im.width==im.height<=1024; im.save(f"{folder(sk)}/{name}.png"); print(name,im.size)
def fbm(w,h,s,seed,o=5,gain=.5,ax=1.):
    """soft cloud noise 0..1, tiles; s = lumps across, ax = stretch along x"""
    r=np.random.default_rng(seed); t=np.zeros((h,w)); a=1; n=0; y,x=np.mgrid[0:h,0:w]
    for i in range(o):
        m=max(2,int(round(s*2**i))); mx=max(2,int(round(m/ax*w/h))) if w!=h or ax!=1 else m; g=r.random((m,mx)); t+=a*map_coordinates(g,[y/h*m,x/w*mx],order=3,mode="grid-wrap"); n+=a; a*=gain
    t/=n; return np.clip((t-t.mean())/(t.std()*4)+.5,0,1)
def normal(H,k=6.):
    gy,gx=np.gradient(H); n=np.dstack([-gx*k,gy*k,np.ones_like(H)]); return n/np.linalg.norm(n,axis=2,keepdims=True)
def wet(H,al,k=26.,base=.10,seed=3):
    """painted wet ink: dark body, soft light from the upper left, a crisp sheen on ridges, paler torn rim. -> grey"""
    n=normal(blur(H,1.2),k); L=np.array([-.45,.62,.64]); d=np.clip(n@L,0,1); hv=np.array([-.30,.45,.84]); sp=np.clip(n@(hv/np.linalg.norm(hv)),0,1)**26; flat_=np.clip(n[...,2],0,1)
    d0=L[2]; g=base+.34*np.clip(d-d0,0,1)/(1-d0)+.55*ss(sp,.35,.95)*(1-ss(flat_,.965,.998)); ed=edt(al>.4); g+=.62*np.exp(-((ed-3.)/2.4)**2)*(al>.4)*(.35+.65*ss(noise(H.shape[1],H.shape[0],1.2,1.2,seed+5),.35,.65)); g*=1-.35*np.clip(d0-d,0,1)
    return np.clip(g*(1+.10*(noise(H.shape[1],H.shape[0],1.5,1.5,seed)-.5)),0,1)
def nrm(n,al): return np.dstack([(n*.5+.5)*al[...,None]+np.array([.5,.5,1.])*(1-al[...,None])])
# ---------------------------------------------------------------- shared energy sheets
def ink_rows(sk,seed=5,name="ink"):
    """ink that runs along u (0 tail .. 1 head): 4 rows: shooting out, full and heavy, thinning, last threads and drops. + normal map"""
    W,H=1024,256; r=np.random.default_rng(seed); y,x=np.mgrid[0:H,0:W]; u=x/W; v=(y-H/2)/(H/2); RG=[];RN=[]; wv=fbm(W,H,2,seed,3,.5,2.)-.5
    for k in range(4):
        F=np.zeros((H,W));
        for i in range(13):       # strands that cross each other
            a0=[.30,.0,.02,.05][k]+r.uniform(0,[.35,.12,.22,.30][k]); a1=1-r.uniform(.015,[.06,.10,.30,.45][k]); o=r.uniform(-.42,.42); w=r.uniform(.05,.17)*[.8,1.15,.62,.34][k]; f=np.clip((u-a0)/(a1-a0),0,1); c=o*(1-.55*f**2)+.16*np.sin(u*r.uniform(4,9)+r.uniform(0,6))*(1-f*.6)+wv*.35
            wd=w*np.clip(f*5,0,1)**.7*np.clip((1-f)*7,0,1)**.5*(1+.5*np.sin(u*r.uniform(18,40)+i)*(k>=1)*.5)*((u>a0)&(u<a1)); F=np.maximum(F,np.where(wd>1e-3,1-((v-c)/np.maximum(wd,1e-3))**2,0)*np.sqrt(np.maximum(wd,0)/.17))
        if k<2:                   # one heavy body with a round head
            b=[.55,1.][k]; f=np.clip((u-(.35 if k==0 else .06))/(.955-(.35 if k==0 else .06)),0,1); wd=.46*b*f**.55*np.clip((1-f)*9,0,1)**.5*(1+.22*(fbm(W,H,3,seed+k,3,.5,2.)-.5)); F=np.maximum(F,np.where(wd>.01,1-(np.abs(v-wv*.35)/np.maximum(wd,.01))**2.2,0)*(.75+.25*f))
        for i in range([26,16,34,46][k]):     # drops round it
            px,py,q=r.uniform(.12,.985)*W,H/2+r.normal(0,.30)*H/2*1.3,r.uniform(2,[8,8,7,9][k]);
            if 14<py<H-14: d=np.hypot((x-px)/1.7,y-py)/q; F=np.maximum(F,(1-d*d)*.42)
        F=F+.10*(fbm(W,H,7,seed+9+k,4,.55,2.5)-.5)*(F>.0);
        if k>=2: F-=[0,0,.16,.30][k]*ss(fbm(W,H,5,seed+30+k,4,.55,2.),.42,.62)
        al=margin(ss(F,.03,.09),5); h=np.sqrt(np.clip(F,0,1))*46+3.*fbm(W,H,6,seed+50,3,.5,3.); g=wet(h,al,.55); RG.append(rgba(g,al)); RN.append(nrm(normal(blur(h,1.5),.35),al))
    save(sk,name,np.concatenate(RG,0)); savec(sk,name+"_normal",np.concatenate(RN,0))
def ink_pool(sk,seed=9,name="pool"):
    """ink on the ground from above, 2x2: splash, full pool with fingers, drawing back, dried stains"""
    N=512; x,y=xy(N); r_=np.hypot(x,y); th=np.arctan2(y,x); r=np.random.default_rng(seed); G4=[];N4=[]
    for k in range(4):
        n1=fbm(N,N,3,seed+k,5,.55); R=[.42,.62,.52,.44][k]; F=np.zeros((N,N))+(1-(r_/(R*(1+.95*(n1-.5))))**2.4)
        for i in range([20,15,11,14][k]):         # fingers with a drop at the end
            a=r.uniform(0,6.28); L=R+r.uniform(.02,[.42,.30,.24,.30][k])**1.; w=r.uniform(.035,.12)*[1.1,1.,.8,.6][k]; q=x*math.cos(a)+y*math.sin(a); p=-x*math.sin(a)+y*math.cos(a)+.05*np.sin(q*7+i); f=np.clip(q/L,0,1); wd=w*(1.5-1.42*f**.8)*(q>0)*(q<L); F=np.maximum(F,np.where(wd>1e-3,1-(p/np.maximum(wd,1e-3))**2,0)*.42); d=np.hypot((q-L-.05*(i%3))/1.5,p)/(.012+.026*(i%4)/3); F=np.maximum(F,(1-d*d)*.45)
        if k>=2: F-=[0,0,.55,1.05][k]*ss(fbm(N,N,5,seed+20+k,5,.6),.36,.60)
        al=framed(ss(F,.03,.10)*(r_<.985),5); h=np.sqrt(np.clip(F,0,1))**.8*42+5*fbm(N,N,4,seed+40,4,.5); g=wet(h,al,.50,base=.09); G4.append((g*(.8 if k==3 else 1.),al*([1,1,.96,.72][k]))); N4.append(nrm(normal(blur(h,1.5),.32),al))
    save(sk,name,quad_sheet(G4)); savec(sk,name+"_normal",np.concatenate([np.concatenate(N4[:2],1),np.concatenate(N4[2:],1)],0))
def smoke(sk):
    a=np.asarray(Image.open(G+"/vfx-textures/rvfx/smoke_burst.png").convert("RGBA"),float)/255; al=a[...,3]; g=blur(a[...,0]*al,1.6)/np.maximum(blur(al,1.6),1e-3); save(sk,"smoke",rgba(.44+.56*np.clip(g,0,1)**.8,al**1.15))       # own sheet of 2026-12-23 (4x4), softer shadows
def flakes(sk,name="flake"):
    """2x2 particles: curled scraps of burning paper, pale inside, dark rim"""
    N=128; out=[]
    for k in range(4):
        r=np.random.default_rng(k+70); x,y=xy(N); th=np.arctan2(y,x); R=.55+.16*np.sin(th*2+k)+.10*np.sin(th*5+k*2)+.25*(fbm(N,N,4,k,3)-.5); d=R-np.hypot(x*(1.+.4*(k%2)),y*1.25); al=ss(d,0,.05); g=.30+.70*ss(d,.05,.22)-.25*ss(np.sin(x*5+y*3+k),.2,.9); out.append((np.clip(g,0,1),framed(al,2)))
    save(sk,name,quad_sheet(out))
# ---------------------------------------------------------------- paper door
def paper_door():
    sk="paper_door"; N=1024; ink_rows(sk); ink_pool(sk); smoke(sk); flakes(sk)
    # door atlas, 128 px a stud. x 0-384 posts, 384-640 beams (both long side up), 640-1024: roof tiles (top half), cord and iron (below)
    A=np.zeros((N,N,3)); B=np.zeros((N,N,3));
    for k,D in(("color",A),("normal",B)):
        t=mat("old_timber",k); c=mat("clay_tiles",k); i=mat("dark_iron",k); D[:,:384]=t[:,0:384]; D[:,384:640]=t[:,560:816]; D[:512,640:]=np.asarray(Image.fromarray((c[:512,:512]*255).astype(np.uint8)).resize((384,512)),float)/255; D[640:1024,832:]=i[:384,:192]
    g=A[:,:640].mean(2,keepdims=True); A[:,:640]=np.clip((A[:,:640]*.8+g*.2)*np.array([1.10,.80,.68])*(.80+.5*(g-.3)),0,1); t=A[:512,640:]; q=t.mean(2,keepdims=True); A[:512,640:]=np.clip(q*np.array([.95,.38,.28])*(.85+.4*q),0,1)
    y,x=np.mgrid[0:N,0:N]; m=(x>=640)&(x<832)&(y>=512); u=(y-512)/64.; v=(x-640)/192.; tw=(u*1.5+v)%1; d=np.abs(tw-.5); cg=(.45+.55*ss(.5-d,.03,.18))*(.82+.36*noise(N,N,9,9,4)); st=cg[...,None]*np.array([.60,.085,.055]); A[m]=st[m]; h=np.sqrt(np.clip(.25-(tw-.5)**2,0,1))*30; n=normal(h,.5); B[m]=(n*.5+.5)[m]
    m=(x>=832)&(y>=512)&(y<640); A[m]=(np.array([.80,.72,.56])*(.9+.2*noise(N,N,3,3,8))[...,None])[m]; B[m]=(.5,.5,1.)       # plain torn-paper strip
    savec(sk,"door_color",A); savec(sk,"door_normal",B)
    # panels: paper and lattice of the village, a wooden foot board, and half of a red diamond-shaped latch on each. 4 burn stages; row 1 left, row 2 right
    P=mat("paper_screen","color"); T=mat("old_timber","color"); w,h=512,1024; cells=[];em=[]
    for side in(0,1):
        p=np.asarray(Image.fromarray((P[14:690,12:512]*255).astype(np.uint8)).resize((w,800),Image.LANCZOS),float)/255; c=np.zeros((h,w,3)); c[:800]=np.clip(p*np.array([1.12,1.10,1.06]),0,1); bd=np.asarray(Image.fromarray((T[200:424,40:552]*255).astype(np.uint8)).resize((w,h-800)),float)/255; c[800:]=np.clip(bd*np.array([.95,.68,.58]),0,1)
        fr=np.zeros((h,w)); fr[:,:34]=fr[:,-34:]=1; fr[:30]=fr[-34:]=1; fr[790:822]=1; wd=np.asarray(Image.fromarray((T[:,100:612]*255).astype(np.uint8)),float)/255*np.array([.86,.60,.50]); c=np.where(fr[...,None]>0,wd,c)
        yy,xx=np.mgrid[0:h,0:w]; di=edt(1-fr); c*=(.62+.38*ss(di,0,16)+(fr>0)*.38)[...,None].clip(0,1)       # soft shade next to the frame
        # the ring: centre on the seam between the panels, radius 1.32 studs; a bar through it that only lines up when the door is shut
        px=5.27*w/ (2.7*w/2.7)/w if False else 0; sx=2.7/w; sy=6.3/h; X=(xx*sx)-(2.7 if side==0 else 0); Y=(yy-430)*sy; R=np.hypot(X,Y); an=np.arctan2(Y,X); nz=noise(w,h,2.,3.,40+side); br=noise(w,h,.7,9.,7)
        W_=.29*(1+.30*np.sin(an*1.5+.6))*(.8+.5*nz); Dm=np.abs(X)*1.12+np.abs(Y)*.86+.05*np.sin(an*4+1); ring=ss(W_*.95-np.abs(Dm-1.52),0,.03)*(1-.75*ss(br,.60,.72)); tail=ss(.62+.14*(nz-.5)-Dm,0,.04)*(1-.55*ss(br,.62,.74)); mk=np.maximum(ring,tail)*(1-fr*.22); c=c*(1-mk[...,None]*.94)+np.array([.62,.055,.035])*mk[...,None]*.94*(.8+.4*nz[...,None])
        f=np.clip(np.abs(R-1.32)/3.6,0,1)*.62+.48*fbm(w,h,5,80+side,5,.6)+.10*fr; f=(f-f.min())/(f.max()-f.min())
        cells=[];em=[]
        for k in range(8):      # whole, then the fire eats outwards: ash edge, yellow core, orange, red, char
            cut=[-.5,.14,.24,.33,.42,.51,.61,.73][k]; hot=ss(fbm(w,h,8,300+k+9*side,4,.6),.28,.70); d=(f-cut)/(.55+.9*hot); al=ss(f,cut,cut+.008); q=c
            if k:
                ch=1-ss(d,.05,.21); q=q*(1-.94*ch[...,None])
                red=1-ss(d,.050,.085); ora=1-ss(d,.030,.052); yel=ss(d,.002,.012)*(1-ss(d,.018,.034)); w_=(.30+.70*hot)*al
                for m_,cc in((red,(.72,.055,.015)),(ora,(1.,.27,.03)),(yel,(1.,.80,.28))): q=q*(1-(m_*w_)[...,None])+np.array(cc)*(m_*w_)[...,None]
                em.append(np.clip((.30*red+.40*ora+.60*yel)*w_,0,1))
            else: em.append(mk*.35)
            cells.append(np.dstack([q,al if k else np.ones((h,w))]))
        sm=lambda a:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((256,512),Image.LANCZOS),float)/255
        S=np.concatenate([np.concatenate([sm(q) for q in cells[i:i+4]],1) for i in(0,4)],0); nm="panel"+"LR"[side]; savec(sk,nm,S[...,:3],S[...,3]); e=np.concatenate([np.concatenate([sm(q) for q in em[i:i+4]],1) for i in(0,4)],0); savec(sk,nm+"_glow",np.dstack([e]*3))
    # behind the door: ink that turns slowly inwards, painted with depth
    x,y=xy(N); r=np.hypot(x*1.05,y); th=np.arctan2(y,x); sw=th+2.4*np.log(r+.12); warp=fbm(N,N,3,5,5,.55); a=(sw/(2*PI)*3+warp*.9); q=.5+.5*np.sin(a*2*PI);  fine=map_coordinates(fbm(N,N,6,8,6,.62),[(np.log(r+.08)*150)%N,(sw/(2*PI)*N*2)%N],order=1,mode="grid-wrap")
    H=(q*.7+fine*.75)*26; n=normal(blur(H,2.),.6); li=np.clip(n@np.array([-.40,.60,.69]),0,1); g=.030+.10*li**2.2*ss(r,.06,.75)+(.34+.55*fine)*ss(fine*q,.24,.95)**1.4*1.5*ss(r,.10,.5)+.35*ss(n[...,1],.40,.80)*ss(r,.15,.6); g*=.40+.60*ss(r,.05,.9); save(sk,"void",rgba(np.clip(g,0,1),np.ones((N,N))))
    N=256; x,y=xy(N); d=np.maximum(np.abs(x)*1.9,np.abs(y)*.95); core=1-ss(d,.40,.52); halo=np.exp(-(np.hypot(x*1.5,y)/.42)**2)*.75; save(sk,"far",rgba(np.clip(.35+core,0,1),framed(np.clip(core+halo*(1-ss(np.hypot(x,y),.7,.98)),0,1),3)))
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
