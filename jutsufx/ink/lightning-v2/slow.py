# slow.py <framesdir> <ms0> <real ms of the strike> <hold ms> <slow> <out.jpg> <moments...>: frames of B.film (film.luau) -> strip. The clock stood still for <hold> ms at the strike.
import sys,os,cv2,numpy as np
d,ms0,z,hold,S,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; M=[float(x) for x in sys.argv[7:]]
F=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")); C=[int(v) for v in os.environ.get("CROP","12,205,1424,763").split(",")]
def game(f): r=f+30-ms0-z; return r/1000/S if r<0 else max(0.,(r-hold)/1000/S)
N=int(os.environ.get('N','6')); PX=int(os.environ.get('PX','320')); G=[(game(f),f) for f in F]; T=[]
for m in M:
    g,f=min(G,key=lambda x:abs(x[0]-m)); a=cv2.imread(os.path.join(d,f"{f}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]; a=cv2.resize(a,(PX,int(PX*C[3]/C[2])),interpolation=cv2.INTER_AREA); cv2.putText(a,"%+.3f"%g,(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); T.append(a)
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+N]) for i in range(0,len(T)//N*N,N)]),[1,90])

