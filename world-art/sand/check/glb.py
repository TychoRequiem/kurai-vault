"""glb reader + matching of Roblox mesh ids to source meshes"""
import json,struct,glob,os,pickle,numpy as np
W=r'C:\Users\matvo\Documents\Claude Game\world-art'; S=os.path.dirname(os.path.abspath(__file__))
def read(f):
    d=open(f,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[28+n:]; out={}
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); ty={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        return np.frombuffer(b,ty,a['count']*c,o).reshape(-1,c)
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        P=[];T=[];o=0
        for p in j['meshes'][nd['mesh']]['primitives']: v=acc(p['attributes']['POSITION']).astype(float); t=acc(p['indices']).reshape(-1,3).astype(int); P.append(v);T.append(t+o);o+=len(v)
        P=np.concatenate(P);T=np.concatenate(T)
        s=np.array(nd.get('scale',[1,1,1]));P=P*s
        out[nd['name']]=(P,T)
    return out
if __name__=='__main__':
    L=[]
    for f in glob.glob(W+'/sand/*.glb')+glob.glob(W+'/leaf/*.glb'):
        for n,(P,T) in read(f).items(): L.append((os.path.basename(f),n,P,T,np.ptp(P,axis=0)))
    MT={os.path.basename(x):os.path.getmtime(x) for x in glob.glob(W+'/sand/*.glb')}; M={};miss=[]
    for l in open(S+'/meshes.txt',encoding='utf-8-sig'):
        q=l.split()
        if len(q)<5: continue
        i,m,d=q[0],q[1],np.array(list(map(float,q[2:5]))); best=[]
        for f,n,P,T,e in L:
            err=np.abs(e-d).max()
            if err<.02: best.append((n.split('__')[-1]!=m,err,f,n,P,T))
        best.sort(key=lambda b:(b[0],-MT.get(b[2],0),b[1]))
        if best and not best[0][0]: b=best[0]; M[i]=(m,b[2],b[3],b[4],b[5])
        else: miss.append((i,m,d.round(2).tolist(),[(b[2],b[3]) for b in best[:2]]))
    print(len(M),'matched',len(miss),'missing')
    for x in miss:
        if x[1]!='NoClimb': print(x)
    pickle.dump(M,open(S+'/meshes.pkl','wb'))
