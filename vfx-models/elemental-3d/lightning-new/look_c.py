# C. Spear ring: six needle bolts strike in a ring one after another, their arcs leap to the middle and one massive faceted bolt answers
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from look_a import dust,rocks
NR=6; RR=6.6; HUB=V((T.x,T.y,8.5)); ANG=[2.62,.52,3.67,-.52,4.71,1.57]          # order of the strikes: jumps from side to side, runs inward
def rim(k,r=RR): a=ANG[k]; return V((T.x+math.cos(a)*r,T.y+math.sin(a)*r,0))
def spear(B,k,w,fade=1.,cut=None):
    """needle bolt: long straight runs with few hard kinks, leaning inward to the ring point"""
    p=rim(k); a=ANG[k]; top=V((T.x+math.cos(a)*(RR+5),T.y+math.sin(a)*(RR+5),44)); P=[top]; r=random.Random(40+k); m=7
    for i in range(1,m): u=i/m; q=top.lerp(p,u+r.uniform(-.05,.05)); P.append(q+V((r.uniform(-1,1),r.uniform(-.8,.8),0))*1.5*(1 if i%2 else -.7))
    P.append(p); R=[w*(.55+.75*i/m)*r.uniform(.85,1.15) for i in range(m+1)]; R[-1]=.02
    if cut: i0,i1=cut; P,R=P[i0:i1+1],R[i0:i1+1]; R[0]*=.1; R[-1]*=.1
    B.add(P,R,fade)
    return p
def leap(B,k,r,upto,w,h=1.,end=HUB):
    """arc that jumps from the ring point up and over to the hub"""
    p=rim(k); Q=[]; m=9
    for i in range(m+1):
        u=i/m*upto; q=p.lerp(end,u); q=q+(p-T).normalized()*math.sin(u*math.pi)*1.8; q.z=end.z*(math.sin(u*math.pi/2)**.75)*h; Q.append(q+(rvec(r)*.55 if 0<i<m else V((0,0,0))))
    B.add(Q,[w*(1.05-.35*i/m)*r.uniform(.75,1.25) if i<m or upto>=1 else .02 for i in range(m+1)]); return Q
def star(B,p,r,n,L,w):
    """small standing claws where a needle hits"""
    for k in range(n): d=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(.5,1.3))).normalized(); B.fork(p,d,L*r.uniform(.6,1.2),w,1,.9,2,-.05)
SP=[(-5.5,1.5,46),(2.7,.6,29.5),(-2.4,.2,24.),(2.0,-.3,14.5),(-.9,0,10.5),(.2,0,0)]; SW=[2.5,2.1,2.2,1.8,1.7,.35]
VN=[]
def answer(B,w=1.,flip=1,cut=None):
    """the massive bolt: hard zigzag with a torn, uneven edge, long needles shooting past every corner, blue veins inside, a point at the foot"""
    P=[V((T.x+x*flip,T.y+y,z)) for x,y,z in SP]; Q=[];R=[]; r=random.Random(3 if flip>0 else 6)
    for i in range(len(P)-1):
        s=jag(P[i],P[i+1],2,.055,r); m=len(s)-1
        for k in range(m): Q.append(s[k]); R.append(lerp(SW[i],SW[i+1],k/m)*w*r.uniform(.62,1.22))
    Q.append(P[-1]); R.append(.05); B.add(Q,R); VN.clear()
    for i in range(1,len(P)-1):
        for a,b,l,s in ((P[i-1],P[i],.62,.42),(P[i+1],P[i],.5,.34),(P[i-1],P[i],.34,.26)):
            d=b-a; L=min(13.,d.length)*l+2.; d=(d.normalized()+rvec(r)*(.10 if s>.4 else .30)).normalized(); o=b-d*1.6; B.add(jag(o,o+d*(L+1.6),2,.05,r),[SW[i]*w*s*x for x in (1.,.8,.5,.26,.01)])
    for k in (-1,1):
        s=[q+(CAM-q).normalized()*(x*1.12+.1)+V((k*x*r.uniform(.1,.55),0,0)) for q,x in zip(Q,R)]
        for a,b in ((0,5),(6,11),(12,17)): a+=(k>0)*2; g=s[a:b+1]; m=len(g)-1; VN.append((g,[.17*w*math.sin((i+.1)/(m+.2)*math.pi)*r.uniform(.6,1.4)+.01 for i in range(m+1)]))
    return Q
def veins(): 
    v=Bolt(1); [v.add(P,R) for P,R in VN]; v.build('vein',halo=0,ha=0,hull=(.0,.0),core=(.03,.24,.85),white=1.)
def coilarcs(B,Q,r,n,rad,w):
    """thin arcs winding once round the big bolt"""
    for k in range(n):
        s0=r.uniform(.05,.6); a0=r.uniform(0,6.28); P=[]
        for i in range(11): u=i/10; q=poly(Q,min(1,s0+u*.34)); a=a0+u*5.2; rr=rad*(1.35-s0-u*.3); P.append(q+V((math.cos(a)*rr,math.sin(a)*rr,0))+rvec(r)*.3)
        B.add(P,[w*math.sin((i+.2)/10.4*math.pi)*r.uniform(.8,1.2)+.01 for i in range(11)],.9)
def plates(lift,tilt,glow,night):
    """seven ground slabs in the middle: lifted, tilted, light in the gaps"""
    r=random.Random(8); v=[];f=[]; top=[]
    decal('gap','ball',(T.x,T.y,0),7.6,(0,0,0,0)); g=[V((T.x+math.cos(a)*5.5,T.y+math.sin(a)*5.5,.06)) for a in [i*math.pi/3 for i in range(6)]]; mesh('gapglow',g,[tuple(range(6))],MATS['solid'],[(.05*glow+.01,.55*glow+.01,2.2*glow+.012,1)]*6)
    for k in range(7):
        c=V((0,0,0)) if k==0 else V((math.cos(k*math.pi/3),math.sin(k*math.pi/3),0))*3.55; z=lift*(1.25 if k==0 else r.uniform(.5,1.05)); ax=V((r.uniform(-1,1),r.uniform(-1,1),0)); m=M.Rotation(tilt*r.uniform(.5,1.1)*(0.3 if k==0 else 1),4,ax if k==0 else V((c.y,-c.x,0))); b=len(v)
        for zz in (-.5,.12):
            for i in range(6): a=i*math.pi/3+math.pi/6; q=V((math.cos(a),math.sin(a),0))*1.93*r.uniform(.95,1.0); q.z=zz; v.append(V((T.x,T.y,0))+c+(m@q)+V((0,0,z)))
        f+=[tuple(range(b+6,b+12))]+[(b+i,b+(i+1)%6,b+6+(i+1)%6,b+6+i) for i in range(6)]
    if 'slab' not in MATS: MATS['slab']=plain('slab',(.17,.135,.11),.9,1.1,(.26,.21,.17))
    mesh('slabs',v,f,MATS['slab'])
def between(B,r,n,h,w):
    """arcs that jump from slab to slab, standing up"""
    for k in range(n):
        a=r.uniform(0,6.28); p=V((T.x+math.cos(a)*r.uniform(1,3),T.y+math.sin(a)*r.uniform(1,3),.4)); a2=a+r.uniform(-1.,1.); q=V((T.x+math.cos(a2)*r.uniform(4.5,7),T.y+math.sin(a2)*r.uniform(4.5,7),.2)); W=[]
        for i in range(8): s=i/7; z=p.lerp(q,s); z.z+=math.sin(s*math.pi)**.8*h*r.uniform(.8,1.15); W.append(z+(rvec(r)*.3 if 0<i<7 else V((0,0,0))))
        B.add(W,[w*r.uniform(.8,1.3)*(1-.5*i/7) for i in range(8)],.9)
def ringmarks(r,ks,g,s=2.6):
    for k in ks: decal(f'mark{k}','cracks',rim(k),s,(.12*g,.8*g,2.3*g,min(1,g)),k*1.1,.07);
def moment(t,night):
    r=random.Random(12); B=Bolt(23); HK=dict(halo=4,ha=.4)
    if t<-.1:
        h=arm('ra',172 if t<-.3 else 176,4); arm('la',18)
        for k in range(6):                                                                     # six needles circle the raised hand: the ring in small
            a=k*math.pi/3+t*7; q=h+V((math.cos(a)*1.25,math.sin(a)*1.0,.1)); d=V((math.cos(a)*.18,math.sin(a)*.18,1.)); s=.95 if t<-.3 else 1.25; j=rvec(r)*.12; B.add([q-d*s*.8,q-d*s*.15+j,q+d*s*.25-j,q+d*s],[.01,.12,.09,.01])
        P=[h+V((math.cos(i*.7)*1.25,math.sin(i*.7)*1.,.1))+rvec(r)*.12 for i in range(10)]; B.add(P,[.05]*10,.7); cards('hglow',[(h,2.6,0,(.03,.3,1.5,.55),None)],'ball'); light(h+V((0,.3,.6)),260,.5)
        if t>-.3:
            p0,p1=spear(B,0,.17,.6,(3,7)),spear(B,1,.42); star(B,p1,r,3,3.2,.17); star(B,p0,r,2,2.4,.13); leap(B,0,r,.42,.2); ringmarks(r,(0,1),1.); cards('hit',[(p1+V((0,-.5,.8)),(2.6,2.6),0,(.6,1.5,2.6,.9),None)],'ball'); light(p1+V((0,-1,2)),6000,1); light(p0+V((0,-1,2)),1500,1)
        B.build('needles',**HK); return
    if t<0:
        arm('ra',120,4); arm('la',10); ringmarks(r,range(6),1.); decal('pool','cracks',T,6.5,(.05,.5,1.9,.55)); it=[]
        for k in range(6):
            p=rim(k); w={5:.46,4:.42,3:.30,2:.2}.get(k,0)
            if w: spear(B,k,w,1. if k>3 else .8,None if k>3 else ((1,7) if k==3 else (4,7)))
            star(B,p,r,1,2.6,.15); leap(B,k,r,(1.,1.,.96,.85,.62,.55)[k],.24); it.append((p+V((0,-.4,.6)),(2.2,2.),0,(.5,1.4,2.6,.75),None))
        cards('hit',it,'ball'); plates(.05,.02,.7,night); cards('hub',[(HUB,(2.6,2.6),0,(.7,1.5,2.7,.95),None),(HUB,(5.5,5.5),0,(.04,.4,1.9,.6),None)],'ball'); B.build('ring',**HK); light(HUB,14000,1.5); return
    arm('ra',78,2); arm('la',-15)
    if t<.1:
        k=0 if t<.02 else 1; decal('pool','ball',T,1,(0,0,0,0)); mesh('floorglow',[V((T.x+x*16,T.y+y*16,.04)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],MATS['ball'],[(.04,.34,1.5,.75)]*4,[(-1,-1),(1,-1),(1,1),(-1,1)]); ringmarks(r,range(6),1.); plates(.55+.75*k,.16+.12*k,1.2,night)
        cards('back',[(V((T.x,T.y+3,7)),(12.,13.),0,(.05,.42,1.9,.8),None)],'ball'); Q=answer(B,1.-.12*k,1 if k==0 else -1)
        for q in range(6): leap(B,q,r,1.,.34-.10*k,1.,V((T.x,T.y-.5,(5.2,9.,6.4,10.5,4.6,7.6)[q]+1.5*k))); [B.fork(rim(q),(rim(q)-T).normalized()*x+V((r.uniform(-.4,.4),r.uniform(-.3,.3),z)),(7.,8.5)[k]*r.uniform(.8,1.15)*l,.36,1,.95,3,-.02) for x,z,l in ((.75,1.,1.),(1.,.35,.8),(.2,1.1,.75))]
        for s,az,L in (((.30,.1,15),(.42,3.2,16),(.66,.1,12)) if k==0 else ((.30,3.0,15),(.55,3.3,10))): B.fork(poly(Q,s),V((math.cos(az),-.3,-.75)),L*1.15,.52,0,.95,3,.2)
        coilarcs(B,Q,r,1+k,3.8,.16)
        if k:                                                                               # return stroke: runs back up, forks point to the sky
            U=jag(V((T.x+.6,T.y-1,3)),V((T.x+5,T.y,46)),4,.07,r); B.add(U,[.62*(1-.55*i/16) for i in range(17)])
            for s,x in ((.2,1),(.34,-1),(.5,1)): B.fork(poly(U,s),V((x,-.2,1.0)),r.uniform(8,11),.32,0,.95,2,-.1)
        between(B,r,4,2.6,.18); B.build('answer',halo=3.2,ha=.34); veins()
        cards('heart',[(V((T.x,T.y-2.6,1.6)),(6.4,2.8),0,(1.5,2.1,2.8,1.),None),(HUB+V((0,-2.5,2.*k)),(3.4,3.4),0,(1.3,1.9,2.7,.8),None)],'ball'); light(V((T.x,T.y-2,8)),42000,2.5); light(V((T.x,T.y-2,20)),20000,3); rocks(t+.03,5,14); return
    if t<.25:
        ringmarks(r,range(6),.8); decal('pool','cracks',T,8.5,(.06,.6,2.,.9)); plates(1.0,.24,1.,night); U=jag(V((T.x+.4,T.y-1,3)),V((T.x+4.4,T.y,46)),4,.07,r); n=len(U)-1; R=[.40*r.uniform(.6,1.2) for _ in U]
        for a,b in ((2,9),(10,16)): B.add(U[a:b+1],[x*math.sin((i+.2)/(b-a+.4)*math.pi)**.6 for i,x in enumerate(R[a:b+1])],.95)
        Q=answer(Bolt(1),1.,-1); coilarcs(B,Q,r,4,2.6,.17)
        for q in (0,2,3,5): leap(B,q,r,1.,.20,.8,HUB+V((0,0,-1.5)))
        for q in range(6): star(B,rim(q),r,1,3.4,.16)
        between(B,r,6,2.6,.17); B.build('after',**HK); cards('hub',[(HUB+V((0,0,-1.5)),(5,5),0,(.04,.4,1.9,.6),None)],'ball'); light(V((T.x,T.y-2,7)),11000,2.5); rocks(t,5,14); dust(5,8.6,2.8,.8,.5,.4,night); return
    if t<.5:
        ringmarks(r,range(6),.5); decal('pool','cracks',T,8.5,(.05,.5,1.8,.7)); plates(.42,.11,.7,night)
        for q in (0,4): leap(B,q,r,1.,.14,.42,V((T.x,T.y,6)))
        for q in (1,3,5): star(B,rim(q),r,1,2.6,.13)
        between(B,r,7,2.8,.16); B.build('rest',**HK); light(V((T.x,T.y-1,3)),3500,2); rocks(t,5,14); dust(5,9.8,3.6,1.2,.5,.1,night); return
    ringmarks(r,(1,3,4),.3); decal('pool','cracks',T,8.5,(.03,.3,1.1,.4)); plates(.02,.02,.22,night); between(B,r,3,1.6,.11); B.build('rest',**HK); light(V((T.x,T.y-1,2)),500,1); dust(5,11,4.6,1.9,.28,0,night)
if __name__=="__main__": main('C',moment,MOM)
