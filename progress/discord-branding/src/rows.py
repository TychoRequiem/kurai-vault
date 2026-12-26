"""Rows of outfits on a plain dark wall: exact cut-out from a picture with a black and one with a white wall. python rows.py <folder with png and log.txt>"""
import sys,os,bisect
from brand import *
X0,Y0,X1,Y1=3,196,1270,866
def load3(d):
    L=[l.split() for l in open(d+'/log.txt',encoding='utf-8-sig') if l.strip()]; S=sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith('.png')); P={}
    for i,(n,ms) in enumerate(L):
        if n=='end': continue
        end=int(L[i+1][1]) if i+1<len(L) else int(ms)+1500
        f=S[bisect.bisect_left(S,end-60)-1]; assert f>int(ms)+500,(n,f-int(ms))
        P[n]=np.asarray(Image.open(f'{d}/{f}.png').convert('RGB').crop((X0,Y0,X1,Y1)),np.float32)/255
    return P
def figures(P,g):
    b,w=P[f'{g}b'],P[f'{g}w']; B=np.median(b[:30].reshape(-1,3),0); W=np.median(w[:30].reshape(-1,3),0)
    al=1-((w-b)/(W-B)).mean(2); al=np.clip((al-.04)/.92,0,1); c=np.where(al[...,None]>.02,(b-(1-al[...,None])*B)/np.maximum(al[...,None],.02),0); c=np.clip(c,0,1)
    n,lb,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); big=[i for i in range(1,n) if st[i,4]>20000]; out=[]
    big.sort(key=lambda i:st[i,0])
    for i in big:
        x,y,ww,h=st[i,:4]; m=cv2.dilate((lb==i).astype(np.uint8),np.ones((9,9),np.uint8)); s=np.s_[max(y-6,0):y+h+4,max(x-6,0):x+ww+6]; out.append((c[s],(al*m)[s]))
    return out
def wall(W,H,floor):
    yy,xx=np.mgrid[0:1:H*1j,0:1:W*1j]; g=np.exp(-(((xx-.5)/.5)**2+((yy-.45)/.6)**2))[...,None]
    im=np.array((.06,.065,.075))*(1-g)+np.array((.25,.30,.35))*g; im=im*(1-.3*np.clip((yy-(floor/H-.06))/.05,0,1)[...,None])
    return (im+np.random.RandomState(3).randn(H,W,1)*.004).astype(np.float32)
def row(F,W=2400,H=750,k=1.0,gap=397,floor=662):
    im=wall(W,H,floor); yy,xx=np.mgrid[0:H,0:W]
    for i,(c,al) in enumerate(F):
        h,w=al.shape; cx=W/2+(i-(len(F)-1)/2)*gap; im*=1-.6*np.exp(-(((xx-cx)/(w*.40))**2+((yy-floor+5)/19)**2))[...,None].astype(np.float32)
    for i,(c,al) in enumerate(F):
        im=put(im,calm(c,sat=.92,red=.85,vig=0,exp=1.03),al,round(al.shape[0]*k),W/2+(i-(len(F)-1)/2)*gap,floor+4)
    return im
if __name__=='__main__':
    d=sys.argv[1]; P=load3(d); D=OUT+'sneak-peeks\\'
    N=['peek-outfits-leaf-1.jpg','peek-outfits-leaf-2.jpg','peek-outfits-sand-1.jpg','peek-outfits-sand-2.jpg']
    if sys.argv[2:]==['mix']:  # the owner's example: header and teaser
        a=[figures(P,g) for g in (1,3,4,5,6,7)]; F=[a[5][2],a[0][2],a[2][2],a[1][0],a[3][1],a[4][2]]
        save(Image.fromarray((row(F)*255+.5).astype(np.uint8)).resize((1600,500),Image.LANCZOS),'header-outfits-1600x500.png'); save(row(F,2400,1350,floor=1000),'src\\row-for-teaser.png'); sys.exit()
    for r in (range(4) if len(sys.argv)<3 else [int(sys.argv[2])]):
        F=figures(P,2*r)+figures(P,2*r+1); print(N[r],[a.shape for _,a in F]); save(row(F),'sneak-peeks\\'+N[r])
