"""Forest around the Leaf (2026-12-22): giants three times house height + forest floor patches.
gentle_blender -Script forest.py [export] : draws chk_forest.jpg / chk_floor.jpg, 'export' writes forestkit.glb + pos_forest.json"""
import sys, os, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from env import *
D_=os.path.dirname(os.path.abspath(__file__))
TILE.update(bloom=8,reed=8,reedhead=8,cap=8,**{f'branch{i}':TILE.get('bark',8) for i in(1,2,3)})
RAD=math.radians
def bigroots(k,r,m,seed):
    """buttress roots that climb the trunk and snake outward"""
    for i in range(m):
        a=2*math.pi*i/m+U(-.25,.25); q=U(2.3,3.3)*r; pts=[]; R=[]
        for j,(f,z,w) in enumerate(((.45,2.6,.30),(.95,1.35,.36),(1.5,.55,.30),(2.0/3,.0,0),(1,.0,.0))[:3]): b=a+.12*j; pts.append(V((math.cos(b)*r*f,math.sin(b)*r*f,r*z))); R.append(r*w)
        for f,z,w in((.72,.14,.20),(1,-.30,.07)): b=a+U(.2,.45)*f; pts.append(V((math.cos(b)*q*f,math.sin(b)*q*f,r*z))); R.append(r*w)
        k.tube('bark',pts,R,7,.9)
def tier(k,mat,p,H,h,r0,arms,L,r=1.45,tuft=5.5):
    """one ring of solid, nearly level branches for tree jumping (own mesh, named Branch in Studio) with leaf tufts at the ends"""
    c=p[min(8,int(h/H*9))].lerp(p[min(9,int(h/H*9)+1)],h/H*9%1)
    for j,a in enumerate(arms):
        a=RAD(a); l=L*U(.88,1.1); d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); b=U(-1.6,1.6); z=(j%2)*1.6; at=lambda t:c+d*(r0*.55+l*t)+s*b*math.sin(t*3)+V((0,0,z+1.7*t*t+.5*math.sin(t*5)))
        k.tube(mat,[at(t/6) for t in range(7)],[r*q for q in(1.35,1.05,.95,.88,.78,.62,.40)],8,1)
        for t,g,q in((.58,1,.34),(.76,-1,.28)): e=at(t); k.tube(mat,[e,e+d*l*q*.55+s*g*l*q*.45+V((0,0,.9)),e+d*l*q*.8+s*g*l*q*.95+V((0,0,2))],[r*.55,r*.42,r*.2],6,1); pad(k,e+d*l*q*.8+s*g*l*q*.95+V((0,0,2.4)),tuft*.8,tuft*.7,2.4,9,5.4,core=False,tone=.84)
        pad(k,at(1)+V((0,0,.9)),tuft,tuft*.9,2.8,12,6,core=False,tone=.88)
def giant_a():
    """broad old giant: forked crown in layers, two low shelves"""
    k=Kit('giant_a'); H=118; r=6.2; p=trunk(k,H,r,(7,-5),0,14); bigroots(k,r,8,1); top=p[-1]
    for a,h,l,up,s,n in((15,.60,34,16,25,34),(88,.68,30,17,22,30),(160,.57,36,15,26,34),(232,.70,30,18,22,30),(305,.63,34,15,24,32)):
        a=RAD(a); q=p[int(h*9)].lerp(p[int(h*9)+1],h*9%1); e=q+V((math.cos(a)*l,math.sin(a)*l,up)); limb(k,q,e,2.5,1.1,.12,8,6); pad(k,e+V((0,0,3)),s,s*.92,10.5,n,15.5); m=q.lerp(e,.55)+V((U(-5,5),U(-5,5),17)); pad(k,m,s*.68,s*.66,9,18,14.5,tone=.94)
    for a,h,l,s in((120,.46,23,13),(285,.50,21,12)):
        a=RAD(a); q=p[int(h*9)]; e=q+V((math.cos(a)*l,math.sin(a)*l,8)); limb(k,q,e,1.7,.7,.1,7,5); pad(k,e+V((0,0,2)),s,s*.9,5.5,18,10.5,tone=.86)
    tier(k,'branch1',p,H,11,r*1.15,(35,125,215,305),21); tier(k,'branch2',p,H,23,r,(80,170,260,350),23); tier(k,'branch3',p,H,36,r*.9,(20,140,255),24)
    pad(k,top+V((0,0,9)),30,28,17,60,17,tone=1.04); return k
def giant_b():
    """straight sky-reaching cedar in open tiers"""
    k=Kit('giant_b'); H=158; r=5.2; p=trunk(k,H,r,(-4,4),0,13); bigroots(k,r,7,2)
    for i,(h,R) in enumerate(((60,23),(75,30),(90,33),(106,31),(121,26),(136,20),(149,14))):
        a=i*2.3; c=V((p[-1].x*(h/H)**1.6+math.cos(a)*R*.16,p[-1].y*(h/H)**1.6+math.sin(a)*R*.16,h)); pad(k,c,R,R*.92,7.2,int(16+R*1.1),14,tone=.86+.03*i)
        for b in(a,a+2.1,a+4.2): limb(k,(c.x*.9,c.y*.9,h-5),(c.x+math.cos(b)*R*.7,c.y+math.sin(b)*R*.7,h-1),1.0,.35,.08,6,3)
    tier(k,'branch1',p,H,13,r*1.1,(0,90,180,270),20,1.35); tier(k,'branch2',p,H,26,r,(45,135,225,315),22,1.4); tier(k,'branch3',p,H,41,r*.9,(10,130,250),22,1.3)
    pad(k,p[-1]+V((0,0,5)),8.5,8.5,9,18,11); return k
def jumper():
    """mid-size branchy tree that fills the gaps between giants"""
    k=Kit('jumper'); H=66; r=3.1; p=trunk(k,H,r,(4,3),6,11)
    tier(k,'branch1',p,H,8.5,r,(20,110,200,290),18,1.2,5); tier(k,'branch2',p,H,19,r*.95,(65,155,245,335),19,1.2,5.5); tier(k,'branch3',p,H,31,r*.85,(0,125,240),18,1.1,6)
    for a,h,l,q,n in((40,.62,17,13,22),(165,.68,16,12,20),(285,.60,18,13,22)): a=RAD(a); e0=p[int(h*9)]; e=e0+V((math.cos(a)*l,math.sin(a)*l,10)); limb(k,e0,e,1.1,.5,.12,7,5); pad(k,e+V((0,0,2)),q,q*.92,6,n,10)
    pad(k,p[-1]+V((0,0,3)),16,15,9.5,36,11.5,tone=1.03); return k
def bent(k,H,r,path,seg=13,cols=1):
    """trunk through free points (x,y at height share); returns 10 points for tier()"""
    pts=[]
    for i in range(10):
        t=i/9
        for (t0,x0,y0),(t1,x1,y1) in zip(path,path[1:]):
            if t0<=t<=t1+1e-6: u=(t-t0)/(t1-t0); u=u*u*(3-2*u); q=V((x0+(x1-x0)*u,y0+(y1-y0)*u,-1.5+(H+1.5)*t)); break
        pts.append(q)
    k.tube('bark',pts,[r*(1.5 if i==0 else 1.12 if i==1 else 1-.5*i/9) for i in range(10)],seg,[.6,.9]+[1]*8); return pts
def giant_c():
    """leaning twin giant: two trunks from one root, one leaning out"""
    k=Kit('giant_c'); H=128; r=5.6; p=bent(k,H,r,((0,0,0),(.3,-3,2),(.65,-9,4),(1,-6,-3))); bigroots(k,r*1.15,8,3)
    q=[V((2+30*(i/9)**1.25,-1-13*(i/9)**1.2,-1.5+94*i/9)) for i in range(10)]; k.tube('bark',q,[4.6*(1.3 if i==0 else 1-.5*i/9) for i in range(10)],11,[.6,.9]+[1]*8)
    tier(k,'branch1',p,H,10,r*1.1,(75,140,205,250),21); tier(k,'branch2',p,H,24,r,(110,185,255,20),22); tier(k,'branch3',q,94,34,4.0,(-70,10,65),19,1.3)
    for a,h,l,up,s_,n in((100,.62,29,15,23,30),(175,.70,31,16,24,30),(250,.60,28,15,22,28)): a=RAD(a); e0=p[int(h*9)]; e=e0+V((math.cos(a)*l,math.sin(a)*l,up)); limb(k,e0,e,2.2,1,.12,8,6); pad(k,e+V((0,0,3)),s_,s_*.92,10,n,15)
    pad(k,p[-1]+V((0,0,8)),27,26,15,52,16.5,tone=1.04); pad(k,q[-1]+V((0,0,6)),25,23,12,44,15.5); pad(k,q[6]+V((9,-7,6)),14,13,6,20,11,tone=.88); return k
def giant_d():
    """old storm giant: broken top, heavy crooked arms, thin crown, hanging moss"""
    k=Kit('giant_d'); H=88; r=7.4; p=bent(k,H,r,((0,0,0),(.35,4,-2),(.7,1,5),(1,7,2)),15); bigroots(k,r,9,4)
    for i in range(5): a=i*1.257; k.tube('bark',[p[-1]+V((math.cos(a)*2,math.sin(a)*2,-3)),p[-1]+V((math.cos(a)*2.9,math.sin(a)*2.9,U(4,11)))],[1.7,.12],5,.8)
    tier(k,'branch1',p,H,12,r*1.1,(10,95,170,265),24,1.7); tier(k,'branch2',p,H,25,r,(50,140,225,315),25,1.7); tier(k,'branch3',p,H,39,r*.85,(0,115,235),25,1.6)
    for a,h,l,up,s_,n in((30,.60,38,20,21,28),(100,.74,33,24,20,26),(165,.62,40,17,22,28),(240,.76,32,26,20,26),(310,.66,37,19,21,28)):
        a=RAD(a); e0=p[int(h*9)]; e=e0+V((math.cos(a)*l,math.sin(a)*l,up)); w=limb(k,e0,e,2.7,.9,.2,8,7); pad(k,e+V((0,0,2)),s_,s_*.9,7.5,n,14,tone=.92)
        for t in(3,5): m=w[t]; h_=U(7,13); d=V((-math.sin(a),math.cos(a),0)); f=[m+d*1.7,m-d*1.7,m-d*1.1+V((0,0,-h_)),m+d*1.1+V((0,0,-h_))]; uv=[(0,1),(1,1),(1,0),(0,0)]; n_=[V((math.cos(a),math.sin(a),.4))]*4; k.leafq(f,uv,[.8,.8,.5,.5],n_); k.leafq(f[::-1],uv[::-1],[.5,.5,.8,.8],n_)
    return k
def jumper_b():
    """crooked wide tree with a forked crown"""
    k=Kit('jumper_b'); H=54; r=3.4; p=bent(k,H,r,((0,0,0),(.3,5,-1),(.65,-2,4),(1,3,9)),11); bigroots(k,r,6,5)
    tier(k,'branch1',p,H,9.5,r,(45,130,225,310),19,1.25,5.5); tier(k,'branch2',p,H,21,r*.9,(0,85,180,275),20,1.2,5.5); tier(k,'branch3',p,H,33,r*.8,(35,150,270),18,1.1,6)
    for a,l,q,n in((20,20,16,26),(140,18,15,24),(255,21,16,26)): a=RAD(a); e0=p[7]; e=e0+V((math.cos(a)*l,math.sin(a)*l,13)); limb(k,e0,e,1.4,.6,.15,7,5); pad(k,e+V((0,0,2)),q,q*.9,6.5,n,10.5)
    pad(k,p[-1]+V((0,0,4)),14,14,7.5,30,11,tone=1.04); return k
def jumper_c():
    """slim tall gap filler, leaning, crown in uneven steps"""
    k=Kit('jumper_c'); H=88; r=2.8; p=bent(k,H,r,((0,0,0),(.4,3,3),(1,11,6)),10); bigroots(k,r,5,6)
    tier(k,'branch1',p,H,10,r,(0,80,165,255),17,1.15,5); tier(k,'branch2',p,H,22,r*.95,(40,125,210,300),18,1.15,5); tier(k,'branch3',p,H,36,r*.85,(75,195,320),17,1.05,5.5)
    for h,a,q,n in((.56,60,14,22),(.68,200,15,24),(.79,330,13,20),(.90,110,11,18)): c=p[int(h*9)]; a=RAD(a); e=c+V((math.cos(a)*7,math.sin(a)*7,4)); limb(k,c,e,.8,.4,.1,6,4); pad(k,e+V((0,0,1)),q,q*.88,5,n,9.5,tone=.9)
    pad(k,p[-1]+V((0,0,2)),9,9,7,22,9.5,tone=1.04); return k
def frond(k,o,a,L,w,rise,tone):
    """arched leafy strip, textured both sides"""
    d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); P=[]
    for t in(0,.36,.72,1): P.append((o+d*L*(t*.92)+V((0,0,rise*math.sin(t*2.35)+.1)),w*(.45,1,.8,.16)[len(P)],t))
    for (p0,w0,t0),(p1,w1,t1) in zip(P,P[1:]):
        q=[p0-s*w0,p0+s*w0,p1+s*w1,p1-s*w1]; uv=[(.5-.5*w0/w,t0),(.5+.5*w0/w,t0),(.5+.5*w1/w,t1),(.5-.5*w1/w,t1)]; c=[tone*(.5+.5*t0)]*2+[tone*(.5+.5*t1)]*2; n=[V((0,0,1))+d*.35]*4
        k.leafq(q,uv,c,n); k.leafq(q[::-1],uv[::-1],c[::-1],n)
def ferns():
    k=Kit('ferns')
    for i in range(7):
        a=i*2.4; r=0 if i==0 else U(3,7.5); o=V((math.cos(a)*r,math.sin(a)*r,-.1)); s=U(.75,1.25); m=10
        for j in range(m): frond(k,o,2*math.pi*j/m+U(-.2,.2),U(2.8,3.6)*s,.85*s,U(1.5,2.2)*s,U(.7,1))
    return k
def blade(k,mat,o,h,w,lean,a,c0,c1):
    d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); P=[o,o+d*lean*.35+V((0,0,h*.55)),o+d*lean+V((0,0,h))]
    q=[P[0]-s*w,P[0]+s*w,P[1]+s*w*.8,P[1]-s*w*.8]; tr=[P[1]-s*w*.8,P[1]+s*w*.8,P[2]]
    for f,c in((q,[c0,c0,(c0+c1)/2,(c0+c1)/2]),(tr,[(c0+c1)/2]*2+[c1])): z=[(0,0)]*len(f); k.poly(mat,f,z,c); k.poly(mat,f[::-1],z,c[::-1])
def reeds():
    k=Kit('reeds')
    for i in range(85):
        a=i*2.4; r=6.5*math.sqrt((i+.5)/85); o=V((math.cos(a)*r*1.25+U(-.4,.4),math.sin(a)*r*.75+U(-.4,.4),-1.2)); h=U(4.5,8.5)*(1.1-.05*r); blade(k,'reed',o,h,.13,U(.3,1.6),U(0,6.28),.55,1)
        if i%5==0: q=o+V((U(-.3,.3),U(-.3,.3),h+U(.3,1))); k.tube('reed',[o,q],[.06,.05],4,.9); k.tube('reedhead',[q,q+V((0,0,1.5))],[.2,.18],6,1)
    return k
def flowers():
    k=Kit('flowers')
    for i in range(34):
        a=i*2.4; r=6*math.sqrt((i+.5)/34); o=V((math.cos(a)*r*1.2+U(-.5,.5),math.sin(a)*r+U(-.5,.5),-.1)); h=U(1,2.1); [blade(k,'reed',o,h*U(.5,.8),.13,U(.4,.9),U(0,6.28),.5,.85) for _ in range(3)]; k.tube('reed',[o,o+V((0,0,h))],[.05,.04],3,.8); t=U(.28,.42); c=o+V((0,0,h)); tl=V((U(-.3,.3),U(-.3,.3),1)).normalized(); x=tl.cross(V((1,0,0))).normalized(); y=tl.cross(x)
        for b in range(5): b0=b*1.257; q=[c+tl*.05,c+(x*math.cos(b0)+y*math.sin(b0))*t+tl*.16,c+(x*math.cos(b0+1.0)+y*math.sin(b0+1.0))*t+tl*.16]; k.poly('bloom',q,[(0,0)]*3,[.72,1,1]); k.poly('bloom',q[::-1],[(0,0)]*3,[1,1,.72])
    return k
def oldlog():
    """mossy fallen trunk with shelf mushrooms and ferns"""
    k=Kit('oldlog'); pts=[V((-13+26*i/8,.8*math.sin(i*.9),1.6+.25*math.sin(i*1.7))) for i in range(9)]; k.tube('bark',pts,[2.25,2.15,2.1,2.0,2.0,1.9,1.8,1.7,1.5],12,1); limb(k,(4,0,2.4),(8.5,3.8,6.4),.7,.25,.1,6,4); limb(k,(-5,0,2),(-8,-4.4,4.6),.6,.2,.1,6,4)
    for x,s in((-9,2.7),(-3.5,3.2),(2.5,2.9),(8.5,2.2)): pad(k,(x,.8*math.sin((x+13)/26*8*.9),2.6),s,1.9,1.5,9,2.9,core=False,tone=.8)
    for i in range(9):
        x=-10+i*2.4; y=.8*math.sin((x+13)/26*8*.9)-1.95; z=1.3+U(-.5,.8); R=U(.45,.9); w=[V((x+R*math.cos(b),y+.25-R*abs(math.sin(b))*.9,z)) for b in[math.pi+math.pi*j/6 for j in range(7)]]; top=V((x,y+.35,z+.3)); [k.poly('cap',[top,w[j],w[j+1]],[(0,0)]*3,[.75,1,1]) for j in range(6)]; [k.poly('cap',[top-V((0,0,.35)),w[j+1],w[j]],[(0,0)]*3,.6) for j in range(6)]
    for x,y in((-12,2.6),(6,-3),(11,2.4)): [frond(k,V((x,y,0)),2*math.pi*j/8+U(-.2,.2),U(2.4,3.2),.6,1.9,U(.7,1)) for j in range(8)]
    return k
F_=dict(giant_a=giant_a,giant_b=giant_b,jumper=jumper,ferns=ferns,reeds=reeds,flowers=flowers,oldlog=oldlog); NEW=dict(giant_c=giant_c,giant_d=giant_d,jumper_b=jumper_b,jumper_c=jumper_c); ALL.update(F_); ALL.update(NEW)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats2(); KIT='forestkit'
    if 'new' in a: F_=NEW; KIT='forestkit2'
    if 'lift' in a: F_={**{n:F_[n] for n in('giant_a','giant_b','jumper')},**NEW}; KIT='forestkit3'  # all seven trees with longer lower trunks: branches clear of a fight
    for m,c in(('bloom',(.85,.8,.95)),('reed',(.22,.32,.08)),('reedhead',(.16,.08,.03)),('cap',(.75,.5,.28))): q=bpy.data.materials.new('M_'+m); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.9; M[m]=q
    for i in(1,2,3): M[f'branch{i}']=M['bark']
    R=make(list(F_),M); pos={}
    if 'lift' in a:
        for n in F_:
            for o in R[n]:
                me=o.data; uv=me.uv_layers.active
                f=lambda z: 6.5*(lambda t:t*t*(3-2*t))(min(1,max(0,z/7.5)))
                if o.name.endswith('__bark') and uv:
                    pts=[(me.vertices[l.vertex_index].co.z,uv.data[l.index].uv.y) for l in me.loops if 1<me.vertices[l.vertex_index].co.z<40][:4000]; mz=sum(p[0] for p in pts)/len(pts); mv=sum(p[1] for p in pts)/len(pts); k_=sum((p[0]-mz)*(p[1]-mv) for p in pts)/max(1e-6,sum((p[0]-mz)**2 for p in pts)); print('UVSLOPE',o.name,round(k_,4))
                    for l in me.loops: uv.data[l.index].uv.y+=k_*f(me.vertices[l.vertex_index].co.z)
                for v in me.vertices: v.co.z+=f(v.co.z)
                me.update()
    for n in F_:
        t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
        for o in R[n]: cs=[v.co for v in o.data.vertices]; lo=[min(c[i] for c in cs) for i in range(3)]; hi=[max(c[i] for c in cs) for i in range(3)]; c=[(p+q)/2 for p,q in zip(lo,hi)]; pos[o.name]=[round(v,4) for v in(c[0],c[2],-c[1])]
    json.dump(pos,open(D_+f'/pos_{KIT}.json','w'))
    if 'export' in a: export([o for n in F_ for o in R[n]],D_+f'/{KIT}.glb',False)
    put=lambda n,x,y: [setattr(o,'location',(x,y,0)) for o in R[n]]
    if 'lift' in a: [put(n,-150+i*50,(i%2)*30) for i,n in enumerate(('giant_c','jumper_b','giant_a','jumper','giant_b','jumper_c','giant_d'))]; preview(D_+'/chk_lift.jpg',(0,-330,40),(0,0,50),28); preview(D_+'/chk_lift2.jpg',(-20,-95,8),(-5,20,16),26); sys.exit()
    if 'new' in a: put('giant_c',-95,0); put('giant_d',75,10); put('jumper_b',-12,-30); put('jumper_c',-18,40); preview(D_+'/chk_forest2.jpg',(0,-300,60),(0,0,62),30); sys.exit()
    put('giant_a',-75,0); put('giant_b',55,20); put('jumper',-8,-10); put('ferns',-22,-70); put('flowers',2,-72); put('reeds',24,-70); put('oldlog',0,-48)
    preview(D_+'/chk_forest.jpg',(10,-330,70),(-5,0,78),30); preview(D_+'/chk_tiers.jpg',(-8,-130,24),(-8,0,24),24); preview(D_+'/chk_floor.jpg',(1,-112,13),(1,-62,3),30)