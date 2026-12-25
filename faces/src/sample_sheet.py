"""python sample_sheet.py <out.jpg> - six samples, 3 skins, shade and distance; writes faces/png-young and faces/png-npc."""
import os, sys
from npc import *
from young_sheet import PNG, OLD, SK, IR, shade
from mock import *
NP = os.path.join(os.path.dirname(PNG), "png-npc"); os.makedirs(NP, exist_ok=True)
ROWS = ["YM1", "YF2", "AM1", "Kid_F1", "Boss_M1", "Shopkeeper_F1"]
c = 400
il, ir = Image.open(OLD + "/Iris_Left.png"), Image.open(OLD + "/Iris_Right.png")
W = Image.new("RGB", (c * 5, c * len(ROWS)), (74, 70, 66)); d = ImageDraw.Draw(W)
for r, n in enumerate(ROWS):
    L = npc(n) if n in NPC else layers(n)
    for k, im in L.items():
        im.save(f"{NP if n in NPC else PNG}/{k}.png", optimize=True)
    hair = NPC[n][4] if n in NPC else (44, 34, 32)
    ic = IR.get(n, (96, 84, 62))
    for q in range(3):
        LL = [L[n + "_Face"], tint(L[n + "_Brows"], hair)] if n in NPC else [tint(il, ic), tint(ir, ic), L[n + "_Eye_Left"], L[n + "_Eye_Right"], tint(L[n + "_Brows"], hair), L[n + "_Mouth"]]
        face = stack(LL, SK[q]); h = head(face, c); W.paste(h, (q * c, r * c))
        if q == 2:
            W.paste(shade(h).resize((c // 2, c // 2), Image.LANCZOS), (3 * c, r * c)); W.paste(far(face, 36, 5), (3 * c + 10, r * c + c // 2 + 10))
        if q == 0:
            W.paste(far(face, 36, 5), (3 * c + c // 2 + 10, r * c + 10))
    if n not in NPC:
        T = ytalk(3, YOUNG[n]["mouth"][1])
        W.paste(head(stack([L[n + "_Blink_Left"], L[n + "_Blink_Right"], tint(L[n + "_Brows"], (150, 96, 56)), T], SK[1]), c), (4 * c, r * c))
    d.text((8, r * c + 4), n, fill=(230, 220, 205))
for i in (2, 3, 4):
    ytalk(i, "broad").save(f"{PNG}/Talk{i}_broad.png", optimize=True)
W.save(sys.argv[1], quality=92)