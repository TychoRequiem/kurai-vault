# Writes vfx_shells.sculta (dust wave, splash crown, ribbon bands, helix, ground disc) and figure.sculta
import math, json, os
OUT=os.path.dirname(os.path.abspath(__file__))
N=96
def grid(fn,nv,nu,closed): return [[fn(i/nu,j/(nv-1)) for i in range(nu if closed else nu+1)] for j in range(nv)]
def ring(prof):
    def f(u,v):
        r,z=prof(v); a=2*math.pi*u; return (r*math.cos(a),r*math.sin(a),z)
    return f
def curl(v):   # breaking wave: low skirt inside, sweeps up, lip folds back over
    t=v
    r=.62+.38*min(1,t/.62)**.9; z=.02+.30*max(0,(t-.12)/.88)**1.7
    if t>.62:
        k=(t-.62)/.38; r=1+.115*math.sin(k*2.3); z=.02+.30*((.62-.12)/.88)**1.7+.20*math.sin(k*1.9)
    return r,z
S={"crown":(ring(lambda v:(1+.30*v**1.5,v)),6,N,True),"wave":(ring(curl),16,N,True),"band":(ring(lambda v:(1+.04*v,v)),3,N,True),
   "disc":(ring(lambda v:(.25+.75*v,.02+.03*v)),6,N,True)}
def helix(u,v):
    a=2*math.pi*1.75*u; r=1.0+.16*u; return (r*math.cos(a),r*math.sin(a),u+(v-.5)*.13)
S["helix"]=(helix,3,170,False)
src=["# VFX shells, unit size. Scaled and shaded in the renderer."]; J={}
for n,(f,nv,nu,cl) in S.items():
    g=grid(f,nv,nu,cl)
    src.append("%s = sheet([%s], t=0.002, closed=%s)"%(n,",".join("["+",".join("(%.4f,%.4f,%.4f)"%p for p in r)+"]" for r in g),"true" if cl else "false"))
    pts=[]
    for j in range(nv):
        for i in range(nu if cl else nu+1):
            u=i/nu; v=j/(nv-1); e=1e-3
            a=f(u,v); b=f(u+e,v); c=f(u,v+e) if v<.5 else f(u,v-e); s=1 if v<.5 else -1
            du=[b[k]-a[k] for k in range(3)]; dv=[(c[k]-a[k])*s for k in range(3)]
            nn=[du[1]*dv[2]-du[2]*dv[1],du[2]*dv[0]-du[0]*dv[2],du[0]*dv[1]-du[1]*dv[0]]
            q=math.sqrt(sum(c*c for c in nn)) or 1; nn=[c/q for c in nn]
            pts.append([round(x,5) for x in (*a,u,v,*nn)])
    J[n]=pts
open(OUT+"/vfx_shells.sculta","w").write("\n".join(src)+"\n"); json.dump(J,open(OUT+"/vfx_shells.json","w"))
open(OUT+"/figure.sculta","w").write("""# Neutral scale figure, 5 studs tall
torso = box(1.96,.98,2.0) | bevel(all,.10,segs=2) | smooth(40)
head = cyl(.60,1.16,segs=28) | bevel(outer_rim,.24,segs=4) | smooth(50)
limb = box(.94,.94,1.98) | bevel(all,.10,segs=2) | smooth(40)
""")
