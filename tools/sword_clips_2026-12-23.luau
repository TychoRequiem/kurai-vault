-- sets the new sword clips of 23 Dec in a village (same as package DefaultAnims in main); writes only if every clip still has the old or the new id
local PLACE = 0
assert(game.PlaceId == PLACE and not game:GetService("RunService"):IsRunning())
local LIST = "SameCounter=114780831556255,75577043451281;KatanaAir0=117940362470750,18522310264;KatanaAir1=116405593128240,98807567642896;KatanaAir2=84321621485281,109363146500784;KatanaAir3=109193329707255,120943084853646;KatanaAir4=104644300246553,88706114199843;SwordGrip=85861653649442,18522310118;SwiftSlash=140023619608617,18522310381;HimRelease0=96180763871768,18522310253;HimRelease1=85185401550342,18522395920;HimRelease2=82867787214460,18522396022;HimRelease3=95951698738500,18522395906;HimRelease4=116792581287948,18522305242;BigSwordRun=129576209953557,98637336728366;KibaBladesRun=81495363887210,72276991327614;Longsword0=96180763871768,18522386005;Longsword1=85185401550342,18522310030;Longsword2=82867787214460,18522305175;Longsword3=95951698738500,18522386068;Longsword4=116792581287948,18522370047;HeavyBlade0=129036727470127,130399868909738;HeavyBlade1=106949316811273,73144137670240;HeavyBlade2=89639827977597,71679534741933;HeavyBlade3=93610381330556,70806535936762;HeavyBlade4=112539913736232,115058084701790;HeavyBladeHeavy=78458564545589,115862802460357;KDrawCut=103964334419143,127870349850719;KSpinSlash=135720965496320,106541461565150"
local D, todo, same, odd = game.ReplicatedStorage.DefaultAnims, {}, 0, {}
for name, new, old in LIST:gmatch("(%w+)=(%d+),(%d+)") do
	local a = D:FindFirstChild(name, true)
	local id = a and a.AnimationId:match("%d+")
	if id == new then same += 1 elseif id == old then table.insert(todo, { a, new, old }) else table.insert(odd, name .. ":" .. tostring(id)) end
end
if #odd == 0 then
	for _, t in todo do t[1]:SetAttribute("OldIdSlices", "rbxassetid://" .. t[3]) t[1].AnimationId = "rbxassetid://" .. t[2] end
end
return "changed " .. (#odd == 0 and #todo or 0) .. " same " .. same .. " odd " .. table.concat(odd, ",")