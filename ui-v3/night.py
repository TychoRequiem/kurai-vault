"""Direction 1, Night ink: no panels. The world is the background, ink holds the text, one red accent."""
import sys; from base import *
from theme import *
BONE, DIM, BLUE = "#DCD4C3", "rgba(220,212,195,.60)", CHAKRA
T = "font-family:Acc;color:%s;" % BONE; S = "font-family:Sans;color:%s;letter-spacing:.3px;" % DIM
SH = "text-shadow:0 2px 10px rgba(0,0,0,.75),0 0 2px rgba(0,0,0,.6);"
vig = '<div class="f" style="background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(4,5,9,.72) 100%)"></div>'

def menu():
    b = '<img class="f" src="../t/bg_rainplate.jpg" style="width:1920px;height:1080px;filter:brightness(.92) contrast(1.05)">' + vig
    b += '<div class="f" style="background:linear-gradient(0deg,rgba(4,5,9,.86) 0,rgba(4,5,9,.35) 24%,transparent 42%)"></div>'
    xs = [(470, "Enter the village", 1), (900, "Records", 0), (1120, "Settings", 0), (1350, "Credits", 0)]
    for x, s, on in xs:
        if on: b += ink(x-6, 972, 330, 11, "line", RED)
        b += txt(x, 914 if on else 922, s, T+SH+("font-size:47px;" if on else "font-size:35px;color:rgba(233,225,208,.72);"))
    b += txt(470, 1012, f"{NAME}, {RANK} of {VNAME}. Last seen at {PLACE}.", S+"font-size:21px;")
    return b

ITEMS = [("item_katana.png", "", 1), ("item_kunai.png", "24", 0), ("item_tag.png", "6", 0), ("item_bandage.png", "3", 0), ("item_rice.png", "2", 0), ("item_scroll.png", "", 0)]
def bar():
    cx = 960; w = 620; b = '<div class="f" style="background:linear-gradient(0deg,rgba(6,7,11,.80) 0,rgba(6,7,11,.0) 24%)"></div>'
    # life: one brush stroke that runs dry, chakra: thin line under it
    b += ink(cx-w/2, 899, w, 28, "s2", "rgba(8,9,12,.78)") + f'<div class="a" style="left:{cx-w/2}px;top:899px;width:{w*.74}px;height:28px;overflow:hidden">'+ink(0, 0, w, 28, "s2", f"linear-gradient(180deg,{LIFE},{LIFE2})")+'</div>'
    b += ink(cx-w/2+10, 932, w-20, 17, "line", "rgba(8,9,12,.72)") + f'<div class="a" style="left:{cx-w/2+10}px;top:932px;width:{(w-20)*.58}px;height:17px;overflow:hidden">'+ink(0, 0, w-20, 17, "line", CHAKRA)+'</div>'
    b += txt(cx-w/2-88, 893, "286", T+SH+"font-size:33px;width:76px;text-align:right;") + txt(cx+w/2+14, 899, "1,240 ryo", S+SH+"font-size:21px;color:"+BONE)
    x = cx-6*104/2
    for i, (src, n, on) in enumerate(ITEMS):
        X = x+i*104
        b += ink(X-12, 946, 126, 126, f"blot{i}", "rgba(9,10,14,.88)") + img(X+(6 if not on else 0), 966-(8 if on else 0), 88 if not on else 102, src, "filter:drop-shadow(0 4px 5px rgba(0,0,0,.7)) brightness(1.12)")
        b += txt(X+6, 950, str(i+1), S+SH+"font-size:20px;color:"+BONE) + (txt(X+62, 1030, n, S+SH+f"font-size:21px;color:{BONE};width:30px;text-align:right;") if n else "")
        if on: b += ink(X-2, 1052, 98, 13, "line", RED)
    return b
def hud():
    b = '<img class="f" src="../t/bg_'+DAY+'.jpg" style="width:1920px;height:1080px;filter:saturate(.92)">' + '<div class="f" style="background:radial-gradient(ellipse at 50% 45%,transparent 62%,rgba(4,5,9,.42) 100%)"></div>' + bar()
    # place name on arrival
    b += ink(570, 26, 780, 196, "patch", "rgba(9,10,14,.78)") + txt(0, 78, PLACE, T+"font-size:56px;width:1920px;text-align:center;") + txt(0, 146, LINE, S+"font-size:20px;width:1920px;text-align:center;color:rgba(233,225,208,.8)")
    # squad
    for i, (n, l, c) in enumerate([("Sana Miyajima", .9, .7), ("Daigo", .42, .85)]):
        y = 420+i*86; b += ink(20, y-14, 400, 80, "s1", "rgba(9,10,14,.80)") + txt(56, y-4, n, T+SH+"font-size:26px;")
        b += box(56, y+34, 220, 5, "background:rgba(0,0,0,.6)", f'<div style="width:{l*100}%;height:5px;background:{LIFE}"></div>') + box(56, y+42, 220, 2, "background:rgba(0,0,0,.5)", f'<div style="width:{c*100}%;height:2px;background:{CHAKRA}"></div>')
    # cooldowns, bottom left
    for i, (n, t, p) in enumerate([("Wind Stream", "4", .45), ("Great Fire Ball", "9", .8)]):
        y = 966+i*44; b += txt(56, y, t, T+SH+"font-size:33px;width:30px;text-align:right;") + txt(100, y+6, n, S+SH+"font-size:21px;color:"+BONE) + box(100, y+35, 170*p, 2, f"background:{RED}")
    # someone you do not know, talking
    b += ink(1180, 426, 720, 368, "patch", "rgba(9,10,14,.88)") + txt(1300, 494, "A stranger", T+"font-size:30px;color:#B79C6B;") + txt(1300, 536, "Gate closes at dark. You have a name, or<br>do I write down the headband?", "font-family:Acc;color:%s;font-size:25px;line-height:33px;" % BONE)
    for i, s in enumerate(["Give your name", "Say nothing"]):
        b += ink(1290, 640+i*52, 300, 50, "s1", "rgba(9,10,14,.0)") + txt(1300, 647+i*52, s, T+f"font-size:26px;opacity:{1 if i==0 else .74}")+(ink(1296, 678, 172, 9, "line", RED) if i==0 else "")
    return b
def pack():
    b = '<img class="f" src="../t/bg_'+DUSK+'.jpg" style="width:1920px;height:1080px;filter:blur(9px) brightness(.32) saturate(.5);transform:scale(1.04)">'
    b += '<div class="a" style="left:1090px;top:-60px;width:900px;height:1200px;background:radial-gradient(ellipse at 50% 42%,rgba(200,170,140,.10),transparent 62%)"></div>'
    b += ink(1130, 150, 760, 760, "blot2", GLOW) + img(1190, 190, 640, "item_kunai.png", "filter:drop-shadow(0 36px 34px rgba(0,0,0,.85)) brightness(1.02)")
    b += '<img class="a" src="../t/wash.png" style="left:-40px;top:-60px;width:1420px;height:1200px;opacity:.96">'
    for i, s in enumerate(["Pack", "Record", "Jutsu", "Squad", "World"]):
        x = 130+i*168
        if i == 0: b += ink(x-6, 128, 96, 9, "line", RED)
        b += txt(x, 78, s, T+f"font-size:38px;{'' if i==0 else 'color:rgba(233,225,208,.5);'}")
    its = [("item_katana.png", "Katana", ""), ("item_kunai.png", "Kunai", "24"), ("item_tag.png", "Seal tag", "6"), ("item_bandage.png", "Bandage", "3"), ("item_rice.png", "Rice ball", "2"), ("item_scroll.png", "Sealed scroll", ""), ("item_kunai.png", "Old kunai", "1"), ("item_tag.png", "Blank tag", "11")]
    for i, (src, n, c) in enumerate(its):
        x, y = 118+(i % 4)*206, 214+(i//4)*226; on = i == 1
        b += ink(x-8, y-14, 196, 196, f"blot{i%6}", acc(.42) if on else "rgba(70,76,88,.26)")
        b += img(x+20, y+8, 142, src, "filter:drop-shadow(0 8px 8px rgba(0,0,0,.7)) brightness(1.15)") + txt(x, y+166, n, T+f"font-size:28px;width:182px;text-align:center;color:{BONE if on else 'rgba(233,225,208,.74)'}")
        if c: b += txt(x+118, y+4, c, S+SH+f"font-size:22px;width:44px;text-align:right;color:{BONE}")
    b += ink(118, 694, 800, 12, "line", "rgba(233,225,208,.5)") + txt(118, 722, "Kunai", T+"font-size:54px;") + txt(306, 748, "24 in the pouch, slot 2", S+"font-size:22px;")
    b += txt(118, 800, "Iron, weighted at the ring. Good in the hand, better in someone else's shoulder.", "font-family:Acc;color:rgba(233,225,208,.86);font-size:27px;line-height:36px;", 700)
    for i, (k, s) in enumerate([("E", "Hold"), ("1-0", "Move to slot"), ("X", "Drop")]):
        x = 118+[0, 150, 400][i]; b += txt(x, 916, k, S+f"font-size:21px;color:{BONE};border-bottom:2px solid {RED};padding:0 3px 2px;") + txt(x+[34, 56, 34][i], 916, s, S+"font-size:22px;")
    return b
if __name__ == "__main__":
    a = sys.argv[1:] or ["menu", "hud", "pack"]
    for n in a: page("1-"+n, globals()[n]())
    sheet(["1-"+n for n in a], "chk1.jpg")
