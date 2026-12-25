D=r'C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2a-src'+'\\'
import re
def rd(f): return open(D+f,encoding='utf-8').read()
def wr(f,s): open(D+f,'w',encoding='utf-8').write(s)
def ed(f,L):
    s=rd(f)
    for a,b in L: assert a in s,(f,a); s=s.replace(a,b)
    wr(f,s)
def cut(f,starts):
    """drop whole lines that hold one of these"""
    s=rd(f).split("\n"); n=len(s); s=[l for l in s if not any(q in l for q in starts)]; assert n-len(s)==len(starts),(f,n-len(s)); wr(f,"\n".join(s))
# all dust = the soft rolls
s=rd('c2b.py'); a=s.index("def dust("); b=s.index("def roll("); s=s[:a]+'''def dust(name,t,n,pos,r,speed=(3.6,5.2),size=1.5,life=(.70,1.05),seed=5,a=.70,**k):
    return roll(name,t,n,pos,r,size=size,speed=speed,life=life,seed=seed,a=a)
'''+s[b:]; a=s.index("def plume("); b=s.index("def blow("); s=s[:a]+'''def plume(name,t,n,pos,box=(.4,.4,.2),dir=(0,0,1),spread=30,speed=(.6,1.6),size=.9,life=(.50,.80),c0=(.95,.78,.54),c2=(.52,.44,.35),seed=3,a=.62,drag=3,acc=(0,0,.15)):
    return Emit(name,"roll",t,n,(pos[0],pos[1],pos[2]+size*.20),box=box,dir=dir,spread=spread,speed=speed,acc=acc,drag=drag,life=life,size=[(0,size*.55),(.3,size),(1,size*1.35)],color=[(0,c0),(.35,(.74,.60,.43)),(1,c2)],a=[(0,a),(.4,a),(1,0)],grid=(4,4),flip="life",rot=(-10,10),spin=(-10,10),seed=seed)
'''+s[b:]; wr('c2b.py',s)
cut('stair_of_air.py',['Piece("tone"']); ed('stair_of_air.py',[('; M["tone"]=ringband(.52,1.,.03,.05,2)',''),('size=.62,life=(.38,.6)','size=.95,life=(.42,.65)'),('size=.75,life=(.45,.7)','size=1.05,life=(.5,.75)'),('dust("big",LAND,15,(1.45,0,0),.75,speed=(5.,6.8),size=1.05)','dust("big",LAND,11,(1.45,0,0),.80,speed=(3.8,5.4),size=1.75)')])
cut('leaning_blade.py',['Piece("tone"','Piece("edge"']); ed('leaning_blade.py',[(' M["edge"]=ringband(.90,1.,.0,.012,2);',''),(' M["tone"]=ringband(.52,1.,.03,.05,2);',''),('(("a",0,ZR-.02,1.,WHITE,ICE,.98),("b",26,ZR-.12,.93,ICE,STEEL,.80))','(("a",0,ZR-.02,1.,WHITE,ICE,.72),)'),('arc(1.72,-215,0,.40,tilt=20','arc(1.80,-170,0,.24,tilt=20'),
 (',size=.55,life=(.4,.6),c0=DUST)',',size=1.0,life=(.5,.75))'),(',size=.62,life=(.45,.7),c0=DUST)',',size=1.0,life=(.5,.75))'),('E.append(blow("blow_4",PULL,(0,-.2,.75),1.1','E.append(blow("blow_4",PULL,(0,-.2,.35),.8'),('box=(3.2,.4,.3),spread=180,speed=(.1,.5)','box=(.5,.3,1.2),spread=180,speed=(.1,.5)')])
ed('scabbard_home.py',[('((.26+.10*bump(t,LINE+.1,LINE+.3,.3)+.30*ei(ramp(t,PULL-.12,PULL),2),)*2)','((.17+.06*bump(t,LINE+.1,LINE+.3,.3)+.12*ei(ramp(t,PULL-.12,PULL),2),)*2)'),('.95*(1-.5*ramp(t,CLICK,CLICK+.26))','.62*(1-.5*ramp(t,CLICK,CLICK+.26))'),('(LEN*.98,1,.35)','(LEN*.98,1,.16)'),('(LEN*1.10,1,1.65)','(LEN*1.05,1,.62)'),('(LEN*1.12,1,1.45)','(LEN*1.06,1,.52)'),('(LEN*1.14,1,.30)','(LEN*1.07,1,.10)'),(',size=.42,',',size=.8,'),(',size=.58,',',size=1.0,'),(',size=.66,life=(.55,.9),c0=(.80,.62,.42)',',size=1.15,life=(.6,.95)')])
ed('trade_bolt.py',[('size=.55,life=(.4,.6),c0=DUST)','size=1.0,life=(.5,.75))'),('size=.62,life=(.45,.7),c0=DUST','size=1.1,life=(.5,.8)')])
cut('breath_out.py',['Piece("snap"','the sail snaps full']); ed('breath_out.py',[('; M["tone"]=ringband(.52,1.,.0,.0,2)',''),(',size=.5,',',size=.9,'),(',size=.82,life=(.6,.95),c0=(.80,.60,.38)',',size=1.35,life=(.65,1.)'),(',size=.34,',',size=.6,')])
s=rd('tex.py');
for sk,new in(('stair_of_air','packed(sk); shard_flakes(sk,"press",spots=((60,20),(300,100),(100,300),(380,330))); wind(sk); flash(sk); rolls(sk); cracks(sk)'),('leaning_blade','wind(sk); flash(sk); rolls(sk); cracks(sk); glint(sk); packed(sk); shard_flakes(sk,"press",spots=((60,20),(300,100),(100,300),(380,330))); os.remove(folder(sk)+"/press.png")'),('scabbard_home','beam(sk); scar(sk); wind(sk); flash(sk); rolls(sk); cracks(sk); glint(sk)'),('trade_bolt','flame(sk,"flow"); fold_paper(sk); flash(sk); rolls(sk); shard_flakes(sk,"fold",spots=((10,150),(260,150),(10,400),(260,400)))'),('breath_out','cloth(sk); wind(sk); rolls(sk); shard_flakes(sk,"sail",spots=((60,60),(300,220),(200,140),(380,60)))')):
    s=re.sub(r'(def %s\(\):\n    sk="%s"; ).*'%(sk,sk),lambda m:m.group(1)+"clean(sk); "+new,s)
s=s.replace("def _dust():","def clean(sk): [os.remove(folder(sk)+'/'+f) for f in os.listdir(folder(sk)) if f.endswith('.png')]\ndef _dust():"); wr('tex.py',s)
