"""Checks the sixteen moves against a player who really moves. python numbers.py
Enemy sprints 41 studs/s sideways / away / towards, starting at 10, 20 or 30 studs when the button is pressed. Body = circle of 1.5 studs.
aim "at" = straight at the enemy when the move leaves the hand; "lead" = where the enemy will be if nothing changes (what a good player, or the move itself, does).
react = seconds left over for an enemy who starts the counter 0.25 s after the first thing they can see (negative = cannot be reacted to)."""
import math
RUN,DASH,BODY,REACT=41.,70.,1.5,.25; DIR=dict(side=(1,0),away=(0,1),to=(0,-1)); DT=1/240
def enemy(d,k,t,tc=None,how=None):
    """position at t; from tc on the counter: stop | dashside | jump"""
    x,y=DIR[k]; u=t if tc is None or t<tc else tc; p=[x*RUN*u,d+y*RUN*u]
    if tc is not None and t>tc:
        e=t-tc
        if how=="dashside": w=min(e,.4)*DASH; s=-1 if k=="side" else 1; p[0]+=s*w
        if how=="stop": w=0
    return p
def bolt(d,k,su,sp,reach,r,lead,follow=0.,chase=0.,tc=None,how=None,jump=None,curve=1.):
    """thing that flies: leaves at su from a caster who may still run after the enemy (chase studs/s in the start-up)"""
    c=[0,chase*su if k=="away" else 0]; e=enemy(d,k,su)
    if lead:
        T=0
        for _ in range(60): q=enemy(d,k,su+T); T=math.hypot(q[0]-c[0],q[1]-c[1])*curve/sp
        e=enemy(d,k,su+T)
    a=math.atan2(e[0]-c[0],e[1]-c[1]); L=0; p=c[:]; t=su
    while L<reach*curve:
        t+=DT; q=enemy(d,k,t,tc,how); L+=sp*DT; p[0]+=math.sin(a)*sp/curve*DT; p[1]+=math.cos(a)*sp/curve*DT
        if math.hypot(p[0]-q[0],p[1]-q[1])<=r+BODY and not (jump and tc is not None and t>tc+.05 and t<tc+.45): return t
        if follow: b=math.atan2(q[0]-p[0],q[1]-p[1]); w=(b-a+math.pi)%(2*math.pi)-math.pi; a+=max(-follow*DT,min(follow*DT,w))
    return None
def spot(d,k,lock,hit,reach,r,lead,chase=0.,tc=None,how=None):
    """thing that comes up at a spot chosen at `lock` and hits at `hit`"""
    e=enemy(d,k,hit if lead else lock); c=[0,chase*lock if k=="away" else 0]; D=math.hypot(e[0]-c[0],e[1]-c[1]); f=min(1,reach/D); e=[c[0]+(e[0]-c[0])*f,c[1]+(e[1]-c[1])*f]; q=enemy(d,k,hit,tc,how)
    return hit if math.hypot(e[0]-q[0],e[1]-q[1])<=r+BODY else None
def body(d,k,su,sp,reach,r,tc=None,how=None,chase=0.,lead=True): return bolt(d,k,su,sp,reach,r,lead,chase=chase,tc=tc,how=how)
f=lambda x:" -- " if x is None else "%.2f"%x
def row(n,fn,tell=0.,how=None,**k):
    o=[]
    for d in (10,20,30):
        for q in DIR: a,b=(fn(d,q,lead=l,**k) for l in(False,True)); o.append((d,q,a,b))
    print("\n"+n); print("   at/lead "+"  ".join("%s%d %s/%s"%(q,d,f(a),f(b)) for d,q,a,b in o))
    if how:
        w=[]
        for d,q,a,b in o:
            if b is None: continue
            tc=tell+REACT; kk=dict(k); kk["tc"]=tc
            if how=="jump": kk["jump"]=True
            else: kk["how"]=how
            w.append("%s%d %s"%(q,d,"escapes" if fn(d,q,lead=True,**kk) is None else "HIT %+.2f"%(b-tc)))
        print("   counter %s: "%how+"  ".join(w))
if __name__=="__main__":
    print("OLD numbers = as first written, NEW = what the concepts use")
    row("1 Skipping Stone OLD .15/95/60 r1",bolt,su=.15,sp=95,reach=60,r=1.,how="jump"); row("1 NEW .20/95/60 r1.5, you keep running",bolt,su=.20,sp=95,reach=60,r=1.5,chase=RUN,how="jump")
    row("2 Shoulder Check OLD .18, 13 studs at 65",body,su=.18,sp=65,reach=13,r=1.5,how="dashside"); row("2 NEW .20, 16 studs at 80 r2",body,su=.20,sp=80,reach=16,r=2.,chase=RUN,how="dashside")
    row("3 Wire Snap OLD .2/120/35 r1",bolt,su=.2,sp=120,reach=35,r=1.,how="dashside"); row("3 NEW .24/140/42 r1.5, you keep running",bolt,su=.24,sp=140,reach=42,r=1.5,chase=RUN,how="dashside")
    row("7 Thunder Step .2, line 25 r2.5 (hit .25 later)",bolt,su=.2,sp=320,reach=25,r=2.5); row("7 NEW reach 30, hit .34 later",bolt,su=.2,sp=320,reach=30,r=2.5,chase=RUN)
    row("8 Stone Kick-up OLD lock .08 hit .28 r3.5 reach 22",spot,lock=.08,hit=.28,reach=22,r=3.5,tell=.08,how="stop"); row("8 NEW lock .18 hit .58 r3 reach 32",spot,lock=.18,hit=.58,reach=32,r=3.,chase=RUN,tell=.18,how="stop"); row("8 NEW, dash back instead of stopping",spot,lock=.18,hit=.58,reach=32,r=3.,chase=RUN,tell=.18,how="dashside")
    row("9 Hook Wind OLD .2/70/40 curve 1.25 r1.5",bolt,su=.2,sp=70,reach=40,r=1.5,curve=1.25,how="stop"); row("9 NEW .22/105/56 r2, no homing",bolt,su=.22,sp=105,reach=56,r=2.,curve=1.25,chase=RUN,how="dashside")
    row("13 Burning Wheel OLD .22, 20 studs at 55 r2",body,su=.22,sp=55,reach=20,r=2.,how="dashside"); row("13 NEW .24, 30 studs at 78 r2.2",body,su=.24,sp=78,reach=30,r=2.2,chase=RUN,how="dashside")
    row("11 Mire OLD .3, 30 studs at 90, half width 4",bolt,su=.3,sp=90,reach=30,r=4.); row("11 NEW .3, 36 studs at 110",bolt,su=.3,sp=110,reach=36,r=4.,chase=RUN)
    row("15 Needle Rain OLD each needle .35 ahead r4",spot,lock=.0,hit=.35,reach=45,r=4.,how="stop"); row("15 NEW .45 ahead r3.5",spot,lock=.0,hit=.45,reach=55,r=3.5,how="stop")
    print("\nmoves at arm's length: seconds between the first sign and the hit, minus 0.25 reaction and the time the counter needs")
    for n,hit,need in(("5 Water Lash OLD hit .25-.45, jump .05",.35,.05),("5 NEW start .28, sweep .22",.39,.05),("6 Heel Drop OLD .30, dash 6.5 studs",.30,6.5/DASH),("6 NEW .38",.38,6.5/DASH),("7 Thunder Step OLD second beat .25 after passing, block .05",.25,.05),("7 NEW .34 after passing",.34,.05),("10 Tag Kick fuse 1.5, dash 8 studs",1.5,8/DASH),("12 Throat Catch OLD .33, M1 lands after .12",.33,.12),("12 NEW .40",.40,.12),("16 Breaker Palm OLD .5, dash past .10",.5,.10),("16 OLD .5, two M1 (.12 + .30)",.5,.42),("16 NEW .55 quick, up to 1.0 held: two M1 against the held one",1.,.42),("16 NEW .55, dash past",.55,.10)):
        print("   %-62s %+.2f"%(n,hit-REACT-need))

def counter(ready=.08,window=.40,recover=.60,gone=.18,stun=.55,m1=(.20,.20),heavy=.45,step=.02):
    """4 Smoke Step as a counter. Game: first punch 0.20 s wind-up + 0.20 s active, heavy 0.45 s, reaction 0.25 s. Positive = there is time left."""
    end=ready+window; free=end+recover
    print("\n4 Smoke Step, counter: ready %.2f, window to %.2f, free again %.2f"%(ready,end,free))
    print("   press when you see the punch start (0.25 s late): ready %.2f s after its start, fist out %.2f to %.2f: margin %.2f (before the fist: %.2f)"%(REACT+ready,m1[0],sum(m1),sum(m1)-REACT-ready,m1[0]-REACT-ready))
    print("   press together with the punch: fist at %.2f, margin %.2f; longest wait that still works: punch starts %.2f s after the press"%(m1[0],m1[0]-ready,end-m1[0]))
    print("   your punch after it: lands %.2f s after the blow, stun %.2f: margin %.2f; your heavy: margin %.2f"%(gone+step+m1[0],stun,stun-gone-step-m1[0],stun-gone-step-heavy))
    print("   punishing the miss: sees the fizzle at %.2f, fist at %.2f, you are free at %.2f: margin %.2f; heavy: margin %.2f"%(end,end+REACT+m1[0],free,free-end-REACT-m1[0],free-end-REACT-heavy))
counter()