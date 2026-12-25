# strip.py <framesdir> <t0 ms of the strike> <slow> <out.jpg> [moments...]   film frames of tools/film.ps1 -> one picture, 6 across. Crop to the game view.
import sys,os,cv2,numpy as np
d,t0,slow,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
M=[float(x) for x in sys.argv[5:]] or [-.40,-.10,-.04,.01,.04,.075,.095,.12,.15,.18,.20,.225,.26,.29,.32,.36,.40,.45,.50,.56,.63,.70,.80,.90]
F=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")); im0=cv2.imread(os.path.join(d,f"{F[0]}.jpg")); print(im0.shape,len(F),"frames",len(F)/((F[-1]-F[0])/1000))
C=os.environ.get("CROP"); C=[int(v) for v in C.split(",")] if C else [0,0,im0.shape[1],im0.shape[0]]
T=[]
for m in M:
    f=min(F,key=lambda x:abs(x-(t0+m*1000*slow))); a=cv2.imread(os.path.join(d,f"{f}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]; a=cv2.resize(a,(320,int(320*C[3]/C[2])),interpolation=cv2.INTER_AREA); cv2.putText(a,"%+.2f"%((f-t0)/1000/slow),(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); T.append(a)
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T)//6*6,6)]),[1,90])
