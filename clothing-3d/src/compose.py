"""compose final maps from raw bakes: python compose.py <atlas> [finalres]"""
import numpy as np,sys,os
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1];FR=int(sys.argv[2]) if len(sys.argv)>2 else 1024
z=np.load(f'{ROOT}/src/{A}_raw.npz');g={k:z[k].astype(np.float32)[::-1] for k in z.files};n=g['COL'].shape[0];k=n//FR
def ds(a):return a.reshape(FR,k,FR,k,-1).mean((1,3)) if k>1 else a
ao=np.clip(g['AO'][...,:1],0,1);col=np.clip(g['COL'],0,4);T=g['PRM'][...,2:3]
aom=.22+.78*ao**1.35; warm=np.where(T>.5,1.,1.);col=col*aom*warm
srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,1e-6,None)**(1/2.4)-.055)
_t=.25;_m=(1-T)+T*_t;tgt=ds(col*_m);T=ds((T>.5).astype(np.float32));col=tgt/((1-T)+T*_t);rough=ds(np.clip(g['PRM'][...,:1]+(1-ao)*.12,0,1));met=ds(g['PRM'][...,1:2]);nr=ds(g['NRM'])*2-1;nr/=np.maximum(np.linalg.norm(nr,axis=-1,keepdims=True),1e-6)
o8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
os.makedirs(ROOT+'/textures',exist_ok=True);p=f'{ROOT}/textures/{A}'
Image.fromarray(np.concatenate([o8(srgb(np.clip(col,0,1))),o8(T)],-1),'RGBA').save(p+'_color_tint.png')
Image.fromarray(o8(nr*.5+.5)).save(p+'_normal.png');Image.fromarray(o8(rough)[...,0]).save(p+'_roughness.png');Image.fromarray(o8(met)[...,0]).save(p+'_metalness.png');print('maps',FR)

# game-ready copies; a plain coloured map too when a tint is given: atlas -> hex
import json,shutil
T_={'vestleaf':('vest-leaf','#4F7257')}
nm,hx=T_.get(A,(A,None))
if hx:
    lin=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    t=np.array([lin(int(hx[i:i+2],16)/255) for i in(1,3,5)]);Image.fromarray(o8(srgb(np.clip(col*((1-T)+T*t),0,1)))).save(f'{ROOT}/ready/{nm}_color.png')
for x in('color_tint','normal','roughness','metalness'):shutil.copy(p+f'_{x}.png',f'{ROOT}/ready/{nm}_{x}.png')
