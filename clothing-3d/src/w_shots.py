"""python w_shots.py <jsonname> <mode> <outfit numbers> -> wardrobe/src/<jsonname>.json"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__));W=os.path.dirname(D)+'/wardrobe'
st=lambda a=5:{'LeftArm':[0,-a,0],'RightArm':[0,a,0]}
run=dict(Torso=[-10,0,0],LeftArm=[65,-6,0],RightArm=[-75,6,0],LeftLeg=[-65,0,0],RightLeg=[50,0,0],drop=.15)
from w_looks import OUT,HAIR
def pc(n):   # 'piece:colour' / 'piece_L'
    k,_,c=n.partition(':');return k,c
INFO=json.load(open(W+'/src/info.json'))
def ch(ps,x,r,pose=None,hair=None,y=0,z=0,skin=None):
    P=[pc(p) for p in ps];pal=dict(primary='#5B5F5A',secondary='#474B52',accent='#6A3F2E')
    for k,c in P:
        b=k if k in INFO else k[:-2]
        if b in INFO:pal[k]=INFO[b]['cols'].get(c) or (c if c.startswith('#') else list(INFO[b]['cols'].values())[0])
        elif c:pal[k]=c
    h=hair or ('w_hair',(.15,.11,.10));d=dict(pieces=[k for k,_ in P],pal=pal,pos=[x,y,z],rotz=r,pose=pose or st(),hair=h[0],haircol=h[1])
    if skin:d['skin']=skin
    return d
def shot(out,chars,res,span,rowy=0,**k):
    return dict(dict(out=out,res=res,cam=[0,-32,5.4],focus=[0,0,2.75],lens=54,spread=max(1,span/11),chars=chars),**k)
def single(i,tag):
    o=[ch(OUT[i],x,r,p,HAIR.get(i)) for x,r,p in((0,-22,None),)]
    A=dict(cam=[0,-14,4.6],focus=[0,0,2.72],lens=70,amb=.6);return [shot(f'{tag}_front.jpg',[ch(OUT[i],0,-22,None,HAIR.get(i))],[900,1000],1,**A),shot(f'{tag}_back.jpg',[ch(OUT[i],0,205,None,HAIR.get(i))],[900,1000],1,**A),shot(f'{tag}_run.jpg',[ch(OUT[i],0,-50,run,HAIR.get(i))],[900,1000],1,**A)]
def trio(ids,tag,spp=40):
    n=len(ids);xs=[(q-(n-1)/2)*5.0 for q in range(n)];w=int(800*n);A=dict(cam=[0,-32,6.],focus=[0,0,2.80],lens=36/(n*5.0)*32.*.93,amb=.6)
    return [shot(f'{tag}_{nm}.jpg',[ch(OUT[i],x,r,p,HAIR.get(i)) for i,x in zip(ids,xs)],[w,1000],n*5,**A) for nm,r,p in(('front',-22,None),('back',205,None),('run',-50,run))]
def close(i,tag):   # front, sides, back, run front, run back
    A=dict(cam=[0,-15,4.0],focus=[0,0,2.78],lens=74,amb=.65);V=[(-12,None),(78,None),(168,None),(258,None),(-50,run),(140,run)]
    return [shot(f'_c/{tag}_{k}.jpg',[ch(OUT[i],0,r,p,HAIR.get(i))],[900,1000],1,**A) for k,(r,p) in enumerate(V)]
def save(name,shots,spp=40):json.dump(dict(spp=spp,shots=shots),open(f'{W}/src/{name}.json','w'))
if __name__=='__main__':
    nm,mode,*ids=sys.argv[1:];ids=[int(i) for i in ids];save(nm,sum([close(i,'o%02d'%i) for i in ids],[]) if mode=='close' else trio(ids,nm),32 if mode=='close' else 48)
