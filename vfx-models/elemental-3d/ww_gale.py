# Long Gale (Kurai): python ww_gale.py -> ingame\wwsrc\galeA.png, galeB.png: one long soft streak of moving air each, thin at both ends, head on top.
# White and clear green like the wind ball and the sickle; colours turned back for the game's grading like every other picture (ww_src.inv).
import sys,os
import numpy as np
sys.argv=["x"]; import ww_src as w; from ww_src import cv2
from scipy.ndimage import gaussian_filter
W,H=2048,512; q=np.linspace(0,1,W); Y=np.arange(H)[:,None]; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); show=[]
GREEN,WHITE=np.array([.72,.93,.86]),np.array([.95,1.,.975])
for n,seed,sway in (("galeA",3,(26,1.1,.4)),("galeB",12,(-22,1.35,2.1))):
    R=np.random.default_rng(seed); env=112*ss(0,.55,q)**.9*np.sqrt(np.clip(1-((q-.62)/.38).clip(0)**2.2,0,1)); mid=H/2+sway[0]*np.sin(q*np.pi*2*sway[1]+sway[2])*(.3+.7*np.sin(np.pi*q))
    d=(Y-mid)/np.maximum(env,1.); fade=ss(0,.22,q)*(1-ss(.90,1.,q))
    body=np.exp(-(np.abs(d)/.78)**3.2)*(.12+.08*np.sin(d*5+q*7+seed))*fade; line=np.zeros((H,W))
    for k,off in enumerate(np.linspace(-.92,.92,9)+R.uniform(-.09,.09,9)):                       # long hairs of air, each with its own beginning and end
        a=R.uniform(.0,.34); b=R.uniform(.72,1.) if k%3 else R.uniform(.5,.75); u=np.clip((q-a)/(b-a),0,1); y=mid+off*env*(1+.10*np.sin(q*8+k*1.7))
        th=(2.4+R.uniform(1.5,6.5)*(k in (1,4,7)))*np.sin(np.pi*u).clip(0)**.8; line=np.maximum(line,np.exp(-(np.abs(Y-y)/np.maximum(th,.6))**2)*np.sin(np.pi*u).clip(0)**.6*R.uniform(.55,.95)*(u>0)*(u<1))
    line=np.maximum(line,.55*gaussian_filter(line,(5,9))); al=np.clip(body+line*(1-body),0,.93); m=np.clip(line/np.maximum(al,1e-3),0,1)[...,None]; c=GREEN*(1-m)+WHITE*m
    e=np.clip(np.minimum(np.arange(H),np.arange(H)[::-1])/24,0,1)[:,None]*np.clip(np.minimum(np.arange(W),np.arange(W)[::-1])/30,0,1); al=al*e
    pm=cv2.resize(np.dstack([c*al[...,None],al]).astype(np.float32),(1024,256),interpolation=cv2.INTER_AREA); al=pm[...,3:]; c=np.where(al>1e-3,pm[...,:3]/np.maximum(al,1e-3),GREEN).clip(0,1)
    N=w.inv.shape[0]; X=np.stack([w.map_coordinates(w.inv[...,k],[c[...,j]*(N-1) for j in range(3)],order=1) for k in range(3)],-1); X=X*255 if w.inv.max()<=1.01 else X
    cv2.imwrite(f"{w.OUT}\\{n}.png",cv2.rotate(np.clip(np.dstack([X[...,::-1],al*255]),0,255).round().astype(np.uint8),cv2.ROTATE_90_COUNTERCLOCKWISE)); show+=[w.over(c,al,b) for b in (w.SKY,w.SOIL)]
cv2.imwrite(os.path.join(w.OUT,"gale_test.jpg"),(np.vstack(show)*255).astype(np.uint8)[...,::-1])
