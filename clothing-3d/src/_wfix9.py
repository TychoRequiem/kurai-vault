exec(open(r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src\_wfix.py",encoding='utf-8-sig').read().split("ed('w_kit.py'")[0])
ed('w_compose.py',("_m=(g['COL'][...,0]<-.5)|(g['COL'][...,:3].max(-1)<1e-6);","from scipy.ndimage import binary_dilation as _B\n_m=(g['COL'][...,0]<-.5)|_B(np.abs(g['COL'][...,:3]).max(-1)<.004,iterations=2);"))
ed('w_bake.py',("<.11*dg","<.045*dg"),("(26,26,5)","(58,58,6)"),("'fur':.50,'reed'","'fur':.70,'reed'"),("'fur':.75,'reed'","'fur':.42,'reed'"))
ed('w_a.py',("(1-.45*np.abs(q)**3),.675,.07,142,.055,3.86,lnu=18)","(1-.45*np.abs(q)**3),.715,.05,142,.055,3.94,lnu=18)"),("q:.52*(1-","q:.44*(1-"),(",.34,.50,lin='linen')",",.34,.50)"))
ed('w_b.py',("def furx(P_,su=.17,sz_=.17,a=.10,seed=0):","def furx(P_,su=.17,sz_=.17,a=.10,seed=0):\n    su*=.72;sz_*=1.55;a*=.85"),
 ("def sole(hp,z=.05,h=.13,m='sole',w=1.24,","def sole(hp,z=.05,h=.13,m='sole',w=1.12,"),("at=(.5,-.08,{z})","at=(.565,-.09,{z})"),
 ("def toe(hp,m,z=.21,h=.27,g=9,w=1.14):return G(g,[(f\"box({w},.42,{h},at=(.5,-.56,{z})) | bevel(all,.12,segs={5 if hp else 2})\",m)])",
  "def toe(hp,m,z=.21,h=.27,g=9,w=1.14):\n    def f(q,v,hh):\n        a=np.pi*q;c=np.cos(a);k=np.clip(np.cos(v*np.pi/2),0,1)**.6;return .56+.545*(1-.05*v)*np.sign(c)*np.abs(c)**.38,-.47-.31*k*np.clip(np.sin(a),0,1)**.38,.08+(h+.13)*np.sin(v*np.pi/2)+(.010*np.sin(v*17)*np.sin(a)*(v>.35) if hh else 0)\n    return G(g,[(gen(f,hp,90,36,12,5,.045),m)])"),
 ("(s*(.92),-.5-k+.01,front-.06),(s*(1+k*.8),-.28,front-.14),(s*(1+k*.8),.28,front-.17)","(s*.92,-.5-k-.012,front-.02),(s*(1+k*.45),-.5-k*.35,front-.12),(s*(1+k*.62),0,front-.17),(s*(1+k*.45),.5+k*.35,front-.18)"),
 ("(s*.4,-1,0),(s*1,-.3,0),(s*1,.3,0),","(s*.25,-1,0),(s*1,-.8,0),(s*1,0,0),(s*1,.8,0),"),
 ("4.35-.05*np.cos(a)-.02*np.abs(a)-(.38+.22*np.cos(a/2)**4)*v","4.35-.05*np.cos(a)-.02*np.abs(a)-.36*v"),(".66+.03*np.cos(a)+.10*v**2",".655+.03*np.cos(a)+.02*v**2"),
 ("    for i,m in enumerate((1,-1)):o+=G(3+i,[(ribbon(hp,[(m*.60,-.42,4.40),(m*.72,-.10,4.55),(m*.79,.10,4.86)],(0,.5,-.5),.12,.18,.035,.01,ln=5),'lin_T')])\n",""),("    # crossing band that ties veil to turban on both sides\n",""),
 ("[(3.97,.15,.15,.10,.10,.2),(3.5,.20,.21,.12,.12,.24),(3.0,.25,.27,.16,.16,.28)]","[(3.97,.18,.17,.11,.11,.2),(3.5,.25,.23,.13,.13,.24),(3.0,.29,.28,.17,.17,.28)]"),
 ("dome(.70,.17,.03,(.46,.36,.24,.12))+[(2.0,.20,.20,.18,.03,.2),(1.7,.21,.22,.19,.03,.2),(1.3,.23,.28,.23,.03,.24),(.85,.27,.38,.30,.03,.26)]","dome(.70,.17,.03,(.46,.36,.24,.12))+[(2.0,.20,.20,.18,.03,.2),(1.7,.215,.225,.19,.03,.2),(1.3,.26,.31,.25,.03,.24),(.85,.31,.42,.33,.03,.26)]"),
 ("(.04 if i%2 else -.04)*np.sin(2*np.pi*t),.135,.022+.014*(i%2),.03)","(.012 if i%2 else -.012)*np.sin(2*np.pi*t),.135,.018+.016*(i%2),.03)"),
 ("k=np.cos(v*np.pi/2*.985)**.55","k=np.cos(v*np.pi/2*.99995)**.55"),("8,.05,True),'leath_T')]);n=26","10,.05,True),'quilt_T')]);n=26"),("20,8,.02,True),'fur_T')","20,8,.02,True),'fur')") if False else ("26,8,.02,True),'fur_T')","26,8,.02,True),'fur')"),
 ("dict(grey='#A39E96',brown='#8A6547',white='#E2DDD0',black='#4F4A48'),px=1.05,title='Fur-ruffed","SNO,px=1.05,title='Fur-ruffed"),("(.014*np.sin(a*9)*np.sin(v*9) if h else 0)","0"),
 ("return x,-.42+1.26*np.sin(v*np.pi/2),z","\n        if h:g_=.045*np.abs(np.sin(a*7+v*9)*np.sin(a*7-v*9))**.45*np.clip((1-v)*6,0,1);x=x*(1+g_);z=4.58+(z-4.58)*(1+g_)\n        return x,-.42+1.26*np.sin(v*np.pi/2),z"),
 ("(.20,-.02,.035),(.28,.0,0),(.20,-.02,-.035)","(.13,-.01,.035),(.19,.0,0),(.13,-.01,-.035)"),("harness(hp,.55,.21,","harness(hp,.55,.24,"))
ed('w_c.py',("(.035 if i%2 else -.035)*np.sin(2*np.pi*t),.12,","(.012 if i%2 else -.012)*np.sin(2*np.pi*t),.12,"))
s=open(S+'/w_looks.py',encoding='utf-8').read()
s=s.replace("'trousers_gathered:dust','desert_boots","'bog_breeches:clay','desert_boots").replace("'fur_hood:white'","'fur_hood:slate'").replace("'trousers_gathered:char','fur_boots","'bog_breeches:peat','fur_boots").replace("'sleeve_travel:moss','straw_cape","'sleeve_wrapped:olive','straw_cape").replace("'wader_boots:brown','hand_guard_cloth:moss'","'wader_boots:brown'").replace("'trousers_gathered:olive','guard","'bog_breeches:moss','guard").replace("'trousers_gathered:indigo','field","'bog_breeches:slate','field")
open(S+'/w_looks.py','w',encoding='utf-8').write(s)
