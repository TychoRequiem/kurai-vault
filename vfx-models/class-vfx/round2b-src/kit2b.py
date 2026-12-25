"""Extra pieces for round 2b, on top of rkit.py (unchanged copy of round 1, only its skill list differs)."""
from rkit import *
W=(1.5,1.5,1.5)
def crom(P,n):
    """smooth curve through the points, n+1 samples, even steps"""
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(24): t=k/24; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-1]); o=np.array(o); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]; s=np.linspace(0,L[-1],n+1); return [Vector([np.interp(x,L,o[:,j]) for j in range(3)]) for x in s]
def tube(C,r,m=8,kind="solid",rep=1.,out=0.,smooth=60,g=None):
    """round cord along the points C; r(t) radius; out > 0: ink contour, a fatter copy turned inside out (only its far side shows)"""
    g=g or Geo(kind,smooth=smooth); n=len(C)-1; P=[];U=[];L=0
    for i,c in enumerate(C):
        d=(C[min(n,i+1)]-C[max(0,i-1)]).normalized(); u=Vector((0,1,0)); u=(u-d*u.dot(d)).normalized(); v=d.cross(u); R=r(i/n)+out; L+=(c-C[i-1]).length if i else 0
        P.append([c+u*(R*math.cos(TAU*k/m))+v*(R*math.sin(TAU*k/m)) for k in range(m+1)]); U.append([(L*rep,k/m) for k in range(m+1)])
    v,f,uv=grid(P,U)
    if out: f=[q[::-1] for q in f]
    return g.add(v,f,uv)
def ringband(a0,sp,w,n=40,flat=False,rz=1.,cells=(1,8),pw=.8):
    """brush stroke along a circle of radius 1: upright (x,z) or flat on the ground; w = half width"""
    e=lambda a:Vector((math.cos(a),math.sin(a)*rz,0)) if flat else Vector((math.cos(a),0,math.sin(a)*rz))
    return ribbon(lambda t:e(a0+sp*t),lambda t:e(a0+sp*t)*w*(.10+.90*math.sin(PI*min(1,t*.97+.02))**pw),n,2,cells=cells)
def pstroke(L,name,mesh,t0,t1,cols,wear,pos=(0,0,0),rot=(0,0,0),scale=1.,tex="paint",parent=None,a=1.,cells=8):
    """one painted stroke (contour is in the sheet): runs through cols [(seconds after t0, colour)] and wears away from `wear` on"""
    L.append(Piece(name,mesh,t0,t1,pos=pos,rot=rot,scale=scale,color=[(t0+x,c) for x,c in cols],a=a,cell=er(wear,t1,cells),tex=tex,grid=(1,cells),parent=parent))
def starburst(n,l0,l1,w0,w1,seed=1,hole=.10,plane="xz",depth=.3):
    g=Geo("neon"); r=random.Random(seed)
    for i in range(n):
        a=TAU*i/n+r.uniform(-.2,.2); d=(math.cos(a),r.uniform(-depth,depth*.2),math.sin(a)) if plane=="xz" else (math.cos(a),math.sin(a),r.uniform(0,depth)); o=tuple(x*hole for x in d); spike(g,o,d,r.uniform(l0,l1),r.uniform(w0,w1))
    return g
def card(w,h,cells=None,nx=1,nz=1,x0=0.,z0=0.,bow=0.,kind="shell"):
    """upright picture, front looks at -y, x across, z up"""
    g=Geo(kind,cells=cells); P=[[(x0+w*(i/nx-.5),bow*math.sin(PI*i/nx),z0+h*k/nz) for i in range(nx+1)] for k in range(nz+1)]; return g.add(*grid(P,[[(i/nx,k/nz) for i in range(nx+1)] for k in range(nz+1)]))
def lie(p,**k): q=dict(p); q.update(k); return q
