from wardrobe import *
def gr(d,a=.016,w=.013):return -a*np.exp(-(d/w)**2)+a*.45*np.exp(-((np.abs(d)-w*2.3)/(w*1.3))**2)   # sewn seam: groove with soft swell either side
def pads(z,z0,h,n,amp):    # n broad horizontal pads starting at z0
    k=np.clip((z-z0)/h,0,n-1e-6);return np.where((z>z0)&(z<z0+n*h),amp*np.abs(np.sin(np.pi*fr(k)))**.42,0.)
def over(x0,x1,ze,m,off,hp,nseg=6,puff=.05,t=.085,top=4.115,zb=None):
    """padded guard running front -> over the shoulder -> back"""
    zb=ze if zb is None else zb;y=.5+off;P=np.array([(-y,ze),(-y-.005,3.80),(-y+.035,3.98),(-y+.17,top-.01),(-.2,top+.03),(.2,top+.03),(y-.17,top-.01),(y-.035,3.98),(y+.005,3.80),(y,zb)])
    c=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);n=(130,26) if hp else (nseg*2,3);s=np.linspace(0,c[-1],n[0]+1);F_=[np.interp(s,c,P[:,i]) for i in(0,1)]
    if hp:
        k=np.exp(-np.linspace(-2,2,13)**2);k/=k.sum();F_=[np.convolve(np.pad(f,6,'reflect',reflect_type='odd'),k,'valid') for f in F_]
    T=np.gradient(np.stack(F_,-1),axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.stack([-T[:,1],T[:,0]],-1);G=[]
    for q in np.linspace(0,1,n[1]+1):
        e=np.sqrt(np.clip(1-(2*np.abs(q-.5))**6,0,1));f=fr(np.clip(s/c[-1],0,.9999)*nseg);d=puff*(e*(np.abs(np.sin(np.pi*f))**.4*.55+.45)) if hp else puff*(.95 if .1<q<.9 else .35)*(np.abs(np.sin(np.pi*f))*.35+.65 if True else 1)
        G.append([(m*(x0+(x1-x0)*q),F_[0][i]+N[i,0]*(d[i] if hp else d[i]),F_[1][i]+N[i,1]*d[i]) for i in range(n[0]+1)])
    return sheet(G if m>0 else G[::-1],t)
def collar(hp,R=.735,z0=3.93,h=.46,front=.80,gap=.10,th=.082,seams=9,lean=.06,span=1.):
    """thick stand-up padded collar, closed rolled section"""
    n,mm=(150,34) if hp else (18,8);G=[]
    for i in range(n+1):
        q=i/n;a=-np.pi/2+gap+(2*np.pi-2*gap)*q;bk=.5+.5*np.sin(a);H=h*(front+(1-front)*bk);e=min(1,min(q,1-q)*n/(5. if hp else 1.)+.12 if min(q,1-q)*n<(5 if hp else 1) else 1);e=np.sqrt(max(.02,1-(1-e)**2))
        ch=np.exp(-((fr(q*seams+.5)-.5)/.045)**2) if hp else 0;row=[]
        for j in range(mm):
            t=2*np.pi*j/mm;cx=np.sign(np.cos(t))*abs(np.cos(t))**.75*th*e*(1-.32*ch);cz=np.sign(np.sin(t))*abs(np.sin(t))**.7*H/2*(.55+.45*e)*(1-.02*ch);v=cz/H
            rr_=R+cx+lean*(v+.5);row.append((rr_*1.03*np.cos(a),rr_*.99*np.sin(a),z0+H/2+cz))
        G.append(row)
    return sheet(G,.02,True)
def zipper(hp,z0,z1,off):
    o=[(patch(T,rectp(-.085,.085,z0,z1),off,hp,(16,90),(1,3),t=.10,edge=.2,puff=.4),'canvas_T')]
    if hp:
        o.append((patch(T,rectp(-.030,.030,z0+.01,z1-.01),off+.052,hp,(6,60),(1,1),t=.02,edge=.3),'dleather'));k=int((z1-z0)/.034)
        for i in range(k):o.append((place("box(.030,.02,.017) | bevel(all,.004,segs=1)",T,.009*(1 if i%2 else -1),z0+.03+.034*i,off+.074),'metal'))
    o+=putall([(f"box(.045,.03,.12) | bevel(all,.01,segs={3 if hp else 1})",'metal')],T,0,z1-.10,off+.085);return o
def scrollpouch(hp,w=.212,h=.60,d=.15):
    s=5 if hp else 1;o=[(f"box({w},{d},{h},at=(0,{-d/2:.3f},0)) | bevel(all,{.058 if hp else .045},segs={s})",'canvas_T'),(f"box({w*1.05:.3f},{d*1.12:.3f},{h*.36:.3f},at=(0,{-d*.56:.3f},{h*.33:.3f})) | bevel(all,{.045 if hp else .035},segs={s})",'canvas_T')]
    if hp:
        o.append((f"cyl(.020,.02,segs=16,axis=y,at=(0,{-d*1.12-.004:.3f},{h*.20:.3f})) | bevel(all,.006,segs=2)",'dleather'))
        for x in(-1,1):o.append((f"box(.010,.012,{h*.52:.3f},at=({x*w*.33:.3f},{-d-.001:.3f},{-h*.19:.3f})) | bevel(all,.004,segs=1)",'canvas_T'))
    return o
VP=[(4.085,.0),(4.08,.06),(4.03,.11),(3.8,.13),(3.35,.14),(2.95,.125),(2.5,.13),(2.1,.145),(1.97,.15),(1.95,.12)]
def vlz(z0,h,n):return [4.085,4.07,3.95,3.4]+[z0+h*k+d for k in range(n-1,-1,-1) for d in(h*.985,h*.5)]+[z0,1.95]
def padded(seed):return Folds(seed,PT).scatter(12,(3.0,3.75),(15,60),L=(.35,.7),w=(.04,.07),amp=(.010,.020)).scatter(12,(2.1,2.9),(60,88),L=(.22,.36),w=(.03,.045),amp=(.008,.015))
# ================= LEAF =================
@piece('vest_leaf','Torso',keep='top',tint='primary',px=1.45,cage=.10)
def _(hp):
    f=padded(3);z0,h,n=2.07,.44,2
    def ex(u,z,hh):
        d=pads(z,z0,h,n,.052)
        if hh:
            us=np.abs((u+PT/2)%PT-PT/2);d=d+gr(z-3.0,.018)*(z>2.96)+gr(us-1.12)*(z<3.9)      # chest seam, side seams
            d=d+gr(np.abs(((u-BK+PT/2)%PT)-PT/2)-.66)*(z>3.0)                                    # back panel seams
        return d
    o=[(shell(T,VP,hp,fold=f if hp else None,extra=ex,flat=(3,2),lz=None if hp else vlz(z0,h,n)),'canvas_T')]
    for m in(1,-1):
        o.append((over(.52,1.03,3.63,m,.15,hp),'canvas_T'))
        o+=putall(scrollpouch(hp,.44,.40,.15),T,m*.40,3.27,VO+.005)          # one wide cargo pouch a side
        o.append((patch(T,quadp((m*.14,3.60),(m*.52,3.72),(m*.52,3.80),(m*.14,3.68)) if m>0 else quadp((-.52,3.72),(-.14,3.60),(-.14,3.68),(-.52,3.80)),VO+.05,hp,(40,10),(2,1),t=.03,edge=.3),'dleather'))   # slanted chest tab
    o.append((collar(hp),'canvas_T'));o+=zipper(hp,1.97,3.97,VO+.058)
    o.append((band(T,lambda s:0*s+2.015,.105,.150,hp,t=.045,flat=(3,2)),'canvas_T'));return o
@piece('shoulder_pad','LeftArm',keep='top',tint='primary',mirror=True,px=1.2,cage=.12)
def _(hp):
    q=lambda u,z,h:pads(z,3.66,.205,2,.035)
    return [(shell(ARM,[(4.12,0),(4.11,.05),(4.05,.095),(3.85,.11),(3.68,.115),(3.66,.04)],hp,extra=q,fold=Folds(8,AP).scatter(8,(3.7,4.0),(50,88),L=(.2,.35),w=(.03,.05),amp=(.008,.014)) if hp else None,lz=None if hp else[4.12,4.085,3.965,3.865,3.76,3.66]),'canvas_T')]
@piece('thigh_wrap','LeftLeg',mirror=True)
def _(hp):return wraps(LEG,1.16,1.72,5,.165,hp,65)
@piece('hip_pouch','Torso')
def _(hp):return putall(pouch(.62,.42,.24,hp,.5,mat='leather'),T,BK-.42,2.12,.19)
SAND_PROF=[(.76,.03),(.75,.08),(.68,.085),(.45,.07),(.30,.075),(.29,.04)]
@piece('sandal','LeftLeg',mirror=True,cage=.10)      # closed heel, open toe
def _(hp):
    f=Folds(37,AP).scatter(9,(.42,.66),(0,25),amp=(.010,.02),w=(.03,.05));s=4 if hp else 1
    o=[(shell(LEG,SAND_PROF,hp,f if hp else None,lz=None if hp else[.76,.75,.30,.29]),'cloth')]
    o.append((patch(LEG,rectp(.36,AP-.36,.05,.34),.085,hp,(120,16),(10,1),t=.05,edge=.03,puff=.3),'cloth'))
    o.append((f"box(1.20,1.32,.11,at=(.5,-.05,.03)) | bevel(all,.04,segs={s})",'sole'));o.append((band(LEG,lambda s:0*s+.70,.07,.09,hp,t=.035),'dleather'));o.append((band(LEG,lambda s:0*s+.33,.06,.09,hp,t=.035),'dleather'));return o
# ================= SAND: sleeveless beige, side-closing front plate, guard on one shoulder, neck cloth, waist pouches =================
@piece('vest_sand','Torso',keep='top',tint='primary',px=1.3,cage=.10)
def _(hp):
    f=padded(13)
    ex=lambda u,z,h:(gr(z-2.62)+gr(z-3.45)*(np.abs((u+PT/2)%PT-PT/2)>1.6) if h else 0)
    o=[(shell(T,VP,hp,fold=f if hp else None,extra=ex,flat=(3,2),lz=None if hp else[4.085,4.05,3.4,2.62,1.95]),'canvas_T')]
    o.append((patch(T,lambda A,B:(-.70+(1.50+.10*B)*A,2.66+1.30*B),VO+.06,hp,(80,70),(3,2),t=.04,edge=.05,puff=.4,disp=(lambda U,Z,A,B,h:f(U,Z)*.8+gr(B-.42,.012,.012)) if hp else None),'canvas_T'))
    for z in(2.85,3.25,3.65):o.append((patch(T,rectp(.62,.90,z-.05,z+.05),VO+.095,hp,(20,8),(1,1),t=.03,edge=.3),'leather'))
    o.append((over(.42,1.05,3.42,-1,.17,hp,nseg=7,puff=.075),'canvas_T'));o.append((over(.60,.98,3.72,1,.13,hp,nseg=5,puff=.03),'canvas_T'))
    o.append((ring(.68,3.92,4.27,.13,hp,17,15,.045,tilt=.03,sq=(1.04,1.0),t=.05),'wrap'))
    for m in(1,-1):o+=putall(pouch(.44,.42,.18,hp,.45,button=False,mat='canvas_T'),T,m*.52,2.30,VO+.01)
    o+=putall(pouch(.80,.40,.22,hp,.5,button=False,mat='canvas_T'),T,BK,2.28,VO+.01)
    o.append((band(T,lambda s:0*s+2.02,.12,.155,hp,t=.045,flat=(3,2)),'leather'));return o
# ================= MIST: very plain slate vest, no pockets, low round neck, side straps, long waist guard =================
@piece('vest_mist','Torso',keep='top',tint='primary',px=1.3,cage=.10)
def _(hp):
    f=Folds(23,PT).scatter(10,(2.9,3.7),(20,60),L=(.4,.8),w=(.045,.07),amp=(.010,.020))
    def ex(u,z,h):
        us=np.abs((u+PT/2)%PT-PT/2);d=pads(z,1.96,.24,2,.045)
        if h:d=d+gr(z-2.46,.02)+gr(z-3.35,.014)*(us<.9)+gr(us-.86,.018)*(z>2.46)+gr(np.abs(us-BK)-.86,.018)*(z>2.46)
        return d
    o=[(shell(T,VP,hp,fold=f if hp else None,extra=ex,flat=(3,2),lz=None if hp else[4.085,4.05,3.4,2.9,2.44,2.32,2.20,2.08,1.95]),'canvas_T')]
    o.append((collar(hp,R=.70,z0=3.96,h=.20,front=1.,gap=.0,th=.06,seams=1,lean=.0),'canvas_T'))
    for m in(1,-1):
        o.append((over(.62,1.02,3.66,m,.14,hp,nseg=1,puff=.045),'canvas_T'))
        for z in(2.72,3.06):o.append((patch(T,rectp(m*.86-.20,m*.86+.20,z-.055,z+.055),VO+.04,hp,(26,8),(2,1),t=.035,edge=.3),'dleather'));o+=putall([(f"box(.09,.04,.14) | bevel(all,.014,segs={3 if hp else 1})",'metal')],T,m*.80,z,VO+.075)
    return o
@piece('warmer_arm','LeftArm',tint='primary',mirror=True,cage=.12)     # banded sleeve guards worn with the Mist and Cloud cuts
def _(hp):
    ex=lambda u,z,h:pads(z,2.34,.11,7,.030) if h else .02
    return [(shell(ARM,[(3.12,.05),(3.11,.09),(2.33,.085),(2.32,.04)],hp,extra=ex,lz=None if hp else[3.12,3.11,2.72,2.33,2.32]),'dark_T')]
@piece('warmer_leg','LeftLeg',tint='primary',mirror=True,cage=.12)
def _(hp):
    ex=lambda u,z,h:pads(z,.36,.11,8,.030) if h else .02
    return [(shell(LEG,[(1.26,.05),(1.25,.15),(.70,.14),(.35,.11),(.34,.05)],hp,extra=ex,lz=None if hp else[1.26,1.25,.8,.35,.34]),'dark_T')]
# ================= CLOUD: thick pale one-shoulder guard over a dark top, broad quilted waist =================
@piece('vest_cloud','Torso',keep='top',tint='primary',px=1.3,cage=.10)
def _(hp):
    f=padded(33);line=lambda z:np.interp(z,[1.9,2.72,3.15,3.6,4.02],[-1.45,-1.42,-1.00,-.50,-.12])   # free edge: under the right arm up to the neck
    o=[(shell(T,[(2.86,.05),(2.85,.13),(2.4,.145),(2.0,.155),(1.95,.12)],hp,extra=lambda u,z,h:pads(z,1.98,.285,3,.062),fold=f if hp else None,flat=(3,2),lz=None if hp else[2.86,2.83,2.69,2.55,2.41,2.265,2.12,1.95]),'canvas_T')]
    o.append((shell(T,[(4.06,0),(4.055,.02),(4.0,.045),(2.7,.05),(2.69,.02)],hp,Folds(35,PT).scatter(12,(2.9,3.8),(20,60),amp=(.012,.022)) if hp else None,lz=None if hp else[4.06,4.02,2.69]),'cloth'))
    q=lambda U,Z,A,B,h:(f(U,Z)*.8+gr(Z-3.25,.02)+gr(Z-3.62,.02)) if h else 0*U
    o.append((patch(T,lambda A,B:(line(2.74+1.28*B)+(1.40-line(2.74+1.28*B))*A,2.74+1.28*B),VO+.05,hp,(110,80),(5,4),t=.07,edge=.05,puff=.45,disp=q),'canvas_T'))
    o.append((patch(T,lambda A,B:(1.42+(BK-line(2.74+1.28*B)-1.42)*A,2.74+1.28*B),VO+.05,hp,(110,80),(5,4),t=.07,edge=.05,puff=.45,disp=q),'canvas_T'))
    o.append((over(.10,1.06,3.70,1,.16,hp,nseg=5,puff=.07,t=.06),'canvas_T'))
    for z in(3.52,3.80):o+=putall([(f"cyl(.045,.05,segs={20 if hp else 7},axis=y) | bevel(all,.012,segs={3 if hp else 1})",'dleather')],T,.72,z,VO+.14)
    o.append((band(T,lambda s:0*s+2.0,.10,.165,hp,t=.045,flat=(3,2)),'dleather'));return o
# ================= STONE: brown, crossed lapels, one long sleeve, large stomach pouch =================
@piece('vest_stone','Torso',keep='top',tint='primary',px=1.3,cage=.10)
def _(hp):
    f=padded(43);ex=lambda u,z,h:gr(z-2.72,.018)+gr(z-3.5,.014)*(np.abs((u+PT/2)%PT-PT/2)>1.6) if h else 0
    o=[(shell(T,VP,hp,fold=f if hp else None,extra=ex,flat=(3,2),lz=None if hp else[4.085,4.05,3.4,2.72,2.3,1.95]),'canvas_T')]
    wR=lambda z:np.interp(z,[2.75,3.2,4.05],[.36,.10,-.42]);wL=lambda z:np.interp(z,[3.15,4.05],[.12,.44])
    o.append((patch(T,lambda A,B:((-.02-.40*B)+(.82*B+.04)*A,3.2+.84*B),VO+.02,hp,(30,40),(2,3),t=.02,edge=.02),'cloth'))
    o.append((patch(T,lambda A,B:(wL(3.12+.93*B)-.09+.19*A,3.12+.93*B),VO+.06,hp,(14,60),(1,3),t=.045,edge=.25),'canvas_T'));o.append((patch(T,lambda A,B:(wR(2.78+1.27*B)-.10+.20*A,2.78+1.27*B),VO+.085,hp,(14,80),(1,4),t=.045,edge=.25),'canvas_T'))
    o+=putall(pouch(1.02,.52,.20,hp,.45,button=False,mat='canvas_T'),T,0,2.42,VO+.01)
    if hp:
        for x in(-.3,.3):o+=putall([("cyl(.03,.03,segs=16,axis=y) | bevel(all,.008,segs=2)",'dleather')],T,x,2.50,VO+.24)
    o+=putall(pouch(.72,.40,.22,hp,.5,button=True,mat='canvas_T'),T,BK,2.28,VO+.01)
    o.append((over(.56,1.03,3.62,-1,.15,hp,nseg=5,puff=.05),'canvas_T'));o.append((band(T,lambda s:0*s+2.02,.12,.155,hp,t=.045,flat=(3,2)),'dleather'));return o
# ================= weapons =================
@piece('throwing_knife','LeftArm',mirror=True,px=1.2)      # held point-forward in the hand
def _(hp):
    sg=3 if hp else 1;P="[(0,-.62),(.085,-.20),(.03,0),(-.03,0),(-.085,-.20)]"
    e=[(f"extrude2d({P},-.022,.022) | bevel(sharp,.012,segs={sg if hp else 1})",'metal'),(f"cyl(.036,.34,segs={18 if hp else 6},axis=y,at=(0,.16,0))",'wrap'),(f"torus(.065,.02,segs={24 if hp else 8},rings={10 if hp else 4},at=(0,.39,0))",'metal')]
    if hp:e+=[(f"torus(.036,.009,segs=20,rings=8) | rot(90,0,0) | move(0,{.02+.04*k:.3f},0)",'wrap') for k in range(8)]
    return [(f"({x}) | rot(0,90,0) | move(1.5,-.62,2.12)",m) for x,m in e]
@piece('hip_blade','Torso',px=1.1)      # short blade carried flat across the lower back
def _(hp):
    sg=4 if hp else 1;e=[(f"box(1.05,.11,.17,at=(-.28,0,0)) | bevel(all,.04,segs={sg})",'dleather'),(f"box(.13,.13,.19,at=(-.80,0,0)) | bevel(all,.035,segs={sg})",'metal'),(f"box(.045,.16,.24,at=(.27,0,0)) | bevel(all,.015,segs={sg})",'metal'),(f"box(.46,.10,.13,at=(.52,0,0)) | bevel(all,.035,segs={sg})",'wrap'),(f"box(.06,.12,.15,at=(.77,0,0)) | bevel(all,.02,segs={sg})",'metal')]
    e+=[(f"box(.09,.14,.20,at=({x},0,0)) | bevel(all,.03,segs={sg})",'leather') for x in(-.55,.05)]
    if hp:e+=[(f"box(.030,.11,.17,at=({.33+.055*k:.3f},0,0)) | rot(0,{a},0,) ".replace(',) ',')')+f" | bevel(all,.01,segs=1)",'cord') for k in range(0)for a in(0,)]
    return [(f"({x}) | rot(0,-12,0) | move(0,.72,2.42)",m) for x,m in e]
if __name__=='__main__':main(sys.argv[1:],view='quad')
