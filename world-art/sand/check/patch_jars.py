"""one-time patch: jars of red and orange clay (no wood grain), plant pots become jars, tiled hall floor"""
w = r'C:\Users\matvo\Documents\Claude Game\world-art\sand'
def edit(fn, reps):
    t = open(w + '\\' + fn, encoding='utf-8').read()
    for a, b, n in reps: assert t.count(a) == n, (fn, t.count(a), a[:70]); t = t.replace(a, b)
    open(w + '\\' + fn, 'w', encoding='utf-8', newline='\n').write(t)
edit('sand.py', [
    ("TILE.update(adobe=22,", "TILE.update(clayr=20,clayo=20,adobe=22,", 1),
    ("class Tw:\n", '''def pot(k,x,y,z,s=1.0,tall=False):
    """roof jar"""
    m=random.choice(('clayr','clayo','adobe')); k.ring(m,[(0,z-.1),(.6*s,z-.1),(1.1*s,z+1.0*s),(1.15*s,z+1.7*s),(.8*s,z+2.5*s),(.5*s,z+2.8*s),(.7*s,z+3.1*s),(.45*s,z+3.1*s),(.4*s,z+2.7*s),(0,z+2.5*s)],14,(x,y),1,[.4,.6,.95,1,1,.8,1,.9,.4,.3])
class Tw:\n''', 1),
    ("I.ring(('horn','trim','ochre')[(i+a//30)%3]", "I.ring(('horn','clayr','clayo')[(i+a//30)%3]", 1),
    ("(2.7,.5,1.0,'trim'),(1.2,-2.2,.8,'adobe'),(-2.1,-1.0,.7,'ochre')", "(2.7,.5,1.0,'clayr'),(1.2,-2.2,.8,'adobe'),(-2.1,-1.0,.7,'clayo')", 1),
    ("m='horn' if a%2 else 'ochre'; I.ring(m,[(.7*s,.2)", "m='clayr' if a%2 else 'clayo'; I.ring(m,[(.7*s,.2)", 1),
    ("c=F(x+.5,.5,0); I.ring('ochre'", "c=F(x+.5,.5,0); I.ring('clayo'", 1),
    ("c=F(2.4,.6,0); I.ring('ochre'", "c=F(2.4,.6,0); I.ring('clayr'", 1),
    ("I.ring('stone',[(36.5,.26),(13.0,.27)],56,(0,0),9,[.9,1]);", '''
    for r0,r1,n in((13.4,18.4,22),(18.5,23.7,28),(24.4,30.0,34),(30.1,36.3,40)):   # fired tiles, laid in rings
        for i in range(n):
            b0,b1=2*pi*(i+.5*(n%4==2))/n+.05/r1,2*pi*(i+1+.5*(n%4==2))/n-.05/r1; P=lambda r,b:V((r*math.cos(b),r*math.sin(b),.275)); fq(I,'clayo' if random.random()<.12 else 'clayr',[P(r0,b0),P(r1,b0),P(r1,b1),P(r0,b1)],(0,0,1),U(.72,1.0))
    ''', 1),
    ("I.box('stone',(0,26.2-1.0*i", "I.box('clayr',(0,26.2-1.0*i", 1),
    ("    return M\nCOL=dict(", "    for c in('clayr','clayo'): M[c]=M['adobe'].copy()\n    return M\nCOL=dict(clayr=(.56,.29,.2),clayo=(.8,.48,.26),", 1),
])
edit('sand2.py', [
    ("    t = tall; k.ring(m, [(0, z - .15)", "    m = {'trim': 'clayr', 'ochre': 'clayo'}.get(m, m); t = tall; k.ring(m, [(0, z - .15)", 1),
    ("    M = _m0()\n", "    M = _m0()\n    for c in ('clayr', 'clayo'): M[c] = M['adobe']\n", 1),
])
