W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)>=1,("MISSING",a[:70]); s=s.replace(a,b)
    open(p,"w").write(s)
# --- geometry: every level wanders in angle and radius, so faces break into facets instead of straight boards
sub(W+r"\models\make_rocks.py",[
("    zs.append(h)\n","""    zs.append(h)
    full=[]                                        # extra break levels between the ledges
    for a,b in zip(zs,zs[1:]):
        full.append((a,0)); 
        if b-a>1.7: full+= [(a+(b-a)*rng.uniform(.35,.65),1)]
    full.append((zs[-1],0)); kinds=dict(full); base_z=set(zs)
"""),
("    for i,z in enumerate(zs):\n        t=max(0,z)/h\n        if i>0 and i%2==0 and i<len(zs)-1:","    da=[0.]*n; dr=[1.]*n; i=-1\n    for z,extra in full:\n        t=max(0,z)/h; i+=0 if extra else 1\n        if extra: da=[rng.uniform(-.17,.17) for _ in range(n)]; dr=[rng.uniform(.88,1.13) for _ in range(n)]\n        if not extra and i>0 and i%2==0 and i<len(zs)-1:"),
("(ox+math.cos(a)*b*f*s*w/2*rng.uniform(.97,1.03), oy+math.sin(a)*b*f*s*d/2*rng.uniform(.97,1.03)) for a,b,f in zip(ang,base,fac)","(ox+math.cos(a+q)*b*f*s*k*w/2*rng.uniform(.98,1.02), oy+math.sin(a+q)*b*f*s*k*d/2*rng.uniform(.98,1.02)) for a,b,f,q,k in zip(ang,base,fac,da,dr)"),
("nchip=7,nfr=10,steps=4,nnotch=4","nchip=10,nfr=10,steps=3,nnotch=4"),("nchip=5,nfr=5,steps=2,nnotch=2","nchip=8,nfr=5,steps=2,nnotch=2"),
("rng.uniform(-.1,.55)))\n","rng.uniform(-.25,.8)))\n"),
])
sub(W+r"\models\make_textures.py",[
("px=X+wx*(1+.8*t); py=Y+wy*(1+.8*t)","wk=1-.75*ss(.25,.8,t); px=X+wx*wk; py=Y+wy*wk"),
("tone=.10+.28*(lam>.10)+.30*(lam>.46)+.32*(lam>.80)","tone=.16+.26*ss(.02,.14,lam)+.26*ss(.42,.54,lam)+.24*ss(.80,.92,lam)"),
("rr*1.24*k**.55","rr*1.26*k**.62"),
("tone=gaussian_filter(tone,1.1)","tone=gaussian_filter(tone,2.0)"),
])
sub(W+r"\earth.py",[
# rock paint: big calm planes, broken strata, uneven chipped edges
("tone=g.add(g.mul(L,.66),g.add(g.mul(g.sub(streak,.5),.50),g.add(g.mul(g.sub(dab,.5),.34),g.mul(g.sub(strata,.5),.42))))",
 "wn=g.n('ShaderNodeTexWhiteNoise',noise_dimensions='4D'); g.put(wn.inputs['Vector'],geo.outputs['True Normal']); g.put(wn.inputs['W'],sd); facet=wn.outputs['Value']\n    tone=g.add(g.mul(L,.70),g.add(g.mul(g.sub(streak,.5),.13),g.add(g.mul(g.sub(dab,.5),.36),g.add(g.mul(g.sub(strata,.5),.20),g.mul(g.sub(facet,.5),.13)))))"),
("g.mul(x,1.9),sd),g.mul(y,1.9),g.mul(z,.42)","g.mul(x,1.1),sd),g.mul(y,1.1),g.mul(z,.45)"),
("wob=g.mul(g.sub(fine,.44),.34)","wear=g.noise(P,.95,2,.5); wob=g.add(g.mul(g.sub(fine,.5),.10),g.mul(g.sub(.52,wear),.42))"),
("g.step(g.sub(edge(\"ecv\"),wob),.075,.045)","g.step(g.add(edge(\"ecv\"),wob),.070,.045)"),
("g.mul(e,.85),col,g.mix(g.step(tone,.16,.42),lin(\"9a5a29\"),lin(\"f6cf86\"))","g.mul(e,.80),col,g.mix(g.step(tone,.10,.46),lin(\"8a5026\"),lin(\"f3c97e\"))"),
("extension='CLIP',interpolation='Cubic'","extension='EXTEND',interpolation='Cubic'"),
("n2=g.noise(g.vec(g.mul(x,.55),g.mul(y,1.5),0),.55,3,.55)","n2=g.noise(g.vec(g.mul(x,.8),g.mul(y,1.0),0),.42,3,.55)"),
("g.mul(g.sub(n1,.5),.42),g.add(g.mul(g.sub(n2,.5),.34)","g.mul(g.sub(n1,.5),.36),g.add(g.mul(g.sub(n2,.5),.24)"),
("g.step(d,40,170),col,lin(\"a89aa8\")","g.step(d,34,200),col,lin(\"c2b0b8\")"),("(0,\"c9b8bd\"),(.05,\"b3a5b8\")","(0,\"c2b0b8\"),(.055,\"b0a2b6\")"),
# dust: closer tones, quick clean fade of the last arcs
('PAL=[("6d4022","a9702f","d9a24a","f4cf85"),("4a291b","7c4a25","ad7434","d6a259"),("44241d","6f3c2a","965a39","bd8255")]','PAL=[("93602f","b8813c","d3a052","e9c482"),("6a4228","88572f","a8713c","c69253"),("5f392b","7d4c37","9c6547","ba8460")]'),
("setp(o,f=min(63,q*64)); o.update_tag()","setp(o,f=min(63,q*64),op=d['op']*(.94-.94*ss(.66,.97,q))); o.update_tag()"),
# crown and dirt
("crown(7.6,3.0,5.6,T_RISE+.05,.30,k=5.5,base=.10,dirt=0); crown(8.0,3.4,2.7,T_RISE+.10,.34,.55,k=7.5,base=.10,dirt=0)","crown(7.5,3.0,4.6,T_RISE+.05,.30,k=3.6,base=.14,dirt=0); crown(8.0,3.4,2.2,T_RISE+.11,.34,.55,k=5.,base=.12,dirt=0)"),
("crown(6.7,2.35,9.0,T_RISE+.12,.42,.05,k=9.,base=.0,dirt=1); crown(6.9,2.5,7.0,T_RISE+.24,.44,.04,k=12.,base=.0,dirt=1)","crown(6.3,2.2,6.8,T_RISE+.10,.34,.02,k=3.4,base=.05,dirt=1)"),
("lin(\"f3e3c6\"),lin(\"fffaf0\")","lin(\"e9d6c0\"),lin(\"fbf3ea\")"),
('"1c2233"),(.12,"2f3a54"),(.34,"566483"),(.62,"8f9cb8"),(.85,"c3cbdc")','"1d1f29"),(.12,"343844"),(.34,"5c616e"),(.62,"8b909b"),(.85,"b9bcc4")'),
("math.radians(33-7*f); d=27.6-1.9*f; tgt=Vector((.0,-2.3,3.75))","math.radians(41-6*f); d=30.5-1.8*f; tgt=Vector((-.6,-2.6,3.9))"),
])
