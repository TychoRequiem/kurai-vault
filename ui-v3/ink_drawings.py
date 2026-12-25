"""Ink drawings for the Night ink screens, made from the game's own places and the hand sign models: white with alpha, tinted in Roblox.
python ink_drawings.py <vault> -> ui-v3/ink-drawings/{signs,leaf,sand,mist}.png and _look.jpg"""
import sys,os
import numpy as np
from PIL import Image,ImageFilter
R=sys.argv[1];O=R+'/ui-v3/ink-drawings';os.makedirs(O,exist_ok=True)
rng=np.random.default_rng(7)
def blur(a,s):
    a=np.float32(a);n=int(3*s+1);k=np.exp(-np.arange(-n,n+1)**2/(2*s*s));k/=k.sum()
    for _ in range(2):
        p=np.pad(a,((n,n),(0,0)),'edge');q=np.zeros_like(a)
        for i,v in enumerate(k):q+=np.float32(v)*p[i:i+a.shape[0]]
        a=q.T
    return a
def noise(h,w,s):
    n=np.asarray(Image.fromarray(np.float32(rng.random((max(2,h//s+2),max(2,w//s+2)))),'F').resize((w,h),Image.BICUBIC));return (n-n.min())/(np.ptp(n)+1e-6)
def step(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def cover(m,w,h):
    k=max(w/m.width,h/m.height);m=m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS);x=(m.width-w)//2;y=(m.height-h)//2;return m.crop((x,y,x+w,y+h))
W,H=768,512
def place(f,box=None):
    """the real place, calmed to night tones, with a brushed edge"""
    m=Image.open(R+'/'+f).convert('RGB')
    if box:m=m.crop(box)
    m=cover(m,W,H).filter(ImageFilter.MedianFilter(3));c=np.asarray(m,np.float32)/255
    L=c@np.array([.3,.59,.11],np.float32);lo,hi=np.percentile(L,(1,99));N=np.clip((L-lo)/(hi-lo),0,1);med=np.median(N);g=np.log(.36)/np.log(np.clip(med,.08,.92));N=N**np.clip(g,.6,2.6)
    N=N+(N-blur(N,14))*.35;N=np.clip(N,0,1)
    col=(c+.02)/(L[...,None]+.02);col=col*.38+.62                                        # a third of the colour stays
    dark=np.array([15,18,25],np.float32)/255;bone=np.array([212,205,190],np.float32)/255
    rgb=np.clip((dark+(bone-dark)*(N*.86)[...,None])*col,0,1)*(1+(noise(H,W,4)-.5)[...,None]*.05)
    y,x=np.mgrid[0:H,0:W];u=np.abs(x/(W-1)*2-1);v=np.abs(y/(H-1)*2-1);e=1-(u**3.2+v**3.2)**(1/3.2)+(noise(H,W,26)-.5)*.13+(noise(H,W,90)-.5)*.12
    dry=np.asarray(Image.fromarray(np.float32(rng.random((H,24))),'F').resize((W,H),Image.BICUBIC))
    A=step(e+(dry-.5)*.12,.03,.16)
    return np.dstack([np.clip(rgb,0,1),A])
def sign(i):
    m=Image.open(R+f'/ui-gritty/work/raw/sign{i}.png').convert('RGBA').resize((512,512),Image.LANCZOS)
    A=np.asarray(m.split()[3],np.float32)/255;L=np.asarray(m.convert('RGB').filter(ImageFilter.MedianFilter(7)),np.float32).max(2)/255
    L=blur(L*A,2)/np.maximum(blur(A,2),.05);on=A>.5;lo,hi=np.percentile(L[on],(4,97));L=np.clip((L-lo)/(hi-lo),0,1)
    d=np.abs(blur(L,1.2)-blur(L,4));t=blur(L,1.5)+(noise(512,512,5)-.5)*.08
    a=.30+.24*step(t,.22,.28)+.22*step(t,.44,.50)+.18*step(t,.68,.74)
    crease=step(blur(L,4)-blur(L,1.2),.03,.09);a=a*(1-.75*crease)
    rim=step(blur(A,1)-blur(A,3.5)*.92,.10,.22);a=np.maximum(a,rim*.95)*step(blur(A,1),.35,.65)
    y,x=np.mgrid[0:512,0:512];e=np.minimum(np.minimum(x,511-x),511-y)/511;a*=step(e+(noise(512,512,22)-.5)*.07+(noise(512,512,7)-.5)*.03,.035,.12)
    return np.clip(a,0,1)
def save(name,cells,cols,cw,ch):
    s=np.zeros((ch*((len(cells)+cols-1)//cols),cw*cols,4),np.float32)
    for i,a in enumerate(cells):s[i//cols*ch:i//cols*ch+ch,i%cols*cw:i%cols*cw+cw]=a if a.ndim==3 else np.dstack([np.ones(a.shape+(3,)),a])
    Image.fromarray(np.uint8(np.round(s*255)),'RGBA').save(f'{O}/{name}.png',optimize=True);return s
S=[save('signs',[sign(i) for i in range(1,7)],3,512,512)]
w=804;h=3051/7
def mist(r,c):return (c*w+6,round(r*h)+6,c*w+w-6,round((r+1)*h)-10)
M='world-art/mist/mist-village-2026-12-22.jpg'
sets={'leaf':[('ui-v3/t/bg_leaf_gate.jpg',None),('ui-v3/t/bg_leaf_street.jpg',None),('world-art/leaf/inspection/street_south.jpg',None),('ui-v3/t/bg_day.jpg',None)],
 'sand':[('world-art/sand/sand-village-final-2026-12-23.jpg',(16,14,965,408)),('ui-v3/t/bg_sand_street.jpg',None),('ui-v3/t/bg_sand_hall.jpg',None),('ui-v3/t/bg_sand_day.jpg',None)],
 'mist':[(M,mist(4,1)),(M,mist(2,0)),(M,mist(0,1)),(M,mist(6,0))]}
for k,v in sets.items():S.append(save(k,[place(*x) for x in v],2,W,H))
T=Image.new('RGB',(1560,1060))
for i,s in enumerate(S):
    bg=np.array([18,21,27],np.float32);im=Image.fromarray(np.uint8(bg+(s[...,:3]*255-bg)*s[...,3:]));im=im.resize((770,int(770*im.height/im.width)),Image.LANCZOS);T.paste(im,(i%2*785,i//2*530))
T.save(O+'/_look.jpg',quality=85);print('ok')