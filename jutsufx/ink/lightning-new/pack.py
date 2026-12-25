# pack.py <name=file> ... : text files -> src.rbxmx in Studio's content folder, read there with game:GetObjects("rbxasset://n2r/ink/<out>.rbxmx"). First argument is <out>.
import sys,glob,os
from xml.sax.saxutils import escape
it="".join(f'<Item class="ModuleScript" referent="R{i}"><Properties><string name="Name">{a.split("=",1)[0]}</string><ProtectedString name="Source">{escape(open(a.split("=",1)[1],encoding="utf8").read())}</ProtectedString></Properties></Item>' for i,a in enumerate(sys.argv[2:]))
for p in glob.glob(os.path.expanduser(r"~\AppData\Local\Roblox\Versions\*\content\n2r\ink")): open(os.path.join(p,sys.argv[1]+".rbxmx"),"w",encoding="utf8",newline="\n").write('<roblox version="4">'+it+'</roblox>')
