from PIL import Image
import numpy as np
B=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
F=dict(old="1798029245799-05y8kz",p045="1798029239993-je3dbo",p03="1798029277966-hjfmkv")
I={k:np.asarray(Image.open(B+v+".jpg").convert("RGB")).astype(float)[...,1] for k,v in F.items()}
for n,(xa,ya,xb,yb) in dict(left=(706,590,640,790),mid=(1005,360,1012,790),right=(1106,500,1130,790)).items():
    print(n,*["%d:%s"%(y,"/".join(str(int(I[k][y-2:y+3,x-3:x+4].mean())) for k in I)) for y in range(ya,yb,22) for x in[int(xa+(xb-xa)*(y-ya)/(yb-ya))]])