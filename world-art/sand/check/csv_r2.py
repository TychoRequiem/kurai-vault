"""round 2: adds the columns fixed / looked at again to inspection-2026-12-23.csv"""
import csv
F=r'C:\Users\matvo\Documents\Claude Game\world-art\sand\inspection-2026-12-23.csv'
R={1:('yes: collider removed, with 55 more of the same kind (empty or left over)','ray test: free'),2:('yes: collider removed','ray test: free'),3:('yes: collider removed','ray test: free'),4:('yes: collider removed','ray test: free'),
5:('yes: all 9 item groups moved to the 9 new counters, facing the customer, on trays','picture + playtest: all 21 goods on sale reachable, one real click (refused: not own village)'),6:('yes: board moved to the new mission board; collider that blocked the clicks fixed','picture + playtest: 4 of 4 clicks arrive'),7:('yes: board and training spots moved; the board stood in a staircase, now beside it; collider that blocked the clicks fixed','picture + playtest: 4 of 4 clicks arrive'),
8:('yes: old baskets/cups removed, shop goods in their place','picture ok'),9:('yes: same','picture ok'),10:('yes: same','picture ok'),11:('yes: raised sill with step at all 6 terrace doors','picture ok'),
12:('yes: about 760 parts of 30 kinds made solid (jars, piles, racks, benches, pool rim)','ray test ok'),13:('yes: frames, sills and bars at the 6 staircases with holes','picture ok'),
14:('yes: 4 different furnishings; own plaster colour and band in 9 shops, tea house, clinic, training hall and leader hall','picture ok'),15:('yes: 8 water stores have a hanging sail on 4 posts','picture ok'),16:('yes: inner banners shorter, colours swapped','picture ok'),
17:('yes: 23 groups of fallen rock along the cliff foot','picture ok'),18:('no change: only visible from behind the cliff, outside the closed edge','ray test: edge wall in front'),19:('yes: rods stand in a wooden rack','picture ok'),20:('yes: bridge turned, lands by the roof door, steps down inside','picture ok')}
rows=list(csv.reader(open(F,encoding='utf-8-sig')))
h=rows[0][:6]+['fixed (round 2)','looked at again']; out=[h]
for r in rows[1:]: out.append(r[:6]+list(R[int(r[0])]))
csv.writer(open(F,'w',newline='',encoding='utf-8'),quoting=csv.QUOTE_ALL).writerows(out); print(len(out)-1)
