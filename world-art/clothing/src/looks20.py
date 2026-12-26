"""looks20.py: writes look_t20.json (standing and poses), look_t20z.json (close) and look_t20c.json (tunic without the cape). Rendered with look_s52.py; white light, colours are judged in the game"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); M, U, B, K = '#5f3944', '#8c7c4e', '#463c38', '#303136'
own = ['StoneCape', 'StoneCapeArm', 'StoneWrapTunic', 'NightSleeve', 'MistWaistWrap', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
b = dict(sets=['v20', 'mistshared', 'sandshared', 'v09'], tag=['stone20', 'mistshared', 'sandshared', 'sand09'], use=own, shirt='sand48_shirt.png', pants='leaf43_pants.png', shirt_tint=B, pants_tint=B, skin='#a9714d',
         tint=dict(StoneCape=M, StoneCapeArm=M, StoneWrapTunic=U, StoneWrapTunicFront=U, StoneWrapTunicBack=U, NightSleeve=B, MistWaistWrap=M, SandGatherHip=B, SandGatherLegShort=B, SandShinWrap=B, MistCuffSandal=K, SandFoot='skin'),
         size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, game=0, bones='stone20_bones.json', stem='v20', panels=['StoneWrapTunicFront', 'StoneWrapTunicBack'],
         cloth=dict(sprint=dict(SWF=[[66, 69, 64], [66, 69, 62], [10, 2, -8]], SWB=[[-12, -20, -26], [-54, -58, -56], [-56, -60, -58]]), walk=dict(SWF=[[28, 33, 30], [28, 33, 30], [2, 0, -3]], SWB=[[-3, -6, -8], [-28, -33, -29], [-28, -33, -30]]),
                    slide=dict(SWF=[[122, 98, 88], [122, 98, 88], [34, 30, 22]], SWB=[[-6, -10, -14]] * 3), kick=dict(SWF=[[156, 140, 116], [156, 140, 116], [10, 4, 0]], SWB=[[-4, -6, -8], [-16, -19, -17], [-18, -21, -19]])))
json.dump(dict(b, views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -8, 'sprint'], [-55, 8, 'slide']]), open('look_t20.json', 'w'))
json.dump(dict(b, cols=3, size=[700, 600], views=[[15, 12, 'stand', [0, 0, 0], 3.4], [-155, 16, 'stand', [0, 0, 0], 3.4], [-28, 8, 'sprint', [0, 0, 0], 3.4], [60, 32, 'stand', [0, .4, 0], 3.4], [150, 30, 'stand', [0, .4, 0], 3.4], [160, 10, 'sprint', [0, 0, 0], 3.4]]), open('look_t20z.json', 'w'))
json.dump(dict(b, use=[n for n in own if 'Cape' not in n], views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [-50, 5, 'kick']]), open('look_t20c.json', 'w'))
