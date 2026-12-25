-- TESTING only, client: slow pass for clips (the recorder reaches about 6 pictures a second). Patches copies of the Ink scripts to slowed clocks.
local P={slow=1} local K=game.ReplicatedStorage.Kurai local real,t0,v0=os.clock,os.clock(),0
function P.clock() return v0+(real()-t0)/P.slow end
function P.setSlow(s) v0=P.clock() t0=real() P.slow=s end
function P.wait(t) return task.wait((t or 0)*P.slow) end
function P.delay(t,f,...) return task.delay((t or 0)*P.slow,f,...) end
P.debris={AddItem=function(_,i,t) task.delay((t or 1)*P.slow,function() i:Destroy() end) end}
function P.info(t,...) return TweenInfo.new(t*P.slow,...) end
local function patch(s)
	s=s:gsub("os%.clock%(%)","_G.InkP.clock()"):gsub("task%.wait%(","_G.InkP.wait("):gsub("task%.delay%(","_G.InkP.delay(")
	s=s:gsub('game:GetService%("Debris"%)',"_G.InkP.debris"):gsub("TweenInfo%.new%(","_G.InkP.info(")
	return (s:gsub("local function step%(dt%)","local function step(dt)\n\tdt /= _G.InkP.slow"):gsub("cam%.CFrame %*=","local _ = cam.CFrame *"))
end
_G.InkP=P workspace.KuraiInkFX.Name="KuraiInkFX_live"
local n=0 for _=1,30 do n+=1/task.wait() end local fps=n/30
local box=Instance.new("Folder") box.Name="TESTING_InkPreview"
for _,k in {"InkFX","InkView","InkGround","InkFire","InkWater","InkLightning","InkWind","InkRock","InkFlame","InkThorns"} do if K:FindFirstChild(k) then local m=Instance.new("ModuleScript") m.Name=k m.Source=patch(K[k].Source) m.Parent=box end end
K.InkParts:Clone().Parent=box box.Parent=workspace P.V=require(box.InkView)
workspace.KuraiInkFX.DescendantAdded:Connect(function(d)
	if d:IsA("ParticleEmitter") then d.TimeScale=1/P.slow
		task.defer(function() if d.FlipbookMode==Enum.ParticleFlipbookMode.OneShot and d.Lifetime.Max>0.2 then local rate=16/d.Lifetime.Max d.FlipbookMode=Enum.ParticleFlipbookMode.Loop d.FlipbookFramerate=NumberRange.new(math.min(30,rate/math.clamp(fps*0.078,0.3,1))) end end)
	elseif d:IsA("Trail") then d.Lifetime*=P.slow end
end)
P.V.FX.load()
return string.format("fps %.1f",fps)
