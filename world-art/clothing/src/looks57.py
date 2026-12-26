"""looks57.py: writes the look files of Mist 57 for look_m57.py: m57 (standing and poses), m57z (close), m57n (without the sash; slide from behind)"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); PALE, SASH, TROU, STR, SAN = "#6f8198", "#2c4a5a", "#363f50", "#636f84", "#2b3444"          # measured in the light of the game (OUTFIT-BRIEF); white light here
K = ["FunnelTop", "FunnelSleeve", "KnotSash", "StraightHip", "StraightShort", "MistStripeSleeve", "MistStripeShin", "MistCuffSandal", "SandFoot"]
b = dict(sets=["v57", "sandshared", "mistshared"], tag=["mist57", "sandshared", "mistshared"], use=K, shirt="leaf43_shirt.png", pants="leaf43_pants.png", shirt_tint=STR, pants_tint=TROU, skin="#e0a985", game=0,
         tint=dict(FunnelTop=PALE, FunnelTopFront=PALE, FunnelTopBack=PALE, FunnelSleeve=PALE, KnotSash=SASH, StraightHip=TROU, StraightShort=TROU, MistStripeSleeve=STR, MistStripeShin=STR, MistCuffSandal=SAN, SandFoot="skin"),
         size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, bones="mist57_bones.json", stem="v57", panels=["FunnelTopFront", "FunnelTopBack"])
b['cloth'] = dict(sprint=dict(NF=[[78, 76], [78, 76], [10, -3]], NB=[[-12, -20], [-52, -56], [-54, -58]]), walk=dict(NF=[[28, 32], [26, 30], [2, -2]], NB=[[-3, -7], [-26, -31], [-28, -32]]),
                  slide=dict(NF=[[134, 92], [134, 92], [36, 26]], NB=[[-6, -12]] * 3))
def w(n, **k): json.dump(dict(b, **k), open(f'look_{n}.json', 'w'))
w('m57', views=[[0, 4, "stand"], [-90, 4, "stand"], [180, 6, "stand"], [-28, 8, "walk"], [-28, 8, "sprint"], [90, 4, "sprint"], [200, -10, "sprint"], [-55, 8, "slide"]])
w('m57z', cols=2, size=[840, 700], views=[[15, 10, "stand", [0, .3, 0], 3.2], [-155, 16, "stand", [0, .3, 0], 3.2]])
w('m57n', use=[k for k in K if k != "KnotSash"], cols=3, size=[560, 640], views=[[0, 4, "stand"], [55, 35, "sprint", [0, .7, 0], 3.0], [90, 4, "sprint", [0, .9, 0], 2.6]])
