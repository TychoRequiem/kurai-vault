# python build.py : ../InkWater.luau with its solid water put in from the *.part.luau here -> InkWater.luau here. Works before and after each install.
import os, re
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(os.path.join(H, p), encoding="utf8").read().replace("\r\n", "\n")
M = "\t---------------------------------------------------------------- "; o = rd("../InkWater.luau")
def put(start, end, part):
    global o
    assert o.count(start) == 1 and o.count(end) == 1, (start, o.count(start), end, o.count(end)); a, b = o.index(start), o.index(end); assert a < b; o = o[:a] + rd(part) + o[b:]
put(M + ("KuraiSolidWater" if M + "KuraiSolidWater" in o else "the breath in: two threads"), M + "RIVER JET", "ball.part.luau")
put(M + "RIVER JET", M + "THE WAVE", "jet.part.luau")
put(M + "THE WAVE", M + "WELLSPRING", "tide.part.luau")
put(M + "WELLSPRING", "\tView.Hit.Water_Tide = ", "spring.part.luau")
# the flat pictures of before and what only they used
o = re.sub(r'\t?FX\.Sheet\.wa(?:ter|ve)\w+ = "rbxassetid://\d+"\n', "", o)
if "\t-- one big shape: kind" in o: a = o.index("\t-- one big shape: kind"); o = o[:a] + "\n" + o[o.index(M + "KuraiSolidWater"):]
o = re.sub(r"\tlocal LAID = [^\n]*\n", "", o)
if not re.search(r"[^\w.]key\(", o.replace("local function key(", "")): a = o.index("\tlocal function key("); o = o[:a] + o[o.index("\tlocal function light("):]
o = o.replace("-- The ball is drawn from its own source clip, the splash from real crowns of water: vfx-models/elemental-3d/ww_src.py, ww_splash.py.", "-- All of it is solid water in the style of Water Lash: vfx-models/elemental-3d/water-new.")
# KuraiRealWater 2026-12-25 (SmexyWaffles: "make it a more realistic texture"): the colours that go with the surfaces of real.py
for name, new in (("GLOW", "C(150, 196, 208)"), ("STREAM", "ColorSequence.new(C(222, 234, 236), C(62, 124, 138))"), ("DROPS", "ColorSequence.new(C(226, 238, 240), C(118, 164, 174))")):
    o, n = re.subn(rf"\tlocal {name} = [^\n]*\n", f"\tlocal {name} = {new}\n", o); assert n == 1, name
o = o.replace("solid bodies of\n\t-- water with torn edges and Water Lash's own paint, instead", "solid bodies of\n\t-- water with torn edges, since KuraiRealWater with a realistic surface (water-new/real.py), instead")
for w in ("shape(host", "along(", "FX.Sheet", "LAID"): assert w not in o, w
open(os.path.join(H, "InkWater.luau"), "w", encoding="utf8", newline="\n").write(o); print(len(o))
