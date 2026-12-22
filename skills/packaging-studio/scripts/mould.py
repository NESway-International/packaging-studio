#!/usr/bin/env python3
"""Mould the generic studio into a brand skill. mould.py <skill-name> --brand "Brand" [--for "..."] [--personal | --dest folder]"""
import argparse,re,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
a=argparse.ArgumentParser();a.add_argument('name');a.add_argument('--brand',required=True);a.add_argument('--for',dest='who',default='');g=a.add_mutually_exclusive_group();g.add_argument('--dest');g.add_argument('--personal',action='store_true');a=a.parse_args()
if not re.fullmatch(r'[a-z][a-z0-9]*(-[a-z0-9]+)*',a.name) or len(a.name)>64: sys.exit('Use a name in lowercase with hyphens, such as acme-pack-studio')
brand,who=' '.join(a.brand.split()),' '.join((a.who or 'all products').split())
home=Path.home()/'.claude/skills';D=(home if a.personal else Path(a.dest).expanduser() if a.dest else Path.cwd()/'.claude/skills').resolve()/a.name
if D.exists(): sys.exit(f'{D} already exists; nothing was changed')
active=D.parent.name=='skills' and D.parent.parent.name=='.claude'
desc=f"Packaging and label design for {brand} ({who}). Use whenever the user wants a new pack, label, range, concept, redesign or improvement for {brand}, even if they only describe the product. Loads {brand}'s profile and runs the packaging-studio method."
D.mkdir(parents=True)
(D/'SKILL.md').write_text(encoding='utf-8',data=f'''---
name: {a.name}
description: {json.dumps(desc,ensure_ascii=False)}
---

# {brand} pack studio

1. Read `profile.md` in this folder: fixed parts, taste, words and history.
2. Load the `{R.name}` skill (as a plugin it is listed as `{R.name}:{R.name}`; it may also be at `../{R.name}/SKILL.md`) and follow it with that profile. Its `scripts/`, `references/` and `assets/` paths are relative to its own folder. If it is not installed, say so and stop: it holds the method.
3. If `profile.md` still has **[ASK]** items that change this design, include them in the intake questions.
4. After each reaction, update `profile.md`: lasting taste in Taste, one-product choices in History.
5. Use only this profile for taste, colours and motifs, even inside a project that belongs to another brand.

## Only for {brand}
Add steps here only when they differ from the method.
''')
(D/'profile.md').write_text((R/'assets/profile-template.md').read_text(encoding='utf-8').replace('{{BRAND}}',brand).replace('{{FOR}}',who),encoding='utf-8')
print(f'created {D}\nNext: fill profile.md, then ask the user the [ASK] items that matter most.')
if not active: print(f'NOT ACTIVE YET: move this folder into a .claude/skills/ folder, in a project or in your home folder.')
