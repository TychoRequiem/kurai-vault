exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\models\make_textures.py",[("return max(a,b)","return max(a*(.62 if dist(p)<.3 else 1),b)")])
sub(W+r"\earth.py",[
("def disc(r0,r1,ry,t0,life,spin,**k):\n    def fn(o,q,t): r=r0+(r1-r0)*eout(q,2.6); setp(o,spin=spin*eout(q,1.6),e=.10+.92*q); return S3(r,r*ry,2.)",
 "def disc(r0,r1,ry,t0,life,spin,p=(0,0,0),**k):\n    def fn(o,q,t): r=r0+(r1-r0)*eout(q,2.6); setp(o,spin=spin*eout(q,1.6),e=max(.10+.92*q,1.05*(1-ss(-.05,.17,q)))); return S3(r,r*ry,2.,p)"),
("disc(1.2,3.3,1.,T_SLAM,.5,2.,pal=0)","disc(1.0,2.6,.9,T_SLAM,.5,2.,(.6,-8.3,0),pal=0)"),
("e=e0+(1.02-e0)*q**1.25","e=max(e0+(1.02-e0)*q**1.25,1.05*(1-ss(-.05,.16,q)))"),
("disc(7,12.2,.60","disc(5.6,11.2,.60"),("disc(7,12.4,.62","disc(6.4,11.2,.62"),
("wave(7.0,12.9,.55","wave(6.4,11.5,.55"),("wave(6.8,13.2,.58","wave(6.8,11.8,.58"),("wave(6.2,11.6,.56","wave(6.2,11.0,.56"),
("[.97,g=.62)" if False else ".97,g=.62)",".97,g=.42)"),(".97,g=.70)",".97,g=.46)"),(".97,g=.60)",".97,g=.42)"),
("d*R.uniform(17,26)","d*R.uniform(12,18)"),("d*R.uniform(6,27)+Vector((0,5,0))","d*R.uniform(5,16)+Vector((0,5,0))"),
("c[\"dur\"]=.60 if main else .46","c[\"dur\"]=.72 if main else .54"),
("d=32.0-1.8*f; tgt=Vector((.7,-2.4,3.8))","d=32.8-1.6*f; tgt=Vector((1.0,-2.4,3.9))"),
("o.scale=(.50,)*3","o.scale=(.64,)*3"),("b.angular_damping=.25","b.angular_damping=.12"),("b.linear_damping=.22","b.linear_damping=.12"),
("(1 if ctr.y>0 else -1)*rr.uniform(.08,.26),-.10)","(1 if ctr.y>0 else -1)*rr.uniform(.25,.62)*(.5+ctr.z/8),-.14)"),
("(-d.y*.35,rr.uniform(-.06,.06),0)","(-d.y*.42,rr.uniform(-.20,.20),rr.uniform(-.1,.1))"),
("2.6*math.tanh(ln/2.6)","4.2*math.tanh(ln/4.2)"),
])
