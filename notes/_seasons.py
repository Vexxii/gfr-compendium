"""Splits builds into shared vs season-only, and turns the Season 9 drafts into build cards with an s9 layer."""
import json, copy
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = d['builds']

S8_ONLY = {'Pole Monarch Orb Pendant', 'Wind God Pendant Secondary Spam', 'Corrosion Orb Pendant', 'Dragon Pendant Scroll Control',
           'Gluttony Leap', 'Lu Wu Shield Leaf Spirits', 'Jellyfish Elemental Prince', 'Jellyfish Chain Lightning',
           'Corrosion Orb Momo', 'Golem Laser Weak Spot', 'Jellyfish Iron Wing'}
for b in B:
    if b['n'] in S8_ONLY:
        b['only'] = 8

idx = {b['n']: i for i, b in enumerate(B)}

heroes = {h['id'] for h in d['heroes']}
for h in [
    {'id': 'ly', 'name': 'Lang Yao', 'dlc': 'Lunar Melody', 'hp': '?', 'def': '?', 'spd': '?', 'p': 'Finger-snap notes', 's': 'Clap note bubbles',
     'id_': 'Fires note projectiles and claps out note bubbles; her melody merges with charged weapons. Stats come out on December 8.'},
    {'id': 'loong', 'name': 'Loong', 'dlc': 'Lunar Melody', 'hp': '?', 'def': '?', 'spd': '?', 'p': 'Moon ear-pendant throw', 's': 'Meteors',
     'id_': 'Rides a cloud, throws a moon ear-pendant, swings a moonlight blade and calls down meteors. Stats come out on December 8.'},
]:
    if h['id'] not in heroes:
        d['heroes'].append(h)


def s9(why, pri):
    return {'why': why, 'pri': pri}


def from_base(base, **kw):
    b = copy.deepcopy(B[idx[base]]) if base else {'asc': [], 'core': 0, 'wpn': [], 'scr': [], 'bls': []}
    for k in ('s8', 'ascnote', 'unv', 'src'):
        b.pop(k, None)
    b.update(kw); b['r'] = 'draft'; b['only'] = 9
    return b


new = [
 from_base('Forest Spirit Swarm (draft)', h='yoyo', n='Wolfbrush Summon Army', m='Primary skill', wpn=['Wolfbrush', 'Any Corrosion weapon'],
    t="Wolfbrush summons the General of the Azure Wolf, which buffs all summons. Yoyo's Leaf Spirits are summons, so stack every Leaf Spirit ascension and let the General multiply them.",
    s9=s9('Official preview: the General buffs all summons.', 'Test first whether the buff covers Leaf Spirits. If not, try it on Nona\'s Iron Wing.')),
 from_base('Sniper Soul Strike', h='xz', n='Red Prime Soul Strike', m='Weapon', wpn=['Red Prime'],
    t="Red Prime's hover cannons fuse into a giant cannon at full energy. Soul Strike copies the held weapon's base damage, so a huge single cannon hit could make this the new sniper Xing Zhe.",
    s9=s9('Soul Strike copies base damage, and the giant cannon should have a big base hit.', 'Check whether Soul Strike copies the cannon or only the sniper shot.')),
 from_base('Explosive Weapon', h='ab', n='Meltpaint Reload Bombs', m='Weapon', wpn=['Meltpaint', 'Meltpaint (off-hand)'],
    t='Reload throws a paint pot that bursts into colour projectiles. Dual-Wield reloads two guns, so two pots, and explosion ascensions may boost them.',
    s9=s9('Reload-triggered damage worked in Season 4 explosive-magazine builds.', 'Test whether the paint burst counts as an explosion for Ao Bai\'s ascensions.')),
 from_base(None, h='ly', n='Firefly Charged Melody', m='Weapon', wpn=['Firefly', 'Golden Bow'],
    t="Lang Yao's melody merges with charged weapons. Firefly is a charged laser that summons a firefly net, so the melody and the net could stack.",
    ascnote='Ascensions are unknown until launch.',
    s9=s9('Official preview: melody merges with charged weapons.', 'Test whether the firefly net counts as a summon for Wolfbrush buffs.')),
 from_base(None, h='loong', n='Meteor Caster', m='Secondary skill', wpn=['Any elemental weapon'],
    t='Meteors and the moonlight blade look like skill damage. Start from the Li Blazing Meteor and Lei Luo Chain Lightning skill-spam builds.',
    ascnote='Ascensions are unknown until launch.',
    s9=s9('Skill spam has been strong in every season.', 'Look for Sigil Arts or Cloud Scripts that refund energy.')),
]
names = {b['n'] for b in B}
B.extend(b for b in new if b['n'] not in names)

s = d['season']
s['drafts'] = [x for x in s.get('drafts', []) if x['h'] == 'Any']
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B), sum(1 for b in B if b.get('only') == 8), sum(1 for b in B if b.get('only') == 9))
