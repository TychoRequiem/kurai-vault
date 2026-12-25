# python build.py : ../InkWater.luau with its solid water put in from the *.part.luau here -> InkWater.luau here. Works before and after each install.
import os, re
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(os.path.join(H, p), encoding="utf8").read().replace("\r\n", "\n")
M = "\t---------------------------------------------------------------- "; o = rd("../InkWater.luau")
def put(start, end, part):
    global o
    assert o.count(start) == 1 and o.count(end) == 1, (start, o.count(start), end, o.count(end)); a, b = o.index(start), o.index(end); assert a < b; o = o[:a] + rd(part) + o[b:]
put(M + ("KuraiSolidWater" if M + "KuraiSolidWater" in o else "the breath in: two threads"), M + "RIVER JET", "ball.part.luau")
put(M + "RIVER JET", M + "THE WAVE", "jet.part.luau")
put(M + "WELLSPRING", "\tView.Hit.Water_Tide = ", "spring.part.luau")
def once(x, y):
    global o
    if y in o: return
    assert o.count(x) == 1, x; o = o.replace(x, y)
# the paint stays in memory, and every shape is drawn once after joining, like the wave's
once('for _, set in { { "rise", 5 }, { "roll", 7 }, { "fall", 6 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal from = FX.Parts["t" .. set[1] .. k]',
     'for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 0 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal from = FX.Parts[set[1] .. k]')
if 'local p = FX.stone("t" .. set[1] .. k)\n\t\t\t\tp.Size, p.Transparency' in o:
    once('for _, set in { { "rise", 5 }, { "roll", 7 }, { "fall", 6 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal p = FX.stone("t" .. set[1] .. k)\n\t\t\t\tp.Size, p.Transparency',
         'for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 3 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal p = FX.stone(set[1] .. k)\n\t\t\t\tp.Size, p.Transparency')
o, n = re.subn(r'\{ "wball", 3 \}[^\n]* do\n', '{ "wball", 3 }, { "wsplash", 5 }, { "wjet", 3 }, { "wjethead", 3 }, { "wpool", 2 }, { "wspring", 5 } } do\n', o); assert n == 1
o, n = re.subn(r"\(n // 7 - [\d.]+\) \* 9", "(n // 7 - 3) * 9", o); assert n == 1
open(os.path.join(H, "InkWater.luau"), "w", encoding="utf8", newline="\n").write(o); print(len(o))
