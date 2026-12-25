"""Everyday life kit for the Leaf village (2026-12-22, owner: "the village just doesnt feel alive yet"). Kurai's own designs.
gentle_blender life.py prev|export  -> chk_life_*.jpg / lifekit.glb + pos_life.json. Front = -Y, units = studs, ground z = 0."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import halls
from halls import *
TILE.update(bamboo=8,ember=8,straw=8,fur=8,bloom=1,veg=8,vegr=8)
def ball(k,m,x,y,z,r,sq=1.0,seg=9): k.ring(m,[(0,z-r*sq),(r*.72,z-r*.68*sq),(r,z),(r*.72,z+r*.68*sq),(0,z+r*.94*sq)],seg,(x,y),1,[.55,.75,.95,1,1])
def jar(k,x,y,z,r,h,m='foil',lid=True):
    k.ring(m,[(0,z),(r*.62,z),(r*.95,z+h*.38),(r,z+h*.58),(r*.72,z+h*.86),(r*.62,z+h*.9),(r*.72,z+h),(r*.5,z+h),(r*.45,z+h*.8),(0,z+h*.78)],14,(x,y),1,[.5,.6,.85,1,.9,.8,1,.6,.3,.2])
    if lid: k.ring('cloth2',[(r*.8,z+h*.88),(r*.8,z+h*1.03),(0,z+h*1.08)],12,(x,y),1,[.75,1,1]); k.ring('rope',[(r*.74,z+h*.86),(r*.84,z+h*.9),(r*.74,z+h*.95)],12,(x,y),1)
def sack(k,x,y,z,s=1.0,open_=None,m='straw'):
    k.ring(m,[(0,z),(.8*s,z+.05),(1.0*s,z+.5*s),(.92*s,z+1.2*s),(.7*s,z+1.65*s),(.78*s,z+1.85*s),(.6*s,z+1.8*s),(.55*s,z+1.5*s),(0,z+1.5*s)],11,(x,y),1,[.5,.65,.9,1,.9,1,.7,.5,.5])
    if open_: [ball(k,open_,x+.3*s*COS(a),y+.3*s*SIN(a),z+1.62*s,.24*s,1,7) for a in(0,1.6,3.1,4.7)]; ball(k,open_,x,y,z+1.78*s,.26*s,1,7)
def basket(k,x,y,z,r=.9,h=.9,fill=None):
    k.ring('straw',[(0,z),(r*.72,z),(r,z+h),(r*1.06,z+h),(r*1.02,z+h+.1),(r*.9,z+h+.02),(r*.7,z+.25),(0,z+.25)],12,(x,y),2,[.5,.6,1,1,1,.8,.4,.35]); k.ring('timber',[(r*.88,z+h*.5),(r*.95,z+h*.56),(r*.93,z+h*.64)],12,(x,y),1)
    if fill:
        for i in range(9): a=i*2.4; q=r*.62*math.sqrt(i/9); ball(k,fill,x+q*COS(a),y+q*SIN(a),z+h*.78+.12*(1-i/9),r*.27,1,7)
def bucket(k,x,y,z,r=.75,h=1.2,water=True):
    k.ring('timber',[(0,z),(r*.8,z),(r,z+h),(r*.88,z+h),(r*.72,z+.2),(0,z+.2)],12,(x,y),1,[.5,.7,1,1,.5,.4]); [k.ring('iron',[(r*(.8+.2*t)+.01,z+h*t),(r*(.8+.2*t)+.05,z+h*t+.05),(r*(.8+.2*t)+.02,z+h*t+.13)],12,(x,y),1) for t in(.18,.74)]
    k.tube('rope',[(x-r,y,z+h),(x-r*.6,y,z+h+.6),(x,y,z+h+.82),(x+r*.6,y,z+h+.6),(x+r,y,z+h)],.06,5)
    if water: k.disc('pane',(x,y,z+h*.78),(0,0,1),r*.86,.04,12)
def cushion(k,x,y,z=0,m='cloth',s=1.8,rot=0): k.box(m,(x,y,z+.22),(s,s,.44),(0,0,rot),.18)
def lantern(k,x,y,z,s=1.0,m='paper'):
    k.ring(m,[(.35*s,z-1.7*s),(.75*s,z-1.4*s),(.9*s,z-.85*s),(.75*s,z-.3*s),(.35*s,z)],12,(x,y),1,[.85,.95,1,.95,.85]); [k.ring('timber',[(0,z+q),(.42*s,z+q),(.42*s,z+q+.16),(0,z+q+.18)],10,(x,y),1,[.6]*4) for q in(-.05,-1.8*s)]
# ------------------------------------------------------------------ gate
def guardhut():
    """open watch post: raised floor, bench, spear rack, hanging lantern, hipped look by a deep gable"""
    k=Kit('guardhut'); [k.box('stone',(x,y,.2),(1.5,1.5,1.4),bev=.14) for x in(-4.4,4.4) for y in(-3.2,3.2)]; k.box('stone',(0,0,.1),(9.4,7,1.0),bev=.12); k.box('timber',(0,0,.72),(9.6,7.2,.3),bev=.05,grain=(1,0,0))
    for x in(-4.4,4.4):
        for y in(-3.2,3.2): k.beam('timber',(x,y,.6),(x,y,10.2),.75,.75,.09)
        k.beam('timber',(x,-3.9,9.8),(x,3.9,9.8),.7,.8,.08); k.box('trim',(x,.2,2.6),(.24,5.9,3.4),bev=.04,grain=(0,0,1)); k.beam('timber',(x,-3.2,4.5),(x,3.2,4.5),.4,.45,.05); k.beam('timber',(x,-3.0,8.0),(x,-1.0,9.7),.35,.35,.04)
    k.box('trim',(0,3.2,5.0),(8.4,.24,8.4),bev=.04,grain=(0,0,1)); [k.beam('timber',(-4.4,3.05,z),(4.4,3.05,z),.35,.4,.05) for z in(1.3,5,9)]; k.beam('timber',(-5,-3.2,10.2),(5,-3.2,10.2),.7,.8,.08); k.beam('timber',(-5,3.2,10.2),(5,3.2,10.2),.7,.8,.08)
    k.slope((-6.4,-5.4,9.9),(-6.4,0,13.4),(1,0,0),12.8,.35); k.slope((6.4,5.4,9.9),(6.4,0,13.4),(-1,0,0),12.8,.35); k.ridge((-6.4,0,13.5),(6.4,0,13.5)); [k.quad('trim',([(x,-3.4,10.4),(x,3.4,10.4),(x,.4,13),(x,-.4,13)] if x>0 else [(x,3.4,10.4),(x,-3.4,10.4),(x,-.4,13),(x,.4,13)]),.8) for x in(-4.5,4.5)]
    k.box('timber',(0,1.9,2.3),(6.8,1.6,.3),bev=.06); [k.box('timber',(x,1.9,1.5),(.35,1.4,1.4)) for x in(-3,3)]; cushion(k,-1.6,1.9,2.4,'cloth',1.5)
    for i,x in enumerate((1.2,1.9,2.6,3.3)): k.beam('timber',(x,2.7,.9),(x+.05,2.95,8.4-.5*(i%2)),.17,.17,0,.8); k.ring('foil',[(.03,8.3-.5*(i%2)),(.24,8.7-.5*(i%2)),(0,9.9-.5*(i%2))],4,(x+.05,2.95),1,[.7,1,1])
    k.beam('timber',(.8,2.8,6.4),(3.7,2.8,6.4),.2,.3,.03); k.beam('iron',(0,-1.5,9.6),(0,-1.5,8.6),.08,.08,0); lantern(k,0,-1.5,8.7,1.1); k.box('paper',(-2.6,2.98,6.3),(1.5,.05,2.0),(0,2,0)); k.box('paper',(-.9,2.98,6.6),(1.2,.05,1.6),(0,-3,0)); return k
def brazier():
    k=Kit('brazier'); [k.beam('iron',(COS(a)*1.15,SIN(a)*1.15,0),(COS(a)*.55,SIN(a)*.55,2.9),.2,.2,.03) for a in(.5,2.6,4.7)]; k.ring('iron',[(.62,1.3),(.74,1.36),(.62,1.46)],12,(0,0),1); k.ring('iron',[(0,2.4),(.7,2.45),(1.25,3.0),(1.45,3.7),(1.55,3.75),(1.5,3.9),(1.3,3.8),(1.1,3.2),(0,3.0)],16,(0,0),1,[.5,.6,.9,1,1,1,.7,.4,.3])
    [ball(k,'ember',.75*math.sqrt(i/9)*1.25*COS(i*2.4),.75*math.sqrt(i/9)*1.25*SIN(i*2.4),3.45+.2*(1-i/9),.3,.8,6) for i in range(10)]; [k.beam('timber',(COS(a)*1.0,SIN(a)*1.0,3.5),(-COS(a)*.2,-SIN(a)*.2,4.3),.24,.24,.03,.3) for a in(.3,1.9,3.3,5)]; return k
def notice():
    """standing gate rules board with small roof and papers"""
    k=Kit('notice'); [k.beam('timber',(x,0,-.4),(x,0,7.4),.5,.5,.07) for x in(-2.4,2.4)]; k.box('trim',(0,0,4.9),(4.6,.3,3.6),bev=.05,grain=(0,0,1)); [k.box('timber',(0,-.06,z),(5.2,.5,.35),bev=.05) for z in(3.0,6.8)]; k.slope((-3.4,-1.5,7.0),(-3.4,0,8.2),(1,0,0),6.8,.12,.25); k.slope((3.4,1.5,7.0),(3.4,0,8.2),(-1,0,0),6.8,.12,.25); k.tube('tile',[(-3.5,0,8.35),(3.5,0,8.35)],.32,8,1,True,1)
    for x,z,w,h,a in((-1.4,5.2,1.3,2.2,2),(.3,4.9,1.5,2.6,-2),(1.7,5.5,1.0,1.5,5)): k.box('paper',(x,-.2,z),(w,.05,h),(0,a,0)); [k.box('dark',(x,-.24,z+h*.32-i*.3),(w*.66,.02,.06),(0,a,0)) for i in range(int(h/.42))]
    return k
# ------------------------------------------------------------------ food and rest
def foodcart():
    """rolling noodle cart with roof, short curtains, pots, two lanterns and three stools"""
    k=Kit('foodcart'); k.box('trim',(0,0,2.7),(8.4,3.6,2.6),bev=.08,grain=(0,0,1)); [k.box('timber',(0,s*1.84,z),(8.6,.22,.4),bev=.05) for s in(-1,1) for z in(1.6,3.8)]; k.box('timber',(0,-.5,4.12),(9.4,4.8,.3),bev=.07,grain=(1,0,0))
    for x in(-4.1,4.1):
        for y in(-1.6,1.6): k.beam('timber',(x,y,1.3),(x,y,9.0),.38,.38,.05)
    [k.beam('timber',(-4.8,y,9.0),(4.8,y,9.0),.4,.45,.05) for y in(-1.6,1.6)]; k.slope((-5.4,-3.6,8.7),(-5.4,0,10.9),(1,0,0),10.8,.2,.28); k.slope((5.4,3.6,8.7),(5.4,0,10.9),(-1,0,0),10.8,.2,.28); k.tube('tile',[(-5.5,0,11.1),(5.5,0,11.1)],.4,8,1,True,1)
    for i in range(5): x=-3.4+1.7*i; q=[(x-.8,-1.86,8.8),(x+.8,-1.86,8.8),(x+.8,-1.95,6.9),(x-.8,-1.95,6.9)]; k.quad('cloth',q[::-1],1); k.quad('cloth',q,.8)
    for s in(-1,1):
        x=s*2.6; k.tube('timber',[(x+1.55*COS(a),-2.1,1.55+1.55*SIN(a)) for a in[2*math.pi*i/14 for i in range(15)]],.17,6,.85,False,2); k.tube('timber',[(x+1.55*COS(a),2.1,1.55+1.55*SIN(a)) for a in[2*math.pi*i/14 for i in range(15)]],.17,6,.85,False,2)
        for y in(-2.1,2.1): [k.beam('timber',(x-1.45*COS(a),y,1.55-1.45*SIN(a)),(x+1.45*COS(a),y,1.55+1.45*SIN(a)),.13,.13,0) for a in(.3,1.35,2.4)]; k.disc('iron',(x,y,1.55),(0,1,0),.32,.5,8)
        lantern(k,s*4.9,-2.2,8.3,1.0,'lred'); k.beam('iron',(s*4.9,-2.2,8.9),(s*4.9,-2.2,8.3),.07,.07,0)
    for x,r in((-2.2,1.0),(.2,.85)): k.ring('iron',[(0,4.3),(r*.9,4.3),(r,4.7),(r,5.5),(r*1.08,5.55),(r*.92,5.6),(r*.85,5.3),(0,5.3)],16,(x,.4),1,[.6,.7,1,1,1,1,.5,.5]); k.disc('straw',(x,.4,5.36),(0,0,1),r*.86,.03,14,.8)
    [bowl(k,x,-1.9,4.28,.5) for x in(-3.2,-1.1,1.0,3.0)]; [bowl(k,3.1,.7,4.28+i*.24,.5) for i in range(4)]; jar(k,2.0,1.0,4.28,.36,.9,'foil',False); [stool(k,x,-4.4,0) for x in(-2.7,0,2.7)]; return k
def teahouse():
    """red parasol, two benches with red cloth, small table with a tea set"""
    k=Kit('teaseat'); k.disc('stone',(0,.9,.35),(0,0,1),1.2,.7,14); k.tube('timber',[(0,.9,.4),(0,.9,10.4)],.17,8); R=5.6; n=18
    for i in range(n):
        a,b=[2*math.pi*(i+q)/n for q in(0,1)]; p=lambda t,r,z:V((r*COS(t),.9+r*SIN(t),z)); m='trimcloth' if i%6 else 'trimcloth'; q=[p(a,R,8.1),p(b,R,8.1),p(0,0,10.2)]; k.poly(m,q,[(0,0)]*3,[.9,.9,1]); k.poly(m,q[::-1],[(0,0)]*3,.6); k.beam('timber',p(a,R*.98,8.0),p(a,.2,10.0),.09,.12,0,.8)
    k.ring('cloth2',[(R*.6,9.03),(R*.68,8.94),(R*.62,9.06)],n,(0,.9),1); k.ring('timber',[(.35,9.9),(.4,10.3),(0,10.7)],8,(0,.9),1)
    for s,r in((-1,90),(1,90)): k.box('timber',(s*3.5,0,1.75),(1.9,6,.26),bev=.06); k.box('trimcloth',(s*3.5,0,1.93),(2.0,4.8,.12),bev=.04); [k.box('trimcloth',(s*3.5+o,0,1.55),(.07,4.8,.75)) for o in(-1.0,1.0)]; [k.box('timber',(s*3.5,y,.85),(1.6,.3,1.7),bev=.04) for y in(-2.5,2.5)]
    k.box('timber',(0,-1.6,1.5),(2.6,1.7,.22),bev=.06); [k.box('timber',(x,y-1.6,.75),(.22,.22,1.5)) for x in(-1.05,1.05) for y in(-.6,.6)]; k.ring('iron',[(0,1.62),(.32,1.65),(.42,1.95),(.3,2.25),(0,2.32)],10,(-.5,-1.6),1,[.6,.8,1,1,1]); k.tube('iron',[(-.12,-1.6,1.95),(.14,-1.6,2.2)],.07,5); [k.ring('cloth2',[(0,1.62),(.14,1.63),(.2,1.95),(.16,1.95),(.1,1.7),(0,1.7)],8,(x,y-1.6),1,[.6,.8,1,1,.6,.6]) for x,y in((.5,.35),(.8,-.3))]; return k
# ------------------------------------------------------------------ work and yards
def woodpile():
    k=Kit('woodpile'); random.seed(4)
    for r in range(4):
        for i in range(8-(r%2)): x=-3.2+.92*i+(.46 if r%2 else 0); rr=U(.38,.47); L=U(2.5,2.8); k.tube('timber',[(x,-L/2,.48+r*.8),(x,L/2,.48+r*.8)],rr,7,U(.75,1),True,1)
    [k.beam('timber',(s*4.0,y,-.3),(s*4.0,y,5.2-.5*(y>0)),.35,.35,.05) for s in(-1,1) for y in(-1.2,1.2)]; k.slope((-4.8,-2.4,4.7),(-4.8,1.9,5.9),(1,0,0),9.6,.1,.22); k.ring('timber',[(0,-.2),(1.15,-.2),(1.05,.4),(1.05,1.5),(0,1.52)],12,(6.6,-1.0),1,[.5,.6,.9,1,.95]); k.beam('timber',(6.7,-1.0,1.5),(8.1,-1.3,3.5),.16,.22,.03,.8); k.box('iron',(6.75,-1.0,1.72),(.9,.16,.62),(0,-35,0),.04)
    for i in range(5): a=U(0,6.28); k.beam('timber',(6.6+COS(a)*1.9,-1+SIN(a)*1.6,.2),(6.6+COS(a)*1.9+U(-.7,.7),-1+SIN(a)*1.6+U(-.7,.7),.3),.4,.36,.04)
    return k
def garden():
    """vegetable bed with wooden edge: cabbages, leeks, radish tops, bean poles"""
    k=Kit('garden'); random.seed(7); [k.box('timber',(0,s*3.0,.35),(11,.3,1.0),bev=.05) for s in(-1,1)]; [k.box('timber',(s*5.4,0,.35),(.3,5.8,1.0),bev=.05) for s in(-1,1)]; k.box('soil',(0,0,.32),(10.6,5.8,.7),bev=0,skip='z'); [k.box('soil',(x,0,.72),(1.3,5.4,.4),(0,0,0),.18,U(.8,1)) for x in(-4.2,-2.1,0,2.1,4.2)]
    for y in(-2.1,-.7,.7,2.1):
        for r,m in((.62,'veg'),(.42,'vegl')): k.ring(m,[(r*.5,.85),(r*1.08,1.0+(.62-r)*.8),(r*1.0,1.5),(r*.3,1.62)] if r>.5 else [(r*.7,.95),(r,1.5),(r*.6,1.85),(0,1.95)],9,(-4.2+U(-.1,.1),y),1,[.5,.8,1,.9])
    for i in range(12): y=-2.4+.44*i; [k.beam('veg',(-2.1+U(-.15,.15),y,.8),(-2.1+U(-.5,.5),y+U(-.3,.3),U(1.9,2.7)),.1,.16,0,U(.75,1)) for _ in(0,1,2)]
    for i in range(7): y=-2.4+.8*i; k.ring('cloth2',[(.2,.85),(.26,1.05),(.12,1.16)],7,(0,y),1); [k.beam('veg',(0,y,1.1),(COS(a)*.62,y+SIN(a)*.62,U(1.7,2.0)),.09,.26,0,U(.8,1)) for a in[U(0,6) for _ in range(5)]]
    for x in(2.1,4.2):
        for y in(-2,0,2): [k.beam('bamboo',(x+q,y,.7),(x-q*.2,y,6.0),.12,.12,0) for q in(-.55,.55)]; [ball(k,'veg',x+U(-.4,.4),y+U(-.35,.35),z,U(.36,.55),.7,7) for z in(1.6,2.3,3.0,3.7,4.4)]; [ball(k,'fruit_a',x+U(-.6,.6),y+U(-.6,.6),z,.17,1,6) for z in(1.8,2.6,3.4)]
        k.beam('bamboo',(x,-2.5,5.7),(x,2.5,5.7),.11,.11,0)
    return k
def fishrack():
    k=Kit('fishrack')
    for s in(-1,1): k.beam('bamboo',(s*3.8,-1.3,-.2),(s*3.8,.1,6.4),.24,.24,0); k.beam('bamboo',(s*3.8,1.3,-.2),(s*3.8,-.1,6.4),.24,.24,0)
    for z in(6.1,3.9): k.beam('bamboo',(-4.6,0,z),(4.6,0,z),.2,.2,0)
    for z in(6.1,3.9):
        for i in range(8):
            x=-3.4+.97*i; L=U(1.2,1.55); k.tube('foil',[(x,0,z-.25),(x,0,z-.25-L*.25),(x,0,z-.25-L*.6),(x,0,z-.25-L*.92)],[.08,.2,.17,.04],6,[.8,1,1,.8]); k.poly('foil',[V((x-.22,0,z-.3-L)),V((x+.22,0,z-.3-L)),V((x,0,z-.2-L*.85))],[(0,0)]*3,.9); k.poly('foil',[V((x+.22,0,z-.3-L)),V((x-.22,0,z-.3-L)),V((x,0,z-.2-L*.85))],[(0,0)]*3,.9); k.beam('rope',(x,0,z),(x,0,z-.3),.05,.05,0)
    basket(k,-1.9,-2.2,0,1.0,.8,'foil'); return k
def jars(): k=Kit('jars'); jar(k,0,0,0,1.25,2.7); jar(k,2.3,-.5,0,.95,2.0); jar(k,1.2,-1.9,0,.7,1.4,'bronze'); jar(k,-1.7,-1.3,0,.75,1.7,'bronze',False); k.box('timber',(.4,-.4,.02),(5.6,4.2,.16),bev=.03); return k
def market():
    """sacks and baskets with produce on a straw mat"""
    k=Kit('market'); k.box('straw',(0,0,.05),(8,5,.1)); sack(k,-2.7,1.2,.1,1.15,'fruit_b'); sack(k,-.6,1.4,.1,1.05); sack(k,1.4,1.2,.1,1.1,'veg'); basket(k,-2.6,-1.0,.1,.95,.8,'fruit_a'); basket(k,-.5,-1.1,.1,.9,.75,'fruit_c'); basket(k,1.5,-1.2,.1,.95,.8,'fruit_b'); basket(k,3.2,.2,.1,.75,1.2,'veg'); return k
def workbench():
    """carpenter's yard: trestles with a half-sawn beam, planks against a rail, tools, shavings"""
    k=Kit('workbench')
    for x in(-2.6,2.6): [k.beam('timber',(x+s*.2,y,0),(x-s*.1,y*.25,2.5),.28,.28,.03) for s in(-1,1) for y in(-1.2,1.2)]; k.beam('timber',(x,-1.1,2.6),(x,1.1,2.6),.4,.4,.05)
    k.beam('timber',(-5,0,3.1),(4.6,0,3.1),.8,.7,.05,1.15); k.box('foil',(1.0,-.1,3.6),(.07,2.6,.8),(12,0,0)); k.box('timber',(1.0,-1.6,3.95),(.22,.7,.55),(12,0,0),.06)
    for i in range(6): k.box('timber',(-4.4+i*.95,3.2+.05*i,3.1),(.85,.18,6.6-.4*(i%3)),(-14,U(-2,2),0),.03,U(.85,1.2))
    k.beam('timber',(-5.4,3.9,4.6),(2.6,3.9,4.6),.3,.3,.04); [k.beam('timber',(x,4.0,0),(x,3.9,4.7),.35,.35,.04) for x in(-5.2,2.4)]
    [k.tube('straw',[(U(-2,2.6),U(-2.6,-.8),.08),(U(-2,2.6),U(-2.6,-.8),.1)],.06,4) for _ in range(9)]; k.box('timber',(4.6,-2.2,.7),(2.0,1.2,1.3),(0,0,18),.06); k.beam('timber',(4.3,-2.2,1.45),(5.4,-2.0,1.5),.13,.13,0); k.box('iron',(5.4,-2.0,1.55),(.3,.8,.3),(0,0,10),.04); return k
def washing():
    k=Kit('washing'); k.ring('timber',[(0,0),(1.7,0),(1.9,1.5),(1.72,1.5),(1.55,.3),(0,.3)],18,(0,0),1,[.5,.7,1,1,.5,.4]); [k.ring('rope',[(1.7+.133*z,z),(1.8+.133*z,z+.08),(1.71+.133*z,z+.2)],18,(0,0),1) for z in(.35,1.1)]; k.disc('pane',(0,0,1.1),(0,0,1),1.7,.05,18); k.box('timber',(.6,.5,1.6),(1.3,.16,2.3),(-28,0,12),.03); [k.box('timber',(.6,.42-.0+.15*i*.5,1.1+i*.3),(1.0,.1,.1),(-28,0,12)) for i in range(5)]
    [ball(k,'cloth2',x,y,1.18,r,.5,8) for x,y,r in((-.7,-.4,.5),(-.2,-.9,.4),(-1.0,.4,.38))]; bucket(k,2.9,-.8,0); basket(k,-2.9,.3,0,1.05,.9); [k.box(m,(-2.9+x,.3+y,1.0+z),(1.1,.9,.35),(U(-12,12),U(-12,12),U(0,90)),.12) for m,x,y,z in(('cloth',-.2,0,0),('cloth2',.2,.1,.22),('trimcloth',0,-.1,.42))]; stool(k,1.6,-2.8,-.6); return k
def smith():
    """blade grinder and anvil corner for the weapon shop"""
    k=Kit('smith'); k.ring('timber',[(0,-.2),(1.1,-.2),(1.0,1.7),(0,1.72)],12,(0,0),1,[.5,.6,1,.9]); [k.ring('iron',[(1.06-.02*i,.3+i),(1.14,.36+i),(1.05,.5+i)],12,(0,0),1) for i in(0,1)]; k.box('iron',(0,0,1.95),(1.1,.8,.45),bev=.06); k.box('iron',(0,0,2.4),(.7,.5,.6),bev=.06); k.box('iron',(0,0,2.9),(2.0,.95,.5),bev=.08); k.tube('iron',[(1.0,0,2.95),(1.9,0,3.02)],[.36,.06],8); k.beam('timber',(-.3,-.2,3.25),(.9,-1.2,3.3),.14,.14,0); k.box('iron',(-.35,-.15,3.35),(.4,.85,.4),(0,0,40),.05)
    k.box('timber',(4.2,0,1.2),(2.4,1.5,.3),bev=.05); [k.beam('timber',(4.2+x,y,0),(4.2+x*.9,y*.8,1.9),.25,.25,.03) for x in(-1.1,1.1) for y in(-.7,.7)]; k.disc('stone',(4.2,0,2.2),(0,1,0),1.1,.55,18); k.beam('iron',(4.2,-.9,2.2),(4.2,.9,2.2),.16,.16,0); bucket(k,1.9,1.9,0,.8,1.3)
    [k.beam('timber',(x,3.0,0),(x,3.0,5.4),.35,.35,.05) for x in(-1.4,5.4)]; [k.beam('timber',(-1.8,3.0,z),(5.8,3.0,z),.28,.34,.04) for z in(2.0,4.7)]
    for i in range(6): x=-.7+1.08*i; k.box('foil',(x,2.72,3.4),(.3,.07,3.4),(-4,0,0),.02); k.box('iron',(x,2.7,1.75),(.62,.24,.14)); k.box('cloth',(x,2.68,1.2),(.2,.2,1.0),bev=.04)
    return k
def shrine():
    """small roadside shrine: stone base, wooden cabinet, offerings, paper strips"""
    k=Kit('shrine'); k.box('stone',(0,0,.5),(4.6,4.2,1.4),bev=.18); k.box('stone',(0,0,1.5),(3.6,3.2,.8),bev=.14); k.box('trim',(0,.4,3.4),(2.8,2.2,3.0),bev=.06,grain=(0,0,1)); [k.box('timber',(s*1.05,-.78,3.4),(.7,.12,2.6),bev=.03) for s in(-1,1)]; k.box('dark',(0,-.72,3.4),(1.3,.06,2.4)); ball(k,'bronze',0,-.85,2.7,.34,1.1); k.slope((-2.4,-2.0,4.9),(-2.4,.4,6.4),(1,0,0),4.8,.2,.25); k.slope((2.4,2.7,4.9),(2.4,.4,6.4),(-1,0,0),4.8,.2,.25); k.tube('tile',[(-2.5,.4,6.6),(2.5,.4,6.6)],.34,8,1,True,1)
    k.tube('rope',[(-1.6,-1.0,4.7),(-.8,-1.05,4.45),(0,-1.08,4.4),(.8,-1.05,4.45),(1.6,-1.0,4.7)],.13,6); [(k.box('cloth2',(x,-1.1,4.1),(.26,.04,.5),(0,8,0)),k.box('cloth2',(x+.08,-1.1,3.7),(.26,.04,.45),(0,-10,0))) for x in(-1.1,-.35,.4,1.15)]; bowl(k,-.9,-1.2,1.9,.4); [ball(k,'fruit_b',-.9+x,-1.2+y,2.35,.2) for x,y in((-.15,0),(.15,.05),(0,-.15))]; jar(k,1.0,-1.2,1.9,.26,.7,'cloth2',False); [k.beam('veg',(1.0,-1.2,2.5),(1.0+x,-1.2+y,3.5),.06,.12,0) for x,y in((-.3,.1),(.05,-.2),(.35,.1))]; [ball(k,'bloomr',1.0+x,-1.2+y,3.5,.17) for x,y in((-.3,.1),(.05,-.2),(.35,.1))]; return k
def basin():
    """stone water basin with a bamboo spout and ladle"""
    k=Kit('basin'); k.ring('stone',[(0,-.2),(1.6,-.2),(1.85,.7),(1.7,1.7),(1.45,1.72),(1.2,1.1),(0,1.0)],14,(0,0),1,[.6,.7,1,1,1,.5,.4]); k.disc('pane',(0,0,1.45),(0,0,1),1.38,.04,14); k.beam('bamboo',(-.2,2.5,-.2),(-.2,2.5,3.6),.42,.42,.1); k.tube('bamboo',[(-.2,2.7,3.1),(-.2,.5,2.75)],.2,8); k.tube('bamboo',[(-1.7,-.3,1.82),(1.7,.2,1.82)],.09,6); k.tube('bamboo',[(-.6,-.5,1.98),(1.5,-.9,2.02)],.06,5); k.ring('timber',[(0,1.8),(.28,1.8),(.32,2.15),(.26,2.15),(0,1.95)],9,(-.75,-.47),1); [k.box('stone',(x,y,.1),(U(1,1.6),U(.9,1.4),.6),(0,0,U(0,90)),.2,U(.8,1)) for x,y in((2.3,.6),(2.0,-1.4),(-2.2,1.0),(-1.9,-1.5))]; return k
def bamboofence():
    """8 wide woven bamboo screen, ends match the next piece"""
    k=Kit('bamboofence'); random.seed(9); [k.beam('timber',(x,0,-.6),(x,0,5.8),.4,.4,.06) for x in(-4,)]
    for i in range(17): x=-3.6+.47*i; k.tube('bamboo',[(x,.02*(i%2),-.1),(x,.02*(i%2),5.1+U(-.12,.12))],.2,6,U(.82,1.05),True,1)
    [k.beam('bamboo',(-4.1,y,z),(4.1,y,z),.2,.2,0) for z in(1.0,2.9,4.6) for y in(-.26,.26)]; [k.box('rope',(x,0,z),(.18,.75,.3)) for x in(-3.1,-1.2,.7,2.6) for z in(1.0,2.9,4.6)]; return k
def planter(): k=Kit('planter'); random.seed(3); k.box('timber',(0,0,.8),(5.6,1.8,1.6),bev=.08); [k.box('timber',(x,-.95,.8),(.3,.16,1.6),bev=.03,col=.8) for x in(-2.4,0,2.4)]; k.box('soil',(0,0,1.62),(5.2,1.4,.1)); [ball(k,'veg',-2.2+.55*i,U(-.3,.3),1.95+U(-.1,.15),U(.42,.58),.8,7) for i in range(9)]; [ball(k,random.choice(('bloomr','cloth2','fruit_b')),U(-2.4,2.4),U(-.6,.5),2.45+U(-.15,.2),.17,1,6) for _ in range(16)]; return k
def clutter(): k=Kit('clutter'); k.beam('timber',(-1.6,.5,0),(-1.2,1.1,5.2),.13,.13,0); k.ring('straw',[(.5,0),(.34,.9),(.12,1.4)],8,(-1.6,.5),1); k.beam('timber',(-.3,.4,0),(-.2,1.2,8.4),.22,.3,.03); k.beam('timber',(1.2,.4,0),(1.3,1.2,8.4),.22,.3,.03); [k.beam('timber',(-.28,.44+.1*i,.8+i*1.05),(1.24,.44+.1*i,.8+i*1.05),.16,.2,0) for i in range(8)]; bucket(k,2.6,-.2,0); jar(k,-3.0,.4,0,.7,1.5); basket(k,3.9,.7,0,.8,.8,'fruit_c'); return k
def toys(): k=Kit('toys'); ball(k,'trimcloth',0,0,.55,.55,1,12); k.ring('cloth2',[(.5,.42),(.565,.55),(.5,.68)],12,(0,0),1); k.tube('bamboo',[(1.8+1.0*COS(a),.6,1.05+1.0*SIN(a)) for a in[2*math.pi*i/16 for i in range(17)]],.07,5,1,False,1); k.beam('bamboo',(-1.8,.5,0),(-1.8,.5,3.6),.1,.1,0); [k.poly(m,q,[(0,0)]*3,1) for j in range(4) for m in(('trimcloth','cloth','fruit_b','cloth2')[j],) for q in([V((-1.8,.4,3.5)),V((-1.8+COS(j*1.571)*.85,.4,3.5+SIN(j*1.571)*.85)),V((-1.8+COS(j*1.571+.7)*.5,.28,3.5+SIN(j*1.571+.7)*.5))],[V((-1.8+COS(j*1.571+.7)*.5,.28,3.5+SIN(j*1.571+.7)*.5)),V((-1.8+COS(j*1.571)*.85,.4,3.5+SIN(j*1.571)*.85)),V((-1.8,.4,3.5))])]; return k
# ------------------------------------------------------------------ animals
def cat_sit():
    k=Kit('cat_sit'); m='fur'; k.tube(m,[(0,.35,.3),(0,.2,.7),(0,-.05,1.15),(0,-.2,1.45)],[.42,.46,.34,.22],10); k.tube(m,[(0,.35,.02),(0,.35,.35)],[.46,.44],10); ball(k,m,0,-.35,1.72,.36,.92,10); k.tube(m,[(0,-.62,1.62),(0,-.76,1.6)],[.18,.1],7)
    [k.poly(m,q,[(0,0)]*3,1) for s in(-1,1) for q in([V((s*.32,-.32,1.9)),V((s*.08,-.32,2.0)),V((s*.27,-.3,2.32))],[V((s*.08,-.32,2.0)),V((s*.32,-.32,1.9)),V((s*.27,-.3,2.32))],[V((s*.32,-.2,1.88)),V((s*.27,-.3,2.32)),V((s*.08,-.2,1.98))],[V((s*.27,-.3,2.32)),V((s*.32,-.2,1.88)),V((s*.08,-.2,1.98))])]
    [k.tube(m,[(s*.17,-.35,1.0),(s*.17,-.45,.1),(s*.17,-.62,.06)],[.13,.1,.09],6) for s in(-1,1)]; k.tube(m,[(.3,.6,.12),(.75,.3,.12),(.7,-.2,.12),(.4,-.45,.12)],[.12,.12,.1,.07],6); [ball(k,'dark',s*.14,-.67,1.78,.055,1.2,6) for s in(-1,1)]; return k
def cat_sleep():
    k=Kit('cat_sleep'); m='fur'; k.tube(m,[(.75*COS(a),.55*SIN(a),.34) for a in[.4+i*.52 for i in range(9)]],[.2,.32,.38,.4,.4,.38,.34,.28,.2],9); ball(k,m,.72,-.05,.4,.33,.85,10); [k.poly(m,q,[(0,0)]*3,1) for s in(-1,1) for a,b,c in(((.72+s*.28,-.05,.55),(.72+s*.06,-.05,.66),(.72+s*.24,-.03,.92)),) for q in([V(a),V(b),V(c)],[V(b),V(a),V(c)])]; k.tube(m,[(.2,-.62,.14),(.7,-.5,.12),(1.05,-.2,.12)],[.12,.1,.06],6); return k
def bird():
    k=Kit('bird'); m='fur'; k.tube(m,[(0,.32,.3),(0,.12,.32),(0,-.1,.36),(0,-.24,.44)],[.07,.17,.18,.1],8); ball(k,m,0,-.27,.56,.13,1,8); k.tube('bronze',[(0,-.38,.55),(0,-.5,.53)],[.035,.01],5); k.poly(m,[V((-.08,.3,.33)),V((.08,.3,.33)),V((.1,.68,.36)),V((-.1,.68,.36))],[(0,0)]*4,.8); k.poly(m,[V((.08,.3,.33)),V((-.08,.3,.33)),V((-.1,.68,.36)),V((.1,.68,.36))],[(0,0)]*4,.8); [k.beam('iron',(s*.05,-.02,.2),(s*.05,-.04,0),.02,.02,0) for s in(-1,1)]; return k
G=dict(guardhut=guardhut,brazier=brazier,notice=notice,foodcart=foodcart,teaseat=teahouse,woodpile=woodpile,garden=garden,fishrack=fishrack,jars=jars,market=market,workbench=workbench,washing=washing,smith=smith,shrine=shrine,basin=basin,bamboofence=bamboofence,planter=planter,clutter=clutter,toys=toys,cat_sit=cat_sit,cat_sleep=cat_sleep,bird=bird); ALL.update(G)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    def flat(m,c,r=.9,em=0): q=bpy.data.materials.new('M_'+m); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; M[m]=q; TILE.setdefault(m,8); (b.inputs['Emission Color'].__setattr__('default_value',(*c,1)),b.inputs['Emission Strength'].__setattr__('default_value',em)) if em else None
    for m,c in(('bamboo',(.42,.38,.16)),('straw',(.5,.37,.17)),('fur',(.32,.2,.11)),('veg',(.10,.24,.05)),('vegl',(.25,.42,.12)),('soil',(.09,.055,.03)),('bloomr',(.55,.05,.08))): flat(m,c)
    flat('ember',(1,.25,.03),.9,4); flat('lred',(.6,.05,.03),.8,.6)
    for m in('linen','linen2','ochre'): M[m]=M['timber'].copy(); M[m].name='M_'+m
    for m,c in(('cloth',(.10,.16,.33)),('cloth2',(.72,.66,.54)),('trimcloth',(.42,.05,.05)),('fruit_a',(.6,.06,.03)),('fruit_b',(.75,.33,.04)),('fruit_c',(.35,.5,.08)),('rope',(.42,.31,.17))): flat(m,c)
    names=[n for n in a[1].split(',')] if len(a)>1 else list(G); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if a[0]=='export':
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_life.json','w')); export(obs,D_+'/lifekit.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),tile=(.66,.36,.25),stone=(.8,.78,.74)))
        rows=[('guardhut','foodcart','teaseat','notice','brazier','shrine'),('garden','woodpile','workbench','smith','fishrack'),('market','washing','jars','basin','bamboofence','planter','clutter'),('toys','cat_sit','cat_sleep','bird')]
        for i,row in enumerate(rows):
            x=0; w=[]
            for n in row:
                if n not in R: continue
                lo=min(v.co.x for o in R[n] for v in o.data.vertices); hi=max(v.co.x for o in R[n] for v in o.data.vertices); g=.6 if i==3 else 3
                for o in R[n]: o.location=(x-lo,i*400,0)
                x+=hi-lo+g
            if x: h=x*.30; preview(D_+f'/chk_life_{i}.jpg',(x/2,i*400-x*.74,h+(1 if i==3 else 3)),(x/2,i*400,1 if i==3 else 4),30,(1700,640))
