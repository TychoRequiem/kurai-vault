from PIL import Image, ImageDraw, ImageFont
B=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"; G=r"C:\Users\matvo\Documents\Claude Game\world-art\models2\garden\\"
C=[("Price plate before (Leaf)",B+"1798023706554-2cypk7.jpg",(140,300,1140,804)),("New price plate (main): for sale | sold out",B+"1798025151736-3ijpnr.jpg",(0,130,1060,726)),("Small size 1.2 x 0.6",B+"1798025152639-t2ihrk.jpg",(300,190,1130,657)),
("Vegetable bed before (Leaf)",B+"1798024086223-pihusq.jpg",(690,230,1230,534)),("New beds in Leaf, in sun (field)",B+"1798025395933-fe2be9.jpg",(100,130,1298,804)),("New beds in Leaf, in shade (school garden)",B+"1798025397297-mbdh0g.jpg",(540,150,1640,769)),
("Mist: scarf plate before",B+"1798023940872-ivfipn.jpg",(380,220,1080,614)),("Mist: scarf plate straight",B+"1798024366224-rynmdr.jpg",(380,220,1080,614)),("Mist craft boards: trial, comes with the package",B+"1798025523120-yn1tx2.jpg",(300,180,1300,743))]
w,h=640,360; f=ImageFont.truetype("arial.ttf",18); im=Image.new("RGB",(3*w+20,3*(h+30)+4),(24,24,26)); d=ImageDraw.Draw(im)
for i,(t,p,b) in enumerate(C): x,y=(i%3)*(w+10),(i//3)*(h+30); d.text((x+6,y+6),t,font=f,fill=(235,235,235)); q=Image.open(p).convert("RGB").crop(b); im.paste(q.resize((w,round(w*q.size[1]/q.size[0])),Image.LANCZOS).crop((0,0,w,h)),(x,y+30))
im.save(r"C:\Users\matvo\Documents\Claude Game\world-art\models-3-2026-12-23.jpg",quality=88)
