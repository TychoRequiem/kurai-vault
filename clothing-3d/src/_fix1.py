import re
R=r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src"
def sub(f,L):
    s=open(f'{R}/{f}').read()
    for a,b in L:
        assert s.count(a)>=1,(f,a[:80]); s=s.replace(a,b)
    open(f'{R}/{f}','w').write(s)
s=open(f'{R}/village.py').read()
i=s.index("    o.append((patch(T,lambda A,B:(1.50+(PT-1.50");j=s.index("    o.append((over(.10,1.06,3.70")
s=s[:i]+"    o.append((patch(T,lambda A,B:(1.42+(BK-line(2.74+1.28*B)-1.42)*A,2.74+1.28*B),VO+.05,hp,(110,80),(5,4),t=.07,edge=.05,puff=.45,disp=q),'canvas_T'))\n"+s[j:]
open(f'{R}/village.py','w').write(s)
sub('kit.py',[("amp=amp*1.2;","amp=amp*1.45;"),("tint=None,mirror=False,px=1.):","tint=None,mirror=False,px=1.,cage=.09):"),("mirror=mirror,px=px)","mirror=mirror,px=px,cage=cage)")])
sub('bake.py',[("META[n].get('cage',.07);b.max","META[n].get('cage',.09);b.max"),("b.max_ray_distance=.42","b.max_ray_distance=META[n].get('cage',.09)+.34"),
 ("('COL','EMIT',4),('PRM','EMIT',2)","('COL','EMIT',1),('PRM','EMIT',1)"),("me.materials.clear();o.select_set(True)","me.materials.clear();o.select_set(True)\n    if me.has_custom_normals:bpy.ops.mesh.customdata_custom_splitnormals_clear()"),
 ("((.80,.80,.80),.88","((.68,.68,.68),.88"),("((.80,.80,.80),.82","((.68,.68,.68),.82"),("((.78,.78,.78),.9","((.66,.66,.66),.9"),("((.8,.8,.8),.8","((.68,.68,.68),.8"),
 ("((.036,.029,.026),.55","((.046,.027,.019),.58"),("((.40,.42,.45),.36,1","((.30,.32,.35),.44,.85"),("((.56,.36,.13),.38,1","((.46,.28,.10),.42,.85"),
 ("k*20));bs=.0045","k*34));bs=.0009"),("k*20));bs=.0035","k*34));bs=.0009"),
 (".07 if kind in('twill','knit') else .14",".025 if kind in('twill','knit') else .09"),("math_(t,'MULTIPLY',fine,.5),math_(t,'MULTIPLY',big,.8));bs=.008","math_(t,'MULTIPLY',fine,.25),math_(t,'MULTIPLY',big,.8));bs=.004"),
 ("math_(t,'MULTIPLY',cav,.55)","math_(t,'MULTIPLY',cav,.65)")])
sub('compose.py',[("aom=.30+.70*ao**1.15;","aom=.22+.78*ao**1.35;"),("col=ds(col);T=ds(T);","_t=.25;_m=(1-T)+T*_t;tgt=ds(col*_m);T=ds((T>.5).astype(np.float32));col=tgt/((1-T)+T*_t);")])
W=[
 ("def hem(part,z,off,hp,w=.07,mat='dleather',t=.045,flat=(2,2)):return (band(part,lambda s:0*s+z,w,off,hp,t=t,flat=flat),mat)",
  "def hem(part,z,off,hp,w=.07,mat='dleather',t=.045,flat=(2,2),f=None):return (band(part,lambda s:0*s+z,w,off,hp,t=t,flat=flat,disp=None if f is None else (lambda u,zz,h:f(u,0*u+z,1. if h else 1.6))),mat)"),
 ("hem(ARM,3.08,.17,hp,.085,'dleather',.04)","hem(ARM,3.08,.18,hp,.085,'dleather',.045,f=f)"),("hem(LEG,.955,.17,hp,.08,'dleather',.04)","hem(LEG,.955,.19,hp,.085,'dleather',.045,f=f)"),("hem(ARM,2.36,.05,hp,.07,'dleather',.03)","hem(ARM,2.36,.055,hp,.07,'dark_T',.03,f=f)"),
 ("scatter(9,(2.75,3.2),(5,35)","scatter(9,(3.10,3.42),(5,30)"),("scatter(6,(3.3,3.85),(30,70)","scatter(6,(3.40,3.7),(30,60)"),("(3.5,.06),(3.0,.085),(2.7,.075),(2.45,.05)","(3.6,.065),(3.25,.085),(3.02,.055),(2.45,.045)"),("[4.07,4.03,3.6,3.3,3.1,2.9,2.7,2.5,2.31]","[4.07,4.03,3.6,3.4,3.22,3.06,2.7,2.31]"),
 ("flat=(1,0) if False else (2,1),disp=wob","flat=(1,1),cor=5,disp=wob"),("(band(HEAD,zf,.23,.022,","(band(HEAD,zf,.23,.050,"),(".062,hp,(50,24),(4,1)",".088,hp,(50,24),(6,1)"),("HEAD,u,z,.075,r=HR)","HEAD,u,z,.10,r=HR)"),("move(0,.70,4.76)","move(0,.73,4.76)"),
 ("tail((m*.07,.70,4.76),-1,L,.13,.22,hp,sd,side=(1,.0,0),curl=.20,sway=m*.20)","tail((m*.07,.72,4.78),-1,L,.13,.22,hp,sd,side=(1,.0,0),curl=.27,sway=m*.24,fast=True)"),
 ("curl=.1,t=.025,sway=0.):","curl=.1,t=.025,sway=0.,fast=False):"),("curl*np.sin(v*2.6)+","curl*(np.sin(min(v*7,1.57)) if fast else np.sin(v*2.6))+"),("n=(16,46) if hp else (2,5)","n=(16,46) if hp else (2,7)"),
 ("pts=[(1.10,.10,2.35),(1.0,.5+k,2.50)","pts=[(1.22,0,2.30),(1.21,.45,2.34),(1.0,.5+k+.02,2.48)"),("(1.0,-.5-k,2.32),(1.10,-.1,2.25)]","(1.0,-.5-k-.02,2.40),(1.21,-.45,2.32),(1.22,0,2.30)]"),("n=[(1,.2,0),(.3,1,0)","n=[(1,0,0),(1,.3,0),(.3,1,0)"),("(.3,-1,0),(1,-.2,0)]","(.3,-1,0),(1,-.3,0),(1,0,0)]"),
 ("(m*.72,-.70,3.7),(m*.84,-.69,3.1),(m*1.02,-.66,2.6)]","(m*.72,-.695,3.7),(m*.72,-.69,3.0),(m*.70,-.70,2.12)]"),
 ("    o.append((patch(T,lambda A,B:(-.90+(wR(2.25+.62*B)+.80)*A,2.25+.62*B),.150,hp,(60,40),(2,1),t=.03,edge=.04),'canvas_T'))\n",""),
 ("    for a0,a1 in((-.40,1.55),(1.62,2.42)):","    for a0,a1 in((-.40,2.42),):"),("n if a1<1.6 else((60,40) if hp else (4,3)),n if not hp and a1<1.6 else (4,3)","(150,40),(11,3)"),("(120,6) if hp else (10,1),(10,1) if a1<1.6 else(4,1)","(150,6),(11,1)"),
 ("w=st*1.45;","w=st*1.25;"),("off+.012*(i%2)+R.uniform(0,.012)","off+.026*(i%2)+R.uniform(0,.012)"),("off+.02),(z0+.01,off+.025)","off+.035),(z0+.01,off+.035)"),
 ("[(3.02,.05),(3.01,.10),(2.75,.095),(2.50,.085),(2.49,.05)]","[(3.02,.05),(3.01,.125),(2.75,.12),(2.50,.105),(2.49,.05)]"),("(.56,2.98)),.135,hp","(.56,2.98)),.165,hp"),("z,.07,.115 if hp else .125,hp,t=.05","z,.07,.145,hp,t=.05"),("ARM,0.,z,.15) if hp","ARM,0.,z,.175) if hp"),
 ("[(.70,.06),(.69,.115),(.60,.11),(.3,.085)","[(.66,.05),(.65,.09),(.58,.095),(.3,.085)"),("lz=None if hp else[.70,.55,.05]","lz=None if hp else[.66,.05]"),("for z in(.36,.56):","for z in(.32,.52):"),("hem(LEG,.685,.115,hp,.06,'leather',.045)","hem(LEG,.64,.095,hp,.05,'leather',.04)"),
 ("(.85,.15),(.62,.12),(.50,.06),(.46,.03)]","(.92,.15),(.76,.15),(.68,.11),(.66,.04)]"),("[2.08,1.75,1.45,1.2,1.0,.8,.62,.46]","[2.08,1.75,1.45,1.2,1.0,.85,.74,.66]"),
 ("return coatpanel(.10,1.42,111,hp)","return coatpanel(.10,1.42,111,hp,1.28,.24)"),("D=lambda U,Z,B,h:.17+","D=lambda U,Z,B,h:.19+"),
 ("    o.append((patch(T,lambda A,B:(lambda U,_:(U,dz-L+.10*B-.015))","    if not hp:return o\n    o.append((patch(T,lambda A,B:(lambda U,_:(U,dz-L+.10*B-.015))"),
 ("R.uniform(.42,.62),R.uniform(.17,.21)","R.uniform(.24,.34),R.uniform(.15,.19)"),(".625-.27+.27",".60-.27+.27"),("(.625,4.55)]","(.60,4.55)]"),("cyl(.622,.42","cyl(.605,.42"),
 ("y=-.695;o=[(f\"box(.27,.03,.215,at=(0,{y},4.81))","y=-.725;o=[(f\"box(.34,.03,.225,at=(0,{y},4.81))"),("emb(v,.20,.012,hp)","emb(v,.225,.012,hp)"),
]
s=open(f'{R}/wardrobe.py').read()
for a,b in W:
    assert a in s,a[:90]; s=s.replace(a,b)
# trousers: remove knee patch + stitching (plain uniform trousers)
i=s.index("    o.append((patch(LEG,rectp(-.36,.36,.98,1.42)");j=s.index("    return o\n@piece('boot'");s=s[:i]+s[j:]
for n in('scarf','sash','kerchief','arm_wrap','shin_wrap','trousers','trousers_crop','shorts','coattail_front','coattail_back','jacket_skirt','sleeve_long','sleeve_short','tunic','headband'):
    s,c=re.subn(r"(@piece\('%s',[^\n]*)\)\n"%n,r"\1,cage=.14)\n",s); assert c==1,n
open(f'{R}/wardrobe.py','w').write(s)
