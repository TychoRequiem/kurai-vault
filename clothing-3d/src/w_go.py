"""python w_go.py <res> <trio|close> <shotname> outfits... : build + bake the atlases of these outfits, then pictures. outfit n uses atlas chr(64+n)"""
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
