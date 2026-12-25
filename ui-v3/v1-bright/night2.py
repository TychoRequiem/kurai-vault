"""Night ink (owner's choice 2026-12-22): the other screens. Uses the same rules as night.py."""
import sys; from base import *; from night import T, S, SH, BONE, DIM, RED, BLUE
A = "font-family:Acc;"; LOW = "rgba(233,225,208,.5)"; MID = "rgba(233,225,208,.82)"; GOLD = "#D9B469"
def back(bg, flip=False, wash=1420, glow=None):
    b = f'<img class="f" src="../t/bg_{bg}.jpg" style="width:1920px;height:1080px;filter:blur(7px) brightness(.46) saturate(.8);transform:scale(1.04)">'
    if glow: b += f'<div class="f" style="background:radial-gradient(ellipse at {glow},rgba(232,150,80,.24),transparent 46%)"></div>'
    b += f'<img class="a" src="../t/wash.png" style="{"right" if flip else "left"}:-40px;top:-60px;width:{wash}px;height:1200px;opacity:.96;{"transform:scaleX(-1)" if flip else ""}">'
    return b
def tabs(on):
    b = ""
    for i, s in enumerate(["Pack", "Record", "Jutsu", "Squad", "World"]):
        x = 130+i*168
        if s == on: b += ink(x-34, 72, 206 if len(s) > 5 else 168, 66, "s1", RED)
        b += txt(x, 78, s, T+f"font-size:38px;{'' if s==on else f'color:{LOW};'}")
    return b
def head(s, sub, x=118, y=70): return txt(x, y, s, T+"font-size:66px;")+txt(x+3, y+84, sub, S+"font-size:23px;")
def rule(x, y, w, o=.45): return ink(x, y, w, 11, "line", f"rgba(233,225,208,{o})")
def key(x, y, k, s): return txt(x, y, k, S+f"font-size:21px;color:{BONE};border-bottom:2px solid {RED};padding:0 3px 2px;")+txt(x+22+len(k)*11, y, s, S+"font-size:22px;")
def meter(x, y, w, p, main=False, cap=1):
    return ink(x, y, w, 20, "s2", "rgba(120,126,138,.30)")+f'<div class="a" style="left:{x}px;top:{y}px;width:{w*p}px;height:20px;overflow:hidden">{ink(0,0,w,20,"s2",RED if main else "rgba(233,225,208,.78)")}</div>'

def record():
    b = back("leaf_gate", glow="78% 46%")+tabs("Record")
    b += txt(118, 206, "Tadao Senju", T+"font-size:66px;")+txt(121, 288, "The Quiet Hand", A+f"font-size:29px;color:{GOLD};")
    for i, (k, v) in enumerate([("Village", "Leaf"), ("Clan", "Senju"), ("Rank", "Genin"), ("Age", "16"), ("Ryo", "1,240")]):
        x = 118+i*158; b += txt(x, 350, k, S+"font-size:20px;")+txt(x, 376, v, T+"font-size:31px;")
    b += rule(118, 442, 840)
    for i, (n, v, m) in enumerate([("Health", 18, 0), ("Chakra", 31, 1), ("Strength", 9, 0), ("Dexterity", 14, 0), ("Ninjutsu", 40, 1), ("Handsign speed", 26, 1)]):
        y = 480+i*62; b += txt(118, y, n, T+f"font-size:30px;{'' if m else f'color:{MID};'}")+meter(368, y+12, 440, v/40, m)+txt(836, y, str(v), T+"font-size:31px;")+txt(884, y+9, "of 40", S+"font-size:20px;")
    b += rule(118, 868, 840)+txt(118, 896, "Ninjutsu", T+"font-size:38px;")+txt(276, 910, "no path chosen yet", S+"font-size:22px;")
    b += txt(118, 950, "Chakra control: the first sign of every jutsu comes without delay.", A+f"font-size:26px;color:{MID};")
    b += ink(1250, 250, 470, 470, "blot1", "rgba(179,38,28,.82)")+leaf(1370, 356, 236, BONE, 5)
    b += txt(1236, 760, "Fire", T+SH+"font-size:46px;width:240px;text-align:center;")+txt(1236, 816, "your nature", S+SH+"font-size:22px;width:240px;text-align:center;")
    b += txt(1496, 760, "???", T+SH+f"font-size:46px;width:240px;text-align:center;color:{LOW}")+txt(1496, 816, "still asleep", S+SH+"font-size:22px;width:240px;text-align:center;")
    return b
def jutsu():
    b = back("splashless" if 0 else "rainplate", wash=1560)+tabs("Jutsu")
    for i, (k, n, m) in enumerate([("G", "Launch", "plain"), ("V", "Strike", "heavy, spinning"), ("C", "Empty", "nothing learned here yet")]):
        y = 226+i*150; on = i == 1
        if on: b += ink(92, y-14, 430, 128, "s3", RED)
        b += txt(130, y+4, k, T+f"font-size:60px;{'' if on else f'color:{MID};'}")+txt(206, y+6, n, T+f"font-size:38px;color:{BONE if i<2 else LOW}")+txt(208, y+54, m, S+f"font-size:21px;{'color:rgba(255,240,225,.85)' if on else ''}")
    b += txt(600, 214, "What it does", A+f"font-size:28px;color:{GOLD};")+txt(900, 214, "How", A+f"font-size:28px;color:{GOLD};")
    for i, s in enumerate(["Strike", "Kick", "Charge", "Launch", "Sweep", "Grab", "Counter"]):
        y = 268+i*52
        if i == 0: b += ink(576, y+2, 220, 44, "s1", "rgba(179,38,28,.9)")
        b += txt(600, y, s, T+f"font-size:30px;{'' if i==0 else f'color:{MID if i<5 else LOW};'}")
    for i, (s, c) in enumerate([("Heavy", 1), ("Rising", 0), ("Spinning", 1), ("Diving", 0), ("Crushing", 0), ("Afterimage", 0)]):
        y = 268+i*52; b += (ink(872, y+34, 150, 9, "line", RED) if c else "")+txt(900, y, s, T+f"font-size:30px;{'' if c else f'color:{LOW};'}")
    b += rule(118, 700, 960)+txt(118, 730, "Heavy spinning strike", T+"font-size:50px;")+txt(121, 800, "Slow to start. Breaks a guard and turns you away from the next blow.", A+f"font-size:27px;color:{MID};")
    b += txt(118, 868, "35", T+"font-size:44px;color:#8CC3E2;")+txt(178, 884, "chakra", S+"font-size:23px;")+txt(300, 868, "7", T+"font-size:44px;")+txt(334, 884, "seconds to recover", S+"font-size:23px;")
    b += ink(700, 860, 330, 80, "s1", RED)+txt(746, 868, "Practise", T+"font-size:40px;")
    b += txt(1330, 300, "In hand", A+SH+f"font-size:28px;color:{GOLD};")+img(1330, 330, 330, "item_katana.png", "filter:drop-shadow(0 22px 20px rgba(0,0,0,.85)) brightness(1.2)")+txt(1330, 668, "Katana", T+SH+"font-size:42px;")+txt(1330, 722, "Swift Fist when your hands are empty", S+SH+"font-size:22px;")+key(1330, 780, "R", "change what you carry")
    return b
def shop():
    b = back("leaf_street", True, 1240)
    x0 = 1010; b += txt(x0, 84, "Mori's tools", T+"font-size:62px;")+txt(x0+3, 164, "\u201cYou again. The blades are sharper than the last lot.\u201d", A+f"font-size:26px;color:{GOLD};")+rule(x0, 222, 780)
    for i, (src, n, st, p) in enumerate([("item_kunai.png", "Kunai", "20 left", "40"), ("item_katana.png", "Katana", "2 left", "900"), ("item_tag.png", "Seal tag", "8 left", "120"), ("item_bandage.png", "Bandage", "15 left", "30"), ("item_scroll.png", "Blank scroll", "5 left", "75"), ("item_rice.png", "Rice ball", "sold out", "15")]):
        y = 256+i*102; on = i == 0; off = i == 5
        if on: b += ink(x0-46, y-4, 880, 98, "s2", "rgba(179,38,28,.9)")
        b += img(x0, y+2, 84, src, f"filter:drop-shadow(0 6px 6px rgba(0,0,0,.7)) brightness(1.15);opacity:{.4 if off else 1}")+txt(x0+118, y+16, n, T+f"font-size:36px;opacity:{.45 if off else 1}")+txt(x0+390, y+28, st, S+f"font-size:21px;{'color:rgba(255,240,225,.85)' if on else ''}")+txt(x0+590, y+16, p, T+f"font-size:36px;width:120px;text-align:right;opacity:{.45 if off else 1}")
    b += rule(x0, 884, 780)+txt(x0, 912, "1,240 ryo", T+"font-size:38px;")+txt(x0+190, 927, "she takes a little off; you have met before", S+"font-size:21px;")+key(x0, 990, "E", "buy one")+key(x0+190, 990, "Shift E", "buy five")
    b += ink(170, 200, 720, 720, "blot4", "rgba(179,38,28,.30)")+img(250, 230, 560, "item_kunai.png", "filter:drop-shadow(0 34px 30px rgba(0,0,0,.85)) brightness(1.22)")
    return b
def missions():
    b = back("leaf_gate", wash=1500)+head("The mission board", "Leaf. Three slips you may take, two you may not.")
    L = [("F", "Sweep the south street", "60", 1), ("F", "Carry water to the academy", "60", 1), ("E", "Mend the antenna on the wall", "180", 1), ("D", "The dojo that stopped paying", "400", 0), ("C", "A rogue outside the gate", "900", 0)]
    for i, (r, n, p, ok) in enumerate(L):
        y = 226+i*98; on = i == 2
        if on: b += ink(84, y-8, 960, 98, "s2", "rgba(179,38,28,.9)")
        b += txt(126, y+8, r, T+f"font-size:48px;color:{BONE if ok else LOW}")+txt(206, y+16, n, T+f"font-size:35px;color:{BONE if ok else LOW}")+txt(850, y+16, p, T+f"font-size:35px;width:110px;text-align:right;color:{BONE if ok else LOW}")
    b += rule(118, 738, 880)+txt(118, 766, "Mend the antenna on the wall", T+"font-size:44px;")+txt(118, 830, "The watch hears nothing but rain. Climb up, find the break, and be down before the shift changes.", A+f"font-size:27px;line-height:37px;color:{MID};", 820)
    b += key(118, 940, "E", "take the slip")+key(330, 940, "Esc", "walk away")+txt(640, 942, "alone or with your squad", S+"font-size:22px;")
    b += ink(1290, 240, 460, 460, "blot3", "rgba(14,15,20,.72)")+txt(1290, 318, "E", T+"font-size:250px;width:460px;text-align:center;color:#C9352A;")+txt(1290, 730, "180 ryo", T+SH+"font-size:44px;width:460px;text-align:center;")+txt(1290, 790, "and the captain's good word", S+SH+"font-size:22px;width:460px;text-align:center;")
    return b
def settings():
    b = back("rainplate", wash=1640)+head("Settings", "They stay as you leave them.")
    for i, (n, on) in enumerate([("Simple graphics", 0), ("Shadows", 1), ("Combo count", 0), ("Outlines", 1), ("Tips", 0)]):
        y = 226+i*66; b += txt(118, y, n, T+f"font-size:32px;color:{BONE if on else LOW}")+(ink(430, y+4, 92, 40, "s1", RED) if on else "")+txt(452, y+6, "On" if on else "Off", S+f"font-size:23px;color:{BONE if on else LOW}")
    for i, (n, p) in enumerate([("Music", .35), ("Sound", .8), ("Voices", .6)]):
        y = 606+i*66; b += txt(118, y, n, T+"font-size:32px;")+meter(290, y+15, 300, p)
    b += rule(118, 836, 500)+key(118, 872, "Esc", "back")+key(280, 872, "Backspace", "reset keys")
    b += txt(760, 226, "Keys", A+f"font-size:30px;color:{GOLD};")
    K = [("Strike", "M1"), ("Heavy", "M2"), ("Block", "F"), ("Dash", "Q"), ("Substitution", "R"), ("Hand signs", "Z"), ("First move", "G"), ("Second move", "V"), ("Third move", "C"), ("Throw", "T"), ("Record", "M"), ("Training", "K")]
    for i, (n, k) in enumerate(K):
        x, y = 760+(i//6)*330, 284+(i % 6)*66; on = i == 3
        if on: b += ink(x-26, y-2, 320, 54, "s1", "rgba(179,38,28,.9)")
        b += txt(x, y, n, T+f"font-size:30px;color:{BONE if on else MID}")+txt(x+206, y+6, "press a key" if on else k, S+f"font-size:{19 if on else 24}px;color:{BONE};width:{100 if on else 40}px;text-align:{'left' if on else 'right'}")
    return b
def fallen():
    b = '<img class="f" src="../t/bg_day.jpg" style="width:1920px;height:1080px;filter:blur(3px) grayscale(.85) brightness(.34)">'
    b += '<div class="f" style="background:radial-gradient(ellipse at 50% 46%,transparent 10%,rgba(6,4,6,.86) 78%)"></div>'
    b += ink(560, 330, 860, 250, "s3", "rgba(150,26,20,.92)")+txt(0, 372, "You fall", T+"font-size:112px;width:1920px;text-align:center;")
    b += txt(0, 622, "Someone may still carry you to the hospital.", A+f"font-size:34px;width:1920px;text-align:center;color:{MID};")
    b += ink(710, 700, 500, 16, "line", "rgba(233,225,208,.28)")+f'<div class="a" style="left:710px;top:700px;width:310px;height:16px;overflow:hidden">{ink(0,0,500,16,"line",BONE)}</div>'+txt(0, 734, "12", T+"font-size:44px;width:1920px;text-align:center;")
    return b
if __name__ == "__main__":
    a = sys.argv[1:] or ["record", "jutsu", "shop", "missions", "settings", "fallen"]
    for n in a: page("1-"+n, globals()[n]())
