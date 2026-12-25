"""Fuinjutsu: Chalk Dog. A sleeping dog drawn in chalk on the street, with a line round it. Whoever sneaks over the line wakes it: it jumps up out of the drawing and barks him out again. It never leaves its circle."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
CHALK=(.97,.95,.90); RED=(.85,.10,.06); DUST=(.88,.85,.78); WHT=(1,1,1)
DRAW,DONE,CROSS,JUMP,B1,B2,CALM,GONE,END=.10,.44,1.02,1.26,1.42,1.66,2.10,2.44,3.0
C0=Vector((-.6,.9,0)); RR=4.7; YAWD=-14.      # middle of the circle; the dog looks to the right and a little at us
PXA=189.6
def hullset(L):
    """[(p0,p1,r0,r1)] rounded limbs -> one smooth low mesh (voxel remesh, smooth, decimate)"""
    b=bmesh.new()
    for p0,p1,r0,r1 in L:
        V=[]
        for p,r in((p0,r0),(p1,r1)):
            o=bmesh.ops.create_icosphere(b,subdivisions=2,radius=r,matrix=Matrix.Translation(p)); V+=o["verts"]
        fs={f for v in V for f in v.link_faces}; bmesh.ops.delete(b,geom=list(fs),context="FACES_ONLY"); bmesh.ops.convex_hull(b,input=V)
    bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context="VERTS"); me=bpy.data.meshes.new("d"); b.to_mesh(me); b.free(); o=bpy.data.objects.new("d",me); bpy.context.scene.collection.objects.link(o)
    m=o.modifiers.new("r","REMESH"); m.mode="VOXEL"; m.voxel_size=.075; m=o.modifiers.new("s","SMOOTH"); m.iterations=6; m.factor=.5; m=o.modifiers.new("d","DECIMATE"); m.ratio=.16
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q=e.to_mesh(); q.calc_loop_triangles(); v=[tuple(x.co) for x in q.vertices]; f=[tuple(t.vertices) for t in q.loop_triangles]; bpy.data.objects.remove(o); return v,f
def coat(g,v,f):
    """side faces: the painted side view; faces that look forward, back or up: plain coat"""
    for t in f:
        p=[Vector(v[i]) for i in t]; n=(p[1]-p[0]).cross(p[2]-p[0])
        if n.length<1e-9: continue
        n.normalize()
        if abs(n.y)>.42: uv=[atlas(min(1020,max(4,(q.x+2.3)*PXA)),min(764,max(4,768-q.z*PXA*.94))) for q in p]
        elif abs(n.x)>abs(n.z): uv=[atlas(300+q.y*170,772+(4.2-min(4.2,max(0,q.z)))*40) for q in p]
        else: uv=[atlas(500+q.x*150,860+q.y*80) for q in p]
        g.add(p,[(0,1,2)],uv)
def dog(bark):
    V=lambda *a:Vector(a); up=.34 if bark else 0; hx=.22 if bark else 0
    L=[(V(-1.2,0,2.02),V(.75,0,2.24),.70,.86),(V(.75,0,2.4),V(1.2+hx*.6,0,3.0+up*.5),.80,.64),(V(1.36+hx,0,3.36+up),V(1.52+hx,0,3.38+up),.66,.60),(V(1.8+hx,0,3.22+up*1.3),V(2.36+hx,0,3.16+up*1.9),.36,.25)]
    if bark: L+=[(V(1.62+hx,0,2.98+up*.8),V(2.10+hx,0,2.66+up*.9),.25,.17)]
    for s in(1,-1): L+=[(V(1.18+hx,s*.40,3.86+up),V(1.02+hx-(.12 if bark else 0),s*.52,4.50+up*.8),.24,.05),(V(.78,s*.44,1.95),V(.98+(.12 if bark else 0),s*.50,.36),.36,.22),(V(1.0+(.12 if bark else 0),s*.50,.20),V(1.22+(.12 if bark else 0),s*.50,.17),.23,.18),(V(-1.15,s*.42,1.9),V(-1.42,s*.52,1.02),.52,.28),(V(-1.42,s*.52,1.02),V(-1.20,s*.52,.32),.26,.20),(V(-1.18,s*.52,.20),V(-.95,s*.52,.17),.23,.18)]
    g=Geo("solid",smooth=70); coat(g,*hullset(L)); sw=lambda x0:atlas(x0,990)
    def ball(c,r,col,sq=(1,1,1)):
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=1,radius=r); b.verts.ensure_lookup_table(); g.add([Vector((v.co.x*sq[0],v.co.y*sq[1],v.co.z*sq[2]))+Vector(c) for v in b.verts],[tuple(v.index for v in f.verts) for f in b.faces],[sw(col)]*len(b.verts)); b.free()
    ball((2.58+hx,0,3.22+up*1.9),.17,320,(.8,1.05,.8))
    for s in(1,-1): ball((1.86+hx,s*.40,3.58+up*1.05),.115,320,(.9,.6,1.25)); ball((1.925+hx,s*.44,3.63+up*1.05),.040,576)
    if bark: ball((1.98+hx,0,2.98+up*1.25),.17,440,(1.7,1.,.55))
    # red cord collar and a small bell
    cc=Vector((1.02+hx*.5,0,2.78+up*.4)); R=Matrix.Rotation(math.radians(38),3,"Y"); n=14; P=[];
    for i in range(n+1): a=TAU*i/n; c=R@Vector((.80*math.cos(a),.80*math.sin(a),0)); d=c.normalized(); P.append([cc+c+d*(.10*math.cos(TAU*k/5))+(R@Vector((0,0,1)))*(.10*math.sin(TAU*k/5)) for k in range(6)])
    v,f,u=grid(P,[[sw(60)]*6]*(n+1)); f=[q[::-1] for q in f]; g.add(v,f,u); ball(tuple(cc+R@Vector((.95,0,-.12))),.19,190); return g
def meshes():
    M={"dog_c0":dog(False),"dog_c1":dog(True)}
    C_=crom([(0,0,0),(-.45,0,.30),(-.55,0,.85),(-.15,0,1.15),(.25,0,.95),(.15,0,.65)],14); g=Geo("solid",smooth=70); t=tube(C_,lambda t:.10+.17*math.sin(PI*min(1,t*.8+.15)),7); coat_uv=[atlas(300+(k%8)*22,790+(k//8)*10) for k in range(len(t.v))]; g.add(t.v,t.f,coat_uv); M["tail"]=g
    M["drawing"]=plane(1,1); M["drawing"].cells=(2,2); M["ring"]=plane(2,2); M["ring"].cells=(2,2); M["bark"]=ribbon(lambda t:(1.3*math.cos(1.05-2.1*t),0,1.3*math.sin(1.05-2.1*t)),lambda t:(.42*math.cos(1.05-2.1*t),0,.42*math.sin(1.05-2.1*t)),18,2,cells=(1,4)); return M
BD=Matrix.Translation(C0)@Matrix.Rotation(math.radians(YAWD),4,"Z")
def dogpos(t):      # hops to the edge of the circle with every bark
    x=.0+1.35*eo(ramp(t,B1-.10,B1+.04))+.75*eo(ramp(t,B2-.10,B2+.04))-1.9*sm(ramp(t,CALM,CALM+.26)); z=(2.0*math.sin(PI*ramp(t,JUMP,JUMP+.17)) if t<JUMP+.17 else 0)+.75*math.sin(PI*ramp(t,B1-.10,B1+.05))+.6*math.sin(PI*ramp(t,B2-.10,B2+.05))+.35*abs(math.sin(PI*2*ramp(t,CALM,CALM+.26)))*(t>CALM); return x,z
def build():
    P_=[];E=[]; W=lambda x,y,z:tuple(BD@Vector((x,y,z)))
    # the drawing
    rc=[(DRAW,CHALK),(CROSS-.01,CHALK),(CROSS,RED),(JUMP+.5,RED),(CALM+.1,CHALK)]
    P_.append(Piece("ring","ring",DRAW,END,cell=lambda t:0 if t<DRAW+.10 else 1 if t<DRAW+.20 else 2 if t<GONE+.24 else 3,tex="ring",grid=(2,2),glow=lambda t:.12+1.5*bump(t,CROSS,CROSS+.5,.2),color=rc,pos=(C0.x,C0.y,.05),rot=(0,0,-70),scale=lambda t:(RR*(1+.05*bump(t,CROSS,CROSS+.25,.3)),)*2+(1,),a=[(END-.25,1),(END,0)]))
    P_.append(Piece("drawing","drawing",DRAW+.16,END,cell=lambda t:0 if t<DONE-.06 else 1 if t<CROSS+.06 else 2 if t<JUMP+.02 else 3 if t<GONE else 1 if t<END-.26 else 3,tex="drawing",grid=(2,2),glow=.12,color=[(CROSS,CHALK),(CROSS+.06,(1.,1.,.96))],pos=W(0,-.1,.06),rot=(0,0,YAWD*.4),scale=lambda t:(5.9*(1+.10*bump(t,CROSS+.05,CROSS+.22,.35)),6.6*(1+.16*bump(t,CROSS+.05,CROSS+.22,.35)),1),a=[(0,1),(JUMP,1),(JUMP+.10,.65),(GONE-.02,.65),(GONE,1),(END-.22,.9),(END,0)]))
    # the dog
    def sc(t):
        q=ramp(t,JUMP-.02,JUMP+.09); s=[.20+.80*back(q,2.2),1.]; k=1+.20*bump(t,JUMP+.16,JUMP+.32,.35)-.0; z=s[0]/k; z*=1+.12*bump(t,B1-.05,B1+.12,.4)+.10*bump(t,B2-.05,B2+.12,.4); g_=1-ei(ramp(t,GONE-.10,GONE+.04),1.5)*.90; return (k*(1+.25*(1-g_)),(k*(.3+.7*q))*(1+.25*(1-g_)),max(.03,z*g_))
    bk=lambda t:1 if B1-.03<=t<B1+.13 or B2-.03<=t<B2+.13 else 0; dp=lambda t:W(dogpos(t)[0],0,dogpos(t)[1]); tilt=lambda t:-16*math.sin(PI*ramp(t,JUMP,JUMP+.17))-9*bump(t,B1-.08,B1+.12,.5)-8*bump(t,B2-.08,B2+.12,.5)
    face=lambda t:YAWD+180*sm(ramp(t,CALM,CALM+.20))*(1 if t<GONE+.2 else 1)
    P_.append(Piece("dog","dog",JUMP-.02,GONE+.04,cell=bk,tex="dog",pos=dp,rot=lambda t:(0,tilt(t),face(t)),scale=sc,color=WHT,glow=lambda t:.55*(1-ramp(t,JUMP+.02,JUMP+.22))))
    def tp(t): p,q=Vector(dp(t)),Euler((0,math.radians(tilt(t)),math.radians(face(t)))).to_quaternion(); s=sc(t); return tuple(p+q@Vector((-1.72*s[0],0,2.35*s[2])))
    P_.append(Piece("tail","tail",JUMP-.02,GONE+.04,tex="dog",pos=tp,rot=lambda t:(34*math.sin(t*30)*(1 if t>B1 else .3),tilt(t),face(t)),scale=sc,color=WHT))
    # what a bark looks like: two broad chalk strokes that fly out of the mouth
    for i,(b,k) in enumerate(((B1,1.),(B2,1.18))):
        x0=dogpos(b+.05)[0]+2.7
        for j,(dx,s) in enumerate(((0,.85),(.9,1.25))): t0=b+.03*j; P_.append(Piece("bark%d%d"%(i+1,j+1),"bark",t0,t0+.34,cell=lambda t,t0=t0:0 if t<t0+.04 else 1 if t<t0+.16 else 2 if t<t0+.25 else 3,tex="bark",grid=(1,4),glow=.25,color=[(t0,CHALK),(t0+.34,DUST)],pos=[(t0,W(x0+dx*.4,-.1,3.4)),(t0+.12,W(x0+1.0+dx,-.1,3.45),"out"),(t0+.34,W(x0+1.7+dx*1.3,-.1,3.45))],rot=(0,-6,YAWD),scale=[(t0,.45*s*k),(t0+.12,1.0*s*k,"out"),(t0+.34,1.16*s*k)]))
    E.append(Emit("up","smoke",JUMP-.01,5,W(0,-.3,.5),box=(3.8,1.6,.3),dir=(0,-.1,1),spread=60,speed=(1.5,3.6),acc=(0,0,-.5),drag=2.4,life=(.45,.7),size=[(0,1.8),(.3,3.6),(1,4.4)],color=[(0,CHALK),(1,DUST)],a=[(0,0),(.08,.62),(.45,.40),(1,0)],grid=(4,4),flip="life",rot=(-30,30),seed=3))
    E.append(Emit("down","smoke",GONE-.03,5,W(0,-.3,.5),box=(4.4,1.6,.3),dir=(0,-.1,1),spread=75,speed=(.8,2.4),acc=(0,0,-.8),drag=2.4,life=(.42,.55),size=[(0,1.6),(.3,3.2),(1,3.9)],color=[(0,CHALK),(1,DUST)],a=[(0,0),(.08,.55),(.45,.34),(1,0)],grid=(4,4),flip="life",rot=(-30,30),seed=13)); return P_,E
# ---------------------------------------------------------------- characters
CROUCH=dict(torso=(52,0,14),head=(-10,0,-10),armR=(-62,0,-6),armL=(20,0,-30),legR=(34,0,6),legL=(-112,0,-8)); GUARDP=dict(torso=(4,0,-16),head=(-4,0,10),armR=(-58,0,6),armL=(-88,0,-6),legR=(24,0,6),legL=(-26,0,-6))
STROLL1=dict(torso=(-5,0,4),head=(-6,0,0),armR=(-170,0,-34),armL=(-170,0,34),legR=(-24,0,3),legL=(20,0,-3)); STROLL2=lie(STROLL1,torso=(-5,0,-4),legR=(20,0,3),legL=(-24,0,-3)); LEAN=lie(STROLL1,torso=(-9,0,0),head=(-8,0,34),legR=(6,0,5),legL=(-10,0,-5))
TIP1=dict(torso=(24,0,8),head=(-18,0,-10),armR=(-104,0,18),armL=(-84,0,-18),legR=(-66,0,4),legL=(-4,0,-4)); TIP2=dict(torso=(20,0,-8),head=(-16,0,10),armR=(-84,0,18),armL=(-104,0,-18),legR=(-4,0,4),legL=(-66,0,-4))
FREEZE=dict(torso=(-6,0,0),head=(12,0,0),armR=(-70,0,44),armL=(-70,0,-44),legR=(-50,0,4),legL=(6,0,-4)); LEAP=dict(torso=(-22,0,0),head=(14,0,0),armR=(-150,0,34),armL=(-150,0,-34),legR=(-50,0,16),legL=(-34,0,-16)); FLEE1=dict(torso=(26,0,8),head=(-10,0,-40),armR=(-150,0,14),armL=(-140,0,-14),legR=(-62,0,4),legL=(50,0,-4)); FLEE2=lie(FLEE1,torso=(26,0,-8),legR=(50,0,4),legL=(-62,0,-4))
if __name__=="__main__":
    R=main3("chalk_dog",build,END,meshes,30)
    if R:
        s,cam,pl,a=R; hero=Actor("hero"); foe=Actor("foe")
        def update(t,f):
            sh=[shake(t,JUMP+.17,.10,.16),shake(t,B1,.13,.18),shake(t,B2,.15,.2)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.4,1.2)); look(cam,(-.4+.9*k+sx,-17.4+.2*k,8.4-.6*k+sz),(-.2+.8*k+sx*.5,1.4,1.7+.7*k+sz*.5),30)
            if t<DONE: an=-70+330*sm(ramp(t,DRAW-.04,DONE)); q=C0+Vector((math.cos(math.radians(an)),math.sin(math.radians(an)),0))*(RR*.66); hero.pose(poses([(0,GUARDP),(DRAW,CROUCH,"out"),(DONE-.04,CROUCH)],t),q,math.radians(an+118))
            else:
                q0=C0+Vector((math.cos(math.radians(260)),math.sin(math.radians(260)),0))*(RR*.66); q1=Vector((-6.6,-1.2,0)); x=ramp(t,DONE+.04,1.12); st=.5+.5*math.sin(t*15); hero.pose(pmix(CROUCH,pmix(STROLL1,STROLL2,st),ramp(t,DONE,DONE+.12)) if x<1 else poses([(1.12,STROLL1),(1.35,LEAN),(END,LEAN)],t),q0.lerp(q1,x),math.radians(lerp(378-360,-82,ramp(t,DONE,DONE+.12))) if x<1 else math.radians(lerp(-82,60,sm(ramp(t,1.12,1.32)))))
            x=ramp(t,.30,CROSS); fx=lerp(10.2,4.0,x); st=.5+.5*math.sin(t*15+1)
            if t<CROSS: foe.pose(pmix(TIP1,TIP2,st),(fx,.1,0),math.radians(-84))
            elif t<B1+.02: foe.pose(poses([(CROSS,TIP1),(CROSS+.07,FREEZE,"out"),(B1,FREEZE)],t),(4.0+.05*math.sin(t*90)*(t>JUMP),.1,0),math.radians(-84))
            else: x=ramp(t,B1+.02,B1+.32); y=ramp(t,B1+.32,2.45); foe.pose(poses([(B1+.02,FREEZE),(B1+.09,LEAP,"out"),(B1+.30,LEAP)],t) if x<1 else pmix(FLEE1,FLEE2,.5+.5*math.sin(t*21)),(4.0+3.2*x+8.*y,.1-1.0*x,1.9*math.sin(PI*x)),math.radians(lerp(-84,94,sm(ramp(t,B1+.18,B1+.36)))))
            pl.update(t,cam)
        run(s,update,a,FPS)
