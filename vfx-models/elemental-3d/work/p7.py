exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\earth.py",[
('("654334","835746","a27359","bf9274")','("664534","87593f","aa7851","c99a6c")'),
("sc_=g.mul(g.add(g.f(\"DIVIDE\",a,2*math.pi),.5),13)","sc_=g.mul(g.add(g.add(g.f(\"DIVIDE\",a,2*math.pi),.5),g.mul(g.f(\"SINE\",g.add(g.mul(a,2),1)),.030)),15)"),
("al=g.mx(al,ring)","al=g.mx(al,g.mul(ring,0)); al=g.mx(al,g.mul(g.step(g.sub(g.mul(g.attr('rise'),.40),r),0,.012),g.step(g.sub(r,g.mul(g.attr('e'),.46)),0,.02)))"),
("@Matrix.Scale(5.6,4)","@Matrix.Scale(6.2,4)"),
("mm=Matrix(SM[a,i].tolist()); st","mm=Matrix(SM[a,i].tolist()); q1=mm@ctr; dv=Vector((q1.x-ctr.x,q1.y-ctr.y,0)); ln=dv.length; mm=Tn(dv*((2.6*math.tanh(ln/2.6)/ln if ln>1e-4 else 1)-1))@mm; st"),
])
