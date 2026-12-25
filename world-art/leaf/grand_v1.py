"""The village head's seat, second version (2026-12-22, owner: "nothing grand about the hokage office").
gentle_blender grand.py prev|export   -> chk_grand_*.jpg / grandkit.glb + pos_grand.json
Origin = same as kagehall (hall floor, front = -Y). The walk-in rooms (kagehallin) stay as they are: tier 1 and 2 keep their size."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from halls import *
def finial(k,c,z,s=1.0):
    k.ring('bronze',[(0,z-.6*s),(1.6*s,z),(1.9*s,z+.7*s),(.7*s,z+1.4*s),(1.3*s,z+2.4*s),(1.3*s,z+3.2*s),(.4*s,z+4.2*s),(.28*s,z+7*s),(0,z+9.5*s)],16,c,1,[.6,.9,1,.8,1,1,.9,1,1])
def ribs(k,R0,R1,z0,z1,n,off=0,w=1.5,d=1.3,skip=lambda a:False):
    """square red posts standing against a round wall"""
    for i in range(n):
        a=-90+off+360*i/n
        if skip((a+90+180)%360-180): continue
        b=math.radians(a); k.beam('trim',cyl_at(R0+.25,b,z0),cyl_at(R1+.25,b,z1),w,d,.12)
def lantern_post(k,x,y,z,h=9.5,s=1.0):
    """tall stone light: square plinth, shaft, lit head, broad cap"""
    k.box('stone',(x,y,z+.7*s),(4.2*s,4.2*s,1.5*s),bev=.18); k.box('stone',(x,y,z+1.9*s),(3.1*s,3.1*s,1.0*s),bev=.15); k.beam('stone',(x,y,z+2.2*s),(x,y,z+h-3.4*s),1.7*s,1.7*s,.2); k.box('stone',(x,y,z+h-3.2*s),(3.4*s,3.4*s,.7*s),bev=.18)
    k.box('paper',(x,y,z+h-1.9*s),(2.0*s,2.0*s,2.0*s)); [k.beam('stone',(x+a*1.15*s,y+b*1.15*s,z+h-3*s),(x+a*1.15*s,y+b*1.15*s,z+h-.8*s),.42*s,.42*s,.05) for a in(-1,1) for b in(-1,1)]
    k.ring('stone',[(3.3*s,z+h-.9*s),(3.4*s,z+h-.5*s),(1.7*s,z+h+.6*s),(.6*s,z+h+1.1*s),(0,z+h+1.2*s)],4,(x,y),1,[.6,1,1,1,1],math.pi/4,math.pi/4+2*math.pi); k.ring('bronze',[(0,z+h+1.0*s),(.6*s,z+h+1.3*s),(.62*s,z+h+1.8*s),(0,z+h+2.6*s)],8,(x,y),1)
def grand():
    k=Kit('grand'); k.ring('stone',[(43.5,-2),(43.5,.4),(42.2,.5),(42.2,.98),(37,1.0)],64,(0,0),None,[.7,1,1,1,1])
    # tier 1: red ground hall, posts and arched windows (same shell as before, so the rooms and their colliders fit)
    rwall(k,'redwall',38.4,37,1,18,[(-98.2,-81.8)],12,seg=64,zi=16.7,imat='horn'); hoop(k,38.2,2.0,1.6,.9,'stone',64); hoop(k,37.5,13.2,1.2,.9,seg=64)
    for i in range(18):
        a=-90+20*i
        if i in(0,8,9,10) or abs(math.cos(math.radians(a)))>.93: continue
        through(k,37.95,5,a,4.2,4.2,'paper' if i%3 else 'pane')
    ribs(k,38.3,37.3,1,15,18,10,skip=lambda a:abs(a)<14)
    skirt(k,16.2,46.5,31.4,6.0,40)
    # tier 2: the office floor, cream
    rwall(k,'plaster',31.6,30.4,17.2,33.6,seg=56,zi=30.6,imat='horn'); hoop(k,30.7,29.8,1.2,.9,seg=56)
    for i in range(16):
        a=-90+22.5*i; through(k,31.0,23.2,a,3.8 if i%2 else 4.6,3.6,'paper' if i%4 or i==0 else 'pane')
    ribs(k,31.5,30.8,21.8,30,16,11.25,1.1,1.0)
    # porch: ten tall columns carrying the balcony the village head speaks from
    for x,y in[(s*q,-51) for s in(-1,1) for q in(8.4,17.4,26.4)]+[(s*28.4,-37.5) for s in(-1,1)]:
        k.box('stone',(x,y,.6),(4.4,4.4,2.4),bev=.25); k.box('stone',(x,y,2.1),(3.5,3.5,.8),bev=.2); k.ring('redwall',[(1.55,2.3),(1.6,3),(1.42,17.2),(1.4,17.6)],16,(x,y),1,[.7,1,1,.75]); k.ring('bronze',[(1.62,3.0),(1.82,3.2),(1.82,3.9),(1.6,4.1)],16,(x,y),1); k.ring('bronze',[(1.45,15.6),(1.66,15.8),(1.66,16.4),(1.43,16.6)],16,(x,y),1); k.box('trim',(x,y,18.0),(3.4,3.4,.9),bev=.15); k.beam('timber',(x-3.0,y,18.8),(x+3.0,y,18.8),1.1,1.0,.12)
    k.beam('trim',(-31,-51,19.9),(31,-51,19.9),1.7,1.7,.14); [k.beam('trim',(s*28.4,-53,19.9),(s*28.4,-34,19.9),1.6,1.6,.14) for s in(-1,1)]; [k.beam('timber',(x,-54.6,20.3),(x,-32,20.3),.8,.9,.06,.8) for x in[-27+6*i for i in range(10)]]
    k.box('timber',(0,-43.4,21.1),(64,23.4,.8),bev=.1,grain=(1,0,0)); k.box('trim',(0,-55.1,21.0),(65,.7,1.5),bev=.12); [k.box('trim',(s*32.1,-43.4,21.0),(.7,23.6,1.5),bev=.12) for s in(-1,1)]
    k.rail((-31.6,-54.5),(31.6,-54.5),21.5,3.2,2.1,'trim'); [k.rail((s*31.6,-54.5),(s*31.6,-32.5),21.5,3.2,2.1,'trim') for s in(-1,1)]; [k.ring('bronze',[(0,25),(.55,25.2),(.7,25.8),(.4,26.4),(0,26.9)],10,(x,-54.5),1) for x in(-31.6,-10.5,10.5,31.6)]
    [hang(k,s*x,-51+.0,18.2,1.6,1.55) for s in(-1,1) for x in(12.9,21.9)]; [lamp(k,FRONT(s*7.6,-38.0,10.4),.2) for s in(-1,1)]
    for s in(-1,1): k.box('trim',(s*5.3,-34.6,6.6),(.35,5,10.8),(0,0,-s*8),.04,grain=(0,0,1)); [k.box('bronze',(s*5.05,-34.6,z),(.15,4.8,.5),(0,0,-s*8)) for z in(3.4,9.6)]
    k.box('stone',(0,-46.5,.35),(62,17,1.3),bev=.12); k.box('stone',(0,-56,-.1),(62,2.6,.9),bev=.1); return k
def grandtop():
    k=Kit('grandtop')
    # tier 3: council hall with the great round crest
    skirt(k,32.6,41,26.5,6.4,36); rwall(k,'redwall',28.2,27.2,38,58,inner=False,seg=56); hoop(k,28.2,39.2,1.2,.9,'stone',56); hoop(k,27.5,54.2,1.3,1.0,seg=56)
    for i in range(16):
        a=22.5*i
        if min(a,360-a)>40: arched(k,27.9,43.2,a-90,4.4,5.4,'paper' if i%3 else 'pane')
    ribs(k,28.2,27.5,39,55,16,11.25,1.5,1.3,skip=lambda a:abs(a)<30)
    c=V((0,-28.6,47.6)); RG=lambda r,y,n=40:[c+V((r*COS(2*math.pi*i/n),y,r*SIN(2*math.pi*i/n))) for i in range(n+1)]
    k.disc('trim',c+V((0,1.5,0)),(0,-1,0),10.6,6.0,40); k.disc('horn',c+V((0,-1.62,0)),(0,-1,0),9.0,.5,40); k.tube('bronze',RG(9.5,-1.7),.75,8,1,False); k.tube('bronze',RG(7.9,-1.95),.2,6,1,False)
    [k.disc('bronze',c+V((9.95*COS(t),-1.7,9.95*SIN(t))),(0,-1,0),.95,1.5,8) for t in[2*math.pi*i/12 for i in range(12)]]
    for s in(-1,1): k.beam('trim',(s*12.2,-27.6,38.4),(s*12.2,-27.0,57),2.0,2.6,.16); k.box('bronze',(s*12.2,-28.8,55.6),(2.4,.5,.9),bev=.08)
    # tier 4: long windows under a deep roof
    skirt(k,56.6,40,19,8.6,34); rwall(k,'plaster',20.2,19.6,63.5,79,inner=False,seg=44); hoop(k,20.2,65.4,1.1,.8,seg=44); hoop(k,19.7,75.6,1.2,.9,seg=44)
    for i in range(12): arched(k,19.95,68,-90+30*i,4.2,4.8,'paper' if i%4 else 'pane')
    ribs(k,20.1,19.8,65,76,12,15,1.2,1.1)
    # watch room and roof
    skirt(k,77.6,30.5,11,8.2,28); rwall(k,'redwall',12,11.6,84,96,inner=False,seg=32); hoop(k,11.9,85.6,1.0,.7,seg=32); hoop(k,11.6,93.4,1.0,.8,seg=32)
    for i in range(8): arched(k,11.8,87.6,-90+45*i,3.4,3.4,'paper')
    ribs(k,11.9,11.7,86,94,8,22.5,1.1,1.0); skirt(k,94.6,20.5,1.2,14.5,24); finial(k,(0,0),109.4,1.5)
    # corner bells of the two big roofs
    for R,z,n in((40.2,56.4,8),(30.6,77.4,8)):
        for i in range(n): a=2*math.pi*(i+.5)/n; p=cyl_at(R-.5,a,z); k.beam('iron',p,p-UPZ*1.0,.09,.09,0); k.ring('bronze',[(0,p.z-1.0),(.35,p.z-1.1),(.5,p.z-1.8),(.72,p.z-2.4)],8,(p.x,p.y),1,[.8,1,1,.8])
    return k
def grandwing():
    k=Kit('grandwing')
    for s in(-1,1):
        q=Kit('q'); q.ring('stone',[(22,-2),(22,.5),(18,.98)],40,(0,0),None,[.7,1,1]); rwall(q,'redwall',20,19.4,.5,18,inner=False,seg=40); hoop(q,19.9,2,1.3,.8,'stone',40); hoop(q,19.5,13.8,1.0,.8,seg=40)
        for i in range(12):
            a=-90+30*i; arched(q,19.8,5.4,a,3.6,4.0,'paper' if i%3 else 'pane')
        ribs(q,19.9,19.5,1,15,12,15,1.3,1.1); skirt(q,16.4,25.6,16.4,4.4,30)
        rwall(q,'plaster',17,16.5,19.8,33,inner=False,seg=36); hoop(q,16.6,30,1.0,.8,seg=36); [arched(q,16.8,23.2,-90+36*i,3.4,3.6,'paper' if i%3 else 'pane') for i in range(10)]; ribs(q,16.9,16.7,21,31,10,18,1.1,1.0)
        skirt(q,31.8,25,8.4,7.2,28); rwall(q,'redwall',9,8.7,38,45.5,inner=False,seg=28); [arched(q,8.8,39.8,-90+60*i,2.8,2.4,'paper') for i in range(6)]; hoop(q,8.8,44,.8,.6,seg=28); skirt(q,44.6,14.6,.9,9.6,20); finial(q,(0,0),54.2,1.05); merge(k,q,s*64,2)
        # gallery between hall and side tower
        x0,x1=(35.5,46.5) if s>0 else(-46.5,-35.5); h={'F':[(3.4,7.6,5,10.4)],'B':[(3.4,7.6,5,10.4)]}; u=shell(k,x0,x1,-9,13,.9,14.4,h,skip='RL')
        for S in'FB': k.window(*u[S][:3],5.5,5,4.2,5.4,'paper')
        k.box('stone',((x0+x1)/2,2,-.2),(11,24,2.4),bev=.1); k.gable(x0-1,x1+1,-9,13,15.3,6.6,2.8,0)
    return k
def terrace():
    """stone terrace 14 high: broad centre, two side wings, wide double stair to the avenue"""
    k=Kit('terrace'); H=14; F=-62; SW=27
    def face(p,q,n):
        """battered retaining wall in three courses with a lip, from p to q, looking along n"""
        p,q,n=V((*p,0)),V((*q,0)),V((*n,0)); L=(q-p).length; m=max(1,round(L/13)); d=(q-p)/m
        for i in range(3):
            z0,z1=-2+16*i/3,-2+16*(i+1)/3; o=n*.5*(2-i); c0,c1=(.72,.9,.92)[i],(.9,1,1)[i]
            for j in range(m):
                a,b=p+d*j+o,p+d*(j+1)+o; k.quad('stone',[a+UPZ*z0,b+UPZ*z0,b+UPZ*z1,a+UPZ*z1],[c0,c0,c1,c1],off=(0,i*.37)); k.quad('stone',[a+UPZ*z1,b+UPZ*z1,b+UPZ*z1-n*.6,a+UPZ*z1-n*.6],1)
        k.box('trim',(p+q)/2+n*.35+UPZ*(H-1.2),(L+.8,.8,.7) if abs(d.x)>abs(d.y) else(.8,L+.8,.7),bev=.1)
    def para(a,b):
        v=V((b[0]-a[0],b[1]-a[1],0)); c=(V((*a,0))+V((*b,0)))/2; L=v.length; ax=abs(v.x)>abs(v.y); S=lambda t,h:(L,t,h) if ax else(t,L,h); k.box('plaster',(c.x,c.y,H+1.5),S(1.6,3.0),skip='z'); k.box('trim',(c.x,c.y,H+3.2),S(2.4,.6),bev=.1); m=max(1,round(L/6)); [k.box('stone',V((*a,H+1.5))+v*((i+.5)/m),(3.2,1.9,1.5) if ax else(1.9,3.2,1.5),bev=.12) for i in range(m)]
    face((-52,F),(-SW-2,F),(0,-1)); face((SW+2,F),(52,F),(0,-1)); [face((52,F),(52,-34),(1,0)) if s>0 else face((-52,-34),(-52,F),(-1,0)) for s in(-1,1)]
    for s in(-1,1): a,b=(52,-34),(90,-34); face(a,b,(0,-1)) if s>0 else face((-90,-34),(-52,-34),(0,-1)); face((90,-34),(90,40),(1,0)) if s>0 else face((-90,40),(-90,-34),(-1,0)); k.quad('cobble',[(s*71-19.3,-33.7,H+.03),(s*71+19.3,-33.7,H+.03),(s*71+19.3,40,H+.03),(s*71-19.3,40,H+.03)],1,grain=(0,1,0))
    k.quad('cobble',[(-51.7,F+.3,H+.03),(51.7,F+.3,H+.03),(51.7,64,H+.03),(-51.7,64,H+.03)],1,grain=(0,1,0))
    # double stair with a landing, darker band down the middle
    n=9; dz=H/(2*n); run=1.7; land=9; y=F; z=H; L=[]
    for f in(0,1):
        for i in range(n): L.append((y-run,y,z-dz)); y-=run; z-=dz
        if f==0: L.append((y-land,y,z)); y-=land
    foot=y
    for a,b,zt in L:
        if zt<.05: zt=.12
        k.box('stone',(0,(a+b)/2+.3,(zt-2)/2),(2*SW,b-a+.65,zt+2),bev=.1,skip='Yz'); [k.box('trim',(s*4.4,(a+b)/2+.27,zt-.02),(.5,b-a+.62,.12)) for s in(-1,1)]
    prof=[(F+1,H+2.2),(F-n*run,H/2+2.4),(F-n*run-land,H/2+2.4),(foot-1.0,2.2)]
    for s in(-1,1):
        x=s*(SW+1.4)
        for (ya,za),(yb,zb) in zip(prof,prof[1:]):
            for o in(-1.4,1.4): q=[(x+o,ya,-1.5),(x+o,yb,-1.5),(x+o,yb,zb),(x+o,ya,za)]; w=o>0; N=(V(q[1])-V(q[0])).cross(V(q[3])-V(q[0])); q=q if (N.x>0)==w else q[::-1]; k.quad('stone',q,.92)
            k.beam('trim',(x,ya+.2,za+.25),(x,yb-.2,zb+.25),3.4,.8,.12)
        k.quad('stone',[(x-1.4,foot-1,-1.5),(x+1.4,foot-1,-1.5),(x+1.4,foot-1,2.2),(x-1.4,foot-1,2.2)],.92)
        lantern_post(k,x,foot-4.2,-.3,15.5,1.5); k.box('stone',(x,F-n*run-land/2,H/2+3.1),(4.4,4.4,1.6),bev=.2); lantern_post(k,x,F+2.8,H-.2,11,1.15); lantern_post(k,s*50.6,F+1.8,H-.2,9,.95)
        para((s*(SW+4),F+1),(s*48.4,F+1)); para((s*51,F+4),(s*51,-34)); para((s*52,-33),(s*88,-33)); para((s*89,-32),(s*89,39)); lantern_post(k,s*89,-33,H-.2,8,.9)
    print('STAIR foot y',foot,'steps',len(L)); return k
G=dict(grand=grand,grandtop=grandtop,grandwing=grandwing,terrace=terrace); ALL.update(G)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    for m in('redwall','horn'): M[m]=M['plaster'].copy(); M[m].name='M_'+m
    for m in('linen','linen2','ochre'): M[m]=M['timber'].copy(); M[m].name='M_'+m
    names=list(G); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if 'export' in a:
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_grand.json','w')); export(obs,D_+'/grandkit.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),tile=(.66,.36,.25),plaster=(.95,.91,.82),stone=(.8,.78,.74),redwall=(.70,.22,.15),horn=(.92,.86,.72),cobble=(.64,.63,.64)))
        for n in('grand','grandtop','grandwing'): [setattr(o,'location',(0,0,14)) for o in R[n]]
        preview(D_+'/chk_grand_front.jpg',(24,-300,12),(0,0,58),30); preview(D_+'/chk_grand_near.jpg',(-34,-128,7),(4,-30,38),20); preview(D_+'/chk_grand_side.jpg',(170,-170,60),(0,0,45),30)
