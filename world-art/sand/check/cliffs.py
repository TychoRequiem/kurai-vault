"""drawn cliff faces from the glb files: tris() -> triangles in studs from the village centre, ray(o,d)"""
import json,struct,numpy as np
W=r'C:\Users\matvo\Documents\Claude Game\world-art\sand'
def glb(f,want='strata'):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]; out={}
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]; k={'SCALAR':1,'VEC3':3}[a['type']]; return np.frombuffer(B,t,a['count']*k,o).reshape(-1,k)
    for m in J['meshes']:
        if want in m['name']: p=m['primitives'][0]; out[m['name']]=(acc(p['attributes']['POSITION']),acc(p['indices']).reshape(-1,3))
    return out
def tris(files=('sand_l1','sand_l2','sand_l3')):
    T=[]
    for f in files:
        P=json.load(open(f'{W}/pos_{f}.json'))
        for n,(v,i) in glb(f'{W}/{f}.glb').items(): ox,oz=P[n][6:8]; T.append(np.stack([ox-v[:,0],v[:,1],oz-v[:,2]],1)[i])
    return np.concatenate(T)
def ray(T,o,d):
    e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];h=np.cross(d,e2);a=(e1*h).sum(1);f=1/np.where(abs(a)<1e-9,1e9,a);q=o-T[:,0];u=f*(q*h).sum(1);g=np.cross(q,e1);v=f*(g@d);t=f*(e2*g).sum(1);k=(abs(a)>1e-6)&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1.00001)&(t>1e-3)
    return t[k].min() if k.any() else None
def open_edges(v,i):
    _,k=np.unique(v.round(3),axis=0,return_inverse=True); k=k.reshape(-1); t=k[i]; t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]; e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); a={}
    for x,y in e: a[(x,y)]=a.get((x,y),0)+1
    return sum(1 for (x,y),n in a.items() if a.get((y,x),0)!=n)
