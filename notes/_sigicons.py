"""Run last (after _publish.py and the second _labels.py); safe to rerun. Sigil Art / Cloud Script picks, 2026-12-25:
- stops if a card picks something the game never offers ("drop" in s9_sigils.json, from the game's own drop table)
- hover text uses only the version that can drop, and Cloud Scripts get their own text (All Haste is both an art and a script)
- d['sg'] = icon family of each pick; icons are per family (site/icons/sigil_*.webp, script_*.webp)"""
import json, re
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); S = json.load(open('C:/dev/GFR Compendium/notes/s9_sigils.json', encoding='utf-8'))
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|\s\d+$', '', n.lower()))
def text(e):
    i = e['intro']; t = i[max(i, key=int)]
    # rates the game fills in while playing come out as $Name*0.01; show them as X
    t = re.sub(r'\$\w+(\*0\.01)?', 'X', t).replace('\\n', '\n').replace('[', '').replace(']', '')
    t = '. '.join(x.strip().rstrip('.;') for x in t.split('\n') if x.strip()) + '.'
    return re.sub(r' ([.,;:])', r'\1', re.sub(r' +', ' ', t)).replace('. (', ' (')
bad, out = [], {'a': {}, 'c': {}}
for b in d['builds']:
    for g, tag, names in zip(('sigil_arts', 'cloud_scripts'), 'ac', b.get('sig') or []):
        for n in names:
            e = [x for x in S[g].get(n, []) if x['drop'] and x.get('intro')]
            if not e: bad.append((b['h'], b['n'], n)); continue
            out[tag][key(n)] = [e[0]['fam'], ('Season 9 Sigil Art (level 3): ' if tag == 'a' else 'Season 9 Cloud Script: ') + text(e[0])]
assert not bad, bad
d['sg'] = out
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out['a']), 'arts,', len(out['c']), 'scripts')
