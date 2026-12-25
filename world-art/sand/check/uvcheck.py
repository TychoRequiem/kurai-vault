"""stretched textures: per triangle the two singular values of uv->metres. reports meshes where much area is stretched >3x in one direction or has a texture size far from the usual one of its material"""
import json,struct,glob,os,numpy as np,re
D=r'C:\Users\matvo\Documents\Claude Game\world-art\sand'; best={}
for f in sorted(glob.glob(D+r'\*.glb'),key=os.path.getmtime):
    b=open(f,'rb').read()
    if b[:4]!=b'glTF': continue
    n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); return np.frombuffer(B,t,a['count']*c,o).reshape(-1,c)
    for nd in J.get('nodes',[]):
        if 'mesh' not in nd: continue
        for p in J['meshes'][nd['mesh']]['primitives']:
            A=p['attributes']
            if 'TEXCOORD_0' not in A: continue
            best[nd['name']]=(os.path.basename(f),acc(A['POSITION']).astype('f8'),acc(A['TEXCOORD_0']).astype('f8'),acc(p['indices']).reshape(-1,3).astype(int))
R=[]
for k,(f,P,U,I) in best.items():
    e1=P[I[:,1]]-P[I[:,0]];e2=P[I[:,2]]-P[I[:,0]]; ar=np.linalg.norm(np.cross(e1,e2),axis=1)/2; g=ar>.02
    if not g.any(): continue
    e1,e2,ar,I=e1[g],e2[g],ar[g],I[g]; L=np.linalg.norm(e1,axis=1); x=e1/L[:,None]; a=(e2*x).sum(1); h=2*ar/L
    u1=U[I[:,1]]-U[I[:,0]];u2=U[I[:,2]]-U[I[:,0]]; J1=u1/L[:,None]; J2=(u2-J1*a[:,None])/h[:,None]
    s=np.linalg.svd(np.stack([J1,J2],2),compute_uv=False); R.append((k,f,ar,s[:,0],s[:,1],P[I].mean(1)))
M={}
for k,f,ar,a,b,c in R: M.setdefault(re.split(r'__|\.',k)[-1],[]).append((ar,np.sqrt(a*b)))
med={}
for m,v in M.items():
    ar=np.concatenate([x[0] for x in v]);d=np.concatenate([x[1] for x in v]);o=np.argsort(d); med[m]=d[o][np.searchsorted(np.cumsum(ar[o]),ar.sum()/2)]
print('meshes',len(R),{k:round(1/max(v,1e-6),1) for k,v in med.items()})
out=[]
for k,f,ar,a,b,c in R:
    m=re.split(r'__|\.',k)[-1]; an=a/np.maximum(b,1e-6); d=np.sqrt(a*b)/med[m]; bad=(an>3.5)|(d<.3); s=ar[bad].sum()
    if s>12 and f!='sand_m1.glb' and not k.startswith(('wall1','wall2','wall3','wall0')): j=np.argmax(np.where(bad,ar,0)); out.append((s,s/ar.sum(),k,f,'worst an %.1f d %.2f at %s area %.0f'%(an[j],d[j],np.round(c[j],1).tolist(),ar[j])))
for x in sorted(out,key=lambda z:-z[0])[:60]: print('%.0f %.0f%% %s %s %s'%(x[0],100*x[1],*x[2:]))

