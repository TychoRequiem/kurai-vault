W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
s=open(W+r"\earth_v2.py").read()
for a,b in [
("g.mul(ht,.055),g.mul(ht,.030)),gate)","g.mul(ht,.026),g.mul(ht,.012)),gate)"),("g.mul(ht,.085),g.mul(ht,.055))","g.mul(ht,.046),g.mul(ht,.028))"),("g.mul(ht,.16),g.mul(ht,.05))","g.mul(ht,.12),g.mul(ht,.04))"),
("2.6,-.3),g.mul(ht,.75))","1.9,-.3),g.mul(ht,.55))"),("g.mul(gate,g.mul(ht,.45))","g.mul(gate,g.mul(ht,.22))"),
("(1-ss(c['t0']+.22,c['t0']+.80,t))**1.2","(1-ss(c['t0']+.12,c['t0']+.62,t))**1.25"),
("hc=g.mul(g.step(age,.52,.04),on)","hc=g.mul(g.mul(g.step(age,.42,.02),on),.78)"),("hc=g.f(\"MINIMUM\",g.add(hc,g.mul(gh,g.step(ell,1.9,.9))),1.)","hc=g.f(\"MINIMUM\",g.mx(hc,g.mul(gh,g.mul(g.step(ell,1.65,.85),.85))),1.)"),
("g.mul(spill,.55)","g.mul(spill,.42)"),
('"6b4a3c","8b6650","b48c6e"]','"74503f","97705a","bf997a"]'),
('("5c443b","7d5e4f","a38069","c9a88c")','("654b40","896755","b18d74","d8b99b")'),
("V+=[P_+al*L_,P_+sd_*z_,P_-al*L_*1.5,P_-sd_*z_]","V+=[P_+al*L_,P_+sd_*z_*.55,P_-al*L_*1.5,P_-sd_*z_*.55]"),
("x=.3+TR.gauss(0,.45)*wd_","x=.3+.9*math.sin(math.pi*min(f*1.1,1))+TR.gauss(0,.45)*wd_"),
("puff(T_HIT+R.uniform(0,.05),R.uniform(.55,.85),HIT+Vector((.6,1.8","puff(T_HIT+.06+R.uniform(0,.05),R.uniform(.55,.85),HIT+Vector((.6,3.4"),("puff(T_HIT+.01+R.uniform(0,.07),R.uniform(.45,.75),HIT+Vector((.6,1.5,-.4))","puff(T_HIT+.05+R.uniform(0,.07),R.uniform(.45,.75),HIT+Vector((.6,3.4,-.4))"),
("Tn((0,0,-1.6*s2))@mm@Tn(ctr)@Matrix.Scale(max(.001,1-.75*s2),4)","Tn((0,0,-.30*s2))@mm@Tn(ctr)@Matrix.Scale(1-.42*s2,4)"),("vis(q,split and sink<1)","vis(q,split and (sink<1 or i_(fn)))"),
("def vis(o,b):","i_=lambda fn: fn in SN\ndef vis(o,b):"),
]:
    assert a in s,a[:80]; s=s.replace(a,b)
open(W+r"\earth_v2.py","w").write(s)
