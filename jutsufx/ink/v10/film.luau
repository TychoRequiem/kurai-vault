-- Three casts of the installed Fireball for a film, in slow motion (Edit, main). Needs preview.luau loaded and nothing in _G.InkP.src. Returns start times in ms.
local P=_G.InkP local S=6 P.src=nil P.slow=S local V=P.load() P.setSlow(S)
local V3=Vector3.new local O=V3(0,3000,0) local cam=workspace.CurrentCamera local L=game.Lighting
local pic={} for k,id in V.FX.Sheet do if k:sub(1,2)=='f9' or k:sub(1,3)=='f10' then local d=Instance.new('Decal') d.Texture=id table.insert(pic,d) end end
game:GetService('ContentProvider'):PreloadAsync(pic) -- KuraiFire10b: every sheet first, so the fire is never missing
local clk,fov,cf=L.ClockTime,cam.FieldOfView,cam.CFrame game.StarterGui.ShowDevelopmentGui=false
local man=P.floor(Enum.Material.Slate,Color3.fromRGB(84,84,92),O) man:PivotTo(CFrame.lookAt(O+V3(0,3,0),O+V3(0,3,-50)))
man.Humanoid.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None local out={}
local function shot(clock,eye,to,target)
	L.ClockTime=clock cam.CFrame=CFrame.lookAt(O+eye,O+to) cam.FieldOfView=60 task.wait(1.5)
	table.insert(out,DateTime.now().UnixTimestampMillis)
	V.charge({jutsu="Fire_Ember",char=man,time=.4}) P.wait(.4)
	local from=O+V3(0,3.6,-3) local id="f"..clock
	V.fly({jutsu="Fire_Ember",id=id,from=from,dir=V3(0,0,-1),speed=48,range=100,size=4.2}) P.wait((target-3)/48)
	V["end"]({id=id,at=O+V3(0,3.6,-target),hit=true}) P.wait(1.8)
end
shot(17.4,V3(27,7,-24),V3(0,5.5,-24),36) -- warm-up, not used: loads the pictures
shot(17.4,V3(27,7,-24),V3(0,5.5,-24),36)
shot(14,V3(4,7,12),V3(0,4,-20),34)
shot(18.4,V3(-20,7,-46),V3(0,4.5,-24),34)
table.insert(out,DateTime.now().UnixTimestampMillis)
P.clear() L.ClockTime=clk cam.FieldOfView,cam.CFrame=fov,cf game.StarterGui.ShowDevelopmentGui=true
return table.concat(out," ")
