"""One-off: turns night.py / night2.py into the calm, per-village version."""
import re
from PIL import Image, ImageEnhance
from base import D
def sub(t, pairs):
    for a, b in pairs:
        if a not in t: print("MISSING", a[:70])
        t = t.replace(a, b)
    return t
R = D.parent
for v in ("leaf", "sand", "mist", "cloud", "stone", "whirlpool"):
    Image.open(R/f"world-art/leaf/marks/village_{v}.png").resize((512, 512), Image.LANCZOS).save(D/f"t/mark_{v}.png")
def crop(src, out, box=None):
    m = Image.open(src).convert("RGB"); m = m.crop(box) if box else m; w, h = m.size; W = min(w, h*16/9); H = W*9/16
    m = m.crop((int((w-W)/2), int((h-H)/2), int((w+W)/2), int((h+H)/2))).resize((1920, 1080), Image.LANCZOS); m.save(D/"t"/out, quality=92)
crop(R/"world-art/sand/chk_k2.jpg", "bg_sand_day.jpg"); crop(R/"world-art/sand/chk_k1.jpg", "bg_sand_street.jpg")

t = (D/"night.py").read_text(encoding="utf-8")
t = sub(t, [
 ('BONE, DIM, RED, BLUE = "#E9E1D0", "rgba(233,225,208,.56)", "#B3261C", "#5E93B4"', 'from theme import *\nBONE, DIM, BLUE = "#DCD4C3", "rgba(220,212,195,.60)", CHAKRA'),
 # menu
 ('b += ink(x-46, 902, 440, 92, "s1", RED, "opacity:.95")', 'b += ink(x-6, 972, 330, 11, "line", RED)'),
 ('"Tadao Senju, genin of the Leaf. Last seen at the Bamboo Tea House."', 'f"{NAME}, {RANK} of {VNAME}. Last seen at {PLACE}."'),
 # hud
 ('"linear-gradient(180deg,#D2382B,#8F1B14)"', 'f"linear-gradient(180deg,{LIFE},{LIFE2})"'),
 ('"line", "#7DB6D8")', '"line", CHAKRA)'), ('ink(cx-w/2, 893, w, 40, "s2", "rgba(8,9,12,.72)")', 'ink(cx-w/2, 899, w, 28, "s2", "rgba(8,9,12,.78)")'),
 ('top:893px;width:{w*.74}px;height:40px', 'top:899px;width:{w*.74}px;height:28px'), ('ink(0, 0, w, 40, "s2"', 'ink(0, 0, w, 28, "s2"'),
 ('rgba(6,7,11,.72) 0,rgba(6,7,11,.0) 21%', 'rgba(6,7,11,.80) 0,rgba(6,7,11,.0) 24%'),
 ('src="../t/bg_day.jpg" style="width:1920px;height:1080px"', 'src="../t/bg_\'+DAY+\'.jpg" style="width:1920px;height:1080px;filter:saturate(.92)"'),
 ('"Shrine Hill"', 'PLACE'), ('"Count the gates; they never come out the same"', 'LINE'),
 ('background:#C23327', 'background:{LIFE}'), ('background:#7DB6D8', 'background:{CHAKRA}'), ('color:#D9B469', 'color:#B79C6B'),
 ('RED if i == 0 else "rgba(9,10,14,.8)"', '"rgba(9,10,14,.0)"'), ('txt(1320, 647+i*52, s, T+"font-size:26px;")', 'txt(1300, 647+i*52, s, T+f"font-size:26px;opacity:{1 if i==0 else .62}")+(ink(1296, 678, 172, 9, "line", RED) if i==0 else "")'),
 # pack
 ('bg_leaf_street.jpg" style="width:1920px;height:1080px;filter:blur(7px) brightness(.48) saturate(.8)', 'bg_\'+DUSK+\'.jpg" style="width:1920px;height:1080px;filter:blur(9px) brightness(.32) saturate(.5)'),
 ('rgba(232,150,80,.30)', 'rgba(200,170,140,.10)'), ('"rgba(179,38,28,.34)"', 'GLOW'), ('brightness(1.22)', 'brightness(1.02)'),
 ('if i == 0: b += ink(x-34, 72, 168, 66, "s1", RED)', 'if i == 0: b += ink(x-6, 128, 96, 9, "line", RED)'),
 ('"rgba(179,38,28,.72)" if on else "rgba(70,76,88,.34)"', 'acc(.42) if on else "rgba(70,76,88,.26)"'),
])
(D/"night.py").write_text(t, encoding="utf-8")

t = (D/"night2.py").read_text(encoding="utf-8")
t = sub(t, [
 ('from night import T, S, SH, BONE, DIM, RED, BLUE', 'from night import *'), ('GOLD = "#D9B469"\n', 'GOLD = "#B79C6B"\n'),
 ('blur(7px) brightness(.46) saturate(.8)', 'blur(9px) brightness(.32) saturate(.5)'), ('rgba(232,150,80,.24)', 'rgba(200,170,140,.09)'),
 ('if s == on: b += ink(x-34, 72, 206 if len(s) > 5 else 168, 66, "s1", RED)', 'if s == on: b += ink(x-6, 128, 34+len(s)*17, 9, "line", RED)'),
 ('RED if main else "rgba(233,225,208,.78)"', 'acc(.95) if main else "rgba(220,212,195,.62)"'),
 ('back("leaf_gate", glow="78% 46%")', 'back(DUSK, glow="78% 46%")'), ('"Tadao Senju", T', 'NAME, T'), ('("Village", "Leaf"), ("Clan", "Senju"), ("Rank", "Genin")', '("Village", VTITLE), ("Clan", CLAN), ("Rank", RANK.capitalize())'),
 ('ink(1250, 250, 470, 470, "blot1", "rgba(179,38,28,.82)")+leaf(1370, 356, 236, BONE, 5)', 'ink(1236, 236, 500, 500, "blot1", acc(.17))+(ink(1336, 330, 300, 300, MARK, "rgba(220,212,195,.86)") if MARK else "")'),
 ('back("splashless" if 0 else "rainplate", wash=1560)', 'back(DUSK, wash=1560)'),
 ('b += ink(92, y-14, 430, 128, "s3", RED)', 'b += ink(92, y-8, 430, 112, "s3", SEL)'), ('ink(576, y+2, 220, 44, "s1", "rgba(179,38,28,.9)")', 'ink(594, y+38, 110, 9, "line", RED)'),
 ('color:#8CC3E2', 'color:#8FB0C2'), ('ink(700, 860, 330, 80, "s1", RED)+', 'ink(738, 920, 170, 11, "line", RED)+'),
 ('brightness(1.2)")+txt(1330, 668', 'brightness(1.0)")+txt(1330, 668'),
 ('back("leaf_street", True, 1240)', 'back(DUSK, True, 1300)'), ('ink(x0-46, y-4, 880, 98, "s2", "rgba(179,38,28,.9)")', 'ink(x0-46, y+2, 880, 86, "s2", SEL)'),
 ('ink(170, 200, 720, 720, "blot4", "rgba(179,38,28,.30)")', 'ink(170, 200, 720, 720, "blot4", GLOW)'), ('brightness(1.22)', 'brightness(1.02)'),
 ('back("leaf_gate", wash=1500)', 'back(DUSK, wash=1500)'), ('"Leaf. Three slips', 'VTITLE+". Three slips'), ('ink(84, y-8, 960, 98, "s2", "rgba(179,38,28,.9)")', 'ink(84, y-2, 960, 86, "s2", SEL)'),
 ('color:#C9352A;', 'color:rgba(220,212,195,.88);'), ('back("rainplate", wash=1640)', 'back(DUSK, wash=1640)'),
 ('ink(430, y+4, 92, 40, "s1", RED) if on', 'ink(446, y+35, 46, 8, "line", RED) if on'), ('ink(x-26, y-2, 320, 54, "s1", "rgba(179,38,28,.9)")', 'ink(x-6, y+38, 300, 9, "line", RED)'),
 ('src="../t/bg_day.jpg" style="width:1920px;height:1080px;filter:blur(3px) grayscale(.85) brightness(.34)"', 'src="../t/bg_\'+DAY+\'.jpg" style="width:1920px;height:1080px;filter:blur(4px) grayscale(.9) brightness(.22)"'),
 ('ink(560, 330, 860, 250, "s3", "rgba(150,26,20,.92)")', 'ink(700, 520, 520, 14, "line", LIFE)'),
])
t = re.sub(r'txt\(1236, 760, "Fire".*?text-align:center;"\)\n    b \+= txt\(1496.*?\n', 'txt(1236, 742, VTITLE if MARK else "No village", T+SH+"font-size:46px;width:500px;text-align:center;")+txt(1236, 802, "nature: fire, the second still asleep", S+SH+"font-size:22px;width:500px;text-align:center;")\n', t, flags=re.S)
(D/"night2.py").write_text(t, encoding="utf-8")
