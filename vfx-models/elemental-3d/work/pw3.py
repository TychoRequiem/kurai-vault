exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\pw1.py").read().split('sub("water_path.py"')[0])
sub("water.py",[("wr=max(0,5.4*(1-math.exp(-2.8*max(0,t-T_G+.05)))),wl=(1-ss(2.75,3.45,t))*(t>T_G-.05)","wr=max(0,5.4*(1-math.exp(-2.8*max(0,t-T_G+.05))))-7.2*ss(2.72,3.44,t),wl=1.*(t>T_G-.05)")])
