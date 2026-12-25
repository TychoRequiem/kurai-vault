import cv2,numpy as np
r='C:/Users/matvo/Documents/Claude Game/branding/work/raw/'
a=cv2.resize(cv2.imread(r+'splash.png'),(1280,720)).astype(np.float32)/255;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)).astype(np.float32);b=cv2.filter2D(a**2.2*(1+4*(a.max(2,keepdims=True)>.8)),-1,k/k.sum());cv2.imwrite(r+'bg_bokeh.png',(np.clip(b,0,1)**(1/2.2)*255).astype(np.uint8))
