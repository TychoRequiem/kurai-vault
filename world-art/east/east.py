"""East valley kit (2026-12-22): thatch farms, granary, the Great Wheel, rice terraces, harbour pieces. Reuses the Leaf mesh library and textures.
Usage as in ../leaf/heroes.py:  preview <names> <out.jpg> <cam> <look> [lens] [gap]   |   export <out.glb> <names>"""
import sys, os, json
E_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(E_),'leaf'))
from heroes import *
TILE.update(thatch=7,mudwall=26,water=20,rice=1,wheat=1,net=8,sail=8)
def thatch_plane(k,a,b,c,d,n,layers=4,thick=1.5):
    """stepped straw layers. a,b = eave ends, c,d = ridge ends (c above b, d above a), n = outward normal"""
    a,b,c,d,n=map(V,(a,b,c,d,n)); n.normalize()
    for i in range(layers):
        t0,t1=i/layers,(i+1)/layers+.03*(i<layers-1); p=[a.lerp(d,t0),b.lerp(c,t0),b.lerp(c,t1),a.lerp(d,t1)]; up=(p[3]-p[0]).normalized(); lo=n*(thick*1.0); hi=n*(thick*.45)
        k.quad('thatch',[p[0]+lo,p[1]+lo,p[2]+hi,p[3]+hi],[.86,.86,1.06,1.06],grain=up,off=(i*.31,i*.17)); k.quad('thatch',[p[0]-n*.1,p[1]-n*.1,p[1]+lo,p[0]+lo],[.5,.5,.8,.8],grain=n)
        k.quad('thatch',[p[3],p[0],p[0]+lo,p[3]+hi],[.6,.55,.85,.85],grain=up); k.quad('thatch',[p[1],p[2],p[2]+hi,p[1]+lo],[.55,.6,.85,.85],grain=up)
    k.quad('timber',[a,d,c,b],.45,grain=(d-a))
def thatch_gable(k,x0,x1,y0,y1,z,rise,eave=3.2,side=2.4,layers=4,wall='mudwall'):
    ym=(y0+y1)/2; s=rise/((y1-y0)/2); dz=eave*s; X0,X1=x0-side,x1+side; zt=z+rise
    for sg,ye in((-1,y0-eave),(1,y1+eave)):
        n=V((0,sg*s,1)); q=[(X0,ye,z-dz),(X1,ye,z-dz),(X1,ym,zt),(X0,ym,zt)]; q=q if sg<0 else [q[1],q[0],q[3],q[2]]; thatch_plane(k,*q,n,layers)
    k.tube('thatch',[(X0-.6,ym,zt+1.0),(X1+.6,ym,zt+1.0)],1.35,8,.95,True,2)
    N=max(3,int((X1-X0)//6))
    for i in range(N+1):   # crossed ridge poles
        x=X0+1+(X1-X0-2)*i/N; [k.beam('timber',(x,ym-sg*2.8,zt-.2),(x+.15*sg,ym+sg*1.5,zt+3.6),.45,.45,.05) for sg in(-1,1)]
    k.tube('timber',[(X0,ym,zt+2.5),(X1,ym,zt+2.5)],.3,6,.9)
    for x,o in((x0,-1),(x1,1)):
        T=TILE[wall]; q=[(x,y0,z),(x,y1,z),(x,ym,zt)]; q=q if o>0 else [q[1],q[0],q[2]]; k.poly(wall,q,[(p[1]/T,p[2]/T) for p in q],[1,1,.7])
        k.beam('timber',(x+o*.12,y0,z+.1),(x+o*.12,y1,z+.1),.6,.7); k.beam('timber',(x+o*.12,ym,z),(x+o*.12,ym,zt-.5),.6,.5); k.beam('timber',(x+o*.12,(y0+ym)/2,z),(x+o*.12,(y0+ym)/2,z+rise*.5),.45,.4); k.beam('timber',(x+o*.12,(y1+ym)/2,z),(x+o*.12,(y1+ym)/2,z+rise*.5),.45,.4)
def mshell(k,*a,**kw): return shell(k,*a,mat='mudwall',**kw)
def farm():
    """long farmhouse, 38 x 22, steep thatch, porch along the front"""
    k=Kit('farm'); x0,x1,y0,y1=-19,19,-11,11; h=9.4; footing(k,x0,x1,y0,y1,.9)
    f={'F':[(15.5,22.5,.9,8.6),(4,10,3.4,7.4),(28,34,3.4,7.4)],'R':[(8,13,3.6,7.4)],'L':[(8,13,3.6,7.4)],'B':[(6,11,3.6,7.4),(26,31,3.6,7.4)]}; s=mshell(k,x0,x1,y0,y1,.9,h,f); k.door(*s['F'][:3],19,.9,7,7.7)
    for S,L in f.items():
        for i,o in enumerate(L):
            if o[2]>1.5: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if S=='F' and i==1 else 'pane',shut=False,bars=3)
    k.box('timber',(0,y0-2.7,.8),(38,5,.4),grain=(0,1,0)); [(k.beam('timber',(x,y0-4.7,.2),(x,y0-4.7,6.6),.7,.7,.09),k.box('stone',(x,y0-4.7,.2),(1.3,1.3,.9),bev=.12)) for x in(-18,-9,9,18)]; k.box('stone',(0,y0-6,.2),(7,1.8,.6),bev=.12); k.beam('timber',(-19.4,y0-4.7,6.8),(19.4,y0-4.7,6.8),.6,.7,.07)
    thatch_gable(k,x0,x1,y0,y1,.9+h,17,1.8,2.8,5); thatch_plane(k,(-20.6,y0-6.6,7.3),(20.6,y0-6.6,7.3),(20.6,y0-.6,9.6),(-20.6,y0-.6,9.6),(0,-.38,1),2,1.1)
    for i in range(9): x=-16+4*i; k.tube('wheat',[(x,y0-5.2,6.7),(x,y0-5.2,5.5),(x,y0-5.2,4.5)],[.18,.6,.35],6,1)   # sheaves drying under the eave
    return k
def hut():
    k=Kit('hut'); x0,x1,y0,y1=-10,10,-8,8; h=9.6; footing(k,x0,x1,y0,y1,.8); f={'F':[(7.4,12.6,.8,8),(2,5.4,3.4,6.8)],'R':[(6,10,3.4,6.8)],'L':[(6,10,3.4,6.8)],'B':[(8,12,3.4,6.8)]}; s=mshell(k,x0,x1,y0,y1,.8,h,f); k.door(*s['F'][:3],10,.8,5.2,7.2,'plank')
    for S,L in f.items():
        for o in L:
            if o[2]>1.5: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if S=='L' else 'pane')
    thatch_gable(k,x0,x1,y0,y1,.8+h,12,1.7,2.2,4); return k
def granary():
    """rice store on stilts with a notched ladder"""
    k=Kit('granary'); z=6.4
    for x in(-6,0,6):
        for y in(-5,5): k.tube('timber',[(x,y,-1),(x,y,z)],[.85,.7],8,.9); k.disc('timber',(x,y,z-.9),(0,0,1),1.7,.35,10,.8)
    k.box('timber',(0,0,z+.2),(17,14,.6),grain=(0,1,0),bev=.06)
    for i in range(6): zz=z+1.2+i*1.35; [k.beam('timber',(-7.4,s*5.6,zz),(7.4,s*5.6,zz),.9,1.25,.12,U(.85,1)) for s in(-1,1)]; [k.beam('timber',(s*6.6,-6.6,zz+.2),(s*6.6,6.6,zz+.2),.9,1.25,.12,U(.85,1)) for s in(-1,1)]
    k.box('trim',(0,-6.15,z+4.2),(4.2,.35,6.4),grain=(0,0,1),bev=.05); [k.box('timber',(0,-6.35,z+q),(4.6,.3,.5),bev=.04) for q in(2.2,6)]
    thatch_gable(k,-7,7,-6,6,z+9,9.5,2.8,2.4,4,'timber'); k.beam('timber',(0,-11,-.4),(0,-7,z+.5),1.4,.6,.1); [k.box('timber',(0,-11+4*q/7,-.2+(z+.5)*q/7),(1.9,.7,.3)) for q in range(1,8)]; return k
def wheel():
    """the Great Wheel, radius 33, axle along X, origin at the hub: turns on its own"""
    k=Kit('wheel'); R=33; n=20
    for x in(-4.6,4.6):
        for r,w in((R-1.5,1.1),(R-9,.9)): k.tube('timber',[(x,r*COS(a),r*SIN(a)) for a in[2*math.pi*i/40 for i in range(41)]],w,6,.95,False,12)
        for i in range(10): a=math.pi*2*i/10; k.beam('timber',(x*.8,2*COS(a),2*SIN(a)),(x,(R-1)*COS(a),(R-1)*SIN(a)),1.3,1.1,.1); b=a+math.pi/10; k.beam('timber',(x,(R-9)*COS(a),(R-9)*SIN(a)),(x,(R-1.5)*COS(b),(R-1.5)*SIN(b)),.7,.7,.06)
    for i in range(n):
        a=2*math.pi*i/n; d=V((0,COS(a),SIN(a))); t=V((0,-SIN(a),COS(a))); M_=Matrix((V((1,0,0)),d,t)).transposed(); k.box('trim',d*(R+1.0),(10.6,7,.55),M_,.06,U(.85,1)); k.box('timber',d*(R-1.5)+t*2.0,(9.4,.5,4),M_,.05); k.box('timber',d*(R+.6)+t*3.6,(9.4,4.4,.45),M_,.05); k.beam('timber',d*(R-9)+V((-4.8,0,0)),d*(R-9)+V((4.8,0,0)),.6,.6,.05)
    k.tube('timber',[(-9.5,0,0),(9.5,0,0)],2.2,12,.9,True,2); [k.tube('iron',[(x,0,0),(x+1,0,0)],2.5,14) for x in(-7,-3,2,6)]; return k
def millhouse():
    """tall mill beside the wheel: stone base, two mud storeys, great thatch, flume out of the back. Wheel hub at x=-24, y=0, z=28"""
    k=Kit('millhouse'); x0,x1,y0,y1=-14,14,-13,13
    for i in range(3): o=1.4-.6*i; k.box('stone',(0,0,-2+4.4*i),(28+2*o,26+2*o,4.6),bev=.3,col=(.8,.95,1)[i])
    f={'F':[(11,17,9.1,17.4),(3,7.5,11.6,16)],'R':[(4,9,11.6,16),(17,22,11.6,16)],'B':[(5,10,11.6,16),(18,23,11.6,16)],'L':[(4,8,11.6,16)]}; z=9.1; s=mshell(k,x0,x1,y0,y1,z,12,f); k.door(*s['F'][:3],14,z,6,8.2,'plank',False)
    for S,L in f.items():
        for i,o in enumerate(L):
            if o[2]>z+1: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if i%2==0 else 'pane',bars=3)
    z=21.8; k.box('timber',(0,0,z-.3),(31,29,.9),bev=.1,grain=(1,0,0)); f={S:[(a,b,z+3.2,z+8) for a,b,c,e in L if b-a<5.5]+([(11,17,z+3.2,z+8.6)] if S=='F' else []) for S,L in f.items()}; s=mshell(k,x0-.8,x1+.8,y0-.8,y1+.8,z,12,f)
    for S,L in f.items():
        for i,o in enumerate(L): k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if i%2 else 'pane',bars=3)
    thatch_gable(k,x0-.8,x1+.8,y0-.8,y1+.8,z+12,24,2.4,3.4,6)
    [k.box('stone',(0,y0-2-1.55*i,7.4-1.25*i),(9,1.7,3+.2*i),bev=.12,col=U(.88,1)) for i in range(8)]; [k.box('stone',(s_*5.3,y0-7,2.6),(1.4,13,8),bev=.2) for s_ in(-1,1)]
    # wheel trestle and outer bearing
    for y in(-9,9): k.beam('timber',(-33.5,y*1.7,-8),(-33.5,y*.2,29),2,2,.2); k.beam('timber',(-16,y,8),(-16,y*.3,28),1.6,1.6,.15)
    for zz,w in((4,13.6),(16,8.6)): k.beam('timber',(-33.5,-w,zz),(-33.5,w,zz),1.4,1.4,.12)
    k.box('timber',(-33.5,0,30),(3.6,7,3),bev=.2); k.box('timber',(-16.4,0,29.6),(4,8,3),bev=.2); [k.box('stone',(-33.5,s_*15,-6),(6,6,9),bev=.4) for s_ in(-1,1)]
    # flume carried away north on trestles
    for i in range(7):
        ya,yb=8+18*i,26+18*i; zf=57-1.1*i; k.box('timber',(-24,(ya+yb)/2,zf),(8,18.2,.6),(-3.5,0,0),.05,.8,grain=(0,1,0)); [k.box('trim',(-24+s_*3.8,(ya+yb)/2,zf+1.7),(.6,18.2,3.4),(-3.5,0,0),.06,grain=(0,1,0)) for s_ in(-1,1)]; k.quad('water',[(-27.4,ya,zf+2.8),(-20.6,ya,zf+2.8),(-20.6,yb,zf+1.7),(-27.4,yb,zf+1.7)],1)
        for s_ in(-1,1): k.beam('timber',(-24+s_*10,yb-1,-6+min(6,i)*7),(-24+s_*3.4,yb-1,zf-.4),1.3,1.3,.12)
        k.beam('timber',(-31,yb-1,zf-18),(-17,yb-1,zf-18),.9,.9,.08); k.beam('timber',(-29,yb-1,zf-1),(-19,yb-1,zf-1),1.1,1.1,.1)
    return k
# ---- terraces: same curve in Python and in the Studio script
NL,LH,LD,HW=7,7,34,190
def curve(i,x): return i*LD+9*SIN(x*.017+i*.6)+5*SIN(x*.041+i*1.3)
def terraces():
    """7 curved rice steps, x -190..190, front at y 0, rising to +y"""
    k=Kit('terraces'); n=38; X=[-HW+2*HW*j/n for j in range(n+1)]
    for i in range(1,NL+1):
        z=i*LH; F=[V((x,curve(i-1,x),0)) for x in X]; B=[V((x,curve(i,x) if i<NL else curve(i,x)+30,0)) for x in X]; up=lambda p,h,dy=0:V((p.x,p.y+dy,h))
        for j in range(n):
            a,b,c,d=F[j],F[j+1],B[j+1],B[j]
            k.quad('stone',[up(a,z-LH-3,-.9),up(b,z-LH-3,-.9),up(b,z+.2),up(a,z+.2)],[.62,.62,.98,.98]); k.quad('dirt',[up(a,z+.2),up(b,z+.2),up(b,z+1.1,.5),up(a,z+1.1,.5)],.95); k.quad('dirt',[up(a,z+1.1,.5),up(b,z+1.1,.5),up(b,z+1.1,2.6),up(a,z+1.1,2.6)],1.1,grain=(0,1,0)); k.quad('dirt',[up(a,z+1.1,2.6),up(b,z+1.1,2.6),up(b,z-.2,3.4),up(a,z-.2,3.4)],.8)
            k.quad('water',[up(a,z+.35,3),up(b,z+.35,3),up(c,z+.35,0),up(d,z+.35,0)],1,grain=(0,1,0))
        for j in range(0,n+1,6 if i%2 else 7):   # cross banks
            a,d=F[j],B[j]; k.box('dirt',((a.x+d.x)/2,(a.y+d.y)/2,z+.45),(1.9,(d.y-a.y),1.3),bev=.3,grain=(0,1,0))
        for s_,e in((0,-1),(n,1)): a,d=F[s_],B[s_]; q=[up(a,-6),up(d,-6),up(d,z+1.1),up(a,z+1.1)]; k.quad('stone',q if e>0 else q[::-1],.85)
        sx=-14+9*SIN(i*1.7); y=curve(i-1,sx); m=7
        for q in range(m): h=z+1-(q+1)*LH/m+.0; k.box('stone',(sx,y-.6-q*1.25,h-1.2),(8,1.45,2.6),bev=.12,col=U(.88,1.02))
    return k
def ricepatch():
    """12 x 12 of young rice, modelled blades"""
    k=Kit('ricepatch')
    for i in range(6):
        for j in range(6):
            x,y=-5+2*i+U(-.35,.35),-5+2*j+U(-.35,.35); a=U(0,3.14)
            for q in range(3): b=a+q*1.05; d=V((COS(b),SIN(b),0)); h=U(1.5,2.3); c=V((x,y,0)); p=[c-d*.22,c+d*.22,c+d*.75+V((0,0,h))]; k.poly('rice',p,[(0,0)]*3,[.6,.6,1.1]); k.poly('rice',p[::-1],[(0,0)]*3,[1.1,.6,.6])
    return k
def wheatpatch():
    """12 x 12 of ripe wheat: thin single-plane stalks with drooping heads (shown double sided in Roblox)"""
    k=Kit('wheatpatch'); n=10
    for i in range(n):
        for j in range(n):
            x,y=-5.5+1.22*i+U(-.5,.5),-5.5+1.22*j+U(-.5,.5); b=U(0,6.28); d=V((COS(b),SIN(b),0)); e=V((-d.y,d.x,0)); h=U(3.0,4.2); c=V((x,y,-.2)); l=e*U(.1,.5)
            a,m,q,s=c,c+l*.4+UPZ*(h*.66),c+l+UPZ*(h*.84),c+l*2.2+UPZ*h
            k.poly('wheat',[a-d*.10,a+d*.10,m+d*.09,m-d*.09],[(0,0)]*4,[.45,.45,.8,.8]); k.poly('wheat',[m-d*.09,m+d*.09,q+d*.27,q-d*.27],[(0,0)]*4,[.85,.85,1.1,1.1]); k.poly('wheat',[q-d*.27,q+d*.27,s],[(0,0)]*3,[1.1,1.1,1.15])
    return k
def sheaf():
    k=Kit('sheaf'); [ (k.ring('wheat',[(1.5*s,0),(1.1*s,1.8*s),(.6*s,2.7*s),(1.0*s,3.8*s),(1.5*s,4.6*s),(0,4.9*s)],9,(x,y),1,[.55,.8,.7,.95,1.1,1.1]),k.ring('rope',[(.62*s,2.5*s),(.78*s,2.7*s),(.62*s,2.9*s)],9,(x,y),1)) for x,y,s in((0,0,1),(3.2,.8,.9),(1.4,-2.4,.95))]; return k
def scarecrow():
    k=Kit('scarecrow'); k.beam('timber',(0,0,-1),(0,0,7.4),.5,.5,.06); k.beam('timber',(-3.2,0,5.4),(3.2,0,5.4),.4,.4,.05); k.ring('trimcloth',[(1.5,2.4),(1.15,4),(.95,5.7),(.3,6)],8,(0,0),1,[.7,.9,1,1])
    for s_ in(-1,1): k.tube('trimcloth',[(s_*.6,0,5.4),(s_*2.7,0,5.2)],[.75,.95],7,.95)
    k.ring('wheat',[(.2,6),(.8,6.4),(.9,7.1),(.5,7.7),(0,7.8)],8,(0,0),1); k.ring('thatch',[(2.1,7.3),(1.0,8.1),(0,8.9)],10,(0,0),1,[.7,1,1.1]); return k
def dock():
    """pier section 16 wide, 40 long along Y, deck top z=0"""
    k=Kit('dock')
    for i in range(20): k.box('timber',(U(-.2,.2),-19+2*i,-.25),(16,1.88,.5),bev=.05,col=U(.82,1.05),grain=(1,0,0))
    [k.beam('timber',(x,-20,-1),(x,20,-1),.9,1,.05,.7) for x in(-6.5,0,6.5)]
    for y in(-17,-4,9): [(k.tube('timber',[(x,y,-22),(x,y,3.4 if abs(x)>5 else -.6)],[1.0,.85],8,[.5,1]),) for x in(-7.7,7.7)]; k.beam('timber',(-8.5,y,-1.9),(8.5,y,-1.9),.9,1,.06,.7); [k.ring('rope',[(.9,1.6+q),(1.12,1.75+q),(.9,1.9+q)],8,(-7.7,y),1) for q in(0,.35,.7)]
    return k
def boat(name='boat',sail=False):
    """flat river boat, 26 long along Y"""
    k=Kit(name); n=12; prof=lambda t:(3.4*(1-abs(2*t-1)**3.2)+.25,2.6*(2*t-1)**4); hull=[]
    for i in range(n+1): t=i/n; w,r=prof(t); y=-13+26*t; hull.append((y,w,r))
    for (y0,w0,r0),(y1,w1,r1) in zip(hull,hull[1:]):
        for s_ in(-1,1):
            q=[(s_*w0*.7,y0,r0-1),(s_*w1*.7,y1,r1-1),(s_*w1,y1,r1+1.7),(s_*w0,y0,r0+1.7)]; k.quad('timber',q if s_>0 else q[::-1],[.55,.55,.95,.95],grain=(0,1,0)); q=[(s_*w0*.62,y0,r0-.7),(s_*w1*.62,y1,r1-.7),(s_*w1*.92,y1,r1+1.7),(s_*w0*.92,y0,r0+1.7)]; k.quad('timber',q[::-1] if s_>0 else q,[.5,.5,.8,.8],grain=(0,1,0)); k.beam('trim',(s_*w0*.97,y0,r0+1.75),(s_*w1*.97,y1,r1+1.75),.5,.45,0)
        k.quad('timber',[(-w0*.7,y0,r0-1),(-w1*.7,y1,r1-1),(w1*.7,y1,r1-1),(w0*.7,y0,r0-1)],.4,grain=(0,1,0)); k.quad('timber',[(-w0*.65,y0,r0-.6),(w0*.65,y0,r0-.6),(w1*.65,y1,r1-.6),(-w1*.65,y1,r1-.6)],.75,grain=(0,1,0))
    [k.box('timber',(0,y,1.1),(6.2,1.2,.3),bev=.05) for y in(-6,5.5)]
    if sail:
        k.tube('timber',[(0,1,0),(0,1.4,24)],[.55,.3],8); k.beam('timber',(-5.5,.8,21),(5.5,.8,21),.4,.4,.05); k.beam('timber',(-5.5,.4,5),(5.5,.4,5),.4,.4,.05); m=5; P=lambda i,j:V((-5.2+10.4*i/m,.6-1.6*math.sin(math.pi*j/m)*math.sin(math.pi*(i+.5)/(m+1)),20.8-15.6*j/m)); [both(k,'sail',[P(i,j+1),P(i+1,j+1),P(i+1,j),P(i,j)],1 if j%2 else .92,.85) for i in range(m) for j in range(m)]; [k.beam('timber',P(0,j)+V((-.3,-.2,0)),P(m,j)+V((.3,-.2,0)),.16,.16,0) for j in range(1,m)]
    else:
        for i in range(5): y=-3+1.7*i; k.tube('timber',[(3.2*COS(a),y,1.6+3.9*SIN(a)) for a in[math.pi*q/8 for q in range(9)]],.16,4,.8,False)
        [k.quad('thatch',[(3.3*COS(a0),-3.4,1.6+4*SIN(a0)),(3.3*COS(a0),4.2,1.6+4*SIN(a0)),(3.3*COS(a1),4.2,1.6+4*SIN(a1)),(3.3*COS(a1),-3.4,1.6+4*SIN(a1))],1,grain=(0,1,0)) for a0,a1 in[(math.pi*q/8,math.pi*(q+1)/8) for q in range(8)]]
    return k
def netrack():
    k=Kit('netrack'); [(k.beam('timber',(x-1.6,s_*1.8,-.4),(x-1.6,0,8),.4,.4,.05)) for x in(-6,1.6,9.2) for s_ in(-1,1)]; k.beam('timber',(-8.4,0,7.7),(8.4,0,7.7),.35,.35,.05)
    for x,w in((-3.8,6.4),(3.8,6.2)):
        for i in range(9): u=x-w/2+w*i/8; k.beam('rope',(u,.1,7.6),(u+.2,.35,1.6+.5*SIN(i)),.1,.1,0,.9)
        for j in range(8): zz=7.2-.74*j; k.beam('rope',(x-w/2,.12,zz),(x+w/2,.2,zz-.1),.1,.1,0,.9)
    for i in range(7): k.ring('foil',[(0,5.7),(.3,5.9),(.42,6.7),(.2,7.3),(0,7.4)],6,(-7+2.3*i,-.4),1,[.7,.9,1,1,1])
    return k
def reveal(k,R,z,adeg,w,h,depth,back):
    """timber lining from an arched opening back into a leaning wall, so it never floats"""
    a=math.radians(adeg); n=V((COS(a),SIN(a),0)); d=V((-n.y,n.x,0)); r=w/2; q=[(r,0)]+[(r*COS(math.pi*i/8),h+r*SIN(math.pi*i/8)) for i in range(9)]+[(-r,0)]; P=lambda x,o:n*(R+depth+o)+d*x[0]+UPZ*(z+x[1])
    for i in range(len(q)): u,v=q[i],q[(i+1)%len(q)]; k.quad('timber',[P(u,0),P(u,-back),P(v,-back),P(v,0)],.8)
def beacon():
    """harbour light: battered stone base, timber lantern room, thatch cap. 46 tall"""
    k=Kit('beacon'); k.ring('stone',[(9,-8),(8.4,0),(6.6,17),(6.2,21)],20,(0,0),3,[.6,.9,1,1]); k.ring('stone',[(6.2,20.6),(7.6,21.2),(7.6,22.6),(0,22.8)],20,(0,0),3); arched(k,8.0,0,-90,4.4,5.4,'trim',.7,.6,False); [arched(k,7.0,11,a,1.8,2.2,'pane',.6,.35) for a in(-90,30,150)]; reveal(k,8.0,0,-90,4.4,5.4,.7,1.8); [reveal(k,7.0,11,a,1.8,2.2,.6,1.4) for a in(-90,30,150)]
    for i in range(8): a=math.pi/4*i+.39; k.beam('timber',cyl_at(5,a,22.6),cyl_at(5,a,32),.8,.8,.08); b=a+math.pi/4; k.beam('timber',cyl_at(7,a,25.6),cyl_at(7,b,25.6),.35,.35,0); k.beam('timber',cyl_at(7,a,22.6),cyl_at(7,a,25.8),.35,.35,0); p,q=cyl_at(4.6,a,24),cyl_at(4.6,b,24); k.quad('paper',[p,q,q+V((0,0,7.6)),p+V((0,0,7.6))],1); k.beam('timber',cyl_at(4.7,(a+b)/2,24),cyl_at(4.7,(a+b)/2,31.6),.2,.2,0)
    k.ring('thatch',[(9.4,30.8),(9.6,32.2),(6,36.4),(2.4,41),(0,44)],18,(0,0),4,[.5,.85,1,1.05,1.1]); k.ring('timber',[(5,32),(9.3,30.9)],18,(0,0),2,[.4,.6]); k.ring('bronze',[(0,43),(.9,43.6),(.9,44.6),(0,46)],8,(0,0),1); return k
def passgate():
    """the toll gate between Leaf and the valley, doors standing open. Same frame as the closed one"""
    k=Kit('passgate')
    for s in(-1,1): k.box('stone',(s*13.5,0,9),(6,7,21),bev=.35); k.box('trim',(s*13.5,0,19.9),(6.9,7.9,.9),bev=.12); k.beam('timber',(s*9.6,-1,-1),(s*9.6,-1,17),1.8,1.8,.16)
    for s in(-1,1):
        for i in range(4): k.box('trim',(s*9.7,1.4+2.24*i,7.4),(.6,2.2,14.2),bev=.06)
        for z in(2.6,7.4,12.2): k.box('iron',(s*9.3,4.8,z),(.25,8.6,.9),bev=.06)
    k.beam('timber',(-17,-1,17.6),(17,-1,17.6),1.8,1.9,.18); k.beam('timber',(-11,-1,14.9),(11,-1,14.9),1.1,1.2,.1); k.slope((-18,-6.2,18.6),(-18,-.5,22.8),(1,0,0),36,.35); k.slope((18,5.2,18.6),(18,-.5,22.8),(-1,0,0),36,.35); k.ridge((-18,-.5,23),(18,-.5,23)); return k
NEW=dict(farm=farm,hut=hut,granary=granary,wheel=wheel,millhouse=millhouse,terraces=terraces,ricepatch=ricepatch,wheatpatch=wheatpatch,sheaf=sheaf,scarecrow=scarecrow,dock=dock,boat=boat,sailboat=lambda:boat('sailboat',True),netrack=netrack,beacon=beacon,passgate=passgate); ALL.update(NEW)
def mats4():
    M=mats3(); T0=dict(TILE); T0.update(thatch=7,mudwall=26); TILE.update(thatch=7,mudwall=26,water=20,rice=1,wheat=1,net=8,sail=8)
    for m,src in(('thatch','timber'),('mudwall','plaster')): M[m]=M[src].copy(); M[m].name='M_'+m
    for m,c in(('water',(.10,.22,.24)),('rice',(.22,.42,.07)),('wheat',(.72,.46,.10)),('sail',(.70,.60,.42))):
        q=bpy.data.materials.new('M_'+m); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.15 if m=='water' else .85; M[m]=q
    return M
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats4(); names=(a[1] if a[0]=='preview' else a[2]).split(','); R=make(names,M)
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    if a[0]=='preview':
        tint(M,dict(trim=(.24,.30,.42),timber=(.48,.33,.22),tile=(.3,.33,.4),thatch=(.86,.66,.34),mudwall=(.80,.62,.42),stone=(.8,.78,.74)))
        if len(names)>1 and 'wheel' not in names: [[setattr(o,'location',(i*float(a[6] if len(a)>6 else 40),0,0)) for o in R[n]] for i,n in enumerate(names)]
        elif 'wheel' in names: [setattr(o,'location',(-24,0,28)) for o in R['wheel']]
        f=lambda s:[float(q) for q in s.split(',')]; preview(f'{E_}/{a[2]}',f(a[3]),f(a[4]),float(a[5]) if len(a)>5 else 32)
    else:
        obs=[o for n in names for o in R[n]]; P={}
        for o in obs:
            v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in (c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(E_+'/pos.json','w')); export(obs,E_+'/'+a[1],False); print('LUA',','.join("['%s']={%s}"%(n,','.join(map(str,v))) for n,v in P.items()))
