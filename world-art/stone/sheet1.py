import sys
from PIL import Image
T = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-'
F = '1798049615132-ldo0zu 1798049240958-mjmw0e 1798049816109-gkxu8r 1798049095780-0a97mo 1798049381585-fdekj5 1798049818352-mvrdie 1798048171552-rrpdxe 1798049737966-1j9zyz 1798049556399-t3969e 1798049817218-0eg23a'.split()
W, H, G = 1200, 643, 8
S = Image.new('RGB', (2 * W + G, 5 * H + 4 * G), (20, 18, 16))
for i, f in enumerate(F): S.paste(Image.open(T + f + '.jpg').convert('RGB').resize((W, H), Image.LANCZOS), ((i % 2) * (W + G), (i // 2) * (H + G)))
S.save(r'C:\Users\matvo\Documents\Claude Game\world-art\stone\stone-round1-2026-12-23.jpg', quality=88); print(S.size)
