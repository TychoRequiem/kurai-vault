# B. Ink thunder: one violent brush stroke out of the sky, black-indigo with a white-hot crack; the black after-image hangs and flakes off
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
INK=(.004,.004,.012); SHEEN=(.014,.017,.060); BLUE=(.02,.36,2.0); BSH=(.01,.12,1.1)
# the big sign: corner points of the bolt (x, y offset, z) and half width of every stroke
K=[(-9.5,3.,43),(1.8,1.,27.5),(-5.4,.5,21.5),(4.6,-.8,12.8),(-2.4,-.4,9.2),(.2,0,-.3)]; HW=[3.7,3.1,3.6,2.8,2.7]
def kp(i): return V((T.x+K[i][0],T.y+K[i][1],K[i][2]))
def seg(a,b,w,r,over=.12,start=.06,e0=0.,e1=.55,bend=.05,n=13,blunt=.7):
    """one stroke: fat start, pointed dry tail that shoots past the corner"""
    d=b-a; a2=a-d*start; b2=b+d*over; s=d.cross(CAM-a).normalized()*d.length*bend*r.choice((-1,1)); P=[];W=[];E=[]
    for i in range(n): u=i/(n-1); P.append(a2.lerp(b2,u)+s*math.sin(u*math.pi)); W.append(w*(min(1,blunt+u*3.2))*(1-ss(.45,1.,u)*.50)*r.uniform(.93,1.07)); E.append(e0+e1*u*.12+(1.-e0)*ss(.62,1.,u)*(1 if e1>0 else 0))
    return P,W,E
def back(P,d): return [p+(p-CAM).normalized()*d for p in P]
class Ink:
    def __init__(s): s.sh=-.10; s.B=[];s.F=[];s.H=[]
    def put(s,P,W,E,rim=.42,glow=1.,fl=False,halo=1.):
        if rim>0: s.B.append((back(P,.5),[w*1.05+rim*(.35+.65*min(1,w)) for w in W],[max(0,e*(.88 if s.sh<0 else 1.)+s.sh) for e in E],tuple(x*glow for x in BLUE),tuple(x*glow for x in BSH),fl))
        s.F.append((P,W,E,INK,SHEEN,fl))
        if halo>0: s.H.append((back(P,.9),[w*2.1+1.6 for w in W],(.03,.30,1.7,.80*halo)))
    def build(s,n):
        if s.H: ribbons(n+'-halo',s.H,'soft')
        if s.B: strokes(n+'-rim',s.B)
        strokes(n+'-ink',s.F)
def big(I,r,upto=5,part=1.,ero=0.,glow=1.,halo=1.):
    for i in range(upto):
        a,b=kp(i),kp(i+1); e1=.5
        if i==upto-1 and part<1: b=a.lerp(b,part); e1=.8
        I.put(*seg(a,b,HW[i],r,.10 if i==4 else (.34,.42,.30,.55)[min(i,3)],.10,ero,e1,.0,13),glow=glow,fl=i%2==1,halo=halo)
def crack(B,r,upto=5,part=1.,w=.55,cut=None,seed=0):
    """white-hot line through the middle of the stroke, a little in front of it"""
    Q=[]
    for i in range(upto):
        a,b=kp(i),kp(i+1)
        if i==upto-1 and part<1: b=a.lerp(b,part)
        s=jag(a,b,3,.085,B.r); Q+=s if i==0 else s[1:]
    Q=back(Q,-1.1); n=len(Q)-1; R=[w*B.r.uniform(.45,1.25) for _ in Q]; R[-1]=.03
    if cut is None: B.add(Q,R)
    else:
        for c0,c1 in cut: i0,i1=int(c0*n),int(c1*n); L=i1-i0; B.add(Q[i0:i1+1],[x*math.sin((k+.2)/(L+.4)*math.pi)**.6 for k,x in enumerate(R[i0:i1+1])],.9)
    return Q
def flick(o,d,L,w,r,curl=.18,e0=0.,e1=.7,n=8):
    """splash stroke: thin start, belly at one third, long dry point"""
    d=d.normalized(); s=V((0,0,1)) if abs(d.z)<.8 else V((1,0,0)); s=(s-d*s.dot(d)).normalized(); P=[];W=[];E=[]
    for i in range(n): u=i/(n-1); P.append(o+d*L*u-s*curl*L*u*u); W.append(w*(.30+2.1*u if u<.33 else (1-(u-.33)/.67)**.55)*r.uniform(.9,1.1)); E.append(e0+(1-e0)*e1*1.25*ss(.35,1.,u))
    return P,W,E
FAN=[(-80,.2,12.5,1.5),(-62,-.5,10.,1.1),(-45,.4,14.5,1.9),(-26,-.3,11.5,1.2),(-11,.6,14.,1.6),(13,-.5,12.,1.2),(30,.3,15.5,1.9),(50,-.6,11.,1.1),(66,.2,15.,1.7),(83,-.3,11.,1.2),(-72,-1.3,9.,1.2),(58,-1.4,9.5,1.2),(4,-1.8,6.5,.9)]
def splash(I,B,r,grow,ero=0.,w=1.,cores=True,off=0.,glow=1.):
    for k,(a,y,L,ww) in enumerate(FAN):
        an=math.radians(a); d=V((math.sin(an),y,math.cos(an)*.92+.10)); o=V((T.x,T.y,.4))+d.normalized()*(1.2+off*L); P,W,E=flick(o,d,L*grow*r.uniform(.9,1.1),ww*w,r,.10+.10*(k%3),ero,.7); I.put(P,W,E,.26,glow,k%2==0,.55 if ero<.4 else .14)
        if cores and k%2==0: Q=back(P[:7],-.6); B.add([q+(rvec(r)*.28 if 0<i<6 else V((0,0,0))) for i,q in enumerate(Q)],[.26*ww*(1-i/6.6)+.02 for i in range(7)],.95)
def drops(r,n,t,al=0,z0=1.):
    """ink drops thrown out: small pointed strokes along their flight"""
    it=[]
    for i in range(n):
        a=r.uniform(-1.4,1.4); d=V((math.sin(a),r.uniform(-.8,.8),math.cos(a)*.9)).normalized(); v=r.uniform(26,64); p=V((T.x,T.y,z0))+d*(4+v*t)-V((0,0,55*t*t)); w=d*v-V((0,0,110*t))
        if p.z<.2: continue
        s=r.uniform(.14,.42); q=w.normalized(); it.append(([p-q*s*r.uniform(2,6),p-q*s,p,p+q*s*.8],[.02,s*.6,s,.05],[0,0,0,0],INK,SHEEN,False))
    if it: strokes('drops',it)
def flakes(r,n,t,spread=1.,size=.45):
    """burnt bits of the after-image: flat scraps, some with a blue glowing edge"""
    v=[];f=[];c=[]
    for i in range(n):
        k=r.randrange(5); p=kp(k).lerp(kp(k+1),r.random()); p=p+V((r.uniform(-1,1)*(2.2+3*t)*spread,r.uniform(-1.5,1.5),-r.uniform(2,9)*t))
        if p.z<.2 or p.z>38: continue
        u=rvec(r); w=u.orthogonal().normalized(); s=size*r.uniform(.4,1.5); m=5; b=len(v); hot=r.random()<.28; pts=[p+(u*math.cos(6.283*j/m)*r.uniform(.5,1.6)+w*math.sin(6.283*j/m)*r.uniform(.3,.8))*s for j in range(m)]
        for g,col in ((0,(.03,.45,2.3) if hot else INK),): v+=pts; c+=[(*col,1)]*m; f+=[tuple(range(b,b+m)),tuple(range(b+m-1,b-1,-1))]
    mesh('flakes',v,f,MATS['solid'],c)
def sparks_on(B,r,n,L,w=.13):
    """blue arcs still running along the black shape"""
    for i in range(n):
        k=r.randrange(5); u=r.uniform(.05,.8); a=kp(k).lerp(kp(k+1),u); b=kp(k).lerp(kp(k+1),min(1,u+L/((kp(k+1)-kp(k)).length))); s=V((r.uniform(-1.8,1.8),-1.4,r.uniform(-.6,.6))); P=jag(a+s,b+s*r.uniform(-.6,1),3,.17,r); m=len(P)-1; B.add(P,[w*math.sin((j+.15)/(m+.3)*math.pi)*r.uniform(.7,1.3)+.01 for j in range(m+1)],.9)
def stand(B,r,n,r0,r1,h,th):
    for k in range(n):
        a=2*math.pi*k/n+r.uniform(-.4,.4); p=V((T.x+math.cos(a)*r0,T.y+math.sin(a)*r0,0)); a2=a+r.uniform(-.7,.7); q=p+V((math.cos(a2),math.sin(a2),0))*r.uniform(.5,1)*(r1-r0); W=[]
        for i in range(8): s=i/7; w=p.lerp(q,s); w.z=math.sin(s*math.pi)**.8*h*r.uniform(.8,1.1); W.append(w+(rvec(r)*.32 if 0<i<7 else V((0,0,0))))
        B.add(W,[th*r.uniform(.8,1.3)*(1-.6*i/7) for i in range(8)],.85)
def inkfloor(sz,al,g):
    decal('splatrim','splat',(T.x,T.y,0),sz*1.05,(.02*g,.32*g,1.7*g,min(1,al*g)),.03,.035); decal('splat','splat',(T.x,T.y,0),sz,(.005,.006,.015,al),0,.05); decal('crk','cracks',(T.x,T.y,0),sz*.95,(.35*g,1.2*g,2.6*g,min(1,g)),0,.07)
def wisp(I,B,h,t,n=3,R=1.15):
    for k in range(n):
        a0=k*2.09+t*8; P=[];W=[];E=[]
        for i in range(9): u=i/8; a=a0+u*3.4; q=R*(1.15-.35*u); P.append(h+V((math.cos(a)*q,math.sin(a)*q*.8,-.9+2.*u+.3*math.sin(a)))); W.append(.34*math.sin((u*.9+.08)*math.pi)); E.append(.55*ss(.5,1,u))
        I.put(P,W,E,.09,1.,k%2==0,.35)
        B.add([p+(CAM-p).normalized()*.35+rvec(B.r)*.12 for p in P[1:8]],[.07*math.sin((i+.5)/7*math.pi) for i in range(7)])
def moment(t,night):
    r=random.Random(9); B=Bolt(17); I=Ink(); hrt=lambda g,s=1.: cards('heart',[(V((T.x,T.y+2.5,5)),(17.*s,15.*s),0,(.05*g,.42*g,1.9*g,.9),None)],'ball')
    if t<-.1:
        h=arm('ra',172 if t<-.3 else 176,4); arm('la',18); wisp(I,B,h,t); cards('hglow',[(h,2.7,0,(.03,.3,1.5,.6),None)],'ball'); light(h+V((0,.3,.6)),260,.5)
        a,b=V((T.x-15,T.y+3,33.)),V((T.x+13,T.y+1,29.))                                  # the brush is set down: a cut across the sky above the target
        if t<-.3: I.put(*seg(a,a.lerp(b,.34),1.0,r,.1,.02,.05,.75,.04),rim=.25,halo=.4)
        else:
            I.put(*seg(a,b,2.5,r,.1,.02,0,.7,.05,11,.25),halo=1.); P=back(jag(a.lerp(b,.12),a.lerp(b,.86),4,.05,B.r),-1.); m=len(P)-1; B.add(P,[.30*math.sin((i+.1)/(m+.2)*math.pi)**.6*r.uniform(.5,1.3)+.01 for i in range(m+1)])
            for q in (.3,.52,.7): B.fork(poly(P,q),V((r.uniform(-.6,.6),-.2,-1)),r.uniform(4,8),.20,1)
            light(V((T.x,T.y,28)),4500,2)
        I.build('sky'); B.build('crack',halo=4,ha=.4); return
    if t<0:
        arm('ra',120,4); arm('la',10); big(I,r,3,.86); I.build('stroke'); crack(B,r,3,.95,.30); P=kp(2).lerp(kp(3),.95)
        for q in range(3): B.fork(P,V((r.uniform(-.7,.5),0,-1)),r.uniform(5,9),.2,1)
        stand(B,r,3,1,3,3,.13); B.build('crack',halo=4,ha=.4); light(V((T.x,T.y,20)),9000,2); return
    arm('ra',78,2); arm('la',-15)
    if t<.1:
        k=0 if t<.02 else 1; hrt(1.); inkfloor(9.5,.95,1.); big(I,r,5,1.,.26+.06*k);
        for i,(dx,dz,L,w) in ((1,(11,-5.,13,.85)),(2,(-11,-4.5,12,.9)),(3,(11,-1.,10,.8)),(4,(-10,2.,8,.65))):       # flying ink forks from the corners
            I.put(*flick(kp(i),V((dx,-2.,dz)),L*(1+.12*k),w*1.5,r,.06,.05*k,.7),rim=.30,halo=.6); B.fork(back([kp(i)],-1.)[0],V((dx,-3.,dz-2)),L*.95,.30,0,.95,2,.05)
        Q=crack(B,r,5,1.,.62-.20*k); splash(I,B,r,.92+.25*k,.22+.05*k,1.,True,.02+.05*k); I.build('stroke');
        for q,az in ((.3,2.8),(.55,.3),(.72,3.4)): B.fork(poly(Q,q),V((math.cos(az),-.4,-.5)),r.uniform(8,12),.26,0,.95,2,.1)
        stand(B,r,7,3,10+2*k,3.6,.20); B.build('crack',halo=2.0,ha=.30); drops(r,46,.03+t)
        cards('heart',[(V((T.x,T.y-2.5,1.4)),(6.0,2.6),0,(1.5,2.1,2.8,1.),None)],'ball'); light(V((T.x,T.y-2,8)),42000,2.5); light(V((T.x,T.y-2,20)),18000,3); return
    if t<.25:
        hrt(.5,.8); inkfloor(10,.95,.7); big(I,r,5,1.,.30,.85,.55); splash(I,B,r,1.18,.36,.95,False,.14,.8); I.build('after'); crack(B,r,5,1.,.34,((.02,.2),(.3,.46),(.58,.98))); sparks_on(B,r,9,6,.16); stand(B,r,6,3,11,3.6,.17); B.build('crack',halo=4,ha=.42); drops(r,40,.2); flakes(r,40,t); light(V((T.x,T.y-2,8)),11000,2.5); return
    if t<.5:
        inkfloor(10,.92,.45); I.sh=.03; big(I,r,5,1.,.42,.8,.30); splash(I,B,r,1.22,.50,.9,False,.22,.7); I.build('after'); sparks_on(B,r,7,5,.15); stand(B,r,5,3,9,3.,.15); B.build('crack',halo=4,ha=.42); flakes(r,110,t); light(V((T.x,T.y-2,6)),3500,2); return
    inkfloor(10,.75,.2); I.sh=.05; big(I,r,5,1.,.66,.6,0); I.build('after'); sparks_on(B,r,2,3,.09); stand(B,r,3,2,6,1.8,.11); B.build('crack',halo=4,ha=.4); flakes(r,120,t,1.3,.36); light(V((T.x,T.y-1,2)),400,1)
if __name__=="__main__": main('B',moment,MOM)
