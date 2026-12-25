"""world triangles + rays against what is drawn. import world; W=world.World(workdir); W.ray(o,d,maxdist) -> (dist, point, normal, 'folder/i/model/part')"""
import json,numpy as np
class World:
    def __init__(s,S,box=None,skip=()):
        J=json.load(open(S+'/inst.json')); V=np.fromfile(S+'/v.bin','<f4').reshape(-1,3);T=np.fromfile(S+'/t.bin','<i4').reshape(-1,3); A=[];s.n=[];I=[]
        for p in J['parts']:
            if p[10] or f'{p[1]}/{p[3]}' in skip: continue
            pos=np.array(p[6]);r=np.linalg.norm(p[8])/2
            if box is not None and (pos[0]+r<box[0] or pos[0]-r>box[1] or pos[2]+r<box[2] or pos[2]-r>box[3]): continue
            vo,vn,to,tn,_=J['idx'][p[5]]; w=(V[vo:vo+vn]*p[8])@np.array(p[7]).reshape(3,3).T+pos; A.append(w[T[to:to+tn]].astype('f4')); I.append(np.full(tn,len(s.n),'i4')); s.n.append(f'{p[1]}/{p[2]}/{p[3]}/{p[4]}')
        s.t=np.concatenate(A);s.i=np.concatenate(I); s.e1=s.t[:,1]-s.t[:,0];s.e2=s.t[:,2]-s.t[:,0]
    def ray(s,o,d,m=100,ok=None):
        o=np.asarray(o,'f4');d=np.asarray(d,'f4');d=d/np.linalg.norm(d);h=np.cross(d,s.e2);a=(s.e1*h).sum(1);f=1/np.where(abs(a)<1e-9,1e9,a);q=o-s.t[:,0];u=f*(q*h).sum(1);g=np.cross(q,s.e1);v=f*(g@d);t=f*(s.e2*g).sum(1)
        k=(abs(a)>1e-9)&(u>=-1e-5)&(v>=-1e-5)&(u+v<=1.00001)&(t>1e-3)&(t<m)
        for j in np.where(k)[0][np.argsort(t[k])]:
            if ok and not ok(s.n[s.i[j]]): continue
            n=np.cross(s.e1[j],s.e2[j]);n/=np.linalg.norm(n)+1e-12; n=n if n@d<0 else -n; return float(t[j]),(o+d*t[j]).round(2).tolist(),n.round(2).tolist(),s.n[s.i[j]]
        return None
