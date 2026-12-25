exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\models\make_textures.py",[
("span=rng.uniform(3.7,5.0)","span=rng.uniform(2.7,3.7)"),
("    deg={}\n","""    par={}
    def root(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    for i,j in keep: par[root(i)]=root(j)
    big={}
    for i,j in keep: big[root(i)]=big.get(root(i),0)+1
    keep=[(i,j) for i,j in keep if big[root(i)]>14]
    deg={}
"""),
])
sub(W+r"\work\tex.ps1",[("0,1,2,3,4,5,6,7,8)","0,1,2,3,4,5,6,7,8,'cracks')")]) if "'cracks')" not in open(W+r"\work\tex.ps1").read() else None
sub(W+r"\earth.py",[
("END=4.80","END=4.95"),("T_SLAM,T_RISE,T_HIT,T_CRUM=.30,.62,2.25,3.05","T_SLAM,T_RISE,T_HIT,T_CRUM=.30,.62,2.35,3.20"),("HIT=Vector((.8,1.6,6.0))","HIT=Vector((2.6,1.6,6.2))"),
('PAL=[("93602f","b8813c","d3a052","e9c482"),("6a4228","88572f","a8713c","c69253"),("5f392b","7d4c37","9c6547","ba8460")]','PAL=[("93684a","b98c5a","d8b27a","f0d8ab"),("6f4b35","906745","b28958","d1ab78"),("654334","835746","a27359","bf9274")]'),
# swirl: matte dust, broken brush arcs
('[(0,"3d2018"),(.32,"6b3b24"),(.50,"98602f"),(.66,"c98f45"),(.84,"f3dcb4")],.03)','[(0,"5a3a2a"),(.36,"7d573b"),(.56,"a47a4e"),(.78,"cfa671"),(.97,"f0dcb8")],.02)'),
('[(0,"5d3520"),(.30,"97602c"),(.46,"c48b3e"),(.64,"e6ba66"),(.80,"fbecc9")],.03)','[(0,"7d5539"),(.34,"a57a4d"),(.54,"c9a068"),(.76,"e6c793"),(.95,"f8ead0")],.02)'),
("g.mul(e,1.25)),.60,.64)","g.mul(e,1.25)),.70,.72)"),
("g.mul(st,.62),g.add(g.mul(big,.75)","g.mul(st,.95),g.add(g.mul(big,.70)"),
# ribbons
("d=g.f(\"DIVIDE\",g.f(\"FLOORED_MODULO\",g.sub(hd,u),1.),ln)","op_=g.attr('open'); d0=g.sub(hd,u); d=g.f(\"DIVIDE\",g.add(g.mul(op_,d0),g.mul(g.sub(1,op_),g.f(\"FLOORED_MODULO\",d0,1.))),ln); fin=g.mx(g.sub(1,op_),g.mul(g.step(u,0,.10),g.step(u,1.,.88)))"),
("w=g.mul(w,g.add(.55,g.mul(nn,.9)))","w=g.mul(g.mul(w,fin),g.add(.55,g.mul(nn,.9)))"),
("shell(kind,\"band\",fn,t0,life,head=0,len=1,th=1,**k)","shell(kind,\"band\",fn,t0,life,head=0,len=1,th=1,open=float(kind=='helix'),**k)"),
('T_RISE+.16,1.00,.1,1.15,.72); ringfx("helix",8.3,3.6,.0,.6,6.6,T_RISE+.26,1.05,.6,1.0,.55,th=.75)','T_RISE+.16,1.05,.0,1.55,.62,th=.46); ringfx("helix",8.3,3.6,.0,.6,6.6,T_RISE+.30,1.05,.0,1.5,.50,th=.34)'),
("crown(8.4,3.6,1.9,T_CRUM+.42,.34,.55,k=7.,base=.08,dirt=0)\n","\n"),
# block flash
("@Matrix.Scale(9.2,4)","@Matrix.Scale(5.6,4)"),("on=0<=h<.34; vis(bst,on)\n    if on: q=h/.34","on=0<=h<.25; vis(bst,on)\n    if on: q=h/.25"),
("g.mul(g.f(\"COSINE\",a),4.2),g.mul(g.f(\"SINE\",a),4.2)","g.mul(g.f(\"COSINE\",a),2.3),g.mul(g.f(\"SINE\",a),2.3)"),
("for i in range(26):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/26; d=Vector((math.cos(a),.25,math.sin(a))); puff(T_HIT+R.uniform(0,.05),R.uniform(.45,.75),HIT+Vector((0,1.6,0))+d*1.5,d*R.uniform(18,34)+Vector((0,5,0)),R.uniform(.9,1.7),pal(),drag=5.5)",
 "for i in range(24):\n    a=R.uniform(0,2*math.pi); d=Vector((math.cos(a),.25,math.sin(a))); puff(T_HIT+R.uniform(0,.09),R.uniform(.45,.8),HIT+Vector((0,1.6,0))+d*R.uniform(.5,2.5),d*R.uniform(6,27)+Vector((0,5,0)),R.uniform(.9,2.2),pal(),R.choice(['s',None]),drag=5.5)"),
])
