exec(open(r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src\_wfix.py",encoding='utf-8-sig').read().split("ed('w_kit.py'")[0])
s=open(S+'/w_looks.py',encoding='utf-8-sig').read().replace('obi_swords','obi_sword');open(S+'/w_looks.py','w',encoding='utf-8').write(s)
ed('w_shots.py',("def save(","""def close(i,tag):   # front, sides, back, run front, run back
    A=dict(cam=[0,-15,4.0],focus=[0,0,2.78],lens=74,amb=.65);V=[(-12,None),(78,None),(168,None),(258,None),(-50,run),(140,run)]
    return [shot(f'_c/{tag}_{k}.jpg',[ch(OUT[i],0,r,p,HAIR.get(i))],[900,1000],1,**A) for k,(r,p) in enumerate(V)]
def save("""),("    nm,mode,*ids=sys.argv[1:];ids=[int(i) for i in ids];save(nm,single(ids[0],nm) if mode=='single' else trio(ids,nm))","    nm,mode,*ids=sys.argv[1:];ids=[int(i) for i in ids];save(nm,sum([close(i,'o%02d'%i) for i in ids],[]) if mode=='close' else trio(ids,nm),32 if mode=='close' else 48)"))
open(S+'/w_go.py','w',encoding='utf-8').write('''"""python w_go.py <res> <trio|close> <shotname> outfits... : build + bake the atlases of these outfits, then pictures. outfit n uses atlas chr(64+n)"""
import sys,os,subprocess,json
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));W=os.path.dirname(D)+'/wardrobe';R=os.path.dirname(D)+'/renders';res,mode,nm,*ids=sys.argv[1:];os.makedirs(R+'/_c',exist_ok=True)
AT=[chr(64+int(i)) for i in ids]
if res!='0':print(subprocess.run([sys.executable,D+'/w_build.py']+AT,capture_output=True,text=True).stdout)
subprocess.run([sys.executable,D+'/w_shots.py',nm,mode]+ids);I=json.load(open(W+'/src/info.json'));os.environ['WRES']=res
if res!='0':
    for a in AT:subprocess.run([sys.executable,D+'/w_q.py','bake','w'+a]+[k for k in I if I[k].get('atlas')==a and I[k]['slot']!='-'])
subprocess.run([sys.executable,D+'/w_q.py','render',nm+'.json'])
if mode=='close':
    for i in ids:
        im=Image.new('RGB',(2700,2000))
        for k in range(6):im.paste(Image.open(f'{R}/_c/o{int(i):02d}_{k}.jpg'),(k%3*900,k//3*1000))
        im.save(f'{R}/_c/o{int(i):02d}.jpg',quality=90)
''')
