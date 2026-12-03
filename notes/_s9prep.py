"""Adds Golem/Jellyfish draft builds and Season 9 launch-day draft ideas to site/builds.json."""
import json, copy
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = d['builds']


def s8(p, why, pri, alt=None, typ='season'):
    return {'pend': p, 'alt': alt, 'aff': [], 'pri': pri, 'past': [], 'type': typ, 'why': why, 'ev': 'D'}


def nb(base, **kw):
    b = copy.deepcopy(B[base]); b.update(kw); b['r'] = 'draft'; b['unv'] = True; b['src'] = 'Discord'; return b


names = {b['n'] for b in B}
new = [
 nb(55, n='Golem Laser Weak Spot', m='Weapon',
    t="A Discord regular's planned build (Nov): Lyn's Weak Spot weapon build plus the GOLEM Laser pendant. Players say Golem breaks the damage cap on Lyn, Xing Zhe and Lei Luo, and that the laser 'can make every weapon one-shot bosses'.",
    s8=s8('GOLEM Laser', 'Weak Spots guarantee crits, and players say Golem is one of two pendants (with Pole Monarch Orb) that breaks the damage cap on Lyn.', 'Get the Weak Spot chain first, then auto-cast affixes; players call Golem a meme without auto-cast.', alt='Pole Monarch Orb', typ='weapon')),
 nb(50, n='Jellyfish Iron Wing', m='Primary skill',
    t="A Discord regular's planned build (Nov): Nona's primary (Iron Wing) build plus the YORUHIME-MARU Jellyfish pendant. Players call Jellyfish 'almost as busted as Monarch Orb'; the jellyfish taunt enemies, which keeps them off Nona.",
    s8=s8('YORUHIME-MARU Jellyfish', 'The jellyfish taunt and deal Corrosion damage alongside the mech, and players report they refund pendant energy from any damage.', 'Build Iron Wing first; take jellyfish-count and healing affixes.', typ='prim')),
]
for b in new:
    if b['n'] not in names:
        B.append(b)
for b in B:
    if b['n'] == 'Jellyfish Elemental Prince' and 'Armillary Sash' not in b['t']:
        b['t'] += " Another Discord player: 'Crown Prince + jellyfish + Armillary Sash easy win.'"

s = d['season']
s['drafts'] = [
 {'n': 'Wolfbrush summon army', 'h': 'Yoyo', 't': "Wolfbrush's Azure Wolf General buffs all summons. Stack Leaf Spirit ascensions and summon blessings, like the Season 5 automation builds. Nona's Iron Wing is the backup."},
 {'n': 'Red Prime Soul Strike', 'h': 'Xing Zhe', 't': "Soul Strike copies the held weapon's base damage. If Red Prime's fused cannon counts as one big hit, this could be the new Golden Bow or sniper Xing Zhe."},
 {'n': 'Meltpaint reload bombs', 'h': 'Ao Bai', 't': 'Reload throws a paint pot that bursts into projectiles. Dual-wield reloads two, and explosion blessings may apply. Test it like the Season 4 explosive-magazine builds.'},
 {'n': 'Firefly charged laser', 'h': 'Lang Yao', 't': "Lang Yao's melody merges with charged weapons, and Firefly is a charged laser that summons a firefly net. Test whether the net counts as a summon for Wolfbrush buffs."},
 {'n': 'Loong meteor caster', 'h': 'Loong', 't': 'Meteors and moonlight blade look like skill damage. Start from the Li Blazing Meteor and Lei Luo Chain Lightning skill-spam builds and look for Sigil Arts that refund energy.'},
 {'n': 'Sigil Arts + Cloud Scripts combos', 'h': 'Any', 't': 'Sigil Arts unlock extra effects when combined, and Cloud Scripts add effects to them. This works like Season 5 talismans with gems and the Season 4 links: first find one Sigil Art that triggers on every hit, then stack Cloud Scripts on it.'},
]
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B))
