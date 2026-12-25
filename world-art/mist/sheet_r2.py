import os
from PIL import Image, ImageDraw, ImageFont
D=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results"; O=r"C:\Users\matvo\Documents\Claude Game\world-art\mist\mist-round2-2026-12-23.jpg"
P=[("plaza","1797991891658-ag6lfm","1797994505789-8qu2p5"),("water","1797991935800-ljwh8v","1797994502969-zfitwm"),("landing","1797991935800-ljwh8v","1797994205918-7qtskn"),("cliffs","1797991894578-f702l4","1797994504825-duhrxu"),("from above","1797991895470-f98jbm","1797994503851-rsz8nl"),("forest path","1797991933919-it9erl","1797994272221-y783l3"),("harbour","1797991893614-2sqn7f","1797994463013-8nauq9"),("yard","1797991892623-00sseq","1797994697371-8pj7ke"),("shop","1797991929069-gtugxg","1797994413045-4rw1jg"),("clinic","1797991930105-faieqg","1797993713475-8730ei"),("tea room","1797991931076-2q1lh0","1797993712504-v5mndn"),("training hall","1797991931887-ljmn7b","1797994437098-w07gjy"),("smithy","1797991932855-2qiz68","1797994410146-1czeox"),("great hall","1797991934914-6sd5f9","1797994054778-i4nsan"),("old street / high quarter","1797994461944-mt6a63","1797994460205-m33crn"),("way out / isle","1797994811814-ts9r2p","1797994458459-thk3a7"),("terrace / marsh","1797994461077-hqhuxq","1797994286894-i6exc4")]
W,H=560,300; cols=2
f=ImageFont.truetype("arial.ttf",18)
rows=(len(P)+1)//cols
S=Image.new("RGB",(cols*(2*W+12)+12,rows*(H+30)+34),(18,20,22)); d=ImageDraw.Draw(S)
d.text((12,6),"Mist, round two (23 Dec): left before, right now. Pairs marked 'both now' show two new views.",font=f,fill=(220,220,215))
for i,(n,a,b) in enumerate(P):
    x=12+(i%cols)*(2*W+12); y=34+(i//cols)*(H+30)
    d.text((x,y),n+("  before | now" if i<14 else "  (both now)"),font=f,fill=(200,205,200))
    for j,k in enumerate((a,b)):
        p=os.path.join(D,"mcp-Roblox_Studio-blob-%s.jpg"%k)
        if not os.path.exists(p): print("MISSING",n,k); continue
        im=Image.open(p).convert("RGB"); im=im.resize((W-4,H)); S.paste(im,(x+j*W,y+24))
S.save(O,quality=86); print(S.size,os.path.getsize(O))
