"""The player's own sword and scabbard, only for the film (x_ pieces are never exported). x runs along the blade, 0 = guard."""
from c2b import *
ICE=(.62,.80,1.); STEEL=(.20,.36,.66); NAVY=(.03,.06,.15); WHITE=(.95,.98,1.)
def sword_meshes(M):
    M["x_blade"]=extrude([(0,-.017),(.55,-.028),(.92,-.006),(1.0,.026),(.90,.030),(.5,.006),(0,.020)],-.006,.006,.002,g=Geo("solid")); M["x_grip"]=extrude([(-.27,-.021),(0,-.021),(0,.021),(-.27,.021)],-.018,.018,.005); M["x_guard"]=extrude([(-.014,-.055),(.014,-.055),(.014,.055),(-.014,.055)],-.046,.046,.005)
    M["x_wrap"]=extrude([(-.012,-.024),(.012,-.024),(.012,.024),(-.012,.024)],-.021,.021,.003); M["x_case"]=extrude([(0,-.034),(.55,-.044),(1.0,-.018),(1.03,.038),(.5,.024),(0,.032)],-.024,.024,.008); M["x_mouth"]=extrude([(-.01,-.040),(.05,-.040),(.05,.038),(-.01,.038)],-.030,.030,.004); return M
class Sword:
    def __init__(s,pl):
        s.o={}; m=rkit.m_solid()
        def add(k,src,c,x=0): o=inst(pl.proto["x_"+src],k,m,True); P(o,cr=c[0],cg=c[1],cb=c[2],a=1); s.o[k]=(o,x)
        add("blade","blade",(.62,.68,.78)); add("grip","grip",(.05,.06,.11)); add("guard","guard",(.45,.30,.10)); [add("wrap%d"%i,"wrap",(.52,.46,.36),-.05-.05*i) for i in range(5)]
        s.c={}
        for k,src,c in(("case","case",(.045,.05,.10)),("mouth","mouth",(.45,.30,.10))): o=inst(pl.proto["x_"+src],k,m,True); P(o,cr=c[0],cg=c[1],cb=c[2],a=1); s.c[k]=o
    def put(s,M,v=True,blade=True):
        for k,(o,x) in s.o.items(): o.matrix_world=M@Matrix.Translation((x,0,0)); show(o,v and (blade or k!="blade"))
    def case(s,M,v=True):
        for o in s.c.values(): o.matrix_world=M; show(o,v)
def along(p,d,roll=0): return Matrix.Translation(Vector(p))@Vector(d).to_track_quat("X","Z").to_matrix().to_4x4()@Matrix.Rotation(math.radians(roll),4,"X")
def in_hand(fig,n="R",up=20,side=0):
    """sword held in a fist; up = degrees that the point stands above the line of the arm at a right angle"""
    M=fig.M["arm"+n]; return M@Matrix.Translation(((-.3 if n=="R" else .3)*U,-.02,-1.40*U))@Matrix.Rotation(math.radians(side),4,"Z")@Matrix.Rotation(math.radians(-90),4,"Z")@Matrix.Rotation(math.radians(-up),4,"Y")@Matrix.Translation((.10,0,0))
def hang(fig,pose,target,yaw,both=True):
    """pose so that the fists lie on target"""
    fig.pose(pose,(0,0,0),yaw,ground=False); q=(fig.fist["L"]+fig.fist["R"])/2 if both else fig.fist["R"]; fig.pose(pose,tuple(Vector(target)-q),yaw,ground=False)
