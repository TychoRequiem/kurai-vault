from pk import *
import subprocess
W,H,FPS=1280,720,60
P=R+r'\progress'
def frames(f,ss,t):
    c=cv2.VideoCapture(f); fps=c.get(5); c.set(1,max(0,round(ss*fps))); o=[]
    for _ in range(int(t*fps)+2):
        ok,x=c.read()
        if not ok: break
        o.append(cv2.cvtColor(x,cv2.COLOR_BGR2RGB))
    return o,fps
def at(fr,i,blend):
    i=min(max(i,0),len(fr)-1); a=int(i); b=min(a+1,len(fr)-1); k=i-a
    if blend and a<blend: b=a
    x=fr[a].astype(np.float32)/255
    return x*(1-k)+fr[b].astype(np.float32)/255*k if blend and k>.02 else x
def zoom(a,box,z,px=.5,py=.5):
    x,y,w,h=box; return crop(a,x+w*(1-1/z)*px,y+h*(1-1/z)*py,w/z,h/z,W,H)
ease=lambda t:t*t*(3-2*t)
def vid(f,ss,rate,dur,box,z0=1,z1=1,blend=False,g=(1.05,1.02,.3),py=.5):
    n=round(dur*FPS); r=rate if callable(rate) else (lambda t:t*rate)
    fr,fps=frames(f,ss,r(dur)+.1)
    for i in range(n):
        t=i/FPS; yield grade(zoom(at(fr,r(t)*fps,blend),box,z0+(z1-z0)*i/n,.5,py),*g)
def still(a,dur,z0,z1,p0=(.5,.5),p1=None,g=None):
    n=round(dur*FPS); h,w=a.shape[:2]; p1=p1 or p0
    for i in range(n):
        k=i/(n-1); x=zoom(a,(0,0,w,h),z0+(z1-z0)*k,p0[0]+(p1[0]-p0[0])*ease(k),p0[1]+(p1[1]-p0[1])*ease(k)); yield grade(x,*g) if g else x
TB=P+r'\jutsu\thunderbolt-aftermath.mp4'; TBOX=(70,0,1190,669)
_f=frames(P+r'\leaf\fireball-in-leaf.mp4',.81,1.2)[0]; FI=1+next(i for i,f in enumerate(_f) if f[60:300,640:800,0].mean()>200)-1; print('fire frame',FI,len(_f))
def shots():
    yield 'bolt',vid(TB,18.78,1.75,1.55,TBOX,1.05,1.0,g=(1.08,1.05,.35),py=.75)
    yield 'street',still(grade(load(R+r'\branding\work\raw\leaf_street.png')[24:1056,42:1878],1.08,1.02,.4),1.5,1.0,1.10,(.5,.62))
    yield 'fire',vid(P+r'\leaf\fireball-in-leaf.mp4',.81,.78,1.5,(268,45,888,499.5),1.0,1.05,FI,g=(1.04,1.0,.3),py=.6)
    yield 'walk',vid('npc60.mp4',1.35,1.0,1.85,(0,0,1280,720),g=(1.04,1.02,.3))
    yield 'wall',still(grade(load(P+r'\gallery-2026-12-24\15-earth-wall-in-leaf.jpg')[60:592,372:1317],1.06,1.03,.3),1.35,1.0,1.08,(.3,.55))
    yield 'cloth',still(np.load('lineup.npy').astype(np.float32),2.3,1.5,1.42,(.02,.64),(.98,.64))
    yield 'blast',vid(P+r'\jutsu\fireball-v10b.mp4',6.42,.85,1.35,(6,122,900,506),1.0,1.04,g=(1.08,1.04,.3))
    yield 'gate',still(gate(),2.4,1.0,1.13,(.5,.70))
def pipe(out,crf=19,mr='5200k'):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf',str(crf),'-maxrate',mr,'-bufsize','8M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
if __name__=='__main__':
    L=logo_layer(W,H); p=pipe(OUT+'peek-1-teaser.mp4'); T=0
    for name,s in shots():
        s0=T
        for x in s:
            x=put_logo(x,L)
            if name=='gate':
                left=2.4-(T-s0)/FPS; x=x*min(1,.0+left/.35) if left<.35 else x
            p.stdin.write((np.clip(x,0,1)*255+.5).astype(np.uint8).tobytes()); T+=1
        print(name,round(s0/FPS,2),round(T/FPS,2),flush=True)
    p.stdin.close(); p.wait()
    import os; print(os.path.getsize(OUT+'peek-1-teaser.mp4')/1e6,'MB')


