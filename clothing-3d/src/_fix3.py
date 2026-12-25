R=r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src"
s=open(f'{R}/wardrobe.py').read()
a="    for i in range(n):\n        zc=z0+st*(i+.5)";assert a in s
s=s.replace(a,"    o.append((shell(part,[(z1,off*.3),(z1-.02,off+.004),(z0+.02,off+.004),(z0,off*.3)],True),'wrap'))\n"+a);open(f'{R}/wardrobe.py','w').write(s)
s=open(f'{R}/village.py').read();s=s.replace("wraps(LEG,1.18,1.70,5,.10,hp,65)","wraps(LEG,1.18,1.70,5,.135,hp,65)");open(f'{R}/village.py','w').write(s)
open(f'{R}/shots2.py','w').write('''from looks import *
def J(name,spp,shots):json.dump(dict(spp=spp,shots=shots),open(f'{D}/shots_{name}.json','w'))
cc=[dict(out='l_chunin.jpg',res=[2200,1000],cam=[0,-30,4.4],focus=[0,0,2.75],lens=70,spread=1.4,chars=[ch('chunin',-4.9,0,-16,pose=stand(5)),ch('chunin',0,0,-88,pose=stand(5)),ch('chunin',4.9,0,196,pose=stand(5))])]
o=['academy','genin','chunin','jonin']
line=[dict(out='f_front.jpg',res=[2400,900],cam=[0,-30,4.4],focus=[0,0,2.7],lens=58,spread=1.5,chars=[ch(s,-6.6+4.4*i,0,-18,pose=stand()) for i,s in enumerate(o)]),dict(out='f_back.jpg',res=[2400,900],cam=[0,-30,5.4],focus=[0,0,2.7],lens=58,spread=1.5,chars=[ch(s,-6.6+4.4*i,0,204,pose=stand()) for i,s in enumerate(o)])]
vs=['leaf','sand','mist','cloud','stone']
vil=[dict(out='g_front.jpg',res=[2600,850],cam=[0,-30,4.4],focus=[0,0,2.7],lens=50,spread=1.6,chars=[ch('chunin',-8.6+4.3*i,0,-16+4*i,v=v,pose=stand()) for i,v in enumerate(vs)]),dict(out='g_back.jpg',res=[2600,850],cam=[0,-30,5.2],focus=[0,0,2.7],lens=50,spread=1.6,chars=[ch('chunin',-8.6+4.3*i,0,204-6*i,v=v,pose=stand()) for i,v in enumerate(vs)])]
run=dict(Torso=[-10,0,0],LeftArm=[65,-6,0],RightArm=[-75,6,0],LeftLeg=[-65,0,0],RightLeg=[50,0,0],drop=.15)
wide=dict(Torso=[-4,0,0],LeftArm=[-88,0,0],RightArm=[35,35,0],LeftLeg=[-30,-24,0],RightLeg=[22,26,0],drop=-.22)
strike=dict(Torso=[-6,0,0],LeftArm=[70,-10,0],RightArm=[-90,0,0],LeftLeg=[-70,0,0],RightLeg=[55,0,0],drop=.1,hinge=dict(coattail_front_L=[-66,0,-.6],coattail_back_R=[50,0,.6],coattail_back_L=[14,0,.6]))
jump=dict(Torso=[6,0,0],LeftArm=[-60,-35,0],RightArm=[40,60,0],LeftLeg=[-85,0,0],RightLeg=[30,0,0],drop=.7)
po=[dict(out='f_poses.jpg',res=[2400,900],cam=[0,-32,5.0],focus=[0,0,2.9],lens=54,spread=1.6,chars=[ch('academy',-9,0,-35,pose=jump),ch('genin',-4.5,0,-30,pose=wide),ch('chunin',0,0,-48,pose=run),ch('jonin',4.6,0,-42,pose=strike),ch('chunin',9.2,0,150,pose=run)]),
 dict(out='f_poses2.jpg',res=[2400,900],cam=[0,-32,5.0],focus=[0,0,2.9],lens=54,spread=1.6,chars=[ch('academy',-9,0,200,pose=run),ch('genin',-4.5,0,205,pose=run),ch('chunin',0,0,-15,pose=wide),ch('jonin',4.6,0,215,pose=strike),ch('jonin',9.2,0,-25,pose=wide)])]
cl=[dict(out='c1.jpg',res=[1300,1000],cam=[-4.5,-13,4.6],focus=[.05,0,3.35],lens=118,chars=[ch('chunin',pose=stand())]),dict(out='c2.jpg',res=[1300,1000],cam=[4.5,13,4.8],focus=[0,.2,3.2],lens=112,chars=[ch('chunin',pose=stand())]),
 dict(out='c3.jpg',res=[1300,1000],cam=[-6,-11,3.2],focus=[-.1,0,1.3],lens=120,chars=[ch('chunin',pose=stand())]),dict(out='c4.jpg',res=[1300,1000],cam=[4.5,13,4.6],focus=[-.1,0,2.9],lens=100,chars=[ch('jonin',pose=stand())])]
RV=dict(rain=dict(primary='#69788C',secondary='#2F3440',accent='#2E8C96'),snow=dict(primary='#E9EEF2',secondary='#3B4D70',accent='#6D7F99'),whirlpool=dict(primary='#A8463C',secondary='#3B4668',accent='#E3D4B2'))
def rc(x,y,rz,v):
    c=ch('chunin',x,y,rz,pose=stand());c['pal']=RV[v];c['pieces']=[p.replace('_leaf','_'+v) if p.startswith(('badge','patch')) else p for p in c['pieces']];c['shift']={'patch_'+v:[0,.055,.02]};return c
rec=[dict(out='f_recolour.jpg',res=[2400,900],cam=[0,-30,4.8],focus=[0,0,2.8],lens=56,spread=1.5,chars=[c for i,v in enumerate(RV) for c in(rc(-7.7+5.9*i,0,-20,v),rc(-4.9+5.9*i,1.8,204,v))])]
J('leafA',56,cc+line);J('leafB',56,po+cl+rec);J('vil',56,vil)
''')
