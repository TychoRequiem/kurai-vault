import fire_v9 as f,numpy as np,cv2
P=f.prog(.12);rows=[]
for s in range(10):
    f.SEED=(s*13.7,s*5.3,s*21.1);r=[]
    for u in (.06,.16,.28,.42,.55):
        c,a=f.straight(f.bloom(f.render(P,200,(0,-.12,-1),(0,1,0),.75,11.4,u,1,1),.3));r.append(c*a+np.array([.16,.19,.25])*(1-a))
    rows.append(np.hstack(r))
cv2.imwrite(f.OUT+"\\seeds.jpg",(np.hstack([np.vstack(rows[:5]),np.vstack(rows[5:])])*255)[...,::-1].clip(0,255).astype('u1'))
