#!/usr/bin/env python3
"""Label kit: words and layout in code, placed on a blank pack, checked automatically. Commands: init, outline, build, check, compare, measure.
See references/making.md."""
import argparse,json,os,re,shutil,subprocess,sys,tempfile,html
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
try:
    import numpy as np
    from PIL import Image,ImageDraw,ImageFilter,ImageOps
except ImportError: sys.exit('Needs Pillow and numpy: python3 -m pip install pillow numpy')
HERE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(Path(__file__).resolve().parent))
import browser
def load(d,src=None):
    d=Path(d);root=d;d=src or d
    try: c=json.loads((d/'pack.json').read_text(encoding='utf-8'));p=json.loads((d/'products.json').read_text(encoding='utf-8'))
    except FileNotFoundError as e: sys.exit(f'{e.filename} is missing; run init first')
    except json.JSONDecodeError as e: sys.exit(f'pack.json or products.json is not valid JSON: {e}')
    ids=[x.get('id','') for x in p]
    if len(set(ids))<len(ids) or not all(re.fullmatch(r'[a-z0-9][a-z0-9-]*',i) for i in ids): sys.exit('every product needs its own id in lowercase letters, digits and hyphens')
    return root,c,p

# ---- drawn stand-in packs: (front polygon, pack box) on a 1200 x 1600 plate
def demo(kind,d):
    S=(1200,1600);b=Image.new('L',S,0);q=ImageDraw.Draw(b);cap=None
    if kind=='sachet': box=(180,130,1020,1470);q.rectangle(box,fill=255);F=[[205,215],[995,215],[995,1385],[205,1385]]
    elif kind=='pouch': box=(230,150,970,1450);q.rounded_rectangle(box,34,fill=255);F=[[260,300],[940,300],[940,1330],[260,1330]]
    elif kind=='wrap': box=(80,590,1120,1010);q.rectangle(box,fill=255);F=[[165,600],[1035,600],[1035,1000],[165,1000]]
    elif kind=='box': box=(260,150,940,1450);q.rectangle(box,fill=255);F=[[260,150],[941,150],[941,1451],[260,1451]]
    elif kind=='tube': box=(330,110,870,1490);q.polygon([(330,110),(870,110),(800,1300),(400,1300)],fill=255);cap=(415,1300,785,1490);F=[[350,175],[850,175],[794,1270],[406,1270]]
    elif kind=='jar': box=(200,430,1000,1170);q.rounded_rectangle((220,640,980,1170),60,fill=255);cap=(200,430,1000,650);F=[[240,690],[960,690],[960,1120],[240,1120]]
    else: box=(350,110,850,1490);q.rounded_rectangle((350,330,850,1490),70,fill=255);cap=(480,110,720,340);F=[[372,430],[828,430],[828,1420],[372,1420]]
    x=np.arange(S[0]);u=(x-box[0])/(box[2]-box[0]);round_=kind in('bottle','tube','jar')
    sh=np.clip(.90-(.55*np.abs(u-.5)**2.2*2 if round_ else .06*np.abs(u-.5))+(.10*np.exp(-((u-.2)/.05)**2) if round_ else 0),0,1)
    im=np.full((S[1],S[0],3),.955);m=np.asarray(b)/255.;im=im*(1-m[...,None])+(sh[None,:]*m)[...,None]
    I=Image.fromarray((im*255).astype('uint8'));q=ImageDraw.Draw(I)
    if kind=='sachet':
        for y in list(range(140,205,9))+list(range(1395,1465,9)): q.line((184,y,1016,y),fill=(196,)*3,width=3)
    if kind=='pouch':
        for y in(180,262): q.line((236,y,964,y),fill=(188,)*3,width=4)
    if kind=='wrap':
        for x in list(range(88,160,9))+list(range(1042,1114,9)): q.line((x,594,x,1006),fill=(190,)*3,width=3)
    if cap: q.rounded_rectangle(cap,18,fill=(52,52,56));q.rectangle((cap[0]+30,cap[1]+8,cap[0]+55,cap[3]-8),fill=(98,98,104))
    I.save(d/'plate.png');b.save(d/'mask.png');return {'plate':'plate.png','mask':'mask.png','front':F,'pack':list(box),'stand_in':True}
def init(a):
    d=Path(a.dir)
    if (d/'pack.json').exists(): sys.exit(f'{d}/pack.json already exists; nothing was changed')
    if a.plate and not Path(a.plate).is_file(): sys.exit(f'{a.plate} not found')
    d.mkdir(parents=True,exist_ok=True)
    if a.plate:
        Image.open(a.plate).convert('RGB').save(d/'plate.png');w,h=Image.open(d/'plate.png').size
        c={'plate':'plate.png','front':[[int(w*.3),int(h*.3)],[int(w*.7),int(h*.3)],[int(w*.7),int(h*.85)],[int(w*.3),int(h*.85)]],'pack':[int(w*.25),int(h*.05),int(w*.75),int(h*.95)]}
        print('The front and pack box are guesses. Edit pack.json, then run outline and look at outline.png.')
    else: c=demo(a.demo,d)
    (d/'pack.json').write_text(json.dumps(c,indent=1),encoding='utf-8')
    for f in('label.html','products.json'):
        if not (d/f).exists(): shutil.copy(HERE/'assets'/f,d/f)
    print('ready:',d)
def poly(c,size):
    m=Image.new('L',size,0);ImageDraw.Draw(m).polygon([tuple(p) for p in c['front']],fill=255);return m
def outline(a):
    d,c,_=load(a.dir);i=Image.open(d/c['plate']).convert('RGB');q=ImageDraw.Draw(i);w=max(3,i.width//300)
    q.line([tuple(p) for p in c['front']+c['front'][:1]],fill=(230,0,90),width=w);q.rectangle(c['pack'],outline=(0,110,230),width=w);i.save(d/'outline.png');print(d/'outline.png','pink = print area, blue = pack height and width')

REPORT='''<script>window.kitErrors=[];addEventListener('error',e=>{if(e.message)kitErrors.push(e.message+' (line '+e.lineno+')')});window.KIT={front:%s,at(y){let L=[];const f=this.front;f.forEach((p,i)=>{const q=f[(i+1)%%f.length];if((p[1]<=y)!=(q[1]<=y))L.push(p[0]+(y-p[1])*(q[0]-p[0])/(q[1]-p[1]))});return[Math.min(...L),Math.max(...L)]}};
window.fit=(e,w,max=9999)=>{e.style.fontSize='100px';e.style.whiteSpace='nowrap';const r=document.createRange();r.selectNodeContents(e);const k=100*w/r.getBoundingClientRect().width;e.style.fontSize=Math.min(k,max)+'px'};</script>'''
MEASURE='''<script>addEventListener('load',async()=>{await document.fonts.ready;await new Promise(r=>setTimeout(r,250));const x=document.createElement('canvas').getContext('2d'),o={roles:[],pics:[],broken:[],errors:window.kitErrors};
for(const i of document.images)if(!i.naturalWidth)o.broken.push(i.getAttribute('src')||'an image with no source');
for(const f of document.fonts)if(f.status=='error')o.broken.push('font '+f.family);
for(const e of document.querySelectorAll('[data-role]')){const s=getComputedStyle(e),r=document.createRange();r.selectNodeContents(e);let R=[...r.getClientRects()].filter(q=>q.width>1);if(e instanceof SVGElement||e.tagName=='IMG'||!e.textContent.trim())R=[e.getBoundingClientRect()];if(!R.length)continue;
x.font=`${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;const cap=e.textContent.trim()?x.measureText('H').actualBoundingBoxAscent:0;
const b=[Math.min(...R.map(q=>q.left)),Math.min(...R.map(q=>q.top)),Math.max(...R.map(q=>q.right)),Math.max(...R.map(q=>q.bottom))];
o.roles.push({role:e.dataset.role,text:e.textContent.trim().replace(/\\s+/g,' '),ink:e.dataset.ink||(s.webkitBackgroundClip=='text'?'':s.color),box:b,cap,lines:R.map(q=>[q.left,q.top,q.right,q.bottom]),solo:!e.querySelector('[data-role]')})}
for(const e of document.querySelectorAll('[data-pic]')){const q=e.getBoundingClientRect();o.pics.push([q.left,q.top,q.right,q.bottom])}
const t=document.createElement('pre');t.id='kit-report';t.textContent=JSON.stringify(o);document.body.append(t)})</script>'''
def page(d,c,p,tpl,mode,size):
    t=Path(tpl).read_text(encoding='utf-8')
    if '/*PRODUCT*/null' not in t: sys.exit(f'{tpl} must contain: const P=/*PRODUCT*/null')
    xs=[q[0] for q in c['front']];ys=[q[1] for q in c['front']]
    css=f"<style>html,body{{margin:0;width:{size[0]}px;height:{size[1]}px;overflow:hidden;background:transparent}}:root{{--front:polygon({','.join(f'{x}px {y}px' for x,y in c['front'])});--fx:{min(xs)}px;--fy:{min(ys)}px;--fw:{max(xs)-min(xs)}px;--fh:{max(ys)-min(ys)}px}}.art{{position:absolute;inset:0;clip-path:var(--front)}}"
    if mode=='notext': css+='[data-role],[data-role] *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;-webkit-text-stroke:0!important}svg[data-role],img[data-role]{visibility:hidden!important}'
    if mode=='noart': css+='.art{display:none!important}'
    t=t.replace('/*PRODUCT*/null',json.dumps(p,ensure_ascii=False).replace('</','<\\/'))
    # kit styles go last so they win; helpers go first so the template can call them
    add=REPORT%json.dumps(c['front']);t=t.replace('<head>','<head>'+add,1) if '<head>' in t else add+t
    return t+css+'</style>'+(MEASURE if mode=='dom' else '')
def run(d,c,p,tpl,mode,size,tmp):
    f=d/f".kit-{os.getpid()}-{Path(tpl).stem}-{p['id']}-{mode}.html";f.write_text(page(d,c,p,tpl,mode,size),encoding='utf-8');o=Path(tmp)/f"{p['id']}-{mode}.png"
    cmd=[browser.find(),*browser.flags(),'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={tmp}/{p["id"]}-{mode}',f'--window-size={size[0]},{size[1]}','--default-background-color=00000000','--virtual-time-budget=5000']+(['--dump-dom'] if mode=='dom' else [f'--screenshot={o}'])+[f.resolve().as_uri()]
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60)
        if mode=='dom':
            m=re.search(r'<pre id="kit-report">(.*?)</pre>',r.stdout,re.S)
            if not m: raise RuntimeError(f"{p['id']}: the label page did not finish; look for a script error in {tpl}")
            return json.loads(html.unescape(m[1]))
        if not o.exists(): raise RuntimeError(f"{p['id']}: Chrome made no image. {r.stderr[-200:]}")
        im=Image.open(o).convert('RGBA');im.load();return im
    finally: f.unlink(missing_ok=True)
lin=lambda v:np.where(v<=.03928,v/12.92,((v+.055)/1.055)**2.4)
lum=lambda a:(lin(a)*[.2126,.7152,.0722]).sum(-1)
def rgb(s):
    if s.startswith('#'): h=s[1:];h=''.join(x*2 for x in h) if len(h)==3 else h;return np.array([int(h[i:i+2],16) for i in(0,2,4)])/255
    n=[float(x) for x in re.findall(r'[\d.]+',s)];return np.array(n[:3])/255 if len(n)>=3 and (len(n)<4 or n[3]>.5) and s.startswith('rgb') else None
def base(p,c,plate): return rgb(p['body']) if p.get('body') and c.get('mask') else np.median(np.asarray(plate).reshape(-1,3)[np.asarray(poly(c,plate.size)).ravel()>0],0)/255
def checks(c,p,R,full,notext,noart,plate):
    out=[];F=lambda s:out.append('FAIL '+s);Y=lambda s:out.append('look '+s);ph=c['pack'][3]-c['pack'][1];pw=c['pack'][2]-c['pack'][0]
    if R['errors']: F('script error in the template: '+'; '.join(R['errors']));return out,'other checks skipped until this is fixed'
    for b in R['broken']: F(f'missing file: {b}')
    if not R['roles']: F('no data-role elements, so nothing could be checked')
    inside=np.asarray(poly(c,plate.size).filter(ImageFilter.MaxFilter(5)))>0
    al=np.asarray(noart)[...,3]>70;n=int((al&~inside).sum())
    if n>12:
        y,x=np.argwhere(al&~inside)[0];F(f'content leaves the print area ({n} px, first at {x},{y})')
    T=[r for r in R['roles'] if r['solo']];hit=lambda a,b,m=3:min(a[2],b[2])-max(a[0],b[0])>m and min(a[3],b[3])-max(a[1],b[1])>m
    core=lambda r:[[l[0],(l[1]+l[3])/2-r['cap']/2,l[2],(l[1]+l[3])/2+r['cap']/2] if r['cap'] else l for l in r['lines']]
    for r in T:
        if not r['text'] and not r['cap'] and r['box'][2]-r['box'][0]<2: F(f"{r['role']} is empty")
    for i,r in enumerate(T):
        for q in T[i+1:]:
            if any(hit(a,b) for a in core(r) for b in core(q)): F(f"{r['role']} overlaps {q['role']}")
            elif r['cap'] and q['cap'] and not (r['role'].startswith('name') and q['role'].startswith('name')):   # lines of one name sit close on purpose
                gap=min((max(a[1],b[1])-min(a[3],b[3]) for a in core(r) for b in core(q) if min(a[2],b[2])-max(a[0],b[0])>3),default=1e9)
                if gap<.5*min(r['cap'],q['cap']): Y(f"{r['role']} and {q['role']} almost touch; give them more space")
        if any(hit(a,b) for a in core(r) for b in R['pics']): Y(f"picture box touches {r['role']}; make sure no word is covered")
        bg=np.asarray(notext).astype(float)/255;x0,y0,x1,y1=[int(max(0,v)) for v in r['box']];z=bg[y0:y1,x0:x1]
        ink=rgb(r['ink']) if r['ink'] else None
        if ink is None or not z.size: Y(f"{r['role']}: contrast not measurable, check by eye");continue
        z=z[...,:3]*z[...,3:]+base(p,c,plate)*(1-z[...,3:]);l,k=lum(z),float(lum(ink));v=float(np.percentile((np.maximum(l,k)+.05)/(np.minimum(l,k)+.05),10));r['contrast']=v
        need=3 if r['cap']/ph>=.03 or not r['cap'] else 4.5
        if v<need: F(f"{r['role']} contrast {v:.1f}, needs {need}")
        if r['cap'] and r['cap']/ph<.008: Y(f"{r['role']} is very small ({r['cap']/ph:.1%} of pack height)")
    nm=[r for r in T if r['role'].startswith('name') and r['cap']];small=[r for r in T if not r['role'].startswith(('name','brand')) and r['cap']];big=[r for r in T if r['role'].startswith('brand') and r['cap']]
    if nm:
        n=max(r['cap'] for r in nm)
        for q in small:
            if n<1.4*q['cap']: Y(f"name ({n/ph:.1%}) is hardly larger than {q['role']} ({q['cap']/ph:.1%}); is the order still clear?")
        if big and n<.6*max(r['cap'] for r in big): Y(f"name is much smaller than the brand ({n/ph:.1%} against {max(r['cap'] for r in big)/ph:.1%}); is that intended?")
    words=sum(len(r['text'].split()) for r in T)
    size=' · '.join(f"{r['role']} "+(f"{r['cap']/ph:.1%} high" if r['cap'] else f"{(r['box'][2]-r['box'][0])/pw:.0%} wide")+(f", contrast {r['contrast']:.1f}" if 'contrast' in r else '') for r in T)
    return out,f'{words} words · {size}'
def place(c,p,full,plate,d):
    A=np.asarray(plate).astype(float)/255;f=np.asarray(poly(c,plate.size))>0;g=A.mean(2);s=(g/max(np.median(g[f]),.05))[...,None]
    lit=lambda x:1-(1-np.clip(x*np.minimum(s,1),0,1))*(1-np.clip((s-1)*.9,0,.7))
    if p.get('body') and c.get('mask'):
        m=(np.asarray(Image.open(d/c['mask']).convert('L').resize(plate.size)).astype(float)/255)[...,None];A=A*(1-m)+lit(np.ones_like(A)*rgb(p['body']))*m
    L=np.asarray(full).astype(float)/255;al=L[...,3:]
    return Image.fromarray((np.clip(A*(1-al)+lit(L[...,:3])*al,0,1)*255).astype('uint8'))
def strip(ims,h,gap=20):
    r=[i.resize((max(1,round(i.width*h/i.height)),h),Image.LANCZOS) for i in ims];s=Image.new('RGB',(sum(i.width+gap for i in r)+gap,h+gap*2),'white');x=gap
    for i in r:s.paste(i,(x,gap));x+=i.width+gap
    return s
def stack(rows):
    s=Image.new('RGB',(max(r.width for r in rows),sum(r.height for r in rows)),'white');y=0
    for r in rows:s.paste(r,(0,y));y+=r.height
    return s
def crop(c,i):
    x0,y0,x1,y1=c['pack'];m=int((y1-y0)*.03);return i.crop((max(0,x0-m),max(0,y0-m),min(i.width,x1+m),min(i.height,y1+m)))
def build(a,only=False):
    src=Path(a.dir)/'out'/a.version/'source' if only and a.version else None
    if src and not src.is_dir(): sys.exit(f'no saved source for {a.version}; build it first')
    d,c,P=load(a.dir,src);name=a.template;tpl=(src or d)/name;a.version=a.version or 'current'
    if not tpl.is_file(): sys.exit(f'{tpl} not found')
    print('checking' if only else 'building',a.version,'from',src or 'the current files')
    bad=set(a.ids)-{p['id'] for p in P}
    if bad: sys.exit('unknown product id: '+', '.join(sorted(bad)))
    P=[p for p in P if not a.ids or p['id'] in a.ids];plate=Image.open(d/c['plate']).convert('RGB');browser.find();V=d/'out'/a.version;failed=0
    if not only: (V/'packs').mkdir(parents=True,exist_ok=True);(V/'labels').mkdir(exist_ok=True)
    pre='' if name=='label.html' else Path(name).stem+'-'
    if not only:
        so=V/'source';files=[name,'products.json','pack.json'];ch=[f for f in files if (so/f).exists() and (so/f).read_bytes()!=(d/f).read_bytes()]
        if ch and not a.replace: sys.exit(f"{a.version} already exists and {', '.join(ch)} changed since. Use a new --version, or --replace to overwrite it.")
        so.mkdir(parents=True,exist_ok=True);[shutil.copy(d/f,so/f) for f in files]
    with (tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info>=(3,10) else tempfile.TemporaryDirectory()) as tmp,ThreadPoolExecutor(4) as ex:
        J={(p['id'],m):ex.submit(run,d,c,p,tpl,m,plate.size,tmp) for p in P for m in('dom','full','notext','noart')};done=[]
        for p in P:
            try: R,full,nt,na=[J[p['id'],m].result() for m in('dom','full','notext','noart')]
            except Exception as e: print(f'FAIL {e}');failed+=1;continue
            o,info=checks(c,p,R,full,nt,na,plate);failed+=any(x.startswith('FAIL') for x in o);print(f"{p['id']}: {'FAIL' if any(x.startswith('FAIL') for x in o) else 'pass'}\n   {info}",*('   '+x for x in o),sep='\n')
            if not only:
                full.crop(full.getbbox() or (0,0,1,1)).save(V/'labels'/f"{pre}{p['id']}.png");i=place(c,p,full,plate,d);i.save(V/'packs'/f"{pre}{p['id']}.png");done.append(crop(c,i))
    if done:
        n=strip(done,700);stack([n,strip(done,200),ImageOps.grayscale(strip(done,330)).convert('RGB'),strip(done,330).filter(ImageFilter.GaussianBlur(5))]).save(V/f'{pre}sheet.png');print('look at',V/f'{pre}sheet.png')
    if c.get('stand_in'): print('note: drawn stand-in pack, for layout only. Not client-ready.')
    sys.exit(1 if failed else 0)
def compare(a):
    d,c,_=load(a.dir)
    def packs(v):   # product id -> image, whatever the template was called
        r={}
        for f in sorted((d/'out'/v/'packs').glob('*.png')):
            k=f.stem
            for t in (d/'out'/v/'source').glob('*.html'):
                if t.name!='label.html' and k.startswith(t.stem+'-'): k=k[len(t.stem)+1:]
            if k in r: sys.exit(f'{v} holds several layouts of {k}; compare needs one layout per version')
            r[k]=f
        return r
    A,B=packs(a.a),packs(a.b);n=[k for k in A if k in B]
    if not n: sys.exit('no product exists in both versions')
    I=lambda D:[crop(c,Image.open(D[k]).convert('RGB')) for k in n];o=d/'out'/f'{a.a}-vs-{a.b}.png'
    if len(n)==1: strip(I(A)+I(B),900,40).save(o);print(f'{o}: left {a.a}, right {a.b}')
    else: stack([strip(I(A),760),strip(I(B),760)]).save(o);print(f'{o}: top {a.a}, bottom {a.b}')
def measure(a):
    def box(t):
        try: b=[float(v) for v in t.split(',')];assert len(b)==4 and b[2]>b[0] and b[3]>b[1];return b
        except Exception: sys.exit(f'"{t}" must be left,top,right,bottom in pixels')
    w,h=Image.open(a.photo).size;P=box(a.pack);ph,pw=P[3]-P[1],P[2]-P[0]
    if P[2]>w or P[3]>h: sys.exit(f'the pack box is outside the photo ({w} x {h})')
    print(f'pack {pw:.0f} x {ph:.0f} px. Shares of pack height and width, estimates from a photo:')
    for t in a.boxes:
        n,_,v=t.partition('=');b=box(v);mm=f', {(b[3]-b[1])/ph*a.mm:.1f} mm high' if a.mm else '';print(f'  {n}: {(b[3]-b[1])/ph:.1%} high, {(b[2]-b[0])/pw:.0%} wide{mm}')
if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__);s=q.add_subparsers(dest='cmd',required=True)
    i=s.add_parser('init');i.add_argument('dir');g=i.add_mutually_exclusive_group(required=True);g.add_argument('--plate');g.add_argument('--demo',choices=['sachet','pouch','wrap','box','bottle','tube','jar'])
    s.add_parser('outline').add_argument('dir')
    for n in('build','check'):
        x=s.add_parser(n);x.add_argument('dir');x.add_argument('ids',nargs='*');x.add_argument('--version',default='v1' if n=='build' else None);x.add_argument('--template',default='label.html')
        if n=='build': x.add_argument('--replace',action='store_true')
    x=s.add_parser('compare');[x.add_argument(k) for k in('dir','a','b')]
    x=s.add_parser('measure');x.add_argument('photo');x.add_argument('--pack',required=True);x.add_argument('--mm',type=float,help='real pack height');x.add_argument('boxes',nargs='+',metavar='name=x0,y0,x1,y1')
    a=q.parse_args()
    {'init':init,'outline':outline,'build':build,'check':lambda a:build(a,True),'compare':compare,'measure':measure}[a.cmd](a)
