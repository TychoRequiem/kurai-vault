"""Detail layers for the Leaf houses, built in each house's own coordinates (front = -Y).
gentle_blender -Script detail.py : exports detailkit.glb + pos_detail.json and draws check pictures, all in one run."""
import sys, os, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from heroes import *
D_=os.path.dirname(os.path.abspath(__file__)); t0=time.time(); say=lambda *a:print('STEP',round(time.time()-t0,1),*a,flush=True)
TILE.update(linen=4)
class Fr:
    """frame on a wall: x along the wall, o outwards, z up"""
    def __init__(s,p,n): s.p=V(p); s.n=V(n).normalized(); s.d=V((-s.n.y,s.n.x,0)); s.R=Matrix.Rotation(math.atan2(s.d.y,s.d.x),3,'Z')
    def __call__(s,x,o,z): return s.p+s.d*x+s.n*o+UPZ*z
FRONT=lambda x,y,z:Fr((x,y,z),(0,-1,0))
def rnd_(R,a,z): a=math.radians(a); n=V((math.cos(a),math.sin(a),0)); return Fr(n*R+UPZ*z,n)
def plants(k,f,w,o=.55,z=.35,s=1.0,flowers=6):
    N=max(1,round(w/1.7))
    for i in range(N): pad(k,f(-w/2+w*(i+.5)/N,o,z),w/N*.62*s,.62*s,.72*s,4,1.75*s,False,U(.9,1.1))
    for i in range(flowers):
        c=f(U(-w/2+.2,w/2-.2),o+U(-.05,.5),z+U(.3,.75)*s); r=U(.13,.2); [k.poly('bloom',[c+f.n*.1,c+f.d*r*math.cos(b)+UPZ*r*math.sin(b),c+f.d*r*math.cos(b+1.257)+UPZ*r*math.sin(b+1.257)],[(0,0)]*3,[1,.8,.8]) for b in[j*1.257 for j in range(5)]]
def fbox(k,f,w):
    """window box under a sill: planks, two iron brackets, plants"""
    k.box('timber',f(0,1.02,-.05),(w,.14,.85),f.R,.03,grain=(1,0,0)); k.box('timber',f(0,.5,-.42),(w,1.0,.12),f.R,.02,.7,grain=(1,0,0))
    for s in(-1,1): k.box('timber',f(s*(w/2-.07),.5,-.05),(.14,1.0,.85),f.R,.02,.85); k.beam('iron',f(s*(w/2-.6),.02,-1.25),f(s*(w/2-.6),.95,-.5),.12,.12,0)
    k.box('dirt',f(0,.5,.2),(w-.2,.9,.1),f.R,0,.45); plants(k,f,w)
def lamp(k,f,drop=.35):
    """wall lantern on an iron arm"""
    k.box('iron',f(0,.06,0),(.45,.12,1.0),f.R,.04); k.beam('iron',f(0,.1,.3),f(0,1.35,.3),.13,.13,0); k.beam('iron',f(0,.1,-.35),f(0,.9,.28),.09,.09,0); c=f(0,1.2,0); z=c.z-drop
    k.beam('iron',c+UPZ*.3,V((c.x,c.y,z)),.05,.05,0); k.ring('paper',[(.3,z-1.75),(.52,z-1.5),(.6,z-.95),(.52,z-.4),(.3,z-.15)],10,(c.x,c.y),1,[.8,.95,1,.95,.8])
    for q in(-.16,-1.86): k.ring('timber',[(0,z+q),(.36,z+q),(.36,z+q+.14),(0,z+q+.16)],10,(c.x,c.y),1,[.6]*4)
def cooler(k,f):
    """old metal fan box with pipe"""
    k.box('foil',f(0,.95,0),(2.7,1.5,2.1),f.R,.1); k.box('iron',f(-.3,1.72,0),(1.7,.06,1.7),f.R,.02,.5)
    for q in(-.6,-.3,0,.3,.6): k.box('foil',f(-.3,1.78,q),(1.7,.07,.09),f.R)
    for s in(-1,1): k.beam('iron',f(s*1.0,.02,-1.9),f(s*1.0,1.55,-1.1),.14,.14,0); k.beam('iron',f(s*1.0,.02,-1.1),f(s*1.0,1.6,-1.1),.14,.14,0)
    k.tube('iron',[f(1.4,.5,.3),f(1.9,.5,.3),f(1.95,.25,-.2),f(1.95,.25,-5.5)],.11,6)
def meter(k,f,up=6):
    k.box('foil',f(0,.35,0),(1.3,.6,1.8),f.R,.06); k.box('iron',f(0,.68,.35),(.8,.08,.6),f.R,.02); k.tube('iron',[f(-.3,.3,.9),f(-.3,.3,up)],.1,6); k.tube('iron',[f(.3,.3,.9),f(.3,.3,up*.6),f(.9,.3,up*.6+.5),f(.9,.3,up)],.08,6); k.tube('iron',[f(0,.3,-.9),f(0,.3,-4)],.13,6)
    for q in(.35,.8): k.box('iron',f(-.3,.28,up*q),(.45,.3,.14),f.R)
def noren(k,f,w,h,n=4,mat='linen'):
    """split shop curtain on a rod, softly folded"""
    k.beam('timber',f(-w/2-.4,.35,0),f(w/2+.4,.35,0),.18,.18,.03)
    for i in range(n):
        x0=-w/2+w*i/n+.05; pw=w/n-.1; m=3; g=4; ph=U(0,6)
        P=lambda a,b:f(x0+pw*a/g,.38+.13*math.sin(a*1.7+ph)*(b/m)+.10*(b/m)**2,-h*b/m); T=TILE[mat]; q_=lambda a,b:((x0+pw*a/g)/T,-h*b/m/T)
        for a in range(g):
            for b in range(m): q=[P(a,b+1),P(a+1,b+1),P(a+1,b),P(a,b)]; uv=[q_(a,b+1),q_(a+1,b+1),q_(a+1,b),q_(a,b)]; k.poly(mat,q,uv,1); k.poly(mat,q[::-1],uv[::-1],.75)
def awning(k,f,w,out=2.6,drop=1.3):
    """cloth awning on an iron frame"""
    g=6; T=TILE['linen']; A=lambda i,t:f(-w/2+w*i/g,out*t+.05,-drop*t-.14*math.sin(math.pi*t)*(1 if i%2 else .4))
    for i in range(g):
        for a,b in((0,.5),(.5,1)):
            q=[A(i,b),A(i+1,b),A(i+1,a),A(i,a)]; uv=[((i)*w/g/T,b*out/T),((i+1)*w/g/T,b*out/T),((i+1)*w/g/T,a*out/T),(i*w/g/T,a*out/T)]; k.poly('linen',q,uv,1); k.poly('linen',q[::-1],uv[::-1],.65)
        q=[A(i,1)-UPZ*(.65 if i%2 else .5),A(i+1,1)-UPZ*(.5 if i%2 else .65),A(i+1,1),A(i,1)]; uv=[(i*w/g/T,.15),((i+1)*w/g/T,.15),((i+1)*w/g/T,0),(i*w/g/T,0)]; k.poly('linen',q,uv,.95); k.poly('linen',q[::-1],uv[::-1],.7)
    for s in(-1,1): k.beam('iron',f(s*w/2,.05,-.1),f(s*w/2,out,-drop-.05),.12,.12,0); k.beam('iron',f(s*w/2,.05,-drop-1.2),f(s*w/2,out,-drop-.05),.1,.1,0)
    k.beam('iron',f(-w/2,out,-drop-.05),f(w/2,out,-drop-.05),.12,.12,0)
def wood(k,f,w=7,rows=5):
    """split firewood under a little plank roof"""
    for r in range(rows):
        n=int(w/.82)-(r%2)
        for i in range(n): x=-w/2+.41+(i+.5*(r%2))*.82; k.disc('timber',f(x+U(-.04,.04),.15+U(0,.15),.45+r*.70),f.n,U(.34,.42),2.0,6,U(.7,1.15))
    for s in(-1,1): k.beam('timber',f(s*(w/2+.2),2.0,-.6),f(s*(w/2+.2),2.0,rows*.7+1.0),.35,.35,.04); k.beam('timber',f(s*(w/2+.2),.15,-.6),f(s*(w/2+.2),.15,rows*.7+1.7),.35,.35,.04)
    a,b=f(-w/2-.7,2.9,rows*.7+.95),f(w/2+.7,2.9,rows*.7+.95); c,d=f(w/2+.7,.05,rows*.7+2.05),f(-w/2-.7,.05,rows*.7+2.05); k.quad('timber',[a,b,c,d],.95,grain=f.n); k.quad('timber',[d-UPZ*.2,c-UPZ*.2,b-UPZ*.2,a-UPZ*.2],.6,grain=f.n); k.quad('timber',[a-UPZ*.2,b-UPZ*.2,b,a],.8,grain=f.d)
def pot(k,x,y,z,s=1.0,tall=False):
    k.ring('stone',[(0,z),(.62*s,z),(.92*s,z+1.15*s),(1.02*s,z+1.2*s),(1.02*s,z+1.45*s),(.85*s,z+1.45*s),(.8*s,z+1.25*s),(0,z+1.25*s)],12,(x,y),None,[.6,.75,.95,.9,1,1,.5,.4])
    if tall: k.tube('timber',[(x,y,z+1.2*s),(x+.15,y,z+2.4*s),(x-.05,y,z+3.4*s)],[.17*s,.13*s,.1*s],6); [pad(k,(x+a*s,y+b*s,z+q*s),r*s,r*s*.95,.7*s,5,1.9*s,False) for a,b,q,r in((.1,0,3.5,1.15),(-.5,.2,2.6,.75))]
    else: pad(k,(x,y,z+1.35*s),1.15*s,1.1*s,1.15*s,6,2.0*s,False)
def antenna(k,x,y,z,h=7):
    k.tube('iron',[(x,y,z-.3),(x,y,z+h)],.13,6); a=.6
    for i in range(5): w=2.4-.35*i; c=V((x,y,z+h*.62+i*.55)); k.beam('iron',c-V((w/2,w/2*a,0)),c+V((w/2,w/2*a,0)),.09,.09,0)
    for q in(0,2.1,4.2): k.beam('iron',(x+1.8*math.cos(q),y+1.8*math.sin(q),z),(x,y,z+h*.45),.05,.05,0)
def line(k,a,b,z,cl=5):
    """rooftop washing line with linen"""
    a,b=V((*a,z)),V((*b,z)); L=(b-a).length; f=Fr(a,(b-a).cross(UPZ)); f.d=(b-a).normalized(); [k.beam('timber',p,p+UPZ*6,.32,.32,.04) for p in(a,b)]; Z=lambda x:5.7-.55*(1-(2*x/L-1)**2); k.tube('rope',[f(L*i/8,0,Z(L*i/8)) for i in range(9)],.05,4,1,False); T=TILE['linen']
    for i in range(cl):
        w=U(1.5,2.3); h=U(2,3.3); x0=L*(i+.5)/cl-w/2; m='linen' if i%2 else 'linen2'; P=lambda u,v:f(x0+w*u/3,.16*math.sin(u*2+i)*(v/2),Z(x0+w*u/3)-h*v/2)
        for u in range(3):
            for v in range(2): q=[P(u,v+1),P(u+1,v+1),P(u+1,v),P(u,v)]; uv=[((x0+w*u_/3)/T,-h*v_/2/T) for u_,v_ in((u,v+1),(u+1,v+1),(u+1,v),(u,v))]; k.poly(m,q,uv,1); k.poly(m,q[::-1],uv[::-1],.8)
def climb(k,F,w,h,n=34):
    """climbing plant; F(x,z) gives (point, normal) on the wall"""
    for i in range(n):
        t=(i+.5)/n; z=.3+h*t**.85*U(.85,1); x=U(-.5,.5)*w*(1.05-.7*t); p,nr=F(x,z); s=U(1.5,2.5)*(1.1-.45*t); fz=(nr+V((U(-.3,.3),U(-.3,.3),U(-.05,.5)))).normalized(); a=fz.cross(UPZ).normalized(); b=fz.cross(a); g=U(0,6.28); a,b=a*math.cos(g)+b*math.sin(g),b*math.cos(g)-a*math.sin(g); p=p+nr*U(.2,.55)
        q=[p-a*s/1.4-b*s/1.4,p+a*s/1.4-b*s/1.4,p+a*s/1.4+b*s/1.4,p-a*s/1.4+b*s/1.4]; q=q if (q[1]-q[0]).cross(q[3]-q[0]).dot(nr)>0 else q[::-1]; k.leafq(q,[(0,0),(1,0),(1,1),(0,1)],[U(.6,.98)]*4,[nr+V((0,0,.4))]*4)
def chimney(k,x,y,z0,z1):
    k.box('plaster',(x,y,(z0+z1)/2),(2.6,2.6,z1-z0),bev=.08,col=.9); k.box('stone',(x,y,z1+.2),(3.2,3.2,.45),bev=.08); k.box('dark',(x,y,z1+.44),(1.5,1.5,.05)); [k.box('stone',(x+a,y+b,z1+.85),(.45,.45,.9),bev=.05) for a in(-1,1) for b in(-1,1)]; k.box('stone',(x,y,z1+1.42),(3.0,3.0,.3),bev=.06)
def vent(k,x,y,z): k.tube('iron',[(x,y,z),(x,y,z+2)],.42,10); k.ring('iron',[(.85,z+1.9),(.8,z+2.0),(.1,z+2.7),(0,z+2.7)],10,(x,y),1)
def panel(k,f,w,h,mat='timber'):
    """plank wainscot with rails"""
    k.box(mat,f(0,.14,h/2),(w,.24,h),f.R,.02,.95,grain=(0,0,1)); [k.box('timber',f(0,.24,q),(w+.2,.3,.36),f.R,.04,.85) for q in(.18,h-.1)]
def x_tall():
    k=Kit('x_tall')
    for x,z in((-8,14.75),(8,14.75),(-8,25.75),(0,25.75),(8,25.75)): fbox(k,FRONT(x,-10.35,z),4.6)
    lamp(k,FRONT(11.7,-10.4,8.2)); noren(k,FRONT(7.2,-10.55,9.2),5.0,2.0); panel(k,FRONT(-4.4,-10,1.1),12.4,2.6,'trim')
    L=lambda y,z:Fr((-13,y,z),(-1,0,0)); cooler(k,L(-1,19)); meter(k,L(-7.4,6.5),5); climb(k,lambda x,z:(V((-13,6+x,z)),V((-1,0,0))),7,17,44); awning(k,Fr((13,0,9.1),(1,0,0)),5.4)
    for z in(5,13,20,27): k.box('iron',(13.55,-6,z),(1.0,1.1,.3),bev=.03)
    zr=34.8; line(k,(-11.6,-8.4),(3.6,-8.4),zr); antenna(k,-9,6,zr+7.9,6); pot(k,11.3,-8.4,zr,1,True); pot(k,8.8,-8.6,zr,.8); pot(k,11.4,-6,zr,.75); vent(k,10.8,9,zr); k.tube('iron',[(7,1.2,zr+1.9),(7,-1,zr+1.9),(7,-1.6,zr+.3),(7,-9.7,zr+.3)],.2,8); k.box('timber',(1.4,8.4,zr+1),(2.4,2.2,2),bev=.06); return k
def x_townhouse():
    k=Kit('x_townhouse'); [fbox(k,FRONT(x,-10.35,3.15),4.0) for x in(3.25,8.75)]; [fbox(k,FRONT(x,-11.65,14.15),4.0) for x in(-8.25,8.25)]
    lamp(k,FRONT(-2.5,-10.4,8.4)); noren(k,FRONT(-6.4,-10.55,9.2),5.0,1.9); wood(k,Fr((-13.1,4.2,.4),(-1,0,0)),6.6,5); cooler(k,Fr((13,-1.3,16.6),(1,0,0))); meter(k,Fr((13,3.6,6),(1,0,0)),5)
    [pot(k,x,-14.0,12.35,.72,x<0) for x in(-5.4,5.4)]; chimney(k,7,4.4,24.5,31.6); [k.box('iron',(13.5,8,z),(1,.9,.3),bev=.03) for z in(4,11,18)]; climb(k,lambda x,z:(V((x+9.4,10,z)),V((0,1,0))),6,13,30); return k
def x_shop():
    k=Kit('x_shop'); [fbox(k,FRONT(x,-9.35,13.3),4.6) for x in(-6,6)]; noren(k,FRONT(7.6,-9.5,9.25),4.9,1.9); noren(k,FRONT(-3.5,-9.75,9.3),12.6,1.15,8,'linen2')
    wood(k,Fr((-12.1,3.6,.4),(-1,0,0)),7,5); cooler(k,Fr((12,-4.6,7.2),(1,0,0))); meter(k,Fr((12,5.4,6),(1,0,0)),6); chimney(k,6,3.6,20.4,27.4); pot(k,11.4,-10.2,.9,.8,True); lamp(k,FRONT(4.1,-9.35,8.4)); return k
def x_home():
    k=Kit('x_home'); noren(k,FRONT(0,-8.45,8.75),5.0,1.9); lamp(k,FRONT(3.6,-8.35,7.9)); [fbox(k,FRONT(x,-8.35,2.95),3.9) for x in(-6.8,6.8)]; pot(k,-9.9,-11.4,.95,.75,True); pot(k,9.9,-11.4,.95,.7)
    wood(k,Fr((11.1,3.6,.4),(1,0,0)),6.4,5); chimney(k,5.5,3.2,12.6,19.6); climb(k,lambda x,z:(V((-11,2.5+x,z)),V((-1,0,0))),6,11,32); k.box('timber',(-6.8,-9.6,1.95),(4.6,1.3,.22),bev=.04); [k.box('timber',(-6.8+a,-9.6,1.4),(.3,1.1,.95),bev=.03) for a in(-1.8,1.8)]; return k
def x_block():
    k=Kit('x_block'); [awning(k,FRONT(x,-12.05,9.0),9.2,2.8,1.2) for x in(-11,11)]; [fbox(k,FRONT(x,-12.35,13.45),4.6) for x in(-14,-8,0,8,14)]; [panel(k,FRONT(x,-12,1.1),9.4,2.4,'trim') for x in(-11,11)]
    cooler(k,Fr((20,-5,8.5),(1,0,0))); cooler(k,Fr((20,6,17.5),(1,0,0))); meter(k,Fr((20,3,6),(1,0,0)),8); climb(k,lambda x,z:(V((x+12,12,z)),V((0,1,0))),9,18,48); lamp(k,FRONT(4.2,-12.35,8.2)); lamp(k,FRONT(-4.2,-12.35,8.2))
    zr=21.6; line(k,(-3,-8.6),(15,-8.6),zr,6); antenna(k,-13,5,zr+8.7,6); pot(k,-18.6,-10.4,zr,1,True); pot(k,-16,-10.6,zr,.85); pot(k,18.6,-10.4,zr,.9,True); vent(k,4,9,zr); vent(k,7,9.6,zr); k.box('timber',(-4,-1,zr+1.1),(2.6,2.4,2.2),bev=.06); k.box('timber',(-6.6,-1.6,zr+.9),(2.0,2.0,1.8),(0,0,20),bev=.06); return k
def x_rotunda():
    k=Kit('x_rotunda'); [fbox(k,rnd_(11.75,-90+40*i,18.9),3.4) for i in(0,1,3,6,8)]; [fbox(k,rnd_(14.1,a,4.3),3.6) for a in(-40,-140)]
    for a in(-68,-112): lamp(k,rnd_(14.2,a,9.6))
    noren(k,FRONT(0,-14.85,9.4),5.0,1.9); cooler(k,rnd_(13.9,18,10.6)); meter(k,rnd_(13.95,-20,6.4),5)
    [pot(k,10.3*math.cos(math.radians(a)),10.3*math.sin(math.radians(a)),29.5,.62,a%2==0) for a in(-70,-105,-40,15,120)]
    def F(x,z): a=math.radians(112)+x/14; n=V((math.cos(a),math.sin(a),0)); return n*(14 if z<15 else 14.6)+UPZ*z,n
    climb(k,F,9,14,40); antenna(k,-3.4,-2.6,39.1,6); vent(k,-2,4.6,39.1); line(k,(-5.6,1),(-.8,5.6),39.1,2) if False else None; return k
def x_drum():
    k=Kit('x_drum'); [fbox(k,rnd_(12.25,a,8.7),2.9) for a in(-25,60,125,205)]; [lamp(k,rnd_(12.3,a,9.4)) for a in(-64,-116)]; noren(k,FRONT(0,-12.75,9.3),4.8,1.9); meter(k,rnd_(12.35,-2,5.4),1.9); cooler(k,rnd_(12.25,42,10.9))
    def F(x,z): a=math.radians(165)+x/12.3; n=V((math.cos(a),math.sin(a),0)); return n*12.35+UPZ*z,n
    climb(k,F,8,15,38); wood(k,rnd_(12.9,90,.3),4.6,4); return k
def x_mission():
    k=Kit('x_mission'); [fbox(k,FRONT(x,-10.35,19.55),5.4) for x in(-9.5,0,9.5)]; [pot(k,x,-22.6,.2,1.35,True) for x in(-9.6,9.6)]; [fbox(k,FRONT(x,-14.35,3.3),5.4) for x in(-15.5,15.5)]; noren(k,FRONT(0,-14.75,10.3),10.2,2.0,6)
    for x in(-7.4,7.4): lamp(k,FRONT(x,-14.7,10.2),.2)
    cooler(k,Fr((22,0,8),(1,0,0))); meter(k,Fr((-22,0,6),(-1,0,0)),6); climb(k,lambda x,z:(V((x-4,14,z)),V((0,1,0))),10,12,40); chimney(k,9,4,26,37); return k
def x_academy():
    k=Kit('x_academy'); [fbox(k,FRONT(x,-15.35,16.55),5.4) for x in(-34.5,-25.5,-16.5,16.5,25.5,34.5)]; [pot(k,x,-22.8,.1,1.4,True) for x in(-10.6,10.6)]; noren(k,FRONT(0,-15.6,11),10.6,2.0,6)
    for x in(-7,7): lamp(k,FRONT(x,-23.25,10.6),.2)
    [climb(k,lambda x,z,s=s:(V((s*42,x+2,z)),V((s,0,0))),10,13,40) for s in(-1,1)]; [chimney(k,x,5,28.5,38) for x in(-28,28)]; return k
DET=dict(x_tall=x_tall,x_townhouse=x_townhouse,x_shop=x_shop,x_home=x_home,x_block=x_block,x_rotunda=x_rotunda,x_drum=x_drum,x_mission=x_mission,x_academy=x_academy); ALL.update(DET)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    for m,c in(('linen',(.16,.24,.42)),('linen2',(.86,.8,.68))):
        q=M['timber'].copy(); q.name='M_'+m; M[m]=q
        for n in q.node_tree.nodes:
            if n.type=='TEX_IMAGE': n.image=bpy.data.images.load(n.image.filepath.replace('timber_','linen_').replace('/tex/','/hd/').replace('\\tex\\','\\hd\\'),check_existing=True) if os.path.exists(D_+'/hd/linen_color.png') else n.image; n.image.colorspace_settings.name='sRGB' if 'color' in n.image.filepath else 'Non-Color'
    TILE['linen2']=4
    for im in bpy.data.images:   # preview with the HD set
        h=im.filepath.replace('/tex/','/hd/').replace('\\tex\\','\\hd\\')
        if h!=im.filepath and os.path.exists(bpy.path.abspath(h)): im.filepath=h
    names=list(DET); R=make(names,M); say('built'); base=[n[2:] for n in names]; R.update(make(base,M)); say('houses')
    P={}; obs=[o for n in names for o in R[n]]+[o for o in R['home'] if o.name.startswith('home__trim')]
    for o in obs:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
    json.dump(P,open(D_+'/pos_detail.json','w')); export(obs,D_+'/detailkit.glb',False)
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    tint(M,dict(trim=(.25,.40,.36),timber=(.52,.38,.28),tile=(.6,.3,.22),plaster=(.95,.88,.76),stone=(.8,.78,.74),linen=(.2,.3,.5),linen2=(.9,.85,.72)))
    def shot(show,out,cam,look,lens=30):
        at=dict(show)
        for n in R:
            for o in R[n]: q=n[2:] if n[:2]=='x_' else n; o.hide_render=q not in at; o.location=(*at.get(q,(0,0)),0)
        preview(f'{D_}/{out}',cam,look,lens,(1500,820)); say('picture',out)
    shot([('tall',(0,0)),('shop',(30,0)),('townhouse',(62,0))],'chk_det1.jpg',(16,-66,14),(31,0,15),30)
    shot([('rotunda',(0,0)),('home',(36,0)),('drum',(70,0))],'chk_det2.jpg',(18,-72,16),(35,0,16),30)
    shot([('block',(0,0)),('mission',(60,0))],'chk_det3.jpg',(6,-80,34),(30,0,14),30)
