import sys; sys.path.insert(0,r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d")
from bolt_v2_hard import *
im=[]
for s in range(40,52):
    q=np.random.default_rng(s); c=column(stroke((-1.2,66),(0,0),q,.55,.135,.36,-1.2,.45,18,7.,3,1.2)[2],2,.34); im.append(cv2.resize(over(c[480:],np.array((.59,.77,.91),'f4')),(160,340),interpolation=cv2.INTER_AREA))
jpg("seedsB.jpg",np.hstack(im))
