from looks import *
S=[]
o=['academy','genin','chunin','jonin']
S.append(dict(out='t_front.jpg',res=[2000,900],cam=[0,-30,4.6],focus=[0,0,2.55],lens=95,spread=1.5,chars=[ch(s,-6+4*i,0,-18,pose=stand()) for i,s in enumerate(o)]))
S.append(dict(out='t_back.jpg',res=[2000,900],cam=[0,-30,5.4],focus=[0,0,2.55],lens=95,spread=1.5,chars=[ch(s,-6+4*i,0,205,pose=stand()) for i,s in enumerate(o)]))
json.dump(dict(spp=40,shots=S),open(D+'/shots_line.json','w'))
