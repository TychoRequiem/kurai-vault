import cv2,glob,numpy as np
fs=sorted(glob.glob(r'C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\v2mp\*.png')); p=None;d=[]
for f in fs:
    a=cv2.imread(f).astype(np.float32); d.append(0 if p is None else np.abs(a-p).mean()); p=a
d=np.array(d); m=np.array([np.median(d[max(0,i-3):i+4]) for i in range(len(d))])
print('spikes',[(i,round(float(d[i]),1),round(float(m[i]),1)) for i in range(len(d)) if d[i]>m[i]*1.6+.6])

