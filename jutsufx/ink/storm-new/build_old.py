"""Puts the three old lightning jutsu into copies of the scripts: InkLightning (look), JutsuBook (rows). InkJutsu is put together in Studio from the live text. Done and in main on 25 December; to build again, start from the backups without KuraiOldThree. python build_old.py"""
import os
D=os.path.dirname(os.path.abspath(__file__)); I=os.path.dirname(D); r=lambda p:open(p,encoding="utf8",newline="").read()
def w(n,s): open(os.path.join(D,n),"w",encoding="utf8",newline="").write(s); print(n,len(s.encode()))
s=r(I+"/InkLightning.luau").rstrip(); assert s.endswith("\nend") and "KuraiOldThree" not in s; w("InkLightning.luau",s[:-4]+r(D+"/OldThree.luau").rstrip()+"\nend\n")
b=r(I+"/JutsuBook.luau"); a="	Wind_Gust = { \"Blade\""; assert b.count(a)==1 and "Lightning_Wire = {" not in b
rows="""	-- KuraiOldThree 2026-12-25: numbers of the old forms: 8 x 1.5, 18 x 1.8 after 1.2 s, 9 strikes of 8 and at most 3 each
	Lightning_Wire = { "Wire", { wind = 0.2, ticks = 8, gap = 0.09, speed = 300, range = 45, fan = 16, size = 1.6, damage = 1.5, knockback = 6 } },
	Lightning_Lance = { "Blade", { wind = 1.2, speed = 238, range = 140, size = 1.2, damage = 32.4, pierce = true, knockback = 14 } },
	Lightning_Sky = { "Sky", { wind = 0.3, range = 90, radius = 16, drops = 9, over = 1.4, warn = 0.3, splash = 4.5, damage = 8, most = 3 } },
""".replace('Lightning_Lance = { "Blade"','Lightning_Lance = { "Lance"'); w("JutsuBook.luau",b.replace(a,rows+a))
