import json,os
D=os.path.dirname(os.path.abspath(__file__))
PAL=dict(leaf=dict(primary='#4F7257',secondary='#4A4644',accent='#8A4B2A'),sand=dict(primary='#D8BC8C',secondary='#5A4437',accent='#6A5444'),
 mist=dict(primary='#8E979F',secondary='#4A5468',accent='#4E5D74'),cloud=dict(primary='#8F97AD',secondary='#3F3C4C',accent='#C09040'),stone=dict(primary='#8C7566',secondary='#4B4A48',accent='#5E6B4A'))
CIV=dict(primary='#5B7A4C',secondary='#4C5665',accent='#C46A31')
ACAD=['tunic','sleeve_short','sash','kerchief','shorts','sandal','satchel']
GENIN=['jacket','jacket_skirt','scarf','headband','arm_wrap','belt','trousers_crop','shin_wrap','sandal','pack']
CHUNIN=['vest_leaf','shoulder_pad','sleeve_long','headband','trousers','thigh_wrap_R','holster_R','shin_wrap','sandal','hip_pouch']
JONIN=['vest_leaf','shoulder_pad','sleeve_long','headband','armguard','glove','cordbelt','trousers','coattail_front','coattail_back','shin_wrap','sandal','blade_back']
V=dict(sand=['vest_sand','sleeve_long','headband','trousers','shin_wrap','sandal','arm_wrap','thigh_wrap_R','holster_R'],
 mist=['vest_mist','sleeve_long','warmer_arm','headband','trousers','warmer_leg','sandal','hip_pouch'],
 cloud=['vest_cloud','sleeve_long','warmer_arm','headband','trousers','warmer_leg','sandal','holster_R'],
 stone=['vest_stone','sleeve_long','headband','arm_wrap','trousers','shin_wrap','sandal','hip_pouch','glove'])
ST=dict(academy=ACAD,genin=GENIN,chunin=CHUNIN,jonin=JONIN)
SH=dict(vest_leaf=.055,vest_mist=.05,vest_sand=.05,vest_stone=.05,vest_cloud=.12)
def ch(st,x=0,y=0,rz=0,v='leaf',pose=None,**k):
    p=list(ST[st]) if v=='leaf' or st!='chunin' else list(V[v]);pal=dict(CIV if st in('academy','genin') else PAL[v])
    if st!='academy':p+=['badge_'+v]
    if st in('chunin','jonin'):p+=['patch_'+v];k['shift']={'patch_'+v:[0,SH[p[0]],.02]}
    if v=='cloud':pal['warmer_arm']=pal['warmer_leg']='#6E7488'
    if v=='mist':pal['warmer_arm']=pal['warmer_leg']='#8C96A6'
    h={'academy':('hair_b',(.34,.20,.12)),'genin':('hair_a',(.42,.30,.16)),'chunin':('hair_a',(.17,.13,.12)),'jonin':('hair_a',(.62,.62,.64))}[st]
    hc=dict(sand=(.45,.27,.14),mist=(.30,.36,.42),cloud=(.80,.74,.60),stone=(.14,.12,.12)).get(v,h[1])
    return dict(pieces=p,pal=pal,pos=[x,y,0],rotz=rz,hair=h[0],haircol=hc,pose=pose or {},**k)
stand=lambda a=4:{'LeftArm':[0,-a,0],'RightArm':[0,a,0]}

