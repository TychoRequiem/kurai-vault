import cv2,numpy as np
a=cv2.imread('raw/bg_menu.png')[...,:3].astype(np.float32)/255;l=a**2.2*(1+6*np.clip(a-.55,0,1));k=np.zeros((33,33),np.float32);cv2.circle(k,(16,16),14,1.,-1,cv2.LINE_AA);k/=k.sum();b=np.clip(cv2.filter2D(l,-1,k),0,1)**(1/2.2);cv2.imwrite('raw/bg_bokeh.png',cv2.resize((b*255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_CUBIC))
