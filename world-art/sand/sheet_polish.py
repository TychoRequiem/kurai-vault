"""sand-polish sheet: before / after"""
import os
from PIL import Image, ImageDraw, ImageFont
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
D = os.path.dirname(os.path.abspath(__file__)); p = lambda i: Image.open(B + i + ".jpg").convert("RGB")
W, H, T = 700, 375, 24; F = ImageFont.truetype("arialbd.ttf", 15)
R = [("Street at the gate", "1798072139179-cf0m60", "1798072569215-blyay7"), ("Street meets the round square", "1798072138008-gwi6ug", "1798072571680-yp1bmv"), ("Round square from above", "1798072265114-iz9vta", "1798072865606-40u2zz"), ("Shop floor edge", "1798072159902-0ddrap", "1798072690644-t4x0hf"),
     ("Spice baskets and shop floor", "1798072191999-8hrs1a", "1798072689315-dsuv92"), ("Rock pass", "1798072354978-teo83x", "1798073731170-fr3sbn"), ("Water jars: loose planks gone", "1798072902881-bbl6jg", "1798073018017-dws61s"), ("Street, long sides worn; lamps hung on the beam", "1798072840567-co9n2j", "1798073574654-hpcmuw"), ("Street from the gate", "1798072105834-h6wj1e", "1798073683761-pj3n8n"), ("Stairs to the roof bridges (1 of 7, middle)", "1798073333192-b5fe64", "1798073729987-14qhj0")]
o = Image.new("RGB", (W * 2 + 6, (H + T) * len(R)), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (t, a, b) in enumerate(R):
    for j, (s, n) in enumerate(((" - before", a), (" - after", b))):
        m = p(n); r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
        o.paste(m.crop((l, u, l + W, u + H)), (j * (W + 6), i * (H + T) + T)); d.text((j * (W + 6) + 6, i * (H + T) + 3), t + s, (240, 240, 240), F)
o.save(D + "/../../progress/villages/sand-polish-2026-12-24.jpg", quality=84); print(o.size)

