"""ledges sheet + csv"""
import json, csv, os, collections
from PIL import Image, ImageDraw, ImageFont
ROOT = r"C:\Users\matvo\Documents\Claude Game"
D = ROOT + r"\world-art\mist"
B = r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results" + "\\"
def p(i): return Image.open(B + (i if i.endswith('webp') else "mcp-Roblox_Studio-blob-" + i + ".jpg")).convert("RGB")
F = ImageFont.truetype("arialbd.ttf", 20)
def fit(m, W, H):
    r = max(W / m.width, H / m.height); m = m.resize((round(m.width * r), round(m.height * r)), Image.LANCZOS); l, u = (m.width - W) // 2, (m.height - H) // 2
    return m.crop((l, u, l + W, u + H))
own = "image-ca4392612577fdef5ba8ee389d37cfd8cc9e96dfb65ea67de729954d6e74fb95.webp"
big = [("Your spot - before (your picture)", own), ("Your spot - after", "1798098852567-xsc21c"), ("After, player height on the hall side", "1798098853619-asxqg0"), ("After, from the water", "1798098855537-1d2e6p")]
R = [("Foot of the south ramp", "1798097145311-ax7xc9", "1798098854636-gh782l"), ("Fork north of the hall", "1798097164050-dz3sze", "1798098880752-ubxwer"), ("Way up to the high terrace", "1798097166080-83masf", "1798099414857-qsrmqv"),
     ("Stone bridge west", "1798097171837-3vmedh", "1798098887637-v6uxql"), ("Timber bridge landing", "1798097173880-xlz0g9", "1798098696214-uoxjok"), ("Gate bridge", "1798097233676-ppbzkq", "1798099230020-vy3svk"), ("Smithy bridge", "1798097234579-tzkhwh", "1798099438000-6ermyp"),
     ("Shore bridge", "1798097240561-f4qoey", "1798099235912-8g992z"), ("Ferry bridge", "1798097246320-1a05qa", "1798098894527-vm0zhp"), ("Big stair", "1798097749830-85lki6", "1798098695200-ja9xuj"), ("Top of the big stair", "1798097750819-13ljwj", "1798099264916-25au9z"),
     ("Pier", "1798097756689-yzxrxg", "1798098688308-k899m8"), ("Water stair", "1798097758720-86rz8l", "1798098687294-tuwq5t"), ("Jetty stair", "1798097757705-62v6nd", "1798098689325-dloazi")]
one = [("After: east foot", "1798099224163-dc2pzs"), ("After: west foot", "1798099218278-8r2xpr"), ("After: gate bridge, land end (grass gone)", "1798099370056-d4dbzr"), ("After: shore bridge, land end", "1798099378068-8pknez"), ("After: training bridge", "1798099426370-4qq6tu"), ("After: field bridge", "1798099432257-2oloyw")]
W, G, T, H, h = 900, 6, 30, 560, 400
o = Image.new("RGB", (W * 2 + G, 2 * (H + T) + (len(R) + 3) * (h + T)), (18, 18, 18)); d = ImageDraw.Draw(o)
def put(t, i, c, y, k): o.paste(fit(p(i), W, k), (c * (W + G), y + T)); d.text((c * (W + G) + 6, y + 4), t, (240, 240, 240), F)
for i, (t, m) in enumerate(big): put(t, m, i % 2, i // 2 * (H + T), H)
y = 2 * (H + T)
for t, a, b in R: put(t + " - before", a, 0, y, h); put(t + " - after", b, 1, y, h); y += h + T
for i, (t, m) in enumerate(one): put(t, m, i % 2, y + i // 2 * (h + T), h)
P = ROOT + r"\progress\villages\mist-ledges-2026-12-24.jpg"; o.save(P, quality=82); print(o.size, os.path.getsize(P) // 1024, "KB")
o.resize((o.width // 3, o.height // 3)).save(r"C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\ledge_sheet.jpg")

J = json.load(open(D + r"\ledges\info.json"))['junctions']; rows = []; seen = set()
FX = {'water stair or jetty': ("kerb stopped raw at the opening", "end stone each side, flat threshold"), 'ladder': ("kerb stopped raw at the opening", "end stone each side"), 'timber bridge': ("kerb ran raw into the bridge", "end stones"),
      'roof landing': ("planks lay straight on the paving edge", "stone threshold and post bases"), 'wood landing': ("planks lay straight on the paving edge", "stone threshold"), 'pier': ("raw kerb ends, no threshold", "end stones, threshold"),
      'big stair': ("no kerb on the terrace beside the stair, raw side walls", "kerb, posts, walls run into them"), 'big stair foot': ("lowest step ended loose", "threshold and posts")}
WAY = ("deck lay as a loose sheet over the paving, loose post boxes, wall ends open", "flush deck, threshold, one post per corner with both walls running into it")
for q, k, x, z, yy in J:
    key = (k, round(x), round(z), q)
    if key in seen: continue
    seen.add(key); rows.append((q, k, x, z, yy, *FX.get(k, WAY)))
W0 = ("deck overlapped the hall edge 2 studs as a slanted sheet, caps in mid-air, doubled stones", "flush deck, threshold, one corner post, new hall edge stone")
for n, x, z in (('south', 0, 83.1), ('west', -83.1, 0), ('north', 0, -83.1), ('east', 83.1, 0)): rows.append(('hall', 'hall mouth ' + n, x, z, 18, *W0))
for n, x, z in (('north', -4, -104), ('up', -14.4, -125.8), ('isle', 6.4, -125.8)): rows.append(('fork', 'fork mouth ' + n, x, z, 18, "three decks overlapped", "own paved landing, posts shared by both walls"))
for n, x, z in (('south', 19, 171), ('west', -156, -22), ('east', 158, 33), ('isle', 62, -183)): rows.append(('street', 'ramp foot ' + n, x, z, 6, "deck ended as a thin loose edge", "threshold and end posts" + (", props moved off the foot" if n != 'south' else "")))
for n, x, z in (('gate', 4, 345), ('shore', -398, -27)): rows.append(('shore', 'land end ' + n, x, z, 6, "raw deck end, grass through the deck" if n == 'gate' else "raw deck end", "threshold, end posts, ground instead of grass under the deck"))
with open(D + r"\ledges-2026-12-24.csv", 'w', newline='', encoding='utf8') as f:
    w = csv.writer(f); w.writerow("nr,area,junction,x,z,y,world_x,world_z,fault,fix,status".split(','))
    for i, r in enumerate(rows, 1): w.writerow([i, r[0], r[1], round(r[2], 1), round(r[3], 1), r[4], round(6000 + r[2], 1), round(24000 + r[3], 1), r[5], r[6], 'fixed'])
print(len(rows), collections.Counter(r[1].split(' ')[0] for r in rows))
