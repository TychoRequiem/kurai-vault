"""Painted sheets with volume: billowing dust, bronze relief, glow with a hot core, torn and burning edges. Greyscale + alpha, to be tinted."""
from brush2 import *
from PIL import ImageFilter
def nz(h,w,k,seed,ky=None):
    """soft noise with k periods across the width, tiles left-right"""
    r=np.random.default_rng(seed); out=np.zeros((h,w)); amp=1.; tot=0
    for o in range(4):
        nx=max(2,int(k*2**o)); ny=max(2,int((ky or k*h/w)*2**o)+2); g=r.random((ny+1,nx)); g=np.c_[g,g[:,:1]]; y=np.linspace(0,ny-1e-6,h); x=np.linspace(0,nx-1e-6,w,endpoint=False); a,b=y.astype(int),x.astype(int); fy=(y-a)[:,None]; fx=(x-b)[None]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx)
        out+=amp*((g[a][:,b]*(1-fx)+g[a][:,b+1]*fx)*(1-fy)+(g[a+1][:,b]*(1-fx)+g[a+1][:,b+1]*fx)*fy); tot+=amp; amp*=.5
    return out/tot
def blur(a,s):
    n=int(3*s)+1; k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); k/=k.sum(); a=np.pad(np.asarray(a,float),n,mode='edge'); f=lambda q:np.apply_along_axis(lambda r:np.convolve(r,k,'valid'),1,q); return f(f(a).T).T
def light(H,k=1.,L=(-.45,-.70,.55),tones=True,soft=.10):
    """height field -> painted light: shade, half tone, light with soft borders. y runs down"""
    gy,gx=np.gradient(H); n=np.dstack([-gx*k,-gy*k,np.ones_like(H)]); n/=np.linalg.norm(n,axis=2,keepdims=True); L=np.array(L)/np.linalg.norm(L); d=np.clip((n*L).sum(2),0,1)
    if not tones: return d
    return .30+.30*ss(d,.22-soft,.22+soft)+.24*ss(d,.52-soft,.52+soft)+.16*ss(d,.80-soft*.6,.80+soft*.6)+.10*(d-.5)
def billow(w,h,balls,seed,warp=10.,curl=.16,wrap=True,torn=.30,wear=0.):
    """rolling dust. balls: (x,y,r,spin) px. returns grey, alpha"""
    y,x=np.mgrid[0:h,0:w].astype(float); a=nz(h,w,5,seed)-.5; b=nz(h,w,5,seed+1)-.5; f=nz(h,w,16,seed+2); x=x+a*warp*2; y=y+b*warp*2; H=np.full((h,w),-1e3); C=np.zeros((h,w))
    for bx,by,br,sp in balls:
        for dx in((-w,0,w) if wrap else (0,)):
            if not -br*1.3<bx+dx<w+br*1.3: continue
            X=(x-bx-dx)/br; Y=(y-by)/br; q=X*X+Y*Y; z=np.where(q<1.,np.sqrt(np.clip(1-q,0,1)),-(np.sqrt(q)-1)*1.6)*br; an=np.arctan2(Y,X); c=np.sin(an*1.+np.sqrt(q)*6.5*sp+sp)*ss(q,.02,.2)*(1-ss(q,.75,1.05)); m=z>H; C=np.where(m,c,C); H=np.maximum(H,z)
    R=np.mean([b[2] for b in balls]); Hs=blur(H,1.6)+R*.10*(f-.5); g=light(Hs,1.,soft=.16); g=g*(1-curl*ss(C,.30,.62))+curl*.55*ss(-C,.55,.85)*(1-g); al=ss(H/R,-.10-torn*(f-.35),.16-torn*(f-.35)+.10)
    if wear>0: e=nz(h,w,9,seed+7); al=al*ss(e*.75+.35*np.clip(H/R,0,1),wear,wear+.16); g=g*(1-.25*(1-ss(e*.75+.35*np.clip(H/R,0,1),wear+.08,wear+.3)))
    return np.clip(g,0,1),np.clip(al,0,1)
def cellgrid(cells,gx): return np.concatenate([np.concatenate(cells[i:i+gx],1) for i in range(0,len(cells),gx)],0)
def fade(a,m=10):
    """no hard cut at the border of a cell"""
    h,w=a.shape; y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)); return a*ss(e,1,m)
SMK=os.path.dirname(os.path.dirname(ROOT))+"/vfx-textures/rvfx/"
def lift(a,lo=.16,hi=.86,g=.80):
    """the simulated smoke is grey; lift it so that a tint keeps its light"""
    q=a[...,:3].mean(2)/255; q=np.clip((q-lo)/(hi-lo),0,1)**g; return .24+.76*q
def puffs(sk,name="puff",src="smoke_burst"):
    """our own simulated smoke (already uploaded: smoke_burst 120453137530035), levels lifted for a tint; flipbook 4x4"""
    a=np.asarray(Image.open(SMK+src+".png").convert("RGBA"),float); cells=[a[f//4*256:f//4*256+256,f%4*256:f%4*256+256] for f in range(16)]; seq=[2.6+(15-2.6)*(i/15)**1.05 for i in range(16)]; out=[]
    for q in seq:      # skips the first lumps, blends in between, softer rim
        i=min(14,int(q)); k=q-i; c=cells[i]*(1-k)+cells[i+1]*k; al=blur(c[...,3]/255,1.6); al=al**1.25; out.append(rgba(lift(c),fade(al,10)))
    save(sk,name,cellgrid(out,4))
def rolls(sk,name="roll",N=256):
    """low soft rolls of dust, from our simulated smoke: small bumps smoothed away, big forms kept, painted light on top, thin at the rim; lies in the lower part of the cell; 4x4"""
    a=np.asarray(Image.open(SMK+"smoke_burst.png").convert("RGBA"),float); out=[]; y,x=(np.mgrid[0:N,0:N]+.5)/N; nn=nz(N,N,3,71); n2=nz(N,N,8,72)
    for i in range(16):
        q=2.8+(14.4-2.8)*(i/15); k=min(14,int(q)); f=q-k; c=[a[j//4*256:j//4*256+256,j%4*256:j%4*256+256] for j in(k,k+1)]; c=c[0]*(1-f)+c[1]*f; al=c[...,3]/255; g=(c[...,:3].mean(2)/255)*al; al_=blur(al,3.4); g_=blur(g,3.4)/(al_+1e-3); fine=blur(g,1.4)/(blur(al,1.4)+1e-3); g=g_+.16*(fine-g_)
        T=lambda m:np.asarray(Image.fromarray(np.uint8(np.clip(m,0,1)*255)).transform((N,N),Image.AFFINE,(.86,0,.07*N,0,1.42,-.40*N),Image.BICUBIC),float)/255
        al_,g=T(al_),T(np.clip((g-.24)/.50,0,1)); t=i/15; rim=ss(al_,.10,.80); al2=rim**1.15*(1-.55*t*ss(n2*.6+nn*.4,.40,.62)); g=.58+.42*ss(g,-.10,1.05)*(1-.12*(1-rim)); g=g*(1-.26*ss(y,.60,.96)); out.append(rgba(np.clip(g,0,1),fade(np.clip(al2,0,1),16)*(1-ss(y,.88,.985))))
    save(sk,name,cellgrid(out,4))
def veil(sk,name="veil",N=512):
    """trembling air: soft upright waves, very thin"""
    y,x=np.mgrid[0:N,0:N]/N; n=nz(N,N,7,81,ky=2); m=nz(N,N,22,82,ky=3); w=x*2*PI*9+3.2*(n-.5)*2+1.1*np.sin(y*9); a=ss(np.sin(w),.25,.98)*.55+.25*ss(m,.55,.75); a=a*np.sin(PI*np.clip(y,0,1))**.8*(.5+.5*n); save(sk,name,rgba(.75+.25*ss(np.sin(w),.5,1),np.clip(a,0,1)))
def wall(sk,name="wave",seed=9,rows_=4,n=6,lean=.38,frames=(5,8,11,13),tall=1.):
    """rolling dust wall for a ring, put together from the simulated smoke: tiles left-right, foot at the bottom, crest leans; 4 rows, fresh -> worn"""
    W,H=1024,1024//rows_; a=np.asarray(Image.open(SMK+"smoke_burst.png").convert("RGBA"),float); src=rgba(lift(a),a[...,3]/255); out=[]
    for i in range(rows_):
        r=np.random.default_rng(seed); C=Image.new("RGBA",(W*3,H),(200,200,200,0)); order=list(range(n)); r.shuffle(order)
        for layer in(1,0):
            for j in order:
                k=r.uniform(.50,1.08)*(1. if layer==0 else .85); f=int(np.clip(frames[i]+r.integers(-1,2),2,15)); cx,cy=f%4*256,f//4*256; c=Image.fromarray(src[cy:cy+256,cx:cx+256]); c=c.crop(c.getbbox() or (0,0,256,256)); w=int(W/n*1.9*k); h=int(H*.90*tall*k*(1+.03*i)); c=c.resize((w,h),Image.LANCZOS); c=c.transpose(Image.FLIP_LEFT_RIGHT) if r.random()<.5 else c; sh=int(h*lean); c=c.transform((w+sh,h),Image.AFFINE,(1,-lean*0+lean,-sh,0,1,0),Image.BICUBIC); x=int(W*(j+.5*layer+r.uniform(-.2,.2))/n)-w//2
                for dx in(0,W,2*W,3*W): t=Image.new("RGBA",C.size,(200,200,200,0)); t.paste(c,(x+dx-W//2,H-h+int(H*.05))); C=Image.alpha_composite(C,t)
        q=np.asarray(C.crop((W,0,2*W,H)),float); v=1-(np.arange(H)+.5)[:,None]/H; al=blur(q[...,3],1.6)/255; al=ss(al,.10,1.)*(1-ss(v,.93,1.)); m3=nz(H,W,7,seed+5,ky=2); al=al*(1-.80*ss(v+.45*(m3-.5),.38,.92))*(1-.55*ss(m3,.55,.75)*ss(v,.1,.4)); al=al*(1 if i<3 else .8); out.append(rgba(np.clip(blur(q[...,0],1.)/255*1.08,0,1),al))
    save(sk,name,np.concatenate(out,0))
def hot(d,core,mid,out_):
    """distance -> glow profile: bright core, coloured body, soft falloff"""
    return np.clip(1-ss(d,0,core),0,1)*.35+np.clip(1-ss(d,core*.6,mid),0,1)*.40+np.clip(1-ss(d,mid*.5,out_),0,1)**1.6*.25
def tone(sk,name="tone",seed=4,rows_=4):
    """ring of sound: v 0 inner .. 1 outer edge. hot front line, torn streaks behind it, tiles; 4 rows, fresh -> burnt out. alpha carries the glow"""
    W,H=1024,1024//rows_; out=[]; v=1-(np.arange(H)+.5)[:,None]/H
    for i in range(rows_):
        t=i/(rows_-1); lo=nz(H,W,7,seed,ky=1); st=nz(H,W,70,seed+1,ky=1.2); s2=nz(H,W,26,seed+2,ky=2); fr_=.80+.10*(lo-.5)+.03*(st-.5); d=np.abs(v-fr_); front=np.clip(1-d/.075,0,1)**1.1; body=np.clip((v-(.20+.35*t))/(fr_-.20-.35*t+1e-6),0,1)**1.7*(v<fr_); a=np.maximum(front,body*(.55+.75*ss(st*.6+s2*.4,.40,.62))); a=np.maximum(a,.35*np.exp(-(d/.10)**2)); er=ss(st*.45+lo*.55,.20+.50*t,.34+.50*t) if i else 1.; a=a*er; g=.42+.58*np.clip(front*1.1+body*.75*ss(st,.35,.7),0,1); out.append(rgba(np.clip(g,0,1),np.clip(a,0,1)*ss(v,.0,.08)*(1-ss(v,.95,1.))))
    save(sk,name,np.concatenate(out,0))
def flash(sk,name="flash",seed=3,N=256):
    """painted blow: soft hot heart, torn uneven rays, breaks up; 2x2 over its life"""
    y,x=(np.mgrid[0:N,0:N]+.5)/N*2-1; r=np.hypot(x,y); th=np.arctan2(y,x); out=[]; q=np.random.default_rng(seed); A=[(q.uniform(-PI,PI),q.uniform(.55,.95),q.uniform(.05,.13)) for _ in range(13)]
    for i in range(4):
        t=i/3; ray=np.zeros((N,N)); n1=nz(N,N,9,seed+4)
        for a,L,w in A: d=np.abs((th-a+PI)%(2*PI)-PI)*r; al=np.clip((r-.12-.45*t*L)/.12,0,1); k=np.clip(1-r/(L*(.55+.45*min(1,t*1.8+.2))),0,1); ray=np.maximum(ray,ss(w*k**.75*(1-.45*t)+.02*(n1-.5)*(k>0)-d,-.012,.022)*al*(k>.02))
        heart=np.clip(1-r*(1+.5*(n1-.5))/(.60-.22*t),0,1)**1.1*(1-.75*t); halo=np.clip(1-r/.95,0,1)**2.4*.45*(1-t*.8); a=np.clip(np.maximum(ray*(.95-.35*t),ss(heart,.0,.75))+halo,0,1); g=np.clip(.40+.60*np.maximum(ss(heart,.15,.95),ray*np.clip(1.05-r,0,1)),0,1); out.append(rgba(g,fade(a*ss(n1,.62*t-.15,.62*t+.05),12)))
    save(sk,name,cellgrid(out,2))
def flakes(sk,name="flake",seed=30,N=128):
    """bits of cooling bronze: curved shards, light from above, glowing rim; 2x2"""
    out=[]
    for k in range(4):
        q=np.random.default_rng(seed+k); n=6; P=[(.5+.40*q.uniform(.55,1)*math.cos(2*PI*i/n+k),.5+.34*q.uniform(.5,1)*math.sin(2*PI*i/n+k)) for i in range(n)]; a=poly(N,[P]); e=blur(a,5); y=np.mgrid[0:N,0:N][0]/N; g=.42+.30*(y<.5+.08*np.sin(np.arange(N)/9+k))+.10*(nz(N,N,6,seed+k)-.5); g=np.where(e<.62,1.,g); out.append(rgba(np.clip(g,0,1),a))
    save(sk,name,cellgrid(out,2))
def shard_flakes(sk,src,name="flake",seed=30,N=128,spots=((40,60),(300,120),(180,250),(400,300))):
    """bits of the painted thing itself: torn pieces cut from its own sheet (first cell), one glowing torn side; 2x2"""
    a=np.asarray(Image.open(f"{folder(sk)}/{src}.png").convert("RGBA"),float)/255; out=[]
    for k,(X,Y) in enumerate(spots):
        q=np.random.default_rng(seed+k); n=5; P=[(.5+.42*q.uniform(.5,1)*math.cos(2*PI*i/n+k),.5+.42*q.uniform(.45,1)*math.sin(2*PI*i/n+k)) for i in range(n)]; al=poly(N,[P]); g=np.asarray(Image.fromarray(np.uint8(a[Y:Y+96,X:X+96,0]*255)).resize((N,N),Image.LANCZOS),float)/255; e=blur(al,4); x=np.mgrid[0:N,0:N][1]/N; g=np.clip(g*1.1+(1-ss(e,.45,.92))*ss(x+.2*(nz(N,N,5,seed+k)-.5),.4,.8),0,1); out.append(rgba(g,al*ss(nz(N,N,14,seed+k)+e*.9,.55,.8)))
    save(sk,name,cellgrid(out,2))
def show_sheet(sk,names,out,tints,bg=(118,104,88),size=560):
    W=[]
    for nm,c in zip(names,tints):
        a=np.asarray(Image.open(f"{folder(sk)}/{nm}.png").convert("RGBA").resize((size,size),Image.LANCZOS),float)/255; b=np.array(bg)/255; W.append(np.clip((a[...,:3]*np.array(c)*a[...,3:]+b*(1-a[...,3:]))*255,0,255).astype(np.uint8))
    Image.fromarray(np.concatenate(W,1)).save(out,quality=88)
