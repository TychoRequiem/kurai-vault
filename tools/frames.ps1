# frame sheet of a Studio recording: keeps only frames that differ, from <start> on
param([string]$Video,[string]$Out,[double]$Start=0,[int]$Fps=15,[string]$Tile='4x5')
ffmpeg -hide_banner -loglevel error -y -ss $Start -i $Video -vf "mpdecimate=hi=400:lo=200:frac=0.05,setpts=N/FRAME_RATE/TB,scale=900:-1,crop=640:400:130:10,tile=$Tile" -frames:v 1 $Out