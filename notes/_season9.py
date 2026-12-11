"""Run last (after _extras.py). Applies the official 12/8 patch notes (notes/season9-official-patch.md):
real Lang Yao and Loong kits, the four new weapons, and Season 9 facts. Builds stay Draft (our theory, untested).
Regular ascension lists for the new heroes still need the in-game text export."""
import json, re
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = d['builds']
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|\s\d+$', '', n.lower()))

H = {h['id']: h for h in d['heroes']}
H['ly'].update(p='Ensemble', s='Chord Strike', hp='up to 75', **{'def': 'Shield up to 95'}, spd=5.5, id_="Charged-weapon and note hero. Ensemble spawns Note Bubbles and buffs charged weapons; Chord Strike fires a piercing note that deals AoE damage and makes more bubbles. Stats are the in-game Hero screen values with talents (12/8).")
H['loong'].update(p='Wind Rider', s='Star Toss', hp='up to 105', **{'def': 'Shield up to 115'}, spd=6.5, id_="Flies for 20s and casts Moonburst (1200 damage in 6m) from Moon Radiance; Star Toss hits for 300 in 4m and activates Star Pivots. Talents favour launchers and explosion range. Stats are the in-game Hero screen values with talents (12/8).")

d['talents']['ly'] = [
 ['Swift Strings', 'During [Ensemble], +50% Movement Speed, and [Note Bubble] DMG +200'],
 ['Rhythm Armor', '+20 Max Shield. After defeating an enemy, +20% Shield recovery speed for 8s (up to 3 stacks)'],
 ['Echoing Decay', 'When [Note Bubble] deals DMG to an enemy, applies 1 stack of [Vulnerable]: +5% DMG taken, -10% Movement Speed (up to 6 stacks)'],
 ['Chosen Note', "In Act 2's Ready room, pick 1 of 3: Bass ([Rhythm] converts into [Chord]; charged shots that consume [Chord] inflict [Vulnerable]), Mid Tone (Chord Strike notes pierce 1 more enemy; every 2 notes, [Ensemble] CD -0.2s), High Pitch (Note Bubbles only deal 2 DMG to other bubbles), Endless Echo (a spawning bubble explodes once; 30% chance of 1 [Chord] when it disappears)"],
]
d['talents']['loong'] = [
 ['Mirror Flower, Water Moon', 'During Flight, [Moonshadow] picks up nearby drops (+50% pickup range). When Flight ends, enemies within 5m of [Moonshadow] are knocked back'],
 ['Riding the Wind', 'During Flight, +4m Dash distance, +30% Movement Speed, +50% Ballistic Speed'],
 ['Breeze Guard', 'Shield capacity +20. During Flight, instantly revive downed teammates at any distance (120s CD; -1s per 20 [Moon Radiance] consumed)'],
 ['Moonlit Arms', 'Using [Star Toss] cuts [Wind Rider] CD by 1s. Primary Weapon Explosion Range +2m; with no Explosion attribute, Weapon DMG +60% instead'],
 ['Waxing Moon', 'Per 1500 [Moon Radiance] consumed, +33% chance for Launcher Exclusive Inscriptions and +33% [Moonburst] charge speed (up to 3 stacks)'],
]
# Hover text for the new hero items (blessings, and the S1 ascension / S4 link / S8 jade items the patch lists).
DESC = {
 'Lingering Echo': "Each [Chain Blast] stack: +5% [Note Bubble] Final DMG (up to 300%) for 5s. Every 16 stacks gives 1 [Chord]. Bubbles have a 15% chance to reappear (+1% per 100 bubble explosions, up to +20%).",
 'Unbidden Notes': "Each note fired: +8% note DMG (up to 1000%) for 5s. At 4+ count, [Ensemble] enters [Rhapsody]: you can't shoot, but auto-fire (count/4) notes per second at the nearest enemy. 1 [Chord] per 15 notes.",
 'Presto Rain': "During [Ensemble], -40% weapon charge time and +1 max charge level (each level fires 1 extra shot). Each charged shot shortens [Ensemble] by 15%. +2% Lucky Shot Chance per 1% charge speed bonus.",
 'Sustained Presto': "[Chord]'s charge speed bonus +30%. [Ensemble] duration and CD +100%. Each [Chord] consumed cuts [Ensemble] CD by 0.5s.",
 'Clear Shadow Radiance': "During Flight, a shot that costs [Scattered Radiance] deals +100% Final DMG with a 20% chance for +50% Projectiles. With no Radiance, 20% chance to gain 1 stack.",
 'Phantom Stars': "+1 [Star Pivot] cap (+1 more after 200 activations). Activated Pivots leave a zone for 3s. Each activation: +20% Final DMG to [Star Toss] and [Star Pivot] (up to 200%) for 8s.",
 'Moon Detonation': "Flight duration +50%; [Moonburst] and [Phantom Moon] Final DMG +150%. Each [Moonburst] adds a stack (+10% range, up to 5); at 5 stacks Moonburst leaves a 3s Burn zone dealing 20% of the hit every 0.5s.",
 'Moonfall': "While flying with 50+ [Moon Radiance], cast the Primary Skill to enter [Moonfall]: [Phantom Moon] +1 Projectile, +100% attack speed, +100 DMG and 3m splash. Every 4s: +100% Final DMG and +1 Projectile (up to 4 stacks), more Radiance drain.",
 'Golden Echo': "Season 1 ascension. Each enemy hit by a charged shot: +10% Weapon DMG for 5s (up to +100%). Fully charged shots add 1 True DMG hit equal to 100% of Weapon DMG and a 4m explosion.",
 'Wild Chord': "Season 1 ascension. Each [Chord Strike] cast: +30% Chord Strike Final DMG (up to 150%) for 5s. At 8 count, [Ensemble] enters [Rhapsody] and fires note waves every 0.5s.",
 'Note Swell': "Season 1 ascension. [Chain Blast] bonus +50%. Every 3 bubbles destroyed spawn a tracking [Resonant Note] that explodes every second for 10s.",
 'Lucky Fingers': 'Season 4 link. +20% Lucky Shot Chance per weapon charge level.',
 'Taut Tuning': "Season 4 link. [Ensemble]'s doubled charge speed bonus also works outside [Ensemble].",
 'Twin Shadow Moon': 'Season 1 ascension. [Moonburst] leaves a 5s Burn area (30% of the hit per 0.5s). +10% Moonburst Final DMG and range per 100 kills (up to 6 stacks), and it splits into a 50% projectile.',
 'Starry Surge': 'Season 1 ascension. Every 2nd [Star Pivot] activation: +300% damage range and +200% Final DMG on the next one.',
 'Dark Moon Glow': 'Season 1 ascension. Each enemy hit gives a stack (up to 20); the next shot spends them for +10% Final DMG and +5% Explosion Range each. Radiance shots gain +3 Projectiles.',
 'Spirit Moon Blessing': 'Season 4 link. +8% Lucky Shot Chance per 1m of primary weapon Explosion Range.',
 'Nebula Convergence': 'Season 4 link. +50% base DMG and +3m radius for [Star Pivot] impacts.',
 'Zenith Moon': 'Season 4 link. [Phantom Moon] and [Moonburst] +60% DMG.',
}
for n, t in DESC.items():
    d['desc'][key(n)] = t

ASCN = "Regular ascensions aren't in the patch notes yet; they'll come from the in-game text export."


def draft(h, n, m, t, bls, wpn, why, pri, scr=(), core=0):
    return {'h': h, 'n': n, 'm': m, 't': t, 'r': 'draft', 'asc': [], 'wpn': list(wpn), 'scr': list(scr), 'bls': list(bls), 'core': core,
            'ascnote': ASCN, 's9': {'why': why, 'pri': pri}, 'only': 9, 'chk': 'Season 9 launch notes, Dec 8 2026'}


NEW = [
 draft('ly', 'Presto Charged Shots', 'Weapon',
       "During Ensemble, Presto Rain cuts charge time 40% and adds a charge level, and every level fires an extra shot. Charge speed also turns into Lucky Shot chance (+2% per 1%). Firefly's full charge summons Glow Sprites that shoot with you.",
       ['Presto Rain', 'Sustained Presto', 'Field Proficiency'], ['Firefly', 'Golden Bow', 'Red Prime'],
       'Lang Yao is built around charged weapons, and Presto Rain multiplies shots per charge.',
       'Take the Bass talent (charged shots that spend Chord inflict Vulnerable). In Season 1 mode take Golden Echo; in Season 4 mode, Lucky Fingers and Taut Tuning.',
       scr=['Hawkeye Sight', 'Penetration Bullet', 'Merciless Strike']),
 draft('ly', 'Rhapsody Notes', 'Secondary skill',
       'Unbidden Notes stacks note damage up to +1000%. Once you have 4 count, Ensemble enters Rhapsody and auto-fires notes at the nearest enemy, faster the more charge speed you have.',
       ['Unbidden Notes', 'Lingering Echo', 'Skill Freak'], ['Any charged weapon (for charge speed)'],
       'Auto-firing notes with a +1000% ramp is a hands-free skill engine.',
       'Take Mid Tone (extra pierce, Ensemble CD cut). In Season 1 mode take Wild Chord.',
       scr=['Spirit Bible', 'Double Exhilaration', 'Surprise Bonus']),
 draft('ly', 'Note Bubble Chain', 'Primary skill',
       'Ensemble spawns Note Bubbles that explode into each other. Lingering Echo adds up to +300% bubble damage and respawns bubbles; Echoing Decay stacks Vulnerable on everything they touch.',
       ['Lingering Echo', 'Sustained Presto', 'Skill Freak'], ['Any weapon'],
       'Chain explosions scale with enemy density.',
       'Take Endless Echo (each new bubble explodes). In Season 1 mode take Note Swell.',
       scr=['Spirit Bible', 'Ancient Timer', 'Magic Watch']),
 draft('loong', 'Moonburst Flight', 'Primary skill',
       'Fly with Wind Rider and cast Moonburst from Moon Radiance. Moon Detonation adds +50% flight time and +150% Moonburst damage and leaves Burn zones at 5 stacks; Moonfall turns flight into a Phantom Moon barrage.',
       ['Moon Detonation', 'Moonfall', 'Overconsumption'], ['Any weapon'],
       'Both damage blessings stack on the same flight window.',
       'In Season 1 mode take Twin Shadow Moon; in Season 4 mode, Gathered Moonlight and Zenith Moon.',
       scr=['Spirit Bible', 'Ancient Timer', 'Magic Watch']),
 draft('loong', 'Star Pivot Toss', 'Secondary skill',
       'Star Toss activates Star Pivots. Phantom Stars adds pivots, leaves zones that re-activate for 3s, and stacks up to +200% damage per activation.',
       ['Phantom Stars', 'Skill Freak', 'Overconsumption'], ['Any weapon'],
       'Each toss can hit a pivot several times, and every hit stacks the bonus.',
       'In Season 1 mode take Starry Surge; in Season 4 mode, Nebula Convergence.',
       scr=['Spirit Bible', 'Double Exhilaration', 'Untold Effort']),
 draft('loong', 'Moonlit Launcher', 'Weapon',
       'Moonlit Arms gives the primary weapon +2m explosion range, and Waxing Moon raises the odds of launcher exclusive inscriptions. Clear Shadow Radiance doubles Radiance shots while flying.',
       ['Clear Shadow Radiance', 'Field Proficiency', 'Overconsumption'], ['Dragon Breath', 'Tiger Cannon', 'Shrieker', 'Fire Tower'],
       'Her talents are written for launchers.',
       'In Season 4 mode take Spirit Moon Blessing (+8% Lucky Shot per 1m explosion range); in Season 1 mode, Dark Moon Glow.',
       scr=['Hawkeye Sight', 'Bluff', 'Arms Dealer']),
]
# Community builds from the Discord launch-day talk (notes/discord-build-discussions.md). Untested, not ours.
def comm(h, n, m, t, bls, wpn, why, pri, scr=()):
    b = draft(h, n, m, t, bls, wpn, why, pri, scr)
    b.update(r='untested', src='Discord', chk='Discord launch day, Dec 8 2026')
    return b


NEW += [
 comm('loong', 'Meltpaint Crit Flight', 'Weapon',
      "Meltpaint fills its weapon skill off crits, so every crit buff speeds up the paint bursts. In flight, Cloud Catcher stacks up to +150% Lucky Shot chance and each Scattered Radiance shot deals +150% damage with an extra projectile; Clear Shadow Radiance doubles that shot's damage again. Carry Red Prime as the second gun: it also charges off crits.",
      ['Clear Shadow Radiance', 'Field Proficiency', 'Overconsumption'], ['Meltpaint', 'Red Prime'],
      'Several Discord players call Meltpaint busted on crit builds; one Loong + Meltpaint run ended at about 15B damage.',
      "Stack crit chance first, then Lucky Shot. Moonlit Arms adds +2m explosion range to the thrown magazine. Flight time is damage time here, so Moonshadow Raiment earns its slot.",
      scr=['Hawkeye Sight', 'Merciless Strike', 'Glazed Sight']),
 comm('loong', 'Wolfbrush Thunder Storm', 'Weapon',
      "Wolfbrush summons General Wolf, and Loong's explosion range buffs (Moonlit Arms, Moonflare) apply to the gun in hand. Swap to Thunder Storm for lightning arcs; Painkiller turns each elemental hit into all three elements. Marked enemies take extra damage from the Wolf.",
      ['Painkiller', 'Clear Shadow Radiance', 'Field Proficiency'], ['Wolfbrush', 'Thunder Storm'],
      'Discord: Wolfbrush is "pretty OP" with Loong\'s explosion buffs, and Thunder Storm makes it "a menace", with or without Painkiller.',
      'Players report stacking Spell Sigil Arts gives Loong a huge projectile barrage, so this plan runs Spell Sigil Arts instead of boons.',
      scr=['Arms Dealer', 'Bluff', 'Elemental Power']),
 comm('ly', 'Charged Launcher Bubbles', 'Weapon',
      'Charged shots pop Note Bubbles, so each charged launcher shot also sets off a bubble chain that String Surge boosts by +600%. Chord Volley adds charge levels and extra shots once Chord reaches 6. Fire Chord Strike on purpose: it builds Chord even when it misses, and Unending Melody gives it more uses.',
      ['Presto Rain', 'Lingering Echo', 'Field Proficiency'], ['Dragon Breath', 'Deafening Mortar'],
      'Discord: charge launchers do "absolute bullshit damage" on Lang Yao, and he plays as a weapon-and-bubble hybrid.',
      'Weak early, strong late once the bubble chain is up. The note-bubble combo caps at 900.',
      scr=['Arms Dealer', 'Bluff', 'Merciless Combo']),
]
B[:] = [b for b in B if b['n'] not in ('Firefly Charged Melody', 'Meteor Caster')]
have = {b['n'] for b in B}
B.extend(b for b in NEW if b['n'] not in have)

W = {
 'Wolfbrush Summon Army': ("Wolfbrush summons General Wolf, who marks enemies Wolfbrush hits. When its weapon skill fills, he's Enhanced for 10s: the mark applies to all summons, and every summon within 25m is Enhanced too. Yoyo's Leaf Spirits are summons, so stack every Leaf Spirit ascension.",
                           'Official: marks and the Enhanced buff cover all summons within 25m.', 'The exclusive inscription refunds energy per summon hit, so more Leaf Spirits means more Enhanced uptime.'),
 'Red Prime Soul Strike': ("Red Prime's Floating Cannon fires extra projectiles after crits. At full charge it merges into Artillery Form: shots use reserve ammo, deal AoE damage and always crit. Soul Strike copies the held weapon's base damage.",
                           'Official: Artillery Form always crits and deals AoE damage.', 'Check whether Soul Strike copies Artillery Form hits. The CritX inscription stacks +1.0x per crit (up to +3.0x).'),
 'Meltpaint Reload Bombs': ("Meltpaint's weapon skill throws the magazine to reload; it explodes into tracking paint projectiles. A bigger magazine means more projectiles, and a faster reload makes them stronger. It can be dual-wielded, but the weapon skill doesn't work during Dual-Wield.",
                            'Official: magazine size and reload speed scale the paint burst.', 'Take the -50% Reload Time inscription. Test whether the burst counts as an explosion for Ao Bai\'s ascensions.'),
}
for b in B:
    if b['n'] in W:
        b['t'], why, pri = W[b['n']]
        b['s9'] = {'why': why, 'pri': pri}; b['chk'] = 'Season 9 launch notes, Dec 8 2026'

s = d['season']
s['facts'] = [
 'Live December 8. Season 8 (Myriad Souls) ended; older seasons are still playable from the Season panel in the Ready room.',
 'Wonder Sigils is only on Nightmare and Reincarnation. Collect Sigil Arts and Cloud Scripts during the run and pair them for effects, while fighting enhanced Special enemies.',
 'Lunar Melody DLC: Lang Yao (Ensemble, Chord Strike; charged weapons and Note Bubbles) and Loong (Wind Rider flight, Star Toss; launchers and explosion range).',
 'New weapons: Firefly (charged laser ejector, dual-wield), Red Prime (sniper; Artillery Form always crits), Wolfbrush (staff; General Wolf buffs all summons), Meltpaint (SMG, dual-wield; reload throws an exploding magazine).',
 'Act 5 Ancient Emberreach opens after the Act 4 boss. Enemy and terrain damage stacks Scorch; clearing Act 5 ends the run (no more Endless Journey or Boundless Dream). Final boss: Zhulong.',
 'Fixed: the "Projectiles +1, Ammo Consumption +100%" inscription gave the wrong projectile bonus. Builds that relied on it may be weaker.',
]
s['watch'] = [
 'Discord launch day: Meltpaint on crit builds, Wolfbrush with Thunder Storm on Loong, charge launchers on Lang Yao. Both new heroes look weapon-centric.',
 'Sigil Arts and Cloud Scripts: the patch notes only point to the in-game guide. The game text export will list them.',
 "Wolfbrush on summon heroes: Yoyo's Leaf Spirits, Nona's Iron Wing, Momo's weapon skill.",
 'Lang Yao with any charge weapon: Firefly, Golden Bow, Red Prime.',
 'Loong with launchers: +2m explosion range and better launcher inscription odds.',
]
s['drafts'] = [{'n': 'Sigil Arts + Cloud Scripts combos', 'h': 'Any', 't': 'Only on Nightmare and Reincarnation. Find one Sigil Art that triggers on every hit, then stack Cloud Scripts on it. The combo list comes from the in-game guide.'}]

# --- From the 12/8 in-game text export (notes/gametext.json) ---
g = json.load(open('C:/dev/GFR Compendium/notes/gametext.json', encoding='utf-8'))
parts = {}
for k, v in g.items():
    for q in k.split('|'): parts[q] = v
cl = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x).replace('\\n', ' ')).strip()
for i in list(range(2601, 2619)) + list(range(3901, 3919)):
    n = cl(parts.get(f'talent_name_{i}', ''))
    ds = [cl(v) for q, v in parts.items() if re.fullmatch(rf'talent_desc_{i}(_\d+)?', q)]
    if n and ds:
        d['desc'][key(n)] = max(ds, key=len) + ' (Max level.)'
ASC = {
 'Presto Charged Shots': (['Chord Volley', 'Chord Rush', 'Crescendo', 'Symphonic Cadenza', 'Layered Chord', 'Gale Fingers', 'Unending Melody'], 3),
 'Rhapsody Notes': (['Power Chord', 'Piercing Note', 'Echo Surge', 'Unending Melody', 'Chord Cascade', 'Layered Chord'], 2),
 'Note Bubble Chain': (['String Surge', 'Hidden Note', 'Dynamic Rhythm', 'Rhythm Tide', 'Echo Surge', 'Gale Fingers'], 2),
 'Moonburst Flight': (['Moon Impact', 'Moonlit Ascent', 'Phantom Moon Cycle', 'Phantom Moon Gleam', 'Star Confluence', 'Moonwind Cycle'], 2),
 'Star Pivot Toss': (['Brilliant Stars', 'Moon Among Stars', 'Moonwind Cycle', 'Interwoven Radiance', 'Nebula Bane', 'Star River Mirage', 'Star Confluence'], 2),
 'Moonlit Launcher': (['Moonflare', 'Boundless Radiance', 'Refined Radiance', 'Radiant Billow', 'Cloud Catcher', 'Star Confluence', 'Moonwind Cycle'], 2),
 'Meltpaint Crit Flight': (['Boundless Radiance', 'Cloud Catcher', 'Refined Radiance', 'Star Confluence', 'Moonshadow Raiment', 'Moonwind Cycle'], 3),
 'Wolfbrush Thunder Storm': (['Moonflare', 'Boundless Radiance', 'Refined Radiance', 'Cloud Catcher', 'Star Confluence', 'Moonwind Cycle'], 2),
 'Charged Launcher Bubbles': (['String Surge', 'Chord Volley', 'Hidden Note', 'Layered Chord', 'Crescendo', 'Unending Melody'], 3),
}
# Reworks from the Discord launch-day talk.
RW = {
 'Presto Charged Shots': dict(wpn=['Firefly', 'Golden Bow', 'Dragon Breath', 'Red Prime'],
     add=' Fire Chord Strike on purpose: Discord players found it builds Chord even when it misses, and Unending Melody gives more casts.'),
 'Rhapsody Notes': dict(wpn=['Golden Bow', 'Any charged weapon (for charge speed)'],
     add=' A Discord player ran Unbidden Notes with a bow, popping bubbles to build count.'),
 'Moonlit Launcher': dict(wpn=['Dragon Breath', 'Tiger Cannon', 'Red Prime', 'Shrieker', 'Fire Tower'], src='Discord',
     add=' Discord: a launcher with her launcher talent is "stupid fun", and Red Prime "seems really good" on her (its +2m explosion inscription stacks with Moonlit Arms).'),
 'Moonburst Flight': dict(add=' Tested with both Moon Detonation and Moonfall. Primary skill cooldown is a must. It is a slow roll: the build takes a long time to scale.'),
}
for b in B:
    r = RW.get(b['n'])
    if not r: continue
    if 'wpn' in r: b['wpn'] = r['wpn']
    b['s9']['why'] += r['add']
    if r.get('src'): b.update(r='untested', src='Discord', chk='Season 9 launch notes and Discord, Dec 8 2026')
for b in B:
    if b['n'] in ASC:
        b['asc'], b['core'] = ASC[b['n']]
        b['ascnote'] = 'From the 12/8 game text. Our pick order, untested.'
        assert all(key(a) in d['desc'] for a in b['asc']), b['n']

# Season 9 plan for every build: boon Sigil Arts for its damage type plus Cloud Scripts that extend or refresh them.
SIG = json.load(open('C:/dev/GFR Compendium/notes/s9_sigils.json', encoding='utf-8'))
SA, CS = set(SIG['sigil_arts']), set(SIG['cloud_scripts'])
PLAN = {
 'Weapon': (['Weapon Sigil', 'Crit Damage Talisman', 'Level Talisman'], ['Weapon Boon', 'Boon Extension', 'Magazine Arcana']),
 'Primary skill': (['Magic Enhance', 'Mana Haste', 'Spell Refresh'], ['Primary Haste', 'Primary Enhance', 'Primary Arcana']),
 'Secondary skill': (['Spirit Enhance', 'Spirit Recovery', 'Spirit-Burn Arcana'], ['Spirit Reserve', 'Secondary Arcana', 'Boon Extension']),
 'Season skill': (['Skill Sigil', 'Inner Force Recovery', 'Meteor Sigil'], ['Spell Enhance', 'Growth Cooldown', 'Rapid Cooldown']),
 'Other': (['Skill Sigil', 'Inner Force Recovery', 'Meteor Sigil'], ['Spell Enhance', 'Growth Cooldown', 'Rapid Cooldown']),
}
SIGO = {
 'Meltpaint Crit Flight': (['Critical Sigil', 'Crit Damage Talisman', 'Weapon Sigil'], ['Weapon Boon', 'Boon Extension', 'Critical Refund']),
 'Wolfbrush Thunder Storm': (['Bullet Rain Sigil', 'Meteor Sigil', 'Spell Surge'], ['Spell Volley', 'Yin-Yang Spell', 'Spell Enhance']),
 'Moonlit Launcher': (['Bullet Rain Sigil', 'Meteor Sigil', 'Spell Surge'], ['Spell Volley', 'Yin-Yang Spell', 'Spell Enhance']),
}
EL = [('Fire', 'Fire Mastery'), ('Lightning', 'Lightning Mastery'), ('Corrosion', 'Corrosion Mastery')]
for b in B:
    if b.get('only') == 8: continue
    sa, cs = (list(x) for x in PLAN[b['m']])
    txt = b.get('t', '') + ' ' + b['n']
    el = next((m for e, m in EL if re.search(r'\b' + e + r'\b', txt)), None)
    if el: sa[2] = el; cs[2] = 'Elemental Orb'
    if b['n'] in SIGO: sa, cs = (list(x) for x in SIGO[b['n']])
    assert set(sa) <= SA and set(cs) <= CS, (sa, cs)
    line = f"Sigil Arts: {', '.join(sa)}. Cloud Scripts: {', '.join(cs)}."
    b['sig'] = [sa, cs]
    if b.get('s9'):
        b['s9']['pri'] = b['s9']['pri'].split(' Sigil Arts:')[0] + ' ' + line
    else:
        b['s9'] = {'why': 'Our pick from the Season 9 game text, untested: boon Sigil Arts for this build\'s damage type, and Cloud Scripts that extend or refresh them.', 'pri': line}
# Hover text for every picked Sigil Art and Cloud Script, from the game text (max level).
def sigtxt(entries):
    out = []
    for e in [e for e in entries if e.get('intro')]:
        i = e['intro']; t = i[max(i, key=int)]
        t = re.sub(r'\$\w+(\*0\.01)?', 'X', t).replace('\\n', ' ').replace('[', '').replace(']', '')
        out.append(re.sub(r'\s+', ' ', t).strip().rstrip('.') + '.')
    if len(out) == 1: return out[0]
    return out[0] + ' Stacking form: ' + out[1]
SEEN = set()
for b in B:
    for n in sum(b.get('sig', []), []):
        k = key(n)
        if k in SEEN: continue
        SEEN.add(k)
        src = SIG['sigil_arts'].get(n) or SIG['cloud_scripts'][n]
        t = ('Season 9 Sigil Art (level 3): ' if n in SA else 'Season 9 Cloud Script: ') + sigtxt(src)
        d['desc'][k] = t + (' Season 8 Soul Jade: ' + d['desc'][k] if k in d['desc'] else '')
d['season']['facts'].insert(2, 'The game text lists 60 Sigil Arts and 150 Cloud Scripts. Sigil Arts trigger on a cooldown; Cloud Scripts modify them by family (Spell, Boon, Fury/Rage, Yin-Yang, Freeze) or by slot position (Chain Release, Double Echo, Linked Engine). Full list: notes/season9-sigils.md in the repo.')
d['season']['watch'][1] = 'Boon Sigil Arts (Weapon Sigil, Skill Sigil, Magic Enhance, Spirit Enhance) stack to 30 and overflow into a second bonus. Boon Extension and Yin-Yang Boon make them last longer.'

# Season 9 is a new season (user, 2026-12-08): known builds (wiki or community) -> untested, since nobody has
# tested them this season; our own theory builds -> draft.
for b in B:
    b['r9'] = 'draft' if (b.get('only') == 9 and not b.get('src')) or (b['r'] == 'draft' and not b.get('src')) else 'untested'
    # Past-season ratings, oldest first. Only Season 8 for now.
    prev = b['r'] if b['r'] in ('broken', 'strong', 'ok', 'bad') else b.get('claim')
    if prev: b['prev'] = [prev]
# Season 9 ratings from the user's own play.
R9 = {'Star Pivot Toss': 'broken', 'Moonburst Flight': 'broken', 'Meltpaint Reload Bombs': 'bad'}
for b in B:
    if b['n'] in R9:
        b['r9'] = R9.pop(b['n'])
        if b['n'] in ('Star Pivot Toss',) and b.get('ascnote', '').startswith('From the 12/8'): b['ascnote'] = 'From the 12/8 game text. Pick order from our own play.'
assert not R9, R9
# Bench result (user, 2026-12-11): the weapon skill is off during Dual-Wield
for b in B:
    if b['n'] == 'Meltpaint Reload Bombs':
        b['s9']['why'] = "Tested on the bench 12/11: dud. Meltpaint's weapon skill (the magazine throw) doesn't activate during Dual-Wield, so Ao Bai can't throw two magazines."
# Season 9 view only: drop notes about replaying older seasons (user doesn't care about them, 2026-12-08).
for b in B:
    if b.get('s9'):
        b['s9']['pri'] = re.sub(r'\s*(In|in) Season [14] mode[^.]*\.', '', b['s9']['pri']).strip()
for b in B:
    if 'id' not in b:
        b['id'] = re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', (b['h'] + '-' + b['n']).lower())).strip('-')
# Gemini inscription picks (wiki names g1-g8, Template:InscriptionDesc). Only for builds where the guns matter.
GEM = {
 'Magazine share': 'Both weapons share magazine capacity. +10 stacks per second while firing, +5 on hit, each +0.75% weapon damage for 10s; max stacks = shared magazine.',
 'Element share': "Both weapons share their elemental advantages, with a chance to apply the other weapon's elemental effect.",
 'CritX share': 'Both weapons share their CritX bonus, but -50% Stability.',
 'Spores': "Plant spores on hit, one per projectile of both weapons. At 30 spores, deal extra weapon damage. Spore damage can't crit or Lucky Shot.",
 'Kill swap': "Killing an enemy with the held weapon gives the off-hand weapon's next shot +50% base damage (up to 6 shots).",
 'One shot magazine': 'Magazine fixed at 1. Reloading gives +50% total weapon damage for 5s (up to 150%). The higher-damage weapon reloads 50% faster; the lower one gets +70% Lucky Shot.',
 'Multi explosion': "Explosion range scales with ammo left in the magazine (0.8m minimum). Extra explosions = the other weapon's range / this weapon's range, rounded down.",
 'Weapon Skill share': 'Weapon skill resource cap becomes half of both caps combined. Each 5% of resource spent gives a stack of +6% Final Weapon DMG (up to +150%) for 15s.',
}
for n, t in GEM.items():
    d['desc'][key(n)] = 'Gemini inscription (both weapons need it): ' + t
CX, EL2, SP, MS, OS, MX, WS = 'CritX share', 'Element share', 'Spores', 'Magazine share', 'One shot magazine', 'Multi explosion', 'Weapon Skill share'
GEMS = {
 'Energy Blade': [CX, OS], 'Pyrodominance': [EL2], 'Smoke Grenade': [EL2], 'Support': [EL2],
 'Dual-Wield': [MS, CX], 'Unkillable Infinite Dual-Wield': [MS], 'Explosive Weapon': [MX], 'Strive to Survive': [MS],
 'Shotgun + Double Tap': [SP, CX], 'Hail of Bullets': [OS],
 'Powerful Weapon (Sniper)': [CX], 'Rapid Sniper': [CX, MS], 'Melee': [CX], 'Counterviolence Explosive': [CX, MX],
 'Low-CritX Gradual Improvement': [CX], 'Miasma Spam': [EL2], 'Drift Shard Sniper': [CX],
 'Warlike Blade': [SP], 'R10 High-RoF Tao': [SP, MS], 'Libra Warrior': [MS],
 'Sniper Soul Strike': [CX], 'Want Them All Shrieker': [CX, MX], 'Launcher Soul Strike': [MX], 'Weapon Boosting (Qi)': [OS],
 'Qi Shotgun (1-mag)': [OS], 'Red Prime Soul Strike': [CX, WS],
 'Energy Draining': [EL2], 'Fire Weapon': [EL2], 'Spiritual Flame': [EL2],
 'One-Shot (Last Star)': [OS], 'Pistol Crit': [CX], 'Weapon Weak Spot': [CX], 'Purgator Weak Spot': [CX],
 'Weapon Skill': [WS], 'Tempest Momo': [WS], 'Vigour Immolation Gunner (draft)': [OS, CX], 'Shadowbind Shotgun': [SP, CX],
 'Corrosion Staff (draft)': [EL2], 'Wolfbrush Summon Army': [WS, EL2], 'Meltpaint Reload Bombs': [MS, WS],
 'Presto Charged Shots': [CX, WS], 'Moonlit Launcher': [MX], 'Meltpaint Crit Flight': [CX, WS],
 'Wolfbrush Thunder Storm': [EL2, WS], 'Charged Launcher Bubbles': [MX],
 # Season 8 builds
 'POLE MONARCH Orb Pendant': [OS], 'Corrosion Orb Pendant': [EL2], 'Lu Wu Shield Leaf Spirits': [EL2],
 'Jellyfish Elemental Prince': [EL2], 'Golem Laser Weak Spot': [CX], 'Ember Tide': [EL2],
 'Rubber-band Soul Strike': [MX], 'Feral Hunt Tao': [MS], 'Star Ring Crit': [CX], 'Lu Wu Gunner': [MS], 'Lu Wu Weapon': [MS], 'Tempest Orb Starter': [MX],
}
for b in B:
    if b['n'] in GEMS: b['gem'] = GEMS.pop(b['n'])
assert not GEMS, GEMS
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print([b['n'] for b in B if b.get('only') == 9])
