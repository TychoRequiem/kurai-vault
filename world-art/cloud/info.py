import plan as P, json
print(P.TRAIN,P.ORE,P.FIRE,P.PLAZA,P.NSQ,P.SCHOOL,P.COURT,P.OUT)
d=json.load(open('exp/build.json'));print(d['S'])
I=json.load(open('plan.json'))['items']
print([(i['m'],i['x'],i['y'],i['z'],i['r']) for i in I if i['m'] not in P.HOUSE])
print({m:(P.cen(m),P.MESA[m].get('h')) for m in P.MESA})
print([(w,[tuple(round(v) for v in p) for p in (P.WAYS[w]['P'][0],P.WAYS[w]['P'][-1])],P.WAYS[w]['k']) for w in P.WAYS])
print([(n,[tuple(round(v) for v in p) for p in (s['S'][0],s['S'][-1])],s['y']) for n,s in P.STREET.items()])
print([p for p in d['P'] if p[0] in('notice','pavil','oretools','shrine','well','sign_')])
