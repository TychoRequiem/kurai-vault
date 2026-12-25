p=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\fire_sim.py"; s=open(p).read()
for a,b in [
("d=(Z<9)*np.exp(-Z/7.);","d=ss(26,4,Z+7*fine[s][:,None])*1.;"),
("a=np.clip(.78+.30*wide[s]+.24*fine[s],0,1.15)","a=np.clip(.86+.26*wide[s]+.16*fine[s],0,1.15)"),
("w+=dt*(60*T+7*S)","w+=dt*(34*T+6*S)"),("ep=.62","ep=.20"),
("dt*26*np.roll(wob[0],sh,1)","dt*62*np.roll(wob[0],sh,1)"),("dt*12*np.roll(wob[1],sh,1)","dt*30*np.roll(wob[1],sh,1)"),
("(0,11,11)","(0,17,17)"),
("bx=X-u*dt*C*.5;","W0=((13.5*(1+.22*wide[s])*edge*ss(0,1.2,(t-T_I)*32-np.abs(x)+.3)*(1+1.1*burst)*(1-.62*ss(T_E,T_E+.4,t)))[:,None]*(.55+.45*ss(0,50,Z))).astype(np.float32); w=w+W0; u=u-(.10*x[:,None]*ss(60,260,Z)).astype(np.float32)*6*dt; bx=X-u*dt*C*.5;"),
("u=adv(u,bx,bz); w=adv(w,bx,bz)","w=w-W0; u=adv(u,bx,bz); w=adv(w,bx,bz)"),
("dT=dt*(1.18+.30*cool+1.5*off+.55*ss(6,10,Z/C))","dT=dt*(1.02+.42*np.roll(cool,int(t*C*9)%NZ,1)+1.7*off+.8*ss(6.5,10,Z/C))"),
("(.55+.9*(1-T))","(.50+1.0*(1-T))"),
("1.12)); lift=","1.12).astype(np.float32)); lift="),
("(map_coordinates(w,p,order=1)*.8+2.2)","(map_coordinates(w,p,order=1)*.8+9.)"),
("S=np.clip(S+.10*np.clip(old-T,0,1)*(old<.34)*(1+2.5*off),0,1)","S=np.clip(S+.55*np.clip(old-T,0,1)*(old<.36)*(1+3.*off),0,1)"),
]:
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
