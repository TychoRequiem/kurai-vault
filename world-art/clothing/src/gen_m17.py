"""gen_m17.py: writes look_m17.json (12 views), look_m17z.json (close-ups, full-size maps), look_m17g.json (glove trial)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
TEAL, GREY, DARK, LIN2 = '#30505f', '#666a7c', '#2d313c', '#c6c9cf'          # measured in the game light (OUTFIT-BRIEF); the preview is warmer
sets = dict(v17='mist17', d3='leaf3', mistshared='mistshared', sandshared='sandshared'); use = {'TealTop', 'LongGlove', 'MistWaistWrap', 'MistMottleHip', 'MistMottleLeg', 'SandShinWrap', 'MistCuffSandal', 'SandFoot'}
def look(views, size, cols, use=use, sets=sets, **k):
    hide = sorted({n for t in sets.values() for n in parts(t) if n not in use and n[:-1] not in use})
    return dict(sets=list(sets), tag=list(sets.values()), shirt='leaf3_shirt.png', pants='leaf43_pants.png', shirt_tint=TEAL, pants_tint=GREY, skin='#e0a985', skirt=0, tint=dict(TealTop=TEAL, LongGlove=DARK, NightGlove=DARK, MistWaistWrap=LIN2, MistMottleHip=GREY, MistMottleLeg=GREY, SandShinWrap=LIN2, MistCuffSandal=DARK, SandFoot='skin'), hide=hide, views=views, size=size, span=5.4, center=[0, -.8, 0], cols=cols, heady=0, **k)
w = lambda n, d: json.dump(d, open(f'{H}/look_{n}.json', 'w'))
V = [[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [-35, 10, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [-90, 4, 'sprint'], [200, -10, 'sprint'], [-55, 8, 'slide'], [150, -8, 'slide'], [-50, 5, 'kick'], [150, 14, 'stand']]
w('m17', look(V, [420, 640], 4)); C = [0, .35, 0]
w('m17z', look([[0, 6, 'stand', C, 2.7], [180, 10, 'stand', C, 2.7], [-32, 22, 'arms', C, 2.9], [-75, 8, 'sprint', C, 2.9]], [640, 640], 2, small=0))
G = [[-20, 6, 'stand', [.3, -.1, 0], 4.2], [160, 6, 'stand', [.3, -.1, 0], 4.2]]
w('m17g', look(G, [560, 560], 2)); s = dict(sets); s.pop('d3'); s['l45'] = 'leaf45low'; w('m17n', look(G, [560, 560], 2, (use - {'LongGlove'}) | {'NightGlove'}, s))
