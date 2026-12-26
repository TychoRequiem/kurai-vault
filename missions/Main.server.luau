-- KuraiMissions 2026-12-26: starts the missions of the village this place is, once its people are there.
-- No file with the name of the village in this folder = no missions here.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local role = ReplicatedStorage:WaitForChild("KuraiFlags"):WaitForChild("PlaceRole")
local village = script.Parent:FindFirstChild(role.Value)
if not village then return end
ReplicatedStorage:WaitForChild("KuraiNPC"):WaitForChild("Live", 600)

local people = require(ServerScriptService:WaitForChild("KuraiNPC"):WaitForChild("Service"))
local service = require(script.Parent:WaitForChild("Service"))
village = require(village)
for _, problem in service.Check(village, people) do warn("KuraiMissions: " .. problem) end
service.Start(village, people)

-- KuraiSchool 2026-12-26: the academy, only where the village file has a School
local lessons = village.School and script.Parent:FindFirstChild("School")
if lessons then
	lessons = require(lessons)
	for _, problem in lessons.Check() do warn("KuraiSchool: " .. problem) end
	lessons.Start(village.School)
end
