"""one-time patch: windows become real holes, models get finished (cut + seat) in run()"""
w = r'C:\Users\matvo\Documents\Claude Game\world-art\sand'
t = open(w + r'\sand.py', encoding='utf-8').read(); open(w + r'\check\sand_before.py', 'w', encoding='utf-8').write(t)
def rep(a, b, n=1):
    global t; assert t.count(a) == n, (t.count(a), a[:60]); t = t.replace(a, b)
rep("from halls import *\n", "from halls import *\nfrom finish import hole,cut,seat\n")
i = t.index("        k.ring('pane',[(R+.10,z),(R+.10,z+h)]"); j = t.index("        for zz in((z-e,z),(z+h,z+h+e))"); t = t[:i] + t[j:]
i = t.index("        for i in range(n+1):\n            x=-tot/2-gap/2+i*(w+gap); end="); j = t.index("        return s\n    def slitrow")
t = t[:i] + "        for i in range(n): f=rnd_(R,math.degrees(A(-tot/2+w/2+i*(w+gap))),z); f.p=f.p+V((*s.c,0)); hole(k,f,-w/2,w/2,0,h)\n" + t[j:]
i = t.index("    tot=n*w+(n-1)*gap; fq(k,'pane'"); j = t.index("def terrace():")
t = t[:i] + "    tot=n*w+(n-1)*gap; [k.box('adobe',f(0,.12,z),(tot+1.6,.72,.5),f.R,.12) for z in(-.25,h+.25)]; [hole(k,f,-tot/2+i*(w+gap),-tot/2+i*(w+gap)+w,0,h) for i in range(n)]\n" + t[j:]
t = t.replace("P(r,.32,b", "P(r,.62,b").replace("P(r+.38,.32,b", "P(r+.38,.62,b")
q = '    """hand-made: the whole building leans and swells a little, windows included"""\n'; rep(q, q + "    cut(k)\n")
rep("k=SAND[n](); c=", "k=cut(SAND[n]()); (k.name.startswith(('rock','spire','scree','mesa','span')) or seat(k,LAST.get(n[:-2]) if n in('hallin','sshopin') else None)); LAST[n]=k; c=")
rep("def run():\n", "LAST={}\ndef run():\n")
open(w + r'\sand.py', 'w', encoding='utf-8', newline='\n').write(t)
t = open(w + r'\sand2.py', encoding='utf-8').read(); open(w + r'\check\sand2_before.py', 'w', encoding='utf-8').write(t)
i = t.index("; fq(k, 'pane', [f(-w / 2, .08, 0)"); j = t.index("\n", i); t = t[:i] + "; hole(k, f, -w / 2, w / 2, 0, h, 1.0)" + t[j:]
rep("from sand import fq,", "from finish import hole, cut, seat\nfrom sand import fq,")
open(w + r'\sand2.py', 'w', encoding='utf-8', newline='\n').write(t)
