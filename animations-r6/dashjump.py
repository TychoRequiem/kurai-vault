"""sprint -> dash -> sprint, simulated at 60 fps with the fades of the game; prints joint jumps at the transitions, before and after"""
import sys, os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np, r6
from r6 import q_of, m_of, slerp, angle
C=lambda n: r6.Clip(os.path.join(os.path.dirname(os.path.abspath(__file__)),'export',n+'.rbxmx'))
J=['RootJoint','Neck','Right Shoulder','Left Shoulder','Right Hip','Left Hip']
def mix(a,b,w): return {j: r6.lerp(a[j],b[j],w) if j in b else a[j] for j in J}
def d(a,b): return max(angle(a[j][0],b[j][0]) for j in J)
def run(sp,dashes,fin,fout,stop,sync,p0,rate=1.):
    out=[]; pos=p0; T=stop+fout+.3; n=0; off=None; best=dashes[0]
    if len(dashes)>1:
        cd=lambda c:abs((pos-c+.2)%.4-.2); best=min(dashes,key=lambda k:cd(k[1]))
    clip,st,end=best; prev=[sp.pose(pos-1/60)]; 
    for i in range(int(T*60)+1):
        t=i/60; pos=(pos+rate/60)%.4
        if sync and off is None and t>=stop: pos=(end+(t-.4))%.4; off=1
        w=np.clip(t/fin,0,1) if t<stop else np.clip(1-(t-stop)/fout,0,1)
        out.append(mix(sp.pose(pos),clip.pose(min(t,clip.length-1e-4)),w) if w>0 else sp.pose(pos))
    F=[d(a,b) for a,b in zip(prev+out,out)]; a=round(fin*60)+1; b0=int(stop*60); k=round(fout*60)+2
    return d(sp.pose(p0),clip.pose(0)),d(clip.pose(min(stop+fout/2,clip.length-1e-4)),sp.pose((end+stop+fout/2-.4)%.4 if sync else p0+stop)),max(F[:a+1]),max(F[b0:b0+k]),max(angle(clip.pose(x/60)['RootJoint'][0],sp.pose(0)['RootJoint'][0]) for x in range(20,int(min(clip.length,stop+.02)*60)))
S2=C('Sprint2'); O=C('DashForward'); N=[(C('DashForward2'),.07,.245),(C('DashForward2L'),.27,.445)]
P=np.arange(0,.4,.0125)
for tag,a in (('before',(S2,[(O,0,0)],.05,.05,.45,False)),('after',(S2,N,.10,.13,.40,True))):
    R=np.array([run(*a,p) for p in P]); print(tag,'pose gap in/out %.0f/%.0f deg, fastest frame in/out %.0f/%.0f deg, torso away from sprint in the recovery %.0f deg (mean over run phases); worst in/out frame %.0f/%.0f'%(*R.mean(0),R[:,2].max(),R[:,3].max()))
print('sprint itself, fastest frame %.0f'%max(d(S2.pose(i/60),S2.pose((i+1)/60)) for i in range(24)))