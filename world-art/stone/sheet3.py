"""stone-round3 sheet: before / after"""
import os
from PIL import Image, ImageDraw, ImageFont
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
D = os.path.dirname(os.path.abspath(__file__)); p = lambda i: Image.open(B + i + ".jpg").convert("RGB")
W, H, T = 700, 375, 24; F = ImageFont.truetype("arialbd.ttf", 15)
R = [("Paving edge", "1798070235878-n7f9ar", "1798071734581-mm3qn8"), ("Gravel path", "1798070389743-p7cg1y", "1798070756641-1t4lxp"), ("Quarry path", "1798070715042-p6zuqt", "1798070753212-utc42f"), ("Southwest: open ground", "1798070393130-dm3v88", "1798071397743-zxh51m"), ("Southwest from above", "1798071072314-650vs1", "1798071315644-34t73d"),
     ("Buttresses, west terrace", "1798071041866-tent37", "1798071294070-0adpeu"), ("Buttress up close", "1798071042787-cg5zcs", "1798071395472-ojtc1w"), ("Leader's hall windows", "1798070716062-11ulzd", "1798070754383-pl6x56"), ("Gate windows", "1798070553463-5n0lo7", "1798070755592-g6zisx"), ("Crates by the buttress", "1798070160320-f0tlq0", "1798070453748-54h1n9"),
     ("Shop inside", "1798070972723-n26ahg", "1798071010418-adasej"), ("Clinic inside", "1798070957024-kvzqz5", "1798071026689-dkr962"), ("Tea house pots", "1798070925159-qeb4rp", "1798071650498-utwcat")]
o = Image.new("RGB", (W * 2 + 6, (H + T) * len(R)), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (t, a, b) in enumerate(R):
    for j, (s, n) in enumerate(((" - before", a), (" - after", b))):
        m = p(n); r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
        o.paste(m.crop((l, u, l + W, u + H)), (j * (W + 6), i * (H + T) + T)); d.text((j * (W + 6) + 6, i * (H + T) + 3), t + s, (240, 240, 240), F)
o.save(D + "/../../progress/villages/stone-round3-2026-12-24.jpg", quality=84); print(o.size)

