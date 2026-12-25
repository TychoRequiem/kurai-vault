exec(open(r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src\_wfix.py",encoding='utf-8-sig').read().split("ed('w_kit.py'")[0])
ed('w_kit.py',("s.fold((t%1)*s.P,z","s.fold((t%1)*s.fold.P,z"),
 ("zz=zz+wz*(.10+.08*np.clip((1-ax)/.36,0,1))*(1-smooth(.78,.42,ax)*smooth(.1,-.35,Y_))","zz=zz+wz*rise(ax)"),
 ("class S:","def rise(ax):return (.10+.08*np.clip((1-ax)/.36,0,1))*(1-smooth(.80,.50,ax))\nclass S:"),
 ("def tubep(g,r,hp,m=12,l=6):return","def tubep(g,r,hp,m=12,l=6):\n    l=min(l,4 if r<.032 else 5);return"))
ed('w_bake.py',("'COL':(.45,.45,.45,1)","'COL':(-1,-1,-1,1)"),("    (\"margin=.0032\"","    (\"b.margin=RES//170\",\"b.margin=0\"),(\"margin=.0032\""),("(.64,.565,.44)","(.50,.435,.32)")) if "'COL':(.45" in open(S+'/w_bake.py').read() else print('no COL')
ed('w_compose.py',("exec(compile(s.replace(a","""c=";n=g['COL'].shape[0]";assert c in s
s=s.replace(c,\"\"\"
from scipy.ndimage import distance_transform_edt as _E
_m=g['COL'][...,0]<-.5;_i=_E(_m,return_distances=False,return_indices=True)
for _k in g:g[_k]=g[_k][_i[0],_i[1]]
n=g['COL'].shape[0]\"\"\")
exec(compile(s.replace(a"""))
ed('w_a.py',("def lapels(s,hp,z0=2.3,m='deep_T',w=.17,off=.06,low=.55,zc=3.12,top=.40,t=.04,g=1,neck=True,h=.26)","def lapels(s,hp,z0=2.3,m='deep_T',w=.17,off=.06,low=.55,zc=3.12,top=.40,t=.04,g=1,neck=True,h=.34)"),
 (".665,.07,146,.05,3.97,lnu=14)",".655,.02,146,.045,3.97,lnu=16)"),("R=.70,b=.23,h=.52,z=3.90","R=.76,b=.20,h=.52,z=3.92"),
 ("dome(.71,.18,.03,(.46,.36,.24,.12))+[(2.0,.21,.21,.19,.03,.22),(1.7,.22,.23,.20","dome(.735,.20,.03,(.46,.36,.24,.12))+[(2.0,.235,.235,.21,.03,.22),(1.7,.235,.24,.21"),
 (".026,.065,sub=10),'rope')",".026,.10,sub=10),'rope')"),("s.X(.88),2.10,.11)","s.X(-.36),2.08,.13)"),
 ("lambda q:.27*(1-.5*np.abs(q)**3),.74,.08,142,.055,4.02,lnu=16)","lambda q:.40*(1-.5*np.abs(q)**3),.725,.03,142,.055,4.0,lnu=18)"),("off=.045,h=.22)]","off=.045,h=.33)]"),("off=.035,g=6,h=.25)","off=.035,g=6,h=.30)"),
 ("linen='#CDBE9E',saffron","linen='#D6C9AC',saffron"),
 ("y=-.645+1.29*v;x=.43+.62*a;return x,y,4.03+.235*(1-np.abs(y/.655)**4)**.5+.05*np.clip((1-x)/.4,0,1)*(1-(y/.66)**2)+","y=-.655+1.31*v;x=.47+.56*a;return x,y,4.03+(.13+rise(x))*(1-np.abs(y/.665)**5)**.5+"),
 ("(0,.72,4.28),(.45,.62,4.30),(.74,.25,4.33),(.76,-.35,4.30),(.68,-.72,4.02),(.50,-.80,3.50),(.24,-.83,3.12),(0,-.84,3.00)","(0,.72,4.30),(.46,.56,4.32),(.72,.12,4.36),(.66,-.32,4.34),(.56,-.62,4.14),(.49,-.80,3.84),(.37,-.82,3.48),(.2,-.83,3.18),(0,-.84,3.04)"),
 ("    o+=G(5,[(ribbon(hp,[(0,-.922,1.10),(0,-.945,1.03),(0,-.952,.965)],(1,0,0),.60,.63,.055,.02,3,2),'deep_T')])\n",""))
s=open(S+'/w_b.py',encoding='utf-8').read();s=s.replace("top=4.36","top=4.30").replace("dome(.69,.16,.03","dome(.70,.17,.03");open(S+'/w_b.py','w',encoding='utf-8').write(s)
s=open(S+'/w_looks.py',encoding='utf-8-sig').read()
if '\n4:' not in s:
    s=s.replace("'split_sock_sandals:straw']}","'split_sock_sandals:straw'],\n4:['turban_veil:cream','desert_robe:rust','point_mantle:sand','point_mantle_shoulder:sand','sleeve_wrapped:rust','desert_panels:terracotta','trousers_gathered:dust','desert_boots:tan','tassel_sash:teal'],\n5:['fur_hood:white','slit_goggles:bone','quilt_coat:slate','quilt_coat_skirt:slate','sleeve_quilt:slate','fur_mantle:brown','fur_shoulder:brown','trousers_gathered:char','fur_boots:brown','hide_roll:grey'],\n6:['reed_bowl_hat:straw','cloth_half_mask:moss','wrap_top:moss','sleeve_travel:moss','straw_cape:gold','straw_cape_arm:gold','straw_skirt:gold','bog_breeches:peat','wader_boots:brown','hand_guard_cloth:moss']}");open(S+'/w_looks.py','w',encoding='utf-8').write(s)
