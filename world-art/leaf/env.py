from houses import *
from mathutils import noise as NZ
def pad(k,c,rx,ry,rz,n,size,core=True,tone=1.0):
    """flat-bottomed foliage cushion: dark core + leaf cards with rounded normals"""
    c=V(c); n=int(n*1.55); size*=.80; rz*=1.18
    if core:
        sg,rg=10,4; P=lambda i,j:c+V((rx*.66*math.sin(math.pi*i/rg)*math.cos(2*math.pi*j/sg),ry*.66*math.sin(math.pi*i/rg)*math.sin(2*math.pi*j/sg),(rz*.56 if i<rg/2 else rz*.16)*math.cos(math.pi*i/rg)))
        for i in range(rg):
            for j in range(sg):
                q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; q=q[1:] if i==0 else q[:3] if i==rg-1 else q; q=[P(0,0),P(1,j),P(1,j+1)] if i==0 else [P(i,j),P(rg,0),P(i,j+1)] if i==rg-1 else q
                g0=random.random()*.12; cu=[(.34+g0,.34),(.62+g0*.3,.34),(.62+g0*.3,.62),(.34+g0,.62)][:len(q)]; k.leafq(q,cu,[tone*max(.34,min(.62,.44+.2*(w.z-c.z)/rz)) for w in q],[(w-c) for w in q])
    for i in range(n):
        t=(i+.5)/n; a=i*2.39996+U(-.3,.3); r=math.sqrt(t); z=math.sqrt(max(0,1-r*r*.92)); low=i%10<3
        p=c+V((rx*r*math.cos(a),ry*r*math.sin(a),rz*(z if not low else -.30*z-.02)*.85)); nr=V((math.cos(a)*r/rx,math.sin(a)*r/ry,(z+.12)/rz if not low else -.55/rz)).normalized()
        f=(nr+V((U(-.35,.35),U(-.35,.35),U(-.1,.35)))).normalized(); x=f.cross(V((0,0,1)) if abs(f.z)<.95 else V((1,0,0))).normalized(); y=f.cross(x); b=U(0,6.28); x,y=x*math.cos(b)+y*math.sin(b),y*math.cos(b)-x*math.sin(b); s=size*U(.8,1.2)/2
        q=[p-x*s-y*s,p+x*s-y*s,p+x*s+y*s,p-x*s+y*s]; uv=[(0,0),(1,0),(1,1),(0,1)]; cc=[tone*max(.42,min(1.05,.62+.42*(w.z-c.z)/rz+U(-.06,.06))) for w in q]; nn=[(nr*1.5+(w-c).normalized()*.6+V((0,0,.5))) for w in q]
        k.leafq(q,uv,cc,nn); k.leafq(q[::-1],uv[::-1],cc[::-1],nn[::-1])
def limb(k,p0,p1,r0,r1,bow=.15,seg=8,n=6):
    p0,p1=V(p0),V(p1); L=(p1-p0).length; b=V((U(-1,1),U(-1,1),1))*L*bow; pts=[p0.lerp(p1,i/n)+b*math.sin(math.pi*i/n)*(.5 if i<n/2 else .8) for i in range(n+1)]; k.tube('bark',pts,[r0+(r1-r0)*i/n for i in range(n+1)],seg,1); return pts
def trunk(k,H,r,lean=(0,0),roots=6,seg=12):
    n=9; pts=[V((lean[0]*(i/n)**1.6+.5*math.sin(i*1.3),lean[1]*(i/n)**1.6+.5*math.cos(i*1.7),-1.5+(H+1.5)*i/n)) for i in range(n+1)]
    R=[r*(1.55 if i==0 else 1.12 if i==1 else 1-.45*i/n) for i in range(n+1)]; k.tube('bark',pts,R,seg,[.6,.9]+[1]*(n-1));
    for i in range(roots): a=2*math.pi*i/roots+U(-.3,.3); d=V((math.cos(a),math.sin(a),0)); q=U(2.2,3.4)*r; k.tube('bark',[d*r*.5+V((0,0,r*1.6)),d*r*1.35+V((0,0,r*.55)),d*q*.8+V((0,0,.25)),d*q+V((0,0,-1))],[r*.42,r*.40,r*.26,r*.1],7,.9)
    return pts
def tree_a():  # umbrella tree, layered crown
    k=Kit('tree_a'); p=trunk(k,40,2.5,(3,2)); top=p[-1]
    for a,h,l,s in((20,.62,17,11),(110,.70,16,10),(200,.60,18,12),(290,.72,15,10)):
        a=math.radians(a); q=p[int(h*9)]; e=q+V((math.cos(a)*l,math.sin(a)*l,10)); limb(k,q,e,1.0,.5); pad(k,e+V((0,0,1.5)),s,s*.9,5.4,34,8.5); e2=q.lerp(e,.62)+V((U(-3,3),U(-3,3),8)); pad(k,e2,s*.72,s*.7,5,20,8)
    pad(k,top+V((0,0,4)),14,13,8.5,58,9.5); return k
def tree_b():  # tall tiered cedar
    k=Kit('tree_b'); p=trunk(k,58,2.2,(1,-1),5)
    for i,(h,r) in enumerate(((17,12),(25,13.5),(33,12),(41,10),(49,7.5))): pad(k,(p[-1].x*h/58+U(-1.5,1.5),p[-1].y*h/58+U(-1.5,1.5),h),r,r*.92,3.6,int(20+r*2.4),8.5)
    pad(k,p[-1]+V((0,0,2)),5,5,5,20,6.5); return k
def tree_c():  # small garden tree
    k=Kit('tree_c'); p=trunk(k,13,1.0,(3,1),4,8)
    for a,l,z,s in((30,6,15,6),(160,7,13,6),(270,5,17,5.5)): a=math.radians(a); e=p[-3]+V((math.cos(a)*l,math.sin(a)*l,z-p[-3].z)); limb(k,p[-3],e,.5,.25,.1,6,4); pad(k,e+V((0,0,.6)),s,s*.9,3,20,5.5)
    pad(k,p[-1]+V((0,0,5)),6,6,3.6,24,5.5); return k
def bush():
    k=Kit('bush'); [pad(k,(x,y,z),s,s*.9,s*.75,13,4.4) for x,y,z,s in((0,0,1.6,3.2),(3,1,1.2,2.5),(-2.6,1.4,1.1,2.4))]; return k
def landmark():
    """The Fallen Elder: storm-felled giant that rooted again at both ends, forming an arch; young trees grow from its back, a bell and lanterns hang below"""
    k=Kit('landmark'); n=26; seg=26; pts=[]; R=[]; C=[]
    for i in range(n+1):
        t=i/n; x=-78+156*t; z=-6+50*math.sin(math.pi*min(1,max(0,t*.96+.02)))**.62-2*t; y=9*math.sin(t*4.2)+3*math.sin(t*9); pts.append(V((x,y,z))); base=13.5-6.5*t+5*max(0,.14-t)/.14+4*max(0,t-.88)/.12
        R.append((lambda b,i:(lambda a:b*(1+.09*math.sin(a*5+i*.24)+.055*math.sin(a*9-i*.31)+.03*math.sin(a*14+i*.5))))(base,i)); C.append(.8 if i in(0,n) else 1)
    r0,r1=R[0],R[-1]; pts=[V((-86,pts[0].y,-26)),V((-83,pts[0].y,-12))]+pts+[V((82,pts[-1].y,-12)),V((84,pts[-1].y,-24))]; R=[r0,r0]+R+[r1,r1]; C=[.7,.75]+C+[.75,.7]; k.tube('bark',pts,R,seg,C); pts=pts[2:-2]; R=R[2:-2]
    def roots(c,out,m,r,sp):
        for i in range(m):
            a=out+(i/(m-1)-.5)*sp+U(-.12,.12); d=V((math.cos(a),math.sin(a),0)); L=U(.8,1.25); q=[c+d*3+V((0,0,U(8,15))),c+d*(15*L)+V((0,0,U(7,10))),c+d*(23*L)+V((d.y*3,-d.x*3,3.2)),c+d*(32*L)+V((-d.y*4,d.x*4,.6)),c+d*(39*L)+V((0,0,-2.5))]
            Q=[];
            for j in range(4):
                a0,a1,a2,a3=q[max(0,j-1)],q[j],q[j+1],q[min(4,j+2)]
                for u in(0,.33,.67): Q.append(.5*((2*a1)+(a2-a0)*u+(2*a0-5*a1+4*a2-a3)*u*u+(3*a1-a0-3*a2+a3)*u**3))
            Q.append(q[4]); k.tube('bark',Q,[r*(1-.82*j/12)*U(.93,1.07) for j in range(13)],10,1)
    roots(V((-76,2,0)),math.pi,8,5.2,4.6); roots(V((76,-4,0)),0,7,3.6,4.4)
    def at(t): i=t*n; j=min(n-1,int(i)); return pts[j].lerp(pts[j+1],i-j)
    for t,H,r,s in((.2,30,2.4,15),(.42,36,2.7,18),(.63,26,2.1,14),(.82,30,2.0,13)):  # young trees
        b=at(t); rad=13.5-6.5*t; b=b+V((0,0,rad*.7)); tp=b+V((U(-4,4),U(-4,4),H)); k.tube('bark',[b-V((0,0,3)),b+V((0,0,2)),b.lerp(tp,.35)+V((1,0,0)),b.lerp(tp,.7)-V((1,1,0)),tp],[r*2,r*1.25,r,r*.8,r*.5],10,1)
        for a in(U(0,1),U(2,3),U(4,5)): e=b.lerp(tp,.62)+V((math.cos(a)*s*.85,math.sin(a)*s*.85,7)); limb(k,b.lerp(tp,.5),e,r*.45,r*.2,.1,7,4); pad(k,e,s*.64,s*.62,5.6,24,8.5)
        pad(k,tp+V((0,0,1)),s*.88,s*.84,8.5,48,9.5)
    for t in(.1,.15,.3,.36,.5,.55,.71,.77,.9): b=at(t); rad=13.5-6.5*t; pad(k,b+V((U(-2,2),U(-2,2),rad*.92)),U(6,9),U(5,7),2.4,14,6,False,.9)
    for i in range(9): t=.12+.76*i/8+U(-.02,.02); b=at(t); rad=13.5-6.5*t; sg=1 if i%2 else -1; L=U(7,16); q=[b+V((0,sg*rad*.95,3)),b+V((U(-1,1),sg*rad*1.07,-3)),b+V((U(-1,1),sg*rad*1.05,-4-L))]; i==4 or k.tube('bark',q,[.32,.24,.06],5,.8)  # 4 hung where the bell was
    # lanterns (bell, striker and all its rope removed on the owner's request, 2026-12-23)
    m=at(.5)
    bx=(m.x+.5,m.y)
    for i in range(30):
        t=.13+.74*(i+.5)/30; b=at(t); rad=13.5-6.5*t; y=U(-.55,.55)*rad; z=b.z-math.sqrt(max(.1,1-(y/rad)**2))*rad*.96; L=U(3,9)
        if abs(b.x-bx[0])<6: continue
        q=V((b.x,b.y+y,z)); k.tube('rope',[q,q-V((0,0,L))],.06,4,1,False); e=q-V((0,0,L)); k.ring('paper',[(.5,e.z-2),(.95,e.z-1.4),(.95,e.z-.7),(.5,e.z-.1)],8,(e.x,e.y),1,[.8,1,1,.8]); k.ring('timber',[(0,e.z-.12),(.56,e.z-.12),(.56,e.z+.12),(0,e.z+.14)],8,(e.x,e.y),1,.55 if False else [.5]*4); k.ring('timber',[(0,e.z-2.2),(.5,e.z-2.2),(.5,e.z-1.98),(0,e.z-1.96)],8,(e.x,e.y),1,[.5]*4)
    return k
def wall():
    k=Kit('wall'); L=24; h=17
    for y,a,p in((-2,0,(-12,-2)),(2,180,(12,2))): k.wall('plaster',p,a,L,3,h-3,back=False)
    k.box('stone',(0,0,.6),(L,5.4,4.8),bev=.0,skip='xX'); [k.box('trim',(0,s*2.12,z),(L,.35,.8),skip='xX') for s in(-1,1) for z in(7.6,)]
    k.slope((-12,-3.6,h-.6),(-12,0,h+1.9),(1,0,0),L,.15,.4); k.slope((12,3.6,h-.6),(12,0,h+1.9),(-1,0,0),L,.15,.4); k.tube('tile',[(-12,0,h+2.2),(12,0,h+2.2)],.55,8,1,False,1)
    for x in(-9,-3,3,9): [k.beam('timber',(x,s*1.9,h-.9),(x,s*3.5,h-1.2),.45,.5,.05,.8) for s in(-1,1)]
    return k
def pier():
    k=Kit('pier'); k.box('stone',(0,0,.8),(7.4,7.4,5.6),bev=.25); k.box('plaster',(0,0,11),(6.2,6.2,16),bev=.12); [k.box('trim',(0,0,z),(6.7,6.7,.9),bev=.1) for z in(7.6,17.6)]
    k.box('trim',(0,0,19.3),(7.6,7.6,.6),bev=.1)
    for i in range(4):
        a=i*math.pi/2; R=lambda x,y,z:V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z)); k.poly('tile',[R(-4.6,-4.6,19.4),R(4.6,-4.6,19.4),R(0,0,23)],[(0,0),(1,0),(.5,.64)],[1,1,.8]); [k.disc('tile',R(-4.1+x*1.17,-4.6,19.5),R(0,-1,0),.36,.4,6) for x in range(8)]; k.tube('tile',[R(-4.7,-4.7,19.6),R(0,0,23.1)],.32,6)
    k.poly('timber',[V((-4.6,-4.6,19.4)),V((-4.6,4.6,19.4)),V((4.6,4.6,19.4)),V((4.6,-4.6,19.4))],[(0,0),(1,0),(1,1),(0,1)],.5); k.ring('tile',[(.7,22.8),(.8,23.4),(.3,23.9),(.45,24.4),(0,25)],8,(0,0),1); return k
def gate():
    """two squat round bastions and a roofed watch-walk; plank leaves stand open"""
    k=Kit('gate')
    for sx in(-1,1):
        c=(sx*24,0); r=9.5; k.ring('stone',[(r+1.3,-1.5),(r+1.1,3.4),(r+.6,4),(r,4.1)],32,c,None,[.7,1,1,1]); k.ring('plaster',[(r+.3,4),(r+.1,8),(r,20),(r,23)],32,c,3,[.75,1,1,.7])
        for z in(9,19.4): k.ring('trim',[(r+.05,z),(r+.5,z+.06),(r+.5,z+1),(r+.05,z+1.06)],32,c,8,[.6,1,1,.9])
        for a in(-120,-60,60,120): a=math.radians(a); n=V((math.cos(a),math.sin(a),0)); RM=Matrix.Rotation(math.atan2(n.x,-n.y),3,'Z'); q=V((*c,0))+n*(r+.12); k.box('pane',q+UPZ*14,(1.6,.2,4.4),RM); [k.box('timber',q+UPZ*14+V((-n.y,n.x,0))*s,(.45,.7,4.9),RM,.05) for s in(-1,1)]; [k.box('timber',q+UPZ*zz,(3,.9,.45),RM,.05) for zz in(11.6,16.5)]
        k.cone(c,22.6,r+3,3.6,6,seg=26); k.ring('plaster',[(3.5,28.2),(3.5,32)],20,c,1,[.8,.7]); k.cone(c,31.7,5.6,.2,5.4,seg=16); k.tube('iron',[(c[0],0,36.8),(c[0],0,39)],[.3,.06],6)
    # walk between the bastions
    for y in(-4.5,4.5): k.beam('timber',(-15.5,y,18.2),(15.5,y,18.2),1.5,1.7,.15); k.box('trim',(0,y*1.02,19.6),(31,.9,1.1),bev=.1); k.rail((-15,y),(15,y),20.3,3,1.6)
    k.box('timber',(0,0,20),(31,10,.5),grain=(0,1,0))
    for x in(-14,-7,0,7,14):
        k.beam('timber',(x,-5.4,17.4),(x,5.4,17.4),.8,.9,.08) ; [k.beam('timber',(x,y,20),(x,y,27.6),.7,.7,.09) for y in(-4.3,4.3)]
    for sx in(-1,1):
        for y in(-4.5,4.5): k.beam('timber',(sx*14.6,y,-1),(sx*14.6,y,17.6),1.7,1.7,.16); k.beam('timber',(sx*14.3,y,11.5),(sx*8.8,y,17.4),.9,.9,.1); k.box('stone',(sx*14.6,y,.6),(2.8,2.8,2.4),bev=.2)
        for i in range(5): k.box('timber',(sx*13.3,-4.9-1.2-i*2.3,8.1),(.5,2.25,15),bev=.05)   # open leaf
        for z in(3,8,13): k.box('iron',(sx*13.0,-10.7,z),(.25,11.4,.8),bev=.05)
    k.slope((-17,-7.4,26.2),(-17,0,31.4),(1,0,0),34,.4); k.slope((17,7.4,26.2),(17,0,31.4),(-1,0,0),34,.4); k.ridge((-17,0,31.6),(17,0,31.6)); [k.beam('timber',(-15.5,y,27.4),(15.5,y,27.4),.8,.9,.08) for y in(-4.3,4.3)]
    return k
def canal():  # 24 long retaining wall + parapet; water side = -Y, path level z=0
    k=Kit('canal'); k.box('stone',(0,.2,-5.2),(24,2,10.4),bev=0,skip='xXY',col=.92); k.box('plaster',(0,.2,1.5),(24,1.5,3),skip='xXzZ'); k.box('trim',(0,.2,3.25),(24,2.3,.6),bev=.12,skip='xX'); k.box('trim',(0,.2,.1),(24,1.8,.5),skip='xX'); return k
def canalpost():
    k=Kit('canalpost'); k.box('stone',(0,.2,-4.6),(3.6,3.4,11.4),bev=.15); k.box('plaster',(0,.2,2.6),(3,3,5),bev=.1); k.box('trim',(0,.2,5.2),(3.8,3.8,.5),bev=.1)
    for i in range(4): a=i*math.pi/2; R=lambda x,y,z:V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)+.2,z)); k.poly('trim',[R(-2.1,-2.1,5.4),R(2.1,-2.1,5.4),R(0,0,7)],[(0,0),(.5,0),(.25,.3)],[1,1,.85])
    return k
def bridge():  # along Y, 44 span, deck 18 wide, rise 3.2
    k=Kit('bridge'); n=22; Y=lambda i:-22+44*i/n; Z=lambda y:.25+3.4*(1-(y/22)**2)
    for i in range(n): y0,y1=Y(i),Y(i+1); a=math.degrees(math.atan2(Z(y1)-Z(y0),y1-y0)); k.box('timber',(0,(y0+y1)/2,(Z(y0)+Z(y1))/2-.2),(18,(y1-y0)*1.0-.08,.42),(a,0,0),.05,U(.86,1),grain=(1,0,0))
    for x in(-8.6,-3,3,8.6): k.tube('timber',[(x,y,Z(y)-1.1-(.0 if abs(x)>5 else .2)) for y in[-22+44*i/14 for i in range(15)]],.75,6,.75)
    for sx in(-1,1):
        for i in range(8): y=-21+6*i; z=Z(y); k.beam('trim',(sx*8.6,y,z-.8),(sx*8.6,y,z+4),.8,.8,.1); k.box('trim',(sx*8.6,y,z+4.2),(1.2,1.2,.45),bev=.1)
        for h in(3.4,1.9): k.tube('trim',[(sx*8.6,y,Z(y)+h) for y in[-21+42*i/14 for i in range(15)]],.32,6)
    for y in(-10,10): [k.beam('timber',(x,y,-11),(x,y,Z(y)-1),1.2,1.2,.12,.7) for x in(-7,0,7)]; k.beam('timber',(-9,y,Z(y)-1.9),(9,y,Z(y)-1.9),1.1,1.1,.1,.75)
    for s in(-1,1): k.box('stone',(0,s*22.6,-5.6),(21,3.4,11.4),bev=.15)
    return k
def tunnel():  # faces -Y, opening 20 wide 17 high, 60 deep with dark end
    k=Kit('tunnel'); r=10; arc=[(r*math.cos(a),7+r*math.sin(a)) for a in[math.pi*i/12 for i in range(13)]]; pr=[(10,0)]+arc+[(-10,0)]
    for j in range(5):
        y0,y1=j*12,(j+1)*12; c0,c1=max(.05,1-j*.27),max(.03,1-(j+1)*.27); L=0
        for i in range(len(pr)-1): a,b=pr[i],pr[i+1]; l=math.hypot(b[0]-a[0],b[1]-a[1]); k.poly('stone',[V((a[0],y0,a[1])),V((a[0],y1,a[1])),V((b[0],y1,b[1])),V((b[0],y0,b[1]))][::1],[(y0/16,L/16),(y1/16,L/16),(y1/16,(L+l)/16),(y0/16,(L+l)/16)],[c0,c1,c1,c0]); L+=l
        if j<4: [k.beam('timber',(s*9.3,y0+6,0),(s*9.3,y0+6,8.5),1,1,.1,(c0+c1)/2) for s in(-1,1)]; k.beam('timber',(-9.6,y0+6,8.6),(9.6,y0+6,8.6),1,1.1,.1,(c0+c1)/2) if False else [k.beam('timber',(9.3*math.cos(a),y0+6,8+9*math.sin(a)),(9.3*math.cos(b),y0+6,8+9*math.sin(b)),1,1,.08,(c0+c1)/2) for a,b in[(math.pi*i/5,math.pi*(i+1)/5) for i in range(5)]]
    k.poly('dark',[V((-10,58,0)),V((10,58,0)),V((10,58,17.2)),V((-10,58,17.2))],[(0,0)]*4,.1)
    # face: voussoirs + jambs + hood
    for i in range(13): a=math.pi*(i)/12; k.box('stone',(11.6*math.cos(a),-.6,7+11.6*math.sin(a)),(3.4,3.2,2.95),Matrix.Rotation(-a,3,'Y') if False else (0,-math.degrees(a),0),.22,U(.85,1.05) if i!=6 else 1.1)
    for s in(-1,1): [k.box('stone',(s*11.8,-.6,z),(3.8,3.4,2.6),bev=.22,col=U(.85,1)) for z in(-.2,2.4,5)]; k.box('stone',(s*16.8,.6,8),(7,3,20),bev=.3,col=.95); k.box('stone',(s*16.8,.2,18.6),(8,4.4,1.4),bev=.2)
    k.box('stone',(0,.8,21.2),(28,3,5.4),bev=.3,col=.95); k.box('stone',(0,.2,24.4),(30,4.6,1.4),bev=.2); pent(k,-9,9,-.9,24,4.6,1.8); return k
def eastgate():  # closed toll gate for the pass, 30 wide, faces -Y
    k=Kit('eastgate')
    for s in(-1,1): k.box('stone',(s*13.5,0,9),(6,7,21),bev=.35); k.box('trim',(s*13.5,0,19.9),(6.9,7.9,.9),bev=.12); k.beam('timber',(s*9.6,-1,-1),(s*9.6,-1,17),1.8,1.8,.16)
    for s in(-1,1):
        for i in range(4): k.box('trim',(s*(1.16+2.24*i),-.8,7.4),(2.2,.6,14.2),bev=.06)
        for z in(2.6,7.4,12.2): k.box('iron',(s*4.5,-1.2,z),(8.6,.25,.9),bev=.06)
    k.beam('timber',(-6,-1.9,7),(6,-1.9,7),1,1,.1); k.beam('timber',(-17,-1,17.6),(17,-1,17.6),1.8,1.9,.18); k.beam('timber',(-11,-1,14.9),(11,-1,14.9),1.1,1.2,.1)
    k.slope((-18,-6.2,18.6),(-18,-.5,22.8),(1,0,0),36,.35); k.slope((18,5.2,18.6),(18,-.5,22.8),(-1,0,0),36,.35); k.ridge((-18,-.5,23),(18,-.5,23)); return k
def cliff(name,sd,w=130,h=115,d=16):
    k=Kit(name); nx,nz=34,26; T=TILE['cliff']; random.seed(sd)
    def P(i,j):
        u,v=i/nx,j/nz; x=-w/2+w*u; z=-8+(h+8)*v; b=NZ.fractal(V((x*.018+sd*9,z*.012,sd)),1,2,4); s=NZ.noise(V((x*.05+sd,z*.02,3)))
        st=math.floor(v*7+b*1.4)*3.0; led=NZ.noise(V((x*.16,z*.22,sd*3)))*1.8; edge=min(1,min(u,1-u)*5); y=st+z*.10-b*d*1.5-abs(s)*16+led*1.6+(1-edge)**2*16
        return V((x+NZ.noise(V((z*.1,x*.1,7)))*2,y,z+NZ.noise(V((x*.06,z*.06,sd+5)))*(5 if j not in(0,) else 0)))
    G=[[P(i,j) for j in range(nz+1)] for i in range(nx+1)]
    for i in range(nx):
        for j in range(nz):
            q=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]]; nn=(q[1]-q[0]).cross(q[3]-q[0]); uv=[((p.x if abs(nn.x)<abs(nn.y)*1.2 else p.y)/T,(p.z-p.y*.3)/T) for p in q]; cc=[max(.62,min(1.05,.92+.05*(1 if p.y<8 else -1)*2-(.2 if p.z<2 else 0))) for p in q]; k.poly('cliff',q[:3],uv[:3],cc[:3]); k.poly('cliff',[q[0],q[2],q[3]],[uv[0],uv[2],uv[3]],[cc[0],cc[2],cc[3]])
    for i in range(nx): a,b=G[i][nz],G[i+1][nz]; q=[a,b,V((b.x,b.y+34,b.z+3)),V((a.x,a.y+34,a.z+3))]; k.poly('cliff',q,[(p.x/T,p.y/T) for p in q],1)
    return k
def boulder(name,sd,r):
    k=Kit(name); import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); T=16
    for v in bm.verts: c=v.co.copy(); q=[c.dot(V((math.sin(i*2.1+sd),math.cos(i*3.7+sd),math.sin(i*1.3+sd*2))).normalized()) for i in range(9)]; f=1; m=max(q); f=min(1,.80/m) if m>.8 else 1; v.co=c*f*(1+.10*NZ.noise(c*2.5+V((sd,0,0))))*r; v.co.z=v.co.z*.72+r*.42
    for f in bm.faces: n=f.normal; ax=max(range(3),key=lambda i:abs(n[i])); a,b=[(1,2),(0,2),(0,1)][ax]; k.poly('stone',[v.co for v in f.verts],[(v.co[a]/T,v.co[b]/T) for v in f.verts],[max(.6,min(1.05,.65+.4*v.co.z/r)) for v in f.verts])
    bm.free(); return k
def stall():
    k=Kit('stall'); [k.beam('timber',(x,y,-.3),(x,y,z),.55,.55,.07) for x in(-5,5) for y,z in((-3,8.2),(3,9.6))]; k.box('timber',(0,-2.2,3.3),(11,3,.35),bev=.06); k.box('trim',(0,-3.5,1.8),(10.6,.25,2.8),grain=(0,0,1)); k.box('timber',(0,2.6,5),(10,1.2,.25)); [k.beam('timber',(-5.4,y,z),(5.4,y,z),.4,.4,.05) for y,z in((-3,8.2),(3,9.6))]
    R=9
    for i in range(10):
        x0,x1=-6+1.2*i,-4.8+1.2*i; ys=[-5,-2.5,0,2.5,4.4]; zz=lambda y:9.0+y*.24-.35*math.sin((y+5)/9.4*math.pi)
        for a,b in zip(ys,ys[1:]):
            q=[V((x0,a,zz(a))),V((x1,a,zz(a))),V((x1,b,zz(b))),V((x0,b,zz(b)))]; k.poly('cloth' if i%2 else 'cloth2',q,[(0,0)]*4,1); k.poly('cloth' if i%2 else 'cloth2',q[::-1],[(0,0)]*4,.7)
        z=zz(-5); m=(x0+x1)/2; q=[V((x0,-5,z)),V((x0,-5.1,z-.8)),V((m,-5.1,z-1.25)),V((x1,-5.1,z-.8)),V((x1,-5,z))]; k.poly('cloth' if i%2 else 'cloth2',q,[(0,0)]*5,.95); k.poly('cloth' if i%2 else 'cloth2',q[::-1],[(0,0)]*5,.7)
    for i in range(3):   # produce trays
        x=-3.4+3.4*i; k.box('timber',(x,-2.3,3.65),(3,2.4,.4),(12,0,0),.05,.8); [k.ring(('fruit_a','fruit_b','fruit_c')[i],[(0,z),(.24,z+.08),(.3,z+.28),(.18,z+.5),(0,z+.54)],7,(x-1.1+.55*(j%5),-3.1+.5*(j//5)),1,[.6,.8,1,1,1]) for j in range(20) for z in(3.72+.1*(j//5),)]
    [k.ring('foil',[(.5,z),(.7,z+.5),(.55,z+1.2),(.3,z+1.4),(0,z+1.4)],9,(x,2.6),1,[.5,.8,1,.8,.5]) for x,z in((-4,5.1),(-2.4,5.1),(1,5.1),(3.6,5.1))]; return k
def board():  # roofed notice board, 9 wide
    k=Kit('board'); [k.beam('timber',(x,0,-.6),(x,0,8.6),.8,.8,.09) for x in(-4.6,4.6)]; k.box('timber',(0,0,5),(8.8,.35,5),bev=.05); [k.box('timber',(0,-.1,z),(9.2,.6,.45),bev=.06) for z in(2.4,7.6)]; k.slope((-5.8,-2.1,8.2),(-5.8,0,9.8),(1,0,0),11.6,.12,.3); k.slope((5.8,2.1,8.2),(5.8,0,9.8),(-1,0,0),11.6,.12,.3); k.tube('tile',[(-5.9,0,10),(5.9,0,10)],.4,8,1,True,1)
    for x,z,w,h,a in((-3.1,5.6,1.5,2.1,3),(-1.2,5.1,1.7,2.5,-4),(.9,5.8,1.4,1.8,2),(2.8,5.2,1.7,2.4,5),(-2.6,3.5,1.3,1.4,-6),(.6,3.6,1.6,1.3,4),(3.2,3.4,1.1,1.2,-3)): k.box('paper',(x,-.23,z),(w,.06,h),(0,a,0)); [k.box('timber',(x+U(-.05,.05),-.28,z+h*.32-i*.32),(w*.68,.03,.07),(0,a,0),0,.3) for i in range(int(h/.42))]
    return k
def post():  # blank signpost, two arrow boards; text goes on by SurfaceGui
    k=Kit('post'); k.beam('timber',(0,0,-1),(0,0,11.5),.8,.8,.1); k.box('stone',(0,0,.2),(2,2,1),bev=.2); k.ring('trim',[(.75,11.4),(.75,11.6),(0,12.4)],4,(0,0),1)
    for z,s in((9.3,1),(7.2,-1)): q=[(-1*s,-.55,z-.8),(5.2*s,-.55,z-.8),(6.4*s,-.55,z),(5.2*s,-.55,z+.8),(-1*s,-.55,z+.8)]; f=[V(p) for p in q]; f=f if s>0 else f[::-1]; b=[p+V((0,.3,0)) for p in f][::-1]; k.poly('timber',f,[(p.z/8+z,p.x/8) for p in f],.8); k.poly('timber',b,[(p.z/8+z,p.x/8) for p in b],.8); [k.quad('timber',[f[i],f[i]+V((0,.3,0)),f[(i+1)%5]+V((0,.3,0)),f[(i+1)%5]],.6) for i in range(5)]
    return k
def pole():  # utility pole
    k=Kit('pole'); k.tube('timber',[(0,0,-2),(0,0,34)],[.75,.5],10,.9)
    for z,w in((31,8),(27.6,6.4)):
        k.beam('timber',(-w/2,-.5,z),(w/2,-.5,z),.4,.5,.05); [k.ring('foil',[(.1,z+.2),(.24,z+.35),(.16,z+.55),(.24,z+.7),(0,z+.95)],7,(x,-.5),1,[.8,1,.9,1,1]) for x in(-w/2+.4,-w/4,w/4,w/2-.4)]; [k.beam('iron',(s*.3,-.5,z-1.8),(s*w*.3,-.5,z-.2),.14,.14,0) for s in(-1,1)]
    k.ring('iron',[(0,21.8),(1.1,21.8),(1.1,25),(.9,25.3),(0,25.4)],12,(1.5,0),1,[.6,.8,1,1,1]); [k.box('iron',(0,0,3+i*1.6),(2.2,.18,.18)) for i in range(11)]; return k
def dummy():
    k=Kit('dummy'); k.beam('timber',(0,0,-1),(0,0,6.6),.9,.9,.12); k.beam('timber',(-2.4,0,4.6),(2.4,0,4.6),.6,.6,.08); k.tube('rope',[(0,0,2.3),(0,0,5.2)],[.98,.92],10,1,True,1); k.ring('cloth2',[(0,5.7),(.7,5.8),(.95,6.5),(.7,7.2),(0,7.4)],10,(0,0),1,[.6,.8,1,1,1]); [k.ring('rope',[(1.02,z),(1.14,z+.12),(1.02,z+.26)],10,(0,0),2) for z in(2.5,3.3,4.1,4.9)]; return k
def target():
    k=Kit('target'); [k.beam('timber',(x,.8,-.5),(x*.5,0,7.2),.4,.4,.05) for x in(-1.9,1.9)]; k.beam('timber',(0,3,-.5),(0,0,6.8),.4,.4,.05)
    k.tube('timber',[(0,-.55,4.9),(0,-.05,4.9)],2.3,20,.9,True,2); [k.tube(m,[(0,-.55-.03*(i+1),4.9),(0,-.5,4.9)],r,20,1,True,1) for i,(m,r) in enumerate((('cloth2',2.05),('trim',1.55),('cloth2',1.05),('trim',.5)))]; [k.beam('iron',(x,-1.6,z),(x*.96,-.6,z-.05),.12,.3,0) for x,z in((.5,5.4),(-.8,4.6),(.2,4.7))]; return k
def rack():
    k=Kit('rack'); [k.beam('timber',(x,0,-.3),(x,0,5.4),.5,.5,.06) for x in(-3.4,3.4)]; [k.beam('timber',(-3.8,0,z),(3.8,0,z),.35,.45,.05) for z in(1.4,4.6)]; [k.box('timber',(x,0,.1),(.6,2.6,.4),bev=.06) for x in(-3.4,3.4)]
    for i in range(7): x=-2.7+.9*i; k.beam('timber',(x,-.7,.2),(x+.1,-.36,6.3-.5*(i%3)),.2,.2,0,.8 if i%2 else .55)
    return k
def logs():
    k=Kit('logs'); [(k.tube('timber',[(x,y,-1),(x,y,h)],.95,10,.95,True,1),k.ring('rope',[(.98,h-.9),(1.12,h-.7),(.98,h-.4)],10,(x,y),2)) for x,y,h in((-8,0,3),(-4,2.5,4.4),(0,-.5,5.8),(4,2,7.2),(8.4,-.5,8.4),(12.6,1.4,7))]; return k
def well():
    k=Kit('well'); k.ring('stone',[(3.6,-.6),(3.5,3),(3.7,3.1),(3.7,3.7),(2.6,3.7),(2.6,1)],18,(0,0),2,[.7,1,1,1,1,.3]); k.ring('dark',[(2.62,1.4),(0,1.45)],18,(0,0),1,.1 if False else [.1,.1]); [k.beam('timber',(x,0,0),(x,0,9.4),.6,.6,.08) for x in(-3.2,3.2)]; k.tube('timber',[(-3.6,0,7),(3.6,0,7)],.4,8); k.tube('rope',[(.3,0,7),(.3,0,3.4)],.1,5); k.ring('timber',[(.6,2.9),(.8,4.1),(.68,4.1),(.5,3)],10,(.3,0),1); k.slope((-4.4,-3.4,8.6),(-4.4,0,10.8),(1,0,0),8.8,.2,.3); k.slope((4.4,3.4,8.6),(4.4,0,10.8),(-1,0,0),8.8,.2,.3); k.tube('tile',[(-4.5,0,11),(4.5,0,11)],.4,8,1,True,1); return k
def cart():
    k=Kit('cart'); k.box('timber',(0,0,2.9),(7,3.8,.3),bev=.05); [k.box('timber',(0,s*1.9,3.8),(7,.22,1.7),(s*-8,0,0),.04) for s in(-1,1)]; k.box('timber',(-3.5,0,3.7),(.22,3.8,1.5),bev=.04); [k.beam('timber',(2.5,s*1.4,2.7),(8.4,s*1.2,2.2),.3,.3,.05) for s in(-1,1)]; k.beam('timber',(8.2,-1.4,2.2),(8.2,1.4,2.2),.25,.25,.04); k.beam('timber',(3.4,0,2.8),(3.9,0,-.05),.3,.3)
    for s in(-1,1): y=s*2.5; k.tube('timber',[(2.1*math.cos(a)-.6,y,2.1+2.1*math.sin(a)) for a in[2*math.pi*i/16 for i in range(17)]],.24,6,.85,False,2); [k.beam('timber',(-.6-1.95*math.cos(a),y,2.1-1.95*math.sin(a)),(-.6+1.95*math.cos(a),y,2.1+1.95*math.sin(a)),.2,.2,0) for a in(0,math.pi/3,2*math.pi/3)]; k.disc('iron',(-.6,y,2.1),(0,1,0),.4,.7,8)
    [k.ring('cloth2',[(0,z),(.9,z+.1),(1.05,z+.8),(.6,z+1.5),(.3,z+1.7),(0,z+1.7)],9,(x,y),1,[.5,.7,1,.9,.8,.8]) for x,y,z in((-2,-.7,3.05),(-1.9,.9,3.05),(.2,0,3.05),(-1,0,4.2))]; return k
def bench():
    k=Kit('bench'); k.box('timber',(0,0,1.9),(6,1.6,.35),bev=.07); [k.box('stone',(x,0,.7),(.9,1.4,2),bev=.12) for x in(-2.1,2.1)]; return k
def wire():  # 60 long, three lines, sag 4
    k=Kit('wire'); [k.tube('iron',[(x,-30+60*i/12,-(3.2+.5*j)*(1-(2*i/12-1)**2)) for i in range(13)],.07,4,.4,False,1) for j,x in enumerate((-3.4,2,3.5))]; return k
def laundry():
    k=Kit('laundry'); [k.beam('timber',(x,0,-.4),(x,0,7),.4,.4,.05) for x in(-7,7)]; Z=lambda x:6.7-.7*(1-(x/7)**2); k.tube('rope',[(-7+14*i/8,0,Z(-7+14*i/8)) for i in range(9)],.06,4,1,False)
    for x,w,h,m in((-4.6,2.4,3.2,'cloth'),(-1.6,2.0,2.4,'cloth2'),(1.4,2.6,3.6,'trimcloth'),(4.6,2.2,2.8,'cloth2')):
        n=4; P=lambda i,j:V((x-w/2+w*i/n,.22*math.sin(i*1.9+x)*(j/3),Z(x-w/2+w*i/n)-h*j/3)); [(k.poly(m,q,[(0,0)]*4,1),k.poly(m,q[::-1],[(0,0)]*4,.85)) for i in range(n) for j in range(3) for q in([P(i,j+1),P(i+1,j+1),P(i+1,j),P(i,j)],)]
    return k
def ivy():
    k=Kit('ivy')
    for i in range(46):
        t=random.random(); x=(random.random()-.5)*(4+9*(1-t)); z=.4+t*11; s=U(1.5,2.6)*(1.15-.5*t); f=V((U(-.35,.35),-1,U(-.1,.5))).normalized(); a=f.cross(UPZ).normalized(); b=f.cross(a); g=U(0,6.28); a,b=a*math.cos(g)+b*math.sin(g),b*math.cos(g)-a*math.sin(g); p=V((x,-.25-U(0,.45),z)); q=[p-a*s/1.4-b*s/1.4,p+a*s/1.4-b*s/1.4,p+a*s/1.4+b*s/1.4,p-a*s/1.4+b*s/1.4]; q=q if (q[1]-q[0]).cross(q[3]-q[0]).y<0 else q[::-1]; k.leafq(q,[(0,0),(1,0),(1,1),(0,1)],[U(.62,.98)]*4,[f+V((0,0,.4))]*4)
    return k
def patch(): k=Kit('patch'); k.poly('patch',[V((-20,-20,0)),V((20,-20,0)),V((20,20,0)),V((-20,20,0))],[(0,0),(1,0),(1,1),(0,1)]); return k
def strip(): k=Kit('strip'); k.poly('strip',[V((-16,-8,0)),V((16,-8,0)),V((16,0,0)),V((-16,0,0))],[(0,0),(1,0),(1,1),(0,1)]); return k
ALL.update(ivy=ivy,patch=patch,strip=strip,tree_a=tree_a,tree_b=tree_b,tree_c=tree_c,bush=bush,landmark=landmark,wall=wall,pier=pier,gate=gate,canal=canal,canalpost=canalpost,bridge=bridge,tunnel=tunnel,eastgate=eastgate,cliff_a=lambda:cliff('cliff_a',1),cliff_b=lambda:cliff('cliff_b',2,110,95,20),cliff_c=lambda:cliff('cliff_c',5,90,70,14),boulder_a=lambda:boulder('boulder_a',1,6),boulder_b=lambda:boulder('boulder_b',4,3.4),stall=stall,board=board,post=post,pole=pole,dummy=dummy,target=target,rack=rack,logs=logs,well=well,cart=cart,bench=bench,wire=wire,laundry=laundry)
def mats2():
    TILE.update(rope=4,cloth=8,cloth2=8,trimcloth=8,fruit_a=1,fruit_b=1,fruit_c=1); M=materials()
    for m,c in(('rope',(.45,.33,.18)),('cloth',(.38,.09,.07)),('cloth2',(.72,.64,.5)),('trimcloth',(.09,.14,.3)),('fruit_a',(.7,.15,.05)),('fruit_b',(.8,.42,.06)),('fruit_c',(.25,.38,.08))):
        k=bpy.data.materials.new('M_'+m); k.use_nodes=True; b=k.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.9; M[m]=k
    return M
def make(names,M,seeds=3):
    R={}
    for i,n in enumerate(names):
        random.seed(sum(map(ord,n))); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); R[n]=ALL[n]().build(M,c,75 if n in('landmark','tree_a','tree_b','tree_c') else 38)
    return R
if __name__=='__main__':
    import sys; a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats2()
    for m,c in(('trim',(.42,.13,.12)),('timber',(.55,.36,.24)),('tile',(.30,.38,.55))):
        nt=M[m].node_tree; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0].from_socket; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; nt.links.new(l,x.inputs[6]); x.inputs[7].default_value=(*c,1); nt.links.new(x.outputs[2],bs.inputs['Base Color'])
    N=a[0].split(','); X=0; R=make(N,M); gap=float(a[1]);
    for i,n in enumerate(N):
        t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
        for o in R[n]: o.location=(i%int(a[2])*gap,i//int(a[2])*gap*1.1,0)
    w=(min(len(N),int(a[2]))-1)*gap; s=max(w,gap*.9); preview(f'{W}/prev_{a[3]}.jpg',(w/2-s*.25,-s*float(a[4]),s*float(a[5])),(w/2,0,s*float(a[6])),32)
