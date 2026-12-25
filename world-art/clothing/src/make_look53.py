"""make_look53.py: writes the look files of Sand 53. Everything of the shared sets that 53 does not use is hidden, read from the part lists"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models/'
OCH, LEA, LIN = '#8f7a55', '#463c38', '#bfbdb7'
b = dict(moving='53', maps={}, sets=['v53', 'sandshared', 'l43'], tag=['sand53', 'sandshared', 'leaf43low'], shirt='sand53_shirt.png', pants='leaf43_pants.png', shirt_tint=OCH, pants_tint=LIN, skin='#c98a63',
         tint=dict(SplitShirt=OCH, SplitShirtSleeve=OCH, WorkBib=LEA, WorkBibSkirt=LEA, WorkBibBow=LEA, SandGatherHip=LIN, BaggyLeg=LIN, SandCrossSandal='#574b46', SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
use = ('BaggyLegR', 'BaggyLegL', 'SandGatherHip', 'SandCrossSandalR', 'SandCrossSandalL', 'SandFootR', 'SandFootL')
b['hide'] = [k for f in ('sandshared', 'leaf43low') for k in json.load(open(f'{M}{f}_parts.json')) if k not in use]
b['views'] = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-32, 10, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [165, 12, 'sprint'], [-55, 8, 'slide'], [90, 4, 'slide'], [-50, 5, 'kick']]
w = lambda n, d: json.dump(d, open(f'{H}/look_{n}.json', 'w')); w('s53', b)
w('s53z', dict(b, size=[760, 760], cols=2, views=[[-20, 8, 'stand', [0, .1, 0], 2.9], [180, 8, 'stand', [0, .1, 0], 2.9], [-20, 8, 'stand', [0, -1.7, 0], 2.9], [150, 20, 'stand', [0, .1, 0], 2.9]]))
t = dict(b, hide=b['hide'] + ['WorkBib', 'WorkBibBow'], views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [200, -6, 'sprint']]); del t['moving']; w('s53t', t)
u = json.load(open(H + '/look_s48.json'))          # the apron over another outfit: tunic and trousers of Sand 48
w('s53o', dict(b, sets=['v53', 'v48', 'sandshared'], tag=['sand53', 'sand48', 'sandshared'], shirt='sand48_shirt.png', shirt_tint='#664548', pants_tint='#463c38', tint=dict(b['tint'], **{k: v for k, v in u['tint'].items()}), hide=['SplitShirt', 'SplitShirtSleeveR', 'SplitShirtSleeveL', 'TravelCoat', 'TravelSleeveR', 'TravelSleeveL', 'SandCrossSandalR', 'SandCrossSandalL', 'SandGatherLegShortR', 'SandGatherLegShortL'], views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [90, 4, 'stand']]))
G = '#857661'          # the ochre a step greyer, to compare
w('s53g', dict(b, shirt_tint=G, tint=dict(b['tint'], SplitShirt=G, SplitShirtSleeve=G), views=[[0, 4, 'stand'], [180, 6, 'stand']], cols=2))
