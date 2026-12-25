"""foot of the real cliff faces (visible triangles) around the village: x,z,normal per direction, for the loose rocks"""
import sys,numpy as np
S=r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand'; sys.path.insert(0,r'C:\Users\matvo\Documents\Claude Game\world-art\sand\check')
import world,json
J=json.load(open(S+'/inst.json')); W=world.World(S); keep=np.array([n.startswith('Cliffs/') and 'scree' not in n for n in W.n]); m=keep[W.i]; m&=(W.t[:,:,1].min(1)<312)
W.t=W.t[m];W.i=W.i[m];W.e1=W.e1[m];W.e2=W.e2[m]; print('tris',len(W.t)); o=[]
for i in range(120):
    a=i/120*2*np.pi; d=[np.cos(a),0,np.sin(a)]; best=None
    r=W.ray([2600+130*d[0],304.5,24000+130*d[2]],d,460)
    if r: o.append('{%.1f,%.1f,%.2f,%.2f}'%(r[1][0],r[1][2],r[2][0],r[2][2]))
print('F={'+','.join(o)+'}')
