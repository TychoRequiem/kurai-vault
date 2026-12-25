"""stone-round2 sheet: Sand next to Stone, then before/after, then interiors"""
import os
from PIL import Image, ImageDraw, ImageFont
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-"
D = os.path.dirname(os.path.abspath(__file__)); S = Image.open(D + "/../sand/sand-round4-2026-12-23.jpg").convert("RGB"); k = S.width / 1410
sand = lambda y0, y1: S.crop([int(v * k) for v in (710, y0, 1410, y1)])
p = lambda i: Image.open(B + i + ".jpg").convert("RGB")
W, H, T = 700, 375, 24; F = ImageFont.truetype("arialbd.ttf", 15)
R = [("SAND - street", sand(23, 285), "STONE - street", p("1798051951871-5x6z00")), ("SAND - from above", sand(2028, 2289), "STONE - from above", p("1798051952942-p9ipch")), ("SAND - way in", sand(1169, 1430), "STONE - way in", p("1798051612273-esx95v")),
     ("Main street - before", p("1798049816109-gkxu8r"), "after: stone, moss, broken edges", p("1798051956233-re5lg8")), ("Training ground - before", p("1798049418606-wr1ha2"), "after", p("1798051955202-9gfjho")), ("Quarry - before", p("1798049817218-0eg23a"), "after", p("1798051683824-bpnql8")), ("Gorge - before", p("1798049255748-8qk4jw"), "after", p("1798051954071-m180gq")),
     ("Tea house - before (octagon lanterns)", p("1798049515899-u8syn1"), "after", p("1798051723887-0uelku")), ("Leader's tower", p("1798051518317-vd57mr"), "Academy", p("1798051858795-67i6i8")), ("Dojo", p("1798051859795-4gzqak"), "Smithy", p("1798051950829-w30x6t")), ("Shop", p("1798051860929-9r9fba"), "West terraces", p("1798051684707-vd6xk1"))]
o = Image.new("RGB", (W * 2 + 6, (H + T) * len(R)), (18, 18, 18)); d = ImageDraw.Draw(o)
for i, (a, x, b, y) in enumerate(R):
    for j, (t, m) in enumerate(((a, x), (b, y))):
        r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
        o.paste(m.crop((l, u, l + W, u + H)), (j * (W + 6), i * (H + T) + T)); d.text((j * (W + 6) + 6, i * (H + T) + 3), t, (240, 240, 240), F)
o.save(D + "/stone-round2-2026-12-23.jpg", quality=86); print(o.size)
