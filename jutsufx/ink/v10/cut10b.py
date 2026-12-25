# Cuts the filmed frames into fireball-v10b.mp4 (three shots at real speed, then two hits 3x slower) and makes the 30-moment picture. python cut10b.py <frames> <strip of flight+hit> <strip of burn-out>
import cv2,numpy as np,glob,os,sys,subprocess
R=r"C:\Users\matvo\Documents\Claude Game"; D,S1,S2=sys.argv[1:4]
E=[1798141737691,1798141756775,1798141775692,1798141792965]
F=sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(D+r"\*.jpg"))
L=[]
def add(s,k,a=0.,b=9.):
    X=[f for f in F if E[s]<=f<E[s+1]-1700 and a<=(f-E[s])/6000<=b]
    for i,f in enumerate(X): L.append((f,((X[i+1] if i+1<len(X) else f+110)-f)/1000/k))
for s in range(3): add(s,6)
add(0,2,.95); add(2,2,.9)
t=os.path.join(os.path.dirname(D),"list.txt")
open(t,"w").write("".join("file '%s'\nduration %.5f\n"%((D+r"\%d.jpg"%f).replace("\\","/"),d) for f,d in L)+"file '%s'\n"%(D+r"\%d.jpg"%L[-1][0]).replace("\\","/"))
O=R+r"\progress\jutsu\fireball-v10b.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",t,"-vf","crop=1420:756:12:208,fps=60","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",O],check=True)
print("frames",len(L),"seconds %.1f"%sum(d for _,d in L))
# 30 moments: 4 flight, 8 hit, 18 burn-out
W,H=250,190; f=cv2.imread(R+r"\jutsufx\ink\v10\flight.jpg"); h=cv2.imread(R+r"\jutsufx\ink\v10\hit.jpg"); a=cv2.imread(S1); b=cv2.imread(S2); print(a.shape,b.shape)
X=[218,420,622,825,1027,1230]; Y=[82,232,372,508,642]; X2=[205,410,617,822,1025,1225]; Y2=[62,197,343,487,632]
def fit(c): k=max(W/c.shape[1],H/c.shape[0]); c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); y,x=(c.shape[0]-H)//2,(c.shape[1]-W)//2; return c[y:y+H,x:x+W].copy()
def ref(im,i): ch,cw=im.shape[0]/6,im.shape[1]/6; return fit(im[int(ch*(i//6)):int(ch*(i//6+1)),int(cw*(i%6)):int(cw*(i%6+1))])
def own(im,xs,ys,i):
    sx,sy=im.shape[1]/1425,im.shape[0]/764; x,y=xs[i%6],ys[i//6]; y0=max(0,y-62); return fit(im[int(y0*sy):int((y0+125)*sy),int((x-82)*sx):int((x+82)*sx)])
def lab(c,t): cv2.putText(c,t,(6,18),0,.48,(255,255,255),1,cv2.LINE_AA); return c
def hit(t): # the reference's hit: cells 7 to 35, about 0.93 s; after that its clip has ended
    i=7+t/.93*28
    if i>35.5: return lab(np.full((H,W,3),26,'u1'),"clip has ended")
    return lab(ref(h,int(round(i))),"hit +%.2f"%t)
P=[(lab(ref(f,i),"flight"),lab(own(a,X,Y,j),"flight")) for i,j in ((2,2),(8,5),(14,8),(20,10))]
P+=[(hit(i*.055),lab(own(a,X,Y,12+i),"hit +%.2f"%(i*.055))) for i in (0,1,2,4,6,8,10,12)]
P+=[(hit(.7+i*.027),lab(own(b,X2,Y2,i),"hit +%.2f"%(.7+i*.027))) for i in (0,2,4,6,8,10,11,12,13,14,15,16,17,18,20,22,24,26)]
rows=[]
for r in range(5):
    for k in (0,1): rows.append(np.hstack([p[k] for p in P[r*6:r*6+6]]))
    rows.append(np.full((8,W*6,3),255,'u1'))
im=np.vstack(rows); bar=np.zeros((im.shape[0],70,3),'u1')
for r in range(5):
    for k,t in enumerate(("REF","OURS")): cv2.putText(bar,t,(8,r*(2*H+8)+k*H+H//2),0,.6,(255,255,255),2,cv2.LINE_AA)
cv2.imwrite(R+r"\progress\jutsu\fireball-v10b-30-moments.jpg",np.hstack([bar,im]),[1,90])
