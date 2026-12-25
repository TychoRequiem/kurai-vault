# tofilm.py <framesdir> <out.mp4> <speed> <view> [view ...]   view = ms0,strike,hold . Frames of film.luau -> film at the game's own speed (speed 1) or slower. CROP=x,y,w,h
import sys,os,cv2,numpy as np,subprocess
d,out,sp=sys.argv[1],sys.argv[2],float(sys.argv[3]); C=[int(v) for v in os.environ.get("CROP","12,205,1424,763").split(",")]; F=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")); S=24.; w,h=1280,int(1280*C[3]/C[2])//2*2
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r","50","-i","-","-pix_fmt","yuv420p","-crf","17",out],stdin=subprocess.PIPE)
for v in sys.argv[4:]:
    ms0,z,hold=[float(x) for x in v.split(",")]; G=[]
    for f in F:
        r=f+30-ms0-z; g=r/1000/S if r<0 else max(0.,(r-hold)/1000/S)
        if -1.2<=g<=1.0: G.append((g,f))
    k=np.array([g for g,_ in G]); t=-1.15
    while t<1.0:
        i=int(np.clip(np.searchsorted(k,t+.004)-1,0,len(k)-1)); a=cv2.imread(os.path.join(d,f"{G[i][1]}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]; p.stdin.write(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).tobytes()); t+=.02*sp
p.stdin.close(); p.wait(); print(out,os.path.getsize(out)//1024,"KB")
