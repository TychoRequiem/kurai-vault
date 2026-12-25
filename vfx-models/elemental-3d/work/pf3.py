p=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\fire_sim.py"; s=open(p).read()
for a,b in [("S=np.clip(S+.55*","S=np.clip(S+.30*"),("S*=1-dt*(.75+1.6*ss(2.7,3.4,t))","S*=1-dt*(1.5+2.6*ss(2.55,3.3,t))"),("(d*.8*edge","(d*.55*edge"),("a[:,None]*1.25*d","a[:,None]*1.10*d*(1-.16*(fine[(s*3+17)%n][:,None]>.7))")]:
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
