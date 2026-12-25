"""Shared Sculta models: figure parts, katana, star, puffs, streak, chips."""
import math, os, random, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"models")
SC=r"C:\Users\matvo\tools\sculta\bin\sculta.exe"
def f(x): return f"{x:.4f}".rstrip("0").rstrip(".") if abs(x)>1e-5 else "0"
def pts(P): return "["+",".join("("+",".join(f(c) for c in p)+")" for p in P)+"]"
def ell(a,b,cx=0,cy=0,n=20,p=2.0):
    o=[]
    for i in range(n):
        t=2*math.pi*i/n; c,s=math.cos(t),math.sin(t)
        o.append((cx+a*math.copysign(abs(c)**(2/p),c), cy+b*math.copysign(abs(s)**(2/p),s)))
    return o
def loft(rows,n=20):   # rows: z,a(x half),b(y half),cx,cy
    rows=sorted(rows)
    return "loft(["+",".join(f"({f(r[0])},{pts(ell(r[1],r[2],r[3] if len(r)>3 else 0,r[4] if len(r)>4 else 0,n,2.3))})" for r in rows)+"])"
def sheet(rows,t=0.004): return "sheet(["+",".join(pts(r) for r in rows)+f"],t={t})"
def build(name,src,render=True,view="iso",smooth=50):
    p=os.path.join(M,name+".sculta"); open(p,"w").write(src)
    c=[SC,"eval","--scene","--smooth",str(smooth),"--out",os.path.join(M,name+".glb")]
    if render: c+=["--render",os.path.join(HERE,"..","work",name+".png"),"--view",view,"--size","700"]
    r=subprocess.run(c+[p],capture_output=True,text=True)
    print(name,r.returncode,(r.stdout+r.stderr)[-300:] if r.returncode else "ok")
if __name__=="__main__":
    # figure faces +X, left = +Y. limbs hang along -Z from the joint at origin.
    s=[]
    s.append("pelvis = "+loft([(-.13,.085,.12),(-.06,.115,.165),(.04,.11,.155),(.12,.095,.135)])+" | mat(\"dark\",color=(.1,.1,.13))")
    s.append("skirt = "+loft([(-.34,.17,.235),(-.2,.145,.205),(-.05,.122,.172),(.03,.115,.16)])+" | mat(\"top\",color=(.6,.6,.6))")
    s.append("belt = "+loft([(-.01,.122,.17),(.02,.128,.176),(.07,.122,.166),(.09,.114,.156)])+" | mat(\"belt\",color=(.1,.1,.1))")
    s.append("chest = "+loft([(-.02,.1,.14),(.1,.115,.155),(.24,.13,.19),(.34,.118,.2),(.40,.085,.15),(.44,.055,.07)])+" | mat(\"top\",color=(.6,.6,.6))")
    s.append("neck = "+loft([(-.02,.052,.055),(.05,.046,.05),(.11,.05,.052)])+" | mat(\"skin\",color=(.7,.5,.4))")
    s.append("head = "+loft([(-.012,.03,.03,.03),(.0,.055,.05,.028),(.05,.082,.068,.012),(.12,.1,.078,0),(.18,.098,.077,-.005),(.225,.07,.058,-.012),(.243,.03,.026,-.016)],24)+" | mat(\"skin\",color=(.7,.5,.4))")
    s.append("hair = "+loft([(.075,.02,.06,-.095),(.11,.085,.088,-.03),(.15,.108,.09,-.006),(.2,.098,.082,-.012),(.24,.07,.058,-.018),(.262,.028,.024,-.022)],24)+" | cut(box(.14,.3,.09),at=(.115,0,.1)) | add(icosphere(.042,subdiv=2)|scale(1.2,.9,1),at=(-.075,0,.262)) | add(icosphere(.03,subdiv=2)|scale(1.9,.7,.7),at=(-.125,0,.275)) | mat(\"hair\",color=(.05,.05,.05))")
    s.append("hair2 = "+loft([(.075,.02,.06,-.095),(.11,.085,.088,-.03),(.15,.108,.09,-.006),(.2,.098,.082,-.012),(.24,.07,.058,-.018),(.262,.028,.024,-.022)],24)+" | cut(box(.14,.3,.09),at=(.115,0,.1)) | mat(\"hair\",color=(.05,.05,.05))")
    s.append("uarm = "+loft([(-.29,.043,.043),(-.2,.056,.054),(-.08,.064,.062),(0,.062,.062),(.045,.036,.036)])+" | mat(\"top\",color=(.6,.6,.6))")
    s.append("farm = "+loft([(-.25,.028,.031),(-.18,.036,.038),(-.08,.046,.045),(0,.044,.043),(.03,.025,.025)])+" | mat(\"dark\",color=(.1,.1,.1))")
    s.append("fist = "+loft([(-.095,.03,.026),(-.075,.043,.036),(-.03,.045,.038),(0,.03,.03)])+" | mat(\"skin\",color=(.7,.5,.4))")
    s.append("thigh = "+loft([(-.44,.062,.06),(-.3,.083,.078),(-.12,.1,.095),(0,.095,.092),(.06,.05,.05)])+" | mat(\"dark\",color=(.1,.1,.13))")
    s.append("shin = "+loft([(-.42,.036,.036),(-.3,.045,.044),(-.15,.062,.056,-.012),(0,.06,.057),(.04,.035,.035)])+" | mat(\"dark\",color=(.1,.1,.13))")
    s.append("foot = "+loft([(-.075,.125,.044,.065),(-.055,.13,.047,.062),(-.02,.085,.042,.03),(.02,.045,.038,0),(.05,.036,.034,0)])+" | mat(\"hair\",color=(.05,.05,.05))")
    # katana: hilt centre at origin, blade along +X, edge down(-Z) with curve
    def kz(x): return .075*(x/.75)**2
    rows=[]
    for i in range(15):
        x=.12+.72*i/14; w=.021 if i<13 else (.014 if i==13 else .001)
        rows.append([(x,0,kz(x)+w),(x,.0035,kz(x)-w*.1),(x,0,kz(x)-w)])
    s.append("blade = "+sheet(rows,.004)+" | mat(\"steel\",color=(.8,.8,.8))")
    s.append("guard = cyl(.038,.008,segs=20,axis=x) | move(.115,0,.0) | mat(\"belt\",color=(.1,.1,.1))")
    s.append("hilt = cyl(.015,.25,segs=12,axis=x) | scale(1,.8,1.1) | mat(\"dark\",color=(.1,.1,.1))")
    rows=[(x/14*.76,) for x in range(15)]
    s.append("sheath = tube("+pts([(.0+.74*i/10,0,.075*(i/10)**2) for i in range(11)])+",r=.021) | mat(\"hair\",color=(.05,.05,.05))")
    build("figure","\n".join(s))
    # star: 4 point, concave, lies in XZ plane facing -Y/+Y ; unit half-length 1
    s=[]
    P=[]
    for k in range(4):
        for j in range(8):
            t=j/8; a=math.radians(90*k); a2=a+math.pi/2
            # astroid-like, sharper
            c,si=(1-t),t
            e=2.7
            x=c**e; y=si**e
            P.append((x*math.cos(a)+y*math.cos(a2), x*math.sin(a)+y*math.sin(a2)))
    s.append("star = extrude2d("+pts(P)+",-.004,.004) | rot(90,0,0)")
    # streak: long diamond needle along X, unit length, centred
    s.append("needle = "+loft([(-.5,.002,.002),(-.2,.028,.028),(.15,.05,.05),(.38,.03,.03),(.5,.002,.002)],6)+" | rot(0,90,0)")
    # flat tapered ribbon for speed lines: along X, tapered both ends, gently bowed
    rows=[]
    for i in range(41):
        u=i/40; w=(math.sin(math.pi*u**.75))**1.3*.5+.0005
        rows.append([(u-.5,0.0,-w),(u-.5,.02*math.sin(math.pi*u),0),(u-.5,0,w)])
    s.append("ribbon = "+sheet(rows,.002))
    random.seed(4)
    for k in range(4):
        n=random.randint(6,8); q=[]
        q.append("icosphere(.62,subdiv=2)")
        for i in range(n):
            a=2*math.pi*i/n+random.uniform(-.3,.3); r=random.uniform(.38,.55); z=random.uniform(-.2,.4)
            q.append(f"add(icosphere({f(random.uniform(.3,.48))},subdiv=2),at=({f(r*math.cos(a))},{f(r*math.sin(a))},{f(z)}))")
        q.append(f"add(icosphere(.42,subdiv=2),at=({f(random.uniform(-.15,.15))},{f(random.uniform(-.15,.15))},.5))")
        s.append(f"puff{k} = "+" | ".join(q)+" | remesh(.075)")
    for k in range(3):
        n=5; q=["icosphere(.60,subdiv=3)|scale(1.1,1,.8)"]
        for i in range(n):
            a=2*math.pi*i/n+random.uniform(-.35,.35); r=random.uniform(.42,.62); q.append(f"add(icosphere({f(random.uniform(.34,.52))},subdiv=3),at=({f(r*math.cos(a))},{f(r*math.sin(a))},{f(random.uniform(-.08,.30))}))")
        s.append(f"billow{k} = "+" | ".join(q)+" | remesh(.06)")
    build("bits","\n".join(s))



