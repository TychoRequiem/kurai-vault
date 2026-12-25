"""reads the mock-up HTML back into Roblox terms -> ui-gritty/layout.json and work/elements.md"""
import json,re,os
from html.parser import HTMLParser
from more import P
W=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(W)
ATLAS={'signs_ink':(3,2,256),'marks_cut':(2,1,128)}
def sty(s):
    d={}
    for q in re.split(r';(?![^(]*\))',s or ''):
        if ':' in q:k,v=q.split(':',1);d[k.strip()]=v.strip()
    return d
px=lambda v:float(re.match(r'-?[\d.]+',v).group()) if v and re.match(r'-?[\d.]+',v) else 0.
class R(HTMLParser):
    def __init__(s):super().__init__();s.st=[];s.out=[];s.cur=None
    def handle_starttag(s,t,a):
        a=dict(a);d=sty(a.get('style'));c=(a.get('class') or '').split()
        if t in('meta','link','body','!doctype'):return
        if t=='br':
            if s.cur is not None:s.cur['text']+='\n'
            return
        if t=='img':s.out.append(dict(kind='Backdrop',r=[0,0,1920,1080],img=os.path.basename(a['src'])[:-4]));return
        par=s.st[-1] if s.st else dict(x=0,y=0,k=1,cl=[],e=None);k=par['k'];e=None
        if t in('s','span'):s.st.append(dict(par,e=None,inline=1));return
        if t=='i':
            e0=par['e'];e0.update(kind='Bar',img='bar_fill',tint=d.get('background-color'),full=round(px(d['width'])*k,1));s.st.append(dict(par,inline=1));return
        x,y=par['x']+px(d.get('left','0'))*k,par['y']+px(d.get('top','0'))*k;w,h=px(d.get('width','0'))*k,px(d.get('height','0'))*k;nk=k;tr=d.get('transform','')
        m=re.search(r'scale\(([\d.]+)\)',tr)
        if m:nk=k*float(m.group(1))
        if 'inset' in d:x,y,w,h=0,0,1920,1080
        e=dict(kind='Frame',r=[round(q,1) for q in(x,y,w,h)])
        m=re.search(r'rotate\((-?[\d.]+)deg',tr)
        if m:e['rot']=float(m.group(1))
        if 'scaleX(-1)' in tr:e['flipX']=True
        bg=d.get('background-image','')+d.get('background','')+d.get('border-image','');m=re.search(r'assets/(\w+)\.png',bg)
        if m:
            e.update(kind='Image',img=m.group(1))
            if 'border-image' in d:e['kind']='Slice'
            if e['img'] in ATLAS:
                c0,r0,z=ATLAS[e['img']];q=re.search(r'\) ([\d.]+)% ([\d.]+)%',bg);e['cell']=[round(float(q.group(1))/100*(c0-1))*z,round(float(q.group(2))/100*max(r0-1,0))*z,z,z]
        elif bg:e['fill']=bg if 'gradient' in bg else bg
        if 'opacity' in d:e['alpha']=float(d['opacity'])
        if 'filter' in d:e['bright']=float(re.search(r'([\d.]+)',d['filter']).group(1))
        if 'font-size' in d:
            e.update(kind='Text',text='',font='Accanthis' if 'serif' in c else 'SourceSans' if d.get('font-weight')=='400' else 'SourceSans SemiBold',size=round(px(d['font-size'])*k,1),color=d.get('color') or ('#1d1612' if 'ink' in c else '#ece6d8' if 'num' in c else '#cfc9bd'),align=d.get('text-align','left'));e['r'][3]=round(px(d['font-size'])*k*1.15,1);s.cur=e
        keep=e['kind']!='Frame' or 'fill' in e or 'box-shadow' in d or 'fill' in c
        if keep:s.out.append(e)
        s.st.append(dict(x=x,y=y,k=nk,cl=c,e=e))
    def handle_endtag(s,t):
        if t in('div','i','s','span') and s.st:s.st.pop()
        if t=='div':s.cur=None
    def handle_data(s,t):
        if s.cur is not None:s.cur['text']+=t
S={}
for n in P:
    p=R();p.feed(P[n]());S[n]=p.out
json.dump(dict(size=[1920,1080],note='painter order = ZIndex. rects are x,y,w,h at 1080p. cell = ImageRectOffset + ImageRectSize. fill = plain Frame colour or UIGradient. bright = ImageColor3 grey level',screens=S),open(O+'/layout.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
def line(e):
    r=' '.join(str(int(q)) if q==int(q) else str(q) for q in e['r']);x=[]
    if e['kind']=='Text':x.append(f"\"{e['text'].strip()}\" {e['font']} {e['size']} {e['color'].split(';')[0]} {e['align'][0]}".replace('\n',' / '))
    elif 'img' in e:x.append(e['img'])
    if e['kind']=='Bar':x.append(f"tint {e['tint']}, full width {e['full']}")
    if 'fill' in e:x.append(re.sub(r'\s+',' ',e['fill'])[:190])
    for k in('cell','rot','flipX','alpha','bright'):
        if k in e:x.append(f'{k} {e[k]}')
    return f"- {e['kind']} `{r}` "+', '.join(x)
o=[]
for n,v in S.items():o.append(f'\n### {n}\n'+'\n'.join(line(e) for e in v if e['kind']!='Backdrop'))
open(W+'/elements.md','w',encoding='utf-8').write('\n'.join(o));print({n:len(v) for n,v in S.items()},len('\n'.join(o).split('\n')))
