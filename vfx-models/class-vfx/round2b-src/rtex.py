"""Roblox-ready textures for the class skills: PNG, square, <=1024, greyscale + alpha (white under the clear part, so no dark fringe).
python rtex.py <skill>      writes ../<class folder>/roblox/<skill>/*.png
A sheet for a mesh is cut in rows or cells (Decal.UVScale/UVOffset); a sheet for particles is 1x1, 2x2 or 4x4."""
import sys,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,ROOT+"/fuinjutsu-genjutsu/src")
from gen_tex import Canvas
PI=math.pi
SKILLS=dict(second_heart="ninjutsu-medical",shed_skin="ninjutsu-medical",paper_door="fuinjutsu-genjutsu",chalk_dog="fuinjutsu-genjutsu",moth_lantern="fuinjutsu-genjutsu",paper_crowd="fuinjutsu-genjutsu",hanging_scroll_b="fuinjutsu-genjutsu")
def folder(sk): p=f"{ROOT}/{SKILLS[sk]}/roblox/{sk}"; os.makedirs(p,exist_ok=True); return p
NOISE=np.asarray(Image.open(ROOT+"/fuinjutsu-genjutsu/src/tex/noise.png").convert("L"),float)/255
def noise(w,h,fx=1.,fy=1.,ox=0,oy=0):
    y,x=np.mgrid[0:h,0:w]; n=512
    u=(x/w*fx*n+ox)%n; v=(y/h*fy*n+oy)%n; a=u.astype(int)%n; b=v.astype(int)%n; fu=u-np.floor(u); fv=v-np.floor(v)
    g=lambda i,j:NOISE[j%n,i%n]
    return (g(a,b)*(1-fu)+g(a+1,b)*fu)*(1-fv)+(g(a,b+1)*(1-fu)+g(a+1,b+1)*fu)*fv
def ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def cov(c): return np.asarray(c.cov.resize((c.w,c.h),Image.LANCZOS),float)/255
def rgba(grey,alpha):
    g=np.clip(np.broadcast_to(grey,alpha.shape)*255,0,255).astype(np.uint8); a=np.clip(alpha*255,0,255).astype(np.uint8); return np.dstack([g,g,g,a])
def save(sk,name,arr):
    im=Image.fromarray(arr,"RGBA"); assert im.width==im.height<=1024,(name,im.size); im.save(f"{folder(sk)}/{name}.png"); print(name,im.size)
def stages(C,field,n,soft=.05,edge=.10,last=.92):
    """field 0..1: low values go first. returns fill[n], edge[n]"""
    F=[];E=[]
    for i in range(n):
        g=i/(n-1)*last*1.12-.10 if n>1 else -1
        al=ss(field,g,g+soft) if i else np.ones_like(C); F.append(C*al); E.append(C*al*(1-ss(field,g+soft*.6,g+edge)) if i else C*0)
    return F,E
def rows(L): return np.concatenate(L,0)
def margin(a,m=5):
    a=a.copy(); a[:m]=0; a[-m:]=0; return a
# ---------------------------------------------------------------- shared sheets
def brush(sk,n=8,seed=4,dry=.62,width=.74,name="brush"):
    """long tapered brush stroke, u 0 tail .. 1 head. <name>_fill / <name>_edge: n rows, whole -> worn away from the tail"""
    W,H=1024,1024//n; c=Canvas(W,H,3); f=np.linspace(0,1,160)
    c.stroke(np.c_[W-10-f*(W-20),H/2+3*np.sin(f*5)],H*width,0,1,press=lambda f:(min(1,f/.17)**.62)*(1-f)**.42+.015,dry=dry,seed=seed,bristles=34,wob=.02)
    C=margin(cov(c)); u=np.linspace(0,1,W)[None]; F,E=stages(C,.50*noise(W,H,3.,.35,seed*31)+.50*u,n)
    save(sk,name+"_fill",rgba(1.,rows(F))); save(sk,name+"_edge",rgba(1.,rows(E)))
def dust(sk,n=4,seed=77,name="dust",clumps=6,lean=95,flow=1.):
    """torn brush spray in clumps that lean along u, tiles left-right, no straight foot; n rows, whole -> worn"""
    W,H=1024,1024//n; c=Canvas(W,H,3); r=np.random.default_rng(seed); f=np.linspace(0,1,60)
    for k in range(clumps):
        x0=W*(k+r.uniform(-.18,.18))/clumps; big=r.uniform(.62,.93); m=int(r.integers(7,11))
        for i in range(m):
            q=(i/(m-1)-.5)*2; h=H*big*(1-.62*abs(q)**1.3)*r.uniform(.72,1.); w=r.uniform(20,46)*(1-.35*abs(q)); x=x0+q*W/clumps*.42; ln=flow*lean*(.5+h/H)+q*70; foot=H-10-r.uniform(0,26)*abs(q)
            P=np.c_[x+ln*f**1.7,foot-h*np.sin(f*PI*.5)**.9*(foot/H)]; sd=int(r.integers(1e6))
            for dx in(-W,0,W):
                if -190<x+dx<W+190: c.stroke(P+[dx,0],w,0,1,press=lambda f:min(1,.25+f/.12)*(1-f)**.66*(1.2-.35*math.sin(PI*f))+.03,dry=.42,seed=sd,wob=.05)
            if i%3==0:
                for dx in(-W,0,W): c.blot(x+ln*1.12+dx,max(9,foot-h-r.uniform(0,14)),r.uniform(2,5),1,seed=sd)
    C=margin(cov(c),4); v=np.linspace(1,0,H)[:,None]; F,_=stages(C,.72*noise(W,H,3,1,9)+.28*(1-v),n,edge=.16); save(sk,name,rgba(1.,rows(F)))
def poly(N,P,ss_=4,blur=0):
    im=Image.new("L",(N*ss_,N*ss_),0); d=ImageDraw.Draw(im)
    for p in P: d.polygon([(x*N*ss_,y*N*ss_) for x,y in p],fill=255)
    im=im.resize((N,N),Image.LANCZOS); return np.asarray(im.filter(ImageFilter.GaussianBlur(blur)) if blur else im,float)/255
def glint(sk,N=128,name="glint"):
    y,x=np.mgrid[0:N,0:N]; x=(x+.5)/N*2-1; y=(y+.5)/N*2-1
    w=lambda t:.075*np.clip(1-np.abs(t),0,1)**2.2; a=np.maximum(ss(w(y)-np.abs(x),-.004,.012),ss(w(x*1.35)-np.abs(y),-.004,.012)*(np.abs(x)<.74)); save(sk,name,rgba(1.,margin(a*(np.abs(x)<.97)*(np.abs(y)<.97),2)))
# ---------------------------------------------------------------- tipping stone
def tipping_stone():
    sk="tipping_stone"; brush(sk); glint(sk); r=np.random.default_rng(8)
    # seam: outline of the slab plus its cross cracks; u runs from the stomp to the far end. 8 rows: 4 running, 1 whole, 3 breaking
    import tipping_shape as T
    W,H=1024,128; im=Image.new("L",(W*4,H*4),0); d=ImageDraw.Draw(im); X=lambda p:((p[0]-T.X0)/(T.X1-T.X0)*(W-16)*4+32,(.5-p[1]/(T.W*1.12))*H*4)
    def line(P,w0,w1):
        P=[X(p) for p in P]; n=len(P)
        for i in range(n-1):
            w=int(w0+(w1-w0)*i/max(1,n-1)); d.line([P[i],P[i+1]],fill=255,width=w); d.ellipse([P[i+1][0]-w/2,P[i+1][1]-w/2,P[i+1][0]+w/2,P[i+1][1]+w/2],fill=255)
    for s in(1,-1): line([(x,s*(T.W/2-.01)+.012*math.sin(x*9+s)) for x in np.linspace(T.X0,T.X1,60)],24,15)
    for i,c in enumerate(T.CUTS):
        line(c,17,17); m=c[len(c)//2]
        for s in(1,-1): line([m,(m[0]+s*.12,m[1]+.10*s),(m[0]+s*.27,m[1]+.07*s),(m[0]+s*.40,m[1]+.17*s)],12,3)
    line([(T.X1-.02,-T.W/2),(T.X1-.02,T.W/2)],15,15); line([(T.X0+.02,-T.W/2),(T.X0+.02,T.W/2)],15,15)
    C=margin(np.asarray(im.resize((W,H),Image.LANCZOS),float)/255,3); u=np.linspace(0,1,W)[None]; nz=noise(W,H,4,.5,40); R=[]
    for k in(.22,.45,.68,.88): R.append(C*ss(k-u+(nz-.5)*.10,0,.02))
    R.append(C); F,_=stages(C,noise(W,H,5,.6,77),4); R+=F[1:]; save(sk,"seam",rgba(1.,rows(R)))
    # pit: torn hole under the slab with short cracks around, fits the slab length
    N=512; im=Image.new("L",(N*3,N*3),0); d=ImageDraw.Draw(im); q=[]
    fx=lambda x,y:(N*3*(.5+x*.5),N*3*(.5+y*.5))
    M=90
    for i in range(M):
        a=2*PI*i/M; c,s=math.cos(a),math.sin(a); k=1/max(abs(c)/.84,abs(s)/.62); k*=1+r.uniform(-.05,.05); q.append(fx(c*k,s*k))
    d.polygon(q,fill=255)
    for i in range(30):
        a=2*PI*(i+r.uniform(-.3,.3))/30; c,s=math.cos(a),math.sin(a); k=1/max(abs(c)/.80,abs(s)/.58); L=r.uniform(.10,.30); n=np.array([-s,c]); p=np.array([c,s])*k; w=r.uniform(.022,.05)
        m=p*(1+L*.5)+n*r.uniform(-.05,.05); e=p*(1+L)+n*r.uniform(-.05,.05); d.polygon([fx(*(p*.96+n*w)),fx(*(m+n*w*.45)),fx(*np.clip(e,-.97,.97)),fx(*(m-n*w*.45)),fx(*(p*.96-n*w))],fill=255)
    save(sk,"pit",rgba(1.,np.asarray(im.resize((N,N),Image.LANCZOS),float)/255))
    # chips: 2x2 particle sheet of faceted stone chips, three tones
    N=256; out=np.zeros((2*N,2*N,4),np.uint8); out[...,:3]=255
    for k in range(4):
        q=np.random.default_rng(20+k); n=6; im=Image.new("L",(N*4,N*4),0); g=Image.new("L",(N*4,N*4),150); d=ImageDraw.Draw(im); e=ImageDraw.Draw(g)
        P=[(N*4*(.5+.40*q.uniform(.72,1)*math.cos(2*PI*i/n+.3*k)),N*4*(.5+.31*q.uniform(.72,1)*math.sin(2*PI*i/n+.3*k))) for i in range(n)]; c=(N*4*(.5+q.uniform(-.08,.08)),N*4*(.45+q.uniform(-.06,.06)))
        d.polygon(P,fill=255)
        for i in range(n):
            a,b=P[i],P[(i+1)%n]; m=((a[1]+b[1])/2/(N*4)-.5); e.polygon([a,b,c],fill=int(np.clip(165-330*m+q.uniform(-14,14),70,255)))
        out[k//2*N:k//2*N+N,k%2*N:k%2*N+N]=rgba(np.asarray(g.resize((N,N),Image.LANCZOS),float)/255,np.asarray(im.resize((N,N),Image.LANCZOS),float)/255)
    save(sk,"chips",out)
    # stone: top half = paving face with light worn rim, bottom half = layered side. opaque, tinted by SurfaceAppearance.Color
    N=512; y,x=np.mgrid[0:N,0:N]/N; n2=noise(N,N,8,8,60); im=Image.new("L",(N*3,N*3),0); d=ImageDraw.Draw(im); q=np.random.default_rng(6)
    for i in range(46):      # short chisel marks, all roughly one way
        X,Y=q.uniform(0,N*3),q.uniform(0,N*1.5); L=q.uniform(30,150); g_=q.normal(.35,.12); d.line([(X,Y),(X+L*math.cos(g_),Y+L*math.sin(g_))],fill=int(q.uniform(90,255)),width=int(q.uniform(4,11)))
    ch=np.asarray(im.resize((N,N),Image.LANCZOS),float)/255; t=.80+.05*(noise(N,N,.6,.6,5)-.5)-.17*ch-.06*ss(n2,.80,.84); la=noise(N,N,.8,7,20); st=.50+.10*ss(la,.46,.50)-.12*ss(la,.78,.80); g=np.where(y<.5,t,st); g=np.where((y>.085)&(y<.135),1.,g); save(sk,"stone",rgba(g,np.ones_like(g)))
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
