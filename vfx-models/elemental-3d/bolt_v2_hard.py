# THUNDERBOLT v2, second idea: hard light, nothing burns, nothing swirls. python bolt_v2_hard.py [col foot arcs hand dust]   (12 pictures in all)
# col: 8 upright beam pictures: leadA leadB, hitA hitB hitC, bitA bitB bitC. foot, arcs, hand, dust: one 4x4 strip each
import sys
from bolt_v2 import *
STEP=.03                                                                # seconds per picture of foot and arcs: both flash together
ON=(1.,1.,.92,.8,.8,.6,0.,.62,.42,0.,.44,.24,0.,.27,0.,0.)               # on for one or two pictures, off again, weaker each time
SET=(0,0,1,1,2,2,2,3,3,3,4,4,4,5,5,5)                                   # which places: new ones every two or three pictures

def light(C,seed,pp,vein=.0,wide=9,halo=.12,lie=3.):
    """white core, electric body, a deep blue glow of one or two pixels that is gone before the core. No line round it"""
    h,w=C.shape; c=C
    if vein: c=C*(1-vein*np.clip(fbm(h,w,pp*lie,pp*.30,seed,4,.6),0,1.3))
    col=EDGE+(BODY-EDGE)*ss(.06,.30,c)[...,None]; col=col+(PALE-col)*ss(.40,.62,c)[...,None]; col=col+(CORE-col)*ss(.56,.80,c)[...,None]
    near=cv2.GaussianBlur(C,(0,0),pp*.07); far=cv2.GaussianBlur(C,(0,0),wide*pp/40.); a=ss(.04,.42,C); g=np.clip(near*.85,0,.6)+np.clip(far*halo*2,0,.22); g=np.clip(g,0,.66)*(1-a); A=a+g
    gc=EDGE+(BODY-EDGE)*ss(.05,.5,near)[...,None]; return np.dstack([np.where(A[...,None]>.003,(col*a[...,None]+gc*g[...,None])/np.maximum(A,1e-4)[...,None],EDGE),A]).astype('f4')
def straight_twig(p,f,L,q,w,amp=1.,fork=2):
    """thin side branch: a few straight stretches, tapering to nothing"""
    n=q.integers(3,6); K=[np.asarray(p,float)]
    for i in range(n): K.append(K[-1]+np.array([np.cos(f),np.sin(f)])*L/n*q.uniform(.6,1.4)); f+=q.uniform(-.42,.42)
    K=np.array(K); t=np.linspace(0,1,len(K)); F=[(K,w*(1-t)+.01,amp*(1-.45*t))]
    if fork:
        for _ in range(q.integers(1,3)): j=int(q.integers(1,len(K)-1)); F+=straight_twig(K[j],f+q.choice([-1,1])*q.uniform(.35,.8),L*q.uniform(.25,.5),q,w*(1-t[j])*.7,amp*.9,fork-1)
    return F
def rough(Z,q,step=.16,amp=.05):
    """fine kinks on a coarse line"""
    S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Z,axis=0),axis=1))]; n=max(6,int(S[-1]/step)); s=np.sort(np.r_[0,S[-1],q.uniform(0,S[-1],n)]); X=np.stack([np.interp(s,S,Z[:,0]),np.interp(s,S,Z[:,1])],1); X[1:-1]+=q.normal(0,amp,(len(X)-2,2)); return X
def rich(Z,w,q,hairs=2,ends=True,lo=-.9,hi=.45,off=1.,thin=0.):
    """one hard channel: main line that swells and pinches to a thread, with thread-thin companions that cross it, leave it and come back"""
    n=len(Z); t=np.linspace(0,1,n); L=np.linalg.norm(np.diff(Z,axis=0),axis=1).sum(); e=np.minimum(1,np.minimum(t,1-t)*7+.10)*(1-thin*t) if ends else 1.
    W=w*np.exp(along(n,q,max(4,L/1.1),lo,hi)+along(n,q,max(5,L/.35),-.25,.2))*e; F=[(Z,W+.012,np.ones(n))]; d=np.gradient(Z,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; N=np.stack([-d[:,1],d[:,0]],1)
    for _ in range(hairs):
        o=along(n,q,max(4,L/.9),-1,1)*(w*.95+.10)*off*np.minimum(1,np.minimum(t,1-t)*6); a=along(n,q,max(4,L/1.6),.25,1.); F.append((Z+N*o[:,None],np.full(n,w*.13+.025)*e,a))
    return F
def stroke(a,b,q,w,jag,first,lo,hi,twigs,reach,second=.45,apart=.5):
    P=rough(walk(a,b,q,jag,7,first),q,.30,.05); n=len(P); W=np.full(n,w); F=rich(P,w,q,int(second),False,lo,hi,apart)
    for _ in range(twigs):
        j=int(q.uniform(.04,.96)*(n-1)); s=q.choice([-1,1]); F+=straight_twig(P[j],-np.pi/2+s*q.uniform(.45,1.15),reach*q.uniform(.25,1.)**1.3,q,max(.07,min(.24,W[j]*.34)))
    return P,W,F
def column(F,seed,vein=0.):
    C,_=raster(F,int(CH*PP),int(CW*PP),PP,-CW/2,CH); return fit(light(C,seed,PP,vein))
def cols():
    D={}; r=np.random.default_rng(5); P=rough(walk((1.6,66),(0,.9),r,.15,7,.4),r,.3,.05); n=len(P)
    for k,(e,old) in enumerate(((.80,.42),(1.,.80))):
        i0,i1=int(n*old),int(n*e); s=np.arange(i1); q=np.random.default_rng(50+k); F=[(P[:i1],np.where(s<i0,.09,.17)*np.exp(along(i1,q,24,-.3,.3)),np.where(s<i0,.62,1.))]
        for _ in range(8): j=int(q.uniform(i0+.3*(i1-i0),i1-2)); F+=straight_twig(P[j],-np.pi/2+q.uniform(-1.,1.),q.uniform(1.8,5.5),q,.11)
        for _ in range(6): j=int(q.uniform(.90,.995)*i1); F+=straight_twig(P[j],-np.pi/2+q.uniform(-.9,.9),q.uniform(1.5,4.8),q,.13)
        for _ in range(4): j=int(q.uniform(0,i0)); F+=straight_twig(P[j],-np.pi/2+q.uniform(-1.,1.),q.uniform(1.,3.5),q,.06,.6,1)
        D["leadA" if k==0 else "leadB"]=column(F,60+k)
    q=np.random.default_rng(17); D["hitA"]=column(stroke((.8,66),(0,0),q,1.25,.075,.30,-.95,.50,13,6.5,4,.9)[2],1,.42)
    q=np.random.default_rng(50); D["hitB"]=column(stroke((-1.2,66),(0,0),q,.55,.135,.36,-1.2,.45,18,7.,3,1.2)[2],2,.34)
    q=np.random.default_rng(37); P,W,F=stroke((1.,66),(0,0),q,.30,.14,.36,-1.1,.5,8,4.5,1,1.); D["hitC"]=column(F,3,.25)
    # break-up of hitC: straight pieces and beads on its own line. They keep their place, shrink towards their own middle, go out one by one
    Fw=F[0][1]; S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; at=lambda s:np.array([np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1])]); B=[]; s=0.
    # placed by hand, uneven: height of the lower end, length, seconds it stands (studs above the ground)
    for y0,l,life in ((.4,4.6,.13),(5.6,1.7,.06),(10.2,5.2,.115),(16.1,2.1,.075),(25.5,3.6,.10),(38.,2.4,.07),(52.,3.,.06)): B.append((float(np.interp(-(y0+l),-P[:,1],S)),float(np.interp(-y0,-P[:,1],S)-np.interp(-(y0+l),-P[:,1],S)),life,q.uniform(.95,1.3)))
    for name,t in (("bitA",.014),("bitB",.052),("bitC",.092)):
        F=[]
        for s0,l,life,g in B:
            u=t/life
            if u>=1: continue
            m,hl=s0+l/2,l/2*(1-u)**.45; v=np.linspace(m-hl,m+hl,max(5,int(hl/.16))); K=np.stack([np.interp(v,S,P[:,0]),np.interp(v,S,P[:,1])],1); K[1:-1]+=q.normal(0,.075,(len(v)-2,2)); y=np.linspace(0,1,len(v)); e=np.minimum(1,np.minimum(y*q.uniform(1.5,8),(1-y)*q.uniform(1.5,8))+.06)*np.exp(q.normal(0,.28,len(v))); F.append((K,np.maximum(np.interp(v,S,Fw)*g*.85,.09)*(1-u*.7)*e+.02,np.full(len(v),1.-.55*u)))
        D[name]=column(F,4)
    for k,s in D.items(): np.save(os.path.join(OUT,k+".npy"),s.astype('f2'))
    return D
def cell(F,Wd,cx,cy,seed,pp=40,px=256,vein=.28):
    n=int(Wd*pp)
    if not F: return np.zeros((px,px,4),'f4')
    C,_=raster(F,n,n,pp,cx-Wd/2,cy+Wd/2); s=light(C,seed,pp,vein,lie=.36); p=cv2.resize(np.dstack([s[...,:3]*s[...,3:],s[...,3:]]),(px,px),interpolation=cv2.INTER_AREA); a=p[...,3:]
    x=np.linspace(0,1,px); e=np.clip(np.minimum(x,1-x)/.03,0,1); return np.dstack([np.where(a>.004,p[...,:3]/np.maximum(a,1e-4),EDGE),a[...,0]*np.minimum.outer(e,e)]).astype('f4')
def blade(p,f,L,w,q,fork=True):
    """hard and straight, forked once, sharp at the end"""
    d=lambda a:np.array([np.cos(a),np.sin(a)]); k=q.uniform(.35,.6); m=p+d(f)*L*k; g=f+q.uniform(-.16,.16); F=[(np.array([p,m,m+d(g)*L*(1-k)]),np.array([w,w*.62,.01]),np.array([1.,1.,.8]))]
    if fork:
        for s in ((-1,1) if q.random()<.35 else (q.choice([-1,1]),)): F+=blade(m,f+s*q.uniform(.22,.55),L*q.uniform(.3,.6),w*.42,q,False)
    return F
def leap(q,j,w,far,high):
    s=q.choice([-1,1])
    if q.random()<.62:                                                     # a bolt that forks out into the air and ends there
        return straight_twig(np.array([s*q.uniform(0,.9),0.]),np.pi/2-s*q.uniform(.25,1.35),q.uniform(.5,1.)*far*1.05,q,w*.9,1.,2)
    a=q.uniform(.3,3.2)*s; b=a+s*q.uniform(.3,.75)*far; h=q.uniform(.15,.75)*high; u=np.r_[0,np.sort(q.uniform(.1,.9,4)),1]; pk=q.uniform(.18,.8); K=np.stack([a+(b-a)*u,h*np.where(u<pk,u/pk,(1-u)/(1-pk))],1); K[1:-1]+=q.normal(0,.42,(4,2)); K[:,1]=np.maximum(K[:,1],0); K=K+j.normal(0,.09,K.shape)
    Z=np.vstack([walk(K[i],K[i+1],j,.13,3,.8) for i in range(5)]); return rich(rough(Z,j,.16,.04),w,j,1)
def foots():
    from bolt_v2_foot import render,finish
    out=[]
    for i in range(16):
        m=ON[i]; q=np.random.default_rng(210+SET[i]); j=np.random.default_rng(400+i); F=[]
        if m>0:
            n=(15,13,9,7,5,3)[SET[i]]; k=(1.,.92,.80,.66,.52,.40)[SET[i]]
            for b in range(n):
                f=np.pi*(b+q.uniform(.15,.85))/n; f=.10+f*(np.pi-.2)/np.pi; L=q.uniform(2.3,7.6)*k; F+=blade(np.array([q.uniform(-.35,.35)*(1+SET[i]),q.uniform(0,.2)]),f,L*(.82+.25*m),q.uniform(.30,.85)*k*(.35+.65*m),q)
            for _ in range((7,7,7,6,4,3)[SET[i]]): F+=leap(q,j,q.uniform(.13,.24)*(.5+.5*m),6.6*k+.8,4.2*k)
        z=(1.42,1.42,1.12,1.12)[i] if i<4 else 1.; s=cell([(P*z,W*z,A) for P,W,A in F],22.,0.,8.4,900+i)                  # the peak is drawn larger inside its picture, so it always stands on its foot
        if i<3: s=lay(finish(render(256,W=22./z,low=8.4/z,t=(.016,.034,.075)[i],seed=(3.7,3.7,8.3)[i],power=(2.6,2.4,1.5)[i],tear=(0.,0.,.25)[i],cold=(.12,.16,.55)[i])),s)
        out.append(s)
    return out
def ground():
    """from above: hard arcs from the foot to about 7 studs, and later from point to point; the same beats as the foot"""
    out=[]
    for i in range(16):
        m=ON[i]; S_=SET[i]; q=np.random.default_rng(610+S_); j=np.random.default_rng(640+i); F=[]
        if m>0:
            n=(7,6,5,4,3,2)[S_]
            for b in range(n):
                f=2*np.pi*(b+q.uniform(.1,.9))/n; a=q.uniform(.2,.7) if S_<3 else q.uniform(1.6,4.); R=q.uniform(.7,1.)*7.6 if S_<3 else a+q.uniform(1.8,3.6); K=[np.array([np.cos(f),np.sin(f)])*a]; steps=5 if S_<3 else 3
                for _ in range(steps): g=f+q.uniform(-.75,.75); K.append(K[-1]+np.array([np.cos(g),np.sin(g)])*(R-a)/steps*1.12)
                K=np.array(K)+j.normal(0,.08,(steps+1,2)); Z=np.vstack([walk(K[c],K[c+1],j,.13,3,.8) for c in range(steps)])
                if i==0: Z=Z[:int(len(Z)*.7)]
                t=np.linspace(0,1,len(Z)); w=q.uniform(.40,.72)*(.4+.6*m)*(1.,.95,.9,.8,.65,.5)[S_]; Z=rough(Z,j,.2,.06); F+=rich(Z,w,j,3 if S_<3 else 2,True,-1.1,.35,1.5,.72)
                for _ in range(3 if m>.5 else 1): c=int(j.integers(2,len(Z)-2)); F+=straight_twig(Z[c],f+j.choice([-1,1])*j.uniform(.4,1.1),j.uniform(.9,2.6),j,w*.35,.95,1)
        out.append(cell(F,AW,0,0,700+i))
    return out
HW=3.8                                                                  # studs shown; the core lies in the middle, the forearm runs down
def hands():
    """a loop: arcs jump between fingers and forearm, close round a tiny white core"""
    out=[]
    for i in range(16):
        q=np.random.default_rng(800+i//2); j=np.random.default_rng(830+i); F=[]
        if i not in (5,10,15):
            for _ in range(q.integers(4,7)):
                sx=q.choice([-1,1]); a=np.array([sx*q.uniform(.35,.62),q.uniform(-1.5,.1)]); b=np.array([-sx*q.uniform(.1,.7),q.uniform(-.7,.85)]) if q.random()<.6 else np.array([sx*q.uniform(.3,.7),a[1]+q.uniform(.7,1.5)]); mid=(a+b)/2+np.array([sx*q.uniform(.2,.7),q.uniform(-.1,.35)])
                K=np.array([a,(a+mid)/2+q.normal(0,.10,2),mid,(b+mid)/2+q.normal(0,.10,2),b])+j.normal(0,.03,(5,2)); Z=np.vstack([walk(K[c],K[c+1],j,.14,2,.8) for c in range(4)]); w=q.uniform(.035,.075)*(1. if i%2==0 else .65); Z=rough(Z,j,.07,.016)
                F+=rich(Z,w,j,1,True,-.8,.4,.5); c=int(j.integers(1,len(Z)-1)); F+=straight_twig(Z[c],j.uniform(0,6.28),j.uniform(.25,.6),j,w*.5,.95,0)
        for f in q.uniform(0,6.28,3): c0=q.normal(0,.05,2); v=np.array([np.cos(f),np.sin(f)])*q.uniform(.12,.24); F.append((rough(np.array([c0-v,c0+q.normal(0,.05,2),c0+v]),j,.06,.03),.05,1.))
        F=[(Z,np.broadcast_to(w_,len(Z))*1.,np.broadcast_to(a_,len(Z))*1.) for Z,w_,a_ in F]+[(j.normal(0,.045,(5,2)),np.array([.05,.13,.10,.12,.04]),np.ones(5))]
        out.append(cell(F,HW,0,0,860+i,150))
    return out
def dusts():
    from bolt_v2_foot import render,finish
    return [finish(render(256,mode=1,W=25.,low=7.5,t=.03+.90*i/15.,seed=5.1,dust=3.0*float(np.exp(-i/15.*.6)),power=0.,tear=.02+float(np.clip((i/15.-.22)/.80,0,1))**1.25),.0) for i in range(16)]
def export(tag):
    """PNG for the game: colours turned back for its grading (Brightness 1.5, LightEmission 0). Also to Studio's own folder, to look before anything is uploaded"""
    import glob
    from scipy.ndimage import map_coordinates
    inv=np.load(os.path.join(H,"grade_inv.npy")); n=inv.shape[0]-1; up=os.path.join(OUT,"up"); os.makedirs(up,exist_ok=True); dst=[p for p in glob.glob(os.path.expanduser(r"~\AppData\Local\Roblox\Versions\*\content\n2r")) if os.path.exists(os.path.join(p,"..","..","RobloxStudioBeta.exe"))]
    back=lambda C:np.stack([map_coordinates(inv[...,c],[np.clip(C[...,k],0,1)*n for k in range(3)],order=1) for c in range(3)],-1)
    P={k:np.load(os.path.join(OUT,k+".npy")).astype('f4') for k in ("leadA","leadB","hitA","hitB","hitC","bitA","bitB","bitC")}
    for k in ("foot","arcs","hand","dust"): X=np.load(os.path.join(OUT,"hard_"+k+".npy")).astype('f4'); P[k]=np.vstack([np.hstack(X[i:i+4]) for i in range(0,16,4)])
    for k,s in P.items():
        im=(np.clip(np.dstack([back(s[...,:3])[...,::-1],s[...,3]]),0,1)*255).round().astype('u1')
        for p in [up]+[os.path.join(q,"bolt2") for q in dst]: os.makedirs(p,exist_ok=True); cv2.imwrite(os.path.join(p,f"{k}{tag}.png"),im)
        print(k,im.shape,os.path.getsize(os.path.join(up,f"{k}{tag}.png"))//1024,"KB")
if __name__=="__main__":
    if sys.argv[1:2]==["export"]: export(sys.argv[2]); sys.exit()
    todo=sys.argv[1:] or ["col","foot","arcs","hand","dust"]; sky=np.array((150,196,232),'f4')/255; dark=np.array((26,30,46),'f4')/255; soil=np.array((112,86,70),'f4')/255
    G=lambda X:np.vstack([np.hstack(X[:8]),np.hstack(X[8:])])
    if "col" in todo:
        D=cols(); jpg("hard_col.jpg",np.hstack([cv2.resize(over(s[500:],sky if i%2==0 else dark),(256,524),interpolation=cv2.INTER_AREA) for i,s in enumerate(D.values())]))
    for name,fn,bg in (("foot",foots,sky),("arcs",ground,soil),("hand",hands,sky),("dust",dusts,soil)):
        if name in todo: X=fn(); np.save(os.path.join(OUT,"hard_"+name+".npy"),np.array(X).astype('f2')); jpg("hard_"+name+".jpg",G([over(s,bg if i<8 else dark) for i,s in enumerate(X)]))
