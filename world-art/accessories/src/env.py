import json,struct,numpy as np,glob
D=r'C:\Users\matvo\Documents\Claude Game\world-art\clothing\models\\'
C={}
for f in ('hq','hq2','hq3','hq4','hq5'): C.update(json.load(open(D+f+'_parts.json')))
def load(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]; out={}
    for m in J['meshes']:
        a=J['accessors'][m['primitives'][0]['attributes']['POSITION']]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0)
        out[m['name']]=np.frombuffer(B,'<f4',a['count']*3,o).reshape(-1,3).astype(float)
    return out
M={}
for s in 'vcgfxyzwklr': M.update(load(D+'hq_%s.glb'%s))
print(sorted(M))
for n in ('Vest','ShortJacket','HighCoat','LapelVest','Coat','ChestArmor','ShirtBody','Belt','Sash','WideSash','Sleeve','SleeveLong','RobeSleeve','ArmGuard','ArmWrap','Trouser','LongLeg','Boots','ShinTape','Sandal','Collar','Hood','ThighPouch','SkirtShortR'):
    if n not in M or n not in C: print('no',n); continue
    V=M[n]+np.array(C[n]['center']); print('##',n,C[n]['tris'])
    ys=np.linspace(V[:,1].min(),V[:,1].max(),9); r=[]
    for a,b in zip(ys[:-1],ys[1:]):
        q=V[(V[:,1]>=a)&(V[:,1]<=b)]
        mid=q[np.abs(q[:,0])<.35] if len(q) else q
        if len(q): r.append('y%.2f x%.2f..%.2f z%.2f..%.2f'%((a+b)/2,q[:,0].min(),q[:,0].max(),q[:,2].min(),q[:,2].max()))
    print(' | '.join(r))
