exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\models\make_shells.py",[("            pts.append(","            q=math.sqrt(sum(c*c for c in nn)) or 1; nn=[c/q for c in nn]\n            pts.append(")])
sub(W+r"\models\make_textures.py",[
("pol=noise(rng,(512,512),(3.2,34))","pol=noise(rng,(512,512),(8,30))"),
("tone=.18+.26*(v+.16*st>.30)+.26*(v+.20*st>.60)+.22*(v+.22*st>.90)","tone=.24+.24*(v+.13*st>.34)+.24*(v+.13*st>.68)+.16*(v+.10*st>.98)"),
("r=np.hypot(X,Y*1.12)+wob","ex=rng.uniform(1.0,1.45); r=np.hypot(X,Y*ex)+wob"),("th=np.arctan2(Y*1.12,X)","th=np.arctan2(Y*ex,X)"),
])
sub(W+r"\earth.py",[
("o.scale=(.58,)*3","o.scale=(.50,)*3"),("b.linear_damping=.06","b.linear_damping=.22"),
('OCH=["2a1510","4a2719","7a431f","a9682c","d79a45","f3c878"]','OCH=["291613","472820","734427","a56c34","d2a056","f3cf8c"]'),
("d['op']*(.94-.94*ss(.66,.97,q))","d['op']*(.95-.95*ss(.62,.97,q))"),
("i in range(26):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/26; p=rim(a,7.8,3.2)","i in range(20):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/20; p=rim(a,7.8,3.2)"),
("for i in range(28):\n    x=R.uniform(-6.6,6.6)","for i in range(22):\n    x=R.uniform(-6.6,6.6)"),
("for i in range(22):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/22; p=rim(a,7.4,3.2)","for i in range(16):\n    a=2*math.pi*(i+R.uniform(-.4,.4))/16; p=rim(a,7.4,3.2)"),
("k=3.6,base=.14,dirt=0)","k=3.6,base=.14,dirt=0,op=.88)"),("k=5.,base=.12,dirt=0)","k=5.,base=.12,dirt=0,op=.8)"),
("setp(o,seed=R.uniform(0,40),op=1,spin=0,e=0,**k)","setp(o,**{**dict(seed=R.uniform(0,40),op=1,spin=0,e=0),**k})"),
])
