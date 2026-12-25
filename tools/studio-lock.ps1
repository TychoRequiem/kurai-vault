# One lock for the camera and clock of main's Studio, for all helpers.
#   studio-lock.ps1 take <name> [-Wait 150]   prints MINE or LOCKED: <holder>
#   studio-lock.ps1 free <name>               removes the lock only if it is yours
#   studio-lock.ps1 who                       shows the holder
# RULE: run "take" ALONE in its message. Start a test or picture only in the NEXT message, after you have read MINE.
# Never send take, the test and free together: they do not wait for each other's answer.
param([Parameter(Mandatory)][ValidateSet('take','free','who')][string]$Do,[string]$Name="",[int]$Wait=150)
$l = Join-Path $PSScriptRoot 'studio-main.lock'
function Get-Holder { try { ([IO.File]::ReadAllText($l)).Trim() } catch { "" } }
if ($Do -eq 'who') { $h = Get-Holder; if ($h) { $h } else { 'free' }; exit 0 }
if (-not $Name) { 'give your name'; exit 1 }
if ($Do -eq 'free') {
	$h = Get-Holder
	if (-not $h) { 'already free'; exit 0 }
	if ($h.Split('|')[0].Trim() -ne $Name) { "NOT YOURS: $h"; exit 1 }
	[IO.File]::Delete($l); 'FREED'; exit 0
}
$end = (Get-Date).AddSeconds($Wait)
do {
	try {
		$f = [IO.File]::Open($l, 'CreateNew')
		$b = [Text.Encoding]::UTF8.GetBytes("$Name | $(Get-Date -f HH:mm:ss)")
		$f.Write($b, 0, $b.Length); $f.Close(); 'MINE'; exit 0
	} catch { Start-Sleep 4 }
} while ((Get-Date) -lt $end)
"LOCKED: $(Get-Holder)"; exit 1
