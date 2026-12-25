from PIL import Image, ImageDraw, ImageFont
import os
S = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-'
A = ['1798049330775-nhl6j0', '1798049622357-ob3xg9', '1798049331693-n8t83p', '1798049332731-v9tuo9', '1798049333761-0rei39', '1798049363420-pmuczl', '1798049208863-wvkry7', '1798049401888-vavnbj', '1798049542413-97jjoi', '1798049315518-uyklcg']
B = ['1798069442367-d2fucd', '1798069449467-yjrmz4', '1798069443404-pp6mln', '1798069444438-g8tb1g', '1798069445477-i96z46', '1798069446399-uvqt08', '1798069448564-as9t2b', '1798069091812-ahvkx3', '1798069370539-496p8n', '1798069673725-oug9bf']
C = ['1798068207104-dnssrg', '1798068206203-d3jju1', '1798068207783-t6i0cd', '1798069450368-vg4qa5']
w, h, g = 860, 461, 10; s = Image.new('RGB', (w * 2 + g, 34 + (h + g) * 12), (18, 20, 26)); d = ImageDraw.Draw(s); f = ImageFont.truetype('arial.ttf', 22)
d.text((8, 5), 'Round 1', fill=(230, 230, 230), font=f); d.text((w + g + 8, 5), 'Round 2', fill=(230, 230, 230), font=f)
for i, (a, b) in enumerate(zip(A, B)):
    for j, n in enumerate((a, b)): s.paste(Image.open(S + n + '.jpg').convert('RGB').resize((w, h), Image.LANCZOS), (j * (w + g), 34 + i * (h + g)))
for i, n in enumerate(C): s.paste(Image.open(S + n + '.jpg').convert('RGB').resize((w, h), Image.LANCZOS), ((i % 2) * (w + g), 34 + (10 + i // 2) * (h + g)))
o = r'C:\Users\matvo\Documents\Claude Game\progress\villages\cloud-round2-2026-12-23.jpg'; os.makedirs(os.path.dirname(o), exist_ok=True); s.save(o, quality=86); print(s.size, os.path.getsize(o) // 1024)
