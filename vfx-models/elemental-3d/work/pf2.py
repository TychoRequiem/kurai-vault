p=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\fire_sim.py"; s=open(p).read()
for a,b in [
("u*=.992; w*=.988","u*=.955; w*=.965; u-=u.mean(0)*.2"),
("W0=((13.5*","W0=((9.5*"),("w+=dt*(34*T+6*S)","w+=dt*(40*T+9*S)"),
("dT=dt*(1.02+.42*","dT=dt*(1.55+.75*wide[s][:,None]*-1*.35+1.5*ss(1.5,8.2,Z/C)+.70*"),
("(.50+1.0*(1-T))","(.62+.75*(1-T))"),("+.5*(T-b1)","+.32*(T-b1)"),
("*C*9)%NZ,1)","*C*11)%NZ,1)"),
]:
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
