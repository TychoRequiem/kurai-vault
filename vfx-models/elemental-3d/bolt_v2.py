# THUNDERBOLT v2: the discharge drawn as an event in time. python bolt_v2.py [col foot arcs dust all]
# col : 14 upright pictures of the channel for Beams (16 x 64 studs): 3 leader, 5 stroke, 6 break-up
# foot: 2 strips 4x4, the crown at the ground (raymarched, the way of fire_v10). arcs: 4x4 flat on the ground. dust: 4x4
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.expanduser(r"~\Documents\Codex\2026-12-20\make-vfx-for-jutsu\.renderlibs"))
import numpy as np,cv2
OUT=os.path.join(H,"ingame","bolt2"); os.makedirs(OUT,exist_ok=True)
EDGE,BODY,PALE,CORE=[np.array(c,'f4')/255 for c in ((8,38,190),(20,88,255),(118,182,255),(226,241,255))]
INK=np.array((5,16,96),'f4')/255                                       # the thin dark rim that keeps it readable on a day sky

ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fbm(h,w,cy,cx,seed,oct=5,gain=.55):
    """noise -1..1 about; cy,cx: size of the largest lumps in pixels"""
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4'); a=1.; s=0.
    for i in range(oct):
        ny,nx=int(h/cy)+4,int(w/cx)+4; g=r.standard_normal((ny,nx)).astype('f4'); ox,oy=r.random(2)
        X,Y=np.meshgrid(np.arange(w,dtype='f4')/cx+1+ox,np.arange(h,dtype='f4')/cy+1+oy)
        o+=a*cv2.remap(g,X.astype('f4'),Y.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); s+=a*a; a*=gain; cy=max(cy/2.07,2.); cx=max(cx/2.07,2.)
    return (o/np.sqrt(s)/.75).astype('f4')
def ramp(h):
    h=h[...,None]; c=INK+(EDGE-INK)*ss(.03,.16,h); c=c+(BODY-c)*ss(.14,.36,h); c=c+(PALE-c)*ss(.42,.72,h); return c+(CORE-c)*ss(.66,.98,h)

# ---------------------------------------------------------------- channels: broken lines with a width and a strength at every point
def walk(a,b,rng,jag,lev=8,first=.35):
    """from a to b in kinks at every scale. jag: side-step per length; the largest scales are held back (first) so it stays a column"""
    P=np.array([a,b],float)
    for l in range(lev):
        d=P[1:]-P[:-1]; L=np.linalg.norm(d,axis=1,keepdims=True); n=np.stack([-d[:,1],d[:,0]],1)
        t=rng.uniform(.3,.7,(len(d),1)); k=jag*(first+(1-first)*min(1.,l/3.))
        m=P[:-1]+d*t+n*np.clip(rng.standard_normal((len(d),1)),-1.9,1.9)*k
        Q=np.empty((len(P)+len(m),2)); Q[0::2]=P; Q[1::2]=m; P=Q
        if L.mean()<.22: break
    return P
def along(n,rng,knots,lo,hi):
    """slow random curve with sudden changes"""
    k=max(3,int(knots)); return np.interp(np.linspace(0,k-1,n),np.arange(k),rng.uniform(lo,hi,k))
def channel(a,b,rng,w,jag=.16,first=.35,strands=2,part=.5,branch=10,reach=9.,hair=.5,amp=1.,taper=0.):
    """one stroke: strands that twist round each other, width that swells and pinches, side branches that thin out to nothing"""
    P=walk(a,b,rng,jag,8,first); n=len(P); S=np.linspace(0,1,n); F=[]
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; N=np.stack([-d[:,1],d[:,0]],1); size=np.linalg.norm(np.subtract(b,a))
    W=w*np.exp(along(n,rng,size/3.2,-1.25,.62)+along(n,rng,size/.8,-.35,.3))*(1-taper*(1-S))
    gap=part*np.clip(along(n,rng,size/4.,-.55,1.),0,1)                                # where the strands lie apart
    ph=np.cumsum(along(n,rng,size/3.,.5,2.2))*size/n*1.1
    for k in range(strands):
        o=np.sin(ph+k*np.pi+k*.4)[:,None]*gap[:,None]+(np.interp(np.linspace(0,1,n),np.linspace(0,1,n//5+2),rng.standard_normal(n//5+2))*.10*part)[:,None]
        F.append((P+N*o,W*(1. if k==0 else rng.uniform(.3,.55)),np.full(n,amp*(1. if k==0 else .92))))
    for i in range(branch):
        s=rng.beta(1.1,1.2); j=int(s*(n-2)); L=reach*rng.uniform(.18,1.)**1.5; side=rng.choice([-1,1]); f=np.arctan2(*(P[min(n-1,j+20)]-P[j])[::-1])+side*rng.uniform(.35,1.05)
        F+=twig(P[j],f,L,rng,max(.05,W[j]*rng.uniform(.22,.5)),amp*.95,2,hair)
    return F
def twig(p,f,L,rng,w,amp,depth,hair):
    e=p+np.array([np.cos(f),np.sin(f)])*L; Q=walk(p,e,rng,.2,7,.6); n=len(Q); t=np.linspace(0,1,n)
    F=[(Q,w*(1-t)**.8+.012,amp*(1-.62*t))]
    if depth:
        for _ in range(rng.integers(1,4) if L>1.5 else rng.integers(0,2)):
            j=int(rng.uniform(.15,.85)*(n-1)); F+=twig(Q[j],f+rng.choice([-1,1])*rng.uniform(.3,.9),L*rng.uniform(.25,.6),rng,w*.55*(1-t[j]),amp*(1-.62*t[j])*.9,depth-1,hair)
    return F
def raster(F,h,w,ppu,x0,ytop):
    """C: the hot line itself. S: a wide skirt round it, to be torn by noise"""
    C=np.zeros((h,w),'f4'); S=np.zeros((h,w),'f4')
    for P,W,A in F:
        X=(P[:,0]-x0)*ppu; Y=(ytop-P[:,1])*ppu; R=np.maximum(W*ppu*.5,.55); T=np.minimum(1.,W*ppu*.5/.55)
        for i in range(len(P)-1):
            r=max(R[i],R[i+1]); m=r*7+7; xa,xb=int(min(X[i],X[i+1])-m),int(max(X[i],X[i+1])+m)+2; ya,yb=int(min(Y[i],Y[i+1])-m),int(max(Y[i],Y[i+1])+m)+2
            xa,ya,xb,yb=max(xa,0),max(ya,0),min(xb,w),min(yb,h)
            if xa>=xb or ya>=yb: continue
            gx=np.arange(xa,xb,dtype='f4')[None]-X[i]; gy=np.arange(ya,yb,dtype='f4')[:,None]-Y[i]; dx,dy=X[i+1]-X[i],Y[i+1]-Y[i]; q=dx*dx+dy*dy+1e-6
            t=np.clip((gx*dx+gy*dy)/q,0,1); d=np.sqrt((gx-t*dx)**2+(gy-t*dy)**2); rr=R[i]+(R[i+1]-R[i])*t; a=(A[i]+(A[i+1]-A[i])*t)*(T[i]+(T[i+1]-T[i])*t)
            u=d/rr; np.maximum(C[ya:yb,xa:xb],a*np.exp(-(u*.92)**2.6),out=C[ya:yb,xa:xb]); np.maximum(S[ya:yb,xa:xb],a*np.clip(1-d/(rr*3.1+2.6),0,1),out=S[ya:yb,xa:xb])
    return C,S
def heatof(C,S,seed,ppu,tear=1.,long=3.):
    """the skirt is torn into tongues that lie along the channel; the white inside gets blue veins"""
    h,w=C.shape; n=fbm(h,w,long*ppu*.55,ppu*.55,seed,5,.6); v=fbm(h,w,ppu*2.6,ppu*.42,seed+7,4,.6)
    g=fbm(h,w,ppu*.9,ppu*.22,seed+9,4,.65); sk=np.clip(S*1.5-.50+.50*n*tear+.16*g,0,1)*np.clip(S*5,0,1); sk=sk*(.62+.20*g*np.clip(sk*2,0,1)); return np.clip(np.maximum(sk*.80,C*(1.06-.30*np.clip(v-.05,0,1.4)-.10*np.clip(g,0,1.5))),0,1.2)
def colour(H_,halo_px=10,halo=.16,soft=.13):
    a=ss(.02,soft,H_); c=ramp(H_); g=cv2.GaussianBlur(a*np.clip(H_*1.3,0,1),(0,0),halo_px)*halo*2.; g=np.clip(g,0,.34)*(1-a)
    A=a+g; col=(c*a[...,None]+BODY*g[...,None])/np.maximum(A,1e-4)[...,None]; col=np.where(A[...,None]>.004,col,EDGE); return np.dstack([col,A]).astype('f4')
def flow(H_,seed,ppu,t,amount,up=.0,scale=2.4):
    """follow a swirling air backwards: straight lines become curls"""
    h,w=H_.shape; Y,X=np.mgrid[0:h,0:w].astype('f4'); px,py=X.copy(),Y.copy(); n=8
    a=fbm(h,w,scale*ppu,scale*ppu,seed,2,.36); u=cv2.Sobel(a,cv2.CV_32F,0,1,ksize=5)/128*scale*ppu; v=-cv2.Sobel(a,cv2.CV_32F,1,0,ksize=5)/128*scale*ppu
    for _ in range(n):
        U=cv2.remap(u,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); V=cv2.remap(v,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        px-=U*amount*t*ppu/n; py-=(V*amount-up)*t*ppu/n
    return cv2.remap(H_.astype('f4'),px,py,cv2.INTER_LINEAR)

# ---------------------------------------------------------------- the channel
CW,CH,PP=16.,64.,40                                                     # studs shown, working pixels per stud
def fit(s): # premultiplied down to 512 x 1024
    p=np.dstack([s[...,:3]*s[...,3:],s[...,3:]]); p=cv2.resize(p,(512,1024),interpolation=cv2.INTER_AREA); a=p[...,3:]; c=np.where(a>.004,p[...,:3]/np.maximum(a,1e-4),EDGE)
    x=np.linspace(0,1,512); e=np.clip(np.minimum(x,1-x)/.05,0,1); return np.dstack([c,a[...,0]*(e*e*(3-2*e))[None]]).astype('f4')
def columns():
    h,w=int(CH*PP),int(CW*PP); R=lambda F:raster(F,h,w,PP,-CW/2,CH); L={}
    # leader: the same hair-thin path, longer with every step, with a fresh brush of feelers at its tip; the old part goes dim
    r=np.random.default_rng(5); P=walk((1.6,66),(0,1.2),r,.17,8,.4); n=len(P)
    for k,(e,old) in enumerate(((.60,.0),(.84,.60),(1.,.84))):
        i0,i1=int(n*old),int(n*e); s=np.arange(i1)/n; am=np.where(np.arange(i1)<i0,.52,.98); wd=np.where(np.arange(i1)<i0,.07,.17)*np.exp(along(i1,r,24,-.4,.4))
        F=[(P[:i1],wd,am)]; q=np.random.default_rng(50+k)
        for _ in range(9): j=int(q.uniform(i0+.25*(i1-i0),i1-2)); F+=twig(P[j],-np.pi/2+q.uniform(-1.,1.),q.uniform(1.6,5.6),q,.11,.95,2,.5)
        for _ in range(5): j=int(q.uniform(0,i0+2)); F+=twig(P[j],-np.pi/2+q.uniform(-1.1,1.1),q.uniform(1.,4.),q,.05,.45,1,.5)
        C,S=R(F); L[f"lead{k}"]=heatof(C,S*.8,60+k,PP)
    # strokes: the heavy one, a twisted one, a hair, a second stroke, its thin last flicker
    for name,seed,kw in (("hitA",11,dict(w=1.65,taper=.70,jag=.105,first=.2,strands=3,part=.75,branch=16,reach=8.5)),("hitB",23,dict(w=.55,jag=.17,first=.42,strands=3,part=1.0,branch=22,reach=10.)),
        ("hitC",31,dict(w=.17,jag=.15,first=.3,strands=2,part=.5,branch=12,reach=6.)),("hitD",44,dict(w=.72,jag=.155,first=.36,strands=3,part=.95,branch=15,reach=8.))):
        q=np.random.default_rng(seed); F=channel((q.uniform(-1.5,1.5),66),(0,0),q,**kw); C,S=R(F); L[name]=heatof(C,S,seed,PP)
        if name=="hitD": base=(F,C,S)
    # break-up: the second stroke pinches into beads, the beads are carried off in curls, cool and go out one by one
    F,C,S=base; bead=fbm(h,w,1.5*PP,1.5*PP,77,3,.7); H0=np.clip(np.maximum(C*1.12,np.clip(S*1.35-.40,0,1)*.72),0,1.15)
    die=fbm(h,w,2.3*PP,1.7*PP,78,4,.62); fine=fbm(h,w,.55*PP,.4*PP,79,4,.6)
    live=ss(.02,.12,H0); hole=.75*fbm(h,w,1.5*PP,.34*PP,91,5,.62)+.55*fbm(h,w,3.*PP,1.6*PP,93,2,.5); vein=fbm(h,w,1.3*PP,.20*PP,94,4,.62)
    for k in range(7):                                                    # long tears along the channel: strands first, then shreds, then single wisps
        t=(k+1)/7.; X=H0*(1+.30*np.clip(bead,-1,1)*min(1.,t*3)); X=(X-np.maximum(0,(.04+.74*t**1.2)*(.60+.50*die+.22*fine)))*live
        X=X*(1+.26*vein*min(1.,t*2.5)); X=X*ss(-.45,.55,hole-(-1.35+2.40*t**.75)); X=cv2.GaussianBlur(np.clip(X,0,1.2),(0,0),1.2+3.2*t); X=flow(X*(1.2+1.2*t),80,PP,t,.40,1.3,1.3); X=X*(1-.55*min(1.,t*1.6)*ss(-.35,.75,fbm(h,w,1.1*PP,.16*PP,120+k,4,.65)))-.10*t*np.clip(bead,0,1)
        L[f"rag{k}"]=np.clip(X,0,1.05)*(1.05-.62*t)
    D={}
    for k,X in L.items(): D[k]=fit(colour(X,9,.16,.13 if k[:3]!="rag" else .30)); np.save(os.path.join(OUT,k+".npy"),D[k].astype('f2')); print(k,"alpha %.3f"%D[k][...,3].mean(),flush=True)
    return D
# ---------------------------------------------------------------- arcs: over the ground (seen from above) and leaping up from the foot (seen from the side)
def jagged(knots,rng,jag=.17):
    K=np.asarray(knots,float); return np.vstack([walk(K[i],K[i+1],rng,jag,5,.7) for i in range(len(K)-1)])
def small(F,W,cx,cy,px,seed,skirt=.85,pp=40):
    """window of W studs round (cx,cy), drawn at pp pixels a stud, brought down to px"""
    n=int(W*pp); C,S=raster(F,n,n,pp,cx-W/2,cy+W/2); s=colour(heatof(C,S*skirt,seed,pp,1.,1.2),7,.14); p=np.dstack([s[...,:3]*s[...,3:],s[...,3:]]); p=cv2.resize(p,(px,px),interpolation=cv2.INTER_AREA)
    a=p[...,3:]; x=np.linspace(0,1,px); e=np.clip(np.minimum(x,1-x)/.04,0,1); return np.dstack([np.where(a>.004,p[...,:3]/np.maximum(a,1e-4),EDGE),a[...,0]*np.minimum.outer(e,e)]).astype('f4')
AW=20.; BEAT=(1.,1.,.75,.15,.95,.8,.1,.7,.9,.35,0.,.75,.5,.1,.4,.2)      # it pulses: bright beats with almost nothing in between
def arcs():
    """16 moments, 0.05 s each: arcs run outwards, let go of the foot, jump on from point to point"""
    r=np.random.default_rng(9); A=[]
    for k in range(23):
        f=k*2.399+r.uniform(-.4,.4); born=(0,0,0,0,0,0,0,1,1,1,2,4,4,4,5,5,7,7,7,8,11,11,14)[k]; K=[np.array([np.cos(f),np.sin(f)])*r.uniform(.2,.8 if k<14 else 3.6)]; 
        for _ in range(6): f+=r.uniform(-.75,.75); K.append(K[-1]+np.array([np.cos(f),np.sin(f)])*r.uniform(.9,2.1))
        A.append((born,r.integers(2,5),np.array(K),r.uniform(.20,.50)))
    out=[]
    for i in range(16):
        q=np.random.default_rng(700+i); F=[]
        for born,life,K,w in A:
            u=(i-born)/life
            if not 0<=u<1 or BEAT[i]==0: continue
            Z=jagged(K+q.normal(0,.16,K.shape),q); n=len(Z); hi=int(n*min(1.,.62+.55*u)); lo=int(n*max(0.,u*1.05-.25))
            if hi-lo<6: continue
            Z=Z[lo:hi]; s=np.linspace(0,1,len(Z)); wd=w*BEAT[i]*np.exp(along(len(Z),q,8,-.9,.5))*np.sin(np.pi*np.clip(s*.86+.12,0,1))**.7+.015; F.append((Z,wd,np.full(len(Z),.55+.45*BEAT[i])))
            for _ in range(3): j=int(q.integers(0,len(Z)-1)); F+=twig(Z[j],q.uniform(0,6.28),q.uniform(.5,1.9),q,.09*BEAT[i],.85*BEAT[i],1,.5)
        out.append(small(F,AW,0,0,256,800+i) if F else np.zeros((256,256,4),'f4'))
    return out
def leaps(i,t):
    """arcs that jump up out of the crown and come down again further on; another set every other picture"""
    q=np.random.default_rng(300+i//2); w=np.random.default_rng(340+i); F=[]; m=max(0.,1-t/.5)
    for _ in range(int(round(1+6*m))):
        s=q.choice([-1,1]); a=q.uniform(0,1.5)*s; b=a+s*q.uniform(1.6,6.2)*(.55+.45*m); top=q.uniform(.7,4.4)*(.35+.65*m); u=np.linspace(0,1,6); K=np.stack([a+(b-a)*u,4*top*u*(1-u)*(1+.5*(.5-u))],1); K[1:-1]+=q.normal(0,.35,(4,2))
        Z=jagged(K,w,.16); n=len(Z); cut=int(n*q.uniform(.0,.45)*(1-m*.7)); Z=Z[cut:]; F.append((Z,q.uniform(.05,.17)*(.45+.55*m)*np.exp(along(len(Z),w,7,-.8,.5)),np.full(len(Z),.98)))
        for _ in range(2): j=int(w.integers(0,len(Z)-1)); F+=twig(Z[j],w.uniform(.2,2.9),w.uniform(.5,1.8),w,.07,.85,1,.5)
    return F
def lay(a,b):
    """b over a, both straight"""
    k=a[...,3:]; b=np.dstack([b[...,:3]+(np.maximum(b[...,:3],a[...,:3])-b[...,:3])*k,b[...,3:]])              # on the glowing crown an arc only adds light
    A=b[...,3:]+a[...,3:]*(1-b[...,3:]); return np.dstack([(b[...,:3]*b[...,3:]+a[...,:3]*a[...,3:]*(1-b[...,3:]))/np.maximum(A,1e-4),A]).astype('f4')
def over(s,bg): return s[...,:3]*s[...,3:]+bg*(1-s[...,3:])
def jpg(name,im): cv2.imwrite(os.path.join(OUT,name),(np.clip(im,0,1)*255)[...,::-1].astype('u1'),[1,92])
if __name__=="__main__":
    todo=sys.argv[1:] or ["col"]
    if "col" in todo:
        D=columns(); sky=np.array((150,196,232),'f4')/255; dark=np.array((14,20,40),'f4')/255
        jpg("col.jpg",np.hstack([cv2.resize(over(s,sky if i%2==0 else dark),(256,1024),interpolation=cv2.INTER_AREA)[300:] for i,s in enumerate(D.values())]))
        jpg("col_zoom.jpg",np.hstack([cv2.resize(over(D[k][700:],sky),(400,512),interpolation=cv2.INTER_CUBIC) for k in ("hitA","hitB","hitD","rag1","rag3")]))
