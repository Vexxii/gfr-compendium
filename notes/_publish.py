"""Run last of all (after _labels.py); safe to rerun. Picks the 3-5 builds per hero the Season 9 view recommends (user, 2026-12-24) and writes their tuned setups.
b['pub'] = recommended in Season 9; everything else sits behind "Show older builds". b['cut'] = season it was dropped from (validated bad).
b['s9'] may override asc / wpn / bls / core / t for the Season 9 view only; 'so' = Cloud Scripts are listed best first; 'risk' = main risk.
Setups: gfr-mod work/headless/gunplay/fulladvice.json. Script order: each script tested alone (parity_results/scripts1223). Scores on random script runs: avgluck1224."""
import json, re, sys, math, os
SITE = 'C:/dev/GFR Compendium/'; H = 'C:/dev/gfr-mod/work/headless/'
sys.path.insert(0, H); here = os.getcwd(); os.chdir(H); import textcheck as TX; os.chdir(here)
P = SITE + 'site/builds.json'; d = json.load(open(P, encoding='utf-8')); B = d['builds']; J = lambda p: json.load(open(p, encoding='utf-8'))
A = J(H + 'gunplay/fulladvice.json')['advice']; SIG = J(SITE + 'notes/s9_sigils.json')
GUN = {int(m[2]): m[1] for m in re.finditer(r'\| \*\*(.+?)\*\* \| (\d+) \|', open(SITE + 'notes/bench/weapons.md', encoding='utf-8').read())}
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|\s\d+$', '', n.lower()))
GEM = {4838: 'CritX share', 4839: 'Element share', 4841: 'Spores', 13051: 'Magazine share', 13055: 'One shot magazine', 13072: 'Multi explosion', 13094: 'Weapon Skill share'}
EXC = {4849: '+1 projectile', 4820: '+65% weapon damage against enemies under an elemental effect', 4889: '+15% total weapon damage per elemental effect triggered (up to 150%)',
       4883: 'crits have an 80% chance to summon a fire ball', 4884: 'crits have an 80% chance to summon a corrosion ball', 4891: '+10% Lucky Shot chance per projectile that hits (up to 150%)',
       4872: 'double projectiles on the next shot after hitting 2 targets', 4966: '+25% mark damage per detonation (up to 300%)', 4981: '+5% Lucky Shot chance per 10% Weapon Skill resource used',
       13061: 'Weapon Skill damage gives +10% Lucky Shot chance for 2s, stacking up to 200%',
       13032: 'a spirit that hits enemies in a line', 13062: 'extra projectiles every 25 hits', 13076: 'faster fire rate during the weapon skill', 13084: '+50% total damage to enemies hit by hero skills',
       13146: '+2m explosion range and cannon ammo refunds', 13149: '+50% Lucky Shot chance and paint that reappears'}
IDLE = {'Presto Charged Shots': ['Unending Melody'], 'Powerful Weapon (Sniper)': ['Thunderbolt Converter', 'Electric circuit'], 'Energy Draining': ['Nourishing Fire'],
        'Fire Weapon': ['Spiritual Meteor', 'Flame Resonance', 'Nourishing Fire', 'Blazing Rain'], 'Frost Burial Reset': ['Moon Chaser'], 'Rage Morph Punch': ['Soulbind'], 'Libra Warrior': ['Backfire', 'Unfathomable Ocean']}   # picks that did nothing in the sim
BULLET = 'Most of its damage comes from the Bullet Rain Sigil, so it slows down a lot without haste or cooldown scripts.'
ARGUS = "About half its damage comes from Argus's spirit inscription, which our simulator may overrate by about 30%. You need that exact inscription."
DOT = 'Most of its damage comes from elemental reactions like Miasma and Explosion, so enemies that resist elements take much longer.'
SCR = 'Needs script luck: without good scripts it is several times slower.'
# (hero, site build): None = played build, card left alone; else (setup used, main risk)
PUB = {
 ('cp', 'Smoke Grenade'): ('Smoke Grenade + Elemental Orb', DOT), ('cp', 'Painkiller'): (0, DOT),
 ('cp', 'Energy Blade'): (0, BULLET),
 ('ab', 'Explosive Weapon'): (0, DOT), ('ab', 'Dual-Wield'): ('Blood Pact Devourer', BULLET),
 ('ab', 'Unkillable Infinite Dual-Wield'): (0, BULLET),
 ('qy', 'Hail of Bullets'): (0, ARGUS), ('qy', 'Shotgun + Double Tap'): (0, ARGUS), ('qy', 'All or Nothing Leap Chain'): (0, 'You have to keep Leaping into enemies: almost all of the damage is the landing. Tap the Leap key fast, since holding a slow rhythm costs about a quarter of the damage.'),
 ('ll', 'Drift Shard Sniper'): (0, ''), ('ll', 'Powerful Weapon (Sniper)'): (0, ''), ('ll', 'Chain Lightning'): (0, 'Slower than the sniper builds unless you find All Haste or an Arcana script.'), ('ll', 'Miasma Spam'): (0, DOT),
 ('tao', 'Flower Sword Tao'): (0, 'More than half its damage is the bloom when the mark ends, so enemies must stay marked.'), ('tao', 'Fatal Bloom'): (0, 'Nearly all the damage is the bloom when the mark ends, so enemies must stay marked.'),
 ('tao', 'Feral Hunt Tao'): (0, 'Over half its damage comes from the Bullet Rain Sigil. The rest is Big Hippo, so keep its ammo up.'), ('tao', 'Swords Out'): (0, 'Slow on bosses. ' + DOT),
 ('qs', 'Libra Warrior'): (0, ARGUS), ('qs', 'Striking Punch'): (0, 'You have to stay in melee range. Keep your shield raised while you punch.'),
 ('xz', 'Red Prime Soul Strike'): (0, "Over 70% of its damage is Bloody Drill's bleed, so you need the gun."), ('xz', 'Launcher Soul Strike'): ('Rubber-band Soul Strike', BULLET),
 ('xz', 'Essence Chain'): (0, DOT), ('xz', 'Weapon Boosting (Qi)'): (0, BULLET + ' Each copy of Haste Engine I speeds it up.'),
 ('li', 'Energy Draining'): (0, ''), ('li', 'Blazing Meteor'): (0, ''), ('li', 'Spiritual Flame'): (0, ''), ('li', 'Fire Weapon'): (0, ''),
 ('zx', 'One-Shot (Last Star)'): (0, ARGUS), ('zx', 'Falling Star (Curse Stack)'): (0, 'Much slower than One-Shot in our simulator.'), ('zx', 'Twisted Fate (Cards)'): (0, 'Much slower than One-Shot in our simulator. All Haste nearly doubles its speed.'),
 ('nona', 'Strike Mode'): (0, DOT), ('nona', 'Pistol Crit'): (0, BULLET), ('nona', 'Hardwood Missile'): (0, 'Three quarters of the damage is missiles, and only All Haste speeds it up much.'), ('nona', 'Mecha Drop'): ('Mecha Drop + Suicide Device', DOT),
 ('lyn', 'Frost Burial Reset'): (0, 'You have to hit Weak Spots; our score assumes 70% of shots do.'), ('lyn', 'Lethal Line'): (0, 'You have to hit Weak Spots; our score assumes 70% of shots do.'), ('lyn', 'Weapon Weak Spot'): (0, 'Over half its damage comes from the Bullet Rain Sigil.'),
 ('momo', 'Ink Splash'): (0, SCR), ('momo', 'Drawing Come True'): (0, SCR), ('momo', 'Ink Domain + Speed'): (0, SCR),
 ('cj', 'Shadowbind Shotgun'): (0, BULLET), ('cj', 'Vigour Immolation Gunner (draft)'): (0, BULLET), ('cj', 'Rage Morph Punch'): (0, DOT),
 ('yoyo', 'Forest Spirit Swarm (draft)'): (0, 'Takes 250 summons to get its big spirits, so it starts slowly.'), ('yoyo', 'Corrosion Staff (draft)'): (0, DOT), ('yoyo', 'Leaf Essence Parasite'): (0, DOT),
 ('ly', 'Presto Charged Shots'): (0, DOT), ('ly', 'Sustained Presto Chord Engine'): (0, 'Over 80% of its damage is charged Firefly shots, so misses cost a lot.'), ('ly', 'Note Bubble Chain'): (0, 'Nearly all the damage is bubbles, so enemies must stay near them.'),
 ('loong', 'Star Pivot Toss'): None, ('loong', 'Moonburst Flight'): None, ('loong', 'Meltpaint Crit Flight'): (0, 'All of its damage is Meltpaint, and it needs crits to feed the weapon skill.'), ('loong', 'Moonlit Launcher'): (0, BULLET)}
# 12/24: game damage vs prediction in % on a 30 s boss dummy, 2-3 runs each (gfr-mod docs/parity/live-1224.md)
LIVE = {('ll', 'Drift Shard Sniper'): -6, ('ll', 'Powerful Weapon (Sniper)'): 2, ('ll', 'Chain Lightning'): -5, ('ll', 'Miasma Spam'): -7,
        ('li', 'Energy Draining'): 10, ('li', 'Blazing Meteor'): -10, ('li', 'Spiritual Flame'): -16, ('li', 'Fire Weapon'): 0,
        ('xz', 'Weapon Boosting (Qi)'): -2, ('xz', 'Launcher Soul Strike'): 3, ('xz', 'Essence Chain'): -3, ('zx', 'One-Shot (Last Star)'): 7, ('zx', 'Twisted Fate (Cards)'): 14,
        ('qy', 'Hail of Bullets'): 3, ('qy', 'Shotgun + Double Tap'): -12, ('qy', 'All or Nothing Leap Chain'): 2, ('qs', 'Libra Warrior'): -24, ('qs', 'Striking Punch'): 5, ('zx', 'Falling Star (Curse Stack)'): -19,
        ('tao', 'Flower Sword Tao'): -13, ('tao', 'Fatal Bloom'): 11, ('tao', 'Feral Hunt Tao'): 20, ('tao', 'Swords Out'): -2, ('cp', 'Energy Blade'): -8, ('cp', 'Smoke Grenade'): 0, ('cp', 'Painkiller'): -4,
        ('nona', 'Pistol Crit'): 5, ('nona', 'Strike Mode'): 9, ('nona', 'Mecha Drop'): 7, ('nona', 'Hardwood Missile'): 24, ('cj', 'Rage Morph Punch'): -7, ('cj', 'Shadowbind Shotgun'): 16, ('cj', 'Vigour Immolation Gunner (draft)'): -17,
        ('ab', 'Dual-Wield'): 2, ('ab', 'Explosive Weapon'): -16, ('ab', 'Unkillable Infinite Dual-Wield'): 14, ('ly', 'Presto Charged Shots'): -17, ('ly', 'Note Bubble Chain'): 19, ('ly', 'Sustained Presto Chord Engine'): -15,
        ('lyn', 'Weapon Weak Spot'): -5, ('lyn', 'Lethal Line'): -12, ('lyn', 'Frost Burial Reset'): -14, ('yoyo', 'Corrosion Staff (draft)'): -7, ('yoyo', 'Forest Spirit Swarm (draft)'): 1, ('yoyo', 'Leaf Essence Parasite'): -12,
        ('momo', 'Ink Splash'): 4, ('momo', 'Ink Domain + Speed'): -1, ('momo', 'Drawing Come True'): -9, ('loong', 'Moonlit Launcher'): -3, ('loong', 'Meltpaint Crit Flight'): 15, ('xz', 'Red Prime Soul Strike'): -20}
# 12/26: prediction fixed (damage cap, paint burst) and rerun (gfr-mod docs/parity/live-1226.md)
D26 = {('yoyo', 'Corrosion Staff (draft)'), ('loong', 'Meltpaint Crit Flight'), ('xz', 'Red Prime Soul Strike')}
# 12/25: rerun after the test script learned to use spare skill charges (gfr-mod docs/parity/live-1225.md)
D25 = {('qy', 'All or Nothing Leap Chain'), ('tao', 'Flower Sword Tao'), ('tao', 'Fatal Bloom'), ('tao', 'Swords Out'), ('nona', 'Strike Mode'), ('nona', 'Hardwood Missile'), ('ly', 'Note Bubble Chain'), ('ly', 'Sustained Presto Chord Engine'),
       ('lyn', 'Lethal Line'), ('lyn', 'Frost Burial Reset'), ('yoyo', 'Forest Spirit Swarm (draft)'), ('yoyo', 'Leaf Essence Parasite'), ('xz', 'Essence Chain'), ('zx', 'Falling Star (Curse Stack)'), ('qs', 'Striking Punch')}
NOTE = {('li', 'Energy Draining'): ' The off-hand gun and one ascension were re-picked after that check.'}
# tested 12/24 but the damage was too far from the prediction, or the test could not play the build: still Theoretical
OFF = {}
NOFAIR = set()   # 12/24 afternoon: the four builds here got fair runs after the bench fix (rot gun_beat)
def theorytxt(k):
    t = 'Tuned in our fight simulator, then scored on random script runs (12/24). '
    if k in OFF: return t + 'In game on a boss dummy it dealt %s, so treat it as theoretical.' % OFF[k]
    return t + ('Our in-game test could not play it properly (the gun barely fired), so its damage is not confirmed.' if k in NOFAIR else 'Not tested in game.')
def livetxt(k):
    p = LIVE[k]; date = '12/26' if k in D26 else '12/25' if k in D25 else '12/23' if k[0] == 'li' or (k[0] == 'll' and k[1] != 'Miasma Spam') else '12/24'
    r = 'the game matched the prediction.' if abs(p) < 1 else 'the game dealt %d%% %s damage than predicted.' % (abs(p), 'more' if p > 0 else 'less')
    return 'Tuned in our fight simulator, then checked in game on a boss dummy (%s): ' % date + r + NOTE.get(k, '')
CUT = {('ab', 'Meltpaint Reload Bombs'): 'Season 9'}
RENAME = {('xz', 'Red Prime Soul Strike'): 'Bloody Drill Soul Strike'}
TEXT = {('tao', 'Flower Sword Tao'): 'Fatal Bloom marks enemies, and every mark sends out flying swords. Thorny Bloom adds the sword hits back into the burst when the mark ends. Keep shooting: spent ammo builds Blade Heart.',
        ('tao', 'Feral Hunt Tao'): 'Pure gun build: Warlike Blade adds fire rate and refunds ammo, and the flying swords raise weapon damage and Lucky Shot chance.',
        ('xz', 'Red Prime Soul Strike'): "Soul Strike copies the held weapon's base damage, and Bloody Drill stacks bleed on top. It beat Red Prime in the same build.",
        ('xz', 'Essence Chain'): 'Essence Chain hits harder on every repeat, and each enemy it touches raises skill damage. The staff keeps elemental effects on them.'}
SCROLLS = {('tao', 'Flower Sword Tao'): ['Spirit Bible', 'Deadly Curse', 'Skill Booster', 'Double Exhilaration'], ('tao', 'Feral Hunt Tao'): ['Advanced Depot', 'Deadly Curse', 'Arms Dealer']}   # not ranked: picked from their text
# Season 9 versions of builds the site only had for Season 8
for k in (('tao', 'Flower Sword Tao'), ('tao', 'Feral Hunt Tao')):
    if not any((b['h'], b['n']) == k and b.get('only') == 9 for b in B):
        o = next(b for b in B if (b['h'], b['n']) == k)
        B.append({'h': k[0], 'n': k[1], 'm': o['m'], 'r': 'draft', 'asc': [], 'wpn': [], 'scr': [], 'bls': [], 't': TEXT[k], 'only': 9, 'id': o['id'] + '-s9', 'chk': '', 'r9': 'theory', 'ev': 'theory'})
def sigtxt(entries):   # same text as _season9.py
    out = []
    for e in [e for e in entries if e.get('intro')]:
        i = e['intro']; t = re.sub(r'\$\w+(\*0\.01)?', 'X', i[max(i, key=int)]).replace('\\n', ' ').replace('[', '').replace(']', ''); out.append(re.sub(r'\s+', ' ', t).strip().rstrip('.') + '.')
    return out[0] if len(out) == 1 else out[0] + ' Stacking form: ' + out[1]
BY = {(b['h'], b.get('n0', b['n'])): b for b in B if b.get('only') != 8}
for b in B: b.pop('pub', None); b.pop('cut', None); b.pop('rk', None)
AV = {c: J(H + 'parity_results/avgluck1224/%s.json' % c) for c in {k[0] for k in PUB}}
for k, s in CUT.items(): BY[k]['cut'] = s
for k, v in PUB.items():
    b = BY[k]; b['pub'] = 1
    b['rk'] = round(AV[k[0]][(v and v[0]) or k[1]]['avg'] / min(x['avg'] for x in AV[k[0]].values()), 2)   # sort order inside a hero only, never shown
    if v is None: continue
    src, risk = v; src = src or k[1]; L = A[k[0]][src]['L']; c = k[0]; Q = J(H + 'parity_results/scripts1223/%s.json' % c)[src]
    idle = {key(x) for x in IDLE.get(k[1], [])}; asc = []
    for i, l in L['asc']:
        n, t = TX.text('asc', i, l)
        if key(n) in idle: continue
        asc.append(n)
        if key(n) not in d['desc']: d['desc'][key(n)] = 'Level %d: ' % l + t
    bn, bt = TX.text('bless', L['blessing'])
    if key(bn) not in d['desc']: d['desc'][key(bn)] = 'Season 9 blessing: ' + bt
    gain = sorted(((math.log(Q['none'] / x), int(i)) for i, x in Q.items() if i not in ('none', 'ideal')), reverse=True)
    cs = [TX.text('script', i)[0] for g, i in gain if g > .04][:7]
    if len(cs) < 3: cs = [TX.text('script', i)[0] for g, i in gain[:3]]
    sa = [TX.text('sigil', i, l)[0] for i, l in L['sigils']]; g1, g2 = GUN[L['weapon']], GUN[L['weapon2']]; gm, ex = L['inscriptions'][:2]
    if k in TEXT and b.get('only') == 9: b['t'] = TEXT[k]
    if k in RENAME: b['n0'], b['n'] = k[1], RENAME[k]
    why = livetxt(k) if b['ev'] == 'checked' else theorytxt(k)
    rest = [x for x in ([] if b.get('only') == 9 and not b['bls'] else b['bls']) if key(x) != key(bn)]
    b['sig'] = [sa, cs]; b['gem'] = [GEM[gm]]
    pri = f"Guns: {g1} main, {g2} off-hand. Exclusive inscription to look for on {g1}: {EXC[ex]}."
    if k == ('li', 'Energy Draining'): pri += ' The Advanced Depot scroll matters: it keeps the magazine from emptying.'
    b['s9'] = {'why': why, 'pri': pri + ' Keep the sigils in the order listed: some act on their neighbours. Sigil Arts: ' + ', '.join(sa) + '. Cloud Scripts: ' + ', '.join(cs) + '.', 'so': 1, 'core': 0,
               'asc': asc, 'wpn': [g1, g2 + ' (off-hand)'], 'bls': [bn + ' (must)'] + [re.sub(r'\s*\((must|Reinc)[^)]*\)', '', x) for x in rest]}
    if risk: b['s9']['risk'] = risk
    if k in SCROLLS: b['scr'] = SCROLLS[k]
    if k in TEXT and b.get('only') != 9: b['s9']['t'] = TEXT[k]      # keep the Season 8 card's text
    if b['ev'] == 'theory': b['chk'] = 'Simulated Dec 24 2026'
    for n in sa + cs:
        if key(n) not in d['desc'] or 'Season 9' not in d['desc'][key(n)]:
            t = ('Season 9 Sigil Art (level 3): ' if n in sa else 'Season 9 Cloud Script: ') + sigtxt(SIG['sigil_arts'].get(n) or SIG['cloud_scripts'][n])
            d['desc'][key(n)] = t + (' Season 8 Soul Jade: ' + d['desc'][key(n)] if key(n) in d['desc'] else '')
d['updated'] = d['updated'] if '--date' not in sys.argv else sys.argv[sys.argv.index('--date') + 1]
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
n = {}
for b in B: n[b['h']] = n.get(b['h'], 0) + bool(b.get('pub'))
print('published', sum(n.values()), n)
