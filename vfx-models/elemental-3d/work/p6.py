exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
s=open(W+r"\earth.py").read()
a=s.index('    n=g.noise(g.vec(g.mul(g.f("COSINE",a),2.3)'); e=s.index('    al=g.mul(g.step(g.sub(h,r),0,.012),g.step(g.sub(r,g.mul(g.attr("e")')
s=s[:a]+'''    sc_=g.mul(g.add(g.f("DIVIDE",a,2*math.pi),.5),13); fl=g.f("FLOOR",sc_); wn=g.n("ShaderNodeTexWhiteNoise",noise_dimensions='1D'); g.put(wn.inputs['W'],g.add(fl,g.attr("seed"))); n=wn.outputs['Value']
    ln=g.add(.42,g.mul(g.f("POWER",n,1.4),.58)); xx=g.mul(g.f("ABSOLUTE",g.sub(g.f("FRACT",sc_),.5)),2); h=g.mul(g.f("DIVIDE",ln,g.add(1,g.mul(xx,g.add(2.2,g.mul(ln,4))))),g.attr("rise"))    # straight tapered star spikes
'''+s[e:]
open(W+r"\earth.py","w").write(s)
sub(W+r"\earth.py",[
("LIGHTDIR=Vector((-.55,-.50,.80))","LIGHTDIR=Vector((-.50,-.72,.72))"),("26000*math.exp","15000*math.exp"),
("R.uniform(.7,1.4),pal(),R.choice(['s',None]),up=-2)","R.uniform(.8,1.5),pal(),'s',up=-2)"),
("R.uniform(3,8.2-.5*abs(x))),(x*.6,R.uniform(-4,4),-3),R.uniform(.8,1.5),pal(),up=-3)","R.uniform(2,6.5-.4*abs(x))),(x*.6,R.uniform(-6,6),-2),R.uniform(1.2,2.2),pal(),'s',up=-3)"),
("setp(q,ck=min(ck,1.3))","setp(q,ck=min(ck,1.3)*(1-ss(T_CRUM+.12,T_CRUM+.40,t)))"),
])
