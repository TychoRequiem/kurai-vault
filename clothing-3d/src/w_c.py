"""Wardrobe pieces: Harbour Smuggler (atlas G), Mountain Guard (H), Battlefield Medic (I)."""
from w_b import *
def lamx(P_,w=.20,h=.26,a=.05,round_=.35):
    """rows of overlapping laced plates, upper row over lower"""
    n=max(4,round(P_/w))
    def e(t,z,hp):
        if not hp:return a*.75+0*t
        fz=(z/h)%1;fx=np.abs((t*n)%1-.5)*2;edge=np.clip((1-fx)/.16,0,1)**.5;lip=np.clip((fz-round_*.5*np.maximum(0,fx-.55)**2)/.07,0,1)**.5
        d=a*(.35+.65*(1-fz))*np.minimum(edge,1)*np.clip(lip,.15,1);k=np.exp(-((fx-.34)/.12)**2)*np.exp(-((fz-.66)/.10)**2);return d+a*.45*k
    return e
def ringpath(c,rx,rz,n,tw=0,yb=0):
    a=np.linspace(0,2*np.pi,n);return A_([(c[0]+rx*np.cos(q),c[1]+yb*np.cos(q*2),c[2]+rz*np.sin(q)) for q in a])
# ---------------- 7 HARBOUR SMUGGLER ----------------
AT('G')
OIL=dict(kelp='#5B6A58',ochre='#A97F35',navy='#3F506B',oxblood='#743A33')
@P('tied_headscarf','Head','head',dict(madder='#A04432',teal='#2F6463',cream='#CDBB92',plum='#5D4458'),title='Sailor headscarf with loose ends')
def _(hp):
    def f(q,v,h):
        a=2*np.pi*q;k=np.sin(np.pi*.5*np.clip(v,.02,1))**.62;r=.675*k;z=5.24-(.52-.10*np.cos(a))*v**2.1+.02*np.sin(a*3);d=.016*np.sin(v*20+2.6*np.sin(a+.4))*np.clip(v*2,0,1)*(1 if h else .4);return (r+d)*np.sin(a),-(r+d)*np.cos(a)+.01,z
    o=G(0,[(gen(f,hp,170,60,22,8,.04,True),'canvas_T')])
    bnd=lambda q,v,h:((.70+.022*np.sin(np.pi*v))*np.sin(2*np.pi*q),-(.70+.022*np.sin(np.pi*v))*np.cos(2*np.pi*q),4.66+.10*np.cos(2*np.pi*q)+.16*(v-.5)+(.006*np.sin(v*22+3*np.sin(2*np.pi*q*2)) if h else 0));o+=G(1,[(gen(bnd,hp,150,14,22,2,.035,True),'canvas_T')])
    o+=G(2,[(knot(-.52,.56,4.60,.10,hp),'canvas_T')])
    for i,(dx,L) in enumerate(((-.06,.62),(-.20,.46))):o+=G(3+i,[(ribbon(hp,[(-.53,.60,4.60),(-.56+dx,.76,4.42),(-.58+dx*1.8,.82,4.58-L)],(.9,.3,0),.12,.22,.035,.018,i*3,6),'canvas_T')])
    return o
@P('storm_coat','Torso','coat',OIL,px=1.1,title='Oilskin storm coat')
def _(hp):
    g=S(T,CAP(4.03)+[(3.9,.05,.05,.04,.04),(2.0,.05,.05,.04,.04)],fold=TF(700,8,(.012,.022)));o=G(1,[(g.pan(hp,lambda a,b:(g.X((a-.5)*1.36),1.98+2.02*b),0,(60,90),(5,7),t=.03,puff=0),'linen')])
    if hp:
        for z in np.arange(2.08,3.95,.19):o+=G(1,[(g.pan(hp,lambda a,b,z=z:(g.X((a-.5)*1.34),z+.075*b),.014,(60,4),t=.02,puff=0),'indigo')])
    s=S(T,CAP(4.10,.07)+[(3.95,.12,.14,.08,.08),(3.3,.17,.17,.11,.11,.2),(2.6,.20,.20,.15,.15,.22),(2.2,.26,.27,.21,.21,.24),(1.72,.34,.38,.29,.29,.28)],rr=.2,fold=TF(701,12,(.03,.05)),flat=(4,2),cor=3,wave=(.035,2.4));a=(s.X(.40),1-s.X(.50))
    o.append((s.body(hp,[4.12,3.95,3.7,3.4,3.1,2.8,2.5,2.2,1.95,1.72],arc=a,t=.06),'oil_T'))
    # shoulder cape layer
    c=S(T,CAP(4.15,.10)+[(3.99,.17,.19,.11,.11,.2),(3.6,.23,.25,.14,.14,.24),(3.22,.28,.32,.17,.17,.28)],rr=.2,fold=TF(703,10,(.02,.04),(3.2,3.7)),flat=(4,2),cor=3,free=True);ca=(c.X(.44),1-c.X(.54));o+=G(2,[(c.body(hp,[4.17,3.99,3.8,3.6,3.4,3.22],arc=ca,t=.055),'oil_T')]+([(c.band(hp,3.265,.08,.014,arc=ca),'oil_T')] if hp else []))
    # broad turned lapels + tall wing collar
    for i,(m,x) in enumerate(((1,.40),(-1,.50))):o+=G(3+i,[(s.diag(hp,[(m*s.X(x-.05)+(m<0),4.02),(m*s.X(x+.10)+(m<0),3.35),(m*s.X(x+.02)+(m<0),2.75),(m*s.X(x)+(m<0),1.70)],s.X(.17),.045 if m>0 else .05,n=(12,90),ln=(2,9),t=.05),'leath_T')])
    o+=G(5,[(collar(hp,lambda q:.54*(1-.18*np.abs(q)**3),.745,.12,138,.06,3.94,wing=.10,lnu=18),'oil_T')])
    for k,z in enumerate((2.98,2.62,2.26)):o+=G(6+k,s.put([(f"cyl(.055,.035,segs={20 if hp else 9},axis=y) | bevel(all,.012,segs=1)",'brass')],s.X(.58)+.0,z,.03))
    return o+([(s.band(hp,1.765,.08,.014,arc=a),'oil_T')] if hp else [])
@P('storm_coat_skirt','LeftLeg','coat',OIL,mirror=True,title='Storm coat skirts')
def _(hp):return legtail(hp,705,.55,(.10,.735),1.0,dip=.06,m='oil_T',hem='oil_T')[1]
@P('sleeve_storm','LeftArm','sleeve',OIL,mirror=True,title='Caped sleeves with turned cuffs')
def _(hp):
    s=S(ARM,CAP(4.07)+[(3.95,.07,.07,.08,.05,.24),(3.4,.09,.09,.10,.05,.22),(2.7,.08,.08,.08,.05,.2),(2.46,.07,.07,.07,.05)],fold=AF(711,10,(2.6,3.4),(.03,.045)),rr=.22,flat=(2,2),cor=3);c=S(ARM,[(2.86,.10,.10,.10,.05,.2),(2.82,.15,.15,.15,.06,.22),(2.42,.12,.12,.12,.06,.22)],rr=.2,flat=(2,2),cor=3,fold=Folds(713,AP).scatter(5,(2.5,2.8),(0,25),amp=(.01,.018)))
    k=S(ARM,CAP(4.14,.08)+[(3.99,.13,.13,.14,.06,.26),(3.6,.19,.20,.21,.06,.3),(3.22,.25,.27,.28,.06,.32)],fold=Folds(715,AP).scatter(8,(3.2,3.7),(55,85),L=(.6,1.),w=(.07,.1),amp=(.025,.04)),rr=.26,flat=(3,2),cor=3)
    return [(s.body(hp,[4.09,3.95,3.6,3.3,3.0,2.7,2.46]),'oil_T')]+G(1,[(c.body(hp,[2.86,2.82,2.62,2.42],t=.05),'leath_T')])+G(2,[(k.body(hp,[4.15,3.99,3.8,3.6,3.4,3.22],t=.055),'oil_T')]+([(k.band(hp,3.265,.08,.014),'oil_T')] if hp else []))+G(3,c.put([(f"cyl(.05,.035,segs={20 if hp else 9},axis=y) | bevel(all,.012,segs=1)",'brass')],.25,2.70,.02))
@P('sailor_breeches','LeftLeg','legs',dict(ticking='#A79C82',rust='#8C5238',slate='#525C66',olive='#666846'),mirror=True,title='Rolled striped breeches')
def _(hp):
    s=S(LEG,dome(.60,.06,.03)+[(2.0,.08,.08,.08,.03),(1.6,.11,.11,.11,.03,.18),(1.1,.15,.16,.15,.03,.2),(.86,.15,.16,.15,.04,.2)],fold=Folds(721,AP).scatter(11,(.9,1.6),(50,85),L=(.5,1.),w=(.06,.09),amp=(.025,.045)),flat=(3,2),cor=2);c=S(LEG,[(1.00,.16,.16,.16,.04,.2),(.96,.20,.20,.20,.05,.22),(.78,.19,.19,.19,.05,.22),(.74,.13,.13,.13,.04,.2)],fold=Folds(723,AP).scatter(8,(.8,.95),(0,20),amp=(.012,.02),w=(.03,.04)),flat=(3,2),cor=2)
    return [(s.body(hp,[2.42,2.26,2.0,1.7,1.4,1.1,.86],t=.045),'stripe_T')]+G(1,[(c.body(hp,[1.0,.96,.78,.74],t=.05),'linen')])
@P('deck_boots','LeftLeg','feet',dict(black='#4C4F52',tan='#94683F',oxblood='#6E3A32'),mirror=True,title='Buckled deck boots')
def _(hp):
    s=S(LEG,[(.84,.08,.08,.08,.05,.16),(.80,.11,.11,.11,.05,.18),(.74,.08,.08,.08,.05),(.45,.065,.065,.065,.05),(.05,.09,.08,.08,.05)],fold=Folds(731,AP).scatter(8,(.15,.7),(0,25),L=(.4,.8),amp=(.014,.026),w=(.035,.05)),flat=(2,2),cor=2)
    o=[(s.body(hp,[.84,.80,.74,.5,.25,.05]),'leath_T')]+sole(hp,h=.15)+toe(hp,'leath_T',.22,.28)
    for i,z in enumerate((.60,.40)):o+=G(1+i,[(s.band(hp,z,.085,.03,.04),'dleather')])+G(3+i,s.put(buckle(.15,.14,hp),.13,z,.07))
    return o
@P('rope_coil','Torso','back',dict(hemp='#B79B68',tarred='#5B4A38',red='#8C3D2C'),px=.95,title='Rope coil worn across the body')
def _(hp):
    # three closed loops over the left shoulder and under the right arm
    o=[];b=A_([(.62,.0,4.36),(.58,-.40,4.28),(.42,-.80,3.86),(.02,-.90,3.24),(-.46,-.90,2.72),(-.88,-.84,2.36),(-1.14,-.45,2.18),(-1.17,.0,2.12),(-1.12,.42,2.18),(-.88,.80,2.36),(-.46,.86,2.72),(.02,.87,3.24),(.42,.76,3.86),(.58,.38,4.28)])
    for i in range(3):
        d=(i-1)*.125;q=b.copy();q[:,0]+=d*.72;q[:,2]+=d*.70*np.where(np.abs(b[:,1])>.5,1,.35);q[:,1]*=1+.035*(i==1);p=np.vstack([q,q[:1]]);x=np.arange(len(p));n=140 if hp else 29;P2=PCH(x,p)(np.linspace(0,len(p)-1,n));P2[-1]=P2[0]
        if hp:P2[1:-1]+=.010*np.sin(np.arange(1,n-1)[:,None]*1.9)
        o+=G(i,[(tubep(P2,.068,hp,10,5),'reed_T')])
    c=A_([.02,-.93,3.24]);dr=A_([.70,0,.71])
    for k in range(4):   # whipping that holds the coil together
        e=c+A_([-.045+.03*k,0,.03-.03*k]);o+=G(4,[(tubep([e+dr*.26*np.cos(a)+A_([0,-.105*np.sin(a)-.0,0]) for a in np.linspace(0,2*np.pi,25 if hp else 9)],.020,hp,8,4),'dleather')])
    return o
@P('cargo_belt','Torso','belt',dict(tan='#94683F',black='#4A4542',green='#5E6547'),title='Broad belt with hook and tin box')
def _(hp):
    s=S(T,[(2.50,.09,.09,.08,.08),(2.10,.09,.09,.08,.08)]);o=[(s.band(hp,2.30,.24,.03,.05),'leath_T')]+G(1,s.put(buckle(.34,.32,hp,.05,.045),0,2.30,.075))
    o+=G(2,s.put(pouch(.32,.34,.18,hp,.55),s.X(-.30),2.10,.10))+G(3,s.put([(bx(.13,.07,.60,.03,hp)+" | move(0,-.03,-.14)",'dleather')],s.X(.29),2.16,.09,rot=-6))+G(4,s.put([(bx(.09,.08,.24,.03,hp)+" | move(0,-.03,.27)",'bone')],s.X(.29),2.16,.09,rot=-6))
    return o+G(5,s.put([(bx(.15,.09,.05,.015,hp)+" | move(0,-.03,.155)",'iron')],s.X(.29),2.16,.09,rot=-6))
# ---------------- 8 MOUNTAIN GUARD ----------------
AT('H')
LAC=dict(rust='#8C4A34',teal='#3A5E62',ochre='#A37A3A',iron='#6F757C')
@P('ridge_helm','Head','head',LAC,px=1.0,title='Ridged helm with lamellar neck guard')
def _(hp):
    def f(q,v,h):
        a=2*np.pi*q;r=.74*np.sin(np.pi*.5*np.clip(v,.02,1))**.72;z=5.40-.68*v**1.9;rb=np.abs(np.sin(a*8));d=(.030*(1-np.clip(rb/.38,0,1))*np.clip(v*3,0,1)) if h else .01;return (r+d)*np.sin(a),-(r+d)*np.cos(a),z
    o=G(0,[(gen(f,hp,240,60,24,8,.05,True),'lac_T')])
    o+=G(1,[(gen(lambda q,v,h:((.745+.03*np.sin(np.pi*v))*np.sin(2*np.pi*q),-(.745+.03*np.sin(np.pi*v))*np.cos(2*np.pi*q),4.66+.13*v),hp,120,8,24,2,.035,True),'metal')])
    def brim(q,v,h):a=(q-.5)*np.radians(150);r=.77+.24*v*np.cos(a*.9)**.6;return r*np.sin(a),-r*np.cos(a),4.76-.09*v
    o+=G(2,[(gen(brim,hp,90,14,14,2,.045),'lac_T')])
    o+=G(3,[(f"cone(.10,.045,.14,segs={24 if hp else 10}) | move(0,0,5.45)",'brass'),(f"sphere(.055,segs={18 if hp else 8},rings={12 if hp else 6}) | move(0,0,5.56)",'brass')])
    e=lamx(4.4,.19,.19,.045)
    def nk(q,v,h):a=np.pi+(q-.5)*np.radians(228);r=.75+.24*v**1.15+(e(q*.63,4.9-.60*v,True) if h else .03);return r*np.sin(a)*1.02,-r*np.cos(a),4.74-.56*v-.03*np.cos(a)
    o+=G(4,[(gen(nk,hp,220,60,20,5,.045),'lac_T')])
    if hp:o+=G(4,[(gen(lambda q,v,h,w=w:(lambda a:((.75+.24*w**1.15+.052)*np.sin(a)*1.02,-(.75+.24*w**1.15+.052)*np.cos(a),4.74-.56*w+.02*(v-.5)-.03*np.cos(a)))(np.pi+(q-.5)*np.radians(228)),hp,160,2,2,1,.02),'redc') for w in(.24,.57,.90)])
    for i,m in enumerate((1,-1)):o+=G(5+i,[(tubep(PCH(range(4),A_([(m*.70,-.20,4.70),(m*.66,-.30,4.25),(m*.38,-.58,4.0),(0,-.66,3.95)]))(np.linspace(0,3,24 if hp else 7)),.03,hp,8,5),'redc')])
    return o+G(7,[(knot(0,-.68,3.94,.06,hp),'redc')])
@P('lamellar_cuirass','Torso','coat',LAC,px=1.1,title='Laced lamellar cuirass')
def _(hp):
    s=S(T,CAP(4.06,.02)+[(3.93,.07,.07,.06,.06),(2.0,.07,.07,.06,.06),(1.75,.13,.14,.12,.12,.2)],fold=TF(801,8,(.012,.02)));o=[(s.body(hp,[4.08,3.93,3.4,2.8,2.2,2.0,1.75]),'linen')]
    k=S(T,[(3.72,.10,.10,.075,.075,.2),(3.5,.13,.13,.08,.08,.22),(2.9,.16,.16,.09,.09,.24),(2.35,.13,.13,.09,.09,.22),(2.02,.17,.18,.14,.14,.24)],ext=lamx(PT,.20,.265,.06),rr=.2,flat=(4,2),cor=3)
    o+=G(1,[(k.body(hp,[3.72,3.5,3.2,2.9,2.6,2.35,2.02],t=.06),'lac_T')]+([(k.band(hp,z,.028,.0,.03),'redc') for z in np.arange(2.02,3.75,.265)+.175 if z<3.7] if hp else []))
    o+=G(2,[(k.ring(hp,3.70,.04,.03),'dleather')])
    for i,m in enumerate((1,-1)):   # shoulder straps, closed front to back
        o+=G(3+i,[(strap([(m*.56,-.70,3.62),(m*.58,-.68,3.95),(m*.60,-.45,4.24),(m*.60,0,4.31),(m*.60,.45,4.26),(m*.58,.68,3.95),(m*.56,.72,3.62)],[(0,-1,0),(0,-1,.2),(0,-.6,.8),(0,0,1),(0,.6,.8),(0,1,.2),(0,1,0)],.30,.055,hp,8),'leath_T')])+G(5+i,[(f"({e}) | move({m*.56},-.765,3.66)",q) for e,q in buckle(.30,.15,hp)])
    b=S(T,[(2.6,.20,.20,.16,.16,.22),(2.0,.21,.22,.18,.18,.24)],rr=.2);return o+G(7,[(b.band(hp,2.33,.17,.03,.05),'dleather')])+G(8,b.put(buckle(.26,.24,hp,.045,.04),0,2.33,.075))
@P('lamellar_tassets','LeftLeg','coat',LAC,mirror=True,title='Lamellar hip plates')
def _(hp):
    s=S(LEG,dome(.70,.17,.03,(.40,.28,.12))+[(2.0,.20,.20,.18,.03,.2),(1.6,.22,.23,.22,.03,.2),(1.02,.26,.30,.30,.03,.24)],ext=lamx(AP,.20,.265,.06),rr=.18,flat=(3,2),cor=3);u=S(LEG,[(2.1,.12,.12,.12,.03),(1.6,.17,.17,.16,.03,.2),(.78,.22,.25,.24,.03,.24)],fold=Folds(805,AP).scatter(7,(.8,1.4),(78,90),L=(.7,1.),w=(.06,.09),amp=(.02,.03)),rr=.18,flat=(3,2),cor=3)
    o=G(0,[(u.body(hp,[1.35,1.15,.95,.78],t=.05,z=(1.35,.78)),'linen')])
    for i,a in enumerate(((-.12,.115),(.135,.365),(.385,.62))):o+=G(1+i,[(s.body(hp,[2.40,2.28,2.12,2.0,1.75,1.5,1.25,1.02],arc=a,t=.055),'lac_T')]+([(s.band(hp,z,.028,.0,.03,arc=a),'redc') for z in np.arange(1.0,2.2,.265)+.19] if hp else []))
    return o
@P('plate_shoulder','LeftArm','shoulder',LAC,mirror=True,title='Stacked shoulder plates')
def _(hp):
    o=[]
    for i,(z1,z0,k) in enumerate(((3.62,3.10,.06),(3.90,3.42,.03))):
        s=S(ARM,[(z1,.10+k*.5,.10+k*.5,.13+k,.05,.24),(z0,.17+k,.17+k,.24+k,.05,.28)],rr=.24,flat=(2,2),cor=3,ext=lamx(AP,.20,.26,.045));a=(-.02,.52);o+=G(i,[(s.body(hp,[z1,(z1+z0)/2,z0],arc=a,t=.055),'lac_T')]+([(s.band(hp,z0+.10,.028,.0,.03,arc=a),'redc')] if hp else []))
    s=S(ARM,CAP(4.16,.08)+[(4.00,.14,.14,.17,.05,.28),(3.72,.19,.19,.24,.05,.3)],rr=.26,flat=(3,2),cor=3)
    o+=G(2,[(s.body(hp,[4.18,4.00,3.86,3.72],t=.06),'lac_T')])+G(3,[(s.ring(hp,3.75,.035,.02),'brass')])
    return o+G(4,s.put([(f"sphere(.075,segs={20 if hp else 9},rings={14 if hp else 6}) | scale(1,.7,1)",'brass')],.25,3.92,.03))
@P('splint_sleeve','LeftArm','sleeve',dict(cream='#C6B48E',rust='#94573A',teal='#3A5E62',moss='#666846'),mirror=True,title='Padded sleeves with iron splints')
def _(hp):
    s=S(ARM,CAP(4.05)+[(3.95,.06,.06,.06,.05,.22),(3.3,.09,.10,.10,.05,.24),(3.0,.11,.12,.12,.05,.26),(2.90,.07,.07,.07,.05,.18),(2.16,.045,.045,.045,.045)],fold=AF(811,8,(3.0,3.6),(.025,.04)),rr=.22,flat=(2,2),cor=3);o=[(s.body(hp,[4.06,3.95,3.6,3.3,3.0,2.88,2.5,2.16]),'canvas_T')]
    g=S(ARM,[(2.9,.06,.06,.06,.05),(2.1,.05,.05,.05,.05)])
    for i,t in enumerate((.115,.205,.295,.385)):o+=G(1+i,[(g.pan(hp,rectp(t-.036,t+.036,2.20,2.86),.05,(14,40),(2,2),t=.03,edge=.2),'metal')])
    for i,z in enumerate((2.74,2.34)):o+=G(5+i,[(g.band(hp,z,.085,.065,.035),'leather')])
    return o
@P('guard_greaves','LeftLeg','feet',dict(brown='#7A5638',black='#4A4745',tan='#A97C4F'),mirror=True,title='Plated mountain boots')
def _(hp):
    s=S(LEG,[(1.0,.08,.08,.08,.05,.16),(.6,.065,.065,.065,.05),(.05,.08,.08,.08,.05)],fold=Folds(821,AP).scatter(8,(.15,.9),(0,25),amp=(.012,.022),w=(.03,.05)));o=[(s.body(hp,[1.0,.7,.4,.05]),'leath_T')]+sole(hp,h=.15)+toe(hp,'leath_T',.22,.28)
    o+=G(1,[(s.pan(hp,lambda a,b:(s.X((a-.5)*.66*(1-.35*b**4)),.30+.72*b),.07,(40,40),(4,5),t=.045,edge=.12,disp=lambda a,b,h:(.035*np.exp(-((a-.5)/.05)**2)) if h else 0*a),'metal')])
    for i,z in enumerate((.84,.46)):o+=G(2+i,[(s.band(hp,z,.08,.025,.035,arc=(.12,.88)),'dleather')])
    return o
@P('wool_scarf','Torso','neck',dict(madder='#8F3B2C',ochre='#B0842F',teal='#2F6463',grey='#8A867C'),title='Heavy wool scarf with trailing end')
def _(hp):
    o=cowl_(hp,'knit_T' if 'knit_T' in MATS else 'canvas_T',.72,.19,.40,3.94,g=0);p=[(.50,.60,4.12),(.56,.86,3.90),(.60,.92,3.3),(.60,1.02,2.5),(.56,1.14,1.85)]
    return o+G(1,[(ribbon(hp,p,(1,0,0),.34,.42,.05,.03,2,9),'canvas_T')])+G(2,[(ribbon(hp,[(x-.20,y+.07,z) for x,y,z in p[:4]],(1,0,.06),.30,.36,.045,.03,5,7),'canvas_T')])
@P('round_shield','Torso','back',LAC,px=1.05,title='Round travel shield on closed straps')
def _(hp):
    pr=[(.02,.17),(.24,.15),(.60,.08),(.88,.0),(.98,-.03)];d=lambda th,r,h:(.010*np.sin(r*70)*smooth(.25,.35,r)*smooth(.9,.85,r)) if h else 0*th
    M=lambda e:f"({e}) | rot(-90,0,0) | move(0,.86,3.02)";o=G(0,[(M(disc(hp,pr,28,.07,d,nu=160)),'lac_T')])+G(1,[(M(f"torus(.97,.055,segs={96 if hp else 28},rings={12 if hp else 5}) | move(0,0,-.01)"),'metal')])+G(2,[(M(f"sphere(.23,segs={40 if hp else 14},rings={24 if hp else 8}) | scale(1,1,.62) | move(0,0,.13)"),'metal')])
    for k in range(8):
        a=2*np.pi*(k+.5)/8;o+=G(3,[(M(f"sphere(.042,segs={16 if hp else 7},rings={10 if hp else 4}) | move({.78*np.cos(a):.4f},{.78*np.sin(a):.4f},.045)"),'brass')])
    return o+harness(hp,.50,.24,3.55,2.55,.14,.83)
# ---------------- 9 BATTLEFIELD MEDIC ----------------
AT('I')
MED=dict(cream='#D3C6A4',sage='#8C9A7A',blue='#6C7F92',clay='#B0805C')
@P('knotted_headcloth','Head','head',dict(cream='#D3C6A4',teal='#3F6F6C',clay='#A85F3E',ink='#4A5468'),title='Folded headcloth')
def _(hp):
    def f(q,v,h):
        a=2*np.pi*q;r=.675*np.sin(np.pi*.5*np.clip(v,.02,1))**.6;z=5.25-(.50-.08*np.cos(a))*v**2.2;d=.014*np.sin(v*16+2*np.sin(a*2))*np.clip(v*2,0,1)*(1 if h else .4);return (r+d)*np.sin(a),-(r+d)*np.cos(a),z
    o=G(0,[(gen(f,hp,160,50,22,8,.04,True),'canvas_T')])
    def fl(q,v,h):a=np.pi+(2*q-1)*np.radians(100);r=.71+.10*v+.02*np.sin(q*22)*v*(1 if h else .5);return r*np.sin(a),-r*np.cos(a),4.78-(.72-.16*np.abs(2*q-1)**3)*v
    o+=G(1,[(gen(fl,hp,130,40,20,5,.04),'canvas_T')])
    o+=G(2,[(gen(lambda q,v,h:((.735+.025*np.sin(np.pi*v))*np.sin(2*np.pi*q),-(.735+.025*np.sin(np.pi*v))*np.cos(2*np.pi*q),4.72+.07*np.cos(2*np.pi*q)+.13*(v-.5)),hp,150,12,24,2,.03,True),'deep_T')])
    return o+G(3,[(knot(0,.80,4.66,.075,hp),'deep_T')])+[(e,m,4+i) for i,(e,m) in enumerate([(ribbon(hp,[(m*.03,.82,4.65),(m*.13,.95,4.45),(m*.17,.97,4.05)],(1,0,0),.08,.12,.03,.012,m,5),'deep_T') for m in(1,-1)])]
@P('medic_coat','Torso','coat',MED,px=1.1,title='Field medic coat with apron')
def _(hp):
    s=S(T,CAP(4.07)+[(3.94,.07,.07,.06,.06),(3.3,.10,.10,.07,.07),(2.5,.075,.075,.06,.06),(2.2,.10,.10,.09,.09,.16),(1.74,.20,.21,.18,.18,.22)],fold=TF(901,14,(.025,.045)),flat=(3,2),cor=2,wave=(.02,2.1));o=[(s.body(hp,[4.09,3.94,3.65,3.35,3.0,2.7,2.45,2.2,1.98,1.74],t=.05),'lin_T')]
    o+=G(1,[(s.diag(hp,[(s.X(.18),3.98),(s.X(.44),3.5),(s.X(.46),1.78)],s.X(.13),.03,n=(12,80),ln=(2,8),t=.04),'deep_T')])+G(2,[(collar(hp,lambda q:.36*(1-.12*np.abs(q)**4),.635,.05,162,.05,3.86,lnu=18),'deep_T')])
    # bib apron: shoulder straps that cross and close at the back
    a=S(T,[(3.75,.13,.13,.10,.10),(2.5,.12,.12,.10,.10),(1.72,.25,.26,.22,.22,.24)],fold=TF(903,8,(.015,.025)));o+=G(3,[(a.pan(hp,lambda u,b:(a.X((u-.5)*1.22*(1-.16*b)),1.80+1.72*b),.035,(60,80),(5,7),t=.04,edge=.05,puff=.4),'deep_T')])
    for i,(x,w) in enumerate(((-.30,.36),(.30,.36))):o+=G(4+i,a.put(pouch(w,.34,.13,hp,.45),a.X(x),2.78,.05))
    for i,m in enumerate((1,-1)):o+=G(6+i,[(strap([(m*.46,-.71,3.48),(m*.50,-.70,3.90),(m*.52,-.42,4.25),(m*.50,0,4.31),(m*.44,.42,4.27),(m*.30,.68,3.90),(m*-.10,.72+.02*(m>0),3.35),(m*-.46,.70,2.80),(m*-.62,.66,2.42)],[(0,-1,0),(0,-1,.2),(0,-.6,.8),(0,0,1),(0,.6,.8),(0,1,.2),(0,1,0),(0,1,0),(0,1,0)],.13,.04,hp,8),'leather')])
    b=S(T,[(2.6,.13,.13,.11,.11,.16),(2.0,.15,.15,.13,.13,.18)]);o+=G(8,[(b.band(hp,2.36,.15,.03,.045),'leath_T')])+G(9,b.put(buckle(.22,.20,hp),0,2.36,.07))
    for i,x in enumerate((-.52,-.36,.36,.52)):o+=G(10+i%2,b.put([(f"cyl(.062,.22,segs={22 if hp else 9}) | bevel(all,.015,segs=1)",'linen'),(f"cyl(.066,.05,segs={22 if hp else 9})",'redc')],b.X(x),2.36,.13))
    return o
@P('medic_skirt','LeftLeg','coat',MED,mirror=True,title='Medic coat skirts and apron')
def _(hp):
    s,o=legtail(hp,905,.80,(-.10,.735),.75,dip=.03,m='lin_T',hem='lin_T',t=.05);return o+G(1,[(s.pan(hp,lambda a,b:(-.095+.225*a,.98+1.08*b),.045,(30,60),(3,7),t=.04,edge=.05,puff=.4),'deep_T')])
@P('sleeve_tied','LeftArm','sleeve',MED,mirror=True,title='Tied-back sleeves')
def _(hp):
    s=S(ARM,CAP(4.06)+[(3.95,.07,.07,.08,.05,.24),(3.5,.13,.14,.15,.05,.28),(3.18,.18,.19,.20,.05,.32),(3.06,.12,.12,.12,.05,.24),(3.03,.07,.07,.07,.05)],fold=AF(911,8,(3.2,3.6),(.03,.045)).scatter(10,(3.05,3.35),(65,90),L=(.3,.5),w=(.04,.06),amp=(.03,.045)),rr=.24,flat=(3,2),cor=3);g=S(ARM,[(3.1,.03,.03,.03,.03),(2.14,.045,.045,.045,.045)])
    o=[(s.body(hp,[4.07,3.95,3.7,3.5,3.32,3.18,3.06,3.03],t=.05),'lin_T')]+G(1,[(g.ring(hp,3.03,.045,.06),'rope')])+bow(hp,(1.62,-.60,3.03),.065,'rope',2,loops=False)
    if hp:o+=G(3,[(g.band(hp,lambda t,i=i:2.24+.10*i+(.012 if i%2 else -.012)*np.sin(2*np.pi*t),.12,.014+.012*(i%2),.03),'linen') for i in range(5)])
    else:o+=G(3,[(g.body(hp,[2.72,2.45,2.18],off=.02,t=.04,z=(2.72,2.18)),'linen')])
    return o
@P('field_shoes','LeftLeg','feet',dict(tan='#A97C4F',umber='#6B4A34',sage='#737A5E'),mirror=True,title='Laced field shoes with gaiters')
def _(hp):
    s=S(LEG,[(.98,.07,.07,.07,.05),(.55,.075,.075,.075,.05),(.34,.10,.10,.10,.05)],fold=Folds(921,AP).scatter(6,(.4,.9),(0,30),amp=(.01,.02),w=(.03,.05)));b=S(LEG,[(.42,.06,.06,.06,.05),(.05,.08,.08,.08,.05)])
    o=[(s.body(hp,[.98,.76,.55,.34],t=.045),'linen')]+G(1,[(b.body(hp,[.42,.24,.05]),'leath_T')])+sole(hp)+toe(hp,'leath_T')
    for i,z in enumerate((.88,.70,.52)):o+=G(2+i,[(s.band(hp,z,.06,.02,.03),'leather')])+G(5,s.put(buckle(.10,.10,hp,.025,.02),.25,z,.045))
    return o
@P('herb_pack','Torso','back',dict(willow='#B79A5E',grey='#8A8373',dark='#6A543C'),px=1.1,title='Willow frame pack with bedroll')
def _(hp):
    # basket body
    e=lambda n,k:[(k*.64*np.sign(np.cos(a))*abs(np.cos(a))**.5,k*.27*np.sign(np.sin(a))*abs(np.sin(a))**.5) for a in np.linspace(0,2*np.pi,n)[:-1]]
    def f(q,v,h):
        a=2*np.pi*q;c,s_=np.cos(a),np.sin(a);k=.90+.12*v;w=(.014*np.sign(np.sin(a*20))*np.sin(v*70) if h else 0);return (k*.64+w)*np.sign(c)*np.abs(c)**.5,1.02+(k*.28+w)*np.sign(s_)*np.abs(s_)**.5,2.30+1.30*v
    o=G(0,[(gen(f,hp,220,80,20,5,.045,True),'reed_T')])
    o+=G(1,[(bx(1.22,.52,.05,.02,hp)+" | move(0,1.02,2.31)",'reed_T')])+G(2,[(bx(1.36,.62,.16,.06,hp,4)+" | move(0,1.02,3.64)",'leath_T')])
    for i,m in enumerate((1,-1)):o+=G(3+i,[(bx(.10,.10,2.0,.03,hp)+f" | move({m*.56},.76,3.10)",'wood')])+G(5+i,[(bx(.12,.04,.42,.012,hp)+f" | move({m*.34},1.335,3.50)",'leather')])+G(7+i,[(f"({q}) | move({m*.34},1.37,3.36)",z) for q,z in buckle(.17,.13,hp)])
    # bedroll on top, tied with two closed bands
    def r(q,v,h):a=2*np.pi*q;R=.205+(.012*np.sin(a*3+v*6) if h else 0);return -.80+1.60*v,.98+R*np.cos(a),3.94+R*np.sin(a)
    o+=G(9,[(gen(r,hp,60,80,12,3,.03,True),'deep_T')])
    for i,m in enumerate((1,-1)):o+=G(10+i,[(f"cyl(.215,.03,segs={36 if hp else 14},axis=x) | bevel(all,.01,segs=1) | move({m*.80},.98,3.94)",'deep_T')])+G(12+i,[(f"torus(.225,.028,segs={36 if hp else 14},rings={8 if hp else 4}) | rot(0,90,0) | scale(2.4,1,1) | move({m*.45},.98,3.94)",'leather')])
    # herb bundle at the side
    R=np.random.default_rng(3)
    for k in range(7 if hp else 5):
        x,y=R.uniform(-.05,.05,2);o+=G(14,[(f"cone(.05,.015,.62,segs={10 if hp else 5}) | rot({R.uniform(-9,9):.1f},{R.uniform(-9,9):.1f},0) | move({.80+x:.3f},{1.02+y:.3f},2.95)",'indigo' if k%3==0 else 'straw_T')])
    o+=G(15,[(f"torus(.10,.026,segs={24 if hp else 10},rings={8 if hp else 4}) | move(.80,1.02,2.88)",'rope'),(f"cyl(.10,.06,segs={18 if hp else 8}) | move(.80,1.02,2.88)",'rope')])
    return o+[(e,m,g+8) for e,m,g in harness(hp,.52,.24,3.62,2.42,.14,.75)]
