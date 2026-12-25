exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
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
("crown(6.3,2.2,6.8,T_RISE+.10,.34,.02,k=3.4,base=.05,dirt=1)",""),
("g.mul(e,.80),col","g.mul(e,.72),col"),
("d=30.5-1.8*f; tgt=Vector((-.6,-2.6,3.9))","d=32.0-1.8*f; tgt=Vector((.7,-2.4,3.8))"),
("puffs=[]; quad","ONLY=os.environ.get('ONLY',''); puffs=[]; quad"),
("on=0<=q<1; vis(d[\"o\"],on)\n        if on:\n            a=t-d[\"t0\"]","on=0<=q<1 and ONLY!='shell'; vis(d[\"o\"],on)\n        if on:\n            a=t-d[\"t0\"]"),
])

sub(W+r"\models\make_textures.py",[
("tail=ss(.30,1.0,t)*.92","tail=ss(.48,1.08,t)*.90"),("span=rng.uniform(3.0,4.3)","span=rng.uniform(3.7,5.0)"),("wid=rng.uniform(.26,.36)","wid=rng.uniform(.36,.50)"),("w=wid*body*(1-ss(.30,.98,t)*.93)","w=wid*body*(1-ss(.34,.98,t)*.92)"),
("rng.uniform(.22,.42),rng.uniform(-1.0,1.0)","rng.uniform(.46,.60),rng.uniform(-.6,.6)"),
("L.append([0,0,.44,.25,.24,rng.uniform(-3,3),.8])","L.append([0,0,.44,.25,.30,rng.uniform(-3,3),.8]); ga=rng.uniform(-2.4,-.7)"),
("        lam=.42","        lam=.42") if False else ("rad=np.clip(1-(X**2","gk=np.clip((t-.30)/.62,0,1); gr_=.98*gk**.75; A&=~(((px-np.cos(ga)*(.50-.42*gk))**2+(py-np.sin(ga)*(.50-.42*gk))**2)<(gr_*(1+.05*br))**2); rad=np.clip(1-(X**2"),
])
sub(W+r"\earth.py",[
("t=g.add(C,lift); col=None","t=g.sub(g.add(C,lift),g.mul(g.step(g.xyz(g.n('ShaderNodeNewGeometry').outputs['Position'])[2],2.8,.0),.17)); col=None"),
("[.46,.34,.20]","[.50,.38,.12]"),
])
