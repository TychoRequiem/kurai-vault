"""Genjutsu: Moth Lantern. You hang up a small moon; the enemy cannot keep his eyes off it and walks towards it, moths settle on his face, and you walk round behind him. When you strike, the lantern opens into one great moth."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
LILAC=(.80,.66,1.); VIO=(.42,.24,.92); NIGHT=(.08,.05,.22); PALE=(1.,.95,1.); WHT=(1,1,1)
HANG,LIT,SETTLE,OPENW,HIT,FADE,END=.24,.46,1.36,1.60,1.74,2.02,3.0
LC=Vector((-1.6,1.0,5.9)); WS=3.7
def wingpts(low,mir,n=5,m=5):
    """one wing, 1 long along x from the root, gently cupped; uv = whole cell"""
    P=[];U=[]
    for k in range(m+1):
        v=k/m; P.append([]); U.append([])
        for i in range(n+1): u=i/n; P[-1].append(((-1 if mir else 1)*u,-.16*math.sin(PI*u)-.06*math.cos(PI*v),(v-.5)*1.0)); U[-1].append((u,v))
    return grid(P,U)
def meshes():
    M={}
    for low in(0,1):
        for mir in(0,1):
            g=Geo("shell",cells=(2,2)); g.only=[low,low+2]; v,f,u=wingpts(low,mir); g.add(v,f if not mir else [q[::-1] for q in f],u); M["wing%s%s"%("UL"[low],"LR"[1-mir])]=g
    for c,an in enumerate((66,16,-34)):       # small moth in three wing beats
        g=Geo("shell")
        for mir in(0,1):
            for low in(0,1):
                v,f,u=wingpts(low,mir,2,2); a=math.radians(an)*(1 if not mir else -1); R=Matrix.Rotation(-a,3,"Y"); sw=Matrix.Rotation(math.radians((24 if low==0 else -30)*(1 if not mir else -1)),3,"Z"); s=1. if not low else .8
                v=[tuple(R@(sw@Vector((p[0]*s,p[2]*s*.95,p[1]*.4)))) for p in v]; g.add(v,f if not mir else [q[::-1] for q in f],[((a_+low)/2,(b_+1)/2) for a_,b_ in u])
        spike(g,(0,-.42,0),(0,1,0),.80,.085,.45); n=6; g.uv[-n:]=[(.03,.76)]*n; M["moth_c%d"%c]=g
    # the lantern: paper ribs, dark wooden rings, a tassel
    g=Geo("solid",smooth=50); prof=[(.34,1.40),(.62,1.34),(1.02,1.02),(1.24,.52),(1.30,0),(1.24,-.52),(1.02,-1.02),(.62,-1.34),(.34,-1.40)]; m=14; P=[[(r*math.cos(TAU*k/m),r*math.sin(TAU*k/m),z) for k in range(m+1)] for r,z in prof[::-1]]; v,f,u=grid(P,[[(k/m*1.0,i/8) for k in range(m+1)] for i in range(9)]); g.add(v,f,u)
    for z0,z1,r in((1.36,1.62,.44),(-1.62,-1.36,.44)):
        P=[[(q*math.cos(TAU*k/8),q*math.sin(TAU*k/8),z) for k in range(9)] for q,z in((.02,z0),(r,z0),(r,z1),(.02,z1))]; v,f,u=grid(P,[[(.3,.077*3+.002)]*9]*4); g.add(v,f,u)
    tube([Vector((0,0,1.6)),Vector((.10,0,1.85)),Vector((0,0,2.1)),Vector((-.10,0,1.85)),Vector((0,0,1.6))],lambda t:.045,5,g=g); tube([Vector((0,0,-1.6-.2*k)) for k in range(6)],lambda t:.05+.12*max(0,t-.35),6,g=g); M["lantern"]=g
    M["gaze"]=ribbon(lambda t:(t,0,-.10*math.sin(PI*t)),lambda t:(0,.04,.5),16,2,cells=(1,4)); M["halo"]=card(2,2,z0=-1); return M
def foe_x(t): return lerp(7.2,2.2,sm(ramp(t,.55,1.50)))
def foe_head(t): return Vector((foe_x(t)-.25,-.6,4.55))
def build():
    P_=[];E=[]
    sw=lambda t:7*math.sin((t-HANG)*4.2)*math.exp(-(t-HANG)*.9); un=lambda t:back(ramp(t,HANG,LIT),1.6); op=lambda t:back(ramp(t,OPENW,OPENW+.22),1.5); fl=lambda t:.10*math.sin(t*23)*(t<OPENW)
    P_.append(Piece("lantern","lantern",HANG,OPENW+.10,pos=lambda t:tuple(LC+Vector((0,0,1.9*(1-un(t))))),rot=lambda t:(sw(t)*.4,sw(t),30+16*t),scale=lambda t:(1-.45*ramp(t,OPENW,OPENW+.1),1-.45*ramp(t,OPENW,OPENW+.1),max(.08,un(t))),color=WHT,tex="lantern",glow=lambda t:max(0,1.5*ramp(t,LIT-.12,LIT+.10)+fl(t)*2+2*ramp(t,OPENW-.05,OPENW+.08))))
    P_.append(Piece("halo","halo",LIT-.10,FADE+.4,pos=lambda t:tuple(LC+Vector((0,.9,0))),scale=lambda t:(3.2+.25*math.sin(t*9)+2.*bump(t,OPENW,FADE,.4),1,3.2+.25*math.sin(t*9)+2.*bump(t,OPENW,FADE,.4)),color=(.62,.46,1.),tex="glow",glow=.8,a=[(LIT-.10,0),(LIT+.10,.55),(OPENW,.55),(OPENW+.08,.80),(FADE+.4,0)]))
    # his look is drawn to it: a thread of light between his face and the moon
    def gz(t): a=LC+Vector((1.0,-.3,-.2)); b=foe_head(t); b=a.lerp(b,sm(ramp(t,LIT+.02,LIT+.24))); return a,b-a
    P_.append(Piece("gaze","gaze",LIT+.02,OPENW+.12,cell=lambda t:1 if t<OPENW-.06 else 2 if t<OPENW+.04 else 3,tex="silk",grid=(1,4),glow=.8,color=[(LIT,PALE),(LIT+.3,LILAC),(OPENW,LILAC)],a=[(LIT,.7),(OPENW,.7),(OPENW+.12,0)],pos=lambda t:tuple(gz(t)[0]),rot=lambda t:gz(t)[1].to_track_quat("X","Z"),scale=lambda t:(max(.1,gz(t)[1].length),1,1.0+.15*math.sin(t*11))))
    # moths: they circle the moon, two of them go and sit over his eyes
    for i in range(5):
        r_=(2.1,2.6,1.9,2.9,2.3)[i]; w_=(3.1,-2.5,3.6,2.2,-3.3)[i]; ph=i*1.3; t0=LIT-.02+.06*i; z_=(.9,-.7,.2,1.3,-1.1)[i]; go=i<2
        def ps(t,r_=r_,w_=w_,ph=ph,t0=t0,z_=z_,go=go,i=i):
            q=LC+Vector((r_*math.cos(w_*t+ph),-.3+r_*.55*math.sin(w_*t+ph),z_+.35*math.sin(t*6+ph))); q=LC+(q-LC)*eo(ramp(t,t0,t0+.25))
            if go: x=sm(ramp(t,.92+.08*i,SETTLE)); s=foe_head(t)+Vector((-.42,(-.02 if i else .38)-.22,.20)); q=q.lerp(s,x)+Vector((0,-.9*math.sin(PI*x),.5*math.sin(PI*x)))
            if t>HIT: x=t-HIT; q=q+Vector(((i-2)*1.6*x-.5*x,-1.2*x,3.2*x*(1+.2*i)))
            return tuple(q)
        def ro(t,ps=ps,go=go,i=i):
            d=Vector(ps(t+.01))-Vector(ps(t-.01)); y=math.degrees(math.atan2(d.y,d.x))-90
            if go and SETTLE-.02<t<HIT: return (78,0,-78+14*i)
            return (24,12*math.sin(t*9+i),y)
        P_.append(Piece("moth%d"%(i+1),"moth",t0,FADE+.75,pos=ps,rot=ro,scale=lambda t,t0=t0,i=i:(.62+.10*(i%3))*eo(ramp(t,t0,t0+.15))*(1-ei(ramp(t,FADE+.35,FADE+.75))),color=[(t0,PALE),(1.2,(.90,.80,1.)),(FADE+.7,VIO)],cell=lambda t,go=go,i=i:([2,1][int(t*5+i)%2] if go and SETTLE<t<HIT else (0,1,2,1)[int(t*15+i*2)%4]),tex="wing",glow=.45))
    # the strike: the lantern was a folded moth. Four wings open, beat once and fall to dust
    beat=lambda t:20*bump(t,HIT,HIT+.34,.5)-10*bump(t,HIT+.30,FADE+.3,.5)
    for n,mi,lo in(("wingUR",0,0),("wingUL",1,0),("wingLR",0,1),("wingLL",1,1)):
        d=-1 if mi else 1; base=26 if not lo else -36
        P_.append(Piece(n,n,OPENW,FADE+.62,pos=lambda t,d=d,lo=lo:tuple(LC+Vector((.18*d,-.12-.03*lo,(-.15 if lo else .2)-.9*ei(ramp(t,FADE,FADE+.62),1.6)))),rot=lambda t,d=d,base=base,lo=lo:(0,-d*(base+(0 if lo else 10)*(1-op(t))),d*(-86*(1-op(t))-beat(t)*1.1-26*sm(ramp(t,FADE,FADE+.6)))),scale=lambda t,lo=lo:(WS*(.55+.45*op(t))*(.80 if lo else 1),WS*.8,WS*(.80 if lo else .95)*(.6+.4*op(t))),color=[(OPENW,PALE),(HIT,PALE),(HIT+.22,LILAC),(FADE+.2,VIO),(FADE+.62,NIGHT)],cell=lambda t,lo=lo:lo+(0 if t<FADE+.16 else 2),tex="wing",grid=(2,2),glow=lambda t:.55+.9*bump(t,OPENW,HIT+.4,.35),a=[(FADE+.38,1),(FADE+.62,0)]))
    E.append(Emit("scales","mote",OPENW+.04,16,tuple(LC+Vector((0,-.6,0))),box=(4.5,.6,2.8),dir=(0,-.3,-1),spread=70,speed=(.4,2.2),acc=(0,0,-1.6),drag=1.4,life=(.8,1.3),size=[(0,.10),(.2,.34),(1,0)],color=[(0,PALE),(.4,LILAC),(1,VIO)],grid=(2,2),seed=5))
    E.append(Emit("puff","smoke",HIT,4,tuple(foe_head(HIT)+Vector((.8,0,-1.4))),box=(.6,.5,1.4),dir=(-1,-.1,.2),spread=40,speed=(2.,4.),acc=(0,0,.3),drag=3.,life=(.4,.6),size=[(0,1.2),(.3,2.6),(1,3.2)],color=[(0,(.60,.52,.80)),(1,(.24,.20,.40))],a=[(0,0),(.08,.55),(.5,.35),(1,0)],grid=(4,4),flip="life",rot=(0,360),seed=9)); return P_,E
# ---------------------------------------------------------------- characters
HOOK=dict(torso=(-4,0,14),head=(-10,0,-8),armR=(-150,0,6),armL=(10,0,-12),legR=(12,0,4),legL=(-14,0,-4)); SNEAK=dict(torso=(16,0,0),head=(-10,0,-10),armR=(-20,0,16),armL=(-14,0,-16),legR=(0,0,0),legL=(0,0,0))
WA=lie(SNEAK,legR=(-34,0,3),legL=(26,0,-3)); WB=lie(SNEAK,legR=(26,0,3),legL=(-34,0,-3)); COCK=dict(torso=(-4,0,-34),head=(0,0,30),armR=(34,0,30),armL=(-76,0,10),legR=(26,0,5),legL=(-30,0,-5)); PALM=dict(torso=(20,0,30),head=(-14,0,-24),armR=(-98,0,4),armL=(44,0,-24),legR=(34,0,6),legL=(-52,0,-7))
GUARDP=dict(torso=(4,0,-16),head=(-4,0,10),armR=(-58,0,6),armL=(-88,0,-6),legR=(24,0,6),legL=(-26,0,-6)); STARE=dict(torso=(-3,0,0),head=(-24,0,0),armR=(4,0,8),armL=(4,0,-8),legR=(4,0,3),legL=(-4,0,-3)); T1=lie(STARE,armR=(-6,0,8),legR=(-20,0,3),legL=(16,0,-3)); T2=lie(STARE,armL=(-6,0,-8),legR=(16,0,3),legL=(-20,0,-3))
JOLT=dict(torso=(-26,0,0),head=(24,0,0),armR=(-60,0,40),armL=(-60,0,-40),legR=(30,0,6),legL=(6,0,-6)); FALLP=dict(torso=(46,0,6),head=(18,0,0),armR=(-60,0,14),armL=(-54,0,-14),legR=(18,0,8),legL=(-14,0,-8)); DOWNP=dict(torso=(78,0,6),head=(-6,0,20),armR=(-96,0,30),armL=(-60,0,-34),legR=(2,0,8),legL=(-10,0,-8))
PATH=crom([(-6.2,.2,0),(-4.6,3.6,0),(1.2,5.2,0),(6.4,3.6,0),(7.4,.6,0),(5.0,-.1,0)],40)
if __name__=="__main__":
    R=main3("moth_lantern",build,END,meshes,31,"dusk")
    if R:
        s,cam,pl,a=R; s.view_settings.exposure=1.0; hero=Actor("hero"); foe=Actor("foe"); hl=bpy.data.lights.new("h","POINT"); hl.color=(.62,.46,1); hl.shadow_soft_size=1.2; ho=bpy.data.objects.new("h",hl); s.collection.objects.link(ho); ho.location=LC+Vector((.2,-1.7,-.2))
        def update(t,f):
            sh=[shake(t,HIT,.16,.28)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.5,1.6)); look(cam,(-.3+.4*k+sx,-18.6+1.2*k,4.6+sz),(-.1+.3*k+sx*.5,1.5,3.9+sz*.5),31)
            x=ramp(t,.44,1.60); i=min(39.,sm(x)*39.99) if x<1 else 39.99; p=PATH[int(i)].lerp(PATH[min(40,int(i)+1)],i%1); d=PATH[min(40,int(i)+1)]-PATH[int(i)]; st=.5+.5*math.sin(t*13)
            if t<.44: hero.pose(poses([(0,GUARDP),(HANG-.04,HOOK,"out"),(.44,HOOK)],t),PATH[0],math.radians(82))
            elif x<1: hero.pose(pmix(WA,WB,st) if t<1.46 else poses([(1.46,WA),(1.60,COCK)],t),p,math.atan2(d.y,d.x)+PI/2 if t<1.46 else math.radians(-90))
            else: hero.pose(poses([(1.60,COCK),(HIT-.05,COCK),(HIT+.03,PALM,"out"),(2.2,PALM),(2.6,GUARDP)],t),PATH[40]+Vector((-.7*eo(ramp(t,HIT-.05,HIT+.05)),0,0)),math.radians(-90))
            fx=foe_x(t)-1.9*eo(ramp(t,HIT,HIT+.5),2); fp=poses([(0,GUARDP),(LIT,GUARDP),(LIT+.2,STARE)],t) if t<.66 else pmix(T1,T2,.5+.5*math.sin(t*9)) if t<HIT-.04 else poses([(HIT-.04,T1),(HIT+.06,JOLT,"out"),(HIT+.34,FALLP),(HIT+.60,DOWNP,"in2"),(END,DOWNP)],t)
            foe.pose(fp,(fx,-.4,0),math.radians(-90)); hl.energy=(1500*ramp(t,LIT-.12,LIT+.1)+2600*bump(t,OPENW,FADE+.4,.35))*(1-ramp(t,FADE,FADE+.5)); pl.update(t,cam)
        run(s,update,a,FPS)
