R=r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src"
def sub(f,L):
    s=open(f'{R}/{f}').read()
    for a,b in L:
        assert s.count(a)>=1,(f,a[:80]); s=s.replace(a,b)
    open(f'{R}/{f}','w').write(s)
sub('kit.py',[("{z0+(z1-z0)*f:.4f}))\",'thread'))","{z0+(z1-z0)*f:.4f}))\",mat if mat.endswith('_T') else 'thread'))")])
sub('village.py',[("w=.19,h=.50,d=.135","w=.212,h=.60,d=.15"),("for u in(.225,.425,.625):o+=putall(scrollpouch(hp),T,m*u,3.24,VO+.005)","for u in(.225,.450,.675):o+=putall(scrollpouch(hp),T,m*u,3.30,VO+.005)"),("zipper(hp,1.99,3.97,VO+.045)","zipper(hp,1.97,3.97,VO+.068)"),("puff=.05,t=.05,top","puff=.05,t=.085,top"),
 ("(.54,1.03,3.60,m,.15,hp)","(.52,1.03,3.63,m,.15,hp)")])
s=open(f'{R}/looks.py').read()
i=s.index("PAL=");j=s.index("stand=")
s=s[:i]+'''PAL=dict(leaf=dict(primary='#76834C',secondary='#3E4B6B',accent='#3A4564'),sand=dict(primary='#D8BC8C',secondary='#5A4437',accent='#6A5444'),
 mist=dict(primary='#8E979F',secondary='#4A5468',accent='#4E5D74'),cloud=dict(primary='#F2EEE6',secondary='#454A58',accent='#4A4F5E'),stone=dict(primary='#9A6E4B',secondary='#8E3F33',accent='#7C3A30'))
CIV=dict(primary='#5B7A4C',secondary='#4C5665',accent='#C46A31')
ACAD=['tunic','sleeve_short','sash','kerchief','shorts','sandal','satchel']
GENIN=['jacket','jacket_skirt','scarf','headband','arm_wrap','belt','trousers_crop','shin_wrap','sandal','pack']
CHUNIN=['vest_leaf','shoulder_pad','sleeve_long','headband','trousers','thigh_wrap_R','holster_R','shin_wrap','sandal','hip_pouch']
JONIN=['vest_leaf','shoulder_pad','sleeve_long','headband','armguard','glove','cordbelt','trousers','coattail_front','coattail_back','shin_wrap','sandal','blade_back']
V=dict(sand=['vest_sand','sleeve_long','headband','trousers','shin_wrap','sandal','arm_wrap','thigh_wrap_R','holster_R'],
 mist=['vest_mist','sleeve_long','warmer_arm','headband','trousers','warmer_leg','sandal','hip_pouch'],
 cloud=['vest_cloud','sleeve_long','warmer_arm','headband','trousers','warmer_leg','sandal','holster_R'],
 stone=['vest_stone','sleeve_long_R','headband','arm_wrap_L','trousers','shin_wrap','sandal','hip_pouch','glove'])
ST=dict(academy=ACAD,genin=GENIN,chunin=CHUNIN,jonin=JONIN)
SH=dict(vest_leaf=.055,vest_mist=.05,vest_sand=.05,vest_stone=.05,vest_cloud=.12)
def ch(st,x=0,y=0,rz=0,v='leaf',pose=None,**k):
    p=list(ST[st]) if v=='leaf' or st!='chunin' else list(V[v]);pal=dict(CIV if st in('academy','genin') else PAL[v])
    if st!='academy':p+=['badge_'+v]
    if st in('chunin','jonin'):p+=['patch_'+v];k['shift']={'patch_'+v:[0,SH[p[0]],.02]}
    if v=='cloud':pal['warmer_arm']=pal['warmer_leg']='#C9C6C0'
    if v=='mist':pal['warmer_arm']=pal['warmer_leg']='#8C96A6'
    h={'academy':('hair_b',(.34,.20,.12)),'genin':('hair_a',(.42,.30,.16)),'chunin':('hair_a',(.17,.13,.12)),'jonin':('hair_a',(.62,.62,.64))}[st]
    hc=dict(sand=(.45,.27,.14),mist=(.30,.36,.42),cloud=(.80,.74,.60),stone=(.14,.12,.12)).get(v,h[1])
    return dict(pieces=p,pal=pal,pos=[x,y,0],rotz=rz,hair=h[0],haircol=hc,pose=pose or {},**k)
'''+s[j:]
open(f'{R}/looks.py','w').write(s)
open(f'{R}/shots_vest.py','w').write('''from looks import *
c=lambda x,r:dict(pieces=['vest_leaf','shoulder_pad','patch_leaf'],shift=dict(patch_leaf=[0,.055,.02]),pal=PAL['leaf'],pos=[x,0,0],rotz=r,hair='hair_a',haircol=(.17,.13,.12),pose=stand(5))
json.dump(dict(spp=64,shots=[dict(out='v_leaf.jpg',res=[2200,1000],cam=[0,-30,4.4],focus=[0,0,2.75],lens=70,spread=1.4,chars=[c(-4.9,-14),c(0,-88),c(4.9,194)])]),open(D+'/shots_vest.json','w'))
''')
s=open(f'{R}/bakeall.py').read().replace("import wardrobe","import village")
s=s[:s.index("q=[")]+'''VV=['vest_sand','vest_mist','vest_cloud','vest_stone','warmer_arm','warmer_leg']
drop=['vest_chunin','coat','pauldron','bracer','greave','shoulder_flap','boot','scroll_back']+VV
q=[sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'q.py'),'bake.py']
for a in sys.argv[1:]:
    k,*sh=a.split(',')
    if k=='v':subprocess.run(q+['1024','vestleaf','vest_leaf','shoulder_pad']+sh)
    if k=='e':subprocess.run(q+['1024','emblems']+e)
    if k=='f':subprocess.run(q+['2048','shinobi']+[x for x in f if x not in drop]+sh)
    if k=='o':subprocess.run(q+['2048','villages']+VV+sh)
'''
open(f'{R}/bakeall.py','w').write(s)
