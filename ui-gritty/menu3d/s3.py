import numpy as np,cv2
O=r'C:\Users\matvo\Documents\Claude Game\ui-gritty';M=O+r'\menu3d'
im=cv2.imread(O+r'\work\raw\title.png')[:,:,:3];H,W=im.shape[:2];d=np.load(M+r'\plate_local.npz');p=np.load(M+r'\pose.npz');v,f=d['v'].copy(),d['f'];F=float(p['F']);R,t=p['R'],p['t']
ss=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
v[:,1]+=.06*ss(np.abs(v[:,1]),.86,1.02)
c=v@R.T+t;px=c[:,:2]/c[:,2:]*F+[960,540]
poly=lambda pts,dil=0:(lambda m:(cv2.fillPoly(m,[np.array(pts,np.int32)],255),cv2.dilate(m,np.ones((dil,dil),np.uint8)) if dil else m)[1])(np.zeros((H,W),np.uint8))
PL=[(252,384),(480,390),(830,404),(1190,428),(1500,448),(1690,466),(1722,498),(1730,620),(1744,832),(1712,862),(1400,852),(900,820),(520,796),(196,780),(160,742),(186,600),(214,408)]
CL=[(212,470),(150,520),(90,610),(0,692),(0,822),(90,775),(180,748)];CR=[(1715,540),(1790,590),(1860,655),(1919,712),(1919,872),(1850,815),(1735,805)]
KU=[(1840,380),(1919,380),(1919,620),(1880,560),(1850,480)]
g=im.astype(np.float32);hot=((g[:,:,2]>150)&(g[:,:,2]-cv2.medianBlur(im,31)[:,:,2]>70)).astype(np.uint8)*255
n,lab,st,_=cv2.connectedComponentsWithStats(hot);emb=np.zeros((H,W),np.uint8)
for i in range(1,n):
    if st[i,4]<260 and st[i,2]<16 and st[i,3]<44:emb[lab==i]=255
emb=cv2.dilate(emb,np.ones((9,9),np.uint8));pm=poly(PL)
keep=emb.copy();keep[cv2.erode(pm,np.ones((25,25),np.uint8))>0]=0
for a,b in((310,468),(227,457)):cv2.circle(keep,(a,b),7,255,-1)
clean=cv2.inpaint(im,keep,5,cv2.INPAINT_TELEA)
# background: no figure, plate, cloth or kunai
bg=clean.copy();x0,x1,y1=620,1215,420;src=clean[:y1,x1:x1+(x1-x0)][:,::-1].copy();cv2.imwrite(M+r'\_src.png',src)
fm=np.zeros((H,W),np.float32);cv2.fillPoly(fm,[np.array([(700,-60),(1195,-60),(1195,60),(1130,110),(1135,215),(1110,300),(1080,420),(800,420),(780,215),(790,100),(700,50)],np.int32)],1.);fm=cv2.GaussianBlur(fm,(0,0),34)[:y1,x0:x1,None]
bg[:y1,x0:x1]=(src*fm+bg[:y1,x0:x1]*(1-fm)).astype(np.uint8)
gm=cv2.dilate(pm|poly(CL)|poly(CR)|poly(KU),np.ones((23,23),np.uint8));s=cv2.resize(bg,(W//3,H//3),interpolation=cv2.INTER_AREA);sm=cv2.dilate(cv2.resize(gm,(W//3,H//3)),np.ones((3,3),np.uint8));s=cv2.inpaint(s,(sm>0).astype(np.uint8)*255,4,cv2.INPAINT_TELEA);s=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC)
rs=np.random.RandomState(1);nz=cv2.GaussianBlur(rs.randn(H,W).astype(np.float32),(0,0),5,sigmaY=2);nz=nz/nz.std()*.10;s=np.clip(s*(1+nz[...,None]),0,255)
a=cv2.GaussianBlur((gm>0).astype(np.float32),(0,0),3)[...,None];bg=(s*a+bg*(1-a)).astype(np.uint8)
X,Y=320,220;B=cv2.copyMakeBorder(bg,Y,Y,X,X,cv2.BORDER_REFLECT_101);yy,xx=np.mgrid[0:B.shape[0],0:B.shape[1]];ex=np.maximum(np.maximum(X-xx,xx-(X+W)),np.maximum(Y-yy,yy-(Y+H))).clip(0)/320.;B=(B*(1-.55*np.clip(ex,0,1))[...,None]).astype(np.uint8)
cv2.imwrite(M+r'\tex_ground.png',B)
# plate and cloth textures: real pixels inside, edge colours carried outward
def carry(im,mask,box):
    x0,y0,x1,y1=box;q=im[y0:y1,x0:x1].copy();m=(mask[y0:y1,x0:x1]==0).astype(np.uint8);_,l=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.where(m==0);tab=np.zeros((l.max()+1,2),int);tab[l[ys,xs]]=np.stack([ys,xs],1);k=tab[l];return q[k[...,0],k[...,1]]
bx=(120,350,1790,900);cv2.imwrite(M+r'\tex_plate.png',carry(clean,cv2.erode(pm,np.ones((5,5),np.uint8)),bx))
out={}
out['plate']=(c,f,(px-[bx[0],bx[1]])/[bx[2]-bx[0],bx[3]-bx[1]])
def grid(P,nu,nv):
    i=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1);q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);return np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
un=lambda q,z:np.stack([(q[:,0]-960)/F*z,(q[:,1]-540)/F*z,z],1)
nu,nv=84,56;U,V=np.meshgrid(np.linspace(-X,W+X,nu+1),np.linspace(-Y,H+Y,nv+1));q=np.stack([U.ravel(),V.ravel()],1);z=12.1/(.36+.64*q[:,1]/870)
sm=np.zeros((H+2*Y,W+2*X),np.float32);cv2.fillPoly(sm,[np.array([(-320,930),(40,930),(180,850),(430,800),(560,825),(850,850),(970,1030),(960,1300),(-320,1300)],np.int32)+[X,Y]],1.);sm=cv2.GaussianBlur(sm,(0,0),22);z*=1-.05*sm[np.clip((q[:,1]+Y).astype(int),0,H+2*Y-1),np.clip((q[:,0]+X).astype(int),0,W+2*X-1)]
out['ground']=(un(q,z),grid(0,nu,nv),(q+[X,Y])/[W+2*X,H+2*Y])
def cloth(top,bot,nu=48,nv=8):
    top,bot=np.array(top,float),np.array(bot,float);u=np.linspace(0,1,nu+1);ip=lambda a:np.stack([np.interp(u,np.linspace(0,1,len(a)),a[:,k]) for k in(0,1)],1);T,Bo=ip(top),ip(bot);w=np.linspace(0,1,nv+1);q=(T[None]*(1-w)[:,None,None]+Bo[None]*w[:,None,None]);uu=np.tile(u,nv+1);ww=np.repeat(w,nu+1);z=12.25-.9*uu+.07*np.sin(uu*9+ww*3)*np.clip(uu*4,0,1);return q.reshape(-1,2),z
qs=[];zs=[];fs=[];k=0
for T,Bo in(([(235,455),(150,525),(90,612),(0,700),(-160,830),(-330,950)],[(190,740),(130,756),(80,776),(0,812),(-160,900),(-330,1040)]),([(1700,535),(1790,592),(1860,660),(1920,722),(2080,850),(2250,960)],[(1715,800),(1790,803),(1850,812),(1920,866),(2080,980),(2250,1100)])):
    q,z=cloth(T,Bo);g2=grid(0,48,8);g2=g2 if T[0][0]>960 else g2[:,::-1];qs.append(q);zs.append(z);fs.append(g2+k);k+=len(q)
q=np.concatenate(qs);z=np.concatenate(zs);cm=cv2.erode(poly(CL)|poly(CR),np.ones((3,3),np.uint8));cm[pm>0]=0;im2=cv2.copyMakeBorder(clean,Y,Y,X,X,cv2.BORDER_REFLECT_101);m2=cv2.copyMakeBorder(cm,Y,Y,X,X,cv2.BORDER_CONSTANT,value=0);m2[:,:X+2]=cv2.copyMakeBorder(cm,Y,Y,X,X,cv2.BORDER_REFLECT_101)[:,:X+2]
tex=carry(im2,m2,(0,Y+380,W+2*X,H+2*Y));cv2.imwrite(M+r'\tex_cloth.png',tex);out['cloth']=(un(q,z),np.concatenate(fs),(q+[X,-380])/[W+2*X,H+Y-380])
np.savez(M+r'\scene.npz',**{k+s:x for k,(a,b,e) in out.items() for s,x in(('_v',a),('_f',b),('_u',e))},F=F)

