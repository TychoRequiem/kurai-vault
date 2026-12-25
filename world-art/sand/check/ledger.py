"""ledger.py <dump txt>: every placed model of Sand -> ledger csv. Verdicts per kind and per copy live in verdicts.json (edit that, not the csv).
looked = seen from close by in a capture; measured = position, ground contact, clipping and collision tested by script."""
import sys, json, csv, collections
D = r'C:\Users\matvo\Documents\Claude Game\world-art\sand'
J = json.load(open(D + r'\check\verdicts.json', encoding='utf8')); K, C, OUT = J['kinds'], J['copies'], J['outside']
R = []
for l in open(sys.argv[1], encoding='utf8'):
    p = l.strip().rstrip('.').split('|')
    if len(p) < 7: continue
    f, n, x, y, z, s, parts = p[:7]; hard = p[7].rstrip('.') if len(p) > 7 else ''; key = f'{f}/{n}'; at = f'{float(x):.0f},{float(z):.0f}'
    v = {**K.get(n, {}), **K.get(key, {}), **C.get(f'{n}@{at}', {})}; typ = 'outside building' if key in OUT or f'{key}@{at}' in OUT else f.lower()
    o = OUT.get(f'{key}@{at}') or OUT.get(key) or {}
    v = {**v, **o}; R.append([key, typ, x, y, z, s, parts, hard, v.get('looked', 'n'), 'y' if f not in ('Cliffs', 'BeyondExit') or v.get('looked') == 'y' else 'n', v.get('verdict', 'OPEN'), v.get('fault', ''), v.get('fixed', ''), v.get('again', 'n')])
for r in J['removed']: R.append([r['name'], r.get('type', 'removed'), *r.get('at', ['', '', '']), '', '', '', 'y', 'y', r['verdict'], r['fault'], 'y', r.get('again', 'y')])
w = csv.writer(open(D + r'\ledger-2026-12-22.csv', 'w', newline='', encoding='utf-8-sig')); w.writerow('name,type,x,y,z,size,parts,collision,looked at,measured,verdict,fault,fixed,looked at again'.split(',')); w.writerows(R)
o = [r for r in R if r[10] == 'OPEN' or (r[11] and r[12] != 'y') or r[13] != 'y']; c = collections.Counter(r[0] for r in o); print(len(R), 'rows,', len(o), 'open'); print(', '.join(f'{k} {v}' for k, v in c.most_common(60)))
