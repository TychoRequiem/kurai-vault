-- KuraiGrowth 2026-12-26: what fighting does for a character. CombatCore calls the hooks below for every hit.
-- 1. Strength and Dexterity count in ordinary melee (class moves already did that themselves).
-- 2. Stats grow by use, only against somebody who fights back.
-- 3. Whoever knocks somebody out gets XP, also when the other one leaves the game in the middle of the fight.
-- No loops: everything happens on a hit, on a knock-out or when somebody leaves.
local Players = game:GetService("Players")
local ServerScriptService = game:GetService("ServerScriptService")

local Kurai = ServerScriptService:WaitForChild("Kurai")
local StatsService = require(Kurai:WaitForChild("StatsService"))
local Progression = require(Kurai:WaitForChild("ProgressionService"))
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local M = {}

-- points per hit, before the curve in StatsService.train (the higher the stat, the slower)
M.Gain = { Melee = 0.05, Jutsu = 0.08, Hurt = 0.06, ChakraSpent = 1 / 600, Sign = 0.02, SignPractice = 0.04 }
M.Real = 30 -- seconds: somebody who hit you this recently is really fighting you
M.Quit = 15 -- seconds: leaving this soon after a hit is losing
M.Again = 20 * 60 -- the same opponent is worth XP again after this many seconds
M.KnockXP = 60 -- against somebody of your own level

-- which stat a weapon or a fighting style leans on; everything sharp that is not here is Dexterity, everything blunt Strength
local STRENGTH = { ["Executioner's Blade"] = true, Shibuki = true, Samehada = true, Cleaver = true, Ragnarok = true, ["World Blade"] = true, Yoru = true, Gunbai = true, Hiramekarei = true, Durendal = true, ["Cloud Cutter"] = true }
local DEXTERITY = { ["Gentle Fist"] = true, ["Twin Dragon Fist"] = true, ["KungFu Style"] = true, ["Water Fist Style"] = true, ["Taekwondo Style"] = true, ["Lee Style"] = true, ["Black Rod"] = true, ["Mercury Rod"] = true, Staff = true }

local hits = {} -- [who was hit][who hit] = { At, Count, Level }
local paid = setmetatable({}, { __mode = "k" }) -- [winner][name of the loser] = when
local closing = false
game:BindToClose(function()
	closing = true
	-- KuraiExecution 2026-12-26: a restart never costs anybody their character
	workspace:SetAttribute("KuraiClosing", true)
	for _, player in Players:GetPlayers() do
		local folder = StatsService.dataFolder(player)
		for _, name in { "InCombat", "Hunted" } do
			local mark = folder and folder:FindFirstChild(name)
			if mark then mark.Value = false end
		end
	end
end)

local function who(character) return Players:GetPlayerFromCharacter(character) or character end
local function isPlayer(x) return typeof(x) == "Instance" and x:IsA("Player") end
local function value(player, name)
	local folder = StatsService.dataFolder(player)
	local v = folder and folder:FindFirstChild(name)
	return v and v.Value
end

local classData
local function subScaling(player)
	classData = classData or require(ReplicatedStorage.Kurai.ClassData)
	local sub = classData.Subclasses[value(player, "Subclass") or ""]
	return sub and sub.scaling, value(player, "Class")
end

function M.Scaling(player, character, packet)
	local tool = character:FindFirstChildOfClass("Tool")
	local own, class = subScaling(player)
	if own and (class == "Taijutsu" and not tool or class == "Kenjutsu" and tool) then return own end
	local name = tool and tool.Name or value(player, "Style") or ""
	if STRENGTH[name] then return "Strength" elseif DEXTERITY[name] then return "Dexterity" end
	return (packet.typee == "Sharp" or packet.element == "Sharp") and "Dexterity" or "Strength"
end

local function melee(packet)
	if packet.combat then return packet.attackKind ~= "Class" end
	return packet.nametag == nil and packet.projectilename == nil and (packet.element == "Tai" or packet.element == "Sharp") and (packet.typee == "Blunt" or packet.typee == "Sharp")
end

---------------------------------------------------------------- remembering a fight
local function level(x) return isPlayer(x) and Progression.Level(x) or typeof(x) == "Instance" and x:GetAttribute("KuraiLevel") or 1 end

local function remember(victim, attacker)
	local mine = hits[victim]
	if not mine then
		mine = {}
		hits[victim] = mine
		if not isPlayer(victim) then victim.Destroying:Once(function() hits[victim] = nil end) end
	end
	local entry = mine[attacker]
	if not entry or os.clock() - entry.At > 60 then
		entry = { Count = 0 }
		mine[attacker] = entry
	end
	entry.At, entry.Count, entry.Level = os.clock(), entry.Count + 1, level(attacker)
end

local function fightsBack(me, other)
	local entry = hits[me] and hits[me][other]
	return entry ~= nil and os.clock() - entry.At < M.Real
end

---------------------------------------------------------------- winning
-- Returns the XP given.
function M.Won(winner, loser, loserName, loserLevel)
	if not isPlayer(winner) or winner == loser or not StatsService.enabled() then return 0 end
	local mine = paid[winner] or {}
	paid[winner] = mine
	if mine[loserName] and os.clock() - mine[loserName] < M.Again then return 0 end
	mine[loserName] = os.clock()
	local worth = math.clamp(loserLevel / Progression.Level(winner), 0.25, 2)
	local xp = math.floor(M.KnockXP * worth + 0.5)
	Progression.AddXP(winner, xp)
	return xp
end

-- whoever hit this one most in the last minute; squad mates never count
local function best(loser, within)
	local CombatCore = require(ServerScriptService.Services.CombatCore)
	local found, most
	for attacker, entry in hits[loser] or {} do
		if isPlayer(attacker) and attacker.Parent == Players and os.clock() - entry.At <= within and (not most or entry.Count > most) then
			local a, b = attacker.Character, isPlayer(loser) and loser.Character or loser
			if not (a and typeof(b) == "Instance" and CombatCore.areSquadmates(a, b)) then found, most = attacker, entry.Count end
		end
	end
	return found
end

-- somebody went down (players by themselves; opponents made by the game call this)
function M.Down(loser)
	local winner = best(loser, 60)
	local name, lvl = loser.Name, level(loser)
	hits[loser] = nil
	if winner then
		M.LastWinner = winner
		return winner, M.Won(winner, loser, name, lvl)
	end
	return nil, 0
end

local function watch(player)
	local function body(character)
		local effects = character:WaitForChild("Effects", 30)
		if not effects then return end
		effects.ChildAdded:Connect(function(child)
			if child.Name == "Executable" and player.Character == character then M.Down(player) end
		end)
	end
	player.CharacterAdded:Connect(body)
	if player.Character then task.spawn(body, player.Character) end
end
Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do watch(player) end

-- leaving in the middle of a fight: the other one gets what a knock-out would have given (owner, 2026-12-26).
-- A trip to another village and a server that stops are not leaving.
Players.PlayerRemoving:Connect(function(player)
	if not closing and not player:GetAttribute("KuraiTravelling") then
		local winner = best(player, M.Quit)
		if winner then
			local entry = hits[winner] and hits[winner][player]
			M.Won(winner, player, player.Name, entry and entry.Level or level(player))
		end
	end
	hits[player], paid[player] = nil, nil
	for _, list in hits do list[player] = nil end
end)

---------------------------------------------------------------- casting (Kurai.CastingService calls these)
function M.Cast(player, cost, signs, practising)
	if not StatsService.enabled() then return end
	if signs > 0 then
		StatsService.train(player, "HandsignSpeed", math.min(8, signs) * (practising and M.Gain.SignPractice or M.Gain.Sign), "use")
	end
	-- trying out a new jutsu is how Ninjutsu is learned
	if practising then StatsService.train(player, "Ninjutsu", 0.25, "train") end
	-- chakra grows when it is spent on somebody who fights back
	for other in hits[player] or {} do
		if fightsBack(player, other) then
			StatsService.train(player, "Chakra", cost * M.Gain.ChakraSpent, "use")
			break
		end
	end
end

---------------------------------------------------------------- hooks (CombatCore.kuraiHook; numbers multiply)
M.hooks = {}

function M.hooks.damageMult(attacker, victim, packet)
	local a, v = who(attacker), who(victim)
	local player = isPlayer(a)
	if not player and not isPlayer(v) then return nil end
	local CombatCore = require(ServerScriptService.Services.CombatCore)
	local plain = melee(packet)
	-- fists and steel grow the body, everything with an element grows Ninjutsu
	local body = plain or packet.combat and (packet.element == nil or packet.element == "Tai" or packet.element == "Sharp")
	local stat = player and body and M.Scaling(a, attacker, packet) or nil
	if a ~= v and not CombatCore.areSquadmates(attacker, victim) then
		remember(v, a)
		if player and fightsBack(a, v) then
			StatsService.train(a, stat or "Ninjutsu", stat and M.Gain.Melee or M.Gain.Jutsu, "use")
		end
		if isPlayer(v) and fightsBack(a, v) then StatsService.train(v, "Health", M.Gain.Hurt, "use") end
	end
	return plain and stat and StatsService.meleeMult(a, stat) or nil
end

function M.hooks.postureMult(attacker, _, packet)
	local a = who(attacker)
	if not isPlayer(a) or not melee(packet) then return nil end
	return StatsService.postureDamageMult(a)
end

M._hits, M._paid = hits, paid
return M
