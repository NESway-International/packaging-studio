#!/usr/bin/env python3
"""Screenshot web pages for study: ref_screens.py <folder> <url> [url ...]
Writes NN-host.png and sources.md. Each page gets 30 seconds. For study only: never trace or copy a competitor."""
import re,subprocess,sys,tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
sys.path.insert(0,str(Path(__file__).resolve().parent))
import browser
if len(sys.argv)<3: sys.exit(__doc__)
out=Path(sys.argv[1]);bad=[u for u in sys.argv[2:] if urlparse(u).scheme not in ('http','https')]
if bad: sys.exit('not a web address: '+', '.join(bad))
b=browser.find();out.mkdir(parents=True,exist_ok=True);n=len(list(out.glob('*.png')));got=0
for u in sys.argv[2:]:
    f=(out/f"{n+1:02d}-{re.sub(r'[^A-Za-z0-9.-]','_',urlparse(u).netloc)}.png").resolve()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info>=(3,10) else tempfile.TemporaryDirectory() as t:
        try: subprocess.run([b,*browser.flags(),'--headless=new','--disable-gpu','--hide-scrollbars','--window-size=1440,2400','--virtual-time-budget=6000',f'--user-data-dir={t}',f'--screenshot={f}',u],capture_output=True,timeout=30)
        except subprocess.TimeoutExpired: pass
    if f.exists() and f.stat().st_size:
        n+=1;got+=1;print(f'captured {f} (open it: may be a pop-up or error page)')
        with open(out/'sources.md','a',encoding='utf-8') as s: s.write(f'- {f.name}: {u} ({date.today()})\n')
    else: print('skipped (timeout or blocked)',u)
sys.exit(0 if got else 1)
