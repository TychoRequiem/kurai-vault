# tostrip.py <framesdir> <out.jpg> "<ms0 strike hold slow>" <moments...> : frames of film.luau -> pictures at those moments. env CROP=x,y,w,h N=across PX=width
import sys,os,cv2,numpy as np
d,out=sys.argv[1:3]; ms0,z,hold,S=[float(x) for x in sys.argv[3].split()]; M=[float(x) for x in sys.argv[4:]]; F=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")); C=[int(v) for v in os.environ["CROP"].split(",")]
def game(f): r=f+30-ms0-z; return r/1000/S if r<0 else max(0.,(r-hold)/1000/S)
N=int(os.environ.get('N','4')); PX=int(os.environ.get('PX','480')); G=[(game(f),f) for f in F]; T=[]
for m in M:
    g,f=min(G,key=lambda x:abs(x[0]-m)-(1e-6*x[1]/1e13)); a=cv2.imread(os.path.join(d,f"{f}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]; a=cv2.resize(a,(PX,int(PX*C[3]/C[2])),interpolation=cv2.INTER_AREA); cv2.rectangle(a,(0,0),(62,20),(24,24,24),-1); cv2.putText(a,"%+.2f"%g,(6,15),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); T.append(a)
while len(T)%N: T.append(np.zeros_like(T[0]))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+N]) for i in range(0,len(T),N)]),[1,90])
