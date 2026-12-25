"""mist-polish sheet: before / after"""
import os
from PIL import Image, ImageDraw, ImageFont
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
D = os.path.dirname(os.path.abspath(__file__)); p = lambda i: Image.open(B + i + ".jpg").convert("RGB")
W, H, T = 700, 375, 24; F = ImageFont.truetype("arialbd.ttf", 15)
R = [("Smithy: anvils, tools, trough, wood and coal modelled", "1798074172041-j3qh49", "1798076454428-qxsm7x"), ("Fish market: ice and fish", "1798074170862-75pwg1", "1798077225999-jnkrx3"), ("Fish stall", "1798074282142-x87hjm", "1798076442452-wsie14"), ("Vegetable stall", "1798074283301-5eed10", "1798076471027-9ip6y3"), ("Baskets", "1798074284452-wt53hr", "1798075802663-72n5n5"), ("Crates", "1798074285596-sb6kys", "1798075803919-7mkvfd"), ("Jetty: fish and rope", "1798074286771-baa9f5", "1798075805102-h85xne"),
     ("Boats: no board through the planks", "1798075932490-s23utr", "1798076058730-c7htu9"), ("Fish rack away from the window", "1798074760673-j9oryp", "1798074839077-eve57h"), ("Arrival gorge: light seam closed, lantern on the ground", "1798074515405-p9tnw5", "1798076779738-ehov0u"), ("Laundry out of the tower balcony", "1798074625385-ga7q0q", "1798074637663-1xyq81")]
o = Image.new("RGB", (W * 2 + 6, (H + T) * len(R)), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (t, a, b) in enumerate(R):
    for j, (s, n) in enumerate(((" - before", a), (" - after", b))):
        m = p(n); r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
        o.paste(m.crop((l, u, l + W, u + H)), (j * (W + 6), i * (H + T) + T)); d.text((j * (W + 6) + 6, i * (H + T) + 3), t + s, (240, 240, 240), F)
o.save(D + "/../../progress/villages/mist-polish-2026-12-24.jpg", quality=84); print(o.size)

