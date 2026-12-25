"""Small greenery in the style of leaves4 (2026-12-22): replaces the last see-through leaf cards.
House ivy, window boxes and pots, old logs, and three forest plants instead of the card ferns. Leaf meshes only: planters, logs and houses stay as they are.
gentle_blender leaves5.py prev|export  -> chk_l5_*.jpg / leaves5.glb + pos_leaves5.json"""
import sys,os
D5=os.path.dirname(os.path.abspath(__file__)); src=open(D5+'/leaves4.py',encoding='utf-8-sig').read(); __file__=D5+'/leaves4.py'; i=src.index("a=sys.argv[sys.argv.index"); exec(src[:i])
import detail,halls

# a clear spot of the overlay texture, for flowers and big plain leaves
CX,CY=json.load(open(D5+'/tex/clear.json'))
def clear(n): return [(CX+.004*math.cos(j*2),CY+.004*math.sin(j*2)) for j in range(n)]
def sprig(k,p,d,N,l,w,g,hang=.25,tone=1.0,w0=0.0,TS=3.2):
    """one rounded solid leaf (4 triangles) showing a few painted leaves"""
    d=d.normalized(); s=N.cross(d).normalized(); N=d.cross(s).normalized(); pt=lambda x,y,h:p+d*l*x+s*w*y+N*(l*h)
    O=[pt(0,0,0),pt(.32,1,.10),pt(.74,.8,.10),pt(1,.05,-.02*hang),pt(.74,-.8,.10),pt(.32,-1,.10)]; o=(u_(0,1),u_(0,1)); UV=[(o[0]+y*w/TS,o[1]-x*l/TS) for x,y in((0,0),(.32,1),(.74,.8),(1,.05),(.74,-.8),(.32,-1))]
    cb,cm,ce=green(g-.16,tone,w0),green(g,tone,w0),green(g+.16,tone,w0); C=[cb,cm,ce,ce,ce,cm]; n=(N+V((0,0,.35))).normalized()
    for f in((0,1,5),(1,4,5),(1,2,4),(2,3,4)):
        f=f if (O[f[1]]-O[f[0]]).cross(O[f[2]]-O[f[0]]).dot(N)>0 else (f[0],f[2],f[1]); face(k,[O[x] for x in f],[(n+d*.3*(x in(2,3,4))).normalized() for x in f],[C[x] for x in f],[UV[x] for x in f])
def climb(k,F,w,h,n=34):
    """ivy: overlapping leaves that hang down the wall, wide at the foot"""
    for i in range(int(n*2.3)):
        t=(i+.5)/(n*2.3); z=.5+h*t**.85*u_(.88,1); x=u_(-.5,.5)*w*(1.05-.7*t); p,nr=F(x,z); sd=nr.cross(V((0,0,1))).normalized(); d=(V((0,0,-1))+sd*u_(-.75,.75)+nr*u_(.10,.45)).normalized(); l=u_(1.9,2.8)*(1.1-.35*t); nn=(nr+V((0,0,.45))).normalized(); nn=(nn-d*nn.dot(d)).normalized()
        sprig(k,p+nr*u_(.05,.22)-d*l*.3,d,nn,l,l*u_(.36,.46),u_(.35,.72)+.12*t,w0=u_(-.06,.08))
def bigleaf(k,o,a,L,w,rise,g=.55,seg=3,tone=1.0,w0=0.0):
    """broad arched leaf with a light middle rib, from the ground outwards"""
    d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); P=[]
    for t,q in zip((0,.38,.74,1.0) if seg==3 else (0,.5,1.0),(.10,.85,.95,0) if seg==3 else (.12,1,0)): P.append((o+d*L*t+V((0,0,rise*math.sin(min(1,t*1.02)*2.5))),w*q,t))
    for (p0,w0_,t0),(p1,w1,t1) in zip(P,P[1:]):
        up=lambda q:V((0,0,q*.30)); T=(p1-p0).normalized(); n=T.cross(s).normalized(); n=n if n.z>0 else -n
        for sg in(-1,1):
            q=[p0,p1,p1+s*sg*w1+up(w1),p0+s*sg*w0_+up(w0_)]; c=[green(g+.24*t0-.18,tone,w0),green(g+.24*t1,tone,w0),green(g+.30*t1-.06,tone,w0),green(g+.24*t0-.22,tone,w0)]; m=(n-s*sg*.25).normalized()
            if w1==0: q=q[:2]+q[3:]; c=c[:2]+c[3:]
            if (q[1]-q[0]).cross(q[2]-q[0]).dot(n)<0: q=q[::-1]; c=c[::-1]
            face(k,q,[m]*len(q),c,clear(len(q)))
def frond(k,o,a,L,w,rise,tone): bigleaf(k,o,a,L*1.05,w*.85,rise*.8,.35+.3*u_(0,1),3)
def plants(k,f,w,o=.55,z=.35,s=1.0,flowers=6):
    N=max(1,round(w/1.9))
    for i in range(N): pad(k,f(-w/2+w*(i+.5)/N,o,z+.12),w/N*.66*s,.70*s,.62*s,4,1.75*s,False,u_(.92,1.06))
def col(r,g,b,m=1.0): return tuple(min(1,max(0,x*m/255)) for x in(r,g,b))
def bloomball(k,c,r,rgb):
    dirs=[]; n=12
    for i in range(n): cz=1-1.75*(i+.5)/n; q=math.sqrt(max(0,1-cz*cz)); b=i*2.39996; dirs.append(V((q*math.cos(b),q*math.sin(b),cz)))
    P=[c+V((e.x*r*u_(.92,1.06),e.y*r*u_(.92,1.06),e.z*r*.8)) for e in dirs]
    q_=lambda e:math.acos(max(-.8,min(1,e.z)))/max(.05,math.sqrt(1-min(.99,e.z*e.z)))
    for f in hull(dirs):
        if (P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]).dot(dirs[f[0]])<0: f=[f[0],f[2],f[1]]
        o=u_(0,1); face(k,[P[x] for x in f],[(dirs[x]+V((0,0,.2))).normalized() for x in f],[col(*rgb,.72+.30*dirs[x].z+u_(-.06,.06)) for x in f],[(o+dirs[x].x*q_(dirs[x])*r*.45,dirs[x].y*q_(dirs[x])*r*.45) for x in f])
def stem(k,a,b,w=.07):
    s=(b-a).cross(V((0,1,.1))).normalized()*w; n=V((0,-1,.4)).normalized(); face(k,[a-s,a+s,b+s*.6,b-s*.6],[n]*4,[green(.2)]*2+[green(.5)]*2,clear(4))
def cup(k,c,r,rgb,tilt):
    x=tilt.cross(V((1,0,0))).normalized(); y=tilt.cross(x)
    for j in range(5): b=j*1.2566; d=x*math.cos(b)+y*math.sin(b); e=tilt.cross(d); q=[c,c+d*r*.62+e*r*.42+tilt*r*.52,c+d*r+tilt*r*.62,c+d*r*.62-e*r*.42+tilt*r*.52]; n=(tilt+d*-.2+V((0,0,.4))).normalized(); q=q if (q[1]-q[0]).cross(q[2]-q[0]).dot(tilt)>0 else q[::-1]; m=[.62,.95,1.06,.95] if q[0] is c else [.95,1.06,.95,.62]; face(k,q,[n]*4,[col(*rgb,v) for v in m],clear(4))
SPOTS=[(0,0,1.2),(4.2,1.6,.95),(-3.6,3.1,1.05),(-3.9,-2.6,.9),(2.2,-4.2,1.0),(1.2,5.4,.8)]
def plant_a():
    """broad-leaf clumps"""
    k=Kit('plant_a')
    for x,y,s in SPOTS:
        o=V((x,y,-.15)); r=u_(0,6); m=5
        for j in range(m): bigleaf(k,o,r+j*6.283/m+u_(-.2,.2),u_(2.0,2.7)*s,.62*s,u_(1.0,1.5)*s,u_(.38,.62),3,w0=u_(-.05,.08))
        for j in range(3): bigleaf(k,o+V((0,0,.2)),r+.5+j*2.09,1.3*s,.46*s,1.9*s,.72,2)
    return k
def plant_b():
    """hydrangea bushes, muted violet and blue"""
    k=Kit('plant_b')
    for n_,(x,y,s) in enumerate(((0,0,1.25),(4.4,1.8,.95),(-3.7,2.6,1.0),(1.6,-3.9,.85))):
        o=V((x,y,-.1)); r=u_(0,6)
        for j in range(7): bigleaf(k,o,r+j*.8976+u_(-.15,.15),2.2*s,.62*s,1.5*s,u_(.36,.55),2)
        for j in range(4 if s>.9 else 3):
            a=r+j*2.2; q=0 if j==0 else .95*s; c=o+V((math.cos(a)*q,math.sin(a)*q,(2.15 if j==0 else 1.65)*s)); stem(k,o,c); bloomball(k,c,.62*s,((146,112,188),(112,128,196),(176,112,170))[(n_+j)%3])
    return k
def plant_c():
    """long-leaved lilies, soft pink"""
    k=Kit('plant_c')
    for x,y,s in SPOTS[:5]:
        o=V((x,y,-.15)); r=u_(0,6)
        for j in range(8): bigleaf(k,o,r+j*.785+u_(-.2,.2),u_(1.9,2.6)*s,.30*s,u_(1.5,2.2)*s,u_(.30,.55),2,w0=-.10)
        for j in range(3):
            a=r+.4+j*2.1; c=o+V((math.cos(a)*.8*s,math.sin(a)*.8*s,u_(2.0,2.7)*s)); stem(k,o,c); cup(k,c,.52*s,((206,124,140),(214,150,150))[j%2],V((math.cos(a)*.6,math.sin(a)*.6,.8)).normalized())
    return k
for m_ in('cloth','linen','linen2','ochre','rope','paper','bronze','horn','foil','bloom','cap','dirt','dark','redwall','leaf'): halls.TILE.setdefault(m_,4)
OLDPAD=pad
def small(k,c,rx,ry,rz,n,size,core=True,tone=1.0): pad(k,c,rx,ry,rz,n,size,False if min(rx,ry)<3 else core,tone)
for m_ in(detail,halls,heroes,forest,env): m_.pad=small; m_.frond=frond; m_.climb=climb; m_.plants=plants
FN5=dict(plant_a=plant_a,plant_b=plant_b,plant_c=plant_c,oldlog=forest.oldlog,academy2w=lambda:(halls.academy2(),halls.academy2w())[1],kagehallin=lambda:(halls.kagehall(),halls.kagehallin())[1],**{n:f for n,f in detail.DET.items() if n!='x_academy'})
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
j=src.index("FM=bpy.data.materials.new"); e=src.index("\nwant="); exec(src[j:e])
want=[x for x in a if x in FN5] or list(FN5); L_={}; pos={}
for n in want:
    KIND='fresh'; random.seed(sum(map(ord,n))); Q.seed(sum(map(ord,n))+11); k=FN5[n](); strands(k) if n in() else None; k.name=n; lf=make_leaf(k,FM); bpy.context.scene.collection.objects.link(lf); L_[n]=lf
    v=[x.co for x in lf.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; q=[(l+h)/2 for l,h in zip(lo,hi)]; pos[lf.name]=[round(x,3) for x in(q[0],q[2],-q[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]; print('TRI',n,sum(len(p.vertices)-2 for p in lf.data.polygons),pos[lf.name])
if 'export' in a:
    tx.image=bpy.data.images.load(D_+'/tex/puff_over.png'); nt.links.new(tx.outputs[0],bs.inputs['Base Color']); json.dump(pos,open(D_+'/pos_leaves5.json','w')); export(list(L_.values()),D_+'/leaves5.glb',True)
else:
    x=0
    for n in('plant_a','plant_b','plant_c','oldlog'):
        if n in L_: L_[n].location=(x,0,0); x+=16
    for i,n in enumerate(q for q in want if q not in('plant_a','plant_b','plant_c','oldlog')): L_[n].location=(i*50,80,0)
    preview(D_+'/chk_l5_plants.jpg',(20,-26,13),(21,0,.5),30); preview(D_+'/chk_l5_houses.jpg',(200,-120,70),(200,80,12),24)
