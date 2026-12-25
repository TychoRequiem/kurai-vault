"""Leaf hero pieces (2026-12-22): main tower + podium, carved cliff, round flat-roof house, tall street house, flags, lanterns, banners, gate doors.
blender -b --python-use-system-env --python heroes.py -- preview <names,comma> <out.jpg> <camx,camy,camz> <lookx,looky,lookz> [lens]
blender -b --python-use-system-env --python heroes.py -- export <out.glb> <names,comma>
Own designs: no village symbol anywhere, the carved faces are invented people."""
import sys, os, json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from env import *
import numpy as np
COS,SIN=math.cos,math.sin
def cyl_at(R,a,z,o=0): return V(((R+o)*COS(a),(R+o)*SIN(a),z))
def arched(k,R,z,adeg,w,h,mat='paper',depth=.62,frame=.42,cross=True):
    """arched window or door on a round wall; h = height to the spring of the arch"""
    a=math.radians(adeg); n=V((COS(a),SIN(a),0)); d=V((-n.y,n.x,0)); p=n*(R+depth); P=lambda x,zz,o=0:p+d*x+n*o+UPZ*(z+zz); r=w/2
    arc=[(r*COS(t),h+r*SIN(t)) for t in[math.pi*i/8 for i in range(9)]]; out=[(r,0)]+arc+[(-r,0)]
    c=P(0,h*.5); q=[P(*x) for x in out]
    for i in range(len(q)): k.poly(mat,[c,q[i],q[(i+1)%len(q)]],[(0,0)]*3,[.95,.8,.8])
    k.tube('timber',[P(x,zz,.12) for x,zz in out],frame*1.15,4,1,True,1); k.box('timber',P(0,-.15,.0),(w+1.6,1.6,.5),Matrix.Rotation(math.atan2(d.y,d.x),3,'Z'),.06)
    if cross:
        RM=Matrix.Rotation(math.atan2(d.y,d.x),3,'Z'); k.box('timber',P(0,(h+r)/2,.1),(.22,.22,h+r),RM); k.box('timber',P(0,h,.1),(w,.22,.22),RM); k.box('timber',P(0,h*.5,.1),(w,.2,.2),RM)
def roundwall(k,R,z0,z1,mat='plaster',seg=48,rep=22):
    k.ring(mat,[(R+.5,z0),(R+.25,z0+2),(R+.05,z1-2.4),(R,z1)],seg,(0,0),max(1,round(2*math.pi*R/rep)),[.68,1,1,.62])
def hoop(k,R,z,h=1.4,o=.7,mat='trim',seg=48): k.ring(mat,[(R,z),(R+o,z+.08),(R+o,z+h-.08),(R,z+h)],seg,(0,0),max(1,round(2*math.pi*R/8)),[.6,1,1,.92])
def skirt(k,z,R,r,rise,seg=30):
    k.cone((0,0),z,R,r,rise,.9,seg,False); N=round(2*math.pi*R/2.6)
    for i in range(N): a=2*math.pi*(i+.5)/N; k.disc('tile',cyl_at(R,a,z+.08),(COS(a),SIN(a),-.15),.8,.5,6)
    N=round(2*math.pi*R/9)
    for i in range(N): a=2*math.pi*i/N; k.beam('timber',cyl_at(r-1,a,z-1.0),cyl_at(R-1.4,a,z-1.1),.8,.9,0,.7)
def tower():
    """the Leaf's main hall: four round tiers, tiled skirts, horned crown. Front = -Y. 176 tall"""
    k=Kit('tower')
    k.ring('stone',[(43,-2),(43,4),(42,5),(40.5,5.1)],48,(0,0),None,[.7,1,1,1])
    roundwall(k,40,5,45); hoop(k,40.1,19); hoop(k,40.1,40,1.8,.9)
    for i in range(18):
        a=-90+20*i
        if i in(0,1,17): continue
        arched(k,40,25.5,a,5.2,6.4,'paper' if i%3 else 'pane')
        if i%2: arched(k,40.2,8.5,a,3.6,4.6,'pane')
        else: b=math.radians(a); k.beam('trim',cyl_at(40.6,b,5),cyl_at(40.6,b,19),2.2,1.4,.1)
    # entrance: porch on four posts, tall doors
    arched(k,40.2,5,-90,11,10,'trim',.5,.8,False)
    for x in(-1,1): k.box('iron',(x*.7,-41.2,11),(.5,.5,2.4),bev=.05)
    for z in(8,13): k.box('iron',(0,-40.9,z),(10,.3,.7))
    for x in(-10,10):
        for y in(-49,-43): k.beam('trim',(x,y,-.5),(x,y,20),1.9,1.9,.2); k.box('stone',(x,y,.6),(3.4,3.4,2.6),bev=.25)
        k.beam('timber',(x,-51,20.4),(x,-39,20.4),1.4,1.5,.12)
    k.beam('timber',(-13,-49,21.6),(13,-49,21.6),1.7,1.8,.16); k.beam('trim',(-15,-49.2,24.0),(15,-49.2,24.0),1.3,1.4,.12); [k.beam('timber',(x,-49,21.6),(x,-49,24),1,1,.08) for x in(-6,0,6)]
    k.slope((-15.5,-54,24.4),(-15.5,-39.4,30.4),(1,0,0),31,.5)
    arched(k,40,31,-110,4.4,4,'paper'); arched(k,40,31,-70,4.4,4,'paper'); arched(k,40,31.6,-90,6.2,3.4,'paper')
    skirt(k,44.4,48,33,9)
    roundwall(k,32,52,90); hoop(k,32.1,53.4,1.2); hoop(k,32.1,71); hoop(k,32.1,85.4,1.8,.9)
    for i in range(14):
        a=-90+360/14*i; arched(k,32,58,a,4.6,6,'paper' if i%4!=2 else 'pane'); arched(k,32,75.4,a+360/28,3.2,4.4,'pane' if i%3 else 'paper')
    skirt(k,89.4,40,24.5,8.4)
    roundwall(k,23.5,96.4,126,seg=40); hoop(k,23.6,97.6,1.2,seg=40); hoop(k,23.6,121.4,1.8,.9,seg=40)
    # great round window: spokes and rings, lit from inside
    c=V((0,-24.2,110)); W=8.2; ring=lambda r,o=0:[c+V((r*COS(t),-o,r*SIN(t))) for t in[2*math.pi*i/28 for i in range(29)]]
    q=ring(W); [k.poly('paper',[c,q[i],q[i+1]],[(0,0)]*3,[1,.8,.8]) for i in range(28)]
    k.tube('trim',ring(W+.4,.3),1.0,8,1,False,6); k.tube('timber',ring(W*.55,.3),.35,6,1,False,4)
    for i in range(8): t=math.pi*i/4+math.pi/8; k.beam('timber',c+V((W*.55*COS(t),-.3,W*.55*SIN(t))),c+V((W*COS(t),-.3,W*SIN(t))),.45,.45,0)
    k.box('plaster',(0,-22,110),(19,3.6,19.5),bev=.8,col=.95); k.box('trim',(0,-23.1,99.7),(20.6,3,1.2),bev=.1); k.box('trim',(0,-23.1,120.3),(20.6,3,1.2),bev=.1)
    for a in(-30,0,35,70,110,145,180,210): arched(k,23.5,104,a,4,6,'paper' if a%2==0 else 'pane')
    skirt(k,125.6,31,16.5,7.4,24)
    roundwall(k,15.5,131.6,146,seg=32); hoop(k,15.6,132.6,1.1,seg=32)
    for i in range(8): arched(k,15.5,136,-90+45*i,3.4,4.2,'paper')
    # crown: broad flat drum with eight curved horns, bronze finial
    k.ring('trim',[(15.5,145),(20,147.4),(20.6,148),(20.6,151),(20,151.6),(0,152.6)],40,(0,0),None,[.6,.9,1,1,1,1]); k.ring('iron',[(20.6,148.8),(21.1,148.9),(21.1,150.1),(20.6,150.2)],40,(0,0),1)
    for i in range(8):
        a=2*math.pi*(i+.5)/8; f=1.0 if i%2 else 1.0; pts=[cyl_at(r,a,z) for r,z in((13,150),(18,152.5),(22.4,157),(24.2,163),(23.4,169.5))]; k.tube('iron',pts,[2.3,2.2,1.8,1.2,.25],8)
    k.ring('iron',[(8,152),(7.4,156),(4,158.5),(2.4,163),(0,163.2)],24,(0,0),2,[.7,1,1,1,1]); k.ring('bronze',[(0,162.6),(2.6,163.6),(3.3,166),(2.4,168.4),(.7,169.6),(.5,172),(0,176)],16,(0,0),1,[.6,.8,1,1,1,1,1])
    # pipes climbing the outside
    for a0,a1,r,z0,z1 in((-150,-128,40.9,5,43),(-28,-48,40.9,5,43),(-140,-118,32.9,52,88),(-46,-62,32.9,52,88)):
        A,B=math.radians(a0),math.radians(a1); zm=(z0+z1)/2; pts=[cyl_at(r,A,z0),cyl_at(r,A,zm-1.5)]+[cyl_at(r,A+(B-A)*i/5,zm) for i in range(6)]+[cyl_at(r,B,zm+1.5),cyl_at(r,B,z1)]; k.tube('iron',pts,.75,8); [k.box('iron',cyl_at(r-.1,q,zz),(2.1,2.1,.7),(0,0,math.degrees(q))) for q,zz in((A,z0+3),(A,zm-4),(B,zm+4),(B,z1-3))]
    return k
def podium():
    """raised stone terrace for the tower, stairs to the south. x +-52, y -50 (front) to 64, top z 14"""
    k=Kit('podium'); H=14
    for i in range(3):
        z0=-2+16*i/3; z1=z0+16/3; o=.45*(2-i); c0,c1=(.72,.9,.92)[i],(.9,1,1)[i]; X_,Yf,Yb=52+o,-50-o,64
        for m in range(8): xa,xb=-X_+2*X_*m/8,-X_+2*X_*(m+1)/8; k.quad('stone',[(xa,Yf,z0),(xb,Yf,z0),(xb,Yf,z1),(xa,Yf,z1)],[c0,c0,c1,c1],off=(0,i*.37)); k.quad('stone',[(xa,Yf,z1),(xb,Yf,z1),(xb,Yf+.5,z1),(xa,Yf+.5,z1)],1)
        for s in(-1,1):
            for m in range(8): ya,yb=Yf+(Yb-Yf)*m/8,Yf+(Yb-Yf)*(m+1)/8; q=[(s*X_,ya,z0),(s*X_,yb,z0),(s*X_,yb,z1),(s*X_,ya,z1)]; k.quad('stone',q if s>0 else q[::-1],[c0,c0,c1,c1] if s>0 else [c1,c1,c0,c0],off=(0,i*.37)); q=[(s*(X_-.5),ya,z1),(s*X_,ya,z1),(s*X_,yb,z1),(s*(X_-.5),yb,z1)]; k.quad('stone',q if s>0 else q[::-1],1)
    k.quad('cobble',[(-51.7,-49.7,H+.03),(51.7,-49.7,H+.03),(51.7,63.7,H+.03),(-51.7,63.7,H+.03)],1,grain=(0,1,0))
    n=14; sw=18
    for i in range(n): k.box('stone',(0,-50-25+(i+.5)*25/n+.6,(i+1)*H/n/1-.5*(i+1)*H/n),(2*sw,25/n+.05+(1.2 if False else 0),(i+1)*H/n),bev=.1,skip='Yz')
    for s in(-1,1):   # stair cheeks, piers, parapet
        k.poly('stone',[V((s*(sw+1.6),-77,-1)),V((s*(sw+1.6),-49,-1)),V((s*(sw+1.6),-49,H+1.6)),V((s*(sw+1.6),-77,2.4))][::s],[(0,0),(1.7,0),(1.7,1),(0,.2)][::s],.9)
        k.poly('stone',[V((s*(sw-.6),-77,-1)),V((s*(sw-.6),-49,-1)),V((s*(sw-.6),-49,H+1.6)),V((s*(sw-.6),-77,2.4))][::-s],[(0,0),(1.7,0),(1.7,1),(0,.2)][::-s],.8)
        k.beam('trim',(s*(sw+.5),-77.4,2.7),(s*(sw+.5),-49,H+1.9),2.8,.8,.1); k.quad('stone',[(s*(sw+.5)-1.1,-77,-1),(s*(sw+.5)+1.1,-77,-1),(s*(sw+.5)+1.1,-77,2.4),(s*(sw+.5)-1.1,-77,2.4)],.9)
        for x,y,h in((s*(sw+.5),-78.4,5.4),(s*(sw+.5),-49,H+5),(s*49.5,-47.5,H+5),(s*35,-49,H+4.4)): k.box('plaster',(x,y,h/2-.5),(3.4,3.4,h+1),bev=.15); k.box('trim',(x,y,h+.3),(4.3,4.3,.7),bev=.12); k.ring('trim',[(0,h+.6),(1.1,h+.9),(1.5,h+1.9),(1.0,h+2.9),(0,h+3.2)],10,(x,y),1,[.6,.8,1,1,1])
        for a,b in(((s*(sw+2),-49),(s*33.4,-49)),((s*36.6,-49),(s*48,-49)),((s*50,-46),(s*50,58))): v=V((b[0]-a[0],b[1]-a[1],0)); c=(V((*a,0))+V((*b,0)))/2; L=v.length; sz=(L,1.6,3.0) if abs(v.x)>abs(v.y) else (1.6,L,3.0); k.box('plaster',(c.x,c.y,H+1.5),sz,skip='z'); k.box('trim',(c.x,c.y,H+3.2),(sz[0]+(.9 if sz[0]<sz[1] else 0),sz[1]+(.9 if sz[1]<sz[0] else 0),.6),bev=.1)
    return k
# ------------------------------------------------------------------ carved cliff
def monument(faces=True):
    """height-field relief: x -195..195, z 0..185, rock face around y=0, faces stick out to -Y. Four invented village leaders; the last one is still being carved"""
    k=Kit('monument' if faces else 'plaincliff'); nx,nz=392,188; X=np.linspace(-195,195,nx); Z=np.linspace(0,186,nz); x,z=np.meshgrid(X,Z,indexing='ij')
    fr=lambda s,ox,oz,oc,sx=1,sz=1:np.array([[NZ.fractal(V((a*s*sx+ox,b*s*sz+oz,ox*.37)),1,2,oc) for b in Z[::2]] for a in X[::2]]).repeat(2,0).repeat(2,1)[:nx,:nz]
    def blur(a,n):
        for ax in(0,1):
            p=np.pad(a,[(n,n) if i==ax else (0,0) for i in(0,1)],mode='edge'); c=np.cumsum(p,ax); c=np.insert(c,0,0,ax); L=a.shape[ax]; a=(np.take(c,range(2*n+1,L+2*n+1),ax)-np.take(c,range(0,L),ax))/(2*n+1)
        return a
    n1,n2,n3=blur(blur(fr(.012,3,7,3),2),2),blur(blur(fr(.05,11,2,3,1,.35),1),2),blur(blur(fr(.16,5,9,2,.6,1.6),1),1)
    strata=np.floor(z/13+n1*1.6)*1.0; frac=(z/13+n1*1.6)-strata
    rock=12*n1+9*np.abs(n2)+2.6*n3-z*.07+3.2*np.clip(frac*3,0,1)*(.6+.4*np.sign(n2)); rock=rock-4
    ss=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
    P=rock.copy(); M_=np.zeros_like(P)
    def head(cx,cz,s,jaw,hw,brow,lip,age,hair,part=1.0):
        nonlocal P,M_
        u,v=(x-cx)/s,(z-cz)/s; g=lambda u0,v0,su,sv,r=0:np.exp(-((((u-u0)*COS(r)+(v-v0)*SIN(r))/su)**2+((-(u-u0)*SIN(r)+(v-v0)*COS(r))/sv)**2)); au=np.abs(u); S=np.sign(u); two=lambda u0,v0,su,sv,r=0:g(u0,v0,su,sv,r)+g(-u0,v0,su,sv,-r)
        def line(a,b,w): ax,az=a; bx,bz=b; t=np.clip(((u-ax)*(bx-ax)+(v-az)*(bz-az))/((bx-ax)**2+(bz-az)**2),0,1); return np.exp(-(((u-ax-t*(bx-ax))**2+(v-az-t*(bz-az))**2)/w**2))
        w=np.interp(v,[-1.0,-.92,-.7,-.4,0,.35,.75,1.0],[jaw*.45,jaw*.8,jaw,hw*.93,hw,hw*1.0,hw*.92,hw*.55]); f=np.clip(1-(au/w)**2.7,0,1)**.5; gv=np.clip(1-np.clip(np.abs(v),0,1)**6,0,1)**.5; D=.74*f*gv
        inside=(D>.02)
        h=D.copy()
        h+=.10*ss(.0,.14,np.interp(v,[.12,.24,.36,.6],[0,.14,.08,.0]))*np.clip(1-(au/.6)**4,0,1)                         # brow shelf
        h+=brow*.10*two(.27,.25,.20,.055,-.22)                                                                            # eyebrows
        h-=.15*two(.27,.085,.17,.085)                                                                                    # sockets
        h+=.155*np.clip(1-((au-.27)/.15)**2-((v-.075)/.075)**2,0,1)**.5                                                    # eyeball
        lid=.075+.075*np.clip(1-((au-.27)/.165)**2,0,1)**.7; h+=.045*np.exp(-((v-lid-.012)/.02)**2)*(np.abs(au-.27)<.175); low=.075-.06*np.clip(1-((au-.27)/.165)**2,0,1)**.7; h+=.025*np.exp(-((v-low+.01)/.018)**2)*(np.abs(au-.27)<.17)
        h-=.05*np.clip(1-((au-.27)/.045)**2-((v-.075)/.045)**2,0,1)                                                       # pupil
        t=np.clip((.24-v)/.50,0,1); nw=.055+.075*t**1.6; nh=.05+.24*t**1.2; h+=np.where((v<.28)&(v>-.30),nh*np.clip(1-(au/nw)**2,0,1)**.8*ss(-.30,-.235,v),0); h+=.075*two(.105,-.215,.05,.05); h-=.05*two(.055,-.285,.03,.022)   # nose
        h+=.07*two(.43,-.08,.14,.11)-.06*two(.44,-.42,.12,.17)*(.5+age)                                                    # cheekbone, hollow
        h-=.055*(line((.17,-.24),(.31,-.56),.028)+line((-.17,-.24),(-.31,-.56),.028))*(.35+age)
        h+=lip*(.075*g(0,-.455,.17,.035)+.095*g(0,-.555,.14,.042)); h-=.10*np.exp(-((v+.505+.02*np.cos(u*14))/.017)**2)*np.clip(1-(au/.23)**4,0,1); h-=.05*g(0,-.66,.16,.04); h+=.11*g(0,-.82,.17,.10)   # mouth, chin
        h+=.16*two(hw+.02,.0,.055,.15)                                                                                    # ears
        h=hair(u,v,au,h,D,g,line,ss)
        q=h*s*.92; b=blur(rock,6); mix=part if isinstance(part,float) else part(u,v)
        rr=np.sqrt((u/1.05)**2+((v+.05)/1.3)**2); near=ss(1.25,.85,rr)
        base=b*.5+3; tgt=np.where(h>.03,base+q,rock*(1-near*.5)+near*(b*.5)-near*2.5); P=np.where(rr<1.9,P*(1-mix)+np.where(h>.03,np.maximum(tgt,base+q),np.where(rr<1.25,tgt,P))*mix,P); M_=np.maximum(M_,(h>.03)*mix)
    def strands(c,n,amp): return amp*(np.abs(np.sin(c*n))**.6-.6)
    def elder(u,v,au,h,D,g,line,ss):
        for q in(.44,.53,.62): h=h-.03*np.exp(-((v-q-.02*np.cos(u*9))/.016)**2)*(au<.42)
        side=(np.clip(1-((au-.72)/.17)**2,0,1)**.5)*ss(-.75,-.45,v)*ss(.75,.35,v)*.5; side=side*(1+strands(v+au*.6,26,.25)); h=np.maximum(h,side)
        bw=np.interp(v,[-1.62,-1.3,-.9,-.6,-.4],[.05,.24,.42,.36,.02]); be=np.where(v<-.40,.70*np.clip(1-(au/np.maximum(bw,.01))**2.4,0,1)**.5*ss(-1.66,-1.2,v),0); be=be*(1+strands(u*(1.6+.5*v)+.05*np.sin(v*9),24,.16)); mouth=np.exp(-((v+.53)/.075)**2)*(au<.2); h=np.where(mouth>.35,h,np.maximum(h,be))
        m=np.maximum(0,1-((v+.40+.9*np.maximum(0,au-.06)**1.25)/.075)**2)*(au<.52)*(au>.015); h=h+.13*m**.6*(1+strands(u+v,30,.2))
        top=.42*np.clip(1-(u/.20)**2-((v-1.13)/.20)**2,0,1)**.5; top=top+.10*np.exp(-((v-.985)/.035)**2)*(au<.17); return np.maximum(h,top)
    def weaver(u,v,au,h,D,g,line,ss):
        edge=np.interp(v,[-1.5,-.6,0,.35,.62,.80],[.50,.50,.56,.50,.27,.0]); ow=np.interp(v,[-1.55,-1.0,-.2,.5,.9,1.10,1.16],[.70,.86,.88,.84,.62,.20,.0]); cap=np.clip(1-np.clip(v/1.14,0,1)**5,0,1)**.5
        hm=(au>edge)&(au<ow); t=np.clip((au-edge)/np.maximum(ow-edge,.02),0,1); H=(.80*np.clip(1-(au/np.maximum(ow,.02))**3,0,1)**.5*cap+.07*np.clip(t*7,0,1))*ss(-1.55,-1.25,v); H=H*(1+strands(au*1.2-.25*np.maximum(v,0)**2+.02*np.sin(v*6),30,.11)); h=np.where(hm&(v<1.12),np.maximum(H,h*.6),h)
        h=h-.06*np.exp(-(u/.02)**2)*(v>.72); band=np.exp(-((v-.50-.05*np.cos(u*5))/.035)**2)*(au<.60); h=h+.07*band; h=h+.10*np.clip(1-(u/.07)**2-((v-.55)/.10)**2,0,1)**.5; return h
    def warden(u,v,au,h,D,g,line,ss):
        band=np.clip(1-((v-.50)/.115)**8,0,1)*(au<.76); h=np.where(band>.3,np.maximum(h,.80*np.clip(1-(au/.76)**2.6,0,1)**.5+.02+strands(v+u*.18,55,.012)),h)
        sp=.60+.50*(1-np.abs(((u*3.1+.25*np.sin(u*4))%1)*2-1))**.9*(1-.35*au); sp=np.where(au<.95,sp+.25*np.clip(1-au*1.1,0,1),0); H=.62*np.clip(1-(au/.96)**3,0,1)**.5*np.clip((sp+.12-v)*5,0,1); H=H*(1+.22*(np.abs(((u*3.1+.25*np.sin(u*4))%1)*2-1)<.75)-.12); h=np.where((v>.60)&(v<sp+.12),np.maximum(h*.75,H),h)
        si=np.where((au>.54)&(au<.90)&(v<.42)&(v>-.62+.5*np.abs(((v*3.3)%1)-.5)+(.9-au)*.6),.44*np.clip(1-((au-.68)/.24)**2,0,1)**.5*(1+strands(v*1.0+au*.8,17,.22)),0); h=np.maximum(h,si)
        h=h-.075*line((.14,.40),(.46,-.34),.026); tail=np.where((u<-.70)&(u>-1.12),.30*np.clip(1-((v-.30+.5*(u+.70)*-1.0*-1)/.10)**2,0,1)**.5,0); return np.maximum(h,tail)
    def newest(u,v,au,h,D,g,line,ss):
        sp=.98+.16*np.sin(u*11)*np.cos(u*4); ow=.86; H=.76*np.clip(1-(au/ow)**3,0,1)**.5*np.clip((sp-v)*5,0,1); fr_=.34+.20*np.abs(np.sin(u*6.2+.6)); h=np.where((v>fr_)&(v<sp),np.maximum(h,H*(1+strands(u*1.1-.4*(v-.3)*np.sign(u),15,.13))+.03),h); return h
    rawblock=blur(np.floor(n3*3+z/9)*0+3*np.sign(np.sin(x*.32+n1*4))*np.sign(np.sin(z*.36)),1)
    if faces: head(-141,92,37,.50,.66,1.2,.7,1.0,elder); head(-69,98,36,.40,.60,.55,1.25,.0,weaver); head(69,98,36,.56,.68,1.5,.85,.55,warden)
    if faces: head(141,94,36,.48,.64,.9,.9,.1,newest,lambda u,v:.12+.88*ss(-.42,.02,v+.10*np.sin(u*7)))
    u,v=(x-141)/36,(z-94)/36; low=0 if not faces else np.clip(1-(np.abs(u)/.62)**4,0,1)*ss(-1.05,-.85,v)*ss(.02,-.3,v); P=P+low*(20*np.clip(1-(u/.8)**2,0,1)**.5+1.2*rawblock)*.8     # uncut block under the finished half
    ex=np.minimum(np.minimum((x+195)/26,(195-x)/26),np.minimum(z/14,1)); P-=46*(1-np.clip(ex,0,1))**1.6; P-=1.5*np.clip((z-168)/18,0,1)**2*10
    top=158+14*np.array([NZ.fractal(V((a*.022,3.3,1)),1,2,3) for a in X])+14*np.exp(-((np.abs(X)-70)/40)**2)+12*np.exp(-((np.abs(X)-141)/30)**2); Zz=z*(1-0*z)
    zz=z.copy(); cap=np.minimum(z,top[:,None]); over=z-cap; zz=cap+np.minimum(over,6)*.35; P=P-over*2.2
    e_=blur(np.abs(P-blur(P,1)),1); w_=np.clip((e_-1.6)/2.5,0,.85); P=P*(1-w_)+blur(blur(P,1),1)*w_
    cav=np.clip((P-blur(P,2))*.16,-.40,.18)+np.clip((P-blur(P,9))*.026,-.24,.12); gz=np.gradient(P,axis=1); shade=np.clip(.90+cav-np.clip(gz,0,2)*.10*0+np.clip(-gz,-1,1)*.05,.42,1.12)
    # mesh -> decimate -> one material, cut into strips between the faces
    me=bpy.data.meshes.new('mon'); vs=np.stack([x,-P,zz],-1).reshape(-1,3); idx=np.arange(nx*nz).reshape(nx,nz); f=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4); me.from_pydata(vs.tolist(),[],f.tolist()); at=me.attributes.new('sh','FLOAT','POINT'); at.data.foreach_set('value',shade.reshape(-1).astype(np.float32)); at=me.attributes.new('mk','FLOAT','POINT'); at.data.foreach_set('value',M_.reshape(-1).astype(np.float32))
    o=bpy.data.objects.new('mon',me); bpy.context.scene.collection.objects.link(o); dm=o.modifiers.new('d','DECIMATE'); dm.ratio=52000/(2*(nx-1)*(nz-1)); ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); sh=ev.attributes['sh'].data; mk=ev.attributes['mk'].data; T=TILE['cliff']; vn=ev.vertices
    cuts=[-105,-34,34,105]; nm=['a','b','c','d','e']
    for p in ev.polygons:
        c=p.center; n=p.normal; s=nm[sum(c.x>q for q in cuts)]; pts=[vn[i].co.copy() for i in p.vertices]; cv=np.mean([mk[i].value for i in p.vertices])>.5 and s!='c'; TT=30 if cv else T; uv=[((q.x if abs(n.x)<.8 else q.y)/TT,(q.z if abs(n.z)<.8 else q.y)/TT) for q in pts]; k.poly(('carve_' if cv else 'cliff_')+s,pts,uv,[float(sh[i].value)*(.96 if cv else 1) for i in p.vertices])
    bpy.data.objects.remove(o)
    if not faces: return k
    # scaffolding on the unfinished face
    for zf in(34,50,66):
        k.box('timber',(141,-45,zf),(56,7,.7),grain=(1,0,0),bev=.05); k.beam('timber',(112,-48.4,zf+3.4),(170,-48.4,zf+3.4),.5,.5,0)
    for xx in(113,127,141,155,169):
        for yy in(-48.2,-41.8): k.beam('timber',(xx,yy,14),(xx,yy,71),1.0,1.0,.06)
        [k.beam('timber',(xx,-41.8,zf-1),(xx,-10,zf-3),.7,.7,0,.8) for zf in(34,66)]
    for xa,zf in((118,34),(160,50)): [k.beam('timber',(xa+s,-47,zf),(xa+s,-44,zf+16.5),.4,.4,0) for s in(-1.1,1.1)]; [k.beam('timber',(xa-1.1,-47+3*j/8,zf+16.5*j/8),(xa+1.1,-47+3*j/8,zf+16.5*j/8),.3,.3,0) for j in range(1,8)]
    for a,b in(((113,-48.4,14),(127,-48.4,50)),((169,-48.4,14),(155,-48.4,50))): k.beam('timber',a,b,.5,.5,0,.85)
    return k
# ------------------------------------------------------------------ houses
def rotunda():
    """round shop-house: three stacked drums with thick flat coloured rims, pipes, roof tank"""
    k=Kit('rotunda'); k.ring('stone',[(14.8,-1.5),(14.8,1.1),(14.3,1.6),(13.8,1.65)],32,(0,0),None,[.7,1,1,1])
    def rim(R,z,h=1.7,o=1.6): k.ring('trim',[(R,z-.2),(R+o,z+.15),(R+o+.15,z+.35),(R+o+.15,z+h-.2),(R+o,z+h),(R-1.2,z+h+.1),(R-1.3,z+h-.5)],36,(0,0),max(1,round(2*math.pi*R/8)),[.55,.85,1,1,1,1,.7])
    def roof(R,z): k.ring('dirt',[(R,z),(0,z+.15)],32,(0,0),None,[.85,.9])
    roundwall(k,14,1.6,15,seg=36); hoop(k,14,12.4,.7,.35,seg=36); rim(14,14.6); roof(14.2,16)
    roundwall(k,11.6,15.8,28.6,seg=36); hoop(k,11.6,17,.7,.35,seg=36); rim(11.6,28.2,1.6,1.8); roof(11.8,29.5)
    roundwall(k,7.6,29.3,38.5,seg=28); rim(7.6,38,1.4,1.3); roof(7.8,39)
    k.door(V((0,-14.4,0)),V((1,0,0)),V((0,-1,0)),0,1.4,5.2,8,'plank'); k.box('timber',(0,-13.6,5.4),(6.8,1.8,8.4),grain=(0,0,1),col=.6); pent(k,-5.4,5.4,-14.1,12.2,4.4,1.5)
    for a in(-140,-40,0,45,90,135,180): arched(k,14,5,a,3.4,3.6,'paper' if a in(-40,-140,90) else 'pane')
    for i in range(9): arched(k,11.6,19.6,-90+40*i,3,3.6,'paper' if i%2==0 else 'pane')
    for i in range(5): arched(k,7.6,31.6,-90+72*i,2.6,2.8,'paper' if i%2 else 'pane')
    for i in range(24):   # rail round the middle terrace
        a0,a1=2*math.pi*i/24,2*math.pi*(i+1)/24; k.beam('iron',cyl_at(12.4,a0,32.6),cyl_at(12.4,a1,32.6),.28,.28,0); k.beam('iron',cyl_at(12.4,a0,29.6),cyl_at(12.4,a0,32.7),.24,.24,0)
    for a0,a1,z0,zm,z1 in((-60,-78,1,9.6,14.4),(-112,-100,16,24,28)): R=14.9 if z0<5 else 12.5; A,B=math.radians(a0),math.radians(a1); k.tube('iron',[cyl_at(R,A,z0),cyl_at(R,A,zm-1)]+[cyl_at(R,A+(B-A)*i/4,zm) for i in range(5)]+[cyl_at(R,B,zm+1),cyl_at(R,B,z1)],.42,8)
    tank(k,1.5,1,39.1,3,6.4); k.box('foil',(-9.6,-6.6,33.2-1.7),(3.2,2,2.8),(0,0,34),.12); k.ring('iron',[(0,0),(0,0)],3) if False else None; return k
def tall():
    """narrow three-storey street house, 26 wide: shop front, awning, balcony, flat roof with tank and railing"""
    k=Kit('tall'); x0,x1,y0,y1=-13,13,-10,10; footing(k,x0,x1,y0,y1); W=[(3,7),(11,15),(19,23)]
    f={'F':[(2.6,14.6,4,9.4),(17.6,22.8,1,9)],'R':[(8,12,4,8)],'L':[(8,12,4,8)],'B':[(5,9,4,8),(17,21,4,8)]}; s=shell(k,x0,x1,y0,y1,1,11,f); k.door(*s['F'][:3],20.2,1,5.2,8); k.window(*s['F'][:3],8.6,4,12,5.4,'paper',bars=5,cross=1)
    for S in'RLB': [k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2]) for o in f[S]]
    pent(k,x0-.4,x1+.4,y0-.1,12.4,4.4,1.7); z=12; k.box('trim',(0,-.2,z+.4),(27,21.4,1),bev=.1)
    for fl in range(2):
        z0=12.8+fl*11; f={'F':[(a,b,z0+2.6,z0+7) for a,b in W],'R':[(4,8,z0+2.6,z0+7),(12,16,z0+2.6,z0+7)],'L':[(4,8,z0+2.6,z0+7),(12,16,z0+2.6,z0+7)],'B':[(5,9,z0+2.6,z0+7),(17,21,z0+2.6,z0+7)]}
        if fl==0: f['F'][1]=(10.2,15.8,z0+.1,z0+7.4)
        s=shell(k,x0,x1,y0,y1,z0,10.2,f,studs=False)
        for S,L in f.items():
            for i,o in enumerate(L):
                if S=='F' and i==1 and fl==0: k.door(*s[S][:3],13,z0,5.2,7.2,step=False)
                else: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],4,4.4,'paper' if (i+fl)%2 else 'pane',shut=S=='F')
        k.box('trim',(0,0,z0+10.6),(27.6,21.6,.9),bev=.1)
        for x in(x0,x1): k.beam('plaster',(x,y0,z0),(x,y0,z0+10.2),1.6,1.6,.1,.95)
    yb=y0; z=12.9; k.box('timber',(0,yb-1.9,z-.1),(16,3.8,.4),grain=(0,1,0)); k.box('trim',(0,yb-3.8,z-.1),(16.4,.4,.8),bev=.07); [k.beam('timber',(x,yb+.1,z-3),(x,yb-3.4,z-.5),.45,.5) for x in(-7,0,7)]; k.rail((-7.9,yb-3.6),(7.9,yb-3.6),z+.1,2.9); k.rail((-7.9,yb-3.6),(-7.9,yb),z+.1,2.9); k.rail((7.9,yb-3.6),(7.9,yb),z+.1,2.9)
    zr=34.8; k.quad('dirt',[(-13.4,-10.4,zr),(13.4,-10.4,zr),(13.4,10.4,zr),(-13.4,10.4,zr)],.85,grain=(0,1,0))
    for a,b in(((-13.2,-10.2),(13.2,-10.2)),((13.2,-10.2),(13.2,10.2)),((13.2,10.2),(-13.2,10.2)),((-13.2,10.2),(-13.2,-10.2))): k.rail(a,b,zr,3,3.2,'iron')
    tank(k,7,4,zr,3,6.6); k.box('plaster',(-6.5,3.5,zr+3.6),(8,8,7.2),col=.95); k.box('trim',(-6.5,3.5,zr+7.5),(9.4,9.4,.9),bev=.1); k.door(V((-10.5,-.55,0)),V((1,0,0)),V((0,-1,0)),4,zr,4,6.4,'plank',False)
    pipe(k,[(x1+.6,-6,.2),(x1+.6,-6,33)]); pipe(k,[(x1+.6,-4.6,8),(x1+.6,-4.6,22),(x1+.6,-2,23),(x1+.6,-2,33)],.24); k.box('foil',(x1+1.1,3,20),(1.8,3.2,2.6),bev=.12)
    # hanging shop sign: frame + two-sided cloth, no writing
    k.beam('iron',(-11.4,y0-.2,22.6),(-11.4,y0-3.6,22.6),.25,.25,0); k.beam('iron',(-11.4,y0-.2,14.8),(-11.4,y0-3.6,14.8),.2,.2,0); k.box('timber',(-11.4,y0-2.1,18.7),(.5,2.8,7.4),bev=.06); [k.box('cloth',(-11.4+q*.27,y0-2.1,18.7),(.06,2.2,6.8)) for q in(-1,1)]; return k
# ------------------------------------------------------------------ dressing
def both(k,m,q,c=1,c2=.8): k.poly(m,q,[(0,0)]*len(q),c); k.poly(m,q[::-1],[(0,0)]*len(q),c2)
def flags():
    """wire 44 long along Y with square cloth flags; hangs from z=0"""
    k=Kit('flags'); Z=lambda y:-2.6*(1-(y/22)**2); k.tube('rope',[(0,-22+44*i/10,Z(-22+44*i/10)) for i in range(11)],.08,4,.7,False,1)
    for i in range(11):
        y=-18.5+3.7*i; z=Z(y); w,h=1.05,2.5; t=.25*SIN(i*2.3); m=('cloth','cloth2','trimcloth')[i%3]; both(k,m,[V((0,y-w,z-.1)),V((0,y+w,z-.1)),V((t,y+w,z-h)),V((t,y-w,z-h))][::-1],[1,1,.9,.9][::-1])
    return k
def lanterns():
    """string of nine round red lanterns, 44 long along Y"""
    k=Kit('lanterns'); Z=lambda y:-3*(1-(y/22)**2); k.tube('rope',[(0,-22+44*i/10,Z(-22+44*i/10)) for i in range(11)],.08,4,.7,False,1)
    for i in range(9):
        y=-17.6+4.4*i; z=Z(y)-.5; k.ring('lamp',[(.35,z-2.1),(.95,z-1.75),(1.15,z-1.05),(.95,z-.35),(.35,z)],10,(0,y),1,[.75,.95,1,.95,.75]); k.ring('iron',[(0,z-.02),(.42,z),(.42,z+.16),(0,z+.2)],8,(0,y),1); k.ring('iron',[(0,z-2.3),(.42,z-2.28),(.42,z-2.08),(0,z-2.06)],8,(0,y),1); k.beam('iron',(0,y,z-2.3),(0,y,z-3.2),.1,.1,0)
    return k
def banner():
    k=Kit('banner'); k.tube('timber',[(0,0,-1),(0,0,17)],[.42,.3],8); k.beam('timber',(-.3,0,16),(3.8,0,16),.3,.3,.04); k.ring('bronze',[(0,17),(.4,17.2),(.45,17.7),(0,18.3)],8,(0,0),1); k.box('stone',(0,0,.1),(2,2,1.2),bev=.2); n=6
    P=lambda i,j:V((.45+3.1*i/2,.28*SIN(j*1.1+i*.8)*(j/n),15.7-11*j/n)); [both(k,'cloth',[P(i,j+1),P(i+1,j+1),P(i+1,j),P(i,j)],.95) for i in range(2) for j in range(n)]; [both(k,'cloth2',[P(0,j)+V((0,-.04,-.7)),P(2,j)+V((0,-.04,-.7)),P(2,j)+V((0,-.04,0)),P(0,j)+V((0,-.04,0))]) for j in(0,)]; return k
def gatedoor():
    """pair of big plank doors, open, for the south gate (origin = gate centre)"""
    k=Kit('gatedoor')
    for s in(-1,1):
        for i in range(5): k.box('trim',(s*13.3,-5.0-1.3-i*2.45,8.6),(1.15,2.38,16.4),bev=.09,col=U(.88,1))
        for z in(2.4,8.6,14.8): k.box('iron',(s*13.3,-11.2,z),(1.6,12.4,.95),bev=.08); [k.box('iron',(s*13.3,-6.2-2.45*i,z),(1.95,.6,.6),bev=.1) for i in range(5)]
        k.ring('iron',[(0,0),(0,0)],3) if False else None
    return k
def shrub():
    """flowering bush: leaf pads with small blossom heads"""
    k=Kit('shrub'); [pad(k,(x,y,z),s,s*.9,s*.72,9,4.2) for x,y,z,s in((0,0,1.4,2.8),(2.6,.8,1.0,2.1),(-2.3,1.0,1.0,2.0))]
    for i in range(20): a=i*2.4; r=2.9*math.sqrt((i+.5)/20); x,y=r*1.35*COS(a),r*SIN(a)*.9+.3; z=2.9-.34*(x*x*.45+y*y); c=V((x,y,max(.9,z)+.15)); t=.55; [k.poly('bloom',[c+V((0,0,.18)),c+V((t*COS(b),t*SIN(b),-.04)),c+V((t*COS(b+1.05),t*SIN(b+1.05),-.04))],[(0,0)]*3,[1,.85,.85]) for b in[j*1.047 for j in range(6)]]
    return k
def plaincliff(): return monument(False)
NEW=dict(plaincliff=plaincliff,tower=tower,podium=podium,monument=monument,rotunda=rotunda,tall=tall,flags=flags,lanterns=lanterns,banner=banner,gatedoor=gatedoor,shrub=shrub); ALL.update(NEW)
def mats3():
    M=mats2(); TILE.update(lamp=8,bloom=8); M['carve']=M['plaster'].copy(); M['carve'].name='M_carve'
    for m,c,e in(('lamp',(.75,.06,.03),.6),('bloom',(.85,.35,.45),0)):
        q=bpy.data.materials.new('M_'+m); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.8; M[m]=q
    for s in'abcde': M['cliff_'+s]=M['cliff']; M['carve_'+s]=M['carve']; TILE['cliff_'+s]=TILE['cliff']; TILE['carve_'+s]=30
    return M
def tint(M,cols):
    for m,c in cols.items():
        nt=M[m].node_tree; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0].from_socket; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; y=nt.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1
        nt.links.new(l,x.inputs[6]); x.inputs[7].default_value=(*c,1); nt.links.new(x.outputs[2],y.inputs[6]); nt.links.new(vc.outputs[0],y.inputs[7]); nt.links.new(y.outputs[2],bs.inputs['Base Color'])
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3(); names=(a[1] if a[0]=='preview' else a[2]).split(','); R=make(names,M)
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    if a[0]=='preview':
        red='tower' in names; tint(M,dict(trim=(.85,.74,.58) if red else (.20,.36,.34),timber=(.5,.32,.22),tile=(.62,.26,.18),plaster=(.62,.13,.09) if red else (.95,.86,.7),cliff=(.8,.72,.6),carve=(.62,.53,.42),stone=(.8,.78,.74)))
        if len(names)>1 and not {'tower','podium'}&set(names): [[setattr(o,'location',(i*float(a[6] if len(a)>6 else 40),0,0)) for o in R[n]] for i,n in enumerate(names)]
        if {'tower','podium'}<=set(names): [setattr(o,'location',(0,0,14)) for o in R['tower']]
        f=lambda s:[float(q) for q in s.split(',')]; preview(f'{W}/{a[2]}',f(a[3]),f(a[4]),float(a[5]) if len(a)>5 else 32)
    else:
        obs=[o for n in names for o in R[n]]; P=json.load(open(W+'/pos.json')) if os.path.exists(W+'/pos.json') else {}
        for o in obs:
            v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in (c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(W+'/pos.json','w')); export(obs,W+'/'+a[1],False)
