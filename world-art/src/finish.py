"""python finish.py name...  raw npy -> materials/<name>/{color,normal,roughness,metalness}.png + 3x3 check"""
import sys, os, json, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
W=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(W,'..','materials')
# name: (StudsPerTile, relief in studs, cavity, edge light)
P={'old_timber':(8,.16,.55,.35),'charred_timber':(8,.22,.6,.5),'plaster_clean':(14,.10,.35,.25),'plaster_stained':(14,.20,.5,.35),
'clay_tiles':(9,.75,.75,.45),'thatch':(10,.60,.75,.4),'cobble_dry':(10,.45,.50,.35),'cobble_wet':(10,.38,.45,.30),'packed_dirt':(16,.35,.5,.35),
'mud':(16,.45,.5,.35),'grass':(12,.45,.8,.3),'moss_rock':(16,1.0,.7,.5),'cliff_rock':(40,3.6,.7,.30),'sand':(16,.40,.5,.35),'snow':(18,.50,.25,.2),
'dark_iron':(6,.08,.5,.5),'paper_screen':(6,.16,.5,.3)}
def finish(n):
    spt,rel,cav,edge=P[n]; a=np.load(f'{W}/raw/{n}.npy').astype(np.float32); R=a.shape[0]//2
    a=a.reshape(R,2,R,2,6).mean((1,3)); col,h,ro,me=a[...,:3],a[...,3],a[...,4],a[...,5]
    c=sum(w*(h-gf(h,s,mode='wrap')) for s,w in((3,1.),(10,.9),(28,.6)))
    c=c/(np.percentile(abs(c),98)+1e-5); dark=np.clip(-c,0,1); li=np.clip(c,0,1)
    col=col*(1-cav*dark[...,None]**.9)*np.array([1,.99,1.])+0; col=col+(edge*.35*li[...,None]**1.5)*np.array([1,.95,.85])*(col+.12)
    px=R/spt*rel; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*px; gy=(np.roll(h,1,0)-np.roll(h,-1,0))/2*px   # +Y up (OpenGL)
    N=np.dstack([-gx,-gy,np.ones_like(h)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
    ro=np.clip(ro+.10*dark,0.03,1); d=f'{M}/{n}'; os.makedirs(d,exist_ok=True); u8=lambda v:(np.clip(v,0,1)*255+.5).astype(np.uint8)
    I={'color':u8(col),'normal':u8(N*.5+.5),'roughness':u8(ro),'metalness':u8(me)}
    for k,v in I.items(): Image.fromarray(v).save(f'{d}/{n}_{k}.png',optimize=True)
    L=np.array([-.5,.55,.67]); L/=np.linalg.norm(L); s=np.clip((N*L).sum(2),0,1); H=np.clip((N*(L+[0,0,1])/np.linalg.norm(L+[0,0,1])).sum(2),0,1)**60*(1-ro)*.8
    lit=np.clip(col*(.35+.95*s[...,None])+H[...,None],0,1); Image.fromarray(u8(lit)).save(f'{W}/raw/{n}_lit.png')
    im=Image.fromarray(u8(np.tile(lit,(3,3,1)))).resize((1024,1024),Image.LANCZOS); im.save(f'{W}/raw/{n}_3x3.jpg',quality=88)
    print(n,'seam',round(float(abs(col[:,0]-col[:,-1]).mean()/abs(col[:,1:]-col[:,:-1]).mean()),2),round(float(abs(col[0]-col[-1]).mean()/abs(col[1:]-col[:-1]).mean()),2),'avg',col.mean((0,1)).round(2))
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n not in P: continue
        finish(n)
        if 'timber' in n or n in('clay_tiles','thatch'):   # grain-along-U twin: rotate the picture and the normal vector 90 degrees
            d=f'{M}/{n}_h'; os.makedirs(d,exist_ok=True)
            for k in('color','normal','roughness','metalness'):
                v=np.rot90(np.asarray(Image.open(f'{M}/{n}/{n}_{k}.png')))
                if k=='normal': v=np.dstack([255-v[...,1],v[...,0],v[...,2]])
                Image.fromarray(np.ascontiguousarray(v)).save(f'{d}/{n}_h_{k}.png',optimize=True)
    import shutil; shutil.copytree(M,os.path.join(W,'..','ready'),dirs_exist_ok=True)
