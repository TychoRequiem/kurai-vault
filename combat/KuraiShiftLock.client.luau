-- KuraiShiftLock 2026-12-24 (owner: shift lock should always be directional lock).
-- While the camera steers the facing (shift lock, or the lock during a fight), the character looks where the camera looks.
-- On the ground Roblox does that itself. In the air its humanoid still turns towards the walking direction during physics;
-- this puts the facing back after every physics step. Off while the player has no control of the body.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local settings = UserSettings():GetService("UserGameSettings")
local CAMERA = Enum.RotationType.CameraRelative
local FLAT = Vector3.new(1, 0, 1)
local STATES = {
	[Enum.HumanoidStateType.Running] = true,
	[Enum.HumanoidStateType.RunningNoPhysics] = true,
	[Enum.HumanoidStateType.Jumping] = true,
	[Enum.HumanoidStateType.Freefall] = true,
	[Enum.HumanoidStateType.Landed] = true,
}
local HELD = { "Stunned", "Ragdolled", "CameraLook" }

RunService.PostSimulation:Connect(function()
	if settings.RotationType ~= CAMERA or _G.WallWalking then return end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or humanoid.Health <= 0 or root.Anchored then return end
	if not humanoid.AutoRotate or not STATES[humanoid:GetState()] then return end

	local want = workspace.CurrentCamera.CFrame.LookVector * FLAT
	local now = root.CFrame.LookVector * FLAT
	if want.Magnitude < 0.05 or now.Magnitude < 0.05 then return end
	if want.Unit:Dot(now.Unit) > 0.9999 then return end

	local effects = character:FindFirstChild("Effects")
	if effects then
		for _, name in HELD do
			if effects:FindFirstChild(name) then return end
		end
	end
	if root:FindFirstChildOfClass("BodyGyro") or root:FindFirstChildOfClass("AlignOrientation") then return end

	root.CFrame = CFrame.lookAlong(root.Position, want.Unit)
	local spin = root.AssemblyAngularVelocity
	root.AssemblyAngularVelocity = Vector3.new(spin.X, 0, spin.Z)
end)
