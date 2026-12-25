"""solid cores inside the cliffs, up to 600 above the ground: near face behind everything drawn, from cliff_path.json + glb"""
import json,sys,numpy as np; sys.path.insert(0,r'C:\Users\matvo\Documents\Claude Game\world-art\sand\check'); import cliffs
W=cliffs.W; J=json.load(open(W+'/cliff_path.json')); p=np.array(J['p']); n=np.array(J['n']); d=np.array(J['d']); T=cliffs.tris(); V=T.reshape(-1,3); V=np.unique(V.round(2),axis=0); out=[]
for s in range(J['ns']*2):
    a=s*J['seg']//2; b=a+J['seg']//2; m=(p[a]+p[b])/2; t=p[b]-p[a]; L=np.linalg.norm(t); t/=L; N=np.array([t[1],-t[0]]); N=N if N@n[(a+b)//2]>0 else -N
    # front face depth inside this strip (vertices below 186, nearer than 60 % of the depth)
    q=V[:,[0,2]]-m; u=q@t; v=q@N; k=(abs(u)<L/2+2)&(V[:,1]<186)&(V[:,1]>-10); dep=d[a:b+1].min(); vv=v[k]; near=np.percentile(vv[vv<dep*.62],99.5) if (vv<dep*.62).any() else dep*.5; near=min(near+3,dep-7); far=max(dep-2,near+4)
    c=m+N*(near+far)/2; out.append([round(float(x),1) for x in (c[0],c[1],L+6,far-near,np.degrees(np.arctan2(N[0],N[1])))])
print('{'+','.join('{'+','.join('%g'%x for x in o)+'}' for o in out)+'}')