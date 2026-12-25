# Greyscale textures: puff flipbooks (8x8), crack map. numpy only.
import numpy as np, sys, os
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates, distance_transform_edt
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"textures-v2")
F=8; S=384; SS=2; n=S*SS
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(rng,shape,sig,wrap="wrap"):
    z=gaussian_filter(rng.standard_normal(shape),sig,mode=wrap); return z/z.std()
yy,xx=np.mgrid[0:n,0:n]; X=(xx+.5)/n*2-1; Y=1-(yy+.5)/n*2
def puff(seed,kind):
    rng=np.random.default_rng(seed)
    wx,wy=[noise(rng,(n,n),n*.06)*.030+noise(rng,(n,n),n*.022)*.004 for _ in range(2)]
    th=rng.uniform(-.6,.6); br=noise(rng,(n,n),(n*.009,n*.030))*.55+noise(rng,(n,n),n*.020); br/=br.std()
    m=int(rng.integers(5,8)) if kind=="puff" else 5
    L=[]
    for i in range(m):
        if kind=="puff":
            a=2*np.pi*i/m+rng.uniform(-.3,.3); d=rng.uniform(.34,.58); r=rng.uniform(.20,.42)
        else:                                   # low wide roller that leans outward (+x)
            a=np.pi*(i/(m-1)); d=rng.uniform(.30,.48); r=rng.uniform(.22,.36)
        L.append([a,d,r,rng.uniform(-.25,.25),rng.uniform(.24,.44),rng.uniform(-.7,.7),rng.uniform(.75,1.05)])
    L.append([0,0,.44,.25,.30,rng.uniform(-3,3),.8]); ga=rng.uniform(-2.4,-.7)
    big=noise(rng,(n,n),(n*.05,n*.09))
    sheet=np.zeros((F*S,F*S,2),np.float32); light=np.array([-.50,.68,.54]); light/=np.linalg.norm(light)
    for f in range(F*F):
        t=f/(F*F-1); g=1-(1-min(1,t/.55))**2.6; spin=.55*t
        H=np.full((n,n),-9.); idx=np.zeros((n,n),int); A=np.zeros((n,n),bool); NX=np.zeros((n,n));NY=np.zeros((n,n));NZ=np.ones((n,n)); E=np.zeros((n,n))
        wk=1-.75*ss(.25,.8,t); _r=np.hypot(X,Y); tw=(.25+2.3*t)*np.clip(1.05-_r,0,1)**1.1; _c,_s=np.cos(tw),np.sin(tw); px=(X*_c-Y*_s)+wx*wk*1.3; py=(X*_s+Y*_c)*(1.0+.10*np.sin(ga))+wy*wk*1.3
        for a,d,r,z,t0,ha,hr in L:
            dd=d*(.30+.70*g)*(1+.16*t); cx=np.cos(a+spin)*dd; cy=np.sin(a+spin)*dd*(1 if kind=="puff" else .85)-(0 if kind=="puff" else .22)
            rr=r*(.42+.58*g)*(1+.05*t)
            dx=px-cx; dy=py-cy; q=dx*dx+dy*dy; ins=q<rr*rr
            k=np.clip((t-t0)/(.97-t0),0,1)                      # hole opens in the lump, leaves a crescent, crescent thins to nothing
            if k>0:
                hx=cx+np.cos(a+spin+np.pi+ha)*rr*(.58-.40*k); hy=cy+np.sin(a+spin+np.pi+ha)*rr*(.58-.40*k)
                hrad=rr*1.26*k**.62
                ins&=~(((px-hx)**2+(py-hy)**2)<(hrad*(1+.035*br*min(1,k*2)))**2)
            hz=np.sqrt(np.maximum(rr*rr-q,0))+z*.5
            up=ins&(hz>H); H[up]=hz[up]; NX[up]=(dx/rr)[up]; NY[up]=(dy/rr)[up]; NZ[up]=np.sqrt(np.maximum(1-q/(rr*rr),0))[up]; A|=ins
        gk=np.clip((t-.13)/.76,0,1); gr_=.98*gk**.75; A&=~(((px-np.cos(ga)*(.50-.42*gk))**2+(py-np.sin(ga)*(.50-.42*gk))**2)<(gr_*(1+.12*br))**2); rad=np.clip(1-(X**2+Y**2)/.95,0,1)**.5; body=X*light[0]+Y*light[1]+rad*light[2]; lam=.42*(NX*light[0]+NY*light[1]+NZ*light[2])+.62*body+.13*big+.05*br
        tone=.16+.26*ss(.05,.13,lam)+.26*ss(.40,.48,lam)+.24*ss(.72,.80,lam)
        tone=gaussian_filter(tone,2.0)
        al=A.astype(np.float32); 
        im=np.stack([tone,al],-1).reshape(S,SS,S,SS,2).mean((1,3))
        r0,c0=divmod(f,F); sheet[r0*S:(r0+1)*S,c0*S:(c0+1)*S]=im
    a=sheet[...,1]; c=sheet[...,0]
    Image.fromarray((np.stack([c,c,c,a],-1)*255+.5).astype(np.uint8),"RGBA").save(f"{OUT}/puff{seed}.png")
def sweep(seed):
    """one brushed dust stroke: whips round an arc, then thins from the inside out into a hairline curl"""
    rng=np.random.default_rng(100+seed); a0=rng.uniform(1.5,2.3); span=rng.uniform(3.4,5.2); R0=rng.uniform(.60,.68); wid=rng.uniform(.26,.42)
    wob=noise(rng,(n,n),n*.06)*.022; ex=rng.uniform(1.0,1.45); r=np.hypot(X,Y*ex)+wob; th=np.arctan2(Y*ex,X)
    q0=np.mod(a0-th,2*np.pi)/span                              # 0 at the start of the stroke, 1 at its full reach
    pol=noise(rng,(512,512),(8,30)); st=map_coordinates(pol,[np.clip((r-.1)*560,0,511),(q0*span/(2*np.pi)*512)%512],order=1,mode="wrap")
    rag=noise(rng,(512,512),(5,16)); rg=map_coordinates(rag,[np.clip((r-.1)*560,0,511),(q0*span/(2*np.pi)*512)%512],order=1,mode="wrap")
    sheet=np.zeros((F*S,F*S,2),np.float32)
    for f in range(F*F):
        t=f/(F*F-1); head=1-(1-min(1,t/.34))**2.4; tail=ss(.48,1.08,t)*.90; rr=R0*(.62+.38*(1-(1-t)**2.4))*(1.12-.50*np.clip(q0,0,1))
        q=(q0-tail)/max(head-tail,1e-3); body=np.where((q>0)&(q<1),np.clip(q,0,1)**.55*np.clip(1-q,0,1)**.42*1.75,0)
        w=wid*body*(.30+.70*ss(.02,.34,t))*(1-ss(.36,.98,t)*.92); d=(r-rr)                                  # outer edge stays, inside erodes
        inner=-w*(1-.0*t)+rag.std()*rg*.010; al=(d<w*.22)&(d>inner)&(body>0.02)&(w>.004)
        v=np.clip((d+w)/(w*1.22+1e-4),0,1); tone=.24+.24*(v+.13*st>.34)+.24*(v+.13*st>.68)+.16*(v+.10*st>.98); tone=gaussian_filter(tone,1.6)
        im=np.stack([tone,al.astype(np.float32)],-1).reshape(S,SS,S,SS,2).mean((1,3)); r0,c0=divmod(f,F); sheet[r0*S:(r0+1)*S,c0*S:(c0+1)*S]=im
    a=sheet[...,1]; c=sheet[...,0]; Image.fromarray((np.stack([c,c,c,a],-1)*255+.5).astype(np.uint8),"RGBA").save(f"{OUT}/puff{seed}.png")
def cracks():
    from scipy.spatial import Voronoi
    rng=np.random.default_rng(12); W=4096; span=52.0; k=W/span   # 52 x 52 studs, centre = wall centre
    im=Image.new("F",(W,W),0); arr=Image.new("F",(W,W),9.); d=ImageDraw.Draw(im); d2=ImageDraw.Draw(arr)
    P=lambda p:(W/2+p[0]*k,W/2-p[1]*k)
    def dist(p):                                         # distance outside the wall footprint
        return np.hypot(max(0,abs(p[0])-6.2),max(0,abs(p[1])-1.4)*1.15)
    def corr(p):                                         # corridor from the caster's hand
        return abs(p[0]-.5*np.sin(p[1]*1.3)) if -8.8<p[1]<-1 else 9
    pts=[]
    while len(pts)<620:
        c=rng.uniform(-17,17,2); dd=min(dist(c),corr(c)*1.3+1.0); r=.62+.17*dd
        if all(np.hypot(*(c-q))>r for q in pts[-620:]): pts.append(c)
        elif rng.random()<.0006: break
    V=Voronoi(np.array(pts)); vv=V.vertices
    def width(p):
        a=max(0,1-dist(p)/(7.6+1.6*np.sin(np.arctan2(p[1],p[0])*5+1)))**1.35*.20
        b=max(0,1-corr(p)/1.5)*.075
        return max(a*(.62 if dist(p)<.3 else 1),b)
    keep=[]
    for (i,j) in V.ridge_vertices:
        if i<0 or j<0: continue
        p,q=vv[i],vv[j]; m=(p+q)/2
        if max(abs(m))>18: continue
        out=np.array([m[0]*.5,m[1]]); out/=max(np.hypot(*out),1e-6); al=abs(np.dot((q-p)/max(np.hypot(*(q-p)),1e-6),out))
        dd=dist(m); pr=.80-.06*dd+.35*(al-.55)*min(1,dd/3)
        if corr(m)<1.4: pr=max(pr,.8)
        if width(m)>0 and rng.random()<pr: keep.append((i,j))
    par={}
    def root(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    for i,j in keep: par[root(i)]=root(j)
    big={}
    for i,j in keep: big[root(i)]=big.get(root(i),0)+1
    keep=[(i,j) for i,j in keep if big[root(i)]>14]
    deg={}
    for e in keep:
        for v in e: deg[v]=deg.get(v,0)+1
    jit={v:rng.uniform(.35,1.55) for v in deg}
    for i,j in keep:
        p,q=vv[i],vv[j]; ln=np.hypot(*(q-p)); 
        if ln<1e-3: continue
        nrm=np.array([-(q-p)[1],(q-p)[0]])/ln
        w0=width(p)*jit[i]*(deg[i]>1); w1=width(q)*jit[j]*(deg[j]>1)
        tm=lambda c: .30+dist(c)/20 if corr(c)>1.5 or dist(c)<1.0 else (c[1]+8.8)/30
        mid=(p+q)/2+nrm*rng.uniform(-.10,.10)*ln; wm=max((w0+w1)/2*rng.uniform(.7,1.1),.012)
        for a,b,x,y in ((p,mid,w0,wm),(mid,q,wm,w1)):
            nn=np.array([-(b-a)[1],(b-a)[0]])/np.hypot(*(b-a)); T=(tm(a)+tm(b))/2; g=nn*.3
            d.polygon([P(a+nn*x),P(b+nn*y),P(b-nn*y),P(a-nn*x)],fill=1)
            d2.polygon([P(a+nn*x+g),P(b+nn*y+g),P(b-nn*y-g),P(a-nn*x-g)],fill=float(T))
    m=np.asarray(im); t=np.asarray(arr); dd=distance_transform_edt(m<.5)/k
    out=np.stack([gaussian_filter(m,.8),np.clip(t/1.2,0,1),np.clip(dd,0,1)],-1)
    Image.fromarray((out*255+.5).astype(np.uint8)).save(f"{OUT}/cracks.png")
if __name__=="__main__":
    j=sys.argv[1]
    cracks() if j=="cracks" else sweep(int(j)) if int(j)>5 else puff(int(j),"puff" if int(j)<4 else "roll")

