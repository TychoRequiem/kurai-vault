"""looks16.py: writes look_m16.json (standing and poses), look_m16z.json (close) and look_m16k.json (check of the collar with a face mask)"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); VEST, TROU, STR, SAN = "#565b6e", "#2f3340", "#6a6e82", "#2d313c"          # vest, trousers, sandals: measured in the light of the game (OUTFIT-BRIEF); the preview is warmer
b = dict(sets=["v16", "sandshared", "mistshared"], tag=["mist16", "sandshared", "mistshared"], use=["HighVest", "SandGatherHip", "SandGatherLegShort", "SandFoot", "MistCuffSandal", "MistStripeSleeve", "MistStripeShin"], shirt="leaf43_shirt.png", pants="leaf43_pants.png", shirt_tint=STR, pants_tint=TROU, skin="#e0a985",
         tint=dict(HighVest=VEST, HighVestFront=VEST, HighVestBack=VEST, MistStripeSleeve=STR, MistStripeShin=STR, SandGatherHip=TROU, SandGatherLegShort=TROU, MistCuffSandal=SAN, SandFoot="skin"),
         size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, bones="mist16_bones.json", stem="v16", panels=["HighVestFront", "HighVestBack"])
b['cloth'] = dict(sprint=dict(VF=[[66, 68], [66, 68], [8, -3]], VB=[[-12, -20], [-52, -56], [-54, -58]]), walk=dict(VF=[[28, 32], [26, 30], [2, -2]], VB=[[-3, -7], [-26, -31], [-28, -32]]),
                  slide=dict(VF=[[132, 92], [132, 92], [32, 24]], VB=[[-6, -12]] * 3))
json.dump(dict(b, views=[[0, 4, "stand"], [90, 4, "stand"], [180, 6, "stand"], [-28, 8, "walk"], [-28, 8, "sprint"], [90, 4, "sprint"], [200, -10, "sprint"], [-55, 8, "slide"]]), open('look_m16.json', 'w'))
json.dump(dict(b, cols=2, size=[840, 700], views=[[-15, 12, "stand", [0, .3, 0], 3.2], [-155, 14, "stand", [0, .3, 0], 3.2]]), open('look_m16z.json', 'w'))
json.dump(dict(b, cols=3, size=[640, 560], mask=1, views=[[0, 6, "stand", [0, .9, 0], 2.4], [60, 30, "stand", [0, .9, 0], 2.4], [90, 4, "sprint", [0, .9, 0], 2.6]]), open('look_m16k.json', 'w'))
