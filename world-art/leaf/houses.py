from lib import *
UPZ=V((0,0,1))
def shell(k,x0,x1,y0,y1,z,h,holes={},back=False,studs=True,mat='plaster',base=1,top=1,brace=True,skip=''):
    """4 plaster walls + timber frame. holes: side F/R/B/L -> list of (u0,u1,z0,z1) (z absolute). returns side -> (p,d,n,width)"""
    S={'F':((x0,y0),0,x1-x0),'R':((x1,y0),90,y1-y0),'B':((x1,y1),180,x1-x0),'L':((x0,y1),270,y1-y0)}; out={}
    for s,(p,a,w) in S.items():
        if s in skip: continue
        P,d,n=k.wall(mat,p,a,w,z,h,holes.get(s,()),back=back,base=base,top=top); out[s]=(P,d,n,w)
        if studs:
            k.beam('timber',P+n*.1+V((0,0,z+h-.35)),P+d*w+n*.1+V((0,0,z+h-.35)),.5,.75,.07)
            k.beam('timber',P+n*.08+V((0,0,z+.3)),P+d*w+n*.08+V((0,0,z+.3)),.45,.6,.07) if not any(o[2]<=z+.01 for o in holes.get(s,())) else None
            N=max(1,round(w/7))
            for i in range(1,N):
                u=w*i/N; hs=[o for o in holes.get(s,()) if o[0]-.7<u<o[1]+.7]
                segs=[(z+.6,z+h-.6)]
                for o in hs: segs=[q for a_,b_ in segs for q in((a_,min(b_,o[2]-.4)),(max(a_,o[3]+.4),b_)) if q[1]-q[0]>.8]
                for a_,b_ in segs: k.beam('timber',P+d*u+n*.05+V((0,0,a_)),P+d*u+n*.05+V((0,0,b_)),.5,.36,.05)
    if studs:
        for x in(x0,x1):
            for y in(y0,y1): k.beam('timber',(x,y,z),(x,y,z+h),.9,.9,.1)
    return out
def footing(k,x0,x1,y0,y1,h=1.0,o=.45,gapF=None):
    for a,b,c,d in((x0-o,x1+o,y0-o,y0+.4),(x0-o,x1+o,y1-.4,y1+o),(x0-o,x0+.4,y0+.4,y1-.4),(x1-.4,x1+o,y0+.4,y1-.4)):
        if gapF and c==y0-o:
            k.box('stone',((a+gapF[0])/2,(c+d)/2,h/2-.75),(gapF[0]-a,d-c,h+1.5),bev=.12); k.box('stone',((b+gapF[1])/2,(c+d)/2,h/2-.75),(b-gapF[1],d-c,h+1.5),bev=.12); continue
        k.box('stone',((a+b)/2,(c+d)/2,h/2-.75),(b-a,d-c,h+1.5),bev=.12)
def pent(k,x0,x1,yw,z,out,drop,posts=0,zg=0,flare=.25):
    """lean-to tiled roof on a front wall (y=yw) sloping down to -Y"""
    k.slope((x0,yw-out,z-drop),(x0,yw+.1,z),(1,0,0),x1-x0,flare,.35); k.beam('timber',(x0+.3,yw-out+.9,z-drop-.35),(x1-.3,yw-out+.9,z-drop-.35),.45,.5)
    N=max(1,round((x1-x0)/3))
    for i in range(N+1): x=x0+.6+(x1-x0-1.2)*i/N; k.beam('timber',(x,yw,z-.75),(x,yw-out+.3,z-drop-.55),.26,.34,0,.7)
    for i in range(posts):
        x=x0+.9+(x1-x0-1.8)*i/max(1,posts-1); k.beam('timber',(x,yw-out+.9,zg),(x,yw-out+.9,z-drop-.5),.75,.75,.1); k.box('stone',(x,yw-out+.9,zg+.2),(1.35,1.35,.7),bev=.12)
    if not posts:
        for x in(x0+.9,x1-.9): k.beam('timber',(x,yw-.1,z-drop-2.4),(x,yw-out+.9,z-drop-.5),.36,.36)
def pipe(k,pts,r=.3): k.tube('iron',pts,r,8)
def tank(k,x,y,z,r=2.6,h=6):
    for i in range(4): a=math.pi/4+i*math.pi/2; k.beam('iron',(x+r*.7*math.cos(a),y+r*.7*math.sin(a),z),(x+r*.7*math.cos(a),y+r*.7*math.sin(a),z+1.6),.4,.4,0)
    k.ring('foil',[(0,z+1.4),(r*.8,z+1.45),(r,z+2.1),(r,z+h),(r*.82,z+h+.9),(r*.45,z+h+1.3),(r*.45,z+h+1.7),(0,z+h+1.75)],18,(x,y),1,[.5,.6,.9,1,1,1,.9,.9])
    for q in(2.4,h-.4): k.ring('iron',[(r,z+q),(r+.12,z+q+.02),(r+.12,z+q+.4),(r,z+q+.42)],18,(x,y),1)
def townhouse():
    k=Kit('townhouse'); w,d=26,20; x0,x1,y0,y1=-13,13,-10,10; h=10.5
    footing(k,x0,x1,y0,y1); f={'F':[(4,9.2,1,9),(14.5,18,3.8,7.8),(20,23.5,3.8,7.8)],'R':[(8,11.5,3.8,7.8)],'L':[(8,11.5,3.8,7.8)],'B':[(5,8.5,3.8,7.8),(17,20.5,3.8,7.8)]}
    s=shell(k,x0,x1,y0,y1,1,h,f); P,D,n,_=s['F']; k.door(P,D,n,6.6,1,5.2,8)
    for S,L in f.items():
        for o in L:
            if o[2]>1.1: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if S=='F' else 'pane')
    z=1+h; j=1.3
    k.box('timber',(0,-j/2,z+.35),(w+.6,d+j,.7),grain=(1,0,0),col=.8)
    k.box('trim',(0,y0-j-.08,z+.35),(w+1,.35,1.0),bev=.08); [k.box('trim',(x,-j/2,z+.35),(.35,d+j+.4,1.0),bev=.08) for x in(x0-.35,x1+.35)]; k.box('trim',(0,y1+.1,z+.35),(w+1,.35,1.0),bev=.08)
    for i in range(9): k.beam('timber',(x0+.8+(w-1.6)*i/8,y0+.4,z-.3),(x0+.8+(w-1.6)*i/8,y0-j-.6,z-.3),.5,.6,.06)
    z+=.7; h2=9.5; f={'F':[(3,6.5,z+2.6,z+6.8),(9.6,16.4,z+.1,z+7.4),(19.5,23,z+2.6,z+6.8)],'R':[(4,7.5,z+2.6,z+6.6),(14,17.5,z+2.6,z+6.6)],'L':[(9,12.5,z+2.6,z+6.6)],'B':[(5,8.5,z+2.6,z+6.6),(17,20.5,z+2.6,z+6.6)]}
    s=shell(k,x0,x1,y0-j,y1,z,h2,f)
    for S,L in f.items():
        for i,o in enumerate(L):
            bal=S=='F' and i==1
            if bal: k.door(*s[S][:3],13,z,6.2,7.2,step=False)
            else: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'pane',shut=S in'FR')
    yb=y0-j; k.box('timber',(0,yb-1.7,z-.2),(13,3.4,.35),grain=(0,1,0)); k.box('trim',(0,yb-3.4,z-.3),(13.4,.4,.7),bev=.07)
    for x in(-6,0,6): k.beam('timber',(x,yb+.2,z-3),(x,yb-3.1,z-.5),.45,.5); k.beam('timber',(x,yb,z-.6),(x,yb-3.5,z-.6),.4,.5)
    k.rail((-6.4,yb-3.2),(6.4,yb-3.2),z,2.9); k.rail((-6.4,yb-3.2),(-6.4,yb),z,2.9); k.rail((6.4,yb-3.2),(6.4,yb),z,2.9)
    k.gable(x0,x1,yb,y1,z+h2,8.2,3,2); pipe(k,[(x1+.7,y1-2,.2),(x1+.7,y1-2,z+h2-2),(x1+.7,y1-2.5,z+h2-1)]); return k
def drum(name='drum',R=12,flip=False):
    k=Kit(name); T1=22; F=(.4,1.8); seg=32
    def drumwall(r,z0,z1,dr=.35):
        pf=[(r+dr,z0),(r+dr*.6,z0+1.8),(r+.05,z1-1.6),(r,z1)]; k.ring('plaster',pf,seg if r>7 else 24,(0,0),max(1,round(2*math.pi*r/22)),[.72,1,1,.68])
    def band(r,z,h=.9): k.ring('trim',[(r,z),(r+.38,z+.06),(r+.38,z+h-.06),(r,z+h)],seg if r>7 else 24,(0,0),max(1,round(2*math.pi*r/8)),[.6,.95,1,.9])
    def slit(r,z,a,w=2.0,h=4,round_=False,warm=False):
        a=math.radians(a); n=V((math.cos(a),math.sin(a),0)); d=V((-n.y,n.x,0)); p=n*(r+.12)
        if round_:
            c=p+UPZ*z; pts=[c+(d*math.cos(t)+UPZ*math.sin(t))*w for t in[2*math.pi*i/16 for i in range(17)]]; k.tube('timber',pts,.34,6,1,False,4)
            for i in range(16): k.poly('paper',[c+n*.02,pts[i]+n*.02,pts[i+1]+n*.02],[(0,0)]*3,.95)
            k.beam('timber',c-d*w+n*.1,c+d*w+n*.1,.2,.2,0); k.beam('timber',c-UPZ*w+n*.1,c+UPZ*w+n*.1,.2,.2,0); return
        A=math.atan2(d.y,d.x); RM=Matrix.Rotation(A,3,'Z'); C=lambda x,o,zz:p+d*x+n*o+UPZ*zz
        k.box('paper' if warm else 'pane',C(0,.1,z+h/2),(w,.12,h),RM)
        for s in(-1,1): k.box('timber',C(s*(w/2+.18),.15,z+h/2),(.4,.6,h),RM,.05)
        k.box('timber',C(0,.2,z+h+.15),(w+1.1,.75,.4),RM,.06); k.box('timber',C(0,.25,z-.15),(w+1.3,.95,.35),RM,.06); k.box('timber',C(0,.2,z+h*.5),(w,.14,.16),RM); k.box('timber',C(0,.2,z+h*.5),(.16,.14,h),RM)
        for s in(-1,1): k.box('trim',C(s*(w/2+.38+w*.27),.16,z+h/2),(w*.5,.2,h),RM,.03,grain=(0,0,1))
    k.ring('stone',[(R+.9,-1.5),(R+.9,1.2),(R+.5,1.7),(R,1.75)],seg,(0,0),None,[.7,.95,1,1]); drumwall(R,1.7,T1)
    for z in(7.6,14.4): band(R+.05,z)
    n0=-90
    d=V((1,0,0)); n=V((0,-1,0)); k.door(V((0,-R-.35,0)),d,n,0,1,5,8,'plank'); k.box('timber',(0,-R+.4,5),(6.6,1.6,8.4),grain=(0,0,1),col=.6)
    pent(k,-4.6,4.6,-R-.1,12.4,3.8,1.5)
    for a in(-140,-40,20,90,160): slit(R,16.2,a,warm=a==-40)
    for a in(-25,60,125,205): slit(R,9.4,a)
    slit(R,17.8,-90,1.9,round_=True)
    k.cone((0,0),T1-.6,R+2.6,8.2,4.6,seg=28)
    z=T1+3.6; drumwall(8,z,z+8.6,.2); band(8.05,z+.6); band(8.02,z+7.2,.7)
    for a in(-90,-30,30,90,150,210): slit(8,z+2.4,a,1.8,3.6)
    k.cone((0,0),z+8.4,10.4,4.4,3.6,seg=24); z2=z+11.6; drumwall(4.2,z2,z2+5,.1)
    for a in(-90,0,90,180): slit(4.2,z2+1.1,a,1.3,2.5)
    k.cone((0,0),z2+4.8,6.2,.25,6.2,seg=20); k.tube('iron',[(0,0,z2+10.6),(0,0,z2+13)],[.35,.08],8); k.disc('iron',(0,0,z2+11.6),(0,0,1),.55,.3,10)
    a=math.radians(-62); q=lambda r,z:(r*math.cos(a),r*math.sin(a),z); pipe(k,[q(R+.9,0),q(R+.9,T1-1.2),q(R+1.6,T1-.6)]); [k.box('iron',q(R+.6,zz),(1,1,.35)) for zz in(4,11,18)]
    return k
def shop():
    k=Kit('shop'); w,d=24,18; x0,x1,y0,y1=-12,12,-9,9; h=10.5
    footing(k,x0,x1,y0,y1); f={'F':[(2,15,4.2,9.2),(17.2,22,1,9)],'R':[(7,10.5,4,7.8)],'L':[(7,10.5,4,7.8)],'B':[(10,14,4,7.8)]}
    s=shell(k,x0,x1,y0,y1,1,h,f); P,D,n,_=s['F']; k.door(P,D,n,19.6,1,4.8,8)
    for S in'RLB': o=f[S][0]; k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2])
    # open counter: recessed box with shelves of goods
    y=y0; k.box('timber',(-3.5,y-.5,4.0),(13.8,2.6,.45),bev=.08,grain=(1,0,0)); k.box('trim',(-3.5,y-.25,2.4),(13.4,.3,2.9),grain=(0,0,1))
    k.quad('timber',[(-10,y+3.6,4),(3,y+3.6,4),(3,y+3.6,9.3),(-10,y+3.6,9.3)],[.5,.5,.35,.35]); k.quad('timber',[(-10,y+.6,9.25),(-10,y+3.6,9.25),(3,y+3.6,9.25),(3,y+.6,9.25)],.4)
    k.quad('timber',[(-10,y,4.1),(-10,y+3.6,4.1),(-10,y+3.6,9.3),(-10,y,9.3)][::-1],.5); k.quad('timber',[(3,y,4.1),(3,y+3.6,4.1),(3,y+3.6,9.3),(3,y,9.3)],.5); k.quad('timber',[(-10,y,4.2),(3,y,4.2),(3,y+3.6,4.2),(-10,y+3.6,4.2)],.7)
    for z in(5.9,7.6): k.box('timber',(-3.5,y+3,z),(12.8,1.1,.18),col=.8)
    for i in range(22):
        z=(4.25,5.99,7.69)[i%3]; x=U(-9.4,2.4); r=U(.28,.5); H=U(.6,1.25); k.ring('foil' if i%2 else 'paper',[(r*.7,z),(r,z+H*.4),(r*.8,z+H*.8),(r*.4,z+H),(0,z+H)],8,(x,y+(3 if z>5 else U(1,2.6))),1,[.5,.7,.75,.7,.6])
    for x in(-10.2,3.2): k.box('timber',(x,y-.1,6.7),(.6,.8,5.4),bev=.07)
    k.box('timber',(-3.5,y-.1,9.5),(14.4,.9,.7),bev=.08)
    pent(k,x0-.8,x1+.8,y0-.1,12.3,5.2,1.9,4,0); z=1+h
    k.box('trim',(0,y0-.2,z+1.1),(w+.8,.4,.9),bev=.08)
    f2={'F':[(4,8,z+2.4,z+5.4),(16,20,z+2.4,z+5.4)]}; s=shell(k,x0,x1,y0,y1,z,6.5,f2)
    for o in f2['F']: k.window(*s['F'][:3],(o[0]+o[1])/2,o[2],4,3,'paper',shut=True)
    k.gable(x0,x1,y0,y1,z+6.5,7.2,2.8,1.8); return k
def home():
    k=Kit('home'); x0,x1,y0,y1=-11,11,-8,8; h=9.6
    footing(k,x0,x1,y0,y1,.9); f={'F':[(8.4,13.6,.9,8.7),(2.4,6,3.6,7.4),(16,19.6,3.6,7.4)],'R':[(6,10,3.6,7.4)],'L':[(6,10,3.6,7.4)],'B':[(9,13,3.6,7.4)]}
    s=shell(k,x0,x1,y0,y1,.9,h,f); k.door(*s['F'][:3],11,.9,5.2,7.8)
    for S,L in f.items():
        for o in L:
            if o[2]>1.5: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if o[0]<3 else 'pane',shut=S=='F')
    k.box('timber',(0,y0-2.4,.75),(22,4.4,.4),grain=(0,1,0)); [k.box('stone',(x,y0-4.0,.2),(1,1,.9),bev=.1) for x in(-10,-3.5,3.5,10)]; k.box('stone',(0,y0-5.6,.2),(5,1.8,.55),bev=.12)
    pent(k,x0-.8,x1+.8,y0,9.6,5.2,1.6,4,.9); k.gable(x0,x1,y0,y1,.9+h,7.0,2.4,1.8); return k
def block():
    """long flat-roofed two-storey building, walkable roof"""
    k=Kit('block'); x0,x1,y0,y1=-20,20,-12,12; h=10.5
    footing(k,x0,x1,y0,y1); f={'F':[(4,8,3.8,7.8),(10,14,3.8,7.8),(17.4,22.6,1,9),(26,30,3.8,7.8),(32,36,3.8,7.8)],'B':[(6,10,3.8,7.8),(18,22,3.8,7.8),(30,34,3.8,7.8)],'R':[(10,14,3.8,7.8)],'L':[(10,14,3.8,7.8)]}
    s=shell(k,x0,x1,y0,y1,1,h,f,studs=False); k.door(*s['F'][:3],20,1,5.2,8,'plank')
    z=1+h; g={S:[(a,b,z+2.6,z+6.6) for a,b,c,e in L if b-a<5]+([(18,22,z+2.6,z+6.6)] if S=='F' else []) for S,L in f.items()}
    for S,L in f.items():
        for i,o in enumerate(L):
            if o[2]>1.1: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if i%3==1 else 'pane')
    s=shell(k,x0,x1,y0,y1,z,9.5,g,studs=False)
    for S,L in g.items():
        for i,o in enumerate(L): k.window(*s[S][:3],(o[0]+o[1])/2,o[2],4,4,'pane' if i%2 else 'paper',shut=S!='B')
    for x in(x0,x1):
        for y in(y0,y1): k.beam('plaster',(x,y,1),(x,y,z+9.5),2,2,.12,.95)
    for zz,H,o in((z-.4,1.0,.3),(z+9.1,1.1,.5)):
        for a,b in(((x0-1,y0-1.05-o+.3),(x1+1,y0-1.05-o+.3)),((x0-1,y1+1.05+o-.3),(x1+1,y1+1.05+o-.3)),((x0-1.05-o+.3,y0-1),(x0-1.05-o+.3,y1+1)),((x1+1.05+o-.3,y0-1),(x1+1.05+o-.3,y1+1))): k.beam('trim',(*a,zz+H/2),(*b,zz+H/2),H if False else .9+o*1.2,H,.08)
    zr=z+10.1; k.box('dirt',(0,0,zr-.3),(x1-x0+2.4,y1-y0+2.4,.6),col=.8)
    for a,b in(((x0-1,y0-1),(x1+1,y0-1)),((x1+1,y0-1),(x1+1,y1+1)),((x1+1,y1+1),(x0-1,y1+1)),((x0-1,y1-5),(x0-1,y0-1))): k.rail(a,b,zr,3.1,3.2,'iron')
    tank(k,12,6,zr,3,7); tank(k,17,6.5,zr,2,5); tank(k,-4,7.5,zr,2.2,5.4)
    k.box('plaster',(-13,5,zr+4),(9,8,8),col=.95); k.box('trim',(-13,5,zr+8.3),(10.4,9.4,.9),bev=.1); k.door(V((-17.5,.55,0)),V((1,0,0)),V((0,-1,0)),4.5,zr,4,7,'plank',False)
    # outside stair on the left side up to the roof, two flights
    xs=x0-3.6; zt=zr; n=28; ya,yb=y0-13,y1-2
    for i in range(n): t=(i+.5)/n; k.box('timber',(xs,ya+(yb-ya)*t,zt*(i+1)/n-.12),(4,(yb-ya)/n+.25,.24),grain=(1,0,0))
    for sx in(-1.9,1.9): k.beam('timber',(xs+sx,ya,.2),(xs+sx,yb,zt-.5),.35,1.1,.05);
    k.beam('timber',(xs-1.9,ya,3.2),(xs-1.9,yb,zt+3),.3,.3); [k.beam('timber',(xs-1.9,ya+(yb-ya)*t,zt*t),(xs-1.9,ya+(yb-ya)*t,zt*t+3.1),.25,.25) for t in(.02,.18,.34,.5,.66,.82,.98)]
    [k.beam('timber',(xs+sx,ya+(yb-ya)*t,-1),(xs+sx,ya+(yb-ya)*t,zt*t-.6),.6,.6) for t in(.35,.65,.97) for sx in(-1.7,1.7)]
    k.box('timber',(xs+.6,yb+1.7,zt-.2),(5.4,3.6,.4),grain=(1,0,0)); k.rail((xs-1.9,yb),(xs-1.9,yb+3.4),zt,3.1,1.6); k.rail((xs-1.9,yb+3.4),(x0-1,yb+3.4),zt,3.1,1.6)
    pent(k,-6,6,y0-.1,11,4.4,1.4,2); pipe(k,[(x1-3,y0-1.4,.2),(x1-3,y0-1.4,z+8.4)]); pipe(k,[(x1-4,y0-1.35,6),(x1-4,y0-1.35,z+8.4)],.2); return k
def mission():
    """mission office: open hall you can walk into"""
    k=Kit('mission'); x0,x1,y0,y1=-22,22,-14,14; h=13
    footing(k,x0,x1,y0,y1,1,.45,None); f={'F':[(17,27,1,10.5),(4,9,4,9),(35,40,4,9)],'R':[(6,11,4,9),(17,22,4,9)],'L':[(6,11,4,9),(17,22,4,9)],'B':[(8,13,5,9),(31,36,5,9)]}
    s=shell(k,x0,x1,y0,y1,1,h,f,back=True)
    for S,L in f.items():
        for o in L:
            if o[2]>1.5: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],5,o[3]-o[2],'paper',shut=S=='F',bars=3,cross=2)
    P,D,n,_=s['F']
    for x in(-5.4,5.4): k.beam('timber',(x,y0,1),(x,y0,10.8),1,1.2,.1)
    k.beam('timber',(-6.6,y0-.1,11.1),(6.6,y0-.1,11.1),1.3,1.2,.1); k.box('timber',(0,0,.85),(43.6,27.6,.4),grain=(0,1,0)); k.quad('timber',[(-22,-14,13.7),(-22,14,13.7),(22,14,13.7),(22,-14,13.7)],.55,grain=(1,0,0))
    for x in(-14,0,14): k.beam('timber',(x,-13.6,13.1),(x,13.6,13.1),.8,1,.08,.8)
    for x in(-9,9):
        for y in(-3,): k.beam('timber',(x,y,1),(x,y,13),1,1,.12)
    # counter, scroll shelves, board
    k.box('timber',(0,4,2.9),(24,1.6,3.8),grain=(0,0,1),bev=.08); k.box('trim',(0,3.8,4.95),(25,2.6,.35),bev=.08)
    for x in(-9,-3,3,9):
        k.box('timber',(x,13,6),(5.6,1.8,9.6),col=.5)
        for z in(2.2,4.2,6.2,8.2,10.2): k.box('timber',(x,12.3,z),(5.4,1.4,.22),col=.9)
        for i in range(26): zz=(2.31,4.31,6.31,8.31)[i%4]; xx=x+U(-2.4,2.4); r=U(.2,.3); k.disc('paper',(xx,12.2,zz+r+(r*1.7 if i%5==0 else 0)),(0,1,0),r,1.5,6,U(.6,1));
    for x in(-17,17): k.box('timber',(x,2,3.1),(5,3,.3),bev=.05); [k.beam('timber',(x+a,2+b,1),(x+a,2+b,3),.35,.35,0) for a in(-2,2) for b in(-1,1)]; [k.box('timber',(x,2+b,2.2),(5,1.1,.25),bev=.04) for b in(-3,3)]; [k.beam('timber',(x+a,2+b,1),(x+a,2+b,2.1),.3,.8,0) for a in(-2,2) for b in(-3,3)]
    pent(k,x0-1.5,x1+1.5,y0,13.4,8,2.6,4,1); k.box('timber',(0,y0-4,.75),(46,7.6,.5),grain=(0,1,0)); [k.box('stone',(0,y0-8.4-i*1.2,.62-i*.42),(14,1.3,.5 if i else .8),bev=.1) for i in range(2)]
    k.rail((-22.4,y0-7.4),(-7.4,y0-7.4),1,2.8,1.5); k.rail((7.4,y0-7.4),(22.4,y0-7.4),1,2.8,1.5)
    z=14; k.box('trim',(0,-.2,z+.4),(45.4,29.4,.9),bev=.1); z+=.8; X=15; yf,yb_=-10,10
    # low hip skirt round the upper storey
    k.slope((x0-2,y0-2.4,z+.4),(x0-2,yf,z+3.6),(1,0,0),48,.3); k.slope((x1+2,y1+2.4,z+.4),(x1+2,yb_,z+3.6),(-1,0,0),48,.3)
    for sx in(-1,1): T=TILE['plaster']; q=[(sx*22,-14,z),(sx*22,14,z),(sx*22,10,z+3.6),(sx*22,-10,z+3.6)]; q=q if sx>0 else q[::-1]; k.poly('plaster',q,[(p[1]/T,p[2]/T) for p in q],.85); k.quad('timber',[(sx*X,-10,z+3.5),(sx*22,-10,z+3.5),(sx*22,10,z+3.5),(sx*X,10,z+3.5)][::sx],.8,grain=(1,0,0)); k.rail((sx*21.4,-9.6),(sx*21.4,9.6),z+3.5,2.8)
    z+=3.4; f={'F':[(3,8,z+2,z+6),(12.5,17.5,z+2,z+6),(22,27,z+2,z+6)],'B':[(5,10,z+2,z+6),(20,25,z+2,z+6)]}; s=shell(k,-X,X,yf,yb_,z,9,f)
    for S,L in f.items():
        for o in L: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],5,4,'paper',shut=True,bars=3)
    k.gable(-X,X,yf,yb_,z+9,8.6,3.2,2.4); return k
def academy():
    """long teaching hall with a drum stair tower in the middle; hall is open"""
    k=Kit('academy'); x0,x1,y0,y1=-42,42,-15,15; h=13
    footing(k,x0,x1,y0,y1); W_=[(5,10),(14,19),(23,28)]; W2=[(84-b,84-a) for a,b in W_][::-1]
    f={'F':[(36.5,47.5,1,11)]+[(a,b,4,9.4) for a,b in W_+W2],'B':[(a,b,4.5,9) for a,b in W_+W2],'R':[(7,12,4,9.4),(18,23,4,9.4)],'L':[(7,12,4,9.4),(18,23,4,9.4)]}
    s=shell(k,x0,x1,y0,y1,1,h,f,back=True)
    for S,L in f.items():
        for i,o in enumerate(L):
            if o[2]>1.5: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],5,o[3]-o[2],'paper',bars=3,cross=2)
    for x in(-6,6): k.beam('timber',(x,y0,1),(x,y0,11.2),1.1,1.3,.1)
    k.beam('timber',(-7,y0-.1,11.6),(7,y0-.1,11.6),1.3,1.3,.1); k.box('timber',(0,0,.85),(83.6,29.6,.4),grain=(1,0,0)); k.quad('timber',[(x0,y0,13.8),(x0,y1,13.8),(x1,y1,13.8),(x1,y0,13.8)],.55,grain=(1,0,0))
    for x in range(-36,37,12): k.beam('timber',(x,y0+.3,13.2),(x,y1-.3,13.2),.8,1,.08,.8);
    for x in(-24,-12,12,24): k.beam('timber',(x,0,1),(x,0,13),1,1,.12)
    for sx in(-1,1):   # classroom: low desks, slate, lectern
        for i in range(3):
            for j in(-7,0,7): k.box('timber',(sx*(17+i*7),j-1,2.3),(1.8,4.6,.25),bev=.05); [k.beam('timber',(sx*(17+i*7),j-1+b,1),(sx*(17+i*7),j-1+b,2.2),1.4,.3,0) for b in(-1.9,1.9)]
        k.box('pane',(sx*41.3,0,6.4),(.3,13,5)); k.box('timber',(sx*41.2,0,3.7),(.7,13.8,.4),bev=.05); k.box('timber',(sx*41.2,0,9.1),(.6,13.8,.4),bev=.05); k.box('timber',(sx*37.6,-5.5,2.9),(1.8,2.4,3.8),bev=.08)
    pent(k,x0-1,-8.5,y0,13.2,6.6,2.2,5,1); pent(k,8.5,x1+1,y0,13.2,6.6,2.2,5,1); k.box('timber',(0,y0-3.2,.75),(85,6.2,.5),grain=(0,1,0)); [k.box('stone',(0,y0-7-i*1.3,.62-i*.42),(18,1.4,.5 if i else .8),bev=.1) for i in range(2)]
    # entrance gable
    k.slope((-9.5,y0+1,12.6),(0,y0+1,17.6),(0,-1,0),10,.3); k.slope((9.5,y0-9,12.6),(0,y0-9,17.6),(0,1,0),10,.3); k.ridge((0,y0-9,17.8),(0,y0+1,17.8))
    k.poly('plaster',[V((-7.4,y0-7.6,13)),V((7.4,y0-7.6,13)),V((0,y0-7.6,17))],[(0,0),(.7,0),(.35,.2)],.95); k.beam('timber',(-8,y0-7.6,12.8),(8,y0-7.6,12.8),1,1.1,.1); k.beam('timber',(0,y0-7.7,13),(0,y0-7.7,16.8),.6,.5)
    for x in(-7,7): k.beam('timber',(x,y0-7.6,0),(x,y0-7.6,12.4),1.2,1.2,.14); k.box('stone',(x,y0-7.6,.6),(2.2,2.2,1.6),bev=.16)
    z=14; k.box('trim',(0,0,z+.4),(85.4,31.4,.9),bev=.1); z+=.8; g={S:[(a,b,z+2.4,z+6.8) for a,b,c,e in L if b-a<6] for S,L in f.items()}
    s=shell(k,x0,x1,y0,y1,z,9.6,g)
    for S,L in g.items():
        for i,o in enumerate(L): k.window(*s[S][:3],(o[0]+o[1])/2,o[2],5,4.4,'pane' if i%3 else 'paper',shut=S=='F',bars=3)
    zr=z+9.6; k.gable(x0,x1,y0,y1,zr,10,3.2,2.4)
    # drum over the middle
    R=11; k.ring('plaster',[(R,zr),(R,zr+16)],32,(0,0),3,[.8,.7])
    for q in(9,14.6): k.ring('trim',[(R,zr+q),(R+.4,zr+q+.05),(R+.4,zr+q+.95),(R,zr+q+1)],32,(0,0),9,[.6,1,1,.9])
    for i in range(8):
        a=math.radians(-90+45*i); n=V((math.cos(a),math.sin(a),0)); d=V((-n.y,n.x,0)); RM=Matrix.Rotation(math.atan2(d.y,d.x),3,'Z'); C=lambda x,o,q:n*(R+o)+d*x+UPZ*q
        k.box('paper',C(0,.1,zr+11.9),(3.6,.14,3.6),RM); [k.box('timber',C(x,.18,zr+11.9),(.35 if abs(x)>1 else .18,.5 if abs(x)>1 else .2,3.8),RM) for x in(-1.9,-.6,.6,1.9)]; k.box('timber',C(0,.2,zr+13.8),(4.8,.7,.4),RM,.05); k.box('timber',C(0,.2,zr+9.95),(4.8,.8,.4),RM,.05); k.box('timber',C(0,.18,zr+11.9),(3.6,.2,.18),RM)
    k.cone((0,0),zr+15.8,R+3,5,5,seg=28); k.ring('plaster',[(4.8,zr+20),(4.8,zr+25)],24,(0,0),1,[.8,.7]); [k.box('timber',(4.85*math.cos(a),4.85*math.sin(a),zr+22.6),(.5,.5,4)) for a in[i*math.pi/4 for i in range(8)]]; k.cone((0,0),zr+24.6,7,.25,6.6,seg=20); k.tube('iron',[(0,0,zr+30.8),(0,0,zr+33.4)],[.35,.08],8)
    return k
ALL=dict(townhouse=townhouse,drum=drum,shop=shop,home=home,block=block,mission=mission,academy=academy)
if __name__=='__main__':
    import sys; a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=materials()
    for i,n in enumerate(a[0].split(',')):
        random.seed(i+3); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); obs=ALL[n]().build(M,c); t=tris(obs); print(n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()}); [setattr(o,'location',(i*60,0,0)) for o in obs]
    N=len(a[0].split(',')); s=float(a[1]) if len(a)>1 else 1; cx=(N-1)*30
    for m,c in(('trim',(.42,.13,.12)),('timber',(.55,.36,.24)),('tile',(.80,.38,.24))):
        nt=M[m].node_tree; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0].from_socket; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; nt.links.new(l,x.inputs[6]); x.inputs[7].default_value=(*c,1); nt.links.new(x.outputs[2],bs.inputs['Base Color'])
    preview(f'{W}/prev_{a[0].replace(",","_")}.jpg',(cx-28*s,-62*s,20*s),(cx,0,13*s),32)
