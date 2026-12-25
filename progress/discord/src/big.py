import glob,os
from PIL import Image
r=r'C:\Users\matvo\Documents\Claude Game'
o=[]
for d in ('shots','world-art','branding/work/raw','progress/map','progress/inspect','progress/in-game','progress/ui','ui-gritty/work/raw','places','movement'):
    for e in ('png','jpg'):
        for f in glob.glob(os.path.join(r,d,'**','*.'+e),recursive=True):
            if 'clothing' in f or 'templates' in f: continue
            try: s=Image.open(f).size
            except Exception: continue
            if s[0]>=1400 and 1.6<s[0]/s[1]<2.5: o.append((f[len(r)+1:],s))
for f,s in o: print(f,s)
