# casts.py <framesdir> <first ms> <period> <out.jpg> <moments...>: one picture per cast (film.luau, B.casts) -> strip, 6 across. CROP=x,y,w,h
import sys,os,cv2,numpy as np
d,first,per,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; M=[float(x) for x in sys.argv[5:]]
F=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")); C=[int(v) for v in os.environ.get("CROP","12,205,1424,763").split(",")]; T=[]
for i,m in enumerate(M):
    w=first+i*per; f=min(F,key=lambda x:abs(x-w-50)); assert abs(f-w-50)<150,(m,f-w); a=cv2.imread(os.path.join(d,f"{f}.jpg"))[C[1]:C[1]+C[3],C[0]:C[0]+C[2]]
    a=cv2.resize(a,(320,int(320*C[3]/C[2])),interpolation=cv2.INTER_AREA); cv2.putText(a,"%+.2f"%m,(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); T.append(a)
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T)//6*6,6)]),[1,90])
