"""Round 2 brushes: strokes with two tones in one sheet (light core, dark rim) and wear that runs along the bristles.
Same layout as round 1: 8 rows, u 0 tail .. 1 head, row 0 whole -> row 7 nearly gone; <name>_fill and <name>_edge."""
from rtex import *
def fr(h,w,fv,fu,seed): return noise(w,h,fu,fv,(seed*97)%int(500-fu*512) if fu<.9 else 0,(seed*53)%512)
def norm(a): return (a-a.min())/(a.max()-a.min()+1e-9)
def ink(sk,name="brush",seed=1,kind="slash",rim=.34,n=8,fray=1.,edge=True):
    """kind: slash = sharp both ends, one crisp side, one frayed (sword); slab = blunt loaded brush, square head (fist); fold = straight cut facets (paper)"""
    W,H=1024,1024//n; K=3; w,h=W,H*K; u=((np.arange(w)+.5)/w)[None]; v=(((np.arange(h)+.5)/h)*2-1)[:,None]
    st=norm(fr(h,w,.42,.10,seed)); st2=norm(fr(h,w,.95,.16,seed+5)); lo=norm(fr(h,w,.05,.6,seed+9)); st3=norm(fr(h,w,1.6,.07,seed+3)); one=np.ones((h,1))
    if kind=="slash": top=.80*np.sin(PI*np.clip(u*.94+.03,0,1)**.80)**.85; bot=.70*np.sin(PI*np.clip(u*.98+.01,0,1)**.95)**.95; f1,f2=.05,.30
    elif kind=="slab": e=np.clip(u/.16,0,1)**.55*(1-.16*ss(u,.80,1.0)); top=.82*e; bot=.80*e; f1,f2=.16,.26
    else:
        k=np.array([0,.10,.34,.60,.82,1.]); top=np.interp(u,k,[.02,.34,.60,.86,.70,.0]); bot=np.interp(u,k,[.02,.22,.66,.56,.84,.0]); f1,f2=.0,.05
    edge_t=top*(1-f1*fray*(st*.7+lo*.5)); edge_b=bot*(1-f2*fray*(st*.8+lo*.5)); d=np.where(v<0,edge_t+v,edge_b-v)     # distance to the rim, + is inside
    al=ss(d,-.012,.012)
    dry=(1-ss(u,.02,.62))*(.62 if kind!="fold" else .25)+(ss(v,-.1,.9)*.22 if kind=="slash" else ss(np.abs(v),.35,1.)*.16 if kind=="slab" else 0)
    if kind=="slab": dry=dry+ss(u+.10*(lo-.5)+.09*(st3-.5),.90,.985)*1.1
    al=al*ss(st*.62+st2*.38,dry-.045,dry+.03)
    r=np.random.default_rng(seed)       # loose bristles beside the stroke
    for i in range({"slash":7,"slab":9,"fold":3}[kind]):
        a=r.uniform(.0,.55); L=r.uniform(.16,.42); q=np.clip((u-a)/L,0,1); s=1 if kind=="slash" else r.choice((-1,1)); base=np.interp(np.clip(a+L*.5,0,1),u[0],(bot if s>0 else top)[0]); y=s*(base+r.uniform(.03,.13)); wd=r.uniform(.012,.035)*np.sin(PI*q)**.6
        al=np.maximum(al,ss(wd-np.abs(v-y-.03*np.sin(u*6+i)),-.004,.010)*(q>0)*(q<1))
    # tones: bright core, dark rim on the frayed side, dark dry streaks towards the tail
    if kind=="fold": lit=ss(d,.03,.05); g=np.where(v<.10*np.sin(u*9)-.05,1.,.60)*lit+rim*(1-lit)
    else: g=rim+(1-rim)*ss(d,.05,.15)*(1-.50*ss(st3+.30*ss(v,-.3,.8)-.42*u+.25*(st-.5),.52,.60))*(1-.30*ss(st2-.2*u,.60,.64))
    if kind=="slash": g=np.maximum(g,(1-ss(np.abs(v+.18*np.sin(PI*u)),.03,.05))*(u>.12))     # one clean light line along the edge
    field=norm(.62*st+.30*(u*one)+.16*lo) if kind!="fold" else norm(.55*(np.floor((u+v*.22)*9)%3/3)+.5*u+0*lo)
    F=[];E=[];G=[]; dn=lambda a:a.reshape(H,K,W).mean(1); g=dn(g*one)
    for i in range(n):
        c=np.quantile(field,min(.93,i/(n-1)*.95)) if i else -1; a=al*(ss(field,c,c+.03) if i else 1); a2=al*ss(field,c-.02,c+.01)*(1-ss(field,c+.035,c+.075)) if i else al*0
        F.append(margin(dn(a),3)); E.append(margin(dn(a2),3)); G.append(g)
    save(sk,name+"_fill",rgba(rows(G),rows(F)))
    if edge: save(sk,name+"_edge",rgba(1.,rows(E)))
def preview(sk,names,out,cols=((255,150,30),(150,205,255),(60,110,255)),size=640):
    W=[]
    for i,nm in enumerate(names):
        im=Image.open(f"{folder(sk)}/{nm}.png").convert("RGBA"); a=np.asarray(im,float)/255; c=np.array(cols[i%len(cols)])/255; W.append(np.asarray(Image.fromarray(np.clip((a[...,:3]*c*a[...,3:]+.42*(1-a[...,3:]))*255,0,255).astype(np.uint8)).resize((size,size))))
    Image.fromarray(np.concatenate(W,1)).save(out,quality=88)
