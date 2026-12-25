# WATER BALL: timing, ball path and camera, shared by the mesher (water_geo.py) and the scene (water.py)
import math
import numpy as np
FPS=30; NF=106; T_L=.95; F_H=43; T_H=F_H/FPS; T_G=T_H+.27            # launch, hit, ground crown
DX=6.5; CX=-7.2; HITP=np.array([5.35,0,3.3]); BASE=np.array([7.0,-.15,0.])
def ss(a,b,x):
    u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def ball(t):
    """centre, radius, stretch along travel"""
    g=min(1,max(0,(t-.10)/.70)); r=1.20*(1-(1-g)**2.6)*(1+.10*math.sin(g*math.pi)**2*math.sin(g*9))
    back=.45*ss(.74,.93,t); c=np.array([-4.25-back,.75,3.45+.10*math.sin(t*5)])
    if t<T_L: return c,r,1-.10*back
    u=min(1,(t-T_L)/(T_H-T_L)); e=.35*u*u+.65*u; p=c*(1-e)+HITP*e; p[2]+=.42*4*u*(1-u)
    return p,1.20*(1-.06*u),1+.20*ss(0,.25,u)
def cam(t):
    f=ss(.55,1.75,t); k=t/(NF/FPS); az=math.radians(27-4*k); d=22.3-1.9*f-.5*k; tg=np.array([-1.7+3.35*f,.0,2.75+.15*f])
    a=t-T_H; q=.16*math.exp(-a*8) if a>=0 else 0; tg=tg+np.array([math.sin(t*70),0,math.cos(t*83)])*q
    return tg+np.array([math.sin(az)*d*.97,-math.cos(az)*d*.97,5.0]),tg
