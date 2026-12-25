"""KuraiOldForms: puts the older jutsu into copies of the vault's scripts (which equal the live ones of 25 December, 17:30) -> out/. python build.py
InkView: listens to set and poke, loads the new modules. InkLightning: lends its tools (View.Bolt). JutsuBook: rows. InkJutsu is patched in Studio from the live text (install.luau)."""
import os
D=os.path.dirname(os.path.abspath(__file__)); I=os.path.dirname(D); O=D+"/out"; os.makedirs(O,exist_ok=True)
r=lambda p:open(p,encoding="utf8",newline="").read()
def w(n,s): open(f"{O}/{n}.luau","w",encoding="utf8",newline="").write(s); print(n,len(s.encode()))
def once(s,a,b): assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
v=r(I+"/InkView.luau")
v=once(v,'"InkFlame", "InkThorns" }','"InkFlame", "InkThorns", "InkBolts", "InkDragon", "InkSeals" }')
v=once(v,'fall = true, flicker = true, burn = true }','fall = true, flicker = true, burn = true, set = true, poke = true }')
v=once(v,'-- KuraiOneBall 2026-12-24: the server\'s hit','''-- KuraiOldForms 2026-12-25: something that stays for a while (a trap, a coat, a copy, a ring of seals). View.Set[jutsu](d) -> { poke = function(d), stop = function(d) }.
-- d.time = how long it stays, d.age = how long it has been there already for whoever comes later. Something that flies may have poke as well (it is told where it is)
View.Set = {}
function View.set(d)
	local make = View.Set[d.jutsu]
	if not make or flying[d.id] then return end
	flying[d.id] = make(d)
	task.delay(d.time - (d.age or 0) + 1.5, function() View["end"]({ id = d.id, quiet = true }) end)
end
function View.poke(d)
	local f = flying[d.id]
	if f and f.poke then f.poke(d) end
end

-- KuraiOneBall 2026-12-24: the server's hit''')
w("InkView",v)
l=r(I+"/InkLightning.luau").rstrip(); assert l.endswith("\nend")
l=l[:-4]+'''
	-- KuraiOldForms 2026-12-25: the same tools for InkBolts, InkDragon and InkSeals
	View.Bolt = { key = key, light = light, shape = shape, knots = knots, after = after, strip = strip, spot = spot, facing = facing, glow = glow, palm = palm, land = land, pin = pin, ball = ball, palmOf = palmOf, living = living, AIR = AIR, HOT = HOT }
end
'''
w("InkLightning",l)
b=r(I+"/JutsuBook.luau")
rows='''	-- KuraiOldForms 2026-12-25 (SmexyWaffles): the older jutsu. Numbers of the old forms; Skin really hurts now (before, nothing read its 6)
	Lightning_Snare = { "Trap", { wind = 0.4, range = 40, arm = 0.6, trigger = 5, splash = 7, damage = 22, duration = 30 } },
	Lightning_Skin = { "Mantle", { wind = 0.35, duration = 10, reach = 5, every = 2, damage = 6, knockback = 8, stun = 0.2 } },
	Lightning_Dragon = { "Dragon", { wind = 0.7, speed = 84, range = 160, size = 4.5, homing = 3, damage = 40, splash = 6, knockback = 35 } },
	Lightning_Twins = { "Twins", { wind = 0.4, count = 3, speed = 53, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Lightning_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 126, reach = 40, size = 2.4, damage = 16, splash = 3 } },
'''
a='	Wind_Gust = { "Blade"'; w("JutsuBook",once(b,a,rows+a))
