"""Wardrobe pieces: Desert Scout (atlas D), Snow Hunter (E), Swamp Tracker (F)."""
from w_a import *
def furx(P_,su=.17,sz_=.17,a=.10,seed=0):
    su*=.72;sz_*=1.55;a*=.85
    """overlapping pointed fur clumps"""
    n=max(4,int(P_/su));R=np.random.default_rng(seed);ph=R.uniform(0,1,400)
    def lay(t,z,o):
        zz=z/sz_+o;r=np.floor(zz).astype(int);fz=zz-r;x=t*n+ph[(r*7+int(o*10))%400];c=np.floor(x);k=ph[((c.astype(int)%n)*13+r*5)%400];fx=x-c-.5+(k-.5)*.25;w=.62*np.minimum(1,(fz+.08)*2.4)
        return (.75+.5*k)*np.clip(1-fz*.9,0,1)**.8*np.clip(1-(np.abs(fx)/np.maximum(w,.05))**2,0,1)
    return lambda t,z,hp:(a*np.maximum(np.maximum(lay(t%1,z,0),lay(t%1,z,.5)*.95),lay(t%1,z,.25)*.85)-.02) if hp else a*.55+0*t
def quiltx(P_,s=.24,a=.055,kind='dia'):
    n=round(P_/s)
    def e(t,z,hp):
        if not hp:return a*.55+0*t
        if kind=='dia':A=t*n+z/s;B=t*n-z/s;return a*np.abs(np.sin(np.pi*A)*np.sin(np.pi*B))**.45
        return a*np.abs(np.sin(np.pi*z/s))**.45
    return e
def sole(hp,z=.05,h=.13,m='sole',w=1.12,d=1.42,b=.045,g=8):return G(g,[(f"box({w},{d},{h},at=(.565,-.09,{z})) | bevel(all,{b},segs={4 if hp else 2})",m)])
def toe(hp,m,z=.21,h=.27,g=9,w=1.14):
    def f(q,v,hh):
        a=np.pi*q;c=np.cos(a);k=np.clip(np.cos(v*np.pi/2),0,1)**.6;return .56+.545*(1-.05*v)*np.sign(c)*np.abs(c)**.38,-.47-.31*k*np.clip(np.sin(a),0,1)**.38,.08+(h+.13)*np.sin(v*np.pi/2)+(.010*np.sin(v*17)*np.sin(a)*(v>.35) if hh else 0)
    return G(g,[(gen(f,hp,90,36,12,5,.045),m)])
def harness(hp,x=.60,k=.17,zt=3.55,zb=2.55,w=.14,yb=.62,m='leather',front=2.75,top=4.30,g=10):
    """two shoulder straps that close: over the shoulder, down the front, under the arm and back to the load"""
    o=[];kt=min(k,.17);zts=zt if isinstance(zt,tuple) else (zt,zt);zbs=zb if isinstance(zb,tuple) else (zb,zb)
    for i,s in enumerate((1,-1)):
        zt,zb=zts[i],zbs[i];p=[(s*x,yb,zt),(s*x,.5+kt+.02,3.95),(s*x,.42,top-.10),(s*x,.15,top),(s*x,-.15,top),(s*x,-.42,top-.12),(s*x,-.5-kt-.02,3.95),(s*(x+.02),-.5-k-.02,3.35),(s*(x+.10),-.5-k-.02,front+.12),(s*.92,-.5-k-.012,front-.02),(s*(1+k*.45),-.5-k*.35,front-.12),(s*(1+k*.62),0,front-.17),(s*(1+k*.45),.5+k*.35,front-.18),(s*.90,.5+k-.02,zb+.02),(s*x,yb,zb)]
        n=[(0,1,0),(0,1,.3),(0,.7,.8),(0,.2,1),(0,-.2,1),(0,-.7,.8),(0,-1,.3),(0,-1,0),(0,-1,0),(s*.25,-1,0),(s*1,-.8,0),(s*1,0,0),(s*1,.8,0),(s*.4,1,0),(0,1,0)]
        o+=G(g+i,[(strap(p,n,w,.045,hp,8),m)])
        o+=G(g+2+i,[(f"({e}) | move({s*(x+.03)},{-.5-k-.075},3.30)",q) for e,q in buckle(.20,.16,hp)])
    return o
def tassel(hp,p,g,r=.075,L=.26,m='redc'):
    x,y,z=p;return G(g,[(f"cone({r},{r*.55:.3f},{L},segs={18 if hp else 8}) | move({x},{y},{z-L*.6:.4f})",m)]+([(f"torus({r*.62:.3f},.014,segs=20,rings=8) | move({x},{y},{z-L*.22:.4f})",'brass')] if hp else []))
# ---------------- 4 DESERT SCOUT ----------------
AT('D')
DES=dict(sand='#CBB083',terracotta='#A85F3E',dusk='#5C5570',sage='#7F8564')
DRB=dict(bone='#D2C3A0',rust='#94573A',slate='#59627A',olive='#7B7A55')
@P('turban_veil','Head','head',dict(cream='#D6C5A0',terracotta='#A85F3E',dusk='#5C5570',teal='#3F6463'),px=1.05,title='Wrapped turban with veil')
def _(hp):
    p=A_([(.02,5.40),(.30,5.42),(.60,5.31),(.77,5.10),(.79,4.92),(.665,4.74)]);c=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))])
    def f(q,v,h):
        th=2*np.pi*q;r=PCH(c,p[:,0])(v*c[-1]);z=PCH(c,p[:,1])(v*c[-1]);k=1. if h else .6
        a=np.sin(z*15+2.1*np.sin(th));b=np.sin(z*15-2.1*np.sin(th)+1.2);r=r*(1+k*(.075*np.maximum(np.abs(a),np.abs(b))**.6*smooth(.05,.3,r)-.045));return r*np.sin(th),-r*np.cos(th)+.03,z+.05*np.cos(th)*(r>.4)
    o=G(0,[(gen(f,hp,170,60,22,9,.04,True),'lin_T')])
    def veil(q,v,h):
        a=(2*q-1)*np.radians(112);r=.655+.03*np.cos(a)+.02*v**2+.018*np.sin(v*13+3.*np.abs(a))*(1 if h else .7);return r*np.sin(a),-r*np.cos(a),4.35-.05*np.cos(a)-.02*np.abs(a)-.36*v
    o+=G(1,[(gen(veil,hp,110,40,16,7,.035),'lin_T')])
    def neck(q,v,h):
        a=np.pi+(2*q-1)*np.radians(95);r=.70+.26*v+.035*np.sin(q*25)*v;return r*np.sin(a)*1.03,-r*np.cos(a),4.86-.78*v-.12*np.abs(2*q-1)*v
    o+=G(2,[(gen(neck,hp,120,36,18,5,.04),'lin_T')])
    return o+G(5,[(f"cyl(.075,.05,segs={28 if hp else 12},axis=y,at=(0,-.835,5.02)) | bevel(all,.018,segs={3 if hp else 1})",'brass')])
@P('point_mantle','Torso','cloak',DES,px=1.05,title='Pointed desert mantle')
def _(hp):
    s=S(T,CAP(4.12,.08)+[(3.97,.18,.17,.11,.11,.2),(3.5,.25,.23,.13,.13,.24),(3.0,.29,.28,.17,.17,.28)],free=True,fold=Folds(401,PT).scatter(12,(3.0,3.7),(50,85),L=(.7,1.1),w=(.07,.11),amp=(.03,.05)),jag=lambda t:-1.0*np.abs(np.cos(2*np.pi*t))**7+.10,jp=1.3,flat=(5,2),cor=2,rr=.2)
    o=[(s.body(hp,[4.14,3.97,3.8,3.6,3.45,3.3,3.15,3.0],t=.06),'canvas_T')]+cowl_(hp,'canvas_T',.70,.18,.36,3.96,g=1)
    o+=G(2,[(s.band(hp,3.055,.13,.02,.05),'loz_T')])
    for i,t in enumerate((0,.5)):
        p=s.at(A_([t]),A_([3.0]),.02,hp)[0];o+=G(3+i,[(f"sphere(.07,segs={18 if hp else 9},rings={12 if hp else 6}) | move{pt(p)}",'brass')])+tassel(hp,(p[0],p[1],p[2]-.03),3+i)
    return o
@P('point_mantle_shoulder','LeftArm','shoulder',DES,mirror=True,title='Mantle shoulder drapes')
def _(hp):
    s=S(ARM,CAP(4.14,.08)+[(3.99,.12,.12,.13,.06,.26),(3.6,.18,.19,.20,.06,.28),(3.2,.24,.26,.28,.06,.3)],fold=Folds(403,AP).scatter(8,(3.1,3.7),(50,85),L=(.6,1.),w=(.07,.1),amp=(.025,.045)),jag=lambda t:-.62*np.clip(np.cos(2*np.pi*(t-.25)),0,1)**3,jp=1.3,rr=.26,flat=(3,3),cor=3)
    return [(s.body(hp,[4.15,3.99,3.8,3.6,3.45,3.3,3.2],t=.06),'canvas_T')]+G(1,[(s.band(hp,3.255,.13,.02,.05),'loz_T')])
@P('desert_robe','Torso','top',DRB,title='Desert under-robe')
def _(hp):
    s=S(T,CAP(4.05)+[(3.92,.05,.05,.05,.05),(3.2,.08,.08,.06,.06),(2.5,.055,.055,.05,.05),(2.1,.06,.06,.055,.055),(1.78,.15,.16,.13,.13,.2)],fold=TF(411,14),flat=(3,2),cor=2,wave=(.02,2.05))
    o=[(s.body(hp,[4.06,3.92,3.6,3.3,3.0,2.7,2.4,2.1,1.95,1.78],t=.05),'lin_T')]+lapels(s,hp,1.85,'loz_T',.19,off=.045)
    return o+([(s.band(hp,1.83,.09,.014),'lin_T')] if hp else [])
@P('desert_panels','LeftLeg','coat',dict(bone='#D2C3A0',terracotta='#A85F3E',slate='#59627A',olive='#7B7A55'),mirror=True,title='Split robe panels')
def _(hp):
    F_=Folds(413,AP).scatter(8,(.6,1.6),(78,90),L=(1.2,1.8),w=(.06,.09),amp=(.02,.035),bend=.03)
    s=S(LEG,dome(.70,.17,.03,(.46,.36,.24,.12))+[(2.0,.20,.20,.18,.03,.2),(1.7,.215,.225,.19,.03,.2),(1.3,.26,.31,.25,.03,.24),(.85,.31,.42,.33,.03,.26)],fold=F_,rr=.18,flat=(3,3),cor=3,jag=lambda t:-.42*np.clip(np.where(t%1<.2,1-np.abs(t%1)/.13,1-np.abs(t%1-.48)/.20),0,1),jp=1.3)
    o=[]
    for i,a in enumerate(((-.125,.13),(.29,.735))):
        o+=G(2*i,[(s.body(hp,[2.46,2.36,2.24,2.12,2.0,1.75,1.5,1.25,1.0,.85],arc=a,t=.05),'lin_T')])+G(2*i+1,[(s.band(hp,.91,.13,.018,.05,arc=(a[0]-.002,a[1]+.002)),'loz_T')])
    return o
@P('sleeve_wrapped','LeftArm','sleeve',DRB,mirror=True,title='Billowed sleeves with bound forearms')
def _(hp):
    s=S(ARM,CAP(4.05)+[(3.95,.06,.06,.07,.05,.24),(3.5,.10,.11,.12,.05,.24),(3.2,.17,.18,.19,.05,.3),(3.02,.17,.18,.18,.05,.3),(2.90,.07,.07,.07,.05,.16),(2.87,.05,.05,.05,.045)],fold=AF(421,8,(3.0,3.5),(.03,.045)).scatter(9,(2.95,3.15),(70,90),L=(.3,.5),w=(.04,.06),amp=(.025,.04)),flat=(3,2),cor=3,rr=.24)
    o=[(s.body(hp,[4.06,3.95,3.72,3.5,3.32,3.16,3.02,2.93,2.87],t=.045),'lin_T')];g=S(ARM,[(2.95,.05,.05,.05,.05),(2.15,.04,.04,.04,.04)]);q=[]
    if hp:q.append((g.body(hp,[],off=.0),'linen'));q+=[(g.band(hp,lambda t,i=i:2.24+.115*i+(.012 if i%2 else -.012)*np.sin(2*np.pi*t),.135,.018+.016*(i%2),.03),'linen') for i in range(6)]
    else:q.append((g.body(hp,[2.92,2.55,2.17],off=.025,t=.05),'linen'))
    return o+G(1,q)+G(2,[(g.ring(hp,2.90,.032,.05),'redc')])
@P('desert_boots','LeftLeg','feet',dict(tan='#A97C4F',umber='#6B4A34',grey='#7D756A'),mirror=True,title='Bound desert boots')
def _(hp):
    s=S(LEG,[(1.02,.07,.07,.07,.05),(.98,.10,.10,.10,.05,.16),(.6,.07,.07,.07,.05),(.25,.065,.065,.065,.05),(.06,.08,.07,.08,.05)],fold=Folds(431,AP).scatter(9,(.2,.9),(0,30),amp=(.012,.025),w=(.03,.05)))
    o=[(s.body(hp,[1.02,.98,.78,.6,.4,.25,.06]),'leath_T')]+sole(hp)+toe(hp,'leath_T')
    for i,ph in enumerate((0,.5)):o+=G(1+i,[(s.cord(hp,[(ph+k*.125,.26+.58*k/10) for k in range(11)],.028,.03,sub=10),'dleather')])
    return o+G(3,[(s.band(hp,.95,.12,.03,.05),'fur')])
@P('tassel_sash','Torso','belt',dict(teal='#2F6463',madder='#8C3D2C',mustard='#B0842F',dusk='#5C5570'),title='Tasselled sash with water skin')
def _(hp):
    s=S(T,[(2.54,.09,.09,.08,.08),(2.49,.135,.135,.12,.12),(2.12,.14,.14,.125,.125),(2.07,.09,.09,.08,.08)],fold=Folds(441,PT).scatter(20,(2.1,2.45),(0,12),L=(.8,1.8),w=(.03,.045),amp=(.014,.024),bend=.08))
    o=[(s.body(hp,[2.54,2.49,2.30,2.12,2.07],t=.05),'loz_T')]+bow(hp,(.50,-.75,2.31),.14,'loz_T',1,w=.13)
    for i,(m,L) in enumerate(((.07,.95),(-.07,.72))):
        x=.50+m*2.4;o+=G(4+i,[(ribbon(hp,[(.50+m,-.77,2.26),(.50+m*2,-.85,1.95),(x,-.88,2.26-L)],(1,0,0),.14,.22,.035,.015,ln=6),'loz_T')])
        for j,q in enumerate((-.065,.065)):o+=tassel(hp,(x+q,-.88,2.26-L+.03),6+2*i+j,.045,.20)
    o+=G(10,[(f"sphere(.27,segs={32 if hp else 22},rings={20 if hp else 11}) | scale(1.0,.42,1.15) | move(-.55,-.82,1.95)",'leather')]+([("torus(.262,.02,segs=40,rings=8) | rot(90,0,0) | scale(1,1,1.15) | move(-.55,-.82,1.95)",'dleather')] if hp else []))
    return o+G(11,[(f"cyl(.06,.12,segs={18 if hp else 9}) | move(-.55,-.82,2.29)",'brass')])+G(12,[(tubep([(-.75,-.66,2.36),(-.70,-.76,2.30),(-.62,-.82,2.30),(-.49,-.82,2.30),(-.41,-.76,2.30),(-.36,-.66,2.36)],.024,hp,8,5),'dleather')])
# ---------------- 5 SNOW HUNTER ----------------
AT('E')
SNO=dict(slate='#5D6F80',ochre='#A57A41',brick='#874636',pine='#4C6156')
FUR=dict(grey='#9A958C',brown='#7E5A3E',white='#E0DACB',black='#4A4543')
@P('fur_hood','Head','head',SNO,px=1.05,title='Fur-ruffed winter hood')
def _(hp):
    def sh(q,v,h):
        a=2*np.pi*q;k=np.cos(v*np.pi/2*.99995)**.55;x=.76*np.cos(a)*k;z=4.58+(.78*np.sin(a))*k+.10*np.sin(v*np.pi*.6);z=np.maximum(z,4.02+.02*np.sin(a*3));z=z+0;
        if h:g_=.045*np.abs(np.sin(a*7+v*9)*np.sin(a*7-v*9))**.45*np.clip((1-v)*6,0,1);x=x*(1+g_);z=4.58+(z-4.58)*(1+g_)
        return x,-.42+1.26*np.sin(v*np.pi/2),z
    o=G(0,[(gen(sh,hp,150,50,24,10,.05,True),'quilt_T')]);n=26;R=np.random.default_rng(5);ph=R.uniform(0,1,200)
    def ruff(q,v,h):
        a=2*np.pi*q;b=2*np.pi*v;r=.19+0*q
        if h:
            r=.16+0*q;x=q*n;c=np.floor(x);fx=x-c-.5
            for sft in(0,.5):bb=(v*3+sft+ph[(c%n).astype(int)]*.6)%1;r=np.maximum(r,.16+.10*(1-bb)*np.clip(1-(np.abs(fx)/(.12+.5*np.minimum(1,bb*2.)))**2,0,1))
        cx,cz=.72*np.cos(a),4.58+.74*np.sin(a);cz=np.maximum(cz,4.06);R_=r*np.cos(b);return cx+R_*np.cos(a),-.46-r*.9*np.sin(b),cz+R_*np.sin(a)
    return o+G(1,[(gen(ruff,hp,260,54,26,8,.02,True),'fur')])
@P('quilt_coat','Torso','coat',SNO,px=1.05,title='Quilted winter coat')
def _(hp):
    s=S(T,CAP(4.08,.04)+[(3.94,.09,.09,.07,.07,.18),(3.3,.12,.12,.09,.09,.2),(2.45,.12,.12,.10,.10,.2),(2.05,.20,.20,.16,.16,.24),(1.75,.28,.30,.24,.24,.26)],ext=quiltx(PT),fold=TF(501,8,(.012,.022)),flat=(3,2),cor=3,rr=.18)
    o=[(s.body(hp,[4.09,3.94,3.7,3.4,3.1,2.8,2.5,2.25,2.05,1.9,1.75],t=.06),'quilt_T')];g=S(T,[(4.02,.15,.15,.12,.12,.2),(2.45,.165,.165,.14,.14,.2),(2.05,.25,.25,.21,.21,.24),(1.75,.33,.35,.29,.29,.26)],rr=.18)
    o+=G(1,[(g.diag(hp,[(g.X(-.34),4.0),(g.X(-.24),2.8),(g.X(-.20),1.72)],g.X(.16),.02,ln=(2,8),t=.05),'leath_T')])
    for i,z in enumerate((3.60,3.15,2.70)):o+=G(2+i,g.put([(f"cyl(.042,.30,segs={16 if hp else 8},axis=x) | bevel(all,.014,segs=1)",'bone'),(tubep([(-.06,.01,0),(0,-.05,0),(.06,.01,0)],.022,hp,8,5),'dleather'),(tubep([(.05,.0,.02),(.13,-.01,.035),(.19,.0,0),(.13,-.01,-.035),(.05,0,-.02)],.018,hp,8,5),'dleather')],g.X(-.26),z,.075,rot=5))
    h=S(T,[(1.98,.26,.27,.22,.22,.24),(1.70,.33,.35,.29,.29,.26)],ext=furx(PT,.15,.15,.07,21),rr=.18,cor=3,jag=jagf(23,28,.04));return o+G(5,[(h.body(hp,[1.92,1.80,1.70],t=.05,z=(1.92,1.70)),'fur')])
@P('quilt_coat_skirt','LeftLeg','coat',SNO,mirror=True,title='Quilted coat skirt')
def _(hp):
    s=S(LEG,dome(.70,.17,.03,(.46,.36,.24,.12))+[(2.0,.19,.19,.16,.03,.2),(1.7,.20,.21,.18,.03,.22),(1.3,.23,.29,.26,.03,.26),(.95,.26,.34,.31,.03,.26)],ext=quiltx(AP),rr=.2,flat=(3,2),cor=3);a=(.0,.735)
    f=S(LEG,[(1.2,.28,.34,.30,.03,.26),(.8,.31,.40,.36,.03,.28)],ext=furx(AP,.15,.15,.08,3),rr=.2,flat=(3,2),cor=3,jag=jagf(5,24,.05));return [(s.body(hp,[2.46,2.36,2.24,2.12,2.0,1.75,1.5,1.25,.95],arc=a,t=.06),'quilt_T')]+G(1,[(f.body(hp,[1.10,.95,.80],arc=a,t=.05,z=(1.10,.8)),'fur')])
@P('fur_mantle','Torso','neck',FUR,px=1.05,title='Heavy fur mantle')
def _(hp):
    s=S(T,CAP(4.16,.10)+[(4.02,.17,.17,.12,.12,.2),(3.6,.25,.27,.15,.15,.28),(3.32,.24,.27,.15,.15,.28)],ext=furx(PT,.17,.18,.12,7),flat=(4,2),cor=3,rr=.2,jag=lambda t:jagf(9,28,.10)(t)-.38*np.clip(np.cos(2*np.pi*(t-.5)),0,1)**2-.18*np.clip(np.cos(2*np.pi*t),0,1)**3,jp=1.)
    o=[(s.body(hp,[4.18,4.02,3.85,3.6,3.45,3.32],t=.06),'fur_T')]
    def rol(q,v,h):
        th=2*np.pi*q;f=.70+.20*np.sin(np.pi*v)**.7+.03*np.sin(th*4)+(0 if h else .05*np.clip(np.sin(np.pi*v),0,1));
        if h:f=f+furx(4.8,.17,.16,.10,11)(q,3.95+.42*v,True)*np.sin(np.pi*np.clip(v,.02,.98))**.4
        return f*1.1*np.cos(th),f*np.sin(th),4.02+.32*v+.06*np.sin(th)
    o+=G(1,[(gen(rol,hp,200,36,24,6,.05,True),'fur_T')])
    return o+G(2,s.put([(f"cyl(.055,.42,segs={18 if hp else 9},axis=x) | bevel(all,.02,segs=1)",'bone'),(tubep([(-.13,.06,.03),(-.13,-.055,0),(-.13,.06,-.03)],.022,hp,8,5),'dleather'),(tubep([(.13,.06,.03),(.13,-.055,0),(.13,.06,-.03)],.022,hp,8,5),'dleather')],0,3.42,.13,rot=6))
@P('fur_shoulder','LeftArm','shoulder',FUR,mirror=True,title='Fur shoulder caps')
def _(hp):
    s=S(ARM,CAP(4.18,.09)+[(4.03,.14,.14,.15,.06,.26),(3.6,.21,.21,.24,.06,.3),(3.32,.20,.20,.22,.06,.3)],ext=furx(AP,.17,.18,.11,13),rr=.26,flat=(3,2),cor=3,jag=lambda t:jagf(11,24,.10)(t)-.22*np.clip(np.cos(2*np.pi*(t-.25)),0,1)**2,jp=1.);return [(s.body(hp,[4.19,4.03,3.85,3.6,3.45,3.32],t=.06),'fur_T')]
@P('sleeve_quilt','LeftArm','sleeve',SNO,mirror=True,title='Quilted sleeves with fur cuffs')
def _(hp):
    s=S(ARM,CAP(4.06,.03)+[(3.95,.07,.07,.08,.05,.24),(3.3,.09,.09,.10,.05,.24),(2.6,.07,.07,.07,.05,.18),(2.46,.055,.055,.055,.045)],ext=quiltx(AP,.21,.05,'row'),fold=AF(511,6,(2.7,3.5),(.015,.025)),rr=.22,flat=(2,2),cor=3);c=S(ARM,[(2.68,.09,.09,.09,.05,.2),(2.5,.14,.14,.14,.06,.24),(2.28,.11,.11,.11,.06,.22)],ext=furx(AP,.15,.15,.08,17),jag=jagf(13,16,.04),rr=.2,cor=3,flat=(2,2))
    return [(s.body(hp,[4.07,3.95,3.7,3.4,3.1,2.8,2.6,2.46]),'quilt_T')]+G(1,[(c.body(hp,[2.68,2.58,2.45,2.28],t=.05),'fur')])
@P('fur_boots','LeftLeg','feet',dict(grey='#9A958C',brown='#7E5A3E',white='#E0DACB'),mirror=True,title='Fur-topped snow boots')
def _(hp):
    s=S(LEG,[(1.0,.09,.09,.09,.05,.2),(.85,.16,.16,.16,.06,.26),(.55,.14,.14,.14,.06,.24),(.44,.09,.09,.09,.05,.2)],ext=furx(AP,.16,.16,.09,19),jag=jagf(15,18,.05),rr=.2,cor=3,flat=(2,2));b=S(LEG,[(.52,.08,.08,.08,.05),(.05,.09,.08,.08,.05)],fold=Folds(521,AP).scatter(6,(.15,.45),(0,25),amp=(.012,.02),w=(.03,.05)))
    o=[(s.body(hp,[1.0,.92,.75,.55,.44],t=.05),'fur_T')]+G(1,[(b.body(hp,[.52,.3,.05]),'dleather')])+sole(hp)+toe(hp,'dleather')
    for i,ph in enumerate((0,.5)):o+=G(2+i,[(s.cord(hp,[(ph+k*.125,.50+.42*k/8) for k in range(9)],.03,.10 if hp else .05,sub=10),'leather')])
    return o
@P('slit_goggles','Head','mask',dict(bone='#D8CCAE',driftwood='#8A7358',dark='#4D4541'),title='Carved snow goggles')
def _(hp):
    def f(q,v,h):
        a=(2*q-1)*np.radians(74);r=.665+.055*np.clip(np.sin(np.pi*v),0,1)**.6-.05*np.exp(-(a/.16)**2);H=.135-.05*np.exp(-(a/.16)**2)-.055*(np.abs(2*q-1))**4;return r*np.sin(a),-r*np.cos(a),4.475+(v-.5)*2*H
    o=G(0,[(gen(f,hp,110,24,20,5,.045),'wood_T')])
    for i,m in enumerate((1,-1)):
        g=lambda q,v,h,m=m:(.752*np.sin(m*.36+(q-.5)*.46),-.752*np.cos(m*.36+(q-.5)*.46),4.475+(v-.5)*.065*(1-.5*(2*q-1)**2));o+=G(1+i,[(gen(g,hp,30,4,6,1,.012),'sole')])
    return o+G(3,[(gen(lambda q,v,h:(.655*np.sin(np.radians(70)+q*np.radians(220)),-.655*np.cos(np.radians(70)+q*np.radians(220)),4.44+.07*v),hp,80,4,16,1,.03),'dleather')])
@P('hide_roll','Torso','back',dict(grey='#9A958C',brown='#7E5A3E',white='#E0DACB'),title='Rolled hide on closed straps')
def _(hp):
    z=3.0;y=1.02
    def f(q,v,h):th=2*np.pi*q;r=.27+(.022*np.sin(th*2+v*5)+furx(1.7,.13,.14,.05,23)(q,v*1.7,True) if h else .02);return -.85+1.70*v,y+r*np.cos(th),z+r*np.sin(th)
    o=[(gen(f,hp,90,90,14,4,.03,True),'fur_T')]
    for i,m in enumerate((1,-1)):
        o+=G(1+i,[(f"cyl(.275,.035,segs={40 if hp else 14},axis=x) | bevel(all,.012,segs=1) | move({m*.86},{y},{z})",'leath_T')])
        o+=G(3+i,[(f"torus(.31,.035,segs={40 if hp else 16},rings={10 if hp else 5}) | rot(0,90,0) | scale(2.2,1,1) | move({m*.55},{y},{z})",'leather')])
    return o+harness(hp,.55,.24,z+.24,z-.24,.13,.80)
# ---------------- 6 SWAMP TRACKER ----------------
AT('F')
STR=dict(gold='#BC9A55',grey='#8A8270',green='#7D7D4C',dark='#65523A')
def tier(part,rows,sd,rag,hp,lz,g,flat=(3,2),arc=None,rr=.22):
    R=np.random.default_rng(sd);f=R.uniform(0,6,4);k=perim(part[2],part[3],rr)
    e=lambda t,z,h:(.020*np.sin(2*np.pi*round(k*5.5)*t+2*np.sin(z*3+f[0]))+.014*np.sin(2*np.pi*round(k*11)*t+f[1]+z*2)+.02*np.sin(2*np.pi*4*t+f[2])) if h else .012+0*t
    s=S(part,rows,ext=e,rr=rr,flat=flat,cor=3,jag=jagf(sd,44 if part is T else 30,rag),jp=1.2);return G(g,[(s.body(hp,lz,arc=arc,t=.05),'straw_T')])
@P('reed_bowl_hat','Head','head',dict(straw='#B79A5E',moss='#7C7B4E',grey='#8A8373',dark='#5B4A38'),px=.9,title='Drooping reed hat')
def _(hp):
    TL=-11;pr=[(.02,5.38),(.42,5.35),(.85,5.17),(1.18,4.89),(1.34,4.58)];wob=lambda th,r:.03*np.sin(th*4+1)*r;d=lambda th,r,h:wob(th,r)+(.014*np.sin(r*52)+.05*np.sin(th*13)*smooth(1.1,1.34,r) if h else 0);k=np.sin(np.radians(TL))
    o=[(disc(hp,pr,26,.05,d,tilt=TL,lp=[pr[0],pr[1],(.65,5.28),pr[2],(1.04,5.03),pr[3],pr[4]]),'reed_T')]
    for i,(r_,z_) in enumerate(((.90,5.175),(1.345,4.58))):o+=G(1+i,[(tubep([(r_*np.sin(a),-r_*np.cos(a),z_+wob(a,r_)-r_*np.cos(a)*k) for a in np.linspace(0,2*np.pi,91 if hp else 27)],.045,hp,10,5),'rope')])
    return o
@P('straw_cape','Torso','cloak',STR,px=1.1,title='Layered straw rain cape')
def _(hp):
    o=tier(T,[(3.0,.13,.13,.10,.10,.2),(1.98,.34,.37,.24,.24,.3)],605,.20,hp,[2.9,2.6,2.3,1.98],0)+tier(T,[(3.75,.12,.12,.09,.09,.2),(2.65,.31,.33,.18,.18,.28)],603,.20,hp,[3.65,3.3,3.0,2.65],1)+tier(T,CAP(4.13,.08)+[(3.97,.16,.16,.11,.11,.2),(3.35,.30,.32,.17,.17,.28)],601,.18,hp,[4.15,3.97,3.75,3.55,3.35],2)
    def c(q,v,h):th=2*np.pi*q;r=.74+.12*np.sin(np.pi*v)+(.018*np.sin(th*44)+.012*np.sin(th*90) if h else 0);return r*1.06*np.sin(th),-r*np.cos(th),4.02+.25*v+.04*np.sin(th*9)*v-.05*np.cos(th)
    o+=G(3,[(gen(c,hp,180,20,26,4,.05,True),'straw_T')])
    return o+bow(hp,(0,-.93,3.74),.12,'rope',4,w=.07)+G(7,[(tubep(PCH(range(3),A_([(m*.03,-.99,3.68),(m*.09,-1.0,3.5),(m*.10,-1.0,3.28)]))(np.linspace(0,2,16 if hp else 5)),.032,hp,10,5),'rope') for m in(1,-1)])
@P('straw_cape_arm','LeftArm','shoulder',STR,mirror=True,title='Straw shoulder tiers')
def _(hp):return tier(ARM,[(3.8,.10,.10,.10,.05,.2),(2.85,.28,.29,.33,.06,.3)],613,.18,hp,[3.65,3.35,3.1,2.85],0,(2,2))+tier(ARM,CAP(4.15,.08)+[(3.99,.13,.13,.14,.06,.26),(3.45,.27,.27,.30,.06,.3)],611,.16,hp,[4.16,3.99,3.8,3.62,3.45],1,(2,2))
@P('straw_skirt','LeftLeg','coat',STR,mirror=True,title='Straw skirt')
def _(hp):return tier(LEG,dome(.71,.17,.03,(.46,.36,.24,.12))+[(2.0,.21,.21,.18,.03,.2),(1.05,.34,.38,.38,.03,.28)],621,.20,hp,[2.46,2.36,2.24,2.12,2.0,1.7,1.4,1.05],0,(3,2))
@P('bog_breeches','LeftLeg','legs',dict(peat='#5A4A3B',moss='#666846',slate='#525C66',clay='#8A6247'),mirror=True,title='Baggy knee breeches')
def _(hp):
    s=S(LEG,dome(.60,.06,.03)+[(2.0,.08,.08,.08,.03),(1.7,.10,.10,.10,.03),(1.45,.15,.16,.15,.03,.2),(1.15,.18,.19,.18,.04,.24),(1.02,.10,.10,.10,.04),(.97,.055,.055,.055,.04)],fold=Folds(631,AP).scatter(12,(1.0,1.6),(50,88),L=(.5,1.),w=(.06,.09),amp=(.03,.05)),flat=(3,2),cor=2)
    return [(s.body(hp,[2.42,2.26,2.0,1.7,1.45,1.3,1.15,1.05,.97],t=.05),'canvas_T')]+G(1,[(s.pan(hp,rectp(.10,.28,1.28,1.66),.03,(30,30),(3,3),t=.035,edge=.06),'deep_T')])
@P('wader_boots','LeftLeg','feet',dict(black='#4E5150',brown='#7A5638',olive='#666A48'),mirror=True,title='Turned-down wading boots')
def _(hp):
    s=S(LEG,[(1.36,.07,.07,.07,.05,.16),(1.0,.09,.09,.09,.05,.18),(.6,.07,.07,.07,.05),(.25,.07,.07,.07,.05),(.05,.09,.08,.08,.05)],fold=Folds(641,AP).scatter(12,(.2,1.0),(0,30),L=(.4,.8),amp=(.02,.035),w=(.04,.06)),flat=(2,2),cor=2);c=S(LEG,[(1.42,.09,.09,.09,.05,.2),(1.38,.15,.15,.15,.05,.24),(1.08,.21,.21,.21,.06,.28)],fold=Folds(643,AP).scatter(6,(1.1,1.35),(0,40),amp=(.012,.02)),jag=lambda t:-.10*np.cos(2*np.pi*t),rr=.2,cor=3,flat=(2,2))
    return [(s.body(hp,[1.36,1.15,.95,.75,.5,.25,.05]),'oil_T')]+G(1,[(c.body(hp,[1.42,1.38,1.22,1.08],t=.06),'oil_T')])+sole(hp,h=.15)+toe(hp,'oil_T',.23,.30)+G(2,[(s.band(hp,.62,.09,.035,.045),'leather')])+G(3,s.put(buckle(.16,.15,hp),.14,.62,.075))
@P('cloth_half_mask','Head','mask',dict(moss='#5F6447',ink='#3F4654',clay='#8A5A40',ash='#87817A'),title='Loose cloth half-mask')
def _(hp):
    def f(q,v,h):
        th=2*np.pi*(q-.5);fr_=np.cos(th);k=1. if h else .7;r=.66+.05*np.sin(np.pi*v)+.05*(1-v)*np.clip(fr_,0,1)+k*.018*np.sin(v*15+2.5*np.sin(th))+(.012*np.sin(v*24-3*np.sin(th*1.5)) if h else 0);return r*np.sin(th),-r*np.cos(th),3.94+(.40+.03*fr_)*v
    o=[(gen(f,hp,140,34,24,7,.04,True),'canvas_T')]+[(e,m,g) for e,m,g in G(1,[(knot(0,.76,4.22,.09,hp),'canvas_T')])]
    for i,m in enumerate((1,-1)):o+=G(2+i,[(ribbon(hp,[(m*.05,.78,4.22),(m*.15,.95,4.02),(m*.20,1.0,3.62)],(1,0,0),.10,.17,.035,.015,m*3,6),'canvas_T')])
    return o
@P('creel_belt','Torso','belt',dict(straw='#B79A5E',grey='#8A8373',dark='#6A543C'),title='Rope belt with fishing creel')
def _(hp):
    s=S(T,[(2.6,.09,.09,.08,.08),(1.9,.10,.10,.09,.09)]);o=beltring(hp,s,(2.34,2.23))
    def f(q,v,h):a=2*np.pi*q;k=.30+.06*np.sin(np.pi*v)-.05*v;w=(.014*np.sign(np.sin(a*13))*np.sin(v*44) if h else 0);return (k+w)*1.25*np.cos(a),(k+w)*.72*np.sin(a),-.30+.58*v
    b=G(2,[(gen(f,hp,130,44,18,5,.03,True),'reed_T')])+G(3,[(f"cyl(.36,.07,segs={36 if hp else 16}) | scale(1.05,.64,1) | move(0,0,.30)",'reed_T')])+G(4,[(f"cyl(.30,.04,segs={36 if hp else 16}) | scale(1.2,.70,1) | move(0,0,-.29)",'reed_T')])+G(5,[(bx(.10,.05,.24,.015,hp)+" | move(0,-.25,.24)",'leather')])
    b+=G(6,[(tubep(PCH(range(5),A_([(m*.30,.26,-.1),(m*.30,.27,.20),(m*.28,.20,.42),(m*.28,.02,.46),(m*.28,-.10,.38)]))(np.linspace(0,4,20 if hp else 7)),.03,hp,8,5),'leather') for m in(1,-1)])
    o+=[(f"({e}) | rot(0,0,180) | move(.30,1.03,1.90)",m,g) for e,m,g in b]
    o+=G(8,s.put([(bx(.13,.07,.55,.03,hp)+" | move(0,-.02,-.12)",'dleather')],s.X(-.62),2.12,.14,rot=12))+G(9,s.put([(bx(.09,.08,.28,.03,hp)+" | move(0,-.02,.28)",'wood')],s.X(-.62),2.12,.14,rot=12))+G(10,s.put([(f"cyl(.08,.045,segs={18 if hp else 9}) | move(0,-.02,.15)",'iron')],s.X(-.62),2.12,.14,rot=12))
    o+=bow(hp,(0,-.78,2.28),.11,'rope',11,w=.07);return o+G(14,[(tubep([(m*.03,-.84,2.22),(m*.08,-.87,2.0),(m*.09,-.87,1.75-m*.05)],.03,hp,8,5),'rope') for m in(1,-1)])
