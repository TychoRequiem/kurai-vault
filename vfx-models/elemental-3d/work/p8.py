exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\patch.py").read().split("# --- geometry")[0])
sub(W+r"\kit.py",[("            tgt=ck if","            if (o.center-p.center).dot(p.normal)>=0 and ang<math.radians(34) and cut[o.index]==cut[p.index]: continue\n            tgt=ck if")])
sub(W+r"\models\make_textures.py",[("rag.std()*rg*.028","rag.std()*rg*.010")])
sub(W+r"\earth.py",[
("g.add(g.mul(streak,.6),g.mul(dab,.6))","g.add(g.mul(streak,.18),g.mul(dab,.7))"),
("g.mul(g.sub(streak,.5),.13)","g.add(g.mul(g.sub(streak,.5),.05),g.mul(g.sub(chis,.5),.17))"),
("    tone=g.add(g.mul(L,.70)","    vz=g.n('ShaderNodeTexVoronoi'); vz.inputs['Scale'].default_value=1.; g.put(vz.inputs['Vector'],g.vec(g.add(g.mul(x,1.15),g.add(sd,g.mul(fine,.5))),g.add(g.mul(y,1.15),g.mul(fine,.4)),g.add(g.mul(z,.62),g.mul(dab,.8)))); chis=g.xyz(vz.outputs['Color'])[0]\n    tone=g.add(g.mul(L,.70)"),
("g.mul(tone,g.add(.52,g.mul(aov,.48)))","g.mul(tone,g.add(.36,g.mul(aov,.64)))"),
("1.6)),2.6,-.2); tone=g.sub(tone,g.mul(foot,.07))","1.6)),3.4,-.2); tone=g.sub(tone,g.mul(foot,.11))"),
("g.add(2.2,g.mul(ln,4))","g.add(1.1,g.mul(ln,2.2))"),("g.mul(g.attr('rise'),.40),r)","g.mul(g.attr('rise'),.24),r)"),("@Matrix.Scale(6.2,4)","@Matrix.Scale(5.9,4)"),
("g.step(gz,.02,.32)","g.step(gz,.08,.20)"),("g.mul(g.sub(n2,.5),.24)","g.mul(g.sub(n2,.5),.13)"),
("for i in range(9): puff(1.55","for i in range(0): puff(1.55"),
])
open(W+r"\post.py","w").write('''# Light finishing pass: bloom from the whites, gentle contrast, vignette. usage: post.py in_dir out_dir part parts
import sys,glob,os
import numpy as np, cv2
i,o,p,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(o,exist_ok=True); V=None
for f in sorted(glob.glob(i+"/f*.png"))[p::n]:
    a=cv2.imread(f)[...,:3].astype(np.float32)/255; h,w=a.shape[:2]
    if V is None:
        y,x=np.mgrid[0:h,0:w]; r=np.hypot((x/w-.5)*1.05,(y/h-.5)*.95); V=(1-.34*np.clip((r-.30)/.42,0,1)**1.7)[...,None].astype(np.float32)
    lum=a.min(2,keepdims=True); hi=a*np.clip((lum-.74)/.22,0,1)
    s=cv2.resize(hi,(w//4,h//4),interpolation=cv2.INTER_AREA); b=sum(cv2.GaussianBlur(s,(0,0),q*w/1920)*k for q,k in ((3,.5),(9,.32),(24,.24))); b=cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)
    c=1-(1-a)*(1-np.clip(b*.62,0,1)); c=c+.10*(c*c*(3-2*c)-c)*2; c*=V
    c+=np.random.default_rng(1).normal(0,.0022,(h,w,1)).astype(np.float32)      # hides sky banding
    cv2.imwrite(o+"/"+os.path.basename(f),np.clip(c*255+.5,0,255).astype(np.uint8))
''')
