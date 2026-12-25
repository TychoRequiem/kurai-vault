"""look_mk09.py: writes the look files of Sand 9"""
import json
A = {"sets": ["v09", "v07", "l43", "l4"], "tag": ["sand09", "sand07", "leaf43low", "leaf4low"], "shirt": "leaf43_shirt.png", "pants": "leaf43_pants.png", "shirt_tint": "#303136", "pants_tint": "#463c38", "skin": "#e0a985",
 "tint": {"QuiltVest": "#aaa598", "NightSleeve": "#303136", "SkirtBand": "#303136", "SplitSkirt": "#303136", "SandHip": "#463c38", "BaggyLeg": "#463c38", "OpenSandal": "#574b46", "BareToes": "skin"},
 "hide": ["SandDress", "LongWrapR", "LongWrapL", "BaggyHip", "CargoHip", "CargoPocketL", "CargoPocketR", "CargoShortL", "CargoShortR", "HalfGloveL", "HalfGloveR", "LeggingL", "LeggingR", "LongSkirt", "PlateGuardL", "PlateGuardR", "ShinWrapL", "ShinWrapR", "SkirtTailL", "SkirtTailR", "SkirtVeil", "WaistWrap"],
 "size": [420, 640], "span": 5.4, "center": [0, -0.8, 0], "cols": 4, "heady": 0,
 "cloth": {  # turn of r1-r3 added up from the torso, for c1 c2 (right leg) c3 c4 (left leg); + = forward
  "walk": {"F": [[29, 33, 27], [29, 33, 27], [-2, -6, -8], [-2, -6, -8]], "B": [[4, -2, -6], [4, -2, -6], [-29, -33, -28], [-29, -33, -28]]},
  "sprint": {"F": [[66, 70, 60], [66, 70, 60], [-6, -14, -20], [-6, -14, -20]], "B": [[-8, -20, -28], [-8, -20, -28], [-54, -58, -56], [-54, -58, -56]]},
  "slide": {"F": [[120, 86, 77], [120, 86, 77], [24, 26, 18], [24, 26, 18]], "B": [[-4, -10, -14], [-4, -10, -14], [-6, -10, -14], [-6, -10, -14]]},
  "kick": {"F": [[168, 156, 112], [168, 156, 112], [2, 0, -2], [2, 0, -2]], "B": [[2, -4, -6], [2, -4, -6], [-17, -19, -17], [-17, -19, -17]]}}}
V = {"s09": dict(views=[[0, 4, "stand"], [90, 4, "stand"], [180, 6, "stand"], [-28, 8, "walk"], [90, 4, "sprint"], [-28, 8, "sprint"], [200, -4, "sprint"], [-55, 8, "slide"]]),
 "s09z": dict(views=[[-14, 12, "stand", [0, .4, 0], 2.9], [195, 14, "stand", [0, .4, 0], 2.9]], size=[640, 640], cols=2, small=0),
 "s09k": dict(views=[[90, 4, "slide"], [150, -8, "slide"], [-50, 5, "kick"], [-90, 4, "sprint"]])}
for k, v in V.items(): json.dump({**A, **v}, open(f'look_{k}.json', 'w'))
# with the shared Sand pieces (sandals, feet, gathered trousers) instead of those of 7, 43 and 4
B = {**A, **V["s09"], "sets": ["v09", "sandshared"], "tag": ["sand09", "sandshared"], "hide": ["SandCrossSandalR", "SandCrossSandalL", "SandShinWrapR", "SandShinWrapL"], "tint": {**A["tint"], "SandOpenSandal": "#574b46", "SandFoot": "skin", "SandGatherLeg": "#463c38", "SandGatherHip": "#463c38"}}
json.dump(B, open('look_s09n.json', 'w'))