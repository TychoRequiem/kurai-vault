"""Shared pieces of the new look: dust, blows, rings, wind strokes, R6 poses."""
from leafstage import *
from c2a import path,many,flow,fan
DUST=(.64,.48,.31); DUST_D=(.36,.27,.18); GOLD=(1.,.60,.17); AMB=(1.,.36,.035); EMBER=(.70,.11,.012)
def dust(name,t,n,pos,r,speed=(3.6,5.2),size=1.5,life=(.70,1.05),seed=5,a=.70,**k):
    return roll(name,t,n,pos,r,size=size,speed=speed,life=life,seed=seed,a=a)
def roll(name,t,n,pos,r,size=1.7,speed=(3.6,5.2),life=(.75,1.10),c0=(.95,.78,.54),c1=(.74,.60,.43),c2=(.52,.44,.35),seed=5,a=.72,drag=5,rise=.03):
    """few big low rolls of dust that slide outwards and thin out (sheet roll, 4x4)"""
    return Emit(name,"roll",t,n,(pos[0],pos[1],pos[2]+size*.26),ring=r,rise=rise,speed=speed,acc=(0,0,.10),drag=drag,life=life,size=[(0,size*.55),(.22,size*.95),(1,size*1.25)],color=[(0,c0),(.3,c1),(1,c2)],a=[(0,a),(.35,a),(1,0)],grid=(4,4),flip="life",rot=(-5,5),spin=(-6,6),seed=seed+n)
def plume(name,t,n,pos,box=(.4,.4,.2),dir=(0,0,1),spread=30,speed=(.6,1.6),size=.9,life=(.50,.80),c0=(.95,.78,.54),c2=(.52,.44,.35),seed=3,a=.62,drag=3,acc=(0,0,.15)):
    return Emit(name,"roll",t,n,(pos[0],pos[1],pos[2]+size*.20),box=box,dir=dir,spread=spread,speed=speed,acc=acc,drag=drag,life=life,size=[(0,size*.55),(.3,size),(1,size*1.35)],color=[(0,c0),(.35,(.74,.60,.43)),(1,c2)],a=[(0,a),(.4,a),(1,0)],grid=(4,4),flip="life",rot=(-10,10),spin=(-10,10),seed=seed)
def blow(name,t,pos,size=1.3,cols=(GOLD,AMB,EMBER),life=.20,rot=20): return Emit(name,"flash",t,1,pos,spread=0,speed=(0,0),acc=(0,0,0),life=(life,life),size=[(0,size*.42),(.3,size*.9),(1,size)],color=[(0,cols[0]),(.5,cols[1]),(1,cols[2])],grid=(2,2),flip="life",rot=(rot,rot))
def bits(name,t,n,pos,box=(.6,.6,.2),dir=(0,0,1),spread=50,speed=(2.,4.5),size=.20,life=(.45,.8),cols=((.62,.44,.26),(.42,.29,.17)),acc=(0,0,-13),seed=6,drag=0.): return Emit(name,"flake",t,n,pos,box=box,dir=dir,spread=spread,speed=speed,acc=acc,drag=drag,life=life,size=[(0,size),(.7,size*.8),(1,size*.1)],color=[(0,cols[0]),(1,cols[1])],grid=(2,2),spin=(-320,320),seed=seed)
def ringband(r0,r1,z0,z1,rep,n=44,cells=(1,4)):
    P=[];Q=[]
    for k in range(2): r=lerp(r0,r1,k); P.append([(r*math.cos(TAU*i/n),r*math.sin(TAU*i/n),lerp(z0,z1,k)) for i in range(n+1)]); Q.append([(rep*i/n,k) for i in range(n+1)])
    return Geo(cells=cells).add(*grid(P,Q))
def arc(r,a0,a1,w,z=0.,tilt=0.,n=30,plane="xy",cells=(1,4),bow=0.,wt=None):
    """stroke along a circle; u 0 tail .. 1 head; the bright edge (v 1) lies outside. half width w"""
    def pt(t,k=1.): a=math.radians(lerp(a0,a1,t)); c,s=math.cos(a)*r*k,math.sin(a)*r*k; return Vector((c,s,z+bow*math.sin(PI*t))) if plane=="xy" else Vector((c,z,s))
    def sd(t): a=math.radians(lerp(a0,a1,t)); q=(wt(t) if wt else 1)*w; c,s=math.cos(a)*q,math.sin(a)*q; return Vector((c*math.cos(math.radians(tilt)),s*math.cos(math.radians(tilt)),q*math.sin(math.radians(tilt)))) if plane=="xy" else Vector((c,0,s))
    return ribbon(pt,sd,n,2,cells=cells)
def strip(L,w,bow=0.,n=20,cells=(1,4),cross=False,axis="xz",back=False):
    """straight stroke along x, u 1 at +x; cross = two strips at right angles, seen from every side"""
    g=ribbon(lambda t:(L*(t-(1. if back else .5)),0,bow*4*t*(1-t)),lambda t:(0,0,w) if axis=="xz" else (0,w,0),n,2,cells=cells)
    if cross: ribbon(lambda t:(L*(t-(1. if back else .5)),0,bow*4*t*(1-t)),lambda t:(0,w,0),n,2,g=g)
    return g
def lamp(s,name,col,size=.5): L=bpy.data.lights.new(name,"POINT"); L.color=col; L.shadow_soft_size=size; L.energy=0; o=bpy.data.objects.new(name,L); s.collection.objects.link(o); return L,o
# ---------------------------------------------------------------- R6 poses
KICK6=dict(root=(-16,0,-8),torso=(-4,0,-14),head=(12,0,18),armL=(-52,-14,0),armR=(44,24,0),legL=(16,-3,0),legR=(-84,3,0))
STEP6=dict(root=(12,0,0),torso=(12,0,-8),head=(-18,0,6),armL=(-50,-10,0),armR=(44,10,0),legL=(-62,-3,0),legR=(26,3,0))
CROUCH6=dict(root=(16,0,0),torso=(34,0,0),head=(-34,0,0),armL=(34,-14,0),armR=(34,14,0),legL=(-46,-8,0),legR=(18,8,0))
AXE6=dict(root=(-18,0,-6),torso=(10,0,-8),head=(30,0,8),armL=(-150,-26,0),armR=(-146,30,0),legL=(-14,-8,0),legR=(-128,4,0))
STAMP6=dict(root=(10,0,0),torso=(26,0,0),head=(-4,0,0),armL=(48,-46,0),armR=(48,46,0),legL=(-30,-12,0),legR=(10,12,0))
LOOKUP6=dict(GUARD6,torso=(-12,0,-14),head=(-34,0,10),armL=(-50,-10,0),armR=(-40,14,0))
COVER6=dict(root=(4,0,0),torso=(4,0,0),head=(-14,0,0),armL=(-158,0,-18),armR=(-158,0,18),legL=(-26,-8,0),legR=(20,8,0))
SQUASH6=dict(root=(20,0,0),torso=(56,0,0),head=(26,0,0),armL=(-96,-40,0),armR=(-96,40,0),legL=(-76,-20,0),legR=(-60,20,0))
PRONE6=dict(root=(88,0,0),torso=(-4,0,0),head=(-20,0,24),armL=(-150,-24,0),armR=(-20,26,0),legL=(2,-9,0),legR=(-4,13,0))      # ground=False, loc z -.54
SUPINE6=dict(root=(-88,0,0),torso=(4,0,0),head=(6,0,20),armL=(-8,-52,0),armR=(-24,60,0),legL=(-4,-10,0),legR=(-22,10,0))
KNEE6=dict(root=(8,0,0),torso=(26,0,0),head=(28,0,0),armL=(-24,-8,0),armR=(-16,8,0),legL=(-84,-4,0),legR=(62,4,0))
HURT6=dict(root=(-14,0,0),torso=(-22,0,0),head=(-20,0,0),armL=(-36,-50,0),armR=(-30,52,0),legL=(-12,-6,0),legR=(14,6,0))
