"""looks15.py: writes look_m15.json (standing and poses) and look_m15z.json (close). With the shared Mist pieces. Rendered with look_s52.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); T = '#44485a'
b = dict(sets=['v15', 'mistshared', 'sandshared'], tag=['mist15', 'mistshared', 'sandshared'], use=['DiagTunic', 'MistStripeSleeve', 'MistMottleHip', 'MistMottleLeg', 'MistPlainShin', 'MistCuffSandal', 'SandFoot'], shirt='leaf43_shirt.png', pants='leaf43_pants.png', shirt_tint='#6a6e82', pants_tint='#2d313c', skin='#a9714d',
         tint=dict(DiagTunic=T, DiagTunicFront=T, DiagTunicBack=T, MistStripeSleeve='#6a6e82', MistMottleHip='#666a7c', MistMottleLeg='#666a7c', MistPlainShin='#2d313c', MistCuffSandal='#2d313c', SandFoot='skin'),
         size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, bones='mist15_bones.json', stem='v15', panels=['DiagTunicFront', 'DiagTunicBack'],
         cloth=dict(sprint=dict(F=[[66, 70, 68], [66, 70, 66], [10, 2, -8]], B=[[-12, -20, -26], [-54, -58, -56], [-56, -60, -58]]), walk=dict(F=[[28, 33, 32], [28, 33, 32], [2, 0, -3]], B=[[-3, -6, -8], [-28, -33, -31], [-28, -33, -32]]),
                    slide=dict(F=[[136, 100, 86], [136, 100, 86], [34, 30, 22]], B=[[-6, -10, -14]] * 3)))
json.dump(dict(b, views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -10, 'sprint'], [-55, 8, 'slide']]), open('look_m15.json', 'w'))
json.dump(dict(b, cols=2, size=[840, 700], views=[[15, 12, 'stand', [0, 0, 0], 3.4], [-155, 14, 'stand', [0, 0, 0], 3.4]]), open('look_m15z.json', 'w'))