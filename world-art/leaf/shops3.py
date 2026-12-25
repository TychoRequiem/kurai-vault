"""Refined market shop (2026-12-22): three porch posts clear of the counter, rounder roof-end tiles, real goods in four kinds.
gentle_blender shops3.py prev|export -> chk_shops3_*.jpg / shopkit3.glb + pos_shops3.json. Same outside size and rooms as halls.shop2."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import halls,lib
from halls import *
_disc=lib.Kit.disc
def disc(s,mat,c,ax,r,h,seg=8,col=1.0): _disc(s,mat,c,ax,r*(1.06 if mat=='tile' else 1),h*(.7 if mat=='tile' else 1),10 if mat=='tile' else seg,col)
_pent=halls.pent
def pent3(k,x0,x1,yw,z,out,drop,posts=0,zg=0,flare=.25):
    if posts!=4: return _pent(k,x0,x1,yw,z,out,drop,posts,zg,flare)
    t=Kit('t'); _pent(t,x0,x1,yw,z,out,drop,1,zg,flare)     # roof, beam, rafters, first post
    merge(k,t); y=yw-out+.9
    for x in(4.6,x1-.9): k.beam('timber',(x,y,zg),(x,y,z-drop-.5),.75,.75,.1); k.box('stone',(x,y,zg+.2),(1.35,1.35,.7),bev=.12)
    for x,d in((x0+.9,1),(4.6,-1),(4.6,1),(x1-.9,-1)): k.beam('timber',(x,y,z-drop-2.6),(x+d*1.7,y,z-drop-.6),.36,.4,.05)
rng=random.Random(9); u=rng.uniform
def ball(k,m,x,y,z,r,sq=1.0): k.ring(m,[(0,z-r*sq),(r*.72,z-r*.68*sq),(r,z),(r*.72,z+r*.68*sq),(0,z+r*.94*sq)],8,(x,y),1,[.55,.75,.95,1,1])
def tray(k,x,y,w,d,z=4.22,tilt=10):
    R=(tilt,0,0); T=Matrix.Rotation(math.radians(tilt),3,'X'); P=lambda a,b,c:V((x,y,z+.35))+T@V((a,b,c)); k.box('timber',P(0,0,0),(w,d,.14),R,0,.7)
    for s in(-1,1): k.box('timber',P(s*w/2,0,.25),(.13,d+.13,.6),R,.02); k.box('timber',P(0,s*d/2,.25),(w,.13,.6),R,.02)
    k.box('timber',(x,y+d*.32,z+.18),(w*.8,.2,.36),col=.6); return P
def goods_a():
    """greengrocer: sloping trays of fruit and roots, a basket, hanging leeks"""
    k=Kit('goods_a')
    for i,(m,r) in enumerate((('fruit_a',.27),('fruit_b',.27),('fruit_c',.33),('fruit_b',.22),('fruit_a',.23))):
        x=-8.9+i*2.72; P=tray(k,x,-9.1,2.45,2.0); nx=int(2.1/(2*r)); ny=int(1.75/(2*r))
        for a in range(nx):
            for b in range(ny): p=P((a+.5-nx/2)*2.05*r+u(-.02,.02),(b+.5-ny/2)*2.05*r,.28); ball(k,m,p.x,p.y,p.z,r*u(.9,1.06),.94)
        for j in range(3): p=P(u(-.6,.6),u(-.5,.5),.28+r*1.5); ball(k,m,p.x,p.y,p.z,r*.96,.94)
    return k
def goods_b():
    """potter: tea bowls in stacks, jugs, lidded jars, tall bottles"""
    k=Kit('goods_b'); J=dict(jug=[(.0,0),(.34,0),(.50,.35),(.46,.7),(.24,.98),(.30,1.2),(.22,1.2),(.18,1.0),(0,.9)],jar=[(0,0),(.40,0),(.58,.4),(.52,.85),(.40,.98),(.46,1.02),(.44,1.1),(.12,1.22),(.13,1.34),(0,1.38)],flask=[(0,0),(.30,0),(.36,.5),(.28,.9),(.10,1.1),(.10,1.5),(.15,1.58),(0,1.56)],pot=[(0,0),(.42,0),(.60,.28),(.52,.62),(.22,.74),(.10,.86),(0,.88)])
    def put(n,m,x,y,s): L=J[n]; k.ring(m,[(r*s,4.22+z*s) for r,z in L],14,(x,y),1,[.55]+[.72+.28*i/len(L) for i in range(1,len(L))])
    x=-9.7
    for i in range(12):
        n=('jar','flask','pot','jug')[i%4]; m=('stone','cloth','linen2','horn','linen')[(i*2)%5]; put(n,m,x,-8.5+u(-.1,.1),u(1.0,1.2)); x+=1.13
    x=-9.4
    for i in range(8):
        for j in range(rng.choice((1,3,4))): bowl(k,x,-9.75+u(-.08,.08),4.22+j*.17,u(.42,.46))
        x+=1.7
    for q in(0,1): put('pot',('cloth','linen')[q],-8.4+q*7.2,-9.6,1.0); X=-8.4+q*7.2; k.tube('trim',[(X-.45,-9.6,4.8),(X-.35,-9.6,5.35),(X+.35,-9.6,5.35),(X+.45,-9.6,4.8)],.05,6); k.tube(('cloth','linen')[q],[(X+.5,-9.6,4.6),(X+.85,-9.6,4.95)],[.12,.07],6)
    return k
def goods_c():
    """tool seller: throwing knives on a cloth, a sword stand, scrolls, rope"""
    k=Kit('goods_c'); k.box('cloth',(-7.3,-9.2,4.26),(5.4,2.3,.07))
    for i in range(6):
        x=-9.5+i*.88; k.poly('iron',[V((x,-10.1,4.36)),V((x+.17,-9.35,4.33)),V((x,-9.1,4.38)),V((x-.17,-9.35,4.33))],[(0,0)]*4,[1,.8,1,.7]); k.beam('timber',(x,-9.1,4.36),(x,-8.55,4.36),.1,.1,.02,.7); k.ring('iron',[(.07,4.33),(.13,4.33),(.13,4.40),(.07,4.40)],8,(x,-8.42),1)
    # empty sword stand: the game's own katana parts (props/katana.glb) are placed on the pegs in Studio, at y -9.62, z 4.98+.62j
    for q in(-3.5,-.9):
        k.beam('timber',(q,-9.5,4.2),(q,-8.5,6.6),.3,.34,.05); k.box('timber',(q,-9.1,4.3),(.55,1.7,.18),bev=.04)
        for h in range(3): z=4.98+h*.62; k.box('timber',(q,(-9.80-9.5+(z-4.2)*.4)/2,z-.17),(.2,.30+(z-4.2)*.4,.12),bev=.03); k.box('timber',(q,-9.79,z-.06),(.2,.09,.2),bev=.02)
    for r in range(3):
        for i in range(4-r): x=1.0+(i+r*.5)*.56; z=4.5+r*.48; k.tube('linen2',[(x,-9.8,z),(x,-8.3,z)],.26,10); [k.tube('trim',[(x,yy-.08,z),(x,yy+.08,z)],.28,10) for yy in(-9.7,-8.4)]
    k.ring('rope',[(.35,4.24),(.62,4.24),(.72,4.38),(.62,4.52),(.35,4.52)],14,(3.05,-10.0),2); return k
def goods_d():
    """cloth seller: bolts of fabric, folded stacks, thread"""
    k=Kit('goods_d'); C=('cloth','linen','linen2','trim','ochre')
    for r in range(3):
        for i in range(6-r): x=-9.6+(i+r*.5)*.86; z=4.62+r*.74; m=C[(i+r*2)%5]; k.tube(m,[(x,-10.05,z),(x,-8.1,z)],.41,12); k.disc('timber',(x,-10.12,z),(0,-1,0),.13,.12,8,.8)
    for j,x in enumerate((-3.6,-1.9,-.2)):
        for i in range(4+j%2): k.box(C[(i+j)%5],(x+u(-.04,.04),-9.2+u(-.04,.04),4.42+i*.34),(1.45,1.9,.31),(0,0,u(-3,3)),.09,u(.88,1))
    for i in range(6): x,y=1.1+(i%3)*.75,-9.6+(i//3)*.85; k.ring(C[i%5],[(0,4.3),(.25,4.3),(.27,4.9),(0,4.9)],10,(x,y),1); [k.ring('timber',[(0,z),(.32,z),(.32,z+.1),(0,z+.1)],10,(x,y),1) for z in(4.22,4.9)]
    return k
def shop3():
    old=lib.Kit.disc,halls.pent; lib.Kit.disc,halls.pent=disc,pent3
    try: k=halls.shop2()
    finally: lib.Kit.disc,halls.pent=old
    k.name='shop3'; I=IN['shop2']; I.name='shop3in'
    for m in('foil','cloth'): I.m[m]=[p for p in I.m.get(m,[]) if not all(q.z>4.2 and q.y<-8 for q in p[0])]
    I.m={m:L for m,L in I.m.items() if L}; IN['shop3']=I; return k
G=dict(shop3=shop3,shop3in=lambda:IN['shop3'],goods_a=goods_a,goods_b=goods_b,goods_c=goods_c,goods_d=goods_d); ALL.update(G)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    for m in('redwall','horn'): M[m]=M['plaster'].copy(); M[m].name='M_'+m
    for m in('linen','linen2','ochre'): M[m]=M['timber'].copy(); M[m].name='M_'+m
    names=list(G); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if 'export' in a:
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_shops3.json','w')); print('POS',json.dumps(P)); export(obs,D_+'/shopkit3.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),tile=(.66,.36,.25),plaster=(.95,.91,.82),stone=(.8,.78,.74),horn=(.92,.86,.72),linen=(.25,.36,.62),linen2=(.95,.9,.78),ochre=(.85,.55,.25)))
        for i,g in enumerate('abcd'): [setattr(o,'location',(i*30,0,0)) for o in R['goods_'+g]]
        for o in R['shop3']+R['shop3in']:
            for i in(1,2,3): c=o.copy(); bpy.context.scene.collection.objects.link(c); c.location=(i*30,0,0)
        preview(D_+'/chk_shops3_front.jpg',(-6,-34,8),(0,-6,9),24)
        for i,g in enumerate('abcd'): preview(D_+f'/chk_shops3_{g}.jpg',(i*30-3.4,-19,7.6),(i*30-3.4,-9,4.9),24,(900,520))
