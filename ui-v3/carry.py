"""Direction 2, What you carry: every screen is a real object: cloth roll, belt, wooden plaques, paper notes."""
import sys; from base import *
INK, BONE = "#1d1712", "#E9E1D0"
H = "font-family:Hand;color:%s;" % INK; W = "font-family:Acc;"
CARVE = "color:#0d0603;-webkit-text-stroke:.7px #0d0603;text-shadow:0 1.5px 0 rgba(255,226,180,.62),0 -1px 1px rgba(0,0,0,.5);"
def tex(n, size="", extra=""): return f"background:url(../t/{n}.jpg){f' 0 0/{size}' if size else ''};{extra}"
DROP = "box-shadow:0 14px 26px rgba(0,0,0,.55),0 3px 6px rgba(0,0,0,.5)"
def plank(x, y, w, h, s, fs, rot=0, on=False, seed=0):
    return (f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);border-radius:5px 7px 6px 4px;background:url(../t/plank.jpg) {-seed*60}px {-seed*34}px/900px;'
            f'{DROP},inset 0 2px 1px rgba(255,220,170,.42),inset 0 -5px 7px rgba(20,8,2,.65),inset 3px 0 4px rgba(255,210,150,.14),inset -4px 0 7px rgba(20,8,2,.5);filter:brightness({1.5 if on else 1.06}) saturate({1 if on else .8})">'
            f'<div class="a" style="left:22px;top:12px;width:11px;height:11px;border-radius:50%;background:#120a05;box-shadow:0 1px 0 rgba(255,220,170,.4)"></div><div class="a" style="right:22px;top:12px;width:11px;height:11px;border-radius:50%;background:#120a05;box-shadow:0 1px 0 rgba(255,220,170,.4)"></div>'
            f'<div style="{W}{CARVE}font-size:{fs}px;line-height:{h}px;text-align:center">{s}</div></div>')
def rope(x, y, h, w=7, c="#8d2a20"):
    return box(x-w/2, y, w, h, f"background:repeating-linear-gradient(35deg,{c} 0 5px,rgba(0,0,0,.55) 5px 7px);border-radius:{w}px;box-shadow:inset 2px 0 2px rgba(255,255,255,.22),inset -2px 0 2px rgba(0,0,0,.6),4px 6px 7px rgba(0,0,0,.45)")
def note(x, y, w, h, inner, rot=0):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);filter:drop-shadow(0 10px 12px rgba(0,0,0,.55))"><div class="f" style="background:url(../t/paper.jpg) center/100% 100%;clip-path:polygon(0 1%,12% 0,31% 1.6%,55% .3%,78% 1.8%,100% .4%,99.2% 24%,100% 52%,98.9% 77%,100% 99%,81% 98.4%,60% 100%,38% 98.6%,17% 100%,.6% 98.8%,1% 70%,0 44%,.9% 20%)"></div>{inner}</div>'
def stitch(x, y, w, h=0, c="rgba(226,208,170,.62)"):
    return box(x, y, w, 3, f"background:repeating-linear-gradient(90deg,{c} 0 13px,transparent 13px 21px);filter:drop-shadow(0 1px 0 rgba(0,0,0,.7))") if not h else box(x, y, 3, h, f"background:repeating-linear-gradient(0deg,{c} 0 13px,transparent 13px 21px)")

def menu():
    b = '<img class="f" src="../t/bg_leaf_gate.jpg" style="width:2060px;height:1159px;left:-90px;top:-44px;filter:brightness(.86) contrast(1.05)"><div class="f" style="background:linear-gradient(90deg,rgba(5,6,12,.72) 0,rgba(5,6,12,.28) 36%,transparent 60%)"></div>'
    b += rope(238, -10, 900) + rope(546, -10, 900)
    b += f'<div class="a" style="left:140px;top:104px;filter:drop-shadow(0 18px 22px rgba(0,0,0,.7))"><img src="../../branding/logo/kurai-logo-wide.png" style="width:504px;display:block"></div>'
    for i, (s, r) in enumerate([("Enter the village", -.8), ("Records", .7), ("Settings", -.4), ("Credits", .9)]):
        y = 330+i*140; b += plank(170, y, 444, 104, s, 45, r, i == 0, i+1)
    b += note(1430, 850, 380, 152, f'<div class="a" style="left:34px;top:24px;{H}font-size:27px;line-height:37px">Tadao Senju, genin<br>last seen: tea house<br>1,240 ryo</div>', 1.6)
    return b

ITEMS = [("item_katana.png", ""), ("item_kunai.png", "24"), ("item_tag.png", "6"), ("item_bandage.png", "3"), ("item_rice.png", "2"), ("item_scroll.png", "")]
def hud():
    b = '<img class="f" src="../t/bg_day.jpg" style="width:1920px;height:1080px"><div class="f" style="background:radial-gradient(ellipse at 50% 45%,transparent 62%,rgba(4,5,9,.4) 100%)"></div>'
    # life and chakra: cloth wrapped round a cord
    def wrap(x, y, w, h, t, fill):
        rib = "repeating-linear-gradient(72deg,rgba(0,0,0,.42) 0 2px,transparent 2px 30px,rgba(255,255,255,.12) 30px 32px)"
        return box(x, y, w, h, f"background:repeating-linear-gradient(90deg,#4a3a28 0 7px,#2b2016 7px 11px);border-radius:{h}px;box-shadow:0 5px 9px rgba(0,0,0,.6),inset 0 3px 4px rgba(255,255,255,.12),inset 0 -5px 6px rgba(0,0,0,.7)") + \
            f'<div class="a" style="left:{x-3}px;top:{y-4}px;width:{w*fill}px;height:{h+8}px;background:{rib},url(../t/{t}.jpg) 0 0/260px;border-radius:5px 3px 3px 5px;clip-path:polygon(0 0,99% 0,100% 30%,98.6% 52%,100% 74%,98.8% 100%,0 100%);box-shadow:inset 0 5px 5px rgba(255,255,255,.2),inset 0 -8px 8px rgba(0,0,0,.5);filter:drop-shadow(0 4px 4px rgba(0,0,0,.6)) brightness({1.25 if t=="redcloth" else 2.1})"></div>'
    b += wrap(610, 806, 700, 26, "redcloth", .74) + wrap(640, 850, 640, 12, "indigo", .58)
    # belt with loops
    b += f'<div class="a" style="left:560px;top:950px;width:800px;height:118px;{tex("leather","420px")}border-radius:10px;{DROP},inset 0 3px 2px rgba(255,220,180,.25),inset 0 -8px 10px rgba(0,0,0,.6)"></div>' + stitch(580, 960, 760) + stitch(580, 1054, 760)
    for i, (src, n) in enumerate(ITEMS):
        x = 584+i*126; b += img(x+4, 896 if i else 880, 116 if i else 132, src, "filter:drop-shadow(0 8px 6px rgba(0,0,0,.75)) brightness(1.12)")
        b += f'<div class="a" style="left:{x+2}px;top:984px;width:118px;height:62px;background:url(../t/leather.jpg) {-i*70}px -40px/420px;border-radius:4px;box-shadow:0 0 0 2px rgba(10,5,2,.7),0 5px 7px rgba(0,0,0,.7),inset 0 2px 1px rgba(255,220,180,.4),inset 0 -8px 10px rgba(0,0,0,.4);filter:brightness({1.75 if i==0 else 1.2})"><div style="font-family:Sans;font-size:23px;line-height:62px;text-shadow:0 2px 3px #000;color:{BONE};display:flex;justify-content:space-between;padding:0 9px"><span>{i+1}</span><span>{n}</span></div></div>'
    # place name on a hanging board
    b += rope(800, -10, 84, 5) + rope(1120, -10, 84, 5) + plank(742, 58, 436, 92, "Shrine Hill", 46, -.5, True, 3)
    # squad name tags
    for i, (n, l) in enumerate([("Sana Miyajima", .9), ("Daigo", .42)]):
        y = 424+i*88; b += plank(34, y, 262, 52, n, 25, [-.7, .8][i], True, i+4) + wrap(52, y+58, 226, 9, "redcloth", l)
    for i, (n, t) in enumerate([("Wind Stream", "4"), ("Great Fire Ball", "9")]):
        b += note(48, 936+i*62, 246, 54, f'<div class="a" style="left:18px;top:7px;{H}font-size:26px"><b style="color:#8f1f16">{t}</b>&nbsp; {n}</div>', [-1.4, .9][i])
    b += note(1290, 452, 520, 306, f'<div class="a" style="left:40px;top:26px;{H}font-size:27px;color:#8f1f16">A stranger</div><div class="a" style="left:40px;top:70px;{H}font-size:27px;line-height:38px">Gate closes at dark. You have a name,<br>or do I write down the headband?</div>'
              f'<div class="a" style="left:40px;top:174px;{H}font-size:29px;border-bottom:3px solid #8f1f16">1&nbsp; Give your name</div><div class="a" style="left:40px;top:230px;{H}font-size:29px;opacity:.72">2&nbsp; Say nothing</div>', .8)
    return b
def pack():
    b = f'<div class="f" style="background:url(../t/wood.jpg) center/cover"></div><div class="f" style="background:radial-gradient(ellipse at 38% 40%,rgba(255,190,110,.26),transparent 58%),radial-gradient(ellipse at 45% 45%,transparent 38%,rgba(0,0,0,.72) 100%)"></div>'
    # the cloth roll
    b += f'<div class="a" style="left:96px;top:150px;width:1180px;height:800px;transform:rotate(-.6deg)"><div class="f" style="{tex("indigo","520px")}border-radius:6px 10px 8px 12px;filter:brightness(1.35);{DROP},inset 0 0 60px rgba(0,0,0,.55),inset 0 3px 2px rgba(255,255,255,.14)"></div>'
    b += f'<div class="a" style="left:-30px;top:-12px;width:62px;height:824px;border-radius:30px;background:linear-gradient(90deg,rgba(0,0,0,.75),rgba(255,255,255,.18) 38%,rgba(0,0,0,.7)),url(../t/indigo.jpg);box-shadow:12px 6px 18px rgba(0,0,0,.6)"></div>' + stitch(50, 22, 1100) + stitch(50, 776, 1100)
    its = [("item_katana.png", "Katana", ""), ("item_kunai.png", "Kunai", "24"), ("item_tag.png", "Seal tag", "6"), ("item_bandage.png", "Bandage", "3"), ("item_rice.png", "Rice ball", "2"), ("item_scroll.png", "Sealed scroll", ""), ("item_kunai.png", "Old kunai", "1"), ("item_tag.png", "Blank tag", "11")]
    for i, (src, n, c) in enumerate(its):
        x, y = 66+(i % 4)*274, 44+(i//4)*372; on = i == 1
        b += img(x+16, y+(4 if on else 26), 226 if not on else 240, src, f"filter:drop-shadow(0 16px 12px rgba(0,0,0,.75)) brightness({1.28 if on else 1.08})")
        b += f'<div class="a" style="left:{x}px;top:{y+178}px;width:258px;height:152px;{tex("linen","400px")}filter:brightness({1.25 if on else .92});border-radius:3px 4px 9px 9px;box-shadow:0 -3px 7px rgba(0,0,0,.55),0 5px 8px rgba(0,0,0,.45),inset 0 3px 2px rgba(255,255,255,.2),inset 0 -14px 20px rgba(0,0,0,.4)"></div>' + stitch(x+10, y+190, 238) + stitch(x+10, y+318, 238)
        b += f'<div class="a" style="left:{x+30}px;top:{y+222}px;width:198px;height:56px;background:url(../t/band.jpg) 0 0/300px;transform:rotate({[-1.2,.8,-.5,1.1][i%4]}deg);box-shadow:0 2px 4px rgba(0,0,0,.5);{H}font-size:26px;line-height:58px;text-align:center">{n}{f" &nbsp;<b style=color:#8f1f16>{c}</b>" if c else ""}</div>'
    b += rope(-1, 380, 46, 9) + '</div>'
    # the note about the chosen item, coins, tabs
    b += note(1348, 236, 470, 470, f'<div class="a" style="left:48px;top:38px;{W}color:{INK};font-size:56px">Kunai</div><div class="a" style="left:48px;top:118px;width:380px;{H}font-size:29px;line-height:41px">Iron, weighted at the ring. Good in the hand, better in someone else\'s shoulder.</div><div class="a" style="left:48px;top:296px;{H}font-size:27px;line-height:46px"><b style="color:#8f1f16">E</b>&nbsp; hold it<br><b style="color:#8f1f16">1-0</b>&nbsp; put it on your belt<br><b style="color:#8f1f16">X</b>&nbsp; leave it here</div>', 1.8)
    b += box(1560, 212, 26, 64, "background:linear-gradient(90deg,#1b1613,#6b625a 40%,#1b1613);border-radius:8px;transform:rotate(12deg);box-shadow:4px 8px 10px rgba(0,0,0,.6)")
    for i, s in enumerate(["Pack", "Record", "Jutsu", "Squad"]): b += plank(120+i*242, 40, 222, 68, s, 34, [-.8, .5, -.3, .7][i], i == 0, i+2)
    for i, (x, y) in enumerate([(1400, 800), (1446, 822), (1412, 846), (1470, 790)]): b += img(x, y, 62, "coin.png", "filter:drop-shadow(0 7px 6px rgba(0,0,0,.7))")
    b += txt(1556, 814, "1,240 ryo", f"{W}font-size:42px;color:{BONE};text-shadow:0 3px 8px #000")
    return b
if __name__ == "__main__":
    a = sys.argv[1:] or ["menu", "hud", "pack"]
    for n in a: page("2-"+n, globals()[n]())
    sheet(["2-"+n for n in a], "chk2.jpg")
