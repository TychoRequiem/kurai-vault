# Records a Studio window without bringing it forward: jpg frames + times.txt (ms).   rec.ps1 -Title "Kurai" -Sec 20 -Out <folder>
param([string]$Title, [double]$Sec, [string]$Out, [int]$Skip = 0, [string]$Crop = "")
Add-Type -ReferencedAssemblies System.Drawing @"
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices; using System.IO; using System.Diagnostics; using System.Collections.Generic; using System.Threading;
public class Rec { [StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; }
[DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out R r); [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f); [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
public static string Go(IntPtr h, double sec, string dir, int cx, int cy, int cw, int ch) { SetProcessDPIAware(); R r; GetWindowRect(h, out r); int w=r.r-r.l, g=r.b-r.t; if (cw==0) { cw=w; ch=g; }
 var enc=Array.Find(ImageCodecInfo.GetImageEncoders(), e=>e.MimeType=="image/jpeg"); var times=new List<string>(); var sw=Stopwatch.StartNew(); int n=0; var q=new Queue<KeyValuePair<int,Bitmap>>(); bool done=false; var ths=new List<Thread>();
 for (int k=0;k<4;k++) { var t=new Thread(()=>{ var ep=new EncoderParameters(1); ep.Param[0]=new EncoderParameter(Encoder.Quality, 90L); while(true) { KeyValuePair<int,Bitmap> it; lock(q) { while(q.Count==0) { if(done) return; Monitor.Wait(q, 50); } it=q.Dequeue(); } using(it.Value) it.Value.Save(Path.Combine(dir, it.Key.ToString("0000")+".jpg"), enc, ep); } }); t.Start(); ths.Add(t); }
 using (var full=new Bitmap(w,g,PixelFormat.Format32bppRgb)) while(sw.Elapsed.TotalSeconds<sec) { long t=sw.ElapsedMilliseconds; using(var gr=Graphics.FromImage(full)) { var dc=gr.GetHdc(); PrintWindow(h,dc,2); gr.ReleaseHdc(dc); }
  var b=new Bitmap(cw,ch,PixelFormat.Format24bppRgb); using(var gr=Graphics.FromImage(b)) gr.DrawImage(full,new Rectangle(0,0,cw,ch),new Rectangle(cx,cy,cw,ch),GraphicsUnit.Pixel);
  while(true) { lock(q) if(q.Count<12) break; Thread.Sleep(2); } lock(q) { q.Enqueue(new KeyValuePair<int,Bitmap>(n,b)); Monitor.Pulse(q); } times.Add(t.ToString()); n++; }
 done=true; foreach(var t in ths) t.Join(); File.WriteAllLines(Path.Combine(dir,"times.txt"), times.ToArray()); return n+" frames, "+(n/sec).ToString("0.0")+" fps, window "+w+"x"+g; } }
"@
$p = Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "$Title*" } | Select-Object -First 1
if (-not $p) { "no window"; exit 1 }
Remove-Item -Recurse -Force $Out -ErrorAction SilentlyContinue; New-Item -ItemType Directory -Force $Out | Out-Null
$c = @(0,0,0,0); if ($Crop) { $c = $Crop.Split(',') | ForEach-Object { [int]$_ } }
"start $([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds())"; [Rec]::Go($p.MainWindowHandle, $Sec, $Out, $c[0], $c[1], $c[2], $c[3])
