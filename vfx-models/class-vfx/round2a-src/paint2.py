"""More painted sheets: living energy strips, wind strokes, cracks in stone, packed dust, cloth."""
from paint import *
def warp_noise(h,w,kx,ky,seed,ax=.0,ay=.0,sh=None):
    """soft noise read through another noise (px offsets ax, ay), tiles left-right"""
    n=nz(h,w,kx,seed,ky=ky);
    if not ax and not ay and sh is None: return n
    y,x=np.mgrid[0:h,0:w].astype(float); a=nz(h,w,max(2,kx//2),seed+11,ky=max(1,ky//2))-.5; b=nz(h,w,max(2,kx//2),seed+12,ky=max(1,ky//2))-.5; X=(x+ax*a*2+(sh if sh is not None else 0))%w; Y=np.clip(y+ay*b*2,0,h-1.001); i,j=Y.astype(int),X.astype(int)%w; fy,fx=Y-i,X-np.floor(X); j2=(j+1)%w; i2=np.minimum(i+1,h-1); return (n[i,j]*(1-fx)+n[i,j2]*fx)*(1-fy)+(n[i2,j]*(1-fx)+n[i2,j2]*fx)*fy
def flame(sk,name="flow",seed=11,rows_=4,wide=.80,tongues=7):
    """strip of living energy, u 0 tail .. 1 head: hot heart near the head, tongues that tear off towards the tail, soft glow; rows: four moments, last two burn out"""
    W,H=1024,1024//rows_; u=(np.arange(W)+.5)[None]/W; v=((np.arange(H)+.5)/H*2-1)[:,None]; out=[]
    for i in range(rows_):
        t=i/(rows_-1); a=warp_noise(H,W,tongues,3,seed+i*3,ax=60,ay=26); b=warp_noise(H,W,tongues*3,6,seed+40+i*3,ax=40,ay=16); body=wide*np.sin(PI*np.clip(u*.80+.16*u**3,0,1)**.62)**.75*(.30+.70*ss(u,.0,.55)); wob=.22*(1-u)*np.sin(u*9+i*1.6)+.20*(a-.5)*(1.1-u); d=1-np.abs(v-wob)/(body+1e-4)
        f=d-(1-u)**1.1*(1.05-1.15*(a*.62+b*.38))*1.25-t*.55*(1-b)*(1.1-.5*u)-.12; al=ss(f,-.10,.26); hot_=ss(f+.35*u-.25+.35*(b-.5),.25,.95); g=.30+.34*ss(f,.0,.35)+.36*hot_-.14*ss(np.abs(b-.5),.0,.10)*(1-hot_)*0; g=g*(1-.20*(1-ss(np.abs(a-.48),.0,.10))*(1-hot_)); gl=.30*np.exp(-np.clip(-f,0,9)/.16)*ss(u,.03,.3); al=np.maximum(al,gl*(1-ss(np.abs(v),.72,.98)))*ss(u,.0,.04)*(1-ss(u,.965,.998)); out.append(rgba(np.clip(g,0,1),np.clip(al,0,1)*(1-ss(np.abs(v),.90,1.))))
    save(sk,name,np.concatenate(out,0))
def wind(sk,name="sweep",seed=6,rows_=4,tile=False):
    """stroke of driven air, u 0 tail .. 1 head: layered see-through bands with one bright cutting edge along the top; rows: fresh -> torn"""
    W,H=1024,1024//rows_; u=(np.arange(W)+.5)[None]/W; v=1-((np.arange(H)+.5)/H)[:,None]; out=[]; hd=ss(u,.0,.55)*(1-ss(u,.965,1.)) if not tile else np.ones((1,W))
    for i in range(rows_):
        t=i/(rows_-1); lo=nz(H,W,4,seed,ky=1); st=nz(H,W,5,seed+1,ky=26); s2=nz(H,W,9,seed+2,ky=60); e=.88-.05*(lo-.5); dep=(.30+.50*hd)*(1-.35*t); q=(e-v)/dep; inside=ss(q,.0,.03)*(1-ss(q+.55*(st-.5)+.35*(lo-.5),.62,1.)); band=ss(np.sin(q*15+3*lo+2*st),-.2,.5); cut=np.exp(-((v-e)/.022)**2); er=1 if i==0 else ss(st*.6+lo*.25+.30*u,.18+.42*t,.34+.42*t); al=(inside*(.38+.34*band+.20*ss(s2,.45,.7))*(1-.45*q.clip(0,1))+cut*(.95-.5*t))*er*hd+.18*np.exp(-np.abs(v-e)/.06)*hd*(1-t); g=.42+.26*band+.12*(s2-.5)+.40*np.exp(-np.abs(v-e)/.05); out.append(rgba(np.clip(g,0,1),np.clip(al,0,1)*(1-ss(v,.95,1.))*ss(v,.0,.05)))
    save(sk,name,np.concatenate(out,0))
def cracks(sk,name="crack",seed=5,N=512,long_=False,n=9):
    """broken paving: dark splits with a lit lower lip, loose grit; to lie on the ground"""
    im=Image.new("L",(N*2,N*2),0); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    def run_(x,y,a,L,w,dep=0):
        m=int(L/.035)+2
        for i in range(m):
            a+=r.normal(0,.34); k=1-i/m; X=x+math.cos(a)*.035; Y=y+math.sin(a)*.035*(1 if not long_ else .8); d.line([(x*N*2,y*N*2),(X*N*2,Y*N*2)],fill=255,width=max(1,int(w*k*N*2))); d.ellipse([(X*N*2-w*k*N),(Y*N*2-w*k*N),(X*N*2+w*k*N),(Y*N*2+w*k*N)],fill=255); x,y=X,Y
            if not(.05<x<.95 and .05<y<.95): return
            if dep<2 and r.random()<.16: run_(x,y,a+r.choice((-1,1))*r.uniform(.5,1.1),L*k*.55,w*k*.65,dep+1)
    if long_:
        for s in(0,PI): run_(.5,.5,s,.62,.017)
        for i in range(8): run_(r.uniform(.15,.85),.5+r.normal(0,.01),r.choice((PI/2,-PI/2))+r.normal(0,.5),.16,.009,1)
    else:
        for i in range(n): a=2*PI*(i+r.uniform(-.3,.3))/n; run_(.5+.03*math.cos(a),.5+.03*math.sin(a),a,r.uniform(.24,.42),.017)
    C=np.asarray(im.resize((N,N),Image.LANCZOS),float)/255; dn=blur(C,1.4); lip=np.clip(np.roll(dn,-3,0)-dn,0,1); y,x=(np.mgrid[0:N,0:N]+.5)/N*2-1; rr=np.hypot(x,y*(1 if not long_ else 3)); soot=np.clip(1-rr/.75,0,1)**1.5*.45*(.6+.8*(nz(N,N,9,seed)-.5)); save(sk,name,rgba(np.clip(.10+.55*lip,0,1),fade(np.clip(C*.95+lip*.5+soot*1.3,0,1),20)))
def packed(sk,name="press",seed=20,N=512):
    """dust pressed into a block: top half = the trodden top (swirl of the blow, worn bright rim), bottom half = the side: squeezed layers, crumbling foot"""
    y,x=np.mgrid[0:N,0:N]/N; n1=nz(N,N,6,seed); n2=nz(N,N,24,seed+1); n3=nz(N,N,64,seed+2); q=np.clip((.98-y)/.48,0,1)
    lay=(1.02-q)**.8*9+.55*(n1-.5)*2+.10*np.sin(x*2*PI*2); f=lay%1; Hs=9*ss(f,.0,.25)*(1-ss(f,.78,1.))+5*(n2-.5)+4*(n3-.5); sw=np.sin(np.hypot(x-.5,(y-.25)*2)*26+3*np.arctan2((y-.25)*2,x-.5)+5*n1); Ht=3.2*sw+6*(n2-.5)+4*(n3-.5); Hh=np.where(y<.5,Ht,Hs); g=light(blur(Hh,1.2),1.1,soft=.14); g=np.where(y<.5,g*1.02+.10,g*(1-.42*(1-q))-.10*(np.floor(lay)%3==0)); g=np.where((y>.085)&(y<.135),.98,g); save(sk,name,rgba(np.clip(g,0,1),np.ones((N,N))))
