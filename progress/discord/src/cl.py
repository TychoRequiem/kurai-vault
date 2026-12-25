from pk import *
C=R+r'\progress\clothing'+'\\'
# name: file, box of the front view (x0,y0,x1,y1)
S={'1':('leaf-1.jpg',(600,40,1240,890)),'2':('leaf-2.jpg',(592,10,1230,890)),'3':('leaf-3.jpg',(618,40,1250,890)),
   '6':('leaf-6.jpg',(516,40,1000,740)),'45':('leaf-45.jpg',(790,8,1250,628)),'5':('leaf-5.jpg',(518,40,1010,740))}
def cut(n):
    f,(x0,y0,x1,y1)=S[n]; a=load(C+f)[y0:y1,x0:x1]
    lab=cv2.cvtColor(a,cv2.COLOR_RGB2LAB); h,w=a.shape[:2]
    # background: smooth fit through the border pixels that look like the mauve wall
    yy,xx=np.mgrid[0:1:h*1j,0:1:w*1j]; F=np.stack([np.ones_like(xx),xx,yy,xx*yy,xx**2,yy**2],-1)
    med=np.median(lab[:30].reshape(-1,3),0); m=np.linalg.norm(lab-med,axis=2)<9
    for _ in range(3):
        k,_r,_a,_b=np.linalg.lstsq(F[m],lab[m],rcond=None); bg=F@k; d=np.linalg.norm((lab-bg)*np.array((.8,1.3,1.3)),axis=2); m=d<4
    fg=(d>5.5).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    inv=1-fg; nl,lb=cv2.connectedComponents(inv); edge=set(np.unique(np.r_[lb[0],lb[:,0],lb[:,-1],lb[-1]]))
    sz=np.bincount(lb.ravel()); out=np.isin(lb,[i for i in range(1,nl) if i in edge or (n=='2' and sz[i]>90 and np.where(lb==i)[0].max()<.31*h and np.where(lb==i)[1].max()<.42*w)]); fg=(~out).astype(np.uint8)
    nl,lb,st,_=cv2.connectedComponentsWithStats(fg); fg=(lb==1+np.argmax(st[1:,4])).astype(np.uint8)
    ring=fg-cv2.erode(fg,np.ones((13,13),np.uint8)); hl=np.linalg.norm((lab-bg)*np.array((.35,1.3,1.3)),axis=2)<7.5; hl&=(lab[...,0]>bg[...,0]-14); fg=np.where((ring>0)&hl,0,fg).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); nl,lb,st,_=cv2.connectedComponentsWithStats(fg); fg=(lb==1+np.argmax(st[1:,4])).astype(np.float32)
    if n=='6': fg[:,:6]=0
    al=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3),np.uint8)),(0,0),.8)
    ys,xs=np.where(fg>0); b=(max(xs.min()-2,0),max(ys.min()-2,0),xs.max()+3,ys.max()+3)
    print(n,b); return a[b[1]:b[3],b[0]:b[2]],al[b[1]:b[3],b[0]:b[2]]
def lineup(W=1920,H=1080,ht=645,gap=338,order=('1','6','45','2','3'),floor=905):
    yy,xx=np.mgrid[0:1:H*1j,0:1:W*1j]
    # brand night blue studio wall with a soft light behind the group
    g=np.exp(-(((xx-.5)/.42)**2+((yy-.45)/.42)**2))[...,None]
    im=np.array((.055,.062,.075))*(1-g)+np.array((.30,.40,.48))*g
    fl=np.clip((yy-(floor-40)/H)/.03,0,1)[...,None]; im=im*(1-.38*fl)
    im=im.astype(np.float32)+np.random.RandomState(3).randn(H,W,1).astype(np.float32)*.006
    n=len(order); P=[]
    for i,o in enumerate(order):
        a,al=cut(o); k=ht/a.shape[0]*(1.0 if o!='45' else 1.0); s=(round(a.shape[1]*k),round(a.shape[0]*k))
        it=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4
        print(o,a.shape,round(k,2)); P.append((abs(i-(n-1)/2),i,np.clip(cv2.resize(a,s,interpolation=it),0,1),np.clip(cv2.resize(al,s,interpolation=it),0,1)[...,None]))
    for r,i,a,al in sorted(P,key=lambda p:-p[0]):
        cx=W/2+(i-(n-1)/2)*gap; f=floor+int((2-r)*16); x=int(cx-a.shape[1]/2); y=f-a.shape[0]
        sh=np.exp(-(((xx*W-cx)/(a.shape[1]*.42))**2+((yy*H-f+8)/20)**2))[...,None].astype(np.float32); im=im*(1-.75*sh)
        body=np.zeros((H,W),np.float32); body[y:y+a.shape[0],x:x+a.shape[1]]=al[...,0]; bs=cv2.GaussianBlur(body,(0,0),16)[...,None]; im=im*(1-.35*bs)
        a=grade(a,1.06,1.05,0,1.04)
        im[y:y+a.shape[0],x:x+a.shape[1]]=im[y:y+a.shape[0],x:x+a.shape[1]]*(1-al)+a*al
    return np.clip(im,0,1)
if __name__=='__main__':
    im=lineup(); np.save('lineup.npy',im); save(put_logo(im,logo_layer(1920,1080),shade=.2),'peek-3-new-outfits.jpg')
    save(put_logo(gate(),logo_layer(1920,1080)),'peek-2-village-gate.jpg')


