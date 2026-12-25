"""The Training Fields + village-style replacements for the outside buildings (2026-12-22). Kurai's own designs, no emblems.
heavy.ps1 blender fields.py <log> prev|export [names] -> chk_f_*.jpg / fieldkit.glb + pos_fields.json. Front = -Y, studs, ground z = 0."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import life
from life import *
import wild, env
from wild import hip, saddle
RAD=math.radians
TILE.update(cutd=4,cutl=4,moss=8)
def mark(k): return {m:len(v) for m,v in k.m.items()}
def turn(k,mk,R=(0,0,0),o=(0,0,0),t=(0,0,0)):
    R=Matrix.Rotation(RAD(R[2]),3,'Z')@Matrix.Rotation(RAD(R[1]),3,'Y')@Matrix.Rotation(RAD(R[0]),3,'X'); o,t=V(o),V(t)
    for m,v in k.m.items():
        for i in range(mk.get(m,0),len(v)): p,*q=v[i]; v[i]=([R@(x-o)+o+t for x in p],*q)
def slash(k,x,y,r,a,z,span,tilt,w=.13):
    """blade mark: dark groove with a pale lip, bent around the post"""
    n=4
    for m,dz,ww,rr in(('cutd',0,w,.035),('cutl',w*.75,w*.45,.03)):
        P=[]
        for i in range(n+1): t=i/n; b=a+span*(t-.5); h=ww*math.sin(math.pi*max(.08,min(.92,t))); zz=z+dz+tilt*(t-.5); P.append((V((x+(r+rr)*COS(b),y+(r+rr)*SIN(b),zz-h/2)),V((x+(r+rr)*COS(b),y+(r+rr)*SIN(b),zz+h/2))))
        for (a0,a1),(b0,b1) in zip(P,P[1:]): k.poly(m,[a0,b0,b1,a1],[(0,0),(.1,0),(.1,.1),(0,.1)],1)
def coil(k,x,y,r,z,n,d=.32,m='rope'):
    p=[(r-.05,z)]
    for i in range(n): p+=[(r+.17,z+d*(i+.25)),(r+.17,z+d*(i+.7)),(r+.05,z+d*(i+1))]
    p+=[(r-.05,z+d*n+.02)]; k.ring(m,p,14,(x,y),2,[.6]+[1,.95,.62]*n+[.6])
def kunai(k,p,d,s=1.0):
    """plain throwing knife stuck in wood; d points out of the wood"""
    p,d=V(p),V(d).normalized(); k.tube('iron',[p-d*.3*s,p+d*.25*s,p+d*.7*s],[.02,.15*s,.05*s],4); k.tube('rope',[p+d*.66*s,p+d*1.3*s],.07*s,5); k.disc('iron',p+d*1.42*s,V((d.y,-d.x,.3)),.16*s,.06*s,8)
def post(k,x,y,h,r,seed,wraps,cuts,lean=(0,0,0),stones=True):
    random.seed(seed); mk=mark(k); ph=U(0,6); zs=[-2.4,0,h*.2,h*.42,h*.62,h*.82,h-.25,h,h+.12]; rs=[1.12,1.1,1.0,.97,.99,.95,.93,.82,.35]
    k.tube('timber',[V((x,y,z)) for z in zs],[(lambda q,i:(lambda a:r*q*(1+.045*math.sin(3*a+ph)+.03*math.sin(7*a+i))))(q,i) for i,q in enumerate(rs)],14,[.5,.62,.9,1,1,1,1,.9,.75],True)
    for z,n in wraps:
        coil(k,x,y,r*1.03,z,n); a=U(0,6.28); q=[V((x+(r+.2+.1*i)*COS(a),y+(r+.2+.1*i)*SIN(a),z-.05-.45*i)) for i in range(4)]; k.tube('rope',q,[.09,.08,.09,.03],5)
    for i in range(cuts): slash(k,x,y,r*1.0+.04,U(-2.9,-.2) if i%4 else U(0,3.1),U(h*.22,h*.9),U(.5,1.1),U(-.9,.9),U(.1,.2))
    turn(k,mk,lean,(x,y,0))
    if stones:
        for i in range(7): a=i*.9+U(-.2,.2); k.box('stone',(x+(r+.55)*COS(a),y+(r+.55)*SIN(a),.05),(U(.9,1.4),U(.7,1),U(.7,1.1)),(U(-9,9),U(-9,9),math.degrees(a)+90),.2,U(.8,1))
def tf_posts():
    k=Kit('tf_posts'); post(k,-8.2,.6,11.4,1.25,3,((3.4,5),(7.6,4)),22,(1.5,-2.5,0)); post(k,0,0,13.4,1.42,7,((3.0,4),(6.6,7),(11.2,2)),26,(-1,1,0)); post(k,8.0,.9,10.6,1.22,11,((4.2,6),(8.6,2)),22,(-2,3.5,0))
    kunai(k,(-8.6,-.75,9.6),(-.15,-1,.25)); kunai(k,(.5,-1.42,9.7),(.3,-1,.1)); kunai(k,(7.2,-.3,3.1),(-.5,-1,.35)); return k
def tf_strike():
    k=Kit('tf_strike'); post(k,0,0,7.4,.62,5,((1.0,3),),8,(0,1.5,0)); k.ring('straw',[(.62,4.6),(1.0,4.8),(1.08,5.8),(1.0,6.8),(.62,7.0)],12,(0,0),2,[.7,1,1,1,.8]); [coil(k,0,0,1.02,z,1,.2) for z in(4.9,5.75,6.6)]
    for a,z in((-1.1,4.1),(-2.1,3.3),(-1.57,2.3)): k.tube('timber',[(0,0,z),(COS(a)*2.5,SIN(a)*2.5,z+.15)],[.24,.17],8,.95); k.ring('rope',[(.0,z)],3) if False else None
    return k
def tf_dummy():
    k=Kit('tf_dummy'); random.seed(4); k.beam('timber',(0,0,-1.5),(0,.1,7.4),.45,.45,.08); k.beam('timber',(-2.6,0,5.4),(2.6,.1,5.3),.34,.34,.06)
    k.ring('straw',[(0,2.0),(.75,2.1),(.98,3.1),(.86,4.0),(1.12,5.2),(.85,5.9),(.35,6.15)],12,(0,0),2,[.6,.75,1,.9,1,1,.8]); [coil(k,0,0,r,z,2,.22) for r,z in((.86,3.75),(1.0,5.05))]
    for s in(-1,1): k.tube('straw',[(s*.8,0,5.35),(s*1.7,.03,5.4),(s*2.4,.05,5.3)],[.42,.4,.36],8,1); [k.tube('straw',[(s*2.3,.05,5.3),(s*(2.95+.1*(i%2)),.05+.2*COS(i*1.6),5.3+.22*SIN(i*1.6))],[.16,.03],4,.9) for i in range(4)]
    ball(k,'cloth2',0,.02,6.9,.78,1.05,12); coil(k,0,.02,.42,6.0,1,.2); k.box('trimcloth',(0,-.02,7.05),(1.62,1.62,.26),(0,4,0),.1); [slash(k,0,0,1.0,a,z,.9,t) for a,z,t in((-1.5,4.7,.8),(-1.9,3.2,-.6),(-1.0,2.8,.5))]; return k
def disc_t(k,c,R=1.9,cut=True):
    """coiled straw target facing -Y at centre c"""
    mk=mark(k); n=6; p=[(0,.42)]
    for i in range(n): r0=R*i/n; r1=R*(i+1)/n; p+=[(r0+(r1-r0)*.3,.5),(r0+(r1-r0)*.7,.5),(r1-.01,.40)]
    p+=[(R,.0),(0,0)]; p=p[::-1]; k.ring('straw',p,22,(0,0),3,[.6,.7]+[.72,1,1]*n+[.8]); k.ring('trimcloth',[(R*.17,.505),(R*.17,.53),(0,.54)],14,(0,0),1); k.ring('trimcloth',[(R*.60,.45),(R*.60,.535),(R*.50,.535),(R*.50,.45)][::-1][::-1],22,(0,0),1)
    k.ring('rope',[(R-.02,.05),(R+.12,.12),(R+.12,.34),(R-.02,.42)],22,(0,0),2); [k.box('timber',(x,0,-.12),(.42,R*1.9,.24),(0,0,2),.04) for x in(-R*.45,R*.45)]; turn(k,mk,(90,0,0),(0,0,0),c)
def tf_target():
    k=Kit('tf_target'); disc_t(k,(0,-.35,0)); k.tube('rope',[(-.9,-.1,1.6),(-.3,.1,2.7),(0,.2,3.0),(.3,.1,2.7),(.9,-.1,1.6)],.1,6); k.box('timber',(0,.2,2.95),(.3,.8,.3),bev=.05)
    kunai(k,(.35,-.85,.3),(.15,-1,.1)); kunai(k,(-.7,-.85,-.55),(-.2,-1,.2)); return k
def tf_stand():
    k=Kit('tf_stand'); disc_t(k,(0,-.55,4.5),2.1); [k.beam('timber',(x*1.9,-.1,-.6),(x*.35,0,7.2),.36,.36,.06) for x in(-1,1)]; k.beam('timber',(0,2.8,-.6),(0,.1,7.0),.34,.34,.06); k.beam('timber',(-1.5,-.12,2.3),(1.5,-.12,2.3),.3,.34,.05); coil(k,0,.02,.42,6.6,2,.22)
    kunai(k,(.1,-1.06,4.7),(.1,-1,.12)); kunai(k,(1.0,-1.06,5.3),(.3,-1,.1)); kunai(k,(-.5,-1.06,3.5),(-.1,-1,-.1)); return k
def log(k,p0,p1,r,seg=11,m='bark',end='cutl'):
    p0,p1=V(p0),V(p1); d=(p1-p0).normalized(); n=4; random.seed(int(abs(p0.x*7+p1.y*3))+2); k.tube(m,[p0.lerp(p1,i/n) for i in range(n+1)],[r*U(.94,1.05) for _ in range(n+1)],seg,.95,False); [k.disc(end,p+q*d*.0,q*d,r*.99,.06,seg,.95) for p,q in((p0,-1),(p1,1))]; [k.disc('cutd',p+q*d*.035,q*d,r*.42,.04,8,.9) for p,q in((p0,-1),(p1,1))]
def stumpy(k,x,y,h,r): log(k,(x,y,-1.6),(x+.05,y,h),r,12)
def tf_balance():
    """stepping stumps, a high log, hanging-pole field and a tilted log"""
    k=Kit('tf_balance'); [stumpy(k,x,y,h,r) for x,y,h,r in((-34,0,1.4,1.7),(-30,1.4,2.7,1.5),(-26,-.6,4.0,1.5))]
    for x in(-21.5,-10.5):
        for s in(-1,1): k.beam('timber',(x+s*1.5,s*1.5,-1),(x-s*.8,-s*.8,5.6),.5,.5,.08)
        coil(k,x,0,.72,3.6,2,.26)
    log(k,(-24,0,4.75),(-8,0,4.75),.85)
    for i,(x,y,h) in enumerate(((-4.4,0,5.4),(-.8,2.2,6.0),(2.6,-1.0,5.6),(6.2,1.6,6.6),(9.8,-.6,5.8))): k.tube('timber',[(x,y,-2),(x,y,h*.5),(x+.06,y,h)],[.72,.66,.62],10,[.6,.95,1]); coil(k,x,y,.68,h-1.3,3,.26)
    k.beam('timber',(15.2,-1.7,-1),(15.2,.8,6.3),.5,.5,.08); k.beam('timber',(15.2,1.7,-1),(15.2,-.8,6.3),.5,.5,.08); log(k,(13.0,0,5.9),(31,0,.6),.85); [k.box('timber',(29.3,s*1.15,.4),(1,.5,2.2),bev=.08) for s in(-1,1)]; return k
def tf_ropeline():
    """rope walk over the water: two posts 44 studs apart, a foot rope and a hand rope, stays pegged down"""
    k=Kit('tf_ropeline'); n=14
    for s in(-1,1):
        k.tube('timber',[(s*22,0,-3),(s*22,0,6),(s*21.9,0,16.6),(s*21.9,0,16.8)],[1.0,.92,.8,.5],12,[.6,1,1,.8]); coil(k,s*21.95,0,.9,10.2,4,.34); coil(k,s*21.9,0,.86,14.6,3,.3); k.box('timber',(s*23.6,0,10.2),(3.4,4.4,.36),bev=.06); [k.beam('timber',(s*22.3,y,7.6),(s*24.8,y*1.2,10.0),.34,.34,.05) for y in(-1.2,1.2)]
        for y in(-1,1): k.tube('rope',[(s*22,y*.5,14.9),(s*27.5,y*4.4,7.2),(s*31.5,y*7,.5)],.14,6); k.beam('timber',(s*31.1,y*6.75,1.3),(s*32.1,y*7.4,-1.2),.4,.4,.06)
        for i in range(7): k.beam('timber',(s*22+s*.4,-.9 if i%2 else .9,1.3+1.25*i),(s*22+s*.4,-1.7 if i%2 else 1.7,1.35+1.25*i),.28,.28,.04)
    for z,sag,r in((11.0,1.2,.34),(15.2,.9,.16)): k.tube('rope',[(-21.9+43.8*i/n,0,z-sag*(1-(2*i/n-1)**2)) for i in range(n+1)],r,8,1)
    return k
def tf_shelter():
    """open rest hut: plank floor, benches, low back wall, deep tiled roof"""
    k=Kit('tf_shelter'); X=(-9.6,0,9.6)
    for x in X:
        for y in(-4.6,4.6): k.box('stone',(x,y,.15),(1.7,1.7,1.5),(0,0,U(-8,8)),.2); k.beam('timber',(x,y,.7),(x,y,10.4),.8,.8,.1)
        k.beam('timber',(x,-5.4,9.9),(x,5.4,9.9),.7,.85,.08); k.beam('timber',(x,0,10.2),(x,0,13.6),.6,.6,.06)
        for y in(-1,1): k.beam('timber',(x,y*4.4,7.6),(x,y*2.4,9.6),.4,.45,.05)
    for y in(-4.6,4.6): k.beam('timber',(-11,y,10.4),(11,y,10.4),.75,.85,.08); [k.beam('timber',(a,y,8.0),(b,y,9.9),.36,.4,.04) for a,b in((-9.4,-7.2),(-.3,-2.4),(.3,2.4),(9.4,7.2))]
    [k.box('trim',(-9.2+1.6*i+.8,0,.95),(1.54,9.4,.28),bev=.04,grain=(0,1,0),col=U(.82,1.05)) for i in range(12)]; [k.beam('timber',(-9.8,y,.62),(9.8,y,.62),.5,.5,.05) for y in(-4.2,0,4.2)]
    for i in range(15): k.box('trim',(-9.0+1.285*i,4.75,4.65),(1.2,.22,7.3),bev=.04,grain=(0,0,1),col=U(.8,1.05))
    [k.beam('timber',(-9.6,4.72,z),(9.6,4.72,z),.4,.45,.06) for z in(4.6,8.3)]; k.box('timber',(-3.6,3.3,2.7),(11.2,1.9,.36),bev=.07); [k.box('timber',(x,3.3,1.8),(.4,1.6,1.5),bev=.04) for x in(-8.6,-3.6,1.4)]
    k.box('timber',(-8.6,-.9,2.6),(1.9,6.2,.34),bev=.07); [k.box('timber',(-8.6,y,1.75),(1.6,.4,1.4),bev=.04) for y in(-3.4,1.4)]; cushion(k,-1.6,3.3,2.85,'cloth',1.5,8); cushion(k,-5.6,3.25,2.85,'trimcloth',1.5,-5)
    k.slope((-12,-7.6,9.6),(-12,0,14.6),(1,0,0),24,.45); k.slope((12,7.6,9.6),(12,0,14.6),(-1,0,0),24,.45); k.ridge((-12,0,14.75),(12,0,14.75)); [k.quad('trim',([(x,-4.8,10.8),(x,4.8,10.8),(x,.5,13.9),(x,-.5,13.9)] if x>0 else [(x,4.8,10.8),(x,-4.8,10.8),(x,-.5,13.9),(x,.5,13.9)]),.8,grain=(0,0,1)) for x in(-10,10)]
    k.beam('iron',(4.8,-4.6,10),(4.8,-4.6,9.0),.08,.08,0); lantern(k,4.8,-4.6,9.1,1.1); [k.beam('timber',(x,4.5,6.6),(x,3.9,6.75),.18,.18,.03) for x in(-6,-4.2,3.5,6)]
    for x,r in((-6,.85),(3.5,.75)): [k.tube('rope',[(x+(r-.12*j)*COS(a),4.05-.12*j,6.0+(r-.12*j)*1.1*SIN(a)-.2) for a in[i*.5236 for i in range(13)]],.1,5) for j in range(3)]
    k.box('cloth2',(6,4.42,5.5),(1.5,.12,2.5),(0,3,0),.03); return k
def tf_rack():
    """practice weapon rack: wooden swords and staffs"""
    k=Kit('tf_rack'); random.seed(8); [k.beam('timber',(x,y,-.4),(x,0,5.6),.36,.36,.05) for x in(-4.2,4.2) for y in(-1.3,1.3)]; [k.beam('timber',(-4.6,y,z),(4.6,y,z),.3,.36,.05) for y,z in((-.32,4.7),(-1.0,1.3),(.32,4.7),(1.0,1.3))]
    for i in range(6): x=-3.6+1.0*i; a=U(-.05,.05); k.tube('cutl',[(x,-1.35,.5),(x+a,-.95,2.2),(x+a*2,-.62,4.4),(x+a*2,-.55,5.6)],[.1,.15,.14,.12],6,U(.75,.95)); k.box('timber',(x+a,-.72,4.0),(.5,.4,.12),(18,0,0),.03); coil(k,x+a*2,-.62,.13,4.3,3,.18) if i%2 else None
    for i in range(4): x=2.6+.45*i; k.tube('timber',[(x,-1.3,.1),(x+.05,-.5,8.0+.3*(i%2))],.13,7,1)
    [k.tube('timber',[(-3.4+1.5*i,1.35,.3),(-3.3+1.5*i,.55,5.9)],[.17,.12],6,.95) for i in range(4)]; return k
def barrel(k,x,y,z,r=1.35,h=3.2,water=True):
    k.ring('timber',[(0,z),(r*.84,z),(r,z+h*.35),(r,z+h*.65),(r*.86,z+h),(r*.74,z+h),(r*.74,z+h*.84),(0,z+h*.84)],14,(x,y),2,[.4,.65,.95,1,1,.8,.5,.4]); [k.ring('iron',[(r*q,z+h*t),(r*q+.07,z+h*t+.05),(r*q+.07,z+h*t+.22),(r*q,z+h*t+.27)],14,(x,y),1) for t,q in((.12,.9),(.8,.92))]
    if water: k.disc('pane',(x,y,z+h*.88),(0,0,1),r*.75,.04,14)
def tf_gear():
    """water barrel with ladle, bandage box, basket of blunt knives, spare targets"""
    k=Kit('tf_gear'); random.seed(6); barrel(k,-4.2,.2,0); k.tube('timber',[(-3.7,-.3,3.0),(-2.5,-1.1,3.9)],.09,6); k.ring('bronze',[(0,2.75),(.3,2.8),(.36,3.1),(.3,3.08),(0,2.86)],9,(-3.8,-.2),1)
    k.box('trim',(-.4,0,.8),(3.0,1.9,1.6),(0,0,5),.08); k.box('timber',(-.4,0,1.5),(2.8,1.7,.3),(0,0,5),.03,.4); k.box('trim',(-.55,1.15,2.4),(3.0,.3,1.9),(-14,0,5),.06); [k.tube('cloth2',[(-1.45+.55*i,-.45+.75*j,1.75),(-1.05+.55*i,-.42+.75*j,1.78)],.27,8,1) for i in range(4) for j in(0,1)]; k.tube('cloth2',[(.6,-.6,1.8),(.9,-1.0,1.5),(1.0,-1.1,.7),(1.05,-1.35,.1)],[.1,.12,.12,.1],5)
    basket(k,2.6,-.4,0,1.0,1.1); [kunai(k,(2.6+.4*COS(a),-.4+.4*SIN(a),.7),(COS(a)*.35,SIN(a)*.35,1),1.0) for a in(0,1.3,2.5,3.7,5)]
    mk=mark(k); disc_t(k,(5.6,0,2.0),1.9); turn(k,mk,(-14,0,0),(5.6,0,0),(0,.4,0)); mk=mark(k); disc_t(k,(7.2,.9,1.7),1.6); turn(k,mk,(-20,0,12),(7.2,.9,0),(0,.4,0)); return k
def tf_logbridge():
    """two trunks across the stream with split-log deck and rope rail; runs along Y"""
    k=Kit('tf_logbridge'); random.seed(12); arch=lambda y:1.1-(y/13)**2*1.0
    for x in(-2.4,2.4): k.tube('bark',[(x+.1*math.sin(y),y,arch(y)-.75) for y in(-14,-9,-4,0,4,9,14)],[.85,.82,.8,.78,.8,.82,.86],10,.9)
    for i in range(19): y=-12.6+1.4*i; w=U(3.3,3.8); k.tube('timber',[(-w,y+U(-.08,.08),arch(y)+.12),(w,y+U(-.08,.08),arch(y)+.12)],.64,8,U(.8,1.05))
    for x in(-3.3,3.3):
        ps=[]
        for y in(-12,-4,4,12): z=arch(y); k.tube('timber',[(x,y,z-1.2),(x+.03,y,z+3.4)],[.3,.25],8,1); coil(k,x,y,.27,z+2.5,3,.2); ps.append(V((x,y,z+2.8)))
        for a,b in zip(ps,ps[1:]): k.tube('rope',[a.lerp(b,i/6)-V((0,0,.8*(1-(i/3-1)**2))) for i in range(7)],.15,6)
    return k
def tf_memorial():
    """quiet stone at the edge of the field: rough standing stone, low plinth, flowers; nothing written on it"""
    k=Kit('tf_memorial'); random.seed(15); k.box('stone',(0,0,.3),(9.4,6.4,1.1),bev=.22); k.box('stone',(0,.3,1.1),(6.2,3.6,.9),(0,0,1),.2,.95)
    z=[1.3,2.6,4.6,6.4,7.9,8.7]; w=[2.1,2.15,2.0,1.85,1.5,.8]; d=[.8,.85,.8,.72,.6,.35]; N=10
    P=[[V((w[i]*COS(2*math.pi*j/N)*(1+.05*math.sin(j*2.3+i)),.5+d[i]*SIN(2*math.pi*j/N)*(1+.08*math.sin(j*1.7+i*2)),z[i]+.12*math.sin(j*1.9))) for j in range(N)] for i in range(6)]
    for i in range(5):
        for j in range(N): q=[P[i][j],P[i][(j+1)%N],P[i+1][(j+1)%N],P[i+1][j]]; k.quad('stone',q,[.75,.75,1,1] if i==0 else 1)
    c=V((0,.5,8.95)); [k.poly('stone',[c,P[5][j],P[5][(j+1)%N]],[(0,0),(.1,0),(.1,.1)],1) for j in range(N)]
    for s in(-1,1):
        k.ring('stone',[(0,1.5),(.3,1.5),(.42,1.9),(.26,2.4),(.34,2.7),(.2,2.7),(0,2.4)],10,(s*2.6,-.9),1)
        for i in range(8): a=i*.785+s; e=V((s*2.6+.55*COS(a)*(1-.4*(i%2)),-.9+.55*SIN(a)*(1-.4*(i%2)),3.3+.45*(i%3))); k.tube('veg',[(s*2.6,-.9,2.5),e],[.05,.03],4); ball(k,('cloth2','bloomr','fruit_b')[(i+(s>0))%3],e.x,e.y,e.z,.24,.7,7)
    k.ring('bronze',[(0,1.52),(.4,1.55),(.55,1.95),(.48,1.95),(0,1.75)],12,(0,-1.0),1); [k.beam('timber',(.1*x,-1.0,1.7),(.16*x,-1.05,2.9),.05,.05,0) for x in(-1,0,1)]; [k.box('stone',(x,y,-.05),(1.9,1.5,.5),(0,0,a),.16,U(.85,1)) for x,y,a in((0,-4.4,5),(.5,-6.6,-12),(-.3,-8.8,8))]; return k
def tf_fire():
    k=Kit('tf_fire'); random.seed(18); [k.box('stone',(2.0*COS(a),2.0*SIN(a),.2),(1.15,.85,.95),(U(-8,8),U(-8,8),math.degrees(a)+90),.22,U(.7,1)) for a in[i*.628 for i in range(10)]]; k.disc('cutd',(0,0,.06),(0,0,1),1.8,.12,14,.6)
    [k.tube('bark',[(1.25*COS(a),1.25*SIN(a),.25),(-.15*COS(a),-.15*SIN(a),1.35)],[.24,.16],7,.45) for a in(0,1.3,2.5,3.8,5)]; [ball(k,'ember',.55*COS(a),.55*SIN(a),.32,.24,.7,6) for a in(.6,2,3.3,4.6,5.7)]
    top=V((0,0,6.4)); [k.tube('timber',[(3.0*COS(a),3.0*SIN(a),-.2),top+V((-.3*COS(a),-.3*SIN(a),.5))],[.18,.14],7) for a in(.5,2.6,4.7)]; coil(k,0,0,.3,6.0,2,.22); k.beam('iron',(0,0,6.2),(0,0,3.9),.07,.07,0); k.ring('iron',[(0,2.2),(.75,2.3),(1.0,2.9),(.95,3.5),(1.05,3.6),(.9,3.6),(.8,3.0),(0,2.9)],12,(0,0),1,[.5,.7,1,1,1,.7,.4,.35]); k.tube('iron',[(-.95,0,3.5),(-.6,0,4.0),(0,0,4.15),(.6,0,4.0),(.95,0,3.5)],.05,5)
    for a,l in((-1.57,6.4),(.55,5.6),(2.6,5.8)): c=V((5.6*COS(a),5.6*SIN(a),.72)); d=V((-SIN(a),COS(a),0)); log(k,c-d*l/2,c+d*l/2,.85)
    return k
def tf_ladder():
    k=Kit('tf_ladder'); [k.tube('rope',[(x*.95,-.5+.12*math.sin(i*1.4),18-18*i/8) for i in range(9)],.13,6) for x in(-1,1)]; [k.tube('timber',[(-1.2,-.5,1.1+1.3*i),(1.2,-.5,1.1+1.3*i)],.17,7,1) for i in range(13)]; [k.tube('rope',[(x*.95,-.5,17.9),(x*.95,.4,18.6),(x*.6,1.4,18.7)],.14,6) for x in(-1,1)]; return k
def tf_perch():
    """plank landing that sits around a trunk of about 5 to 6 studs across"""
    k=Kit('tf_perch'); n=16
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+.94)/n; q=[(r*COS(a),r*SIN(a)) for r,a in((2.4,a0),(6.6,a0),(6.6,a1),(2.4,a1))]; c=U(.8,1.05); k.quad('trim',[(x,y,.2) for x,y in q],c,grain=(q[1][0]-q[0][0],q[1][1]-q[0][1],0)); k.quad('trim',[(x,y,-.15) for x,y in q[::-1]],c*.6,grain=(q[1][0]-q[0][0],q[1][1]-q[0][1],0)); [k.quad('trim',[(*q[a],-.15),(*q[b],-.15),(*q[b],.2),(*q[a],.2)],c*.8) for a,b in((0,1),(1,2),(2,3),(3,0))]
    for i in range(6): a=i*1.047+.3; k.beam('timber',(2.2*COS(a),2.2*SIN(a),-4.2),(5.9*COS(a),5.9*SIN(a),-.4),.5,.5,.07); k.beam('timber',(2.0*COS(a),2.0*SIN(a),-.38),(6.5*COS(a),6.5*SIN(a),-.38),.45,.42,.05)
    coil(k,0,0,2.75,-4.6,4,.34); ps=[V((6.2*COS(a),6.2*SIN(a),0)) for a in[.9+i*.75 for i in range(6)]]
    for p in ps: k.tube('timber',[p,p+V((0,0,3.3))],[.22,.18],7); 
    for a,b in zip(ps,ps[1:]): [k.tube('rope',[a.lerp(b,t/4)+V((0,0,h-.35*(1-(t/2-1)**2))) for t in range(5)],.12,5) for h in(3.0,1.7)]
    return k
# ------------------------------------------------------------------ outside buildings
def fisherhut():
    """fisherman's hut by the canal: village walls and tiles, small and worn, deck towards the water (-Y)"""
    k=Kit('fisherhut'); random.seed(21); [k.box('stone',(x,y,.1),(1.6,1.6,2.0),(0,0,U(-9,9)),.22) for x in(-6.4,0,6.4) for y in(-4.6,4.6)]; [k.beam('timber',(-7.4,y,1.35),(7.4,y,1.35),.7,.7,.08) for y in(-4.6,0,4.6)]
    for p,a,w,ho in(((-6.6,-4.6),0,13.2,[(5.0,8.6,1.8,8.6),(9.8,12.2,4.4,7.2)]),((6.6,-4.6),90,9.2,[(3.4,5.8,4.4,7.0)]),((6.6,4.6),180,13.2,[(3.0,5.4,4.4,7.0)]),((-6.6,4.6),270,9.2,[])):
        q,d,n=k.wall('plaster',p,a,w,1.7,8.2,ho); [k.window(q,d,n,(h[0]+h[1])/2,h[2],h[1]-h[0],h[3]-h[2],'pane',True) for h in ho if h[2]>2]; [k.door(q,d,n,(h[0]+h[1])/2,h[2],h[1]-h[0],h[3]-h[2],'plank',False) for h in ho if h[2]<2]
        for u in(0,w*.5,w) if not ho else (0,w): b=q+d*u; k.beam('timber',(b.x,b.y,1.6),(b.x,b.y,10.0),.8,.8,.09)
        k.beam('timber',q+d*0+n*.1+V((0,0,3.6)),q+d*(ho[0][0]-.5 if ho and ho[0][2]<2 else w)+n*.1+V((0,0,3.6)),.4,.5,.05); k.beam('timber',q+n*.05+V((0,0,9.8)),q+d*w+n*.05+V((0,0,9.8)),.7,.8,.08)
    k.box('trim',(0,0,1.75),(13,9,.3),grain=(1,0,0)); k.gable(-6.6,6.6,-4.6,4.6,10.0,4.6,2.6,1.6)
    [k.box('trim',(-8+1.45*i+.7,-8.4,1.62),(1.38,6.8,.26),bev=.04,grain=(0,1,0),col=U(.75,1)) for i in range(11)]; [k.beam('timber',(x,y,-4),(x,y,1.5 if x else 1.5),.6,.6,.08) for x in(-7.4,0,7.4) for y in(-11.2,-6.4)]; [k.beam('timber',(-8,y,1.25),(8,y,1.25),.5,.5,.06) for y in(-11.2,-6.4)]
    for x in(-7.4,-1.2): k.beam('timber',(x,-11.3,1.5),(x,-11.3,7.8),.36,.36,.05)
    k.beam('timber',(-7.8,-11.3,7.5),(-.8,-11.3,7.5),.28,.28,.05); n=8
    for i in range(n+1): x=-7.0+5.4*i/n; k.tube('rope',[(x,-11.3,7.4),(x+.1,-11.2,5.2),(x-.05,-11.1,3.2+.5*math.sin(i))],.045,4)
    for j in range(6): z=6.7-.62*j; k.tube('rope',[(-7.0+5.4*i/n,-11.25,z-.1*math.sin(i*1.3)) for i in range(n+1)],.045,4)
    basket(k,3.2,-9.4,1.75,1.1,1.1); [k.tube('foil',[(3.0+.3*i,-9.7+.2*i,2.75),(3.5+.3*i,-9.0+.1*i,2.95)],[.16,.05],6) for i in range(3)]; bucket(k,5.4,-8.2,1.75); k.beam('timber',(7.0,-5.4,1.7),(7.3,-5.0,11.5),.14,.14,0); k.beam('iron',(-4.2,-5.2,9.4),(-4.2,-5.2,8.7),.07,.07,0); lantern(k,-4.2,-5.2,8.8,1.0)
    k.box('stone',(0,-12.6,.2),(5,1.6,.9),bev=.2) if False else None; [k.box('timber',(8.6+.9*i,-8.4,1.1-.6*i),(.9,3.6,.3),bev=.05) for i in range(3)]; return k
def oldgate():
    """what is left of the village's first gate: one pillar with a scrap of roof, broken plaster wall on a stone foot, a fallen beam"""
    k=Kit('oldgate'); random.seed(27)
    def ruinwall(x0,x1,prof,y=0,t=1.5):
        n=len(prof)-1; X=[x0+(x1-x0)*i/n for i in range(n+1)]
        for i in range(n):
            a,b=X[i],X[i+1]; h0,h1=prof[i],prof[i+1]
            for s in(-1,1): q=[V((a,y+s*t/2,2.6)),V((b,y+s*t/2,2.6)),V((b,y+s*t/2,h1)),V((a,y+s*t/2,h0))]; k.quad('plaster',q if s<0 else q[::-1],[.7,.7,1,1] if s<0 else [1,1,.7,.7])
            k.quad('stone',[V((a,y-t/2,h0)),V((b,y-t/2,h1)),V((b,y+t/2,h1)),V((a,y+t/2,h0))],.85)
        for x,h,s in((x0,prof[0],-1),(x1,prof[-1],1)): q=[V((x,y-t/2,2.6)),V((x,y+t/2,2.6)),V((x,y+t/2,h)),V((x,y-t/2,h))]; k.quad('stone',q if s>0 else q[::-1],.8)
        m=int((x1-x0)/2.6)
        for i in range(m): 
            for j in range(2): k.box('stone',(x0+(x1-x0)*(i+.5+.25*(j%2)-.12)/m,y,-.4+1.55*j+.6),(2.7,t+1.1-.3*j,1.6),(0,0,U(-3,3)),.25,U(.8,1.05))
    ruinwall(-25,-8.2,[4.4,6.2,5.6,8.4,9.6,8.8,10.6,11.2]); ruinwall(8.2,21,[7.4,5.2,6.0,3.6,2.9]); 
    for x in(-6.6,6.6): k.box('stone',(x,0,.4),(3.4,3.4,2.2),bev=.3)
    k.beam('timber',(-6.6,0,1),(-6.6,0,17.4),2.0,2.0,.22); k.beam('timber',(6.6,0,1),(6.75,.1,6.6),2.0,2.0,.22,.9); [k.beam('timber',(6.3+.45*i,-.5+.4*(i%3),6.4),(6.4+.45*i,-.45+.4*(i%3),7.5+U(0,1.2)),.4,.4,.05,.8) for i in range(3)]
    k.beam('timber',(-10.6,0,15.2),(-1.2,0,15.0),1.3,1.6,.14); k.beam('timber',(-10.2,0,17.6),(-3.4,0,17.6),1.1,1.2,.12); k.beam('timber',(-6.6,-3.4,16.6),(-6.6,3.4,16.6),.9,1.0,.1)
    k.slope((-11.4,-4.6,16.4),(-11.4,0,19.6),(1,0,0),8.6,.4); k.slope((-3.6,4.6,16.4),(-3.6,0,19.6),(-1,0,0),7.8,.4); k.ridge((-11.4,0,19.75),(-4.2,0,19.75)); [k.beam('timber',(x,-3.9,16.3),(x,0,19.0),.35,.4,.04) for x in(-3.0,-2.4)]
    mk=mark(k); k.beam('timber',(-9,0,.7),(9.5,0,.7),1.3,1.6,.14); turn(k,mk,(0,7,24),(0,0,0),(5.5,-6.5,.9)); mk=mark(k); k.slope((-4,-3.4,0),(-4,0,2.4),(1,0,0),7.5,.4); turn(k,mk,(-14,5,-30),(0,0,0),(13,-7.5,.6))
    for i in range(26): a=U(0,6.28); q=U(2,15); k.box('tile' if i%2 else 'stone',(1+q*COS(a),-2+q*.55*SIN(a),.12),(U(.7,1.6),U(.6,1.2),U(.25,.7)),(U(-20,20),U(-20,20),U(0,180)),.08,U(.75,1))
    return k
def signal():
    """village lookout: splayed legs, ladder, railed deck under a tiled hip roof, bronze signal bell"""
    k=Kit('signal'); random.seed(33); H=25; B=7.2; T_=4.6; at=lambda s,q,z:V((s*(B+(T_-B)*z/H),q*(B+(T_-B)*z/H),z))
    for s in(-1,1):
        for q in(-1,1): p=at(s,q,0); k.box('stone',(p.x,p.y,.2),(3,3,2.4),(0,0,U(-7,7)),.3); k.beam('timber',at(s,q,.6),at(s,q,H+9.4),1.1,1.1,.13)
    def side(f):
        for z in(7.5,16): a,b=f(-1,z),f(1,z); k.beam('timber',a,b,.6,.75,.08)
        for z0,z1 in((1.6,7.3),(8,15.8),(16.4,H-.8)): k.beam('timber',f(-1,z0),f(1,z1),.4,.5,.05); k.beam('timber',f(1,z0),f(-1,z1),.4,.5,.05)
    side(lambda s,z:at(s,1,z)); side(lambda s,z:at(1,s,z)); side(lambda s,z:at(-1,s,z)); [k.beam('timber',at(-1,-1,z),at(1,-1,z),.6,.75,.08) for z in(16,)]
    D=7.4; [k.box('trim',(-D+1.48*i+.74,0,H+.3),(1.42,2*D,.36),bev=.05,grain=(0,1,0),col=U(.8,1.05)) for i in range(10)]; [k.beam('timber',(-D,y,H-.2),(D,y,H-.2),.7,.8,.08) for y in(-D+.5,-2.4,2.4,D-.5)]; [k.beam('timber',(x,-D,H-.95),(x,D,H-.95),.7,.7,.08) for x in(-T_,T_)]
    e=D-.3; [k.rail(a,b,H+.45,3.4,1.5) for a,b in(((-e,e),(e,e)),((e,-e),(e,e)),((-e,-e),(-e,e)),((-e,-e),(-1.9,-e)),((1.9,-e),(e,-e)))]
    for x in(-1.2,1.2): k.beam('timber',(x,-9.8,-.3),(x,-e-.35,H+3.2),.36,.42,.05)
    [k.beam('timber',(-1.2,-9.8+(9.8-e-.35)*t,-.3+(H+3.5)*t),(1.2,-9.8+(9.8-e-.35)*t,-.3+(H+3.5)*t),.26,.3,.03) for t in[i/17 for i in range(1,16)]]
    z=H+9.2; [k.beam('timber',a,b,.7,.8,.08) for a,b in(((-5.2,-4.1,z),(5.2,-4.1,z)),((-5.2,4.1,z),(5.2,4.1,z)),((-4.1,-5.2,z+.1),(-4.1,5.2,z+.1)),((4.1,-5.2,z+.1),(4.1,5.2,z+.1)))]; hip(k,(0,0),8.6,8.6,z-.5,2.6,.5,z+5.6,1.3,.6,8,5); k.ridge((-2.4,0,z+5.6),(2.4,0,z+5.6),.42)
    k.beam('timber',(-4.1,0,z+.2),(4.1,0,z+.2),.7,.8,.08); k.beam('iron',(0,0,z),(0,0,z-1.6),.16,.16,0); k.ring('bronze',[(0,z-5.0),(1.25,z-5.0),(1.45,z-4.9),(1.2,z-3.9),(1.05,z-2.6),(.7,z-1.8),(0,z-1.6)],16,(0,0),1,[.5,.7,1,.95,1,1,.9]); k.ring('bronze',[(1.14,z-3.5),(1.26,z-3.4),(1.12,z-3.25)],16,(0,0),1); k.tube('rope',[(0,2.6,z-.2),(0,2.5,z-3.4)],.07,5); k.tube('rope',[(0,-2.6,z-.2),(0,-2.5,z-3.4)],.07,5); k.tube('timber',[(0,1.7,z-3.4),(0,5.0,z-3.4)],.3,8); k.tube('rope',[(0,3.9,z-.2),(0,4.0,z-3.4)],.07,5)
    for x,y in((-5.6,-6.6),(5.6,6.6)): k.beam('iron',(x,y,z-.6),(x,y,z-1.2),.07,.07,0); lantern(k,x,y,z-1.1,1.0)
    k.box('timber',(4.6,3.0,H+1.4),(1.8,4.2,.3),bev=.05); [k.box('timber',(4.6,y,H+.9),(1.5,.35,.9)) for y in(1.4,4.6)]; barrel(k,-5.6,5.4,H+.48,1.0,2.4,False); return k
F6=dict(tf_posts=tf_posts,tf_strike=tf_strike,tf_dummy=tf_dummy,tf_target=tf_target,tf_stand=tf_stand,tf_balance=tf_balance,tf_ropeline=tf_ropeline,tf_shelter=tf_shelter,tf_rack=tf_rack,tf_gear=tf_gear,tf_logbridge=tf_logbridge,tf_memorial=tf_memorial,tf_fire=tf_fire,tf_ladder=tf_ladder,tf_perch=tf_perch,fisherhut=fisherhut,oldgate=oldgate,signal=signal); ALL.update(F6); env.ALL.update(F6)
def mats6():
    M=mats3()
    def flat(m,c,r=.9,em=0):
        q=bpy.data.materials.new('M_'+m); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; M[m]=q; TILE.setdefault(m,8)
        if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    for m,c in(('bamboo',(.42,.38,.16)),('straw',(.5,.37,.17)),('veg',(.10,.24,.05)),('soil',(.09,.055,.03)),('bloomr',(.55,.05,.08)),('cutd',(.05,.03,.02)),('cutl',(.55,.40,.24)),('cloth',(.10,.16,.33)),('cloth2',(.72,.66,.54)),('trimcloth',(.42,.05,.05)),('fruit_b',(.75,.33,.04)),('rope',(.42,.31,.17))): flat(m,c)
    flat('ember',(1,.25,.03),.9,4); return M
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats6(); names=[n for n in a[1:] if n in F6] or list(F6); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if a[0]=='export':
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_fields.json','w')); export(obs,D_+'/fieldkit.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),tile=(.66,.36,.25),stone=(.8,.78,.74)))
        rows=[('tf_posts','tf_strike','tf_dummy','tf_stand','tf_target','tf_rack','tf_gear'),('tf_shelter','tf_fire','tf_memorial','tf_ladder','tf_perch'),('tf_balance','tf_logbridge'),('tf_ropeline',),('fisherhut','signal','oldgate')]
        for i,row in enumerate(rows):
            x=0; w=[]; z=0
            for n in row:
                if n not in R: continue
                lo=min(v.co.x for o in R[n] for v in o.data.vertices); hi=max(v.co.x for o in R[n] for v in o.data.vertices); z=max(z,max(v.co.z for o in R[n] for v in o.data.vertices))
                for o in R[n]: o.location=(x-lo,i*400,0)
                x+=hi-lo+3
            if x: preview(D_+f'/chk_f_{i}.jpg',(x/2-x*.12,i*400-max(x*.8,z*1.9),max(x*.2,z*.45)),(x/2,i*400,z*.40),32,(1700,760))