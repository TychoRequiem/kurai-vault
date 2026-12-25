W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
def rep(s,L):
    for a,b in L:
        assert a in s,("MISSING",a[:90]); s=s.replace(a,b)
    return s
t=open(W+r"\models\make_textures_v2.py").read(); t=rep(t,[("(gr_*(1+.05*br))**2","(gr_*(1+.12*br))**2")]); open(W+r"\models\make_textures_v2.py","w").write(t)
s=open(W+r"\earth.py").read()
s=rep(s,[
("# EARTH wall: blender -b --python earth.py","# EARTH wall v2 (ground-coloured rock, stone trail, cooling seams, spires): blender -b --python earth_v2.py"),
("END=4.95","END=5.10"),("=.30,.62,2.35,3.20","=.30,.78,2.50,3.35"),
('rocks=load("earth_rocks"); frags=load("earth_fragments")','rocks=load("earth_rocks"); frags=load("earth_fragments"); rocks.update(load("earth_spires")); frags.update(load("earth_spire_fragments")); meta["crags"]+=json.load(open(W+r"\\models\\earth_spires.json"))'),
(r'SIM=W+r"\work\sim.npz"',r'SIM=W+r"\work\sim2.npz"'),(r'\textures\puff{i}.png',r'\textures-v2\puff{i}.png'),
# --- colour: everything taken from the ground's own ramp, lit edges only a little lighter and warmer
('OCH=["291613","472820","734427","a56c34","d2a056","f3cf8c"]','OCH=["1c1318","33232a","4d3430","6b4a3c","8b6650","b48c6e"]'),
('lin("5b2f1f")','lin("35242a")'),('lin("8a5026"),lin("f3c97e")','lin("6a4838"),lin("c9a07c")'),('lin("2a1510")','lin("1a1015")'),('lin("8a4a22")','lin("5e3f34")'),('lin("1d0e0a")','lin("120a0d")'),
('PAL=[("93684a","b98c5a","d8b27a","f0d8ab"),("6f4b35","906745","b28958","d1ab78"),("664534","87593f","aa7851","c99a6c")]','PAL=[("5c443b","7d5e4f","a38069","c9a88c"),("49352f","674a3e","896553","ab8670"),("4f3731","6f4b40","91665a","ac8472")]'),
('"5a3a2a"),(.36,"7d573b"),(.56,"a47a4e"),(.78,"cfa671"),(.97,"f0dcb8")','"3a2927"),(.36,"57403a"),(.56,"775a4c"),(.78,"9d7c68"),(.97,"d8bfa6")'),
('"7d5539"),(.34,"a57a4d"),(.54,"c9a068"),(.76,"e6c793"),(.95,"f8ead0")','"4f3a34"),(.34,"6f5447"),(.54,"92715d"),(.76,"b99a81"),(.95,"ead7c0")'),
('lin("5a3a2c"),lin("a8774f")','lin("50372f"),lin("957060")'),
# --- hot seams on the rock
("    hot=g.mx(0,g.sub(L,1.05)); col=","""    ht=g.attr("heat"); vd=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vd.inputs['Scale'].default_value=.85; g.put(vd.inputs['Vector'],g.vec(g.add(x,g.add(sd,g.mul(fine,.35))),g.add(y,g.mul(dab,.6)),g.mul(z,.75)))
    gate=g.step(g.add(g.sub(dab,.5),g.mul(ht,.62)),.12,.30); vein=g.mul(g.step(vd.outputs[0],g.mul(ht,.055),g.mul(ht,.030)),gate)
    seam=g.mul(g.step(g.add(edge("ecv"),g.mul(wob,.6)),g.mul(ht,.085),g.mul(ht,.055)),g.step(ht,.05,.35)); crev=g.mul(g.step(edge("ecc"),g.mul(ht,.16),g.mul(ht,.05)),g.step(ht,.02,.3))
    wz=g.xyz(geo.outputs["Position"])[2]; base=g.mul(g.step(g.add(wz,g.mul(g.sub(dab,.5),2.2)),2.6,-.3),g.mul(ht,.75))
    warm=g.f("MINIMUM",g.add(base,g.mul(g.step(vd.outputs[0],.22,.0),g.mul(gate,g.mul(ht,.45)))),1.); col=g.mix(warm,col,g.mix(g.step(tone,.10,.5),lin("8a3a1c"),lin("e0843c")))
    m_=g.mx(vein,g.mx(seam,crev)); col=g.mix(m_,col,g.ramp(g.add(ht,g.mul(g.sub(fine,.5),.25)),[(0,"7a2f18"),(.22,"c85a22"),(.48,"ff9c3e"),(.74,"ffdf9a"),(.93,"fff6dc")],.05))
    hot=g.mx(0,g.sub(L,1.05)); col="""),
('g.f("MINIMUM",g.mul(hot,.5),.8),col,lin("fff1d2")','g.f("MINIMUM",g.mul(hot,.5),.8),col,lin("ffe2c0")'),
# --- ground: cracks open hot and cool behind the front, glow under the wall
("    d=g.n(\"ShaderNodeCameraData\")","""    age=g.sub(tn,g.mul(arr,1.2)); hc=g.mul(g.step(age,.52,.04),on); gh=g.attr("gh"); ell=g.f("SQRT",g.add(g.f("POWER",g.f("DIVIDE",x,8.2),2),g.f("POWER",g.f("DIVIDE",y,3.7),2)))
    hc=g.f("MINIMUM",g.add(hc,g.mul(gh,g.step(ell,1.9,.9))),1.); col=g.mix(g.mul(g.step(r,.35,.65),hc),col,g.ramp(hc,[(0,"5a2616"),(.25,"c85a22"),(.55,"ff9c3e"),(.82,"ffe3a6")],.06))
    spill=g.mul(gh,g.step(g.add(ell,g.mul(g.sub(n1,.5),.5)),1.75,.75)); col=g.mix(g.mul(spill,.55),col,g.mix(g.step(tone,.15,.5),lin("7a3a22"),lin("d98246")))
    d=g.n(\"ShaderNodeCameraData\")"""),
("setp(gr,tc=0)","setp(gr,tc=0,gh=0)"),("setp(gr,tc=max(0,t-T_SLAM-.01))","setp(gr,tc=max(0,t-T_SLAM-.01),gh=ss(T_RISE-.10,T_RISE+.06,t)*(1-ss(T_RISE+.28,T_RISE+.85,t)))"),
# heat per crag
("        m=crag_matrix(c,t); vis(c[\"o\"]","        c['o']['heat']=float(ss(c['t0']-.14,c['t0']-.02,t)*(1-ss(c['t0']+.22,c['t0']+.80,t))**1.2); c['o'].update_tag()\n        m=crag_matrix(c,t); vis(c[\"o\"]"),
# cracks from the hand reach the wall as it starts to rise (map time runs a little slower)
# --- more rubble, and it stays
("for i in range(20):\n    a=2*math.pi*(i+R.uniform(-.3,.3))/20; x=7.4*math.cos(a); y=3.0*math.sin(a); s=R.uniform(.45,1.05)*(1.15 if abs(x)>5 else 1)","for i in range(46):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/46; q_=R.random()**1.4; x=(7.0+3.4*q_)*math.cos(a); y=(3.1+2.3*q_)*math.sin(a); s=R.uniform(.50,1.15)*(1-.62*q_)"),
("k=e*end(d[\"off\"]); vis(d[\"o\"],k>0)","k=e; vis(d[\"o\"],k>0)"),("k=e*(1-ss(T_CRUM+.75,T_CRUM+1.5,t))","k=e*(1-.55*ss(T_CRUM+.55,T_CRUM+1.1,t))"),
# --- looser dust: a third of the round clouds, far more strokes, all turning the same way round the wall
("for i in range(44):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/44","for i in range(20):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/20"),
("i in range(16):                                                                   # low broad","i in range(8):                                                                   # low broad"),("(i+R.uniform(-.4,.4))/16; p=rim(a); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_RISE+.10","(i+R.uniform(-.4,.4))/8; p=rim(a); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_RISE+.10"),
("for i in range(20):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/20; p=rim(a,7.8,3.2); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_RISE+.04+.025*abs(p.x)+R.uniform(0,.35),R.uniform(.60,.95),p+Vector((0,0,R.uniform(.8,3.6))),d*R.uniform(5,13)+Vector((0,0,R.uniform(2,7))),R.uniform(1.6,3.0),pal(),'s')",
 "for i in range(46):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/46; p=rim(a,7.7,3.3); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); tn_=Vector((-math.sin(a)*1.5,math.cos(a)*.7,0)); h_=R.random()**1.6; puff(T_RISE+.02+.022*abs(p.x)+R.uniform(0,.50),R.uniform(.60,1.05),p*(1.08-.12*h_)+Vector((0,0,.7+5.6*h_)),d*R.uniform(2,9)+tn_*R.uniform(5,11)+Vector((0,0,R.uniform(1,5))),R.uniform(1.3,3.3)*(1-.25*h_),pal(),'s',drag=3.4,rot=R.uniform(-.9,.9)+(0 if a>math.pi else 3.1))"),
("for i in range(78):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/78","for i in range(34):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/34"),
("for i in range(16):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/16; p=rim(a,7.4,3.2)","for i in range(40):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/40; p=rim(a,7.4,3.2)"),
# --- block beat: one connected bank, not scattered dots
("# F the blocked hit","NF=len(puffs)\n# F the blocked hit"),
("# G crumble","""for d in puffs[NF:]: bpy.data.objects.remove(d['o'])
del puffs[NF:]
for i in range(11):
    a=-.55+2.5*(i+R.uniform(-.4,.4))/11; d=Vector((math.cos(a),0,math.sin(a))); puff(T_HIT+R.uniform(0,.05),R.uniform(.55,.85),HIT+Vector((.6,1.8+R.uniform(0,1.2),-.6))+d*R.uniform(.8,2.2),d*R.uniform(5,11)+Vector((1,2,0)),R.uniform(1.5,2.5),R.choice([0,0,1]),drag=5.,up=-.6)
for i in range(16):
    a=-.6+2.6*(i+R.uniform(-.3,.3))/16; d=Vector((math.cos(a),0,math.sin(a))); puff(T_HIT+.01+R.uniform(0,.07),R.uniform(.45,.75),HIT+Vector((.6,1.5,-.4))+d*R.uniform(1.6,2.8),d*R.uniform(6,14),R.uniform(1.6,3.0),R.choice([0,1]),'s',drag=5.,up=-1,rot=a-.6)
for i in range(12):
    x=-6+12*(i+R.uniform(-.3,.3))/12; puff(T_HIT+.03+.012*abs(x-HIT.x),R.uniform(.5,.75),(x,-3.4,.7),(R.uniform(2,5),-R.uniform(3,6),R.uniform(.5,2)),R.uniform(1.1,1.9),R.choice([0,1,1]),R.choice(['s','s',4]),drag=5,rot=R.uniform(-.4,.4))
# G crumble"""),
("wave(6.4,10.6,.52,5.2,T_RISE+.05,1.05,2.3,pal=1);","wave(6.4,10.6,.52,5.2,T_RISE+.05,1.05,3.4,pal=1); wave(7.2,10.0,.50,8.2,T_RISE+.34,1.0,3.2,.34,pal=0); wave(7.0,12.0,.56,3.0,T_RISE+.50,1.05,3.0,.30,pal=1);"),
("fl2=lamp('POINT',0,shadow_soft_size=1.)","fl2=lamp('POINT',0,shadow_soft_size=1.); fl2.data.color=(1,.62,.30)"),
("5200*math.exp(-max(0,r)*11)*(r>=0)","4200*math.exp(-max(0,r)*5)*(r>=0)"),
])
# --- stone trail and sparks
s=rep(s,[("# ---------- shell layers ----------","""# stones break out of the ground in a run from the hand to the wall line and stay there as rubble
trail=[]; TR=random.Random(5)
def trail_t(y): return T_SLAM+.02+.44*((y+8.0)/5.4)**.9
for i in range(118):
    f=(i+TR.uniform(-.4,.4))/118; f=clamp(f); y=-8.0+5.4*f; wd_=.45+3.6*f**1.5; x=.3+TR.gauss(0,.45)*wd_+.35*math.sin(y*1.7); big=TR.random()
    sz=(.16+.46*big**2.2)*(.75+.6*f); src=TR.choice(meta["plates"] if big>.45 and TR.random()<.55 else meta["chips"]+meta["rubble"][:3]); n_=Vector((x-.3+TR.uniform(-.4,.4),TR.uniform(-.5,.8),0))
    trail.append(dict(o=inst(rocks[src],M["rock"],seed=TR.uniform(0,50),ck=0,heat=0),p=Vector((x+n_.x*.7,y+n_.y*.7,sz*.20)),q=Vector((x*.8+.06,y,-.5*sz)),s=sz,t0=trail_t(y)+TR.uniform(0,.05),T=TR.uniform(.30,.52)*(1.1 if big<.5 else .85),h=TR.uniform(.7,3.4)*(1.25-.6*big),r=(TR.uniform(-.45,.45),TR.uniform(-.45,.45),TR.uniform(0,6)),w=TR.uniform(-6,6),ax=Vector((TR.uniform(-1,1),TR.uniform(-1,1),.2)).normalized()))
for i in range(12):
    f=i/11; y=-7.8+5.2*f; puff(trail_t(y),TR.uniform(.45,.7),(.3+TR.uniform(-.6,.6)*(1+f),y,.5),(TR.uniform(-4,4),1.5,TR.uniform(2,4)),TR.uniform(.8,1.4)*(1+.4*f),TR.choice([0,1]),TR.choice(['s','s',4]),rot=TR.uniform(-.5,.5))
# sparks: tiny hot flecks, one mesh rebuilt per frame
spk=[]
def spark(t0,p,v,life,sz): spk.append((t0,Vector(p),Vector(v),life,sz))
for i in range(80):
    y=-8.0+5.4*TR.random(); spark(trail_t(y)+TR.uniform(0,.06),(.3+TR.uniform(-.7,.7),y,.2),(TR.uniform(-4,4),TR.uniform(-2,4),TR.uniform(5,15)),TR.uniform(.30,.70),TR.uniform(.030,.062))
for i in range(210):
    a=TR.uniform(0,2*math.pi); d=Vector((math.cos(a)*.8,math.sin(a)*1.3,0)); spark(T_RISE+TR.random()**1.6*.42,rim(a,6.6,2.7)+Vector((0,0,TR.uniform(.1,2.5))),d*TR.uniform(2,12)+Vector((0,0,TR.uniform(8,25))),TR.uniform(.40,1.05),TR.uniform(.035,.080))
for i in range(46):
    a=TR.uniform(-.7,2.4); d=Vector((math.cos(a),TR.uniform(-.2,.4),math.sin(a))); spark(T_HIT+TR.uniform(0,.03),HIT+Vector((.6,1.4,0))+d*1.5,d*TR.uniform(12,30),TR.uniform(.22,.50),TR.uniform(.03,.065))
sme=bpy.data.meshes.new("sparks"); so=bpy.data.objects.new("sparks",sme); link(so); so.visible_shadow=False; gk_=G("spark",True); gk_.out(gk_.attr("col","GEOMETRY","Color")); sme.materials.append(gk_.m)
SC_=[lin("fff4d6"),lin("ffc566"),lin("f07a2c"),lin("8a341a")]
def sparks(t,cp):
    V=[];C=[]
    for t0,p,v,life,sz in spk:
        a=t-t0; q=a/life
        if not 0<=q<1: continue
        k=2.6; e=math.exp(-k*a); P_=p+v*((1-e)/k)+Vector((0,0,-9*a*a)); ve=v*e+Vector((0,0,-18*a))
        if P_.z<.03: continue
        vw=(cp-P_).normalized(); al=ve-vw*ve.dot(vw); sp_=al.length; al=al/sp_ if sp_>1e-4 else Vector((0,0,1)); sd_=al.cross(vw); z_=sz*(1-.65*q**2); L_=z_*1.1+min(.34,sp_*.016)
        V+=[P_+al*L_,P_+sd_*z_,P_-al*L_*1.5,P_-sd_*z_]; u=q*2.999; j=int(u); w=u-j; C.append([SC_[j][n]*(1-w)+SC_[j+1][n]*w for n in range(3)]+[1])
    sme.clear_geometry(); vis(so,bool(V))
    if V:
        sme.from_pydata([x[:] for x in V],[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(C))]); at=sme.attributes.new("col",'FLOAT_COLOR','FACE'); at.data.foreach_set("color",[c for x in C for c in x]); sme.update()
# ---------- shell layers ----------"""),
("    for d in plates:\n        e=eout(","""    for d in trail:
        a=t-d["t0"]; vis(d["o"],a>0)
        if a<=0: continue
        k=clamp(a/d["T"]); b2=clamp((a-d["T"])/.16); p=d["q"].lerp(d["p"],1-(1-k)**1.5); p.z+=d["h"]*4*k*(1-k)+.10*d["h"]*4*b2*(1-b2)*(b2>0); d["o"]["heat"]=float(max(0,1-a/.55)**1.3*.95); d["o"].update_tag()
        d["o"].matrix_world=Tn(p)@Matrix.Rotation(d["w"]*(1-k),4,d["ax"])@Matrix.Rotation(d["r"][2],4,'Z')@Matrix.Rotation(d["r"][0],4,'X')@Matrix.Rotation(d["r"][1],4,'Y')@Matrix.Scale(d["s"]*(.55+.45*min(1,k*4)),4)
    sparks(t,cam.matrix_world.translation)
    for d in plates:\n        e=eout("""),
])
open(W+r"\earth_v2.py","w").write(s)
p=open(W+r"\post.py").read(); p=rep(p,[("lum=a.min(2,keepdims=True); hi=a*np.clip((lum-.74)/.22,0,1)","lum=a.min(2,keepdims=True); mx=a.max(2,keepdims=True); ember=np.clip((mx-.86)/.12,0,1)*np.clip((mx-lum-.28)/.2,0,1)    # v2 heat also blooms\n    hi=a*np.maximum(np.clip((lum-.74)/.22,0,1),ember)")]); open(W+r"\post_v2.py","w").write(p)
r=open(W+r"\work\rq.ps1","w"); r.write(r'''param($times,$out,$scale=40,$samp=8,$cols=4,$wd=560,$script='earth_v2.py')
$w='C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d'
python 'C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py' earth 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b --python "$w\$script" -- render "$w\work\$out" $scale $samp $times | Select-String 'RENDERED|Error|Traceback|, line '
python "$w\post_v2.py" "$w\work\$out" "$w\work\${out}p" 0 1
python "$w\work\sheet.py" "$w\work\$out.jpg" $cols $wd (Get-ChildItem "$w\work\${out}p" -Filter *.png).FullName
'''); r.close()
