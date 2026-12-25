from looks import *
N=dict(primary='#5B5F5A',secondary='#474B52',accent='#6A3F2E')
A=['inner_torso','sleeve_long','trousers','thigh_wrap_R','holster_R','shin_wrap','sandal','headband','hip_pouch','throwing_knife_R']
B=['inner_torso','sleeve_short','arm_wrap','belt','trousers_crop','shin_wrap','sandal','headband','pack']
C=['inner_torso','sleeve_long','armguard','glove','trousers','boot','greave','headband','blade_back','belt']
E=['inner_torso','sleeve_short','shorts','sandal','satchel']
F=['inner_torso','sleeve_long','trousers','boot','glove','headband','scroll_back','holster_L','thigh_wrap_L']
run=dict(Torso=[-10,0,0],LeftArm=[65,-6,0],RightArm=[-75,6,0],LeftLeg=[-65,0,0],RightLeg=[50,0,0],drop=.15)
def c(p,x,r,h,pose=None,hc=(.17,.13,.12)):return dict(pieces=p,pal=N,pos=[x,0,0],rotz=r,hair=h,haircol=hc,pose=pose or stand(5))
row=lambda r,p=None:[c(E,-9,r,'hair_b',p),c(B,-4.5,r,'hair_a',p),c(A,0,r,'hair_a',p),c(C,4.5,r,'hair_a',p),c(F,9,r,'hair_a',p)]
S=[dict(out='b_%s.jpg'%n,res=[2400,820],cam=[0,-32,4.8],focus=[0,0,2.75],lens=54,spread=1.6,chars=q) for n,q in(('front',row(-20)),('back',row(204)),('run',row(-48,run)))]
json.dump(dict(spp=48,shots=S),open(D+'/shots_basics.json','w'))
