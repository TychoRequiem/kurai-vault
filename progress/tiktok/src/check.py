"""check.py : each finished video: size, length, sudden jumps of light inside a shot, dark or frozen frames"""
import sys,glob,cv2,numpy as np,subprocess
sys.path.insert(0,r'C:\Users\matvo\Documents\Claude Game\progress\tiktok\src'); import cut
for k,(name,e) in cut.EDITS.items():
    f=f'{cut.O}\\tiktok-{k}-{name}.mp4'; c=cv2.VideoCapture(f)
    if not c.isOpened(): continue
    v=[]; prev=None; d=[]
    while True:
        ok,a=c.read()
        if not ok: break
        g=cv2.resize(a,(108,192),interpolation=cv2.INTER_AREA).astype(np.float32); v.append(g.mean()); d.append(0 if prev is None else np.abs(g-prev).mean()); prev=g
    cuts=set(np.cumsum([round(s[2]*18) for s in e['shots']])); v=np.array(v); j=[(i,round(float(v[i]-v[i-1]),1)) for i in range(1,len(v)) if abs(v[i]-v[i-1])>4 and i not in cuts]; z=[i for i in range(1,len(d)) if d[i]<.02]
    i=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,pix_fmt,r_frame_rate:format=duration,size','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
    print(k,name,i,'frames',len(v),'jumps',j[:12],'frozen',len(z),z[:5])
