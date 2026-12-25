"""Textures of the round 2b skills. python rtex2b.py <skill> ...
paint sheet: greyscale carries its own dark contour and dry streaks, so one tinted part gives fill, contour and brushwork."""
import sys
from rtex import *
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as blur
def xy(N): y,x=np.mgrid[0:N,0:N]; return (x+.5)/N*2-1,(y+.5)/N*2-1
def framed(a,m=4): a=a.copy(); a[:m]=a[-m:]=0; a[:,:m]=a[:,-m:]=0; return a
def quad_sheet(cells):
    q=[rgba(g,a) for g,a in cells]; return np.concatenate([np.concatenate(q[:2],1),np.concatenate(q[2:],1)],0)
def lines(N,L,ss_=3,H=None):
    H=H or N; im=Image.new("L",(N*ss_,H*ss_),0); d=ImageDraw.Draw(im)
    for P,w0,w1 in L:
        n=len(P)
        for i in range(n-1):
            w=(w0+(w1-w0)*i/max(1,n-2))*ss_; a=(P[i][0]*N*ss_,P[i][1]*H*ss_); b=(P[i+1][0]*N*ss_,P[i+1][1]*H*ss_); d.line([a,b],fill=255,width=max(1,int(w)))
            for q in(a,b): d.ellipse([q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2],fill=255)
    return np.asarray(im.resize((N,H),Image.LANCZOS),float)/255
def contour(al,px=5.,low=1.6,streak=None,k=.62):
    """grey for a coverage: black rim of px, thicker (low times) on the lower side; streaks = darker dry marks inside"""
    hard=al>.5; d=edt(np.pad(hard,1))[1:-1,1:-1]; sh=int(round(px*(low-1))); d2=d
    if sh: d2=np.zeros_like(d); d2[:-sh]=d[sh:]
    g=ss(np.minimum(d,d2),px*.55,px*.55+1.6)
    if streak is not None: g=g*(1-k*streak)
    return g
def paint(sk,n=8,seed=4,width=.70,dry=.6,name="paint",rim=3.4,split=3,hair=14):
    """rich brush stroke, u 0 tail .. 1 head: a loaded head, split tail, loose hairs beside it; n rows, whole -> worn from the tail"""
    W,H=1024,1024//n; r=np.random.default_rng(seed); c=Canvas(W,H,3); f=np.linspace(0,1,160); pr=lambda f:(min(1,f/.12)**.55)*(1-f)**.36+.01
    c.stroke(np.c_[W-10-f*(W-20),H/2+4*np.sin(f*4+seed)],H*width,0,1,press=pr,dry=dry,seed=seed,bristles=30,wob=.03)
    for i in range(split):      # tongues at the tail
        o=(i/(max(1,split-1))-.5)*H*width*.62; a=W*r.uniform(.45,.62); b=W*r.uniform(.02,.10); q=np.linspace(0,1,60); c.stroke(np.c_[a+(b-a)*q,H/2+o*(1+.25*q)],H*width*r.uniform(.16,.26),0,1,press=lambda f:min(1,f*2.4)*(1-f)**.6+.01,dry=.35,seed=seed+20+i,bristles=9)
    for i in range(hair):       # hairs that run beside the stroke
        s=r.choice([-1,1]); a=W*r.uniform(.25,.90); L=W*r.uniform(.10,.30); o=s*H*width*r.uniform(.46,.60)*pr(1-a/W+.02); q=np.linspace(0,1,24); y=np.clip(H/2+o+s*q*3,7,H-7); c.stroke(np.c_[a-L*q,y],r.uniform(2.,5.),0,1,press=lambda f:.3+.7*math.sin(PI*min(1,f+.1)),dry=.1,seed=i,bristles=2)
    C=margin(cov(c),4); u=np.linspace(0,1,W)[None]; F,_=stages(C,.50*noise(W,H,1.6,1.1,seed*31)+.50*u,n)
    st=ss(noise(W,H,1.2,6.5,seed*17),.60,.70)*ss(1-u,.10,.45)+.55*ss(noise(W,H,.8,10.,seed*7+90),.66,.74); st=np.clip(st,0,1)
    save(sk,name,np.concatenate([rgba(contour(a,rim,1.7,st),a) for a in F],0))
def thread(sk):
    """twisted cord, u along (tiles), v round: light strands, dark grooves"""
    N=256; y,x=np.mgrid[0:N,0:N]/N; tw=(x*3+y)%1; d=np.abs(tw-.5); g=.70+.30*ss(d,.05,.20); g=g*(.18+.82*ss(.5-d,.035,.075)); g=np.where((np.abs(tw-.30)<.045),1.,g); save(sk,"thread",rgba(np.clip(g,0,1),np.ones((N,N))))
def leaves(sk,name="dash"):
    """2x2 for particles: leaf-shaped scraps of thread with a dark contour"""
    N=128; out=[]
    for k in range(4):
        x,y=xy(N); a=.35*k+.2; X=x*math.cos(a)+y*math.sin(a); Y=-x*math.sin(a)+y*math.cos(a); Y=Y+.25*(k%2*2-1)*(X*X-.4); w=.24*np.clip(1-(X/.88)**2,0,1)**.8; al=ss(w-np.abs(Y),0,.03); out.append((contour(al,5,1.3),framed(al,2)))
    save(sk,name,quad_sheet(out))
# ---------------------------------------------------------------- medical
def second_heart():
    sk="second_heart"; paint(sk,seed=33); thread(sk); leaves(sk)
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
