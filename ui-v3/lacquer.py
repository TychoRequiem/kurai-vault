"""Direction 3, Black lacquer and gold leaf: the formal, precious look of a clan house."""
import sys; from base import *
G, GL, RED = "#D8AE62", "rgba(216,174,98,.62)", "#A3231B"
C = f"font-family:Jos;letter-spacing:2.5px;color:{G};"; T = "font-family:Acc;color:#F6EAD0;"; S = "font-family:Sans;color:rgba(241,227,194,.8);"
_n = [0]
def clouds(x, y, w, h, bars, style=""):
    """gold-leaf cloud bands: bars = (x, y, w, h) joined into one shape"""
    _n[0] += 1; i = _n[0]; r = "".join(f'<rect x="{a}" y="{b}" width="{c}" height="{d}" rx="{d/2}"/>' for a, b, c, d in bars)
    return f'<svg class="a" style="left:{x}px;top:{y}px;filter:drop-shadow(0 8px 12px rgba(0,0,0,.6));{style}" width="{w}" height="{h}"><defs><clipPath id="c{i}">{r}</clipPath></defs><g stroke="#3a210c" stroke-width="7" fill="none">{r}</g><image href="../t/gold.jpg" width="{max(w,1400)}" height="{max(h,900)}" preserveAspectRatio="xMidYMid slice" clip-path="url(#c{i})"/></svg>'
def lac(x, y, w, h, inner="", r=4, extra=""):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;background:linear-gradient(165deg,rgba(255,255,255,.13) 0,rgba(255,255,255,.03) 26%,transparent 27%),url(../t/lacquer.jpg);box-shadow:0 12px 26px rgba(0,0,0,.55),inset 0 0 0 1px rgba(0,0,0,.8),inset 0 0 0 3px {GL},inset 0 0 0 4px rgba(0,0,0,.7);{extra}">{inner}</div>'
def crest(x, y, s, bg=True):
    r = f'<div class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#3a1712,#120909 62%);box-shadow:0 8px 16px rgba(0,0,0,.6),inset 0 0 0 2px #1a0f08,inset 0 0 0 5px {G},inset 0 0 0 7px #1a0f08"></div>' if bg else ""
    return r+leaf(x+s*.24, y+s*.22, s*.54, "#E7C27A", 6)
rule = lambda x, y, w: box(x, y, w, 2, f"background:linear-gradient(90deg,{G},transparent)")

def menu():
    b = '<img class="f" src="../t/bg_leaf_street.jpg" style="width:1920px;height:1080px;left:150px;filter:brightness(.98) saturate(.95)">'
    b += '<div class="a" style="left:0;top:0;width:640px;height:1080px;background:url(../t/lacquer.jpg)"></div><div class="a" style="left:0;top:0;width:640px;height:1080px;background:linear-gradient(100deg,rgba(255,255,255,.10),transparent 34%)"></div>'
    b += clouds(-60, -30, 1500, 260, [(0, 0, 1180, 66), (0, 58, 860, 62), (0, 112, 640, 54), (300, -20, 900, 60)]) + clouds(-60, 850, 1500, 300, [(0, 96, 760, 62), (0, 150, 1120, 66), (0, 208, 1360, 80), (420, 60, 260, 50)])
    b += '<div class="a" style="left:120px;top:262px"><div class="ink" style="width:420px;height:170px;-webkit-mask-size:contain;mask-size:contain;-webkit-mask-image:url(../t/logo.png);mask-image:url(../t/logo.png);background:url(../t/gold.jpg) -300px -60px;filter:brightness(1.28)"></div></div>'
    for i, s in enumerate(["ENTER THE VILLAGE", "RECORDS", "SETTINGS", "CREDITS"]):
        y = 458+i*86; on = i == 0
        if on: b += leaf(74, y+4, 38, "#E7C27A", 8) + rule(126, y+54, 420)
        b += txt(126, y+8, s, C+f"font-size:{35 if on else 30}px;color:{'#F6DFA8' if on else 'rgba(216,174,98,.72)'}")
    b += txt(126, 818, "Tadao Senju, genin of the Leaf", S+"font-size:22px;")
    return b
ITEMS = [("item_katana.png", ""), ("item_kunai.png", "24"), ("item_tag.png", "6"), ("item_bandage.png", "3"), ("item_rice.png", "2"), ("item_scroll.png", "")]
def hud():
    b = '<img class="f" src="../t/bg_day.jpg" style="width:1920px;height:1080px"><div class="f" style="background:radial-gradient(ellipse at 50% 45%,transparent 62%,rgba(4,5,9,.4) 100%)"></div>'
    b += lac(640, 876, 700, 58, r=29)
    b += box(730, 890, 590, 17, "background:#0a0607;border-radius:9px;box-shadow:inset 0 2px 4px #000", '<div style="width:74%;height:17px;border-radius:9px 2px 2px 9px;background:linear-gradient(180deg,#E0503A,#8E1B14 70%);box-shadow:inset 0 2px 2px rgba(255,210,180,.5)"></div>')
    b += box(730, 913, 540, 8, "background:#0a0607;border-radius:4px", '<div style="width:58%;height:8px;border-radius:4px;background:linear-gradient(180deg,#9FD0E6,#3F7898)"></div>')
    b += crest(610, 850, 108) + txt(1356, 890, "286", T+"font-size:36px;text-shadow:0 2px 8px #000")
    for i, (src, n) in enumerate(ITEMS):
        x = 640+i*108; on = i == 0
        b += lac(x, 952-(8 if on else 0), 98, 98, img(8, 8, 82, src, "filter:drop-shadow(0 6px 5px #000) brightness(1.15)")+txt(9, 5, str(i+1), C+"font-size:16px;letter-spacing:0;")+(txt(56, 72, n, "font-family:Sans;font-size:18px;color:#F1E3C2;width:33px;text-align:right;text-shadow:0 1px 3px #000") if n else ""), 6, f"box-shadow:0 10px 18px rgba(0,0,0,.55),inset 0 0 0 {3 if on else 2}px {'#F0CB80' if on else 'rgba(216,174,98,.42)'};" + (f"background:radial-gradient(circle at 50% 60%,#6d1a14,#1a0909);" if on else ""))
    b += txt(1356, 984, "1,240 ryo", T+"font-size:25px;text-shadow:0 2px 8px #000")
    b += clouds(690, 40, 560, 130, [(60, 12, 430, 42), (0, 48, 520, 60), (130, 92, 330, 30)]) + txt(690, 86, "SHRINE HILL", "font-family:Jos;letter-spacing:7px;font-size:40px;color:#2a1306;width:530px;text-align:center;")
    for i, (n, l, c) in enumerate([("Sana Miyajima", .9, .7), ("Daigo", .42, .85)]):
        b += lac(34, 424+i*84, 290, 70, txt(20, 8, n, T+"font-size:24px")+box(20, 44, 250, 7, "background:#000;border-radius:4px", f'<div style="width:{l*100}%;height:7px;border-radius:4px;background:#C5402F"></div>')+box(20, 55, 250, 3, "background:#000", f'<div style="width:{c*100}%;height:3px;background:#7DB6D8"></div>'), 6)
    for i, (n, t, p) in enumerate([("Wind Stream", "4", .45), ("Great Fire Ball", "9", .8)]):
        x = 44+i*124; b += f'<div class="a" style="left:{x}px;top:944px;width:78px;height:78px;border-radius:50%;background:conic-gradient({G} {p*360}deg,#1a0f0a 0);box-shadow:0 8px 14px rgba(0,0,0,.55)"></div><div class="a" style="left:{x+5}px;top:949px;width:68px;height:68px;border-radius:50%;background:#120a0a"></div>' + txt(x, 962, t, T+"font-size:36px;width:78px;text-align:center") + txt(x-10, 1030, n, S+"font-size:17px;color:#F1E3C2;text-shadow:0 1px 4px #000;width:98px;text-align:center;white-space:normal;line-height:19px;")
    b += lac(1270, 456, 560, 280, txt(40, 32, "A STRANGER", C+"font-size:23px")+rule(40, 66, 300)+txt(40, 84, "Gate closes at dark. You have a name, or<br>do I write down the headband?", T+"font-size:28px;line-height:37px")+box(28, 176, 504, 42, f"background:linear-gradient(90deg,{RED},transparent)")+txt(44, 181, "Give your name", T+"font-size:26px")+txt(44, 226, "Say nothing", T+"font-size:26px;opacity:.62"), 6)
    return b
def pack():
    b = '<img class="f" src="../t/bg_leaf_street.jpg" style="width:1920px;height:1080px;filter:blur(9px) brightness(.36) saturate(.8);transform:scale(1.05)">'
    b += lac(96, 84, 1728, 912, "", 14) + clouds(60, 40, 1500, 170, [(0, 8, 620, 50), (0, 52, 400, 44), (200, -12, 700, 42)]) + clouds(900, 900, 1000, 170, [(420, 10, 540, 44), (250, 48, 720, 58), (560, -16, 260, 40)])
    for i, s in enumerate(["PACK", "RECORD", "JUTSU", "SQUAD", "WORLD"]):
        x = 176+i*182; b += txt(x, 182, s, C+f"font-size:27px;color:{'#F6DFA8' if i==0 else 'rgba(216,174,98,.5)'}") + (box(x, 218, 74, 3, f"background:{G}") if i == 0 else "")
    its = [("item_katana.png", "Katana", ""), ("item_kunai.png", "Kunai", "24"), ("item_tag.png", "Seal tag", "6"), ("item_bandage.png", "Bandage", "3"), ("item_rice.png", "Rice ball", "2"), ("item_scroll.png", "Sealed scroll", ""), ("item_kunai.png", "Old kunai", "1"), ("item_tag.png", "Blank tag", "11")]
    for i, (src, n, c) in enumerate(its):
        x, y = 172+(i % 4)*224, 256+(i//4)*296; on = i == 1
        b += f'<div class="a" style="left:{x}px;top:{y}px;width:208px;height:226px;border-radius:8px;background:radial-gradient(circle at 50% 42%,{"#8f241a,#3a0d0a" if on else "#4a1410,#1c0807"});box-shadow:inset 0 14px 26px rgba(0,0,0,.8),inset 0 0 0 2px #0a0405,0 0 0 {3 if on else 2}px {"#F0CB80" if on else "rgba(216,174,98,.5)"},0 0 0 7px #0d0809,0 0 0 8px rgba(216,174,98,.26)"></div>'
        b += img(x+22, y+30, 164, src, "filter:drop-shadow(0 16px 10px rgba(0,0,0,.8)) brightness(1.18)") + txt(x, y+238, n, T+f"font-size:28px;width:208px;text-align:center;opacity:{1 if on else .7}") + (txt(x+148, y+10, c, "font-family:Sans;font-size:22px;color:#F1E3C2;width:48px;text-align:right") if c else "")
    b += box(1108, 250, 2, 580, f"background:linear-gradient(180deg,transparent,{GL},transparent)")
    b += img(1240, 214, 400, "item_kunai.png", "filter:drop-shadow(0 30px 22px #000) brightness(1.2)") + txt(1168, 616, "Kunai", T+"font-size:60px") + txt(1346, 646, "24 in the pouch, slot 2", S+"font-size:22px") + rule(1168, 694, 520)
    b += txt(1168, 712, "Iron, weighted at the ring. Good in the hand, better in someone else's shoulder.", T+"font-size:30px;line-height:40px;opacity:.92", 580) + txt(1168, 816, "E &nbsp;HOLD &nbsp;&nbsp;&nbsp;&nbsp; 1-0 &nbsp;SLOT &nbsp;&nbsp;&nbsp;&nbsp; X &nbsp;DROP", C+"font-size:20px")
    return b
if __name__ == "__main__":
    a = sys.argv[1:] or ["menu", "hud", "pack"]
    for n in a: page("3-"+n, globals()[n]())
    sheet(["3-"+n for n in a], "chk3.jpg")
