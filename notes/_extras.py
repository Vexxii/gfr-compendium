"""Run after _blessings.py. Adds weapon hover text and hero talents from the game's text export,
a stable link id per build, and a last-checked mark per build."""
import json, re, collections
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))
idx = collections.defaultdict(dict)
for k, v in t.items():
    for part in k.split('|'):
        m = re.match(r'(weapon|sublime)_(name|desc|intro|briefdesc)_(\d+)(?:_(\d+))?$', part)
        if m:
            idx[(m.group(1), int(m.group(3)))].setdefault(m.group(2), v)
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s.replace('\n', ' '))).replace('""', '"').strip()
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\s\d+$', '', re.sub(r'\(.*?\)', '', n).strip()).lower())

# Weapons: base description as hover text.
nw = 0
for (kind, i), v in idx.items():
    if kind == 'weapon' and v.get('name') and v.get('desc'):
        k = key(v['name'])
        if k and k not in d['desc']:
            d['desc'][k] = clean(v['desc']); nw += 1

d['wnames'] = sorted({v['name'] for (kind, i), v in idx.items() if kind == 'weapon' and v.get('name') and v.get('desc')}, key=len, reverse=True)

# Hero talents (talent tree), five per hero, by id block.
BLOCK = {661: 'cp', 662: 'ab', 663: 'qy', 664: 'll', 669: 'tao', 670: 'qs', 671: 'xz', 672: 'li', 673: 'zx',
         674: 'nona', 675: 'lyn', 676: 'momo', 677: 'cj', 678: 'yoyo'}
tal = collections.defaultdict(list)
for (kind, i), v in sorted(idx.items(), key=lambda x: x[0][1]):
    if kind == 'sublime' and i // 10 in BLOCK and v.get('name'):
        n = re.sub(r'^Zi Xiao - ', '', v['name'])
        x = clean(v.get('desc') or v.get('intro') or v.get('briefdesc') or '')
        tal[BLOCK[i // 10]].append([n, x])
        d['desc'].setdefault(key(n), x + ' (Hero talent.)')
d['talents'] = dict(tal)

# Stable link ids and last-checked marks.
seen = set()
for b in d['builds']:
    s = re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', (b['h'] + '-' + re.sub(r'\(draft\)', '', b['n'])).lower())).strip('-')
    while s in seen: s += '-2'
    seen.add(s); b['id'] = s
    b['chk'] = 'Season 9 preview, Dec 2026' if b.get('only') == 9 else 'Season 8, Dec 2026'
d['icons'].update(json.load(open(R + 'site/icons.json')))
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(nw, 'weapon texts;', {h: len(v) for h, v in tal.items()})
