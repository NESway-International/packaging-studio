#!/usr/bin/env python3
"""Start a packaging project: new_project.py <slug> "<Title>" [--root folder]
Makes <root>/packaging/<slug>/ with brief.md, profile.md and research/research.md. Existing files are kept."""
import argparse,re,sys
from pathlib import Path
A=Path(__file__).resolve().parent.parent/'assets'
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('slug');a.add_argument('title');a.add_argument('--root',default='.');a=a.parse_args()
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',a.slug): sys.exit('the slug must be lowercase letters, digits and hyphens, such as lemon-soap')
P=Path(a.root).expanduser().resolve()/'packaging'/a.slug;T=' '.join(a.title.split())
for d in ('research','concepts','references/client','references/web'): (P/d).mkdir(parents=True,exist_ok=True)
for src,dst,old,new in (('brief-template.md','brief.md','<Brand> · <Product or range>',T),('profile-template.md','profile.md','{{BRAND}}',T),('research-template.md','research/research.md','<project>',T)):
    f=P/dst
    if f.exists(): print('kept',f);continue
    f.write_text((A/src).read_text(encoding='utf-8').replace(old,new,1).replace('{{FOR}}','this project').replace('<path>','profile.md'),encoding='utf-8')
print('ready:',P,"\nPut the client's logos, photos and admired packs in references/client.")
