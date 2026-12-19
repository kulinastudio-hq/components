#!/usr/bin/env python3
"""Builds the shadcn-compatible registry from the React files in r/.

    python3 tools/build-registry.py            every component listed in REG in index.html
    python3 tools/build-registry.py upload-queue agent-run   only these

Writes r/<id>.json (one registry item per component) and registry.json (the index).
Install with:  npx shadcn@latest add https://ineedto.live/r/<id>.json
Run it after adding or changing anything in r/, and commit the output with it.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = 'https://ineedto.live'

html = open('index.html', encoding='utf-8').read()
# each entry in C starts {id:'x',cat:'..',name:'..',line:'..'; the React files are whatever sits in r/<id>/
ENTRY = re.compile(r"\{id:'([a-z0-9-]+)',cat:'[^']*',name:'((?:[^'\\]|\\.)*)',line:'((?:[^'\\]|\\.)*)'")
unq = lambda s: s.replace("\\'", "'")

items = []
for cid, name, line in ENTRY.findall(html):
    d = f'r/{cid}'
    if not os.path.isdir(d): continue
    files = [f[:-4] if f.endswith('.txt') else f for f in os.listdir(d)]
    files = sorted((f for f in files if f != 'Example.tsx'), key=lambda f: (not f.endswith('.tsx'), f))
    items.append((cid, unq(name), unq(line), files))

# which components are published: REG in index.html, or the ids passed on the command line
reg = re.search(r"const REG=new Set\(\[(.*?)\]\)", html)
published = set(re.findall(r"'([a-z0-9-]+)'", reg.group(1))) if reg else {i[0] for i in items}
want = set(sys.argv[1:])
if not want:
    items = [i for i in items if i[0] in published]
else:
    items = [i for i in items if i[0] in want]
    missing = want - {i[0] for i in items}
    if missing: sys.exit('not found: ' + ', '.join(sorted(missing)))

def read(cid, fname):
    p = f'r/{cid}/{fname}'
    if not os.path.exists(p): p += '.txt'
    return open(p, encoding='utf-8').read()

index = []
for cid, name, line, files in items:
    entry = {
        '$schema': 'https://ui.shadcn.com/schema/registry-item.json',
        'name': cid,
        'type': 'registry:component',
        'title': name,
        'description': line,
        'author': 'ineedto <https://ineedto.live>',
        'dependencies': [],
        'meta': {'docs': f'{SITE}/#{cid}', 'license': 'MIT', 'react': '>=18'},
        'files': [],
    }
    for f in files:
        entry['files'].append({
            'path': f'r/{cid}/{f}',
            'type': 'registry:component',
            'target': f'components/ineedto/{cid}/{f}',
            'content': read(cid, f),
        })
    with open(f'r/{cid}.json', 'w', encoding='utf-8') as o:
        json.dump(entry, o, ensure_ascii=False, indent=2); o.write('\n')
    index.append({k: entry[k] for k in ('name', 'type', 'title', 'description')} |
                 {'files': [{'path': x['path'], 'type': x['type'], 'target': x['target']} for x in entry['files']]})

if not sys.argv[1:]:
    reg = {'$schema': 'https://ui.shadcn.com/schema/registry.json', 'name': 'ineedto', 'homepage': SITE, 'items': index}
    with open('registry.json', 'w', encoding='utf-8') as o:
        json.dump(reg, o, ensure_ascii=False, indent=2); o.write('\n')
print(f'{len(items)} registry items')
