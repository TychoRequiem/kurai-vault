"""python screens.py [names] -> ui-gritty/screens, shot with headless Edge"""
import sys,os,subprocess
from more import P
W=os.path.dirname(os.path.abspath(__file__))
E=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
OUT=os.path.join(os.path.dirname(W),'screens')
if __name__=='__main__':
    for n in sys.argv[1:] or P:
        p=f'{W}/{n}.html';open(p,'w',encoding='utf-8').write(P[n]());out=os.path.join(OUT,n+'.png')
        subprocess.run([E,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--force-device-scale-factor=1','--window-size=1920,1080','--virtual-time-budget=4000','--user-data-dir='+os.path.join(os.environ['TEMP'],'edge-ui-gritty'),'--screenshot='+out,'file:///'+p.replace('\\','/').replace(' ','%20')],capture_output=True);print(n,os.path.exists(out))


