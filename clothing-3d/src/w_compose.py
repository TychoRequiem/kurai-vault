import os,sys
S=os.path.dirname(os.path.abspath(__file__));s=open(S+'/compose.py').read();a="ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))";assert a in s
b="ao=np.clip(g['AO'][...,:1],0,1)";assert b in s;s=s.replace(b,"ao=np.clip(g['AO'][...,:1],.32,1)*(.30+.70*np.clip(g['AO2'][...,:1]*1.15,0,1))")
c=";n=g['COL'].shape[0]";assert c in s
s=s.replace(c,"""
from scipy.ndimage import distance_transform_edt as _E
from scipy.ndimage import binary_dilation as _B
_m=(g['COL'][...,0]<-.5)|_B(np.abs(g['COL'][...,:3]).max(-1)<1e-6,iterations=2);_i=_E(_m,return_distances=False,return_indices=True)
for _k in g:g[_k]=g[_k][_i[0],_i[1]]
n=g['COL'].shape[0]""")
exec(compile(s.replace(a,f"ROOT={os.path.dirname(S)+'/wardrobe'!r}"),'compose','exec'))
