"""Sculta models for Draw Cut: hook-shaped crescent shells that follow the dash line, ground streaks, wind ring."""
import math, json, os
from gen_common import *
import numpy as np
CP=np.array([(-4.3,.10,.70),(-2.7,.42,.70),(-1.0,.95,.74),(.7,1.42,.84),(2.1,1.42,1.02),(3.05,.72,1.30),(3.25,-.45,1.66),(2.65,-1.55,2.02),(1.45,-2.25,2.32)],float)
def spline(C,n=400):
    P=np.vstack([2*C[0]-C[1],C,2*C[-1]-C[-2]]); o=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1:i+3]
        for t in np.linspace(0,1,60,endpoint=False):
            o.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    o.append(C[-1]); o=np.array(o); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]
    q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,o[:,k]) for k in range(3)],1),s[-1]
LINE,LEN=spline(CP)
PN=np.array([0,.36,1.]); PN/=np.linalg.norm(PN)
def ribbon(u0,u1,w,peak=.66,po=1.25,off=0.,inner=.72,dz=0.,n=90,m=10,sc=1.,bow=.10):
    """tapered shell on the cut line between u0..u1. v runs inner->outer"""
    idx=np.linspace(u0,u1,n)*(len(LINE)-1); L=np.stack([np.interp(idx,np.arange(len(LINE)),LINE[:,k]) for k in range(3)],1)
    c=np.array([1.2,0,1.2]); L=(L-c)*sc+c
    T=np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.cross(T,PN); N/=np.linalg.norm(N,axis=1)[:,None]
    # outward = away from the figure
    if N[int(n*.7)]@(L[int(n*.7)]-c)<0: N=-N
    p=math.log(.5)/math.log(peak); rows=[]
    for i in range(n):
        t=i/(n-1); W=w*max(math.sin(math.pi*t**p),0)**po+.004
        r=[]
        for j in range(m):
            v=j/(m-1); q=off+W*(v-inner); r.append(tuple(L[i]+N[i]*q+PN*(dz-bow*W*(1-(2*v-1)**2))))
        rows.append(r)
    return rows
G={}
G["main"]=ribbon(0,1,1.15)
G["core"]=ribbon(.10,.985,.17,off=.27,dz=.02,bow=0,peak=.70)
G["ink"]=ribbon(.12,.97,1.5,inner=.60,dz=-.06,peak=.64)
G["air"]=ribbon(.16,.93,1.55,inner=.74,dz=-.12,peak=.62,n=80)
G["arc1"]=ribbon(.30,1.0,.13,off=.62,dz=.10,peak=.6,bow=0)
G["arc2"]=ribbon(.02,.72,.10,off=.42,dz=-.10,peak=.7,bow=0)
G["arc3"]=ribbon(.42,.99,.09,off=-.86,dz=.06,peak=.5,bow=0)
G["arc4"]=ribbon(.20,.90,.07,off=-.62,dz=.14,peak=.6,bow=0)
# ground dash streak: long tapered brush stroke, slightly bowed, x -4..3
def ground(x0,x1,w,peak,bend=0.,n=60,m=8,z=.02):
    p=math.log(.5)/math.log(peak); R=[]
    for i in range(n):
        t=i/(n-1); W=w*math.sin(math.pi*min(max(t,1e-4),1-1e-4)**p)**.9+.004; x=x0+(x1-x0)*t; y=bend*math.sin(math.pi*t)
        R.append([(x,y+W*(j/(m-1)-.5),z+.07*W*math.sin(math.pi*j/(m-1))) for j in range(m)])
    return R
G["gst"]=ground(-4.2,2.9,.95,.5)
G["gst2"]=ground(-4.0,1.6,.40,.4,bend=.35,z=.05)
# flat ring band (wind / dust), radius 1, v inner->outer, slightly dished
def ring(r0,r1,h,a0=0,a1=360,n=97,m=8,taper=True):
    R=[]
    for i in range(n):
        t=i/(n-1); a=math.radians(a0+(a1-a0)*t); k=max(math.sin(math.pi*t),.002)**.7 if taper else 1
        R.append([((r1-(r1-r0)*k*(1-v))*math.cos(a),(r1-(r1-r0)*k*(1-v))*math.sin(a),h*k*(v**2)) for v in [j/(m-1) for j in range(m)]])
    return R
G["ringA"]=ring(.55,1.,.16,20,330)
G["ringB"]=ring(.72,1.,.10,200,480)
if __name__=="__main__":
    src="\n".join(f"{k} = {sheet(v,.003)}" for k,v in G.items())
    build("drawcut",src,view="iso")
    json.dump({k:[[list(map(float,p)) for p in r] for r in v] for k,v in G.items()},open(os.path.join(M,"drawcut_grid.json"),"w"))
    json.dump(dict(line=LINE.tolist(),len=LEN),open(os.path.join(M,"drawcut_line.json"),"w")); print("len",LEN)
    build("ground","ground = box(160,160,.2,at=(0,0,-.1))",render=False)




