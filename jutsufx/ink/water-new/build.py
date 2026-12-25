# python build.py : ../InkWater.luau with the Water Ball's part replaced by ball.part.luau -> InkWater.luau here. Works before and after the install.
import os
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda p:open(os.path.join(H,p),encoding="utf8").read().replace("\r\n","\n")
s=rd("../InkWater.luau"); M="\t---------------------------------------------------------------- "
a=s.index(M+"KuraiSolidWater") if "KuraiSolidWater 2026-12-25 (SmexyWaffles" in s else s.index(M+"the breath in: two threads"); b=s.index(M+"RIVER JET")
o=s[:a]+rd("ball.part.luau")+s[b:]
J=o.index(M+"RIVER JET"); K=o.index(M+"THE WAVE"); o=o[:J]+rd("jet.part.luau")+o[K:]
def once(x,y):
    global o
    if y in o: return
    assert o.count(x)==1,x; o=o.replace(x,y)
o=o.replace('{ "wsplash", 5 } }','{ "wsplash", 5 }, { "wjet", 3 }, { "wjethead", 3 } }').replace('(n // 7 - 1.5) * 9, -70)','(n // 7 - 2.5) * 9, -70)')
# its paint stays in memory and its shapes are drawn once after joining, like the wave's
once('for _, set in { { "rise", 5 }, { "roll", 7 }, { "fall", 6 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal from = FX.Parts["t" .. set[1] .. k]',
     'for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 0 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal from = FX.Parts[set[1] .. k]')
once('for _, set in { { "rise", 5 }, { "roll", 7 }, { "fall", 6 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal p = FX.stone("t" .. set[1] .. k)\n\t\t\t\tp.Size, p.Transparency',
     'for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 3 }, { "wsplash", 5 }, { "wjet", 3 }, { "wjethead", 3 } } do\n\t\t\tfor k = 0, set[2] do\n\t\t\t\tlocal p = FX.stone(set[1] .. k)\n\t\t\t\tp.Size, p.Transparency')
once('(n % 7 - 3) * 9, (n // 7 - 1) * 9, -70)','(n % 7 - 3) * 9, (n // 7 - 2.5) * 9, -70)')
open(os.path.join(H,"InkWater.luau"),"w",encoding="utf8",newline="\n").write(o); print(len(o))
