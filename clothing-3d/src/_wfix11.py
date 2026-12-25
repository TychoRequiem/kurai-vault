exec(open(r"C:\Users\matvo\Documents\Claude Game\clothing-3d\src\_wfix.py",encoding='utf-8-sig').read().split("ed('w_kit.py'")[0])
ed('w_compose.py',(".max(-1)<.004,iterations=2)",".max(-1)<1e-6,iterations=2)"))
ed('w_bake.py',("((.60,.60,.60),.30,0,'metal',.9)","((.60,.60,.60),.40,0,'metal',.6)"))
s=open(S+'/w_a.py',encoding='utf-8').read();i=s.index("# ---------------- 2 SWORDSMAN");j=s.index("@P('w_hair'");b=s[j:i];b=b.replace("'w_hair'","'w_hair2'");k=b.index("    for x,L in((-.42");b=b[:k]+"    return o\n";s=s[:i]+b+s[i:];open(S+'/w_a.py','w',encoding='utf-8').write(s)
ed('w_c.py',("(-1.14,.45,2.18),(-.88,.88,2.36),(-.46,.98,2.72),(.02,.98,3.24),(.42,.90,3.86),(.58,.44,4.28)","(-1.12,.42,2.18),(-.88,.80,2.36),(-.46,.86,2.72),(.02,.87,3.24),(.42,.76,3.86),(.58,.38,4.28)"),
 (".62*(1-.18*np.abs(q)**3),.70,.16,138,.06,3.84,wing=.10",".54*(1-.18*np.abs(q)**3),.745,.12,138,.06,3.94,wing=.10"),
 ("pouch(.36,.36,.20,hp,.55),s.X(-.52)","pouch(.32,.34,.18,hp,.55),s.X(-.30)"),("rb/.22","rb/.38"),
 ("[(b.band(hp,2.33,.17,.03,.05),'leath_T')]","[(b.band(hp,2.33,.17,.03,.05),'dleather')]"))
s=open(S+'/w_c.py',encoding='utf-8').read();s=s.replace("s.X(.62),2.14,.10,rot=-10","s.X(.29),2.16,.09,rot=-6");open(S+'/w_c.py','w',encoding='utf-8').write(s)
s=open(S+'/w_looks.py',encoding='utf-8').read();i=s.index("HAIR=");s=s[:i]+"_h=('w_hair2',(.15,.11,.10));HAIR={2:('hair_a',(.13,.11,.12)),4:_h,7:('w_hair2',(.20,.12,.07)),8:_h,9:_h,10:_h,11:_h,12:_h}\n";open(S+'/w_looks.py','w',encoding='utf-8').write(s)
