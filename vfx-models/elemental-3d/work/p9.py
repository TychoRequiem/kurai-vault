exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\models\make_textures.py",[("w=wid*body*(1-ss(.34,.98,t)*.92)","w=wid*body*(.30+.70*ss(.02,.34,t))*(1-ss(.36,.98,t)*.92)"),("head=1-(1-min(1,t/.42))**2.2","head=1-(1-min(1,t/.34))**2.4")])
sub(W+r"\earth.py",[("setp(o,rise=eout(q/.40,2.4),e=ss(.34,1,q)*1.12)","setp(o,rise=eout(q/.40,2.4),e=ss(.34,1,q)*1.12,op=k.get('op',1)*(1-ss(.62,.90,q)))")])
sub(W+r"\post.py",[("1-.34*","1-.22*")])
