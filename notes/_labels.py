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
# 12/24 live check of the published builds (gfr-mod docs/parity/live-1224.md): only the ones within about 25% of the prediction
CHECKED |= {('ll', 'Miasma Spam'), ('xz', 'Launcher Soul Strike'), ('xz', 'Essence Chain'),
            ('zx', 'One-Shot (Last Star)'), ('zx', 'Twisted Fate (Cards)'), ('qy', 'Hail of Bullets'), ('qy', 'Shotgun + Double Tap'), ('qy', 'All or Nothing Leap Chain'),
            ('qs', 'Libra Warrior'), ('tao', 'Flower Sword Tao'), ('tao', 'Fatal Bloom'), ('tao', 'Feral Hunt Tao'), ('tao', 'Swords Out'),
            ('cp', 'Energy Blade'), ('cp', 'Smoke Grenade'), ('cp', 'Painkiller'), ('nona', 'Pistol Crit'), ('nona', 'Strike Mode'), ('nona', 'Mecha Drop'), ('nona', 'Hardwood Missile'),
            ('cj', 'Rage Morph Punch'), ('ab', 'Dual-Wield'), ('ab', 'Unkillable Infinite Dual-Wield'),
            ('ly', 'Presto Charged Shots'), ('ly', 'Note Bubble Chain'), ('ly', 'Sustained Presto Chord Engine'), ('lyn', 'Weapon Weak Spot'),
            ('yoyo', 'Corrosion Staff (draft)'), ('yoyo', 'Forest Spirit Swarm (draft)'), ('yoyo', 'Leaf Essence Parasite'),
            ('momo', 'Ink Splash'), ('momo', 'Ink Domain + Speed'), ('momo', 'Drawing Come True'), ('loong', 'Moonlit Launcher')}
# 12/24 afternoon: fair runs after the bench stopped resting clicked guns on every key press
CHECKED |= {('xz', 'Weapon Boosting (Qi)'), ('cj', 'Shadowbind Shotgun'), ('cj', 'Vigour Immolation Gunner (draft)'), ('lyn', 'Lethal Line'), ('lyn', 'Frost Burial Reset')}
# 12/25: rerun with spare charges; Bloody Drill Soul Strike dropped out (28% under over six runs)
CHECKED |= {('zx', 'Falling Star (Curse Stack)'), ('qs', 'Striking Punch'), ('ab', 'Explosive Weapon')}
# 12/26: prediction fixed and rerun: Bloody Drill Soul Strike -20% over nine runs, Meltpaint Crit Flight +15%
CHECKED |= {('xz', 'Bloody Drill Soul Strike'), ('loong', 'Meltpaint Crit Flight')}
have = {(b['h'], b['n']) for b in B}
assert PLAYED | CHECKED <= have, (PLAYED | CHECKED) - have
for b in B:
    k = (b['h'], b['n']); b['ev'] = 'played' if k in PLAYED else 'checked' if k in CHECKED and b.get('only') != 8 else 'theory'
    if b['r9'] not in RATED: b['r9'] = b['ev']
    assert b['ev'] != 'theory' or b['r9'] == 'theory', k      # a rated build must say how it was tested
    assert b['r9'] != 'played', k                              # a played build needs a rating
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(collections.Counter(b['ev'] for b in B), collections.Counter(b['r9'] for b in B))
