import cv2,numpy as np,glob,os
R=r"C:\Users\matvo\Documents\Claude Game"
f=cv2.imread(R+r"\jutsufx\ink\v10\flight.jpg"); h=cv2.imread(R+r"\jutsufx\ink\v10\hit.jpg")
b=max(glob.glob(os.path.expanduser(r"~\.claude\projects\C--Users-matvo-Documents-Claude-Game\f8e8b17c-f5af-4041-9940-f975341c59fe\tool-results\*ip10m9.jpg")),key=os.path.getmtime)
o=cv2.imread(b); print(f.shape,h.shape,o.shape)
W,H=250,190
def cells(im,cols,rows,pick):
    ch,cw=im.shape[0]/rows,im.shape[1]/cols
    return [im[int(ch*(i//cols)):int(ch*(i//cols+1)),int(cw*(i%cols)):int(cw*(i%cols+1))] for i in pick]
def fit(c):
    k=max(W/c.shape[1],H/c.shape[0]); c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); y,x=(c.shape[0]-H)//2,(c.shape[1]-W)//2; return c[y:y+H,x:x+W]
ref=cells(f,6,6,list(range(12)))+cells(h,6,6,list(range(6,36,2))[:15]+[33,34,35])
sx,sy=o.shape[1]/1425,o.shape[0]/764
X=[218,420,622,825,1027,1230]; Y=[82,232,372,508,642]; own=[]
for r in range(5):
    for c in range(6):
        w,hh=165,125; x,y=X[c],Y[r]; own.append(o[int((y-hh/2)*sy):int((y+hh/2)*sy),int((x-w/2)*sx):int((x+w/2)*sx)])
rows=[]
for r in range(5):
    rows.append(np.hstack([fit(c) for c in ref[r*6:r*6+6]])); rows.append(np.hstack([fit(c) for c in own[r*6:r*6+6]])); rows.append(np.full((8,W*6,3),255,'u1'))
im=np.vstack(rows); bar=np.zeros((im.shape[0],70,3),'u1')
for r in range(5):
    for k,t in enumerate(("REF","OURS")): cv2.putText(bar,t,(8,r*(2*H+8)+k*H+H//2),0,.6,(255,255,255),2,cv2.LINE_AA)
cv2.imwrite(R+r"\progress\jutsu\fireball-v10-30-moments.jpg",np.hstack([bar,im]),[1,90])
