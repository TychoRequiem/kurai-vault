from PIL import Image
import numpy as np
B=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
F=dict(old="1798029001930-ixj7hp",new="1798029276176-4q5x73")
I={k:np.asarray(Image.open(B+v+".jpg").convert("RGB")).astype(float) for k,v in F.items()}
for name,x0,x1,ys in (("cane4",1015,1055,[140,175,195,215,235,260,300,350,400,450,500,550,580,605,625,645,670,700,750]),("cane2",700,725,[300,350,400,440,465,480,495,510,530,560,600,650,700])):
    print(name)
    for y in ys: print(y,*[f"{k} {I[k][y-3:y+4,x0:x1].mean((0,1)).round().astype(int)}" for k in I])