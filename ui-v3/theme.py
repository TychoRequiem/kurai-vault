"""Night ink, calm version (owner 2026-12-22: "some parts are too much and too bright, not everyone is a leaf villager").
One quiet accent per village, set with VILLAGE=<name>. Life is always dark red, chakra always slate blue."""
import os
V = os.environ.get("VILLAGE", "leaf")
#          accent (r,g,b)     day view   dusk view      place, line, person, clan, shop, board line, gate line
VILLAGES = {
 "leaf":      ((150, 62, 48),   "day",      "leaf_street", "Shrine Hill", "Count the gates; they never come out the same", "Tadao Senju", "Senju"),
 "sand":      ((172, 126, 72),  "sand_day", "sand_street", "The Canyon Mouth", "Drink before you walk", "Rei Tanzaku", "none"),
 "mist":      ((104, 146, 152), "rainplate","rainplate",   "The Long Pier", "The far end is never there twice", "Isao Kirishima", "none"),
 "cloud":     ((116, 128, 164), "rainplate","rainplate",   "The High Stair", "Hold the rope when the bell rings", "Nao Tetsuda", "none"),
 "stone":     ((150, 122, 98),  "sand_day", "rainplate",    "The Split Boulder", "Older than the wall around it", "Gen Iwamoto", "none"),
 "whirlpool": ((78, 116, 164),  "rainplate","rainplate",   "The Broken Shore", "The water still turns here", "Mio Uzuhara", "none"),
 "rogue":     ((128, 126, 122), "rainplate","leaf_gate",   "Open country", "No banner flies here", "No name given", "unknown"),
}
ACC, DAY, DUSK, PLACE, LINE, NAME, CLAN = VILLAGES[V]
def acc(a=1): return f"rgba({ACC[0]},{ACC[1]},{ACC[2]},{a})"
RED = acc()                                                         # thin lines, key hints
SEL = f"linear-gradient(90deg,{acc(.46)},{acc(.10)} 88%)"           # behind the chosen thing
GLOW = acc(.13)                                                     # soft ink behind a big object
LIFE, LIFE2, CHAKRA = "#8C2F27", "#6E221C", "#6C93A8"
GOLD = "#B79C6B"                                                    # small headings, speakers
VNAME = {"rogue": "no village"}.get(V, "the "+V.capitalize()); VTITLE = {"rogue": "None"}.get(V, V.capitalize())
MARK = None if V == "rogue" else f"mark_{V}"
RANK = "rogue" if V == "rogue" else "genin"
