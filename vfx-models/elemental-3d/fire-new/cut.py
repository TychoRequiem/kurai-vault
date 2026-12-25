"""Real filmed fire (Mixkit, free licence; see vfx-textures/real-fire/SOURCE.md) cut into 4x4 strips of 1024: black out, soft uneven edges, nothing touches the border of its field.
python cut.py <folder with frames ball/ flame/ burst/ ember/> <out folder>
rball: a fireball opens, shows its web of flame, tears and burns out. rlickA/B: a tongue of flame, up = the way it blows. rchurn: thick fire. rember: a cloud of embers."""
import sys,glob,os,numpy as np
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image
I,O=sys.argv[1],sys.argv[2]; os.makedirs(O,exist_ok=True); F=256; rg=np.random.default_rng(4)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def get(d,n): return np.asarray(Image.open(f"{I}/{d}/f{n:04d}.jpg").convert("RGB"),float)/255
def crop(a,cx,cy,h): # square of half side h round cx,cy; outside the film is black
    p=int(h)+4; b=np.pad(a,((p,p),(p,p),(0,0))); x,y=int(cx)+p,int(cy)+p; q=b[y-int(h):y+int(h),x-int(h):x+int(h)]; return np.asarray(Image.fromarray((q*255).astype(np.uint8)).resize((F,F),Image.LANCZOS),float)/255
yy,xx=np.mgrid[0:F,0:F]/(F/2.)-1+1/F
def edge(k,rx,ry,soft,rough=.16,cy=0.): # an uneven oval that lives along with the fire
    n=gaussian_filter(rg.standard_normal((F,F)),14); n/=n.std(); n2=gaussian_filter(rg.standard_normal((F,F)),5); n2/=n2.std(); r=np.hypot(xx/rx,(yy-cy)/ry)+rough*(.6*N0[k%4]+.25*n+.10*n2); return ss(1.,1.-soft,r)
N0=[(lambda n:n/n.std())(gaussian_filter(rg.standard_normal((F,F)),22)) for _ in range(4)]
def cover(c,lo=.035,hi=.42,g=.85): m=c.max(2); a=ss(lo,hi,m)**g; return a
def burn(c,k,q,w=1.0): # q 0..1: it goes out from its dark places, darker and redder
    l=gaussian_filter(c.max(2),1.8); hole=.68*np.clip(l,0,1)+.32*ss(-1.6,1.6,N0[3]); th=w*q; return c*np.array([1.,1-.28*q,1-.5*q])*(1-.2*q),k*ss(th-.09,th+.12,hole) if q>0 else k
def warm(c): # overexposed film turns grey-white: give it the colour of the hottest fire back
    m,n=c.max(2),c.min(2); g=(ss(.42,.72,n)*ss(.6,.85,m))[...,None]; return c*(1-g)+np.array([1.,.86,.56])*m[...,None]*g
def pack(name,frames): # frames: (colour, cover); colour is carried out over the border, so no dark rim appears
    S=np.zeros((1024,1024,4))
    for i,(c,a) in enumerate(frames):
        w=a[...,None]+1e-3; b=sum(np.dstack([gaussian_filter(c[...,j]*w[...,0],s) for j in range(3)])/(gaussian_filter(w[...,0],s)[...,None]+1e-4) for s in (6,))
        col=np.where(a[...,None]>.02,np.clip(c/np.maximum(ss(.0,.35,c.max(2))**.35,.35)[...,None],0,1),np.clip(b*1.3,0,1)); y,x=divmod(i,4); fade=np.minimum(1,np.minimum.reduce([(1-np.abs(xx))*14,(1-np.abs(yy))*14])); S[y*F:(y+1)*F,x*F:(x+1)*F]=np.dstack([col,a*np.clip(fade,0,1)])
    im=Image.fromarray((np.clip(S,0,1)*255+.5).astype(np.uint8)); im.save(f"{O}/{name}.png"); return im
def ball():
    out=[]; N=[20,22,24,28,34,40,48,56,64,72,80,86,92,98,104,110]
    for i,n in enumerate(N):
        a=get("ball",n); m=a.max(2)>.12; ys,xs=np.nonzero(m); cx,cy=(xs.mean(),ys.mean()) if n<70 else (690,360); c=crop(a,cx,cy,392); k=cover(c,.05,.40); k=k*edge(i,.93,.90,.20,.05 if n<60 else .10)
        if i>8: # it tears along its own dark places and burns out from there
            q=(i-8)/7.; l=gaussian_filter(c.max(2),2.2); l=(l-np.percentile(l[k>.1],3))/(np.percentile(l[k>.1],97)-np.percentile(l[k>.1],3)); hole=.62*l+.38*ss(-1.6,1.6,N0[1]); th=.93*q**1.25; k=k*ss(th-.10,th+.13,hole)*(1-.35*q); c=c*np.array([1.,1-.30*q,1-.55*q])*(1-.22*q)
        out.append((c,k))
    return pack("rball",out)
def lick(name,N,cx,h,cy):
    out=[]
    for i,n in enumerate(N): a=get("flame",n); c=crop(a,cx,cy,h); k=cover(c)*edge(i,.92,.92,.34,.14,.0)*ss(1.0,.52,yy+.10*N0[i%4]); q=i/15.; c,k=burn(c,k,max(0,(q-.55)/.45),.92); out.append((c,k))
    return pack(name,out)
def churn():
    out=[]
    for i in range(16): c=warm(crop(get("burst",58+3*i),640+10*np.sin(i*.4),400,300)); l=gaussian_filter(c.max(2),1.5); q=max(0,(i-7)/8.); k=cover(c,.05,.45)*edge(i,.88,.88,.42,.17); k=k*ss(q*.95-.12,q*.95+.14,.7*l+.3*ss(-1.6,1.6,N0[2])+.02) if q else k; c=c*np.array([1.,1-.18*q,1-.45*q]); out.append((c,k))
    return pack("rchurn",out)
def ember():
    out=[]
    for i in range(16): c=crop(get("ember",100+4*i),760,360,330); q=i/15.; k=np.clip(c.max(2)*2.6-.18,0,1)*edge(i,.95,.95,.55,.14)*(1-ss(.6,1.,q)*.85); out.append((np.clip(c*2.2,0,1),k))
    return pack("rember",out)
if __name__=="__main__":
    L=[ball(),lick("rlickA",[64+3*i for i in range(16)],612,372,392),lick("rlickB",[436+3*i for i in range(16)],660,360,372),churn(),ember()]
    P=Image.new("RGB",(1500,1000)); 
    for i,im in enumerate(L):
        bg=Image.new("RGBA",im.size,(96,120,140,255) if i%2==0 else (60,52,46,255)); bg.alpha_composite(im); P.paste(bg.convert("RGB").resize((500,500)),(i%3*500,i//3*500))
    P.save(f"{O}/look.jpg",quality=92)
