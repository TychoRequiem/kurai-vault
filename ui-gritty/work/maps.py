"""numpy/cv2 surface maps. python maps.py  -> work/maps/*.png"""
import numpy as np, cv2, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'maps')
def save(n,a): cv2.imwrite(f'{D}/{n}.png',(np.clip(a,0,1)*65535).astype(np.uint16) if a.ndim==2 else (np.clip(a[...,::-1],0,1)*255).astype(np.uint8))
def fbm(h,w,cell,oct=5,seed=0,gain=.5,ax=1.,ay=1.):
    r=np.random.RandomState(seed);o=np.zeros((h,w),np.float32);a=1;s=0
    for i in range(oct):
        gh=max(2,int(h/(cell*ay))+3);gw=max(2,int(w/(cell*ax))+3)
        g=cv2.resize(r.rand(gh,gw).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
        o+=g*a;s+=a;a*=gain;cell=max(1,cell/2)
    o/=s;return (o-o.min())/(o.max()-o.min())
ss=lambda a,lo,hi:(lambda t:t*t*(3-2*t))(np.clip((a-lo)/(hi-lo),0,1))
def scratches(h,w,n,seed,lmin=20,lmax=900,tmax=2,ang=None,spread=.5,aa=2):
    r=np.random.RandomState(seed);H,W=h,w;o=np.zeros((H,W),np.float32)
    for i in range(n):
        L=lmin*(lmax/lmin)**(r.rand()**1.6);a=(r.rand()*np.pi if ang is None or r.rand()<.3 else ang+r.randn()*spread)
        x,y=r.rand()*W,r.rand()*H;k=6;p=[]
        bend=r.randn()*.12
        for j in range(k+1):
            t=j/k;p.append((x+np.cos(a+bend*t)*L*t,y+np.sin(a+bend*t)*L*t))
        lay=np.zeros((H,W),np.uint8) if False else None
        s=r.rand()**2*.85+.15;th=1 if r.rand()<.8 else r.randint(1,tmax+1)
        x0=max(0,int(min(q[0] for q in p))-4);x1=min(W,int(max(q[0] for q in p))+5);y0=max(0,int(min(q[1] for q in p))-4);y1=min(H,int(max(q[1] for q in p))+5)
        if x1-x0<2 or y1-y0<2: continue
        t=np.zeros((y1-y0,x1-x0),np.uint8);pts=(np.array([(q[0]-x0,q[1]-y0) for q in p])*16).astype(np.int32)
        for j in range(k):
            f=np.sin(np.pi*(j+.6)/(k+.2))
            cv2.line(t,tuple(int(v) for v in pts[j]),tuple(int(v) for v in pts[j+1]),int(255*s*f),th,cv2.LINE_AA,4)
        o[y0:y1,x0:x1]=np.maximum(o[y0:y1,x0:x1],t/255.)
    return o
def metal(name,w,h,seed,sc=5.,dens=1.,rust=.5):
    """R rust, G scratch, B grime/tone ; plus height"""
    A=w*h/(3200*640)
    hair=scratches(h,w,int(1500*A*dens),seed,15,500*sc/5,1,ang=.25,spread=.5)*.75
    deep=scratches(h,w,int(46*A*dens),seed+1,60,900*sc/5,int(sc*.8),ang=-.35,spread=.6)
    gou=cv2.GaussianBlur(scratches(h,w,int(9*A*dens)+1,seed+2,40,260,int(sc*1.6),spread=1.),(0,0),1.)
    tone=fbm(h,w,60*sc,6,seed+3,.6)
    pit=ss(fbm(h,w,5*sc,3,seed+4),.70,.86)*ss(fbm(h,w,45*sc,4,seed+5),.45,.7)
    ru=ss(fbm(h,w,36*sc,7,seed+6,.68),.60-.12*rust,.80-.1*rust)
    fine=fbm(h,w,2.2*sc,2,seed+7)
    dent=np.zeros((h,w),np.float32);r=np.random.RandomState(seed+8);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    for i in range(int(26*A*dens)+3):
        cx,cy=r.rand()*w,r.rand()*h;s=(4+r.rand()**2*22)*sc;e=1+r.rand();a=r.rand()*3.14
        u=(xx-cx)*np.cos(a)+(yy-cy)*np.sin(a);v=(-(xx-cx)*np.sin(a)+(yy-cy)*np.cos(a))*e
        dent-=np.exp(-(u*u+v*v)/(2*s*s/4))*(.3+.7*r.rand())*s/(26*sc)
    ham=fbm(h,w,16*sc,2,seed+9)
    H=.62+dent*.5+ham*.10+fine*.035-pit*.10-deep*.10-gou*.16-hair*.025-ru*.03+ru*fine*.05
    save(name+'_h',H);save(name+'_m',np.dstack([np.clip(ru*.9+pit*.5,0,1),np.clip(np.maximum(np.maximum(hair,deep),gou),0,1),tone]))
if __name__=='__main__':
    metal('plate',3200,640,3)
    metal('disc',900,900,21,sc=6.,rust=.35)
