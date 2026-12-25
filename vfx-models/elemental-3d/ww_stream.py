# River Jet (Kurai): python ww_stream.py -> ingame\wwsrc\waterStream.png (the whole jet: frayed at the hands, foam running back from the head)
# and waterThread.png (loose threads of foam that stream along it, begin and end empty so it repeats). Same water and paint as Wellspring (ww_splash.py).
import sys,os,math
import numpy as np
import ww_splash as s, water_geo as g
X0,L,TAU=-8.,20.,2*math.pi; C=np.array([0,0,5.])
def bump(q,a,b,c,d): return np.clip((q-a)/(b-a),0,1)*np.clip((d-q)/(d-c),0,1)
sm=lambda t:t*t*(3-2*t)
def axis(q): return np.stack([X0+L*q,.10*np.sin(q*9),C[2]+.17*np.sin(q*7.5+.6)+.08*np.sin(q*17)],-1)
def body(q): return (.10+.80*sm(np.clip(q/.42,0,1)))*(1+.13*np.sin(q*19+.4)+.09*np.sin(q*31+2)+.12*q)          # thicker and thinner by turns
def stream(o):
    q=np.linspace(.07,1.04,120); foam=sm(np.clip((q-.74)/.24,0,1)); o.chain(axis(q),body(q)*.66*np.clip((q-.07)/.12,0,1)**.7+.01,.75*foam)
    R=np.random.default_rng(9)
    #        start  end  round  turns thick foam
    for k,(a,b,p0,tw,th,wh) in enumerate(((.0,1.04,.3,.9,.40,.05),(.045,1.04,2.2,.75,.36,.0),(.10,1.04,3.6,1.0,.42,.05),(.02,1.04,5.0,.8,.32,.0),(.16,1.04,1.2,.9,.36,.0))):
        q=np.linspace(a,b,130); an=p0+TAU*tw*q; r=body(q); loose=1+1.5*np.exp(-(q-a)/.05)*(k%2+.4)                 # the tips stand apart: frayed
        off=(r*.56*loose+.10*np.exp(-q/.06))[:,None]; P=axis(q)+np.stack([0*q,np.cos(an),np.sin(an)],-1)*off
        o.chain(P,(r*th*(1+.22*np.sin(q*23+k*1.9)))*np.clip((q-a)/.22,.0,1)**.8+.022,np.clip(wh+.85*sm(np.clip((q-.70-.035*(k%3))/.22,0,1)),0,1))
    for k in range(9):                                                                                                  # long white threads ALONG the skin
        a=[.12,.30,.22,.46,.40,.58,.16,.62,.52][k]; b=a+[.26,.30,.22,.34,.24,.36,.18,.34,.28][k]; q=np.linspace(a,b,60); u=(q-a)/(b-a)
        an=[.95,-.70,.15,1.15,-1.05,.45,-.35,-.75,.70][k]+.45*np.sin(u*2.6+k)-.1; P=axis(q)+np.stack([0*q,-np.cos(an),np.sin(an)],-1)*(body(q)*.97)[:,None]   # counted from the side of the camera (-y)
        o.chain(P,(.030+.040*np.sin(np.pi*u)*(k%3!=1))*np.sin(np.pi*np.clip(u,.02,.98))**.6*(1+.3*np.sin(u*21+k))+.014,.72)
    for a,b,side,far,th in ((.27,.60,1,.62,.12),(.50,.74,-1,.42,.10)):                                                 # one strand leaves the body and comes back, a small one below
        q=np.linspace(a,b,70); u=(q-a)/(b-a); P=axis(q); P[:,2]+=side*(body(q)*.75+far*np.sin(np.pi*u)**1.2); P[:,1]-=.2; o.chain(P,th*(.55+.45*np.sin(np.pi*u))*(1+.30*np.sin(u*17)),.25*np.ones_like(q))
    for q0,z,r in ((.06,.55,.09),(.15,-.78,.12),(.215,.92,.10),(.34,-1.18,.13),(.43,1.75,.12),(.485,1.5,.07),(.66,1.45,.12),(.80,-1.62,.13)):             # a few loose drops, drawn out along the flight
        p=axis(np.array([q0]))[0]+[0,-.2,z]; o.add(p,p+[.30,0,-.03*np.sign(z)],r*.45,r,.08)
    for k in range(34):                                                                                                 # foam that the head leaves behind: lumps, smaller further back
        u=R.uniform(0,1)**1.5; q0=1.0-.27*u; an=R.uniform(-1.5,1.5); p=axis(np.array([q0]))[0]+np.array([0,-math.cos(an),math.sin(an)])*body(np.array([q0]))[0]*R.uniform(.85,1.06)
        r=(.34-.24*u)*R.uniform(.7,1.15); o.add(p-[r*(1.2+2.6*u),0,0],p,r*.35,r,.9)
def thread(o):
    R=np.random.default_rng(4)
    for x,z,l,w in ((-7.2,.35,5.2,.10),(-5.4,-.55,4.0,.08),(-2.0,.62,4.6,.09),(-.9,-.15,6.0,.11),(2.4,-.62,4.4,.08),(4.4,.30,5.6,.10),(6.6,-.30,4.4,.09)):
        u=np.linspace(0,1,60); p=R.uniform(0,6); o.chain(np.stack([x+l*u,0*u,C[2]+z+.16*np.sin(u*4+p)],-1),w*.42*np.sin(np.pi*np.clip(u,.02,.98))**1.1*(1+.25*np.sin(u*19+p))+.012,1.)
sets=dict(waterStream=stream,waterThread=thread)
if __name__=="__main__":
    s.calm(); F_={}
    for n,f in sets.items():
        def prims(t): o=g.P(); f(o); return o.get()
        g.prims=prims; g.ball=lambda t:(C,0.,1.); F_[n]=g.field(g.T_H+.3,.036)
    sys.argv=["x"]; import ww_src as w; from ww_src import ctx,quad,cv2
    P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+s.FS); q=ctx.vertex_array(P,[]); P['tex'].value=2; P['vol'].value=3; P['hal'].value=0.
    fw,up,rt=np.array([0,1.,0]),np.array([0,0,1.]),np.array([1.,0,0]); eye=np.array([X0+L/2,0,C[2]])-fw*L*3; px=2048; show=[]
    for n,(F,Q,lo,h) in F_.items():
        T=ctx.texture3d(F.shape,2,np.stack([np.clip(F,-.6,.6),np.clip(Q,0,1)],-1).transpose(2,1,0,3).astype('f4').tobytes(),dtype='f4'); T.filter=(w.gl.LINEAR,)*2; T.repeat_x=T.repeat_y=T.repeat_z=False; T.use(3); w.tex.use(2)
        P['lo'].value=tuple(lo-h*.5); P['span'].value=tuple(np.array(F.shape)*h); P['h'].value=h; P['u'].value=.4; P['eye'].value=tuple(eye); P['cam'].write(np.array([rt,up,fw],'f4').tobytes())
        fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); q.render(w.gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); T.release()
        a=cv2.resize(a[px//2-256:px//2+256],(1024,256),interpolation=cv2.INTER_AREA); c,al=w.paint(a); e=np.clip(np.minimum(np.arange(256),np.arange(256)[::-1])/8,0,1)[:,None,None]; al=al*e
        N=w.inv.shape[0]; X=np.stack([w.map_coordinates(w.inv[...,k],[c[...,j]*(N-1) for j in range(3)],order=1) for k in range(3)],-1); X=X*255 if w.inv.max()<=1.01 else X
        im=np.clip(np.dstack([X[...,::-1],al*255]),0,255).round().astype(np.uint8)
        cv2.imwrite(f"{w.OUT}\\{n}.png",cv2.rotate(im,cv2.ROTATE_90_COUNTERCLOCKWISE))                                 # length up the picture, head on top
        show+=[w.over(c,al,b) for b in (w.SKY,w.SOIL)]; print(n,F.shape,"alpha at the long edges",round(float(al[9].max()),2),round(float(al[-10].max()),2))
    cv2.imwrite(os.path.join(w.OUT,"stream_test.jpg"),(np.vstack(show)*255).astype(np.uint8)[...,::-1])
