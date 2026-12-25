W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
s=open(W+r"\earth_v2.py").read()
for a,b in [
("for i in range(12):\n    x=-6+12*(i+R.uniform(-.3,.3))/12; puff(T_HIT+.03+.012*abs(x-HIT.x),R.uniform(.5,.75),(x,-3.4,.7),(R.uniform(2,5),-R.uniform(3,6),R.uniform(.5,2)),R.uniform(1.1,1.9),R.choice([0,1,1]),R.choice(['s','s',4]),drag=5,rot=R.uniform(-.4,.4))",
 "for i in range(9):\n    x=-6+12*(i+R.uniform(-.48,.48))/9; puff(T_HIT+.03+.02*abs(x-HIT.x)+R.uniform(0,.10),R.uniform(.4,.8),(x,-3.4+R.uniform(-.5,.5),R.uniform(.4,1.1)),(R.uniform(-5,5),-R.uniform(2,6),R.uniform(.5,2)),R.uniform(.8,2.2),R.choice([0,1,1]),R.choice([4,5,4,'s']),drag=5,rot=R.uniform(-1.2,1.2))"),
]:
    assert a in s,a[:80]; s=s.replace(a,b)
open(W+r"\earth_v2.py","w").write(s)
