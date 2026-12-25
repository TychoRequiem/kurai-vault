# Who works where. One small file per agent in working/, shared through GitHub.
#   working.ps1 list                                          who works where now, on every PC
#   working.ps1 take <name> -Person <who> -Where "<files, folders, Studio paths>" -Doing "<job>"
#   working.ps1 touch <name>                                  still busy (at least every hour)
#   working.ps1 free <name>                                   done: takes your own sign away
# It does not judge overlap: read the list yourself. The rule is in AGENTS.md, "Say where you work".
param([Parameter(Mandatory)][ValidateSet('list','take','touch','free')][string]$Do,[string]$Name="",[string]$Person="",[string]$Where="",[string]$Doing="")
$root = Split-Path $PSScriptRoot -Parent
$dir = Join-Path $root 'working'
$utf = New-Object Text.UTF8Encoding($false)
New-Item -ItemType Directory -Force $dir | Out-Null

# One at a time on this PC: several helpers using git together leave half finished commits behind.
$one = New-Object Threading.Mutex($false, 'KuraiVaultGit')
try { [void]$one.WaitOne([TimeSpan]::FromMinutes(3)) } catch [Threading.AbandonedMutexException] { }
try {

# Fetch only looks. Merging stops by itself when it would touch a file somebody is still editing here.
function Sync-Vault {
	git -C $root fetch -q origin 2>$null
	if ($LASTEXITCODE -ne 0) { 'OFFLINE: signs from other PCs may be missing'; return }
	git -C $root add -A -- working 2>$null
	if (git -C $root diff --cached --name-only -- working) { git -C $root commit -q -m 'working: signs' -- working 2>$null | Out-Null }
	if ([int](git -C $root rev-list --count HEAD..origin/main) -gt 0) {
		git -C $root merge -q --no-edit origin/main 2>$null | Out-Null
		if ($LASTEXITCODE -ne 0) { git -C $root merge --abort 2>$null; 'NOT MERGED: newer notes are on GitHub, but they clash with files here. Signs below are still up to date.' }
	}
}
function Show-Signs {
	$all = @{}
	foreach ($f in @(git -C $root ls-tree --name-only origin/main working/ 2>$null)) {
		if ($f -like '*.md' -and $f -ne 'working/working.md') { $all[(Split-Path $f -Leaf)] = (git -C $root show "origin/main:$f") -join "`n" }
	}
	foreach ($f in Get-ChildItem $dir -Filter *.md) { if ($f.Name -ne 'working.md') { $all[$f.Name] = [IO.File]::ReadAllText($f.FullName) } }
	if ($all.Count -eq 0) { 'Nobody has a sign up.'; return }
	foreach ($k in $all.Keys | Sort-Object) {
		$old = ''
		if ($all[$k] -match 'last sign of life: (\d{4}-\d\d-\d\d \d\d:\d\d) UTC') {
			$h = ([DateTime]::UtcNow - [DateTime]::ParseExact($Matches[1], 'yyyy-MM-dd HH:mm', $null)).TotalHours
			if ($h -gt 2) { $old = "  (silent for {0:N0} hours: ask before you go on)" -f $h }
		}
		"=== $([IO.Path]::GetFileNameWithoutExtension($k))$old"; $all[$k].Trim()
	}
}
function Send-Sign([string]$text) {
	git -C $root add -A -- "working/$Name.md" 2>$null
	git -C $root commit -q -m $text -- "working/$Name.md" 2>$null | Out-Null
	git -C $root push -q origin HEAD:main 2>$null
	if ($LASTEXITCODE -ne 0) { Sync-Vault; git -C $root push -q origin HEAD:main 2>$null }
	if ($LASTEXITCODE -ne 0) { 'NOT SENT: only visible on this PC. Try again before you start.' }
}

if ($Do -eq 'list') { Sync-Vault; Show-Signs; exit 0 }
if ($Name -notmatch '^[a-z0-9][a-z0-9-]{1,40}$' -or $Name -eq 'working') { 'give a short name: small letters, digits and dashes'; exit 1 }
$file = Join-Path $dir "$Name.md"
$now = [DateTime]::UtcNow.ToString('yyyy-MM-dd HH:mm') + ' UTC'

if ($Do -eq 'take') {
	if (-not ($Person -and $Where -and $Doing)) { 'also give -Person, -Where and -Doing'; exit 1 }
	Sync-Vault
	git -C $root cat-file -e "origin/main:working/$Name.md" 2>$null
	if ((Test-Path $file) -or $LASTEXITCODE -eq 0) { "NAME IN USE: $Name. Choose another name."; Show-Signs; exit 1 }
	[IO.File]::WriteAllText($file, "- works for: $Person, on PC $env:COMPUTERNAME`n- where: $Where`n- doing: $Doing`n- started: $now`n- last sign of life: $now`n", $utf)
	Send-Sign "working: $Name starts"
	Sync-Vault
	"SIGN UP: $Name. Everyone at work now:"
	Show-Signs
	'Overlap with somebody else? Do not start: free your sign and settle it first.'
	exit 0
}
if (-not (Test-Path $file)) { "no sign with the name $Name on this PC"; exit 1 }
if ($Do -eq 'touch') {
	[IO.File]::WriteAllText($file, ([IO.File]::ReadAllText($file) -replace 'last sign of life: .*', "last sign of life: $now"), $utf)
	Send-Sign "working: $Name still busy"; 'OK'; exit 0
}
[IO.File]::Delete($file)
Send-Sign "working: $Name done"
"SIGN DOWN: $Name"
} finally { try { $one.ReleaseMutex() } catch { } }
