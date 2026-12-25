"""python paint_sheet.py final <out.jpg> - render, test, pack and picture.
python paint_sheet.py try <out.jpg> [names] - each marking on young, adult, old (light, mid, dark), then all three at 60 px."""
import sys
from fam_sheet import *
from warpaint import MARK, marking


def small(h, px=60, z=1):
    return h.resize((px, px), Image.LANCZOS).resize((px * z, px * z), Image.NEAREST)


def mj(n):
    return n, marking(n)


def trial(out, names, c=330):
    with Pool(5) as p:
        P_ = dict(p.map(mj, names))
    W = Image.new("RGB", (c * 3 + 270, c * len(names)), (58, 55, 52)); d = ImageDraw.Draw(W)
    who = [("M4", "F13", "M7"), ("F2", "M8", "F12"), ("M13", "F3", "M2"), ("F8", "M5", "F19"), ("M9", "F17", "M16")]
    for i, n in enumerate(names):
        for q in range(3):
            h = head(face(who[i % 5][q], AGES[q], SK[q], under=[P_[n]]), c, bg=(58, 55, 52)); W.paste(h, (q * c, i * c))
            W.paste(small(h), (3 * c + 10 + q * 66, i * c + 20))
            if q != 1:
                W.paste(small(h, 60, 2), (3 * c + 10 + (q // 2) * 126, i * c + 100))
        d.text((6, i * c + 3), n, fill=(235, 225, 210))
    W.save(out, quality=91)


def final(out):
    """Render all 16, test them, rebuild only the marking sheets and the two bosses, draw the picture."""
    import json, npc_own
    OV, SH, NP = (os.path.join(ROOT, d) for d in ("png-overlays", "png-sheets", "png-npc"))
    with Pool(5) as p:
        P_ = dict(p.map(mj, list(MARK)))
    ball = np.zeros((OUT, OUT), bool); f = Face(1)
    for s in (0, 1):
        f.flip = bool(s); ball |= np.asarray(f.circle(282, 159.5, 26).resize((OUT, OUT))) > 60
        for D in (EM, EF):
            for e in D.values():
                for a in AGES:
                    q = eage(e, a); ball |= np.asarray(f.shape_mask(q["up"], q["low"]).resize((OUT, OUT))) > 60
    for n, m in P_.items():
        a = np.asarray(m)[..., 3]; assert max(a[0].max(), a[-1].max(), a[:, 0].max(), a[:, -1].max()) == 0, n
        k = int(((a > 20) & ball).sum()); print(n, "touches an eye:" if k else "clear", k or "")
        m.save(f"{OV}/Mark_{n}.png", optimize=True)
    idx = json.load(open(f"{SH}/index.json")); B_ = npc_own.build()

    def sheet(name, ims, names):
        W = np.zeros((1024, 1024, 4), np.uint8)
        for i, q in enumerate(ims):
            W[i // 2 * 512:i // 2 * 512 + 512, i % 2 * 512:i % 2 * 512 + 512] = np.asarray(q.convert("RGBA"))
        Image.fromarray(W, "RGBA").save(f"{SH}/{name}.png", optimize=True); idx["sheets"][name] = names
    N_ = list(MARK)
    for i in range(0, 16, 4):
        sheet(f"Marks_{i // 4 + 1}", [P_[n] for n in N_[i:i + 4]], ["Mark_" + n for n in N_[i:i + 4]])
    BO = ["Boss_M3", "Boss_F1"]
    for n in BO:
        for k, q in zip(("Face", "Brows"), B_[n][:2]):
            if k == "Face":
                q.save(f"{NP}/{n}_Face.png", optimize=True)
    sheet("Npc_5", [Image.open(f"{NP}/{n}_{k}.png") for n in BO for k in ("Face", "Brows")], [f"{n}_{k}" for n in BO for k in ("Face", "Brows")])
    json.dump(idx, open(f"{SH}/index.json", "w"), indent=1)
    from PIL import ImageFont
    c, bg, ink = 330, (58, 55, 52), (230, 220, 205); ft = ImageFont.truetype("arialbd.ttf", 17)
    who = ["F8", "M7", "M13", "F3", "M10", "F9", "F14", "M5", "F20", "M16", "F13", "M20", "M8", "F12", "F17", "M2"]; sk = [0, 2, 3, 4, 1, 0, 2, 3, 4, 0, 1, 3, 2, 0, 4, 1]
    W = Image.new("RGB", (c * 4, 4 * c + 30 + 3 * 74 + c + 34), bg); d = ImageDraw.Draw(W)
    for i, n in enumerate(N_):
        W.paste(head(face(who[i], AGES[i % 3], SK[sk[i]], under=[P_[n]]), c, bg=bg), (i % 4 * c, i // 4 * c)); d.text((i % 4 * c + 26, i // 4 * c + 2), n, fill=ink, font=ft)
        for q in range(3):
            W.paste(small(head(face(who[i], AGES[q], SK[q], under=[P_[n]]), c, bg=bg), 66), (14 + i * 81, 4 * c + 30 + q * 74))
    d.text((26, 4 * c + 4), "Same 16 at game size: light, mid, dark", fill=ink, font=ft)
    y = 4 * c + 30 + 3 * 74 + 30
    for i, n in enumerate(BO):
        for q in (0, 1):
            W.paste(head(stack([B_[n][0], tint(B_[n][1], B_[n][2])], SK[(1, 2)[q] if i else (3, 4)[q]]), c, bg=bg), ((i * 2 + q) * c, y))
        d.text((i * 2 * c + 26, y - 22), n.replace("_", " "), fill=ink, font=ft)
    W.save(out, quality=92); print(W.size)


if __name__ == "__main__":
    if sys.argv[1] == "final":
        final(sys.argv[2])
    else:
        trial(sys.argv[2], sys.argv[3:] or list(MARK))
