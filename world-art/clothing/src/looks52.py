"""looks52.py: writes look_s52.json (standing and poses) and look_s52z.json (close)"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); ROBE = "#463c38"
b = dict(sets=["v52", "sandshared", "l43"], tag=["sand52", "sandshared", "leaf43low"], use=["HighRobe", "HighSleeve", "RobeSash", "SandGatherHip", "SandOpenSandal", "SandFoot", "BaggyLeg"], shirt="leaf43_shirt.png", pants="leaf43_pants.png", shirt_tint=ROBE, pants_tint="#303136", skin="#a9714d",
         tint=dict(HighRobe=ROBE, HighRobeFront=ROBE, HighRobeBack=ROBE, HighSleeve=ROBE, RobeSash="#d0cfcb", BaggyLeg="#303136", SandGatherHip="#303136", SandOpenSandal="#574b46", SandFoot="skin"),
         size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, bones="sand52_bones.json", stem="v52", panels=["HighRobeFront", "HighRobeBack"], cloth=json.load(open('look_s07.json'))['cloth'])
json.dump(dict(b, views=[[0, 4, "stand"], [90, 4, "stand"], [180, 6, "stand"], [-28, 8, "walk"], [-28, 8, "sprint"], [90, 4, "sprint"], [200, -10, "sprint"], [-55, 8, "slide"]]), open('look_s52.json', 'w'))
json.dump(dict(b, neck=1, cols=2, size=[840, 700], views=[[-15, 12, "stand", [0, .45, 0], 2.9], [-155, 14, "stand", [0, .45, 0], 2.9]]), open('look_s52z.json', 'w'))
