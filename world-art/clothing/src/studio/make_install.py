import os
d=os.path.dirname(os.path.abspath(__file__)); r=lambda f:open(os.path.join(d,f),encoding='utf-8').read()
q=lambda s:(assert_(s) or "[=====["+"\n"+s+"]=====]")
def assert_(s): assert "]=====]" not in s
open(os.path.join(d,'_install_full.luau'),'w',encoding='utf-8',newline='\n').write("local SOURCES = { Catalog = "+q(r('Catalog.luau'))+", Wardrobe = "+q(r('Wardrobe.luau'))+" }\n"+r('install.luau'))