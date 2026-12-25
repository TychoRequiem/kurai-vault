# joint strip for the lighter canes, one tile = one joint; overlay over the part colour (cane 126,150,66). Normal = the old smooth ring normals: tilt up above a joint, down below the next one
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); H,W=512,64; b=.066; A=np.tan(np.radians(10.5))
v=(np.arange(H)+.5)/H; w=np.where(v>.5,v-1,v); c=np.array([126,150,66])/255
s=np.where(np.abs(w)<b,np.where(w<0,1.15+.35*w/b,1.15-.20*w/b),np.interp(v,[b,1-b],[.95,.80]))
for tag,p,k in(('p08',.8,.9),):
    m=np.where(s<1,s**p,s); X=np.minimum(1,c*1.6); a=np.where(s<1,1-m,np.clip((s-1)/k,0,1)); rgb=np.where((s<1)[:,None],0,X)
    o=np.dstack([np.repeat(rgb[:,None,:],W,1),np.repeat(a[:,None,None],W,1)])[::-1]
    Image.fromarray((np.clip(o,0,1)*255).round().astype('uint8'),'RGBA').save(D+f'/cane_overlay_{tag}.png')
sl=np.where(np.abs(w)<b,A*w/b,np.interp(v,[b,1-b],[A,-A])); n=np.dstack([np.zeros(H),sl,np.ones(H)])[0]; n/=np.linalg.norm(n,axis=1)[:,None]
Image.fromarray(((np.repeat(n[:,None,:],W,1)[::-1]*.5+.5)*255).round().astype('uint8'),'RGB').save(D+'/cane_normal2.png'); print('strips ok')