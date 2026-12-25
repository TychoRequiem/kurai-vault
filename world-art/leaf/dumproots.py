"""prints collider segments (roblox-local x,y,z,r) for the landmark: trunk + roots"""
import env, random
from env import *
TILE.update(rope=4,cloth=8,cloth2=8,trimcloth=8,bronze=8,leafcore=8,dark=8,paper=8)
out=[]; o=Kit.tube
def tube(s,mat,pts,rad,seg=10,*a,**k):
    if mat=='bark' and seg in(26,10) and len(pts) in(13,27):
        R=[(r(0) if callable(r) else r) for r in rad]; st=2
        out.append([(round(p[0],1),round(p[2],1),round(-p[1],1),round(R[i]*(1.0 if seg==26 else .95),1)) for i,p in enumerate(pts) if i%st==0])
    return o(s,mat,pts,rad,seg,*a,**k)
Kit.tube=tube; random.seed(sum(map(ord,'landmark'))); landmark()
print('DUMP{'+','.join('{'+','.join('{%s,%s,%s,%s}'%p for p in q)+'}' for q in out)+'}')
