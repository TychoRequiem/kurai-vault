"""Fireball sheets cut from the owner's target clip (vfx-textures/reference/owner-clips/fireball-TARGET.mp4).
python fire_cut.py side|front|burst [probe]   -> ingame/firecut/<name>.png (2048, 4x4, colour already in it) + <name>.jpg check on grey"""
import cv2, numpy as np, sys, os
S=r"C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\tf"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"ingame","firecut"); os.makedirs(OUT,exist_ok=True)
def load(n): return cv2.imread(f"{S}/f{n:04d}.png")[...,::-1].astype(np.float32)
def st(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def matte(I, floor):
    """fire is redder than anything else; the lit ground (below `floor`) is pinkish, so it needs a stricter key"""
    R,G,B=I[...,0],I[...,1],I[...,2]
    y=np.arange(I.shape[0],dtype=np.float32)[:,None]
    g=st(floor-30,floor+25,y)
    key=(R-B)+0.55*np.clip(G-B,0,None)
    lo=30+g*85; hi=150+g*45
    a=np.maximum(st(lo,hi,key),st(185,235,(R+G)/2))
    # only the fire itself and flames near it: no embers far away, no reflection
    core=(a>.35).astype(np.uint8)
    n,lab,stat,_=cv2.connectedComponentsWithStats(cv2.dilate(core,np.ones((9,9),np.uint8)))
    if n>1:
        big=1+np.argmax(stat[1:,cv2.CC_STAT_AREA]); keep=np.zeros_like(core)
        for i in range(1,n):
            if i==big or (stat[i,cv2.CC_STAT_AREA]>500 and stat[i,cv2.CC_STAT_TOP]+stat[i,cv2.CC_STAT_HEIGHT]<floor): keep[lab==i]=1
        near=cv2.GaussianBlur(cv2.dilate(keep,np.ones((25,25),np.uint8)).astype(np.float32),(0,0),6)
        a=a*near
    out=a<.02
    bg=np.zeros_like(I)
    for c in range(3):   # the background behind the fire: every row's own colour next to it
        w=out.astype(np.float32); bg[...,c]=cv2.GaussianBlur(I[...,c]*w,(0,0),60)/(cv2.GaussianBlur(w,(0,0),60)+1e-3)
    col=(I-(1-a[...,None])*bg)/np.maximum(a[...,None],.05)
    return np.clip(col,0,255),a
def clean(I):   # no loose ember dots
    M=np.stack([cv2.medianBlur(I[...,c].astype(np.uint8),13) for c in range(3)],-1).astype(np.float32)
    d=(I-M).max(-1); w=cv2.GaussianBlur(cv2.dilate((d>26).astype(np.float32),np.ones((5,5))),(0,0),1.2)[...,None]
    m=(cv2.GaussianBlur(np.abs(I-M).max(-1),(0,0),9)<30)[...,None]   # but keep real flame detail
    return I*(1-w*m)+M*(w*m)
def frame(n,floor):
    n0=int(n); f=n-n0; I=load(n0)
    if f>0: I=I*(1-f)+load(n0+1)*f
    c,a=matte(clean(I),floor); return np.dstack([c*a[...,None],a*255])
def crop(P,cx,cy,w,size=512):
    M=np.array([[size/w,0,size/2-cx*size/w],[0,size/w,size/2-cy*size/w]],np.float32)
    k=w/size
    if k>1: P=cv2.GaussianBlur(P,(0,0),max(.01,.42*(k-1)+.2))
    return np.clip(cv2.warpAffine(P,M,(size,size),flags=cv2.INTER_CUBIC),0,255)
def edge(P,m=10):   # nothing may touch the border of its picture
    h=P.shape[0]; r=np.minimum(np.arange(h),np.arange(h)[::-1]).astype(np.float32); g=st(1,m,r); return P*(g[:,None]*g[None,:])[...,None]
def save(name,F):
    Z=np.vstack([np.hstack(F[i:i+4]) for i in range(0,16,4)]); a=Z[...,3:]/255
    col=np.where(a>.004,Z[...,:3]/np.maximum(a,.004),0)
    # colour runs on under the clear parts, so no dark rim when the picture is made smaller
    b=Z[...,:3].copy(); w=Z[...,3].copy()
    B=cv2.GaussianBlur(b,(0,0),7); W=cv2.GaussianBlur(w,(0,0),7)[...,None]/255
    fill=np.where(W>1e-4,B/np.maximum(W,1e-4),np.array([200,60,20],np.float32)); k=st(.0,.12,a); col=np.clip(col*k+fill*(1-k),0,255)
    # thin edges are always fire red, never the grey or green of what was behind them
    R=np.maximum(col[...,0],150+60*(1-a[...,0])); G=np.minimum(col[...,1],R*.95); B=np.minimum(col[...,2],G*.75+5)
    e=(1-st(.25,.85,a[...,0])); G=G*(1-e)+np.minimum(G,R*.36)*e; B=B*(1-e)+np.minimum(B,R*.16)*e; col=np.dstack([R,G,B])
    # a soft dark glow round it, so it stands off a bright sky the way it does off the night in the clip
    A=a[...,0]; halo=np.vstack([np.hstack([edge(cv2.GaussianBlur(cv2.dilate(A[y:y+512,x:x+512],np.ones((9,9))),(0,0),15)[...,None],26)[...,0] for x in range(0,2048,512)]) for y in range(0,2048,512)])*.62
    dark=np.array([74,22,9],np.float32); O=A+halo*(1-A); mix=(col*A[...,None]+dark*(halo*(1-A))[...,None])/np.maximum(O,.004)[...,None]; mix=np.where(O[...,None]>.004,mix,dark)
    g=np.linspace(175,120,Z.shape[0])[:,None,None]*np.array([.75,.95,1.15]); cv2.imwrite(f"{OUT}/{name}.jpg",cv2.resize(np.clip(mix*O[...,None]+g*(1-O[...,None]),0,255)[...,::-1].astype(np.uint8),(1200,1200),interpolation=cv2.INTER_AREA))
    # undo the game's own grading (grade_fit.py), for Brightness 1.5 and LightEmission 0
    inv=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"grade_inv.npy")); from scipy.ndimage import map_coordinates
    q=np.clip(mix,0,255).reshape(-1,3).T/255*32; X=np.stack([map_coordinates(inv[...,c],q,order=1) for c in range(3)],-1).reshape(mix.shape)*255
    cv2.imwrite(f"{OUT}/{name}.png",np.clip(np.dstack([X[...,::-1],O*255]),0,255).round().astype(np.uint8))
def loop(at,step,fade,floor):
    F=[frame(at+step*i,floor(at+step*i)) for i in range(16)]
    for j in range(fade):
        i=16-fade+j; w=(j+1)/(fade+1); F[i]=F[i]*(1-w)+frame(at+step*(i-16),floor(at+step*(i-16)))*w
    return F
def heart(P,left):   # middle of the ball: weigh the bright part at the leading side
    a=P[...,3]; xs=np.where((a>120).sum(0)>25)[0]; x0=xs.min(); ys=np.where((a[:,x0:x0+230]>120).sum(1)>25)[0]; return x0,(ys.min()+ys.max())/2,ys.max()-ys.min()
if __name__=="__main__":
    k=sys.argv[1]
    if k=="side":
        F=loop(322,2,5,lambda n:470); C=[heart(P,1) for P in F]; print([tuple(int(v) for v in c) for c in C])
        G=[]
        for P,(x0,cy,h) in zip(F,C): G.append(np.rot90(edge(crop(P,x0-24+400,cy,800)),1).copy())   # head down, tail up
        save("side",G); print("ball", np.mean([c[2] for c in C])/800*512,"px wide, its middle", 256-(24+np.mean([c[2] for c in C])/2)/800*512, "px below the middle")
    if k=="front":
        def one(n):
            P=frame(n,510); a=P[...,3]>120; ys=np.where(a.sum(1)>25)[0]; xs=np.where(a[:,:].sum(0)>90)[0]
            return edge(crop(P,(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,392))
        G=[one(264+1.4*i) for i in range(16)]
        for j in range(5): w=(j+1)/6; G[11+j]=G[11+j]*(1-w)+one(264+1.4*(j-5))*w
        save("front",G)
    if k=="burst":
        G=[frame(577+2.1*i,555-90*max(0,1-i/5)) for i in range(16)]
        save("burst",[edge(crop(P,903,380,520)) for P in G])
    if k=="quarter":
        N=[224+1.4*i for i in range(-4,16)]; P=[frame(n,500) for n in N]; yy,xx=np.mgrid[0:720,0:1280].astype(np.float32); C=[]
        for q in P:
            a=q[...,3]/255; b=cv2.GaussianBlur(a,(0,0),70); cy,cx=np.unravel_index(b.argmax(),b.shape); m=a*(np.hypot(xx-cx,yy-cy)>165)*(xx<cx); C.append((cx,cy,(m*xx).sum()/m.sum()-cx,(m*yy).sum()/m.sum()-cy))
        C=np.array(C,float); C=np.stack([np.polyval(np.polyfit(range(len(C)),C[:,j],2),range(len(C))) for j in range(4)],1); print(C.round().astype(int).tolist()[::5])
        G=[]
        for q,(cx,cy,dx,dy) in zip(P,C):
            ang=np.degrees(np.arctan2(dy,dx))+90   # turn so that the tail points up
            M=cv2.getRotationMatrix2D((cx,cy),ang,512/640); M[0,2]+=256-cx; M[1,2]+=256+80-cy
            G.append(edge(np.clip(cv2.warpAffine(cv2.GaussianBlur(q,(0,0),.5),M,(512,512),flags=cv2.INTER_CUBIC),0,255)))
        H=G[4:]
        for j in range(4): w=(j+1)/5; H[12+j]=H[12+j]*(1-w)+G[j]*w
        save("quarter",H)