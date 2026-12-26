-- Puts the saved character "Isamu" (Senju, Leaf, Chunin) of UserId 2020370512 back. Written 2026-12-26, NOT run.
-- Cause: a WIPE in the live Leaf server at 18:39:20 UTC on 26 December. The whole character is one record,
-- store "KuraiPlayerData", key "User_2020370512". Roblox deletes old versions after 30 days: run before 2027-01-25.
--
-- Steps:
--  1. The owner says yes, and is offline everywhere (Roblox closed; no Studio test with SaveInStudio true).
--     Wait 2 minutes, so that the last save is over and the lock is off the record.
--  2. Run in Studio, Edit (Leaf or main), with MODE = "check". It only reads. Every line must say ok.
--  3. Set MODE = "run" and run once. It first writes the present record to "KuraiRestoreBackup" and reads that back.
--  4. Run "check" again: it must say "already restored". Then the owner joins: Isamu, Chunin, 9,496 ryo, Taijutsu.
--  Undo: the present record stays in "KuraiRestoreBackup" (key printed), and as version NEW below.

local MODE = "check" -- "check" only reads, "run" writes

local USER = 2020370512
local KEY = "User_" .. USER
local GOOD = "08DF5DEE75BFF404.0000000214.08DF6341CF76F9D1.01" -- 26 December, 11:17:21 UTC
local NEW = "08DF5DEE75BFF404.000000021C.08DF6380D8281477.01" -- 26 December, 18:48:34 UTC, the wiped record
local GOOD_MADE, NEW_MADE = 1798040503, 1798310360 -- MadeAt, whole seconds
local QUIET = 120 -- seconds since the last save

local Http = game:GetService("HttpService")
local Run = game:GetService("RunService")
assert(game.GameId == 6275285043, "wrong game")
assert(Run:IsStudio() and not Run:IsRunning(), "only in Studio, Edit")
assert(MODE == "check" or MODE == "run", "MODE")

local DSS = game:GetService("DataStoreService")
local store = DSS:GetDataStore("KuraiPlayerData")
local out = { "mode " .. MODE }
local function say(text) table.insert(out, text) end
local function made(record) return math.floor(tonumber(record.Data.MadeAt2) or 0) end
local function show(label, record)
	local d = record.Data
	local ok, parts = pcall(Http.JSONDecode, Http, d.KC_OwnedParts) -- the list is stored as JSON text
	say(string.format("%s: %s, %s, %s, %s, %s ryo, class %s, level %s, %d jutsu parts", label, tostring(d.Name2),
		tostring(d.Title4), tostring(d.Village3), tostring(d.Clan2), tostring(d.Currency2), tostring(d.KC_Class),
		tostring(d.KC_Level), ok and type(parts) == "table" and #parts or -1))
end

-- nil when the record may be replaced, else the reason why not
local function refuse(record)
	if type(record) ~= "table" or type(record.Data) ~= "table" or type(record.Meta) ~= "table" then return "no readable record" end
	if record.Meta.Lock then return "a server still holds this record: the owner is not offline yet" end
	if made(record) == GOOD_MADE then return "already restored" end
	if made(record) ~= NEW_MADE or record.Data.Name2 ~= "Not Chosen" then
		return "this is another or a newer character: ask the owner before replacing it"
	end
	if os.time() - (record.Meta.LastSave or 0) < QUIET then return "saved less than 2 minutes ago: wait" end
	return nil
end

local good = store:GetVersionAsync(KEY, GOOD)
assert(good and good.Data, "the old version is gone")
assert(made(good) == GOOD_MADE and good.Data.Name2 == "Isamu" and good.Data.Currency2 == 9496, "the old version is not Isamu")
show("old version ok", good)

local options = Instance.new("DataStoreGetOptions")
options.UseCache = false
local now = store:GetAsync(KEY, options)
if type(now) == "table" and type(now.Data) == "table" then show("present record", now) end
local reason = refuse(now)
if reason then
	say("STOP: " .. reason)
	return table.concat(out, "\n")
end
say("ok: nobody holds the record and it is the wiped one")
if MODE == "check" then
	say("check done, nothing written")
	return table.concat(out, "\n")
end

local backups = DSS:GetDataStore("KuraiRestoreBackup")
local backupKey = KEY .. "_" .. os.time()
backups:SetAsync(backupKey, now, { USER })
local copy = backups:GetAsync(backupKey, options)
assert(copy and made(copy) == NEW_MADE and Http:JSONEncode(copy.Data):len() == Http:JSONEncode(now.Data):len(), "backup not readable, nothing replaced")
say("backup: KuraiRestoreBackup / " .. backupKey)

local stopped
store:UpdateAsync(KEY, function(old, info)
	stopped = refuse(old) -- looked at again at the moment of writing
	if stopped then return nil end
	old.Data = good.Data
	old.Meta.SaveCount = (old.Meta.SaveCount or 0) + 1
	old.Meta.LastSave = os.time()
	old.Meta.Lock = nil
	return old, { USER }, info and info:GetMetadata() or nil
end)
if stopped then
	say("STOP, nothing replaced: " .. stopped)
	return table.concat(out, "\n")
end

local after = store:GetAsync(KEY, options)
show("record after", after)
local wrong = {}
for key, value in good.Data do
	local other = after.Data[key]
	local same = if type(value) == "table" then type(other) == "table" and #Http:JSONEncode(value) == #Http:JSONEncode(other) else value == other
	if not same then table.insert(wrong, key) end
end
say(#wrong == 0 and made(after) == GOOD_MADE and "DONE: every field equals the old version" or "CHECK THIS, fields differ: " .. table.concat(wrong, ", "))
return table.concat(out, "\n")
