"""One Blender run for the whole valley kit: build once, export the glbs, then small check pictures (needs no second Blender)."""
import sys, os, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from east import *
t0=time.time(); say=lambda *a:print('STEP',round(time.time()-t0,1),*a,flush=True)
KITS={'eastkit_1.glb':'farm,hut,granary,sheaf,scarecrow,netrack,ricepatch,wheatpatch,dock,boat,sailboat,beacon,passgate','eastkit_2.glb':'millhouse,wheel,terraces'}
if '--only' in sys.argv: n_=sys.argv[-1]; KITS={'eastkit_'+n_+'.glb':n_}   # one changed piece: --only <name>
bpy.ops.wm.read_factory_settings(use_empty=True); M=mats4(); names=','.join(KITS.values()).split(','); R=make(names,M); say('built',len(names))
P={}
for f,ns in KITS.items():
    obs=[o for n in ns.split(',') for o in R[n]]
    for o in obs:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]
        P[o.name]=[round(x,4) for x in (c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
    export(obs,E_+'/'+f,False); say('exported',f,len(obs),'meshes')
if '--only' not in sys.argv: json.dump(P,open(E_+'/pos.json','w'))
tint(M,dict(trim=(.24,.30,.42),timber=(.48,.33,.22),tile=(.3,.33,.4),thatch=(.86,.66,.34),mudwall=(.80,.62,.42),stone=(.8,.78,.74)))
def shot(show,out,cam,look,lens):
    at=dict(show)
    for n in names:
        for o in R[n]: o.hide_render=n not in at; o.location=at.get(n,(0,0,0))
    preview(f'{E_}/{out}',cam,look,lens,(800,480)); say('picture',out)
if '--only' in sys.argv: shot([(n_,(0,0,0))],'chk_only.jpg',(-14,-22,9),(0,0,2),34); sys.exit()
shot([('farm',(0,0,0)),('hut',(42,0,0))],'chk_farm.jpg',(-6,-80,13),(18,0,11),30)
shot([('millhouse',(0,0,0)),('wheel',(-24,0,28))],'chk_mill.jpg',(40,-120,30),(-6,0,32),30)
