param($tag,$mom="4hit",$w=960,$s=8,$cols=1,$cw=960)
$d=$PSScriptRoot; $f="look_$($tag.ToLower()).py"
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python "$d\$f" -- $mom $w $s 2>&1 | Select-String -Pattern "Error|TRI|line \d+|Warning: .*node" | ForEach-Object { $_.Line }
if($mom -eq "all"){ python "$d\post.py" $tag $cols $cw } else { python "$d\post.py" $tag $cols $cw $mom }
