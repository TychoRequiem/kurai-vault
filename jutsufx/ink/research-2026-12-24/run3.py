import cv2, numpy as np
R=r"C:\Users\matvo\Documents\Claude Game"
im=cv2.imread(R+r"\progress\jutsu\fireball-v9-vs-target.jpg")[...,::-1].astype(float)
def stat(n,x0,x1,row):
    a=im[row*360:(row+1)*360,x0:x1].reshape(-1,3); r,g,b=a.T
    m=(r>150)&(r-b>70)&(r-g>5)&((r>185)|(r-g>75)); g=g[m]; e=max(len(g),1)
    print(n,len(g),"yellow G>205 %.0f%%"%(100*(g>205).sum()/e),"orange 130-205 %.0f%%"%(100*((g<=205)&(g>130)).sum()/e),"red <130 %.0f%%"%(100*(g<=130).sum()/e))
stat("target flight",0,480,0); stat("v9 flight",100,400,1)
stat("target burst",1440,1920,0); stat("v9 burst",1500,1720,1)
# round 1 test again, only the ribbon widths/lengths and blending corrected to the source shader
S=r"C:\Users\matvo\AppData\Local\Temp\claude\s\738929355949\scratchpad\sim3"
c=open(R+r"\jutsufx\ink\research-2026-12-24\sim2.py").read()
sim=open(R+r"\jutsufx\ink\research-2026-12-24\sim.py").read().split("base = ren(1024")[0]
def rep(a,b):
    global c
    assert c.count(a)==1,(a,c.count(a)); c=c.replace(a,b)
rep('code = open(O + r"\\sim.py").read().split("base = ren(1024")[0]','code = SIMSRC')
rep("exec(code)","exec(code); O = OUT3")
rep("D * .95, D * .55, T * 1.6, .85, FADE, 1.0, TINT, .1, curve=1","D * 1.80, D * .75, T * 1.0, .62, FADE, 1.0, TINT, 0., curve=.8")
rep("D * .80, D * .25, T * 2.3 + .45, .6, FADE, 1.3, TINT, .35, curve=.6","D * 1.45, D * .40, T * 1.5 + .45, .45, FADE, 1.2, TINT, 0., curve=.5")
rep("cx + tailx * 1.25, cy + taily * 1.35 - 12, D * .8, D * .95","cx + tailx * 1.2, cy + taily * 1.3 - 8, D * 1.2, D * 1.5")
rep("cx + tailx, cy + taily - 6","cx + tailx * .85, cy + taily - 4")
rep("D * 2.7, 0, .55, 1.","D * 1.9, 0, .22, 1.")
rep(r't = [cv2.imread(S + r"\t\f_%04d.png" % i)[..., ::-1] / 255. for i in (22, 100, 135)]','t = [REF[y*270:y*270+270, x*480:x*480+480] / 255. for y, x in ((0,1),(1,3),(2,2))]')
REF=cv2.imread(R+r"\jutsufx\ink\ref-target-sheet.jpg")[...,::-1]
exec(c,{"REF":REF,"SIMSRC":sim,"OUT3":S})
a=cv2.imread(S+r"\cmp2.jpg"); cv2.imwrite(S+r"\cmp3.jpg",cv2.resize(a,(1500,int(a.shape[0]*1500/a.shape[1])),interpolation=cv2.INTER_AREA))


