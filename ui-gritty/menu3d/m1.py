import cv2,numpy as np
R=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\work\raw';a=cv2.imread(R+r'\bg_night.png',0);b=cv2.imread(R+r'\title.png',0)[:370];b=cv2.convertScaleAbs(b,alpha=2.2);a=cv2.createCLAHE(3).apply(a);b=cv2.createCLAHE(3).apply(b)
s=cv2.SIFT_create(6000,contrastThreshold=.01);k1,d1=s.detectAndCompute(a,None);k2,d2=s.detectAndCompute(b,None);m=[x for x,y in cv2.BFMatcher().knnMatch(d2,d1,k=2) if x.distance<.75*y.distance]
M,i=cv2.estimateAffinePartial2D(np.float32([k1[x.trainIdx].pt for x in m]),np.float32([k2[x.queryIdx].pt for x in m]),ransacReprojThreshold=4);print(len(m),int(i.sum()),M.round(3).tolist())
sc=np.hypot(M[0,0],M[1,0]);print('scale',sc,'centre in night',(960-M[0,2])/sc,(540-M[1,2])/sc,'F',1920*35/36*sc)
