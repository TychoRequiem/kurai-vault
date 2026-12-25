"""Opaque tileable leaf-tongue texture for the puffs (own drawing, no alpha): tex/puff_color.png + tex/puff_normal.png. python leaftex4.py"""
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); N=1024; OUT=512; rng=np.random.default_rng(4)
H=np.full((N,N),-1.0); C=np.full((N,N),.40)
COLS,ROWS=9,11; cw,ch=N/COLS,N/ROWS
for r in range(ROWS):
    for c in range(COLS):
        for extra in range(2):
            cx=(c+.5*(r%2)+rng.uniform(-.30,.30)+(.5 if extra else 0))*cw; cy=(r+rng.uniform(-.25,.25)+(.4 if extra else 0))*ch
            L=ch*rng.uniform(1.45,1.95)*(.8 if extra else 1); W=cw*rng.uniform(.30,.40)*(.85 if extra else 1); a=rng.normal(0,.30); bend=rng.uniform(-.25,.25); tone=rng.uniform(-.07,.07); hh=rng.uniform(0,.35)
            m=int(L*1.2); ys,xs=np.mgrid[-m:m+1,-m:m+1]; X=xs*np.cos(a)+ys*np.sin(a); Y=-xs*np.sin(a)+ys*np.cos(a)
            t=Y/L+.5; ok=(t>0)&(t<1); tt=np.clip(t,0,1); w=W*np.power(np.sin(np.pi*np.power(tt,.80)*.985+.015),.62); x=(X-bend*L*(tt-.5)**2)/np.maximum(w,1e-3); ins=ok&(np.abs(x)<1)
            h=tt+hh-.22*x*x
            edge=np.clip((1-np.abs(x))/.16,0,1); rib=np.exp(-(x/.09)**2)*.07*(1-tt); col=(.60+.40*np.power(tt,.8)+tone)*(.80+.20*edge)-rib-.07*(x>0)
            gy=(int(cy)+ys)%N; gx=(int(cx)+xs)%N; cur=H[gy,gx]; win=ins&(h>cur)
            C[gy[win],gx[win]]=col[win]; H[gy[win],gx[win]]=h[win]
H=np.where(H<0,0,H)
def blur(a,k):
    f=np.fft.fftfreq(N)*N; g=np.exp(-(f**2)/(2*(N/(2*np.pi*k))**2)); return np.real(np.fft.ifft2(np.fft.fft2(a)*g[:,None]*g[None,:]))
ao=np.clip((blur(H,14)-H)*.55,0,.35); C=np.clip(blur(C-ao,1.2),0,1); C=np.clip(C/np.percentile(C,94),.36,1)**.72
h=blur(H,2.2)*26; dx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; dy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; n=np.dstack([-dx*.55,dy*.55,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
os.makedirs(D+'/tex',exist_ok=True)
# slightly warm light, slightly cool dark; the green itself comes from the vertex colour
rgb=np.dstack([C**1.06,C,C**1.12]); Image.fromarray((rgb*255).astype('uint8')).resize((OUT,OUT),Image.LANCZOS).save(D+'/tex/puff_color.png')
# game version: Roblox lays the picture over part colour x vertex colour by alpha -> clear where the green shows, dark in the gaps, a little light on the tips
dk=np.clip((.95-C)/.95*1.75,0,.88); lt=np.clip((C-.95)/.05,0,1)*.15; al=np.where(C<.95,dk,lt); s=np.where(C<.95,1.0,0.0)
rgba=np.dstack([s*18+(1-s)*226,s*44+(1-s)*236,s*30+(1-s)*150,al*255]); Image.fromarray(rgba.astype('uint8'),'RGBA').resize((OUT,OUT),Image.BOX).save(D+'/tex/puff_over.png')
Image.fromarray(((n*.5+.5)*255).astype('uint8')).resize((OUT,OUT),Image.LANCZOS).save(D+'/tex/puff_normal.png'); print('mean',C.mean())
