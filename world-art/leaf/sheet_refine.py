from PIL import Image, ImageDraw, ImageFont
B=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-%s.jpg"
T=[("Hokage office: before","1797961112516-mlhkjg"),("Hokage office: now","1797962758230-q7ktf1"),
("Main street from the gate","1797962740629-2fwyzh"),("Main street, shops","1797962741659-7irica"),
("Office, ground hall","1797962793507-qjbyho"),("Office, upstairs","1797962809093-bdeepm"),
("Fruit shop","1797962696773-1e98ns"),("Cloth shop","1797962761184-bwcwnh"),
("Pottery and tool shops","1797962697832-wv5biw"),("Blade sign on the tool shop","1797962715094-62xgn1"),
("Forest: leaves and flowers","1797962760157-v38011"),("Academy, window boxes","1797962759245-5b6xu7")]
W,H=798,408; s=Image.new("RGB",(W*2+30,(H+44)*6+10),(24,22,20)); d=ImageDraw.Draw(s); f=ImageFont.truetype("arial.ttf",24)
for i,(t,b) in enumerate(T):
    im=Image.open(B%b).convert("RGB"); k=im.width/1425; im=im.crop((int(228*k),int(78*k),int(1425*k),int(690*k))).resize((W,H),Image.LANCZOS)
    x=10+(i%2)*(W+10); y=10+(i//2)*(H+44); d.text((x+4,y+4),t,font=f,fill=(226,214,190)); s.paste(im,(x,y+36))
s.save("leaf-refine-2026-12-22.jpg",quality=88); print(s.size)
