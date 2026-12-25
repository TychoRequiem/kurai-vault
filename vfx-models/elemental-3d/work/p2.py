exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\models\make_textures.py",[
("lam=NX*light[0]+NY*light[1]+NZ*light[2]+.060*br+.16*Y","rad=np.clip(1-(X**2+Y**2)/.95,0,1)**.5; body=X*light[0]+Y*light[1]+rad*light[2]; lam=.42*(NX*light[0]+NY*light[1]+NZ*light[2])+.62*body+.13*big+.05*br"),
("tone=.16+.26*ss(.02,.14,lam)+.26*ss(.42,.54,lam)+.24*ss(.80,.92,lam)","tone=.16+.26*ss(.05,.13,lam)+.26*ss(.40,.48,lam)+.24*ss(.72,.80,lam)"),
("    sheet=np.zeros((F*S,F*S,2)","    big=noise(rng,(n,n),(n*.05,n*.09))\n    sheet=np.zeros((F*S,F*S,2)"),
("def cracks():",'''def sweep(seed):
    """one brushed dust stroke: whips round an arc, then thins from the inside out into a hairline curl"""
    rng=np.random.default_rng(100+seed); a0=rng.uniform(1.5,2.3); span=rng.uniform(3.0,4.3); R0=rng.uniform(.60,.68); wid=rng.uniform(.26,.36)
    wob=noise(rng,(n,n),n*.06)*.022; r=np.hypot(X,Y*1.12)+wob; th=np.arctan2(Y*1.12,X)
    q0=np.mod(a0-th,2*np.pi)/span                              # 0 at the start of the stroke, 1 at its full reach
    pol=noise(rng,(512,512),(3.2,34)); st=map_coordinates(pol,[np.clip((r-.1)*560,0,511),(q0*span/(2*np.pi)*512)%512],order=1,mode="wrap")
    rag=noise(rng,(512,512),(5,16)); rg=map_coordinates(rag,[np.clip((r-.1)*560,0,511),(q0*span/(2*np.pi)*512)%512],order=1,mode="wrap")
    sheet=np.zeros((F*S,F*S,2),np.float32)
    for f in range(F*F):
        t=f/(F*F-1); head=1-(1-min(1,t/.42))**2.2; tail=ss(.30,1.0,t)*.92; rr=R0*(.62+.38*(1-(1-t)**2.4))
        q=(q0-tail)/max(head-tail,1e-3); body=np.where((q>0)&(q<1),np.clip(q,0,1)**.55*np.clip(1-q,0,1)**.42*1.75,0)
        w=wid*body*(1-ss(.30,.98,t)*.93); d=(r-rr)                                  # outer edge stays, inside erodes
        inner=-w*(1-.0*t)+rag.std()*rg*.028; al=(d<w*.22)&(d>inner)&(body>0.02)&(w>.004)
        v=np.clip((d+w)/(w*1.22+1e-4),0,1); tone=.18+.26*(v+.16*st>.30)+.26*(v+.20*st>.60)+.22*(v+.22*st>.90); tone=gaussian_filter(tone,1.6)
        im=np.stack([tone,al.astype(np.float32)],-1).reshape(S,SS,S,SS,2).mean((1,3)); r0,c0=divmod(f,F); sheet[r0*S:(r0+1)*S,c0*S:(c0+1)*S]=im
    a=sheet[...,1]; c=sheet[...,0]; Image.fromarray((np.stack([c,c,c,a],-1)*255+.5).astype(np.uint8),"RGBA").save(f"{OUT}/puff{seed}.png")
def cracks():'''),
('cracks() if j=="cracks" else puff','cracks() if j=="cracks" else sweep(int(j)) if int(j)>5 else puff'),
])
sub(W+r"\work\tex.ps1",[("0,1,2,3,4,5,'cracks'","0,1,2,3,4,5,6,7,8"),("cracks.png').crop((700,700,3400,3400)).resize((1000,1000)).getchannel(0).convert('RGB')","puff6.png');bg3=Image.new('RGBA',c.size,(60,62,90,255));bg3.alpha_composite(c);c=bg3.convert('RGB').resize((1000,1000))")])
sub(W+r"\earth.py",[
("for i in range(6):\n        im=g.n","for i in range(9):\n        im=g.n"),
("return g.out(col,g.mul(g.step(A_,.15,.85),g.attr(\"op\")))","P3=g.n('ShaderNodeNewGeometry').outputs['Position']; gz=g.add(g.xyz(P3)[2],g.mul(g.sub(g.noise(P3,1.1,2,.5),.5),1.1)); soft=g.step(gz,.02,.32)\n    return g.out(col,g.mul(g.mul(g.step(A_,.15,.85),soft),g.attr(\"op\")))"),
("var=R.randrange(6) if var is None else var","var=R.randrange(6) if var is None else (R.choice([6,7,8]) if var=='s' else var)"),
("rot=R.uniform(-.5,.5) if rot is None","rot=(R.uniform(-3,3) if var=='s' else R.uniform(-.5,.5)) if rot is None"),
# fewer balls, more strokes
("for i in range(64):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/64","for i in range(44):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/44"),
("for i in range(34):\n    x=R.uniform(-6.6,6.6)","for i in range(26):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/26; p=rim(a,7.8,3.2); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_RISE+.04+.025*abs(p.x)+R.uniform(0,.35),R.uniform(.60,.95),p+Vector((0,0,R.uniform(.8,3.6))),d*R.uniform(5,13)+Vector((0,0,R.uniform(2,7))),R.uniform(1.6,3.0),pal(),'s')\nfor i in range(28):\n    x=R.uniform(-6.6,6.6)"),
("R.uniform(2,8)),R.uniform(.7,1.5),pal(),up=-1.2)","R.uniform(2,8)),R.uniform(1.0,2.0),pal(),R.choice(['s','s',None]),up=-1.2,op=.95)"),
("R.uniform(4,9)),R.uniform(.6,1.1),0,up=-2)","R.uniform(4,9)),R.uniform(.9,1.6),0,'s',up=-2)"),
("R.uniform(.35,.6),pal(),op=.9)","R.uniform(.35,.6),pal(),'s',op=.9)"),
("R.uniform(-1,3)),R.uniform(.5,1.0),pal(),up=-2)","R.uniform(-1,3)),R.uniform(.7,1.4),pal(),R.choice(['s',None]),up=-2)"),
("for i in range(18):\n    x=R.uniform(-6,6)","for i in range(22):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/22; p=rim(a,7.4,3.2); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_CRUM+.25+R.uniform(0,.55),R.uniform(.55,.9),p+Vector((0,0,R.uniform(.8,3.2))),d*R.uniform(5,12)+Vector((0,0,R.uniform(1,6))),R.uniform(1.5,2.7),pal(),'s')\nfor i in range(18):\n    x=R.uniform(-6,6)"),
("; crown(6.3,2.2,6.8,T_RISE+.10,.34,.02,k=3.4,base=.05,dirt=1)",""),("crown(6.3,2.2,6.8,T_RISE+.10,.34,.02,k=3.4,base=.05,dirt=1)",""),
("g.mul(e,.80),col","g.mul(e,.72),col"),
("d=30.5-1.8*f; tgt=Vector((-.6,-2.6,3.9))","d=32.0-1.8*f; tgt=Vector((.7,-2.4,3.8))"),
("puffs=[]; quad","ONLY=os.environ.get('ONLY',''); puffs=[]; quad"),
("on=0<=q<1; vis(d[\"o\"],on)\n        if on:\n            a=t-d[\"t0\"]","on=0<=q<1 and ONLY!='shell'; vis(d[\"o\"],on)\n        if on:\n            a=t-d[\"t0\"]"),
])
