from looks import *
import sys
B=(.40,.42,.45)
o=['academy','genin','chunin','jonin']
def J(name,spp,shots):json.dump(dict(spp=spp,shots=shots),open(f'{D}/shots_{name}.json','w'))
line=[dict(out='f_front.jpg',res=[2400,1000],cam=[0,-30,4.4],focus=[0,0,2.6],lens=78,spread=1.5,chars=[ch(s,-5.7+3.8*i,0,-20,pose=stand()) for i,s in enumerate(o)]),
 dict(out='f_back.jpg',res=[2400,1000],cam=[0,-30,5.4],focus=[0,0,2.6],lens=78,spread=1.5,chars=[ch(s,-5.7+3.8*i,0,205,pose=stand()) for i,s in enumerate(o)])]
run=dict(Torso=[-10,0,0],LeftArm=[65,-6,0],RightArm=[-75,6,0],LeftLeg=[-65,0,0],RightLeg=[50,0,0],drop=.15)
wide=dict(Torso=[-4,0,0],LeftArm=[-88,0,0],RightArm=[35,35,0],LeftLeg=[-30,-24,0],RightLeg=[22,26,0],drop=-.22)
strike=dict(Torso=[-6,0,0],LeftArm=[70,-10,0],RightArm=[-90,0,0],LeftLeg=[-70,0,0],RightLeg=[55,0,0],drop=.1,hinge=dict(coattail_front_L=[-66,0,-.6],coattail_back_R=[50,0,.6],coattail_back_L=[14,0,.6]))
jump=dict(Torso=[6,0,0],LeftArm=[-60,-35,0],RightArm=[40,60,0],LeftLeg=[-85,0,0],RightLeg=[30,0,0],drop=.7)
poses=[dict(out='f_poses.jpg',res=[2400,1000],cam=[0,-32,5.0],focus=[0,0,2.7],lens=72,spread=1.6,chars=[ch('academy',-7.6,0,-35,pose=jump),ch('genin',-3.8,0,-30,pose=wide),ch('chunin',0,0,-48,pose=run),ch('jonin',4.1,0,-42,pose=strike),ch('chunin',8.2,0,150,pose=run)]),
 dict(out='f_poses2.jpg',res=[2400,1000],cam=[0,-32,5.0],focus=[0,0,2.7],lens=72,spread=1.6,chars=[ch('academy',-7.6,0,200,pose=run),ch('genin',-3.8,0,205,pose=run),ch('chunin',0,0,-15,pose=wide),ch('jonin',4.1,0,215,pose=strike),ch('jonin',8.0,0,-25,pose=wide)])]
cl=[dict(out='c1.jpg',res=[1300,1000],cam=[-4.5,-13,4.6],focus=[.05,0,3.25],lens=128,chars=[ch('chunin',0,0,0,pose=stand())]),
 dict(out='c2.jpg',res=[1300,1000],cam=[4.5,13,4.8],focus=[0,.2,3.2],lens=125,chars=[ch('chunin',0,0,0,pose=stand())]),
 dict(out='c3.jpg',res=[1300,1000],cam=[-6,-11,3.2],focus=[-.1,0,1.35],lens=125,chars=[ch('chunin',0,0,0,pose=stand())]),
 dict(out='c4.jpg',res=[1300,1000],cam=[4.5,-13,4.6],focus=[.1,0,3.35],lens=118,chars=[ch('jonin',0,0,0,pose=stand())])]
rec=[dict(out='f_recolour.jpg',res=[2400,1000],cam=[0,-30,4.6],focus=[0,0,2.6],lens=78,spread=1.5,chars=[c for i,v in enumerate(('sand','mist','cloud')) for c in(ch('chunin',-6.3+5.1*i-.0,0,-22,v=v,pose=stand()),ch('chunin',-3.9+5.1*i,1.6,204,v=v,pose=stand()))])]
J('line',56,line);J('poses',48,poses);J('close',72,cl);J('rec',56,rec);J('test',36,line+poses[:1]+cl[:1]+cl[3:])
J('final',64,line+poses+cl+rec)
