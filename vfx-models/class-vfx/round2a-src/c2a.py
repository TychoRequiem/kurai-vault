"""Shared by the six skills of round 2a: brush strokes, ground fans, poses, paths."""
from rkit import *
INK=(.010,.010,.016)
def fan(n,r0,r1,w,seed=1,g=None,flat=(1.,1.),lift=.05,cells=(1,8),a0=0.,span=360,plane="ground",jit=.28):
    """one mesh of n brush strokes that burst away from the middle; on the ground, or standing (plane='wall')"""
    g=g or Geo(cells=cells); r=random.Random(seed)
    for i in range(n):
        a=math.radians(a0+span*(i+.5+r.uniform(-jit,jit))/n); R=r1*r.uniform(.62,1.); ww=w*r.uniform(.7,1.15); c,s=math.cos(a)*flat[0],math.sin(a)*flat[1]; q=math.hypot(-math.sin(a)*flat[0],math.cos(a)*flat[1]) or 1; nx,ny=-math.sin(a)*flat[0]/q,math.cos(a)*flat[1]/q; z=.004*(i%3)
        P=lambda x,y,h:(x,y,h) if plane=="ground" else (x,h,y)
        def path(t,c=c,s=s,R=R,z=z): k=lerp(r0,R,t); return P(c*k,s*k,.015+z+lift*t*t)
        def side(t,nx=nx,ny=ny,ww=ww): k=ww*(.45+.55*t); return P(nx*k,ny*k,0) if plane=="ground" else P(-nx*k,-ny*k,0)
        ribbon(path,side,8,1,g=g)
    return g
def wedge(g,o,d,l,w,flare=1.3,th=.5):
    """blunt chunk that points outwards (fists), square head"""
    d=Vector(d).normalized(); a=d.orthogonal().normalized(); b=d.cross(a); o=Vector(o); v=[]
    for k,q in((0,.35),(.72,1.),(1.,.55*flare)):
        for i in range(4): an=TAU*(i+.5)/4; v.append(o+d*l*k+(a*math.cos(an)+b*math.sin(an)*th)*w*q)
    f=[(3,2,1),(3,1,0)]
    for r in(0,4):
        for i in range(4): j=(i+1)%4; f+=[(r+i,r+j,r+4+j),(r+i,r+4+j,r+4+i)]
    f+=[(8,9,10),(8,10,11)]; return g.add(v,f,[(.5,.5)]*12)
def star(n,l0,l1,w,seed=2,flat=(1,1,1),core=.05):
    g=Geo("neon"); r=random.Random(seed)
    for i in range(n): a=TAU*i/n+r.uniform(-.2,.2); d=Vector((math.cos(a)*flat[0],r.uniform(-.35,.35)*flat[1],math.sin(a)*flat[2])); spike(g,d.normalized()*core,d,r.uniform(l0,l1),w*r.uniform(.7,1.2))
    return g
def path(K):
    """[(time,(x,y,z),arc height, ease)] -> function; arc = extra height halfway on the way TO this key"""
    def f(t):
        if t<=K[0][0]: return tuple(K[0][1])
        for a,b in zip(K[:-1],K[1:]):
            if t<b[0]: x=(t-a[0])/(b[0]-a[0]); e=EASE[b[3] if len(b)>3 else "lin"](x); h=b[2] if len(b)>2 else 0; p=Vector(a[1]).lerp(Vector(b[1]),e); p.z+=h*4*x*(1-x); return tuple(p)
        return tuple(K[-1][1])
    return f
def pin(fig,pose,joint,target,yaw=0.,off=(0,0,0),roll=None):
    """pose the mannequin so that a point of a joint lies on target"""
    fig.pose(pose,(0,0,0),yaw,ground=False); p=fig.M[joint]@Vector(off); fig.pose(pose,tuple(Vector(target)-p),yaw,ground=False)
def flow(L,name,mesh,t0,t1,cols,wear,**k): return stroke(L,name,mesh,t0,t1,cols,wear,edge=None,**k)
def many(t,*S):
    q=[shake(t,*x) for x in S]; return sum(a for a,_ in q),sum(b for _,b in q)
# ---------------------------------------------------------------- poses
RUN=dict(pelvis=(18,0,10),chest=(10,0,-16),head=(-20,0,4),uparmL=(44,-8,0),loarmL=(-84,0,0),uparmR=(-60,8,0),loarmR=(-86,0,0),thighL=(-74,0,0),shinL=(62,0,0),footL=(0,0,0),thighR=(30,0,0),shinR=(44,0,0),footR=(-24,0,0))
CROUCH=dict(pelvis=(26,0,6),chest=(24,0,0),head=(-24,0,0),uparmL=(-34,-14,0),loarmL=(-40,0,0),uparmR=(-10,26,0),loarmR=(-24,0,0),thighL=(-108,0,-10),shinL=(104,0,0),footL=(-20,0,0),thighR=(-72,0,12),shinR=(110,0,0),footR=(-52,0,0))
KNEE=dict(pelvis=(6,0,4),chest=(26,0,0),head=(34,0,0),uparmL=(-14,-8,0),loarmL=(-20,0,0),uparmR=(-14,8,0),loarmR=(-20,0,0),thighL=(-12,0,-8),shinL=(98,0,0),footL=(40,0,0),thighR=(-8,0,8),shinR=(94,0,0),footR=(40,0,0))
BLOWN=dict(pelvis=(-34,0,8),chest=(20,0,0),head=(20,0,0),uparmL=(-70,-50,0),loarmL=(-24,0,0),uparmR=(-64,54,0),loarmR=(-20,0,0),thighL=(-46,0,-8),shinL=(30,0,0),footL=(20,0,0),thighR=(-20,0,10),shinR=(40,0,0),footR=(20,0,0))
# lying: use ground=False and loc z = -.80
PRONE=dict(pelvis=(86,0,0),chest=(-6,0,0),head=(-8,0,30),uparmL=(-150,-26,0),loarmL=(-34,0,0),uparmR=(-20,22,0),loarmR=(-30,0,0),thighL=(2,0,-10),shinL=(6,0,0),footL=(40,0,0),thighR=(-6,0,14),shinR=(18,0,0),footR=(40,0,0))
SUPINE=dict(pelvis=(-86,0,0),chest=(6,0,0),head=(4,0,20),uparmL=(-10,-50,0),loarmL=(-20,0,0),uparmR=(-30,60,0),loarmR=(-24,0,0),thighL=(-4,0,-12),shinL=(10,0,0),footL=(30,0,0),thighR=(-30,0,12),shinR=(52,0,0),footR=(20,0,0))
