"""one-time patch: richer ground hall (wainscot, paved floor, scroll racks, ring lamp, low tables, markers on the sand map)"""
w = r'C:\Users\matvo\Documents\Claude Game\world-art\sand\sand.py'
t = open(w, encoding='utf-8').read()
a = "; IN['hall']=I\n# ---- land"
assert t.count(a) == 1
new = '''
    A0,A1=math.radians(-76.5),math.radians(256.5); W=lambda a,r=39.7:Fr(V((r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),0)),(-math.cos(math.radians(a)),-math.sin(math.radians(a)),0))
    I.ring('trim',[(39.3,.2),(39.3,4.4),(39.0,4.5),(39.0,5.0),(40.1,5.05)],56,(0,0),None,[.6,.9,1,1,1],A1,A0); I.ring('adobe',[(39.1,.2),(39.1,1.0),(39.6,1.05)],56,(0,0),None,[.6,.95,1],A1,A0)
    I.ring('stone',[(36.5,.26),(13.0,.27)],56,(0,0),9,[.9,1]); [I.ring('trim',[(r+.35,.24),(r+.3,.31),(r-.3,.31),(r-.35,.24)],56,(0,0),None,.0 or [.7,.9,.9,.7]) for r in(36.6,24.0,13.2)]
    for a in(18,52,128,162,198,342):   # scroll racks let into the wall
        F=W(a,38.9); [I.box('timber',F(s*4.6,.5,5.2),(.45,1.9,10.0),F.R,.06) for s in(-1,1)]; [I.box('timber',F(0,.5,z),(9.2,1.9,.26),F.R,.04) for z in(1.3,3.5,5.7,7.9,10.1)]; I.box('trim',F(0,.5,10.5),(10.2,2.3,.5),F.R,.1); I.box('timber',F(0,-.35,5.2),(9.2,.15,9.6),F.R,0,.45)
        for z in(1.43,3.63,5.83,8.03):
            x=-4.0
            while x<3.9:
                q=U(0,1)
                if q<.62: n=random.choice((2,3)); [I.tube(random.choice(('linen','horn','linen','ochre')),[F(x+.32*j,-.1,z+.17),F(x+.32*j,1.15,z+.17)],.16,6,U(.75,1),True,1) for j in range(n)]; I.tube('linen',[F(x+.16,-.1,z+.45),F(x+.16,1.1,z+.45)],.16,6,U(.8,1),True,1); x+=.32*n+.35
                elif q<.82: I.box(random.choice(('trim','cloth')),F(x+.6,.45,z+.42),(1.1,1.2,.8),F.R,.08,U(.8,1)); x+=1.6
                else: r_=.42; c=F(x+.5,.5,0); I.ring('ochre',[(.25,z),(r_,z+.35),(r_*.9,z+.75),(.2,z+1.0),(.28,z+1.15),(0,z+1.15)],9,(c.x,c.y),1,[.7,1,1,.8,1,.6]); x+=1.3
    for a in(35,70,110,145,180,215,325,0):   # tall jars and standing lamps between them
        c=W(a,36.6)(0,0,0); s=U(1.0,1.35); m='horn' if a%2 else 'ochre'; I.ring(m,[(.7*s,.2),(1.3*s,1.6*s),(1.35*s,2.4*s),(.9*s,3.5*s),(.5*s,3.9*s),(.72*s,4.3*s),(.45*s,4.3*s),(.4*s,3.7*s),(0,3.5*s)],14,(c.x,c.y),1,[.5,.95,1,1,.8,1,.8,.4,.3])
    for a in(90-54,90+54,200,340): f=W(a,39.6); f.p=f.p+UPZ*16.4; flagcloth(I,f,3.6,8.5,'cloth' if a in(200,340) else 'ochre')
    # ring lamp over the sand map
    I.tube('timber',[V((7.5*math.cos(2*pi*i/24),7.5*math.sin(2*pi*i/24),12.6)) for i in range(25)],.34,8,1,False,8); [I.beam('iron',(7.5*math.cos(b),7.5*math.sin(b),12.7),(1.0*math.cos(b),1.0*math.sin(b),18.2),.12,.12,0) for b in[pi/4+pi/2*i for i in range(4)]]; I.ring('timber',[(0,17.3),(1.3,17.4),(1.3,18.4)],12,(0,0),1,.0 or [.6,.8,.8])
    for i in range(8): b=2*pi*i/8; c=(7.5*math.cos(b),7.5*math.sin(b)); I.beam('iron',(*c,12.5),(*c,11.8),.07,.07,0); I.ring('paper',[(.3,10.2),(.55,10.5),(.62,11.0),(.52,11.5),(.3,11.8)],10,c,1,[.85,1,1,1,.9]); [I.ring('timber',[(0,z),(.36,z),(.36,z+.12),(0,z+.13)],8,c,1,[.6]*4) for z in(10.1,11.75)]
    # low tables with cushions, letters and cups
    for x,y,r in((21,-9,70),(-21,-9,-70),(20,9,110),(-20,9,-110)):
        F=Fr(V((x,y,.27)),(math.cos(math.radians(r-90)) ,math.sin(math.radians(r-90)),0)); I.box('timber',F(0,0,1.75),(6.2,2.8,.3),F.R,.08); [I.box('timber',F(s*2.6,q*1.0,.85),(.35,.35,1.6),F.R,.04) for s in(-1,1) for q in(-1,1)]
        for s in(-1,1): [I.box(random.choice(('cloth','ochre')),F(u,s*2.7,.3),(1.9,1.8,.55),F.R,.22) for u in(-1.6,1.6)]
        I.box('linen',F(-1.2,.2,1.93),(1.5,1.1,.05),F.R,0,.95); I.tube('linen',[F(.6,-.4,2.05),F(1.9,-.2,2.05)],.14,6,1,True,1); c=F(2.4,.6,0); I.ring('ochre',[(.2,2.17),(.28,2.55),(.2,2.52),(0,2.3)],8,(c.x,c.y),1)
    # the map of sand: walls, houses and pennants
    for x,y,s in((0,0,1.0),(1.5,.9,.6),(-1.2,1.0,.5),(.6,-1.6,.55),(-1.7,-.8,.6),(2.4,-.9,.45)): I.ring('adobe',[(.55*s,.9),(.5*s,1.9+.5*s),(.3*s,2.3+.7*s),(0,2.45+.8*s)],10,(x,y),1,[.8,1,1,1])
    for x,y,m in((6.8,2.2,'cloth'),(-6.6,4.0,'ochre'),(2.0,-7.0,'cloth'),(-3.4,-6.6,'ochre'),(7.6,-3.6,'linen')): I.tube('timber',[(x,y,.95),(x,y,3.0)],.06,5); [I.poly(m,q,[(0,0)]*3,.95) for q in([V((x,y,3.0)),V((x,y,2.3)),V((x+1.0,y,2.65))],[V((x,y,3.0)),V((x+1.0,y,2.65)),V((x,y,2.3))])]
    # dais: steps, side screens
    [I.box('stone',(0,26.2-1.0*i,.55-.24*i),(16+2*i,1.4,.5),bev=.08) for i in range(2)]; [I.box('trim',(s*8.6,33.4,4.6),(4.4,.3,5.6),(0,0,-s*28),.06) for s in(-1,1)]; [I.box('linen',(s*8.6-s*.09,33.4-.18,4.7),(3.6,.12,4.6),(0,0,-s*28),0,.95) for s in(-1,1)]
    IN['hall']=I
# ---- land'''
t = t.replace(a, new); open(w, 'w', encoding='utf-8', newline='\n').write(t)
