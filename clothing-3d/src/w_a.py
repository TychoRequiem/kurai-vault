"""Wardrobe pieces: Wanderer (atlas A), Swordsman (B), Temple Monk (C).
Layers, studs out from the body: tops .05-.09, belts .10-.17, legwear <=.15 near the hip, coat tails .20-.24, coats .17-.36, cloaks .22-.42."""
from w_kit import *
def lapels(s,hp,z0=2.3,m='deep_T',w=.17,off=.06,low=.55,zc=3.12,top=.40,t=.04,g=1,neck=True,h=.34):
    """crossed collar, left over right, with a real neck band behind the head"""
    o=G(g,[(s.diag(hp,[(s.X(-top),4.02),(s.X(.02),zc)],s.X(w),off-.02,t=t,ln=(2,3)),m)])+G(g+1,[(s.diag(hp,[(s.X(top),4.02),(s.X(0),zc),(s.X(-low),z0)],s.X(w),off+.02,t=t,ln=(2,6)),m)])
    if neck:o+=G(g+2,[(collar(hp,lambda q:(h+.06)*(1-.45*np.abs(q)**3),.615,.05,146,.045,3.90,lnu=16),m)])
    return o
def neck_v(s,hp,w=.36,z0=3.15,m='linen',off=.03,g=4):
    return G(g,[(s.pan(hp,lambda a,b:(s.X((a-.5)*2*w*(.10+.90*b)),z0+(4.03-z0)*b),off,(30,30),(3,3),t=.02,puff=.2),m)])
TF=lambda sd,n=14,amp=(.025,.05),z=(2.35,3.6):Folds(sd,PT).scatter(n,z,(25,75),L=(.5,1.),w=(.05,.09),amp=amp).scatter(8,(3.1,3.85),(15,55),amp=(.02,.035))
AF=lambda sd,n=10,z=(2.6,3.6),amp=(.025,.05):Folds(sd,AP).scatter(n,z,(10,60),L=(.5,1.),w=(.05,.085),amp=amp)
def cloak_f(sd,amp=(.04,.07)):return Folds(sd,PT).scatter(13,(2.2,3.2),(60,88),L=(1.0,1.7),w=(.08,.13),amp=amp,bend=.15).scatter(7,(3.3,3.8),(10,45),L=(.7,1.2),amp=(.025,.045))
def cowl_(hp,m='canvas_T',R=.76,b=.20,h=.52,z=3.92,g=5):
    def cowl(q,v,hh):
        th=2*np.pi*q;f=R+b*np.sin(np.pi*np.minimum(1,v*1.05))**.8+.05*np.sin(th*2+1)*np.sin(np.pi*v);k=(1. if hh else .8)*min(1,h/.5)**1.6;e=np.clip(np.sin(np.pi*v),0,1)
        f=f+k*(.045*np.sin(v*17+2.2*np.sin(th+.6)+th)*e**.5)+(.018*min(1,h/.5)**2*np.sin(v*31+3*np.sin(th*2))*e if hh else 0)
        return f*1.12*np.cos(th),f*np.sin(th)-.03,z+h*v+.07*np.sin(th)+.03*np.sin(th*2)
    return G(g,[(gen(cowl,hp,170,50,22,9,.05,True),m)])
def legtail(hp,sd,zb=.8,arc=(.17,.735),flare=1.,rag=.0,m='canvas_T',dip=.18,t=.055,hem='canvas_T'):
    f=Folds(sd,AP).scatter(8,(.8,1.6),(75,90),L=(1.2,1.8),w=(.07,.11),amp=(.035,.06),bend=.05);k=flare
    s=S(LEG,dome(.735,.20,.03,(.46,.36,.24,.12))+[(2.0,.235,.235,.21,.03,.22),(1.7,.235,.24,.21,.03,.22),(1.4,.24+.02*k,.26+.12*k,.21+.08*k,.03,.26),(zb,.24+.06*k,.26+.26*k,.21+.16*k,.03,.28)],fold=f,jag=(lambda t:-dip*np.cos(2*np.pi*(t-.5))) if not rag else jagf(sd,20,rag,lambda t:-dip*np.cos(2*np.pi*(t-.5))),jp=1.4,rr=.20,flat=(3,2),cor=3,wave=(.05*k,1.6))
    lz=[2.46,2.36,2.24,2.12,2.0,1.75]+list(np.linspace(1.5,zb,5));o=G(0,[(s.body(hp,lz,arc=arc,t=t),m)])
    if hp:o.append((s.band(hp,zb+.045,.09,.014,arc=arc),hem))
    return s,o
def shinwrap(hp,o,z0=.12,z1=.78,m='linen',n=5,x=True,g=1):
    s=S(LEG,[(z1+.06,.055,.055,.055,.04),(z0-.03,.05,.05,.05,.04)]);d=(z1-z0)/n;q=[]
    if hp:
        q.append((s.body(hp,[],off=.0),m));q+=[(s.band(hp,lambda t,i=i:z0+d*(i+.5)+(.035 if i%2 else -.035)*np.sin(2*np.pi*t),d*1.2,.022+.014*(i%2),.03),m) for i in range(n)]
    else:q.append((s.body(hp,[z1,(z0+z1)/2,z0],off=.03,t=.05),m))
    o+=G(g,q)
    if x:
        for ph in(0,.5):o+=G(g+1,[(s.cord(hp,[(ph+k*.125,z0+.05+(z1-z0-.10)*k/8) for k in range(9)],.026,.10,sub=10),'rope')])
def sandal_straps(hp,m,z=.0,g=3,y=-.70,r=.045):
    o=[]
    for q in(1,-1):
        p=A_([(.5,y,.12+z),(.5+q*.12,-.62,.25+z),(.5+q*.40,-.585,.24+z),(.5+q*.57,-.40,.20+z),(.5+q*.60,0,.14+z)]);o+=G(g,[(tubep(PCH(range(5),p)(np.linspace(0,4,30 if hp else 7)),r,hp),m)])
    return o
def bell(hp,sd,zb,fb,o_,drop=.3,m='canvas_T',trim='deep_T',wv=.03,lin=None,z1=4.07):
    """hanging sleeve: rounded shoulder, close upper arm, deep pocket behind the wrist, thick cuff"""
    s=S(ARM,CAP(z1)+[(3.95,.08,.08,.09,.05,.26),(3.6,.10,.11,.12,.05,.24),(3.2,.10+fb[0]*.25,.11+fb[1]*.28,.10+o_*.30,.05,.24),(2.8,.08+fb[0]*.62,.10+fb[1]*.68,.08+o_*.68,.05,.28),(min(zb,2.79),fb[0],fb[1],o_,.05,.30)],fold=AF(sd,9,(2.8,3.6),(.03,.05)).scatter(6,(zb+.1,3.0),(65,88),L=(.7,1.2),w=(.07,.11),amp=(.03,.05)),
      jag=lambda t:-drop*np.clip(-np.cos(2*np.pi*t)+.15,0,1.15)**1.3,jp=1.7,rr=.24,flat=(3,2),cor=3,wave=(wv,3.1))
    lz=[z1,3.95,3.75,3.5,3.25,3.0]+([2.78]+list(np.linspace(2.62,zb,3)) if zb<2.6 else [min(zb,2.79)])
    o=[(s.body(hp,lz,t=.05),m)]
    if trim:o+=G(1,[(s.band(hp,min(zb,2.79)+.055,.15,.022,.05),trim)])
    if lin and hp:o.append((s.band(hp,zb+.10,.24,-.05,.02),lin))
    return s,o
# ---------------- 1 WANDERER ----------------
AT('A')
CLOAK=dict(ash='#6F6A5E',umber='#6A4632',pine='#46574B',ink='#3D4558',bone='#B3A78C')
@P('kasa_wide','Head','head',dict(straw='#C9A868',weathered='#8E8468',rust='#A8693C',dusk='#5E6470'),px=.9,title='Wide straw travel hat')
def _(hp):
    TL=-4;pr=[(.02,5.60),(.22,5.52),(.62,5.28),(1.12,4.98),(1.52,4.80),(1.60,4.735)]
    dd=lambda th,r,h:(.012*np.abs(np.sin(th*24))*smooth(.1,.4,r)+.014*np.sin(r*46)+.018*np.sin(th*3+1)*r+(.02*np.sin(th*7)*smooth(1.2,1.6,r))) if h else .018*np.sin(th*3+1)*r
    o=[(disc(hp,pr,26,.045,dd,tilt=TL,lp=pr),'reed_T')]
    N=91 if hp else 27;rim=[(1.59*np.sin(a),-1.59*np.cos(a),4.742+.028*np.sin(a*3+1)-1.59*np.cos(a)*np.sin(np.radians(TL))) for a in np.linspace(0,2*np.pi,N)];o+=G(1,[(tubep(rim,.045,hp,10,5),'rope')])
    o+=G(2,[(disc(hp,[(.02,5.69),(.15,5.65),(.27,5.54),(.30,5.47)],12,.03,None,tilt=TL),'dleather')])
    for m in(1,-1):
        p=A_([(m*.68,-.06,5.0),(m*.67,-.14,4.55),(m*.56,-.38,4.15),(m*.28,-.60,3.95),(0,-.66,3.90)]);o+=G(3,[(tubep(PCH(range(5),p)(np.linspace(0,4,30 if hp else 8)),.026,hp,8,5),'redc')])
    return o+G(3,[(knot(0,-.68,3.89,.06,hp),'redc')])
@P('wrap_top','Torso','top',dict(clay='#9C5B3C',moss='#6B7250',slate='#566173',sand='#B79F74'),title='Crossed travel jacket')
def _(hp):
    s=S(T,CAP(4.05)+[(3.93,.06,.06,.05,.05),(3.3,.09,.08,.06,.06),(2.55,.06,.06,.05,.05),(2.25,.07,.07,.06,.06),(1.98,.11,.11,.10,.10,.18),(1.74,.17,.17,.14,.14,.20)],fold=TF(201,16),flat=(3,2),wave=(.02,2.1),cor=2)
    o=[(s.body(hp,[4.07,3.93,3.65,3.35,3.0,2.7,2.45,2.2,1.98,1.74],t=.05),'canvas_T')]+neck_v(s,hp)+lapels(s,hp,1.80,low=.62)
    if hp:o.append((s.band(hp,1.785,.07,.014),'canvas_T'))
    return o
@P('drift_cloak','Torso','cloak',CLOAK,px=1.05,title='One-sided travel cloak')
def _(hp):
    hem=lambda t:.45*np.cos(2*np.pi*(t-.75))-.30+.55*np.clip(np.cos(2*np.pi*t)+.25,0,1)    # high in front and on the right hip, low at the back left
    s=S(T,CAP(4.12,.08)+[(3.97,.15,.15,.10,.10,.2),(3.5,.20,.20,.12,.12,.24),(2.8,.27,.29,.20,.20,.28),(2.2,.34,.40,.28,.28,.32)],free=True,fold=cloak_f(211),jag=jagf(3,30,.06,hem),jp=1.0,flat=(4,2),cor=3,rr=.2,wave=(.05,3.3))
    o=[(s.body(hp,[4.14,3.97,3.8,3.6,3.4,3.2,3.0,2.8,2.6,2.4,2.2],t=.06),'canvas_T')]+cowl_(hp)
    if hp:o.append((s.band(hp,2.25,.10,.014),'canvas_T'))
    return o+G(6,s.put([(f"cyl(.14,.05,segs={36 if hp else 14},axis=y) | bevel(all,.018,segs={3 if hp else 1})",'brass')]+([("torus(.09,.02,segs=36,rings=10) | rot(90,0,0) | move(0,-.03,0)",'brass'),("sphere(.045,segs=16,rings=10) | move(0,-.03,0)",'iron')] if hp else []),s.X(-.62),3.60,.06))
@P('drift_cloak_arm','LeftArm','cloak',CLOAK,mirror=True,title='Cloak arm drape')
def _(hp):
    f=Folds(213,AP).scatter(9,(2.4,3.3),(65,88),L=(1.,1.6),w=(.08,.12),amp=(.035,.06),bend=.1);bk=lambda t:-.24*np.cos(2*np.pi*(t-.5))-.1
    s=S(ARM,CAP(4.13,.08)+[(3.99,.13,.13,.13,.06,.26),(3.6,.17,.18,.19,.06,.28),(2.9,.24,.29,.28,.06,.3),(2.35,.32,.41,.38,.06,.32)],fold=f,jag=jagf(5,20,.06,bk),jp=1.2,rr=.26,flat=(3,2),cor=3,wave=(.05,3.4))
    return [(s.body(hp,[4.14,3.99,3.8,3.6,3.35,3.1,2.85,2.6,2.35],t=.06),'canvas_T')]+([(s.band(hp,2.40,.10,.014),'canvas_T')] if hp else [])
@P('drift_cloak_tail','LeftLeg','cloak',CLOAK,mirror=True,title='Cloak leg tails')
def _(hp):return legtail(hp,214,rag=.06)[1]
@P('sleeve_travel','LeftArm','sleeve',dict(clay='#9C5B3C',moss='#6B7250',slate='#566173',sand='#B79F74'),mirror=True,title='Loose travel sleeves')
def _(hp):return bell(hp,221,2.79,(.17,.24),.20,.12)[1]
@P('hand_guard_cloth','LeftArm','hands',dict(ink='#434B5C',clay='#8A4F36',moss='#5E6547',ash='#77726A'),mirror=True,title='Corded cloth hand guards')
def _(hp):
    s=S(ARM,[(2.92,.03,.03,.03,.03),(2.90,.06,.06,.06,.055),(2.5,.045,.045,.045,.045),(2.17,.06,.06,.06,.055),(2.14,.04,.04,.04,.04)],fold=Folds(223,AP).scatter(7,(2.3,2.8),(0,25),amp=(.01,.02),w=(.03,.04)),flat=(2,2),cor=2)
    o=[(s.body(hp,[2.92,2.90,2.5,2.17]),'canvas_T')]+G(1,[(s.pan(hp,lambda a,b:(.25+(a-.5)*.30*(1-.45*(2*b-1)**2),2.10+.44*b),.045,(30,30),(3,3),t=.035),'leath_T')])
    for i,z in enumerate((2.72,2.65,2.58)):o+=G(2+i,[(s.ring(hp,z,.024,.028),'redc')])
    return o+bow(hp,(1.5,-.58,2.65),.06,'redc',6,loops=False)
@P('trousers_gathered','LeftLeg','legs',dict(char='#4F4A46',olive='#5F6146',indigo='#3E4A63',dust='#8D7D62'),mirror=True,title='Gathered travel trousers')
def _(hp):
    f=Folds(231,AP).scatter(11,(1.0,1.6),(55,88),L=(.6,1.1),w=(.06,.1),amp=(.035,.06)).scatter(9,(.80,1.0),(70,90),L=(.3,.5),w=(.04,.06),amp=(.03,.045))
    s=S(LEG,dome(.60,.06,.03)+[(2.0,.09,.09,.09,.03),(1.75,.11,.11,.11,.03,.18),(1.45,.17,.18,.18,.03,.24),(1.1,.23,.24,.24,.04,.28),(.92,.20,.21,.21,.04,.26),(.80,.10,.10,.10,.04,.18),(.76,.06,.06,.06,.04)],fold=f,flat=(3,2),cor=2)
    o=[(s.body(hp,[2.42,2.26,2.0,1.75,1.45,1.2,1.0,.88,.76]),'canvas_T')];shinwrap(hp,o)
    return o+G(4,[(S(LEG,[(1,.06,.06,.06,.05),(.2,.05,.05,.05,.05)]).ring(hp,.80,.045,.055),'rope')])+bow(hp,(.95,-.66,.80),.065,'rope',5,loops=False)
@P('straw_sandals','LeftLeg','feet',dict(straw='#C2A060',grey='#8B8373',dark='#6B5236'),mirror=True,title='Woven straw sandals')
def _(hp):
    o=solep(hp,'straw_T',.10,(.97,.88,.79))+sandal_straps(hp,'straw_T',g=1)
    s=S(LEG,[(.7,.06,.06,.06,.04),(0,.06,.06,.06,.04)]);return o+G(3,[(s.band(hp,lambda t:.19+.07*np.cos(2*np.pi*(t-.5)),.09,.035,.04),'straw_T')])
def solep(hp,m,h=.10,rings=(),g=0,w=.60,d=.72):
    """rounded sandal sole with rope rings"""
    el=lambda n,k=1.:[(.5+k*w*np.sign(np.cos(a))*abs(np.cos(a))**.45,-.09+k*d*np.sign(np.sin(a))*abs(np.sin(a))**.45) for a in np.linspace(0,2*np.pi,n)[:-1]]
    o=[("extrude2d(["+','.join(pt(q) for q in el(61 if hp else 21))+f"],-.01,{h}) | bevel(sharp,.03,segs={3 if hp else 1})",m)]
    if hp:o+=[(tubep([(x,y,h) for x,y in el(81,k)]+[(*el(81,k)[0],h)],.022,hp),m) for k in rings]
    return G(g,o)
def beltring(hp,s,zs,r=.06,off=.05,g=0):
    o=[]
    for i,z in enumerate(zs):o+=G(g+i,[(s.ring(hp,z,r,off),'rope')])
    return o
@P('rope_belt_gourd','Torso','belt',dict(amber='#A8642E',lacquer='#7A2E22',green='#66703F',black='#3E3A36'),title='Rope belt with gourd')
def _(hp):
    s=S(T,[(2.6,.09,.09,.08,.08),(1.9,.10,.10,.09,.09)]);o=beltring(hp,s,(2.33,2.21))
    x,y,z=-.86,-.86,1.98;pr=[(.012,.34),(.055,.33),(.05,.25),(.11,.20),(.135,.12),(.085,.03),(.09,-.01),(.19,-.12),(.215,-.24),(.15,-.37),(.012,-.42)]
    o+=G(2,[(f"({disc(hp,pr,14,.02,nu=60)}) | rot(6,10,0) | move({x},{y},{z})",'lac_T')])+G(3,[(f"cyl(.045,.10,segs={16 if hp else 8}) | rot(6,10,0) | move({x+.06},{y-.03},{z+.36})",'wood')])
    o+=G(4,[(tubep([(x+.06,-.66,2.27),(x+.07,y+.02,2.27),(x+.06,y-.05,2.14),(x+.02,y-.10,2.06),(x-.07,y-.02,2.04),(x,y+.10,2.05),(x+.07,y+.03,2.08)],.022,hp,8,5),'redc')])
    o+=bow(hp,(.35,-.74,2.27),.13,'rope',5,loops=True,w=.075)
    for i,(m,L) in enumerate(((.05,.62),(-.06,.48))):o+=G(8+i,[(tubep(PCH(range(4),A_([(.35+m*.5,-.80,2.24),(.35+m*1.6,-.85,2.05),(.35+m*2.4,-.86,1.95),(.35+m*2.6,-.86,2.2-L)]))(np.linspace(0,3,20 if hp else 5)),.034,hp,10,6),'rope'),(f"cone(.055,.032,.13,segs={14 if hp else 7}) | move({.35+m*2.6},-.86,{2.15-L})",'rope')])
    return o+G(7,s.put(pouch(.34,.34,.18,hp,.5),s.X(-.36),2.08,.13))
@P('w_hair','-','-',{})
def _(hp):
    a=[(0,4.50),(.632,4.50)]+[(.632-.26+.26*np.cos(t),4.88+.26*np.sin(t)) for t in np.linspace(0,np.pi/2,7)];a[-1]=(0,5.14)
    o=[("revolve(["+','.join(pt(p) for p in a)+"],segs=40) | cut(box(1.5,.9,.9,at=(0,-.62,4.50)))",'hair')]
    for i in range(7):t=np.pi*(.02+.96*i/6);c,q=np.cos(t),np.sin(t);o.append((chunk((c*.50,q*.50,4.66),(c*.6,q*.6,-.8),(c*.2,q*.3,-1.3),.5,.24),'hair'))
    for x,L in((-.42,.44),(-.18,.34),(.10,.30),(.40,.46)):o.append((chunk((x,-.42,4.98),(x*.4,-.5,-.3),(x*.3+.08,-.15,-1.5),L,.20),'hair'))
    return o
@P('w_hair2','-','-',{})
def _(hp):
    a=[(0,4.50),(.632,4.50)]+[(.632-.26+.26*np.cos(t),4.88+.26*np.sin(t)) for t in np.linspace(0,np.pi/2,7)];a[-1]=(0,5.14)
    o=[("revolve(["+','.join(pt(p) for p in a)+"],segs=40) | cut(box(1.5,.9,.9,at=(0,-.62,4.50)))",'hair')]
    for i in range(7):t=np.pi*(.02+.96*i/6);c,q=np.cos(t),np.sin(t);o.append((chunk((c*.50,q*.50,4.66),(c*.6,q*.6,-.8),(c*.2,q*.3,-1.3),.5,.24),'hair'))
    return o
# ---------------- 2 SWORDSMAN ----------------
AT('B')
HAO=dict(wine='#6E2E33',teal='#33575C',mustard='#A67B34',charblue='#3F4759')
@P('haori_open','Torso','coat',HAO,px=1.05,title='Open haori jacket')
def _(hp):
    g=S(T,CAP(4.03)+[(3.9,.05,.05,.04,.04),(2.0,.05,.05,.04,.04)],fold=TF(300,8,(.012,.022)));o=G(1,[(g.pan(hp,lambda a,b:(g.X((a-.5)*1.24),2.02+2.03*b),0,(60,90),(4,7),t=.03,puff=0),'stripe_T')])
    o+=[(e,'linen',q) for e,_m,q in lapels(g,hp,2.05,low=.5,zc=3.0,top=.36,g=2,off=.045,h=.33)]
    s=S(T,CAP(4.11,.08)+[(3.95,.12,.16,.08,.08),(3.4,.17,.19,.11,.11,.2),(2.9,.20,.21,.14,.14,.22),(2.45,.23,.24,.18,.18,.24),(2.1,.27,.29,.22,.22,.26),(1.72,.33,.37,.28,.28,.28)],rr=.2,fold=TF(301,14,(.03,.05)),flat=(4,2),cor=3,wave=(.035,2.5))
    a=(s.X(.47),1-s.X(.47));o.append((s.body(hp,[4.13,3.95,3.75,3.5,3.25,3.0,2.75,2.5,2.25,2.0,1.72],arc=a,t=.06),'canvas_T'))
    for i,m in enumerate((1,-1)):o+=G(6+i,[(s.diag(hp,[(m*s.X(.42)+(m<0),4.05),(m*s.X(.47)+(m<0),3.2),(m*s.X(.50)+(m<0),1.70)],s.X(.20),.035,n=(12,90),ln=(2,9),t=.055),'deep_T')])
    o+=G(8,[(collar(hp,lambda q:.44*(1-.45*np.abs(q)**3),.715,.05,142,.055,3.94,lnu=18),'deep_T')])
    for m in(1,-1):o+=G(9,[(tubep(PCH(range(4),A_([(m*.46,-.79,3.02),(m*.32,-.86,2.93),(m*.15,-.88,2.88),(0,-.88,2.87)]))(np.linspace(0,3,20 if hp else 5)),.028,hp,10,6),'redc'),(f"sphere(.05,segs={16 if hp else 7},rings={10 if hp else 5}) | move({m*.46},-.79,3.02)",'redc')])
    o+=bow(hp,(0,-.88,2.87),.085,'redc',10)
    for i,m in enumerate((1,-1)):o+=G(12+i,[(tubep([(m*.02,-.93,2.82),(m*.06,-.955,2.68),(m*.07,-.96,2.52)],.022,hp,8,5),'redc'),(f"cone(.05,.028,.15,segs={14 if hp else 7}) | move({m*.07},-.96,2.45)",'redc')])
    if hp:o.append((s.band(hp,1.765,.08,.014,arc=a),'canvas_T'))
    return o
@P('haori_tail','LeftLeg','coat',HAO,mirror=True,title='Haori coat tails')
def _(hp):return legtail(hp,303,.95,(.06,.735),.7,dip=.05)[1]
@P('sleeve_haori','LeftArm','sleeve',HAO,mirror=True,px=1.05,title='Deep haori sleeves')
def _(hp):return bell(hp,305,2.38,(.24,.44),.34,.50)[1]
@P('hakama_wide','LeftLeg','legs',dict(indigo='#46536F',ash='#7A746A',plum='#5A4152',black='#45423F'),mirror=True,px=1.05,title='Wide pleated hakama')
def _(hp):
    s=S(LEG,dome(.61,.06,.03,(.42,.3,.16))+[(2.0,.10,.10,.09,.03),(1.7,.12,.12,.11,.03),(1.35,.18,.21,.19,.03,.2),(.9,.26,.32,.29,.03,.24),(.36,.35,.45,.41,.03,.26)],fold=Folds(311,AP).scatter(6,(.6,1.5),(78,90),L=(1.2,1.7),w=(.05,.08),amp=(.015,.03),bend=.02),jag=lambda t:-.05*np.cos(2*np.pi*(t-.5)),rr=.18,flat=(4,2),cor=3,wave=(.05,1.75,3))
    o=[(s.body(hp,[2.42,2.3,2.16,2.0,1.7,1.45,1.2,.9,.62,.36],t=.05),'stripe_T')]
    if hp:o.append((s.band(hp,.40,.08,.014),'stripe_T'))
    return o
@P('geta_tall','LeftLeg','feet',dict(cedar='#A9764A',black='#3E3632',red='#7E3428'),mirror=True,title='High wooden sandals')
def _(hp):
    sg=3 if hp else 1;o=[(f"box(1.16,1.46,.11,at=(.5,-.12,.235)) | bevel(all,.035,segs={sg})",'wood_T')]
    for i,y in enumerate((-.44,.26)):o+=G(1+i,[(f"box(1.10,.17,.22,at=(.5,{y},.09)) | bevel(all,.025,segs={sg})",'wood_T')])
    s=S(LEG,[(.75,.045,.045,.045,.035),(.70,.05,.05,.05,.04),(.28,.045,.045,.045,.04)],fold=Folds(313,AP).scatter(6,(.3,.7),(0,25),amp=(.01,.02),w=(.03,.04)))
    return o+G(3,[(s.body(hp,[.75,.70,.28],t=.035),'linen')])+G(4,[('box(1.02,1.02,.20,at=(.5,0,.095))','dleather')])+[(e,m,g+3) for e,m,g in sandal_straps(hp,'redc',z=.17,g=2,y=-.74)]
def longsword(hp,L=2.05,H=.86):
    """own plain sword along +y, guard at 0; curve bends up at both ends"""
    zc=lambda y:.055*(y-.4)**2-.009;P_=lambda a,b,n:[(0,y,zc(y)) for y in np.linspace(a,b,n)]
    o=G(0,[(oval(hp,P_(.05,L,8),.062,.105),'lac_T')])
    o+=G(1,[(oval(hp,P_(L-.12,L+.03,3),.075,.12),'brass'),(oval(hp,P_(.03,.13,3),.074,.118),'brass')])
    for y in(.42,.98):o+=G(2,[(oval(hp,P_(y-.035,y+.035,3),.078,.122),'dleather')])
    o+=G(3,[(f"cyl(.20,.035,segs={48 if hp else 16},axis=y) | scale(.9,1,1.1) | move(0,0,{zc(0):.4f})",'iron')])
    if hp:o+=G(3,[(f"torus(.19,.018,segs=48,rings=10) | rot(90,0,0) | scale(.9,1,1.1) | move(0,0,{zc(0):.4f})",'iron')])
    o+=G(4,[(oval(hp,P_(-.03,-H,6),.055,.085),'linen')])
    if hp:
        for k in range(9):
            y=-.10-.082*k;o+=G(4,[(f"box(.128,.040,.20) | bevel(all,.014,segs=2) | rot({a},0,0) | move(0,{y:.4f},{zc(y):.4f})",'indigo') for a in(32,-32)])
    return o+G(5,[(oval(hp,P_(-H+.05,-H-.05,3),.068,.10),'brass'),(oval(hp,P_(-.02,-.10,3),.066,.098),'brass')])
@P('obi_sword','Torso','belt',dict(cream='#C6B48E',wine='#6E2E33',teal='#33575C',grey='#6E6E6C'),px=1.05,title='Wide obi with slung sword')
def _(hp):
    f=Folds(321,PT).scatter(20,(2.12,2.5),(0,8),L=(.8,1.8),w=(.025,.04),amp=(.010,.02),bend=.05);s=S(T,[(2.58,.08,.08,.07,.07),(2.54,.115,.115,.10,.10),(2.10,.12,.12,.105,.105),(2.06,.08,.08,.07,.07)],fold=f)
    o=[(s.body(hp,[2.58,2.54,2.32,2.10,2.06]),'loz_T')]+G(1,[(s.ring(hp,2.32,.028,.03),'redc')])+bow(hp,(-.30,-.72,2.33),.15,'loz_T',2,w=.15)
    for i,(m,L) in enumerate(((.06,.78),(-.08,.60))):o+=G(3+i,[(ribbon(hp,[(-.30+m,-.74,2.30),(-.30+m*1.8,-.80,2.0),(-.30+m*2,-.82,2.3-L)],(1,0,0),.13,.19,.03,.015,ln=5),'loz_T')])
    M=lambda e:f"({e}) | rot(-7,0,-1) | move(1.43,-.62,1.76)"
    o+=[(M(e),'dleather' if m=='lac_T' else m,g+6) for e,m,g in longsword(hp)]
    for i,(y,z) in enumerate(((-.20,1.72),(.34,1.65))):o+=G(13+i,[(tubep(PCH(range(5),A_([(1.09,y*.9,2.26),(1.22,y*.95,2.08),(1.36,y,z+.15),(1.52,y,z),(1.43,y,z-.13)]))(np.linspace(0,4,24 if hp else 7)),.026,hp,8,5),'redc'),(tubep([(1.43,y,z-.13),(1.34,y,z-.02),(1.36,y,z+.15)],.026,hp,8,5),'redc'),(knot(1.25,y*.95,2.05,.055,hp),'redc')])
    return o
@P('jaw_guard','Head','mask',dict(black='#4A4542',red='#8A2F24',iron='#777A80',bone='#C9BC9C'),title='Plain lacquered jaw guard')
def _(hp):
    top=lambda q:4.30+.09*np.abs(q)**2;bot=lambda q:3.96+.20*np.abs(q)**1.5
    def f(q,v,h):
        q=2*q-1;th=-np.pi/2+q*np.radians(96);r=.665+.085*np.cos(q*np.pi*.5)**2*np.sin(np.pi*np.clip(v*.8+.15,0,1))
        r=r+.022*np.exp(-((v-.92)/.07)**2)-(.018*np.exp(-((v-.60+.30*np.abs(q))/.045)**2) if h else 0);r=r-.14*(1-v)**2.2;return r*np.cos(th),r*np.sin(th),bot(q)+(top(q)-bot(q))*v
    o=G(0,[(gen(f,hp,140,50,18,6,.045),'lac_T')])
    o+=G(1,[(gen(lambda q,v,h:(.655*np.sin(np.radians(84)+q*np.radians(192)),-.655*np.cos(np.radians(84)+q*np.radians(192)),4.33+.075*v),hp,80,6,14,1,.03),'redc')])
    for m in(1,-1):o+=G(2,[(f"cyl(.05,.035,segs={20 if hp else 10},axis=x) | bevel(all,.012,segs={2 if hp else 1}) | move({m*.70},-.03,4.36)",'brass')])
    return o
# ---------------- 3 TEMPLE MONK ----------------
AT('C')
ROBE=dict(saffron='#B9782E',madder='#8C3D2C',ash='#8D877A',indigo='#465066')
MLIN=dict(linen='#D6C9AC',saffron='#B9782E',ash='#8D877A',indigo='#465066')
@P('basket_hood','Head','head',dict(straw='#C2A468',smoke='#6B6052',red='#8F4A34'),px=.95,title='Woven basket hood')
def _(hp):
    p=A_([(.02,5.44),(.35,5.42),(.62,5.32),(.77,5.12),(.80,4.70),(.84,4.35),(.88,4.14)]);c=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]);R=lambda z:np.interp(z,p[::-1,1],p[::-1,0])
    def f(q,v,h):
        th=2*np.pi*q;r=PCH(c,p[:,0])(v*c[-1]);z=PCH(c,p[:,1])(v*c[-1])
        if h:r=r+np.where(r>.3,.016*np.sign(np.sin(th*22))*np.sin(z*62)+.010*np.abs(np.sin(th*22)),0)
        return r*np.sin(th),-r*np.cos(th),z
    o=[(gen(f,hp,264,90,24,9,.045,True),'reed_T')]
    for i,z in enumerate((4.17,5.14)):o+=G(1+i,[(tubep([(R(z)*1.02*np.sin(a),-R(z)*1.02*np.cos(a),z) for a in np.linspace(0,2*np.pi,91 if hp else 25)],.045,hp,10,6),'rope')])
    o+=G(3,[(gen(lambda q,v,h:(.835*np.sin((q-.5)*1.25),-.835*np.cos((q-.5)*1.25),4.40+.32*v),hp,40,10,8,1,.03),'dleather')]+([(f"box(.05,.05,.36) | bevel(all,.015,segs=1) | rot(0,0,{np.degrees(a):.1f}) | move({.855*np.sin(a):.4f},{-.855*np.cos(a):.4f},4.56)",'rope') for a in np.radians(np.linspace(-33,33,9))] if hp else []))
    for i,z in enumerate((4.38,4.74)):o+=G(4+i,[(tubep([(.865*np.sin(a),-.865*np.cos(a),z) for a in np.linspace(-.68,.68,40 if hp else 9)],.035,hp,10,5),'rope')])
    return o
@P('robe_kesa','Torso','top',ROBE,px=1.1,title='Monk robe with patched mantle')
def _(hp):
    s=S(T,CAP(4.05)+[(3.93,.05,.05,.05,.05),(3.2,.06,.06,.05,.05),(2.4,.045,.045,.045,.045),(2.05,.05,.05,.05,.05)],fold=TF(331,8,(.01,.015)));o=[(s.body(hp,[4.07,3.93,3.5,3.0,2.5,2.05]),'linen')]
    o+=[(e,'linen',g) for e,_m,g in lapels(s,hp,2.9,zc=3.4,low=.3,off=.035,g=6,h=.30)]
    TP=A_([(0,3.70),(.077,4.03),(.12,4.06),(.38,4.06),(.423,4.03),(.5,3.70),(.672,3.08),(.75,2.98),(.828,3.08),(1,3.70)]);top=lambda t:np.interp(np.asarray(t)%1,TP[:,0],TP[:,1])
    k=S(T,[(4.07,.08,.08,.08,.08),(3.93,.13,.13,.11,.11,.16),(3.2,.17,.17,.12,.12,.2),(2.5,.12,.12,.10,.10,.18),(2.12,.12,.12,.10,.10,.18),(1.76,.20,.22,.18,.18,.24)],fold=TF(333,12,(.02,.04)),flat=(4,2),cor=3,rr=.18,wave=(.02,2.1),jag=lambda t:-.10*np.cos(2*np.pi*(t-.30)),jp=1.5)
    tt=k._t(hp,None);V=np.linspace(0,1,81 if hp else 9);zt=lambda v:1.76+(top(tt)-1.76)*v
    q=[(sheet([k.at(tt,zt(v),0.,hp) for v in V],.055,True),'canvas_T')]
    if hp:
        for x in(.085,.21,.335,.46,.585,.71,.835,.96):q.append((k.pan(hp,lambda a,b,x=x:(x+(a-.5)*.012,1.80+(top(x+(a-.5)*.012)-1.86)*b),.022,(5,70),t=.03),'deep_T'))
        for v in(.30,.62):q.append((sheet([k.at(tt,zt(v)+w,.022,hp) for w in(-.034,0,.034)],.03,True),'deep_T'))
        q.append((sheet([k.at(tt,1.80+w,.016,hp) for w in(-.045,0,.045)],.03,True),'canvas_T'))
    o+=q
    o+=G(1,[(sheet([k.at(tt,top(tt)-.10*(1-w),.03+.012*np.sin(np.pi*w),hp) for w in(np.linspace(0,1,7) if hp else (0,1))],.05,True),'deep_T')])   # rolled border
    def sh(a,v,h):
        y=-.675+1.35*v;x=.38+.65*a;return x,y,4.03+(.13+rise(x))*(1-np.abs(y/.665)**5)**.5+(.012*np.sin(a*22+np.sin(v*5)) if h else 0)
    def ed(a,v,h):x,y,z=sh(a*.17-.02,v,False);return x,y,z+.02
    o+=G(2,[(gen(sh,hp,40,60,3,8,.055),'canvas_T')])+G(3,[(gen(ed,hp,8,60,1,8,.05),'deep_T')])
    return o+G(4,k.put([(f"torus(.13,.034,segs={40 if hp else 14},rings={12 if hp else 5}) | rot(90,0,0)",'brass')],k.X(.52),3.45,.055))+G(5,k.put([(bx(.13,.05,.34,.02,hp),'deep_T')],k.X(.52),3.62,.05))
@P('sleeve_monk','LeftArm','sleeve',MLIN,mirror=True,title='Hanging monk sleeves')
def _(hp):return bell(hp,335,2.50,(.20,.42),.30,.62,'lin_T',trim='lin_T')[1]
@P('robe_skirt','LeftLeg','legs',MLIN,mirror=True,title='Layered robe skirt')
def _(hp):
    a=S(LEG,[(1.30,.06,.06,.06,.03),(.9,.10,.11,.10,.03,.18),(.28,.17,.21,.21,.03,.22)],fold=Folds(341,AP).scatter(6,(.3,.8),(78,90),L=(.7,1.),w=(.06,.09),amp=(.012,.02),bend=.03),rr=.18,flat=(3,2),cor=3,wave=(.025,.9))
    b=S(LEG,dome(.61,.06,.03,(.42,.3,.16))+[(2.0,.09,.09,.09,.03),(1.70,.11,.12,.11,.03,.18),(1.4,.17,.20,.18,.03,.22),(.80,.27,.34,.33,.03,.26)],fold=Folds(343,AP).scatter(8,(.9,1.5),(78,90),L=(1.2,1.6),w=(.07,.1),amp=(.03,.045),bend=.03),rr=.18,flat=(3,2),cor=3,wave=(.04,1.5),jag=lambda t:.10*np.cos(2*np.pi*(t-.02)))
    o=G(0,[(b.body(hp,[2.42,2.3,2.16,2.0,1.7,1.45,1.2,1.0,.80],t=.05),'lin_T')]+([(b.band(hp,.845,.09,.014),'lin_T')] if hp else []))
    return o+G(1,[(a.body(hp,[1.30,.9,.6,.28],t=.05),'deep_T')]+([(a.band(hp,.32,.08,.014),'deep_T')] if hp else []))
@P('prayer_beads','Torso','neck',dict(wood='#7A4A2C',black='#403A38',jade='#5F7C66',bone='#CFC3A4'),title='Great prayer beads')
def _(hp):
    h=[(0,.72,4.30),(.46,.56,4.32),(.72,.12,4.36),(.66,-.32,4.34),(.56,-.62,4.14),(.49,-.80,3.84),(.37,-.82,3.48),(.2,-.83,3.18),(0,-.84,3.04)];p=A_(h[::-1]+[(-x,y,z) for x,y,z in h[1:]]);p=PCH(np.arange(len(p)),p)(np.linspace(0,len(p)-1,400));c=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]);n=26;o=[]
    for i in range(n):
        q=[np.interp(c[-1]*i/n,c,p[:,k]) for k in range(3)];o+=G(1+i%2,[(f"sphere({.15 if i==0 else .112},segs={22 if hp else 7},rings={14 if hp else 5}) | move{pt(q)}",'brass' if i==0 else 'wood_T')])
    o+=G(3,[(tubep(p[::3] if hp else p[::16],.022,hp,8,4),'redc')])
    return o+G(4,[(f"cyl(.05,.07,segs={18 if hp else 8}) | move(0,-.87,2.83)",'brass'),(f"cone(.085,.045,.34,segs={22 if hp else 9}) | move(0,-.87,2.62)",'redc')])
@P('cord_sash_panel','Torso','belt',dict(madder='#8C3D2C',ink='#3E4353',saffron='#B9782E',moss='#626A48'),title='Sash with hanging front panel')
def _(hp):
    s=S(T,[(2.52,.11,.11,.10,.10),(2.48,.165,.165,.15,.15),(2.16,.17,.17,.155,.155),(2.12,.12,.12,.11,.11)],fold=Folds(351,PT).scatter(18,(2.15,2.45),(0,8),L=(.8,1.8),w=(.025,.04),amp=(.012,.022),bend=.05))
    o=[(s.body(hp,[2.52,2.48,2.32,2.16,2.12],t=.05),'canvas_T')]+G(1,[(s.ring(hp,2.32,.04,.035),'rope')])
    pp=[(0,-.735,2.18),(0,-.80,1.95),(0,-.90,1.45),(0,-.94,.98)];o+=G(2,[(ribbon(hp,pp,(1,0,0),.50,.60,.05,.025,3,8),'canvas_T')])
    for x in((-.225,.225) if hp else ()):o+=G(2,[(ribbon(hp,[(x+(x*.2)*k,y-.012,z) for k,(_a,y,z) in zip((0,.25,.7,1),pp)],(1,0,0),.055,.055,.055,0,3,8),'deep_T')])
    o+=bow(hp,(.40,-.78,2.32),.10,'rope',6,w=.06)
    for i,m in enumerate((1,-1)):o+=G(9+i,[(tubep(PCH(range(3),A_([(.40+m*.02,-.82,2.26),(.42+m*.06,-.87,2.0),(.42+m*.08,-.88,1.62-m*.08)]))(np.linspace(0,2,20 if hp else 5)),.028,hp,10,5),'rope'),(f"cone(.05,.026,.13,segs={14 if hp else 7}) | move({.42+m*.08},-.88,{1.57-m*.08})",'rope')])
    return o
@P('split_sock_sandals','LeftLeg','feet',dict(straw='#C2A060',dark='#5A4636',ash='#8B8373'),mirror=True,title='Split-toe socks and sandals')
def _(hp):
    s=S(LEG,[(.62,.04,.04,.04,.035),(.58,.055,.055,.055,.04),(.3,.045,.045,.045,.04),(.10,.06,.05,.055,.04)],fold=Folds(361,AP).scatter(7,(.2,.55),(0,25),amp=(.012,.02),w=(.03,.04)));q=[(s.body(hp,[.62,.58,.35,.10]),'linen')]
    if hp:q.append((s.cord(hp,[(0,.10),(0,.34)],.018,.0),'dleather'))
    return G(1,q)+solep(hp,'straw_T',.115,(.97,.88))+sandal_straps(hp,'dleather',g=2,y=-.72)
