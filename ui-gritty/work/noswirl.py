"""one rain ripple in the 'fallen' picture came out as a spiral, too close to a village mark: paint it out"""
import cv2,numpy as np
p='bg/fallen.jpg';a=cv2.imread(p);print(a.shape)
m=np.zeros(a.shape[:2],np.uint8);cv2.ellipse(m,(1795,260),(46,30),0,0,360,255,-1)
b=cv2.inpaint(a,m,9,cv2.INPAINT_TELEA);g=np.random.default_rng(2).normal(0,1.6,a.shape[:2])[...,None]
b=np.where(m[...,None]>0,np.clip(b+g,0,255),b).astype(np.uint8);cv2.imwrite(p,b,[1,95])
from PIL import Image
i=Image.open(p).convert('RGB')
for k in range(4):i.crop((k%2*960,k//2*540,k%2*960+960,k//2*540+540)).save(f'C:/Users/matvo/Documents/Claude Game/ui-gritty/assets/fallen_{k+1}.png',optimize=True)
