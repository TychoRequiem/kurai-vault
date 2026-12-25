-- KuraiRVfx 2026-12-23: writes the module, the log and the hooks in main (edit mode only). Returns a log. Re-running is safe.
assert(game.PlaceId == 18519811112, "wrong place")
local Http, SES, AS = game:GetService("HttpService"), game:GetService("ScriptEditorService"), game:GetService("AssetService")
local RS, SS = game.ReplicatedStorage, game.ServerStorage
local BASE = "http://127.0.0.1:8977/"
local TAG = "KuraiRVfx 2026-12-23"
local out = {}
local function say(...) out[#out + 1] = table.concat({ ... }, " ") end
local function backup(s, name)
	local n = name .. "_rvfx_2026-12-23"
	if SS.KuraiCombatOld:FindFirstChild(n) then return end
	local c = s:Clone()
	c.Name = n
	if c:IsA("BaseScript") then c.Disabled = true end
	c.Parent = SS.KuraiCombatOld
	say("backup", n)
end
local function write(s, src)
	local ok, err = loadstring(src)
	assert(ok, s:GetFullName() .. " does not compile: " .. tostring(err))
	SES:UpdateSourceAsync(s, function() return src end)
	assert(s.Source == src, "not written: " .. s:GetFullName())
	say("written", s:GetFullName(), tostring(#src))
end
local function swap(s, name, pairsList)
	local src = s.Source
	if src:find(TAG, 1, true) then say("already done", s:GetFullName()) return end
	for i, p in pairsList do
		local a, b = src:find(p[1], 1, true)
		assert(a, name .. " anchor " .. i .. " missing")
		assert(not src:find(p[1], b + 1, true), name .. " anchor " .. i .. " not unique")
		src = src:sub(1, a - 1) .. p[2] .. src:sub(b + 1)
	end
	backup(s, name)
	write(s, src)
end

---------------------------------------------------------------- module + log
local FX = RS.KuraiCombatFX
local m = FX:FindFirstChild("KuraiRVfx")
if not m then
	m = Instance.new("ModuleScript")
	m.Name = "KuraiRVfx"
	m.Parent = FX
end
write(m, Http:GetAsync(BASE .. "src/KuraiRVfx.luau", true))
if not m:FindFirstChild("SubLog") then
	local model = AS:LoadAssetAsync(110087343809177)
	local mesh = model:FindFirstChildWhichIsA("MeshPart", true)
	local log = AS:CreateMeshPartAsync(Content.fromUri(mesh.MeshId), { CollisionFidelity = Enum.CollisionFidelity.Box, RenderFidelity = Enum.RenderFidelity.Precise })
	log.Name = "SubLog"
	log.Size = Vector3.new(2.122, 4.598, 1.772)
	log.Anchored, log.CanCollide, log.CanQuery, log.CanTouch = true, false, false, false
	log.Material = Enum.Material.Wood
	log.TextureID = ""
	local sa = Instance.new("SurfaceAppearance")
	sa.AlphaMode = Enum.AlphaMode.Overlay
	sa.ColorMap, sa.NormalMap = "rbxassetid://75515763871943", "rbxassetid://96405016402881"
	sa.Parent = log
	log.Parent = m
	say("log mesh", mesh.MeshId, "own size", tostring(mesh.Size))
	model:Destroy()
end

if ONLY_MODULE then return table.concat(out, "\n") end
---------------------------------------------------------------- client hooks
swap(game.StarterPlayer.StarterPlayerScripts.KuraiClient.KuraiCombatFXClient, "KuraiCombatFXClient", { {
	[[Event.OnClientEvent:Connect(function(name, a, b)
	if name == "Parry" then
		parry(a, b)
	end
end)]],
	[[local RVfx = require(FX:WaitForChild("KuraiRVfx")) -- KuraiRVfx 2026-12-23: chakra dash and substitution
task.spawn(RVfx.preload)

Event.OnClientEvent:Connect(function(name, a, b, c, d, e)
	if name == "Parry" then
		parry(a, b)
	elseif name == "ChakraDash" then
		RVfx.dash(a, b)
	elseif name == "Sub" then
		RVfx.sub(a, b, c, d, e)
	end
end)]],
} })

swap(game.StarterPlayer.StarterCharacterScripts.Input, "Input", { {
	[[		if effects:FindFirstChild("Sub") then
			chakra = true
		end]],
	[[		if effects:FindFirstChild("Sub") then
			chakra = true
			local rvfx = game.ReplicatedStorage.KuraiCombatFX:FindFirstChild("KuraiRVfx") -- KuraiRVfx 2026-12-23: shown at the key press, not after the trip to the server
			if rvfx and effects.Chakra.Value > 8 then task.spawn(require(rvfx).dash, character, Root.Position, true) end
		end]],
} })

swap(game.StarterPack["Combat V2"], "CombatV2", { {
	[[		player.PlayerGui.Sub.Sound:Play()
		player.PlayerGui.Sub.Frame.BackgroundTransparency = 0.5
		local tween = TweenService:Create(player.PlayerGui.Sub.Frame,tweenInfo,{BackgroundTransparency = 1})
		tween:Play()
]],
	[[		local rvfx = game.ReplicatedStorage.KuraiCombatFX:FindFirstChild("KuraiRVfx") -- KuraiRVfx 2026-12-23: cue round the body instead of the full-screen flash
		if rvfx then task.spawn(require(rvfx).press, player.Character) end
]],
} })

---------------------------------------------------------------- server hooks
local D = game.StarterPlayer.StarterCharacterScripts.Input.Dash.Script
swap(D, "DashScript", { {
	[[		local s = script.Chakra:Clone()
		s.Parent = char.Torso
		s.Playing = true
		game.Debris:AddItem(s, 2)
		boost = true
		for i,v in pairs(char:GetChildren()) do
			if v:IsA("BasePart") and string.match(v.Name, "Arm") or string.match(v.Name,"Leg") or string.match(v.Name,"Head") or string.match(v.Name,"Torso") then
				local particle = script.ChakraP:Clone()
				particle.Parent = v
				spawn(function()
					wait(0.4)
					particle.Enabled = false
					game.Debris:AddItem(particle,2)
				end)
			end
		end
	end]],
	[[		boost = true
		local fx = game.ReplicatedStorage:FindFirstChild("KuraiCombatFX") -- KuraiRVfx 2026-12-23: drawn on the clients (KuraiCombatFX.KuraiRVfx)
		if fx and fx:FindFirstChild("Event") then fx.Event:FireAllClients("ChakraDash", char, char.HumanoidRootPart.Position) end
	end]],
}, {
	[[	spawn(function()
		for i,v in pairs(char:GetChildren()) do
			if v:IsA("BasePart") and (v.Name == "Left Arm" or v.Name == "Left Leg" or v.Name == "Right Arm" or v.Name == "Right Leg") then

				local trail = game.ServerStorage.Assets.TrailPart:Clone()
				trail.Parent = v

				if boost then
					if char.Effects:FindFirstChild("Sub") then
						local colorsq = ColorSequence.new(Color3.new(0, 170, 255))
						trail.Trail.Color = colorsq
						trail.Trail.Transparency = NumberSequence.new{NumberSequenceKeypoint.new(0,0),NumberSequenceKeypoint.new(1,1)}
					end
				end

]],
	[[	if not boost then spawn(function()
		for i,v in pairs(char:GetChildren()) do
			if v:IsA("BasePart") and (v.Name == "Left Arm" or v.Name == "Left Leg" or v.Name == "Right Arm" or v.Name == "Right Leg") then

				local trail = game.ServerStorage.Assets.TrailPart:Clone()
				trail.Parent = v

]],
}, {
	[[					trail:Destroy()
				end)
			end
		end
	end)
]],
	[[					trail:Destroy()
				end)
			end
		end
	end) end
]],
} })

swap(game.ServerScriptService.Services.DamageService, "DamageService", { {
	[[				local log = function()
					local log = game.ServerStorage.Assets.Log:Clone()
					log.Parent = game.Workspace.Misc
					log.CFrame = hitchar.HumanoidRootPart.CFrame * CFrame.new(0,1.5,0)
					log.Smoke:Emit(5)
					game.Debris:AddItem(log, 5)
					local s = script.Poof:Clone()
					s.Parent = hitchar.HumanoidRootPart
					s.Playing = true
					game.Debris:AddItem(s, 2)
				end]],
	[[				local log = function(to) -- KuraiRVfx 2026-12-23: smoke, log and sound are drawn on the clients (KuraiCombatFX.KuraiRVfx)
					local fx = game.ReplicatedStorage:FindFirstChild("KuraiCombatFX")
					if fx and fx:FindFirstChild("Event") then
						fx.Event:FireAllClients("Sub", hitchar, hitchar.HumanoidRootPart.CFrame, to.Position, character.HumanoidRootPart.Position, element == "Sharp" or typee == "Sharp")
					end
				end]],
}, {
	[[					log()
					hitchar.HumanoidRootPart.CFrame = character.HumanoidRootPart.CFrame * CFrame.new(0,0,3)]],
	[[					log(character.HumanoidRootPart.CFrame * CFrame.new(0,0,3))
					hitchar.HumanoidRootPart.CFrame = character.HumanoidRootPart.CFrame * CFrame.new(0,0,3)]],
}, {
	[[					log()
					local yHeight = 15]],
	[[					local yHeight = 15]],
}, {
	[[					hitchar.HumanoidRootPart.CFrame = hitchar.HumanoidRootPart.CFrame * CFrame.new(0,yHeight,0)
					return getReturnInfo()]],
	[[					log(hitchar.HumanoidRootPart.CFrame * CFrame.new(0,yHeight,0))
					hitchar.HumanoidRootPart.CFrame = hitchar.HumanoidRootPart.CFrame * CFrame.new(0,yHeight,0)
					return getReturnInfo()]],
} })
return table.concat(out, "\n")
