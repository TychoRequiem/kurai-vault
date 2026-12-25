"""Shape of the paving slab, shared by the texture script and the mesh script. metres, x along the slab, origin = the point it tips on"""
import numpy as np
X0,X1,W,TH=-1.55,2.85,1.36,.27
_r=np.random.default_rng(12)
def _cut(x,k):
    y=np.linspace(-W/2,W/2,6); o=_r.uniform(-.13,.13,6); o[0]*=.5; return [(float(x+k*yy+d),float(yy)) for yy,d in zip(y,o)]
CUTS=[_cut(-.72,.12),_cut(.22,-.20),_cut(1.10,.16),_cut(2.02,-.10)]
def chunks():
    """5 outlines (counter clockwise) that fit together"""
    L=[[(X0,-W/2),(X0-.03,-.2),(X0+.02,.25),(X0,W/2)]]+CUTS+[[(X1,-W/2),(X1+.03,-.3),(X1-.03,.2),(X1,W/2)]]
    return [a[::-1]+b for a,b in zip(L[:-1],L[1:])]      # down the left edge, up the right one
