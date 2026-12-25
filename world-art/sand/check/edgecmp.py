import sys,numpy as np; sys.path.insert(0,r'C:\Users\matvo\Documents\Claude Game\world-art\sand\check'); import cliffs,last
T=cliffs.tris(); t=last.last(sys.argv[1]); st=float(sys.argv[2])
for l in t.split('\n')[1:]:
    y,r=l.split(':');y=float(y);D=[];A=[]
    for i,s in enumerate(r.split(',')):
        a=np.radians(22+st*i);d=np.array([np.cos(a),0,np.sin(a)]);h=cliffs.ray(T,d*250+np.array([0,y,0]),d);D.append(999 if s=='x' else float(s)-250-h);A.append(22+st*i)
    D=np.array(D);k=np.argsort(D);print(y,'mean %.2f min %.2f max %.2f  sticks out >1: %d  sinks in >1: %d of %d'%(D.mean(),D.min(),D.max(),(D<-1).sum(),(D>1).sum(),len(D)),'worst out',[int(A[q]) for q in k[:3]],'in',[(int(A[q]),round(D[q],1)) for q in k[-3:]])