import numpy as np,cv2,itertools
O=r'C:\Users\matvo\Documents\Claude Game\ui-gritty';d=np.load(O+r'\menu3d\plate_local.npz');v,f,r=d['v'],d['f'],d['riv']
pic=np.array([(257,437),(233,574),(212,718),(1676,517),(1684,654),(1690,800)],float)
L=sorted([q for q in r if q[0]<0],key=lambda q:-q[1]);R=sorted([q for q in r if q[0]>0],key=lambda q:-q[1]);P=np.array(L+R,float);best=None
for F in range(1100,6001,50):
    K=np.array([[F,0,960],[0,F,540],[0,0,1.]]);n,rv,tv,e=cv2.solvePnPGeneric(P,pic,K,None,flags=cv2.SOLVEPNP_IPPE)
    for a,b in zip(rv,tv):
        a,b=cv2.solvePnPRefineLM(P,pic,K,None,a,b);q=cv2.projectPoints(P,a,b,K,None)[0][:,0];er=np.sqrt(((q-pic)**2).sum(1).mean())
        if b[2,0]>0 and (cv2.Rodrigues(a)[0]@[0,0,1])[2]<0 and (best is None or er<best[0]):best=(er,F,a,b)
er,F,a,b=best;print('err',er,'F',F,'t',b.ravel(),'\nR',cv2.Rodrigues(a)[0].round(3));K=np.array([[F,0,960],[0,F,540],[0,0,1.]])
np.savez(O+r'\menu3d\pose.npz',F=F,R=cv2.Rodrigues(a)[0],t=b.ravel())
im=cv2.imread(O+r'\work\raw\title.png')[:,:,:3].copy();q=cv2.projectPoints(v,a,b,K,None)[0][:,0];m=np.zeros(im.shape[:2],np.uint8)
for t in f:cv2.fillConvexPoly(m,q[t].astype(np.int32),255)
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);im=np.clip(im*1.5,0,255).astype(np.uint8);cv2.drawContours(im,c,-1,(0,255,0),2);cv2.imwrite(O+r'\menu3d\pose_check.jpg',im)
