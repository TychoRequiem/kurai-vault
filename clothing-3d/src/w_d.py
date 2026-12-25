"""Wardrobe pieces: Seal Scholar (atlas J), Night Infiltrator (K), Festival Noble (L)."""
from w_c import *
# ---------------- 10 SEAL SCHOLAR ----------------
AT('J')
SCH=dict(jade='#54796B',plum='#6A4A63',ochre='#A97F35',ink='#3F4A63')
@P('scholar_cap','Head','head',dict(ink='#3F4454',plum='#5D4458',jade='#3F6256',brown='#5E4636'),title='Tall folded scholar cap')
def _(hp):
    def f(q,v,h):
        a=2*np.pi*q;sq=.40+.35*(1-v);r=.70+.03*v+.05*np.exp(-((v-.0)/.12)**2)
        c,s_=np.cos(a),np.sin(a);x=r*np.sign(s_)*np.abs(s_)**(.55+.45*(1-v));y=-r*np.sign(c)*np.abs(c)**(.55+.45*(1-v));z=4.72+.98*v+.10*v*np.cos(a)*-1+(.014*np.sin(v*9+3*s_) if h else 0);return x*(1-.05*v),y*(1-.10*v)+.10*v,z
    o=G(0,[(gen(f,hp,170,50,24,5,.05,True),'canvas_T')])
    o+=G(1,[(gen(lambda q,v,h:((lambda p,k:(p[0]*k,.10+(p[1]-.10)*k,p[2]*k+5.70*(1-k)+.05*(1-k*k)))(f(q,0*q+.97,False),.97*(1-v)+.004)),hp,120,16,24,3,.03,True),'canvas_T')])
    o+=G(2,[(gen(lambda q,v,h:((.755+.02*np.sin(np.pi*v))*np.sin(2*np.pi*q),-(.755+.02*np.sin(np.pi*v))*np.cos(2*np.pi*q),4.68+.17*v),hp,130,10,24,2,.03,True),'deep_T')])
    # two soft tails behind
    for i,m in enumerate((1,-1)):o+=G(3+i,[(ribbon(hp,[(m*.20,.74,4.80),(m*.24,.92,4.55),(m*.27,.99,4.1),(m*.30,1.02,3.55)],(1,0,0),.15,.24,.03,.015,m*2,7),'deep_T')])
    return o+G(5,[(f"box(.17,.05,.17) | bevel(all,.03,segs={3 if hp else 1}) | rot(0,45,0) | move(0,-.79,4.77)",'brass')])
@P('scholar_robe','Torso','coat',SCH,px=1.1,title='Layered scholar robe')
def _(hp):
    s=S(T,CAP(4.08)+[(3.95,.09,.10,.07,.07),(3.3,.13,.13,.09,.09,.18),(2.5,.11,.11,.09,.09,.16),(2.15,.13,.13,.12,.12,.18),(1.74,.21,.22,.19,.19,.22)],fold=TF(1001,14,(.03,.045)),flat=(3,2),cor=3,wave=(.02,2.1),rr=.16);o=[(s.body(hp,[4.10,3.95,3.65,3.35,3.05,2.75,2.45,2.15,1.95,1.74],t=.05),'canvas_T')]
    o+=[(e,m,g) for e,m,g in lapels(s,hp,1.82,'loz_T',.24,off=.05,low=.5,zc=3.2,top=.42)]+[(e,'linen',g+3) for e,_m,g in lapels(s,hp,3.1,w=.10,off=.02,low=.12,zc=3.36,top=.30,neck=False)]
    b=S(T,[(2.62,.13,.13,.11,.11,.16),(2.0,.14,.14,.12,.12,.18)],fold=Folds(1003,PT).scatter(14,(2.2,2.5),(0,8),L=(.8,1.6),w=(.03,.04),amp=(.01,.016),bend=.05));o+=G(8,[(b.band(hp,2.36,.34,.03,.05,rnd=.02),'deep_T')])+G(9,[(b.ring(hp,2.36,.032,.07),'redc')])
    return o+bow(hp,(0,-.74,2.36),.10,'redc',10)+G(13,[(tubep(PCH(range(3),A_([(m*.03,-.80,2.30),(m*.08,-.86,2.0),(m*.09,-.87,1.72)]))(np.linspace(0,2,16 if hp else 4)),.028,hp,8,5),'redc') for m in(1,-1)])
@P('scholar_skirt','LeftLeg','legs',SCH,mirror=True,px=1.05,title='Long scholar robe skirt')
def _(hp):
    s=S(LEG,dome(.64,.09,.03,(.44,.32,.18))+[(2.0,.13,.13,.12,.03),(1.6,.16,.17,.15,.03,.18),(1.0,.20,.24,.21,.03,.22),(.24,.26,.34,.30,.03,.24)],fold=Folds(1005,AP).scatter(9,(.5,1.5),(80,90),L=(1.2,1.8),w=(.06,.09),amp=(.02,.035),bend=.03),rr=.18,flat=(3,2),cor=3,wave=(.03,1.5))
    return [(s.body(hp,[2.44,2.32,2.16,2.0,1.7,1.4,1.1,.8,.5,.24],t=.05),'canvas_T')]+G(1,[(s.band(hp,.36,.22,.02,.055),'loz_T')])
@P('sleeve_scholar','LeftArm','sleeve',SCH,mirror=True,title='Long scholar sleeves with patterned cuffs')
def _(hp):
    s,o=bell(hp,1007,2.40,(.20,.32),.28,.34,trim=None);return o+G(1,[(s.band(hp,2.50,.24,.022,.055),'loz_T')])
@P('great_scroll','Torso','back',dict(cream='#D3C6A4',ochre='#B98F4C',teal='#4C7674',red='#96483A'),px=1.1,title='Great scroll slung on closed straps')
def _(hp):
    AX=lambda e:f"({e}) | rot(0,-28,0) | move(0,1.10,3.05)"
    f=lambda q,v,h:(-1.05+2.10*v,(.30+(.006*np.sin(v*60) if h else 0))*np.cos(2*np.pi*q),(.30+(.006*np.sin(v*60) if h else 0))*np.sin(2*np.pi*q))
    o=G(0,[(AX(gen(f,hp,80,40,18,3,.03,True)),'lin_T')])
    for i,m in enumerate((1,-1)):
        o+=G(1+i,[(AX(f"cyl(.35,.10,segs={56 if hp else 20},axis=x) | bevel(all,.03,segs={3 if hp else 1}) | move({m*1.08},0,0)"),'wood'),(AX(f"cyl(.12,.26,segs={32 if hp else 12},axis=x) | bevel(all,.03,segs={3 if hp else 1}) | move({m*1.24},0,0)"),'brass')])
        o+=G(3+i,[(AX(f"cyl(.325,.16,segs={56 if hp else 20},axis=x) | bevel(all,.012,segs=1) | move({m*.60},0,0)"),'loz_T')])
    o+=G(5,[(AX(f"cyl(.33,.09,segs={56 if hp else 20},axis=x) | bevel(all,.015,segs=1)"),'redc')])
    return o+[(e,m,g) for e,m,g in harness(hp,.50,.22,(3.42,2.92),(3.18,2.66),.14,.86)]
@P('scroll_belt','Torso','belt',dict(brown='#7A5638',black='#4A4542',green='#5E6547'),title='Belt with scroll loops and ink case')
def _(hp):
    s=S(T,[(2.4,.17,.17,.15,.15,.18),(1.9,.17,.17,.16,.16,.18)]);o=[(s.band(hp,2.10,.13,.03,.045),'leath_T')]+G(1,s.put(buckle(.20,.19,hp),.06,2.10,.07))
    for i,(x,c) in enumerate(((.50,'linen'),(.70,'redc'),(-.86,'linen'))):
        o+=G(2+i,s.put([(f"cyl(.085,.44,segs={26 if hp else 10}) | bevel(all,.015,segs=1)",c),(f"cyl(.045,.54,segs={18 if hp else 8}) | bevel(all,.012,segs=1)",'wood'),(f"cyl(.095,.07,segs={26 if hp else 10})",'leather')],s.X(x),2.06,.14,rot=6*(i-1)))
    return o+G(5,s.put(pouch(.32,.30,.17,hp,.5),s.X(-.50),1.96,.08))
@P('cloth_shoes','LeftLeg','feet',dict(ink='#3F4454',jade='#3F6256',tan='#A97C4F'),mirror=True,title='Upturned cloth shoes')
def _(hp):
    s=S(LEG,[(.52,.04,.04,.04,.04),(.30,.045,.045,.045,.045),(.05,.05,.05,.05,.045)]);b=S(LEG,[(.34,.07,.07,.07,.05),(.05,.08,.08,.08,.05)]);o=[(s.body(hp,[.52,.30,.20],z=(.52,.20)),'linen')]+G(1,[(b.body(hp,[.34,.2,.05]),'canvas_T')])+G(2,[(b.ring(hp,.345,.03,.0),'deep_T')])
    return o+sole(hp,h=.12)+toe(hp,'canvas_T',.21,.20)+G(10,[(f"cone(.10,.03,.24,segs={18 if hp else 8}) | rot(38,0,0) | move(.56,-.80,.24)",'deep_T')])
# ---------------- 11 NIGHT INFILTRATOR ----------------
AT('K')
NIT=dict(plum='#5A4460',teal='#2F5A60',rust='#7E4632',moss='#565F42')
@P('night_hood','Head','head',NIT,px=1.05,title='Close-wrapped night hood')
def _(hp):
    def f(q,v,h):
        a=2*np.pi*q;fr=np.clip(np.cos(a),0,1);k=np.sin(np.pi*.5*np.clip(v,.02,1))**.38;r=.70*k+.02*v**3;low=4.02;hi=4.66;zb=low+(hi-low)*smooth(.42,.62,np.cos(a));z=5.27-(5.27-zb)*v**1.9;d=.018*np.sin(v*17+3*np.sin(a+.6))*np.clip(v*2,0,1)*(1 if h else .4);return (r+d)*np.sin(a),-(r+d)*np.cos(a),z
    o=G(0,[(gen(f,hp,190,70,30,9,.04,True),'canvas_T')])
    def m(q,v,h):
        a=(2*q-1)*np.radians(122);r=.69+.035*np.cos(a*.7)+.02*np.sin(v*np.pi)+(.012*np.sin(v*15+2.4*np.abs(a)) if h else 0);return r*np.sin(a),-r*np.cos(a),3.98+(.38+.05*np.cos(a*1.4))*v
    o+=G(1,[(gen(m,hp,130,40,20,5,.04),'deep_T')])
    o+=G(2,[(gen(lambda q,v,h:((.715+.02*np.sin(np.pi*v))*np.sin(2*np.pi*q),-(.715+.02*np.sin(np.pi*v))*np.cos(2*np.pi*q),4.70+.05*np.cos(2*np.pi*q)*-1+.13*(v-.5)),hp,150,10,26,2,.03,True),'deep_T')])
    o+=G(3,[(knot(.10,.78,4.75,.075,hp),'deep_T')])
    for i,(d,L) in enumerate(((.10,.85),(-.06,.62))):o+=G(4+i,[(ribbon(hp,[(.10,.80,4.74),(.12+d,1.02,4.60),(.14+d*2,1.16,4.74-L*.6),(.14+d*2.6,1.24,4.74-L)],(1,0,0),.09,.16,.03,.015,i*2,6),'deep_T')])
    return o
@P('night_wrap','Torso','top',NIT,px=1.1,title='Slant-cut wrap with harness band')
def _(hp):
    s=S(T,CAP(4.05)+[(3.93,.06,.06,.05,.05),(3.3,.08,.08,.05,.05),(2.5,.05,.05,.045,.045),(2.15,.06,.06,.055,.055),(1.72,.13,.13,.12,.12,.18)],fold=TF(1101,18,(.02,.035)),flat=(3,2),cor=2);o=[(s.body(hp,[4.07,3.93,3.65,3.35,3.05,2.75,2.45,2.15,1.95,1.72],t=.05),'canvas_T')]
    o+=G(1,[(s.diag(hp,[(s.X(.42),4.02),(s.X(.10),3.45),(s.X(-.52),2.72),(s.X(-.72),1.76)],s.X(.17),.035,n=(12,90),ln=(2,10),t=.04),'deep_T')])+G(2,[(collar(hp,lambda q:.34*(1-.10*np.abs(q)**4),.625,.05,164,.045,3.88,lnu=18),'deep_T')])
    # closed crossing band: front right shoulder to left waist and round the back
    g=S(T,[(4.05,.11,.11,.10,.10,.16),(3.2,.12,.12,.09,.09,.16),(2.2,.10,.10,.09,.09,.16)],slope=False);zf=lambda t:3.22-.70*np.sin(2*np.pi*(t+.0))
    o+=G(3,[(g.band(hp,zf,.17,.03,.045),'leath_T')])
    for i,t in enumerate((-.075,.0,.075)):o+=G(4+i,g.put([(bx(.13,.08,.24,.025,hp)+" | move(0,-.02,0)",'dleather'),(f"cyl(.03,.10,segs={14 if hp else 7}) | move(0,-.02,.15)",'iron')],t,float(zf(np.array(t))),.07,rot=-35))
    return o
@P('night_shoulder','LeftArm','shoulder',NIT,title='Single draped shoulder guard')
def _(hp):
    s=S(ARM,CAP(4.14,.08)+[(3.99,.12,.12,.14,.06,.26),(3.5,.18,.19,.21,.06,.3),(3.0,.25,.28,.29,.06,.3)],fold=Folds(1111,AP).scatter(9,(3.0,3.7),(55,85),L=(.6,1.1),w=(.07,.1),amp=(.03,.045)),jag=lambda t:-.45*np.clip(np.cos(2*np.pi*(t-.32)),0,1)**2,jp=1.2,rr=.26,flat=(3,2),cor=3)
    p=S(ARM,[(3.95,.145,.145,.17,.05,.28),(3.45,.21,.21,.24,.05,.3)],rr=.26,flat=(2,2),cor=3)
    o=[(s.body(hp,[4.15,3.99,3.8,3.6,3.4,3.2,3.0],t=.055),'canvas_T')]+([(s.band(hp,3.05,.08,.014),'canvas_T')] if hp else [])
    for i,(z1,z0,k) in enumerate(((3.70,3.46,.0),(3.88,3.64,.02))):o+=G(1+i,[(p.body(hp,[z1,z0],arc=(.03,.47),t=.05,off=k,z=(z1,z0)),'leath_T')])
    return o
@P('sleeve_bound','LeftArm','sleeve',NIT,mirror=True,title='Slim bound sleeves')
def _(hp):
    s=S(ARM,CAP(4.05)+[(3.95,.05,.05,.05,.045,.2),(3.4,.08,.08,.08,.05,.2),(3.05,.09,.10,.09,.05,.2),(2.93,.05,.05,.05,.045),(2.16,.045,.045,.045,.045)],fold=AF(1121,12,(3.0,3.7),(.02,.035)),rr=.2,flat=(2,2),cor=3);o=[(s.body(hp,[4.06,3.95,3.6,3.3,3.08,2.93,2.5,2.16]),'canvas_T')]
    g=S(ARM,[(2.92,.05,.05,.05,.05),(2.1,.05,.05,.05,.05)]);o+=G(1,[(g.pan(hp,lambda a,b:(.25+(a-.5)*.34*(1-.25*b),2.20+.62*b),.05,(30,40),(3,3),t=.035),'leath_T')])
    for i,z in enumerate((2.74,2.52,2.30)):o+=G(2+i,[(g.ring(hp,z,.026,.055 if hp else .05),'redc')])
    return o
@P('night_trousers','LeftLeg','legs',NIT,mirror=True,title='Slim trousers with thigh wrap')
def _(hp):
    s=S(LEG,dome(.59,.055,.03)+[(2.0,.075,.075,.07,.03),(1.6,.09,.09,.09,.03),(1.25,.12,.13,.12,.03,.18),(1.02,.09,.09,.09,.04),(.94,.055,.055,.055,.04)],fold=Folds(1131,AP).scatter(12,(1.0,1.7),(45,85),L=(.5,.9),w=(.05,.08),amp=(.02,.035)),flat=(2,2),cor=2)
    return [(s.body(hp,[2.42,2.26,2.0,1.75,1.5,1.25,1.08,.94],t=.045),'canvas_T')]+G(1,[(s.band(hp,1.60,.12,.03,.045),'dleather')])+G(2,s.put(pouch(.26,.30,.12,hp,.5),.25,1.46,.07))
@P('night_tabi','LeftLeg','feet',dict(ink='#3E4353',brown='#5E4636',grey='#6E6B66'),mirror=True,title='Split-toe climbing boots')
def _(hp):
    s=S(LEG,[(1.02,.05,.05,.05,.04),(.98,.075,.075,.075,.05),(.5,.055,.055,.055,.045),(.05,.065,.06,.065,.045)],fold=Folds(1141,AP).scatter(8,(.15,.85),(0,30),amp=(.01,.02),w=(.03,.05)));o=[(s.body(hp,[1.02,.98,.75,.5,.25,.05]),'canvas_T')]+sole(hp,h=.10)+toe(hp,'canvas_T',.18,.24)
    o+=G(1,[(tubep([(.40,-.80,.12),(.40,-.79,.26),(.41,-.70,.38),(.42,-.57,.46)],.03,hp,8,5),'dleather')])
    for i,z in enumerate((.86,.70,.54)):o+=G(2+i,[(s.ring(hp,z,.028,.03),'redc')])
    return o
@P('trail_scarf','Torso','neck',dict(madder='#A04432',mustard='#B98F3C',teal='#3F7A78',cream='#CDBB92'),px=1.0,title='Long trailing scarf')
def _(hp):
    o=cowl_(hp,'canvas_T',.70,.17,.36,3.95,g=0)
    for i,(x,L,sw) in enumerate(((.30,2.05,.55),(.02,1.65,.30))):o+=G(1+i,[(ribbon(hp,[(x,.66,4.10),(x+.05,.95,4.02),(x+.12*sw,1.20,3.55),(x+.22*sw,1.42,3.0),(x+.18*sw,1.72,4.1-L)],(1,0,0),.26,.46,.045,.035,i*3,11,.03),'canvas_T')])
    return o+G(3,[(knot(.17,.80,4.08,.13,hp),'canvas_T')])
@P('tool_sash','Torso','belt',dict(rust='#7E4632',ink='#3E4353',ochre='#A97F35'),title='Knotted sash with tool roll')
def _(hp):
    s=S(T,[(2.46,.08,.08,.07,.07),(2.42,.12,.12,.10,.10),(2.10,.125,.125,.105,.105),(2.06,.08,.08,.07,.07)],fold=Folds(1151,PT).scatter(20,(2.1,2.4),(0,12),L=(.8,1.8),w=(.025,.04),amp=(.012,.022),bend=.08));o=[(s.body(hp,[2.46,2.42,2.26,2.10,2.06],t=.045),'canvas_T')]+bow(hp,(.54,-.72,2.26),.12,'canvas_T',1,loops=False)
    for i,(m,L) in enumerate(((.05,.85),(-.08,.62))):o+=G(2+i,[(ribbon(hp,[(.54+m,-.75,2.22),(.54+m*2,-.82,1.95),(.54+m*2.6,-.84,2.22-L)],(1,0,0),.13,.22,.035,.018,i*2,6),'canvas_T')])
    o+=G(4,[(f"cyl(.15,.86,segs={32 if hp else 12},axis=x) | bevel(all,.03,segs={2 if hp else 1}) | move(0,.80,2.22)",'leather')])
    for i,x in enumerate((-.24,.24)):o+=G(5+i,[(f"torus(.165,.022,segs={32 if hp else 12},rings={8 if hp else 4}) | rot(0,90,0) | scale(2,1,1) | move({x},.80,2.22)",'dleather')])
    return o
