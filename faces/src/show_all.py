"""Shows the existing face files at full size (512 px each). Draws nothing new."""
import sys, os, glob
from fam_sheet import *
from PIL import ImageFont
O = os.path.join(ROOT, "show"); os.makedirs(O, exist_ok=True); C = 512; BG = (58, 55, 52)
F = ImageFont.truetype("arialbd.ttf", 26)
def sheet(out, items, cols):
    W = Image.new("RGB", (cols*C, -(-len(items)//cols)*(C+34)), BG); d = ImageDraw.Draw(W)
    for i, (t, fn) in enumerate(items):
        x, y = i%cols*C, i//cols*(C+34); W.paste(head(fn(), C, bg=BG), (x, y+30)); d.text((x+34, y+8), t, font=F, fill=(232, 222, 206))
    W.save(os.path.join(O, out), quality=93); print(out, W.size)
AG = dict(Y="young", A="adult", O="old"); sk = lambda i: SK[(0, 3, 1, 4, 2)[i%5]]
P = lambda p: Image.open(p).convert("RGBA")
which = sys.argv[1]
if which[0] in "MF":
    g, a = which[0], int(which[1:]); nm = "Male" if g == "M" else "Female"
    sheet(f"{'1-male' if g=='M' else '2-female'}-{a}-{a+4}.jpg", [(f"{nm} {n} {AG[q]}", lambda n=n, q=q: face(f"{g}{n}", q, sk(n-1))) for n in range(a, a+5) for q in AGES], 3)
elif which == "npc":
    import re, npc_own, inspect
    hair = {m[0]: tuple(map(int, m[1].split(","))) for m in re.findall(r'"?((?:Kid|Rogue|Boss|Shopkeeper)_[MF]\d)"?.*?\((\d+, \d+, \d+)\)\)', open("npc.py", encoding="utf8").read()+open("npc_own.py", encoding="utf8").read())}
    N = sorted({os.path.basename(f)[:-9] for f in glob.glob(ROOT+"/png-npc/*_Face.png")}); print({n: hair.get(n) for n in N})
    sheet("3-npc.jpg", [(n.replace("_", " "), lambda n=n, i=i: stack([P(f"{ROOT}/png-npc/{n}_Face.png"), tint(P(f"{ROOT}/png-npc/{n}_Brows.png"), hair.get(n, (60, 46, 40)))], sk(i))) for i, n in enumerate(N)], 4)
elif which == "scars":
    S = [f"Scar_{p}_{s}" for p in ("Brow", "Cheek", "Eye", "Jaw", "Lip", "Nose", "Slash") for s in ("Fresh", "Stitched", "Healed")]; who = ["M1", "F4", "M7", "F2", "M8", "F9", "M14"]
    sheet("4-scars.jpg", [(n[5:].replace("_", " ").lower(), lambda n=n, i=i: face(who[i//3], "A", SK[(0, 3, 1)[i//3%3]], over=[P(f"{ROOT}/png-overlays/{n}.png")])) for i, n in enumerate(S)], 3)
else:
    M = "Vigil OathLine Tally DrawnBlade Ridge BloodBand Mourning HawkWings StormCrescents GauntCheeks Silence NightBand GraveJaw TwoFaces Struck Executioner".split(); wm = ["M3", "F3", "M10", "F8", "M5", "F13", "M16", "F20", "M2", "F1", "M18", "F6", "M9", "F12", "M20", "F11"]
    sheet("5-markings.jpg", [(re_, lambda n=n, i=i: face(wm[i], "YAO"[i%3], sk(i), under=[P(f"{ROOT}/png-overlays/Mark_{n}.png")])) for i, n in enumerate(M) for re_ in ["".join((" "+c.lower()) if c.isupper() and k else c for k, c in enumerate(n))]], 4)
