exec(open(r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\work\pw1.py").read().split('sub("water_path.py"')[0])
sub("water_path.py",[("-1.7+3.3*f","-1.7+3.7*f")])
sub("water.py",[
("wl.data.use_shadow=False","wl.data.use_shadow=False; wl.data.specular_factor=0; wl.data.transmission_factor=0; wl.data.diffuse_factor=.6"),
("ms(g.add(.10,g.mul(core,.30))","ms(g.add(.13,g.mul(core,.36))"),
('(.022,"c6b4b0"),(.050,"a3a4b4"),(.090,"8093ae"),(.17,"5f7a9e"),(.50,"3b5078")],.045)','(.018,"cbb9b2"),(.036,"aeaab6"),(.060,"8c9ab2"),(.10,"6a83a6"),(.50,"3b5078")],.009)'),
("g.add(z,g.mul(g.sub(cl,.5),.10))","g.add(z,g.mul(g.sub(cl,.5),.045))"),
])
