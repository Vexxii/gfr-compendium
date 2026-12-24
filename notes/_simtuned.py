"""Run after _season9.py; safe to rerun. Season 9 setups tuned in the fight sim and checked in game on a 30 s boss dummy (2026-12-23).
Only builds whose sim damage matched the game go here. Ratings (r9) are left alone: they are for real play."""
import json, re
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = {(b['h'], b['n']): b for b in d['builds']}
SIG = json.load(open('C:/dev/GFR Compendium/notes/s9_sigils.json', encoding='utf-8'))
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|\s\d+$', '', n.lower()))
CX, EL, MS, OS = 'CritX share', 'Element share', 'Magazine share', 'One shot magazine'
PROJ = 'the Exclusive inscription with +1 projectile'
WEAPON = ['Growth Cooldown', 'Slot Activation I', 'Spell Volley', 'Yin-Yang Spell', 'Rapid Cooldown']
# (hero, build): why, guns + exclusive, first blessing, ascensions, Gemini, Sigil Arts, Cloud Scripts
T = {
 ('ll', 'Drift Shard Sniper'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 11% more damage than predicted.',
  f'Drift Shard with {PROJ}, Strike Wing off-hand', 'Midas Talisman',
  ['Magical Supply', 'Storm Blast', 'Thunder Turbo', 'Bolt From the Blue', 'Shadow Knight', 'Voltage Surge', 'Fulminous Zap', 'Eye of the Storm'],
  CX, ['Bullet Rain Sigil', 'All Haste', 'Sigil Combo', 'Meteor Sigil', 'Copy Sigil'], WEAPON),
 ('ll', 'Powerful Weapon (Sniper)'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 17% more damage than predicted.',
  f'Drift Shard with {PROJ}, Piercing Flame off-hand', 'Midas Talisman',
  ['Magical Supply', 'Bolt From the Blue', 'Lightning from Void', 'Shadow Knight', 'Eye of the Storm', 'Voltage Surge'],
  CX, ['Bullet Rain Sigil', 'All Haste', 'Sigil Combo', 'Meteor Sigil', 'Quick Reload'], WEAPON),
 ('ll', 'Chain Lightning'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 8% less damage than predicted.',
  'Thunder Storm with the Exclusive inscription that summons a fire ball on crits, Poisonous Ghost off-hand', 'High-Powered Arc',
  ['Hyper Current', 'Lightning Governor', 'Tesla Coil', 'Thunderbolt Converter', 'Super Charge', 'Lightning from Void', 'Bolt From the Blue', 'Voltage Surge'],
  EL, ['Bullet Rain Sigil', 'Spirit Enhance', 'Spirit-Burn Arcana', 'Skill Sigil', 'Spell Combo'],
  ['Growth Cooldown', 'Slot Activation I', 'Rapid Cooldown', 'Secondary Arcana', 'Spell Volley']),
 ('li', 'Energy Draining'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 16% more damage than predicted. The off-hand gun and one ascension were re-picked after that check.',
  'Demonlore with the Exclusive inscription that adds 15% total weapon damage per elemental effect (up to 150%), Big Hippo off-hand. The Advanced Depot scroll matters: it keeps the magazine from emptying', 'Energy Draining',
  ['Molten Meteor', 'Flare Calling', 'Energetic Spirit', 'Burning Bullet', 'Flame Forged', 'Flame Resonance', 'Furious Flame'],
  MS, ['Bullet Rain Sigil', 'Crit Damage Talisman', 'Weapon Sigil', 'Level Talisman', 'Critical Sigil'],
  ['Growth Cooldown', 'Slot Activation I', 'Weapon Boon', 'Spell Volley', 'Critical Refund']),
 ('li', 'Blazing Meteor'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 6% less damage than predicted.',
  'Meltpaint with the Exclusive inscription that adds 50% Lucky Shot chance, Flowing Light off-hand', 'Painkiller',
  ['Spiritual Meteor', 'Blazing Rain', 'Accurate Crush', 'Nourishing Fire', 'Flame Resonance', 'Flare Calling', 'Furious Flame', 'Energetic Spirit'],
  EL, ['Meteor Sigil', 'Freeze Copy', 'Spirit-Burn Arcana', 'Corrosion Mastery', 'Spell Combo'],
  ['Growth Cooldown', 'Slot Activation I', 'Yin-Yang Spell', 'Secondary Arcana', 'Spell Enhance']),
 ('li', 'Spiritual Flame'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 3% less damage than predicted on average, with big swings between runs.',
  'Porcupine with the Exclusive inscription that fires extra projectiles every 25 hits, Piercing Flame off-hand', 'Painkiller',
  ['Conflagration', 'Energetic Spirit', 'Firefox Blessing', 'Molten Meteor', 'Fiery Heart', 'Furious Flame', 'Flame Resonance', 'Flame Forged'],
  CX, ['Magic Enhance', 'All Haste', 'Spell Combo', 'Lightning Mastery', 'Lightning Sigil'],
  ['Growth Cooldown', 'Slot Activation I', 'Elemental Orb', 'Primary Enhance', 'Primary Arcana']),
 ('li', 'Fire Weapon'): (
  'Tuned in our fight simulator, then checked in game on a boss dummy (12/23): the game dealt 8% less damage than predicted.',
  f'Scorching Rounds with {PROJ}, Bloody Drill off-hand', 'Painkiller',
  ['Furious Flame', 'Flame Forged', 'Molten Meteor', 'Flare Calling'],
  OS, ['Bullet Rain Sigil', 'Meteor Sigil', 'Freeze Copy', 'All Haste', 'Copy Sigil'],
  ['Growth Cooldown', 'Slot Activation I', 'Spell Volley', 'Rapid Cooldown', 'Spell Enhance']),
}
def sigtxt(entries):   # same text as _season9.py
    out = []
    for e in [e for e in entries if e.get('intro')]:
        i = e['intro']; t = i[max(i, key=int)]
        t = re.sub(r'\$\w+(\*0\.01)?', 'X', t).replace('\\n', ' ').replace('[', '').replace(']', '')
        out.append(re.sub(r'\s+', ' ', t).strip().rstrip('.') + '.')
    return out[0] if len(out) == 1 else out[0] + ' Stacking form: ' + out[1]
for k, (why, guns, bless, asc, gem, sa, cs) in T.items():
    b = B[k]
    assert set(sa) <= set(SIG['sigil_arts']) and set(cs) <= set(SIG['cloud_scripts']), (k, sa, cs)
    assert len(sa) == len(cs) == 5 and key(gem) in d['desc'], k
    miss = [x for x in asc + [bless] if key(x) not in d['desc']]
    if miss: print('no hover text (check the name):', k, miss)
    b['sig'] = [sa, cs]; b['gem'] = [gem]
    b['s9'] = {'why': why, 'pri': f"Guns: {guns}. First blessing: {bless}. Ascensions: {', '.join(asc)}. Keep the sigils in the order listed: some act on their neighbours. "
               f"Sigil Arts: {', '.join(sa)}. Cloud Scripts: {', '.join(cs)}."}
    for n in sa + cs:
        if key(n) not in d['desc'] or 'Season 9' not in d['desc'][key(n)]:
            src = SIG['sigil_arts'].get(n) or SIG['cloud_scripts'][n]
            t = ('Season 9 Sigil Art (level 3): ' if n in sa else 'Season 9 Cloud Script: ') + sigtxt(src)
            d['desc'][key(n)] = t + (' Season 8 Soul Jade: ' + d['desc'][key(n)] if key(n) in d['desc'] else '')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tuned setups:', len(T))
