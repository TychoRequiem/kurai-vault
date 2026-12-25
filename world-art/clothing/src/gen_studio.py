"""Prints the luau call that rebuilds ServerStorage.KuraiClothing Parts+Outfits (uses its _Build module) from spec.py + ids.json."""
import json, os
from spec import SPEC
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ID = json.load(open(R + '/src/ids.json'))
def tint(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; l = .3 * c[0] + .59 * c[1] + .11 * c[2]
    return ','.join('%.3g' % (max(0, min(1, l + (x - l) * ID['tintsat'])) ** ID['tintgam']) for x in c)
T = lambda k: '{' + ','.join('"%s"' % ID[k + s] for s in ('_color', '_normal', '_rough', '_metal') if k + s in ID) + '}'
def P(q, c, opt): p, _, sd = q.partition(':'); return '{"%s",%s%s}' % (p, tint(c), ',%s,"%s"' % (opt, sd) if sd else ',true' if opt == 'true' else '')
L = ['assert(game.PlaceId==18519811112) local K=game.ServerStorage.KuraiClothing', 'local r=loadstring(K._Build.Source)({mesh={"%s","%s","%s"},hb=%s,mk=%s,tex={a=%s,b=%s,c=%s},outfits={' % (ID['mesh_a'], ID['mesh_b'], ID['mesh_d'], ID['headband_y'], ID['mask_y'], T('a'), T('b'), T('c'))]
for n, s in SPEC.items():
    if n + '_shirt' in ID:
        ps = [P(p, c, 'false') for p, c in s['parts'].items()] + [P(p, c, 'true') for p, c in s.get('extra', {}).items()]
        L.append('{"%s","%s","%s","%s","%s",{%s}},' % (n, s['title'], s['village'], ID[n + '_shirt'], ID[n + '_pants'], ','.join(ps)))
print('\n'.join(L) + '}})')