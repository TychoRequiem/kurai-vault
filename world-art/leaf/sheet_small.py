"""leaf-small sheet: before / after"""
import os
from PIL import Image, ImageDraw, ImageFont
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
D = os.path.dirname(os.path.abspath(__file__)); p = lambda i: Image.open(B + i + ".jpg").convert("RGB")
W, H, T = 700, 375, 24; F = ImageFont.truetype("arialbd.ttf", 15)
R = [("Gate path, west side: kerb runs on to the post", "1798077946677-en41ul", "1798077988922-6kfyix"), ("Gate path, east side", "1798077947900-t6zaei", "1798077987920-s39qy5"), ("Well at Plot 4: off the kerb", "1798077847887-expnte", "1798077986866-74bsip")]
o = Image.new("RGB", (W * 2 + 6, (H + T) * len(R)), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (t, a, b) in enumerate(R):
    for j, (s, n) in enumerate(((" - before", a), (" - after", b))):
        m = p(n); r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
        o.paste(m.crop((l, u, l + W, u + H)), (j * (W + 6), i * (H + T) + T)); d.text((j * (W + 6) + 6, i * (H + T) + 3), t + s, (240, 240, 240), F)
o.save(D + "/../../progress/villages/leaf-small-2026-12-24.jpg", quality=84); print(o.size)

