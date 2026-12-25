"""python pack.py <contact.jpg> - pack the layers into 1024 px sheets of four 512 px cells (faces/png-sheets), test the round trip, draw the contact sheet.
Cells: 1 top left, 2 top right, 3 bottom left, 4 bottom right -> UVScale (0.5, 0.5), UVOffset (0|0.5, 0|0.5)."""
import sys, json
from over_sheet import *
SH = os.path.join(ROOT, "png-sheets"); os.makedirs(SH, exist_ok=True)
NP = os.path.join(ROOT, "png-npc")
index = {}


def sheet(name, cells):
    W = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    a = np.zeros((1024, 1024, 4), np.uint8)
    for i, p in enumerate(cells):
        q = np.asarray(Image.open(p).convert("RGBA")); assert q.shape == (512, 512, 4), p
        assert max(q[0, :, 3].max(), q[:, 0, 3].max(), q[:, -1, 3].max()) == 0, ("ink on the cell border", p)
        a[i // 2 * 512:i // 2 * 512 + 512, i % 2 * 512:i % 2 * 512 + 512] = q
    Image.fromarray(a, "RGBA").save(f"{SH}/{name}.png", optimize=True)
    back = np.asarray(Image.open(f"{SH}/{name}.png"))
    assert (back == a).all(); index[name] = [os.path.basename(p)[:-4] for p in cells]


if __name__ == "__main__":
    for g, D, MMM in (("M", EM, MM), ("F", EF, MF)):
        for a in AGES:
            for n in D:
                sheet(f"Eye_{g}{n}{a}", [f"{CELL}/Eye_{g}{n}{a}_{k}.png" for k in ("OpenLeft", "OpenRight", "BlinkLeft", "BlinkRight")])
            for n in MMM:
                sheet(f"Mouth_{g}{n}{a}", [f"{CELL}/Mouth_{g}{n}{a}.png"] + [f"{CELL}/Talk{i}_{MMM[n][1]}_{a}.png" for i in (2, 3, 4)])
        for n in (FM if g == "M" else FF):
            sheet(f"Brow_{g}{n}", [f"{CELL}/Brow_{g}{n}{a}.png" for a in AGES])
    for p in PLACE:
        sheet(f"Scar_{p}", [f"{OV}/Scar_{p}_{s}.png" for s in STAGE])
    M_ = list(MARK)
    for i in range(0, 16, 4):
        sheet(f"Marks_{i // 4 + 1}", [f"{OV}/Mark_{m}.png" for m in M_[i:i + 4]])
    NEW = ["Kid_M1", "Kid_M2", "Kid_F2", "Rogue_M1", "Rogue_M2", "Rogue_F1", "Rogue_F2", "Boss_M2", "Boss_M3", "Boss_F1", "Boss_F2"]
    for i in range(0, len(NEW), 2):
        sheet(f"Npc_{i // 2 + 1}", [f"{NP}/{n}_{k}.png" for n in NEW[i:i + 2] for k in ("Face", "Brows")])
    fam = {"Male": {n: dict(eye=v[0], mouth=v[1]) for n, v in FM.items()}, "Female": {n: dict(eye=v[0], mouth=v[1]) for n, v in FF.items()}}
    json.dump(dict(sheets=index, families=fam), open(os.path.join(ROOT, "png-sheets", "index.json"), "w"), indent=1)
    from collections import Counter
    print(len(index), Counter(k.split("_")[0] for k in index), round(sum(os.path.getsize(f"{SH}/{k}.png") for k in index) / 1e6, 1), "MB")
    for g, F_ in (("M", FM), ("F", FF)):
        assert len({(v[0], v[1]) for v in F_.values()}) == 20, "two families share eyes and mouth"
    # ---- contact sheet
    c = 226; W0 = c * 6 + 42; H1 = 20 * (c + 16) + 34; cs = (W0 - 20) // 7; cm = (W0 - 20) // 8; H = H1 + 30 + 3 * cs + 30 + 2 * cm + 30 + 2 * cm + 10
    bg = (58, 55, 52); W = Image.new("RGB", (W0, H), bg); d = ImageDraw.Draw(W); ink = (228, 218, 203)
    from PIL import ImageFont
    ft = ImageFont.truetype("arial.ttf", 13); fh = ImageFont.truetype("arialbd.ttf", 19)
    d.text((12, 6), "MALE   Young / Adult / Old", fill=ink, font=fh); d.text((c * 3 + 34, 6), "FEMALE   Young / Adult / Old", fill=ink, font=fh)
    sk = (0, 3, 1, 4, 2)
    for n in range(1, 21):
        for h, g in enumerate("MF"):
            x, y = 6 + h * (c * 3 + 28), 32 + (n - 1) * (c + 16)
            for q, a in enumerate(AGES):
                W.paste(head(face(f"{g}{n}", a, SK[sk[(n - 1 + 2 * h) % 5]]), c, bg=bg), (x + q * c, y + 12))
            d.text((x + 4, y + 2), f"{'Male' if g == 'M' else 'Female'} {n}", fill=ink, font=ft)
    y = H1; d.text((12, y), "SCARS (overlay)   rows: fresh, stitched, healed", fill=ink, font=fh); y += 28
    who = ["M1", "F4", "M7", "F2", "M8", "F9", "M14"]
    for i, p in enumerate(PLACE):
        for k, s in enumerate(STAGE):
            W.paste(head(face(who[i], AGES[(i + k) % 3], SK[(0, 1, 2)[(i + k) % 3]], over=[ov(f"Scar_{p}_{s}")]), cs, bg=bg), (10 + i * cs, y + k * cs)); d.text((14 + i * cs, y + k * cs), p, fill=ink, font=ft)
    y += 3 * cs + 2; d.text((12, y), "MARKINGS (overlay)", fill=ink, font=fh); y += 28
    wm = ["M3", "F3", "M10", "F8", "M5", "F13", "M16", "F20", "M2", "F1", "M18", "F6", "M9", "F12", "M20", "F11"]
    for i, m in enumerate(MARK):
        W.paste(head(face(wm[i], AGES[i % 3], SK[(0, 2, 1, 4, 3)[i % 5]], under=[ov("Mark_" + m)]), cm, bg=bg), (10 + i % 8 * cm, y + i // 8 * cm)); d.text((14 + i % 8 * cm, y + i // 8 * cm), m, fill=ink, font=ft)
    y += 2 * cm + 2; d.text((12, y), "KID, ROGUE, BOSS (own faces, scars drawn in)", fill=ink, font=fh); y += 28
    import npc_own; HA = {n: v[2] for n, v in npc_own.build().items()} | {"Kid_F1": (112, 70, 42), "Boss_M1": (52, 46, 48)}
    for i, n in enumerate(["Kid_F1"] + NEW[:7] + ["Boss_M1"] + NEW[7:]):
        L = [Image.open(f"{NP}/{n}_Face.png").convert("RGBA"), tint(Image.open(f"{NP}/{n}_Brows.png").convert("RGBA"), HA[n])]
        W.paste(head(stack(L, SK[(0, 3, 1, 4, 2)[i % 5]]), cm, bg=bg), (10 + i % 8 * cm, y + i // 8 * cm)); d.text((14 + i % 8 * cm, y + i // 8 * cm), n.replace("_", " "), fill=ink, font=ft)
    W.save(sys.argv[1], quality=90); print(W.size)