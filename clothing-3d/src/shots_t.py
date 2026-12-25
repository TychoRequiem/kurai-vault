import json
leaf=dict(primary='#5E7D4C',secondary='#46505C',accent='#C9702F')
v=['vest_chunin']
S=[dict(out='t_vest.jpg',res=[1700,1000],cam=[0,-17,4.2],focus=[0,0,3.1],lens=95,spread=1.1,chars=[dict(pieces=v,pal=leaf,pos=[-2.6,0,0],rotz=-25,hair='hair_a'),dict(pieces=v,pal=leaf,pos=[2.6,0,0],rotz=205,hair='hair_a')])]
json.dump(dict(spp=48,shots=S),open(__file__.replace('shots_t.py','shots_t.json'),'w'))
