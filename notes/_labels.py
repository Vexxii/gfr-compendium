"""Run last (after _season9.py and _simtuned.py); safe to rerun. Season 9 labels (user, 2026-12-23):
played = someone ran it in a real run (only these get a rating), checked = damage checked in game on a boss dummy, theory = everything else.
b['ev'] holds the label; r9 is the rating for rated builds and the label for the rest. Season 8 keeps its old ratings."""
import json, collections
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = d['builds']
RATED = ('broken', 'strong', 'ok', 'bad')
PLAYED = {('loong', 'Star Pivot Toss'), ('loong', 'Moonburst Flight')}      # the user's own runs
CHECKED = {('ll', 'Drift Shard Sniper'), ('ll', 'Powerful Weapon (Sniper)'), ('ll', 'Chain Lightning'),
           ('li', 'Energy Draining'), ('li', 'Blazing Meteor'), ('li', 'Spiritual Flame'), ('li', 'Fire Weapon'),
           ('ab', 'Meltpaint Reload Bombs')}      # the last one: bench only, but the user rated it Bad, so it keeps that rating
have = {(b['h'], b['n']) for b in B}
assert PLAYED | CHECKED <= have, (PLAYED | CHECKED) - have
for b in B:
    k = (b['h'], b['n']); b['ev'] = 'played' if k in PLAYED else 'checked' if k in CHECKED else 'theory'
    if b['r9'] not in RATED: b['r9'] = b['ev']
    assert b['ev'] != 'theory' or b['r9'] == 'theory', k      # a rated build must say how it was tested
    assert b['r9'] != 'played', k                              # a played build needs a rating
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(collections.Counter(b['ev'] for b in B), collections.Counter(b['r9'] for b in B))
