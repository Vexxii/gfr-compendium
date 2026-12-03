"""Loads official Season 8 pendant, affix, Soul Jade and Soul Seal text from the game's own export into site/builds.json."""
import json, re, collections
R = 'C:/dev/GFR Compendium/'
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))


def clean(s):
    s = s.replace('\\n', ' ').replace('\n', ' ')
    s = re.sub(r'<link=""\d""><u>(.*?)</u></link>', r'\1', s)
    s = re.sub(r'<sprite name=icon_energy_S6>\s*', '', s)
    s = re.sub(r'<sprite name=[^>]+>', '', s)
    s = re.sub(r'</?(link|u|b|i|color|size)\b[^>]*>', '', s)
    return re.sub(r'\s+', ' ', s).strip()


TYPE = {'img_weapon': 'weapon', 'img_mainskill': 'prim', 'img_minorskill': 'sec', 'img_ThirdskillDMG': 'pend', 'img_relic': 'luck'}

# Pendant base skill (level 3 text) by seasonpassive id.
base_id = {'LU WU Shield': '51901', 'WIND GOD Tornado': '51902', "GLUTTONY'S Devour": '51905', 'POLE MONARCH Orb': '51907',
           'YORUHIME-MARU Jellyfish': '51908', 'GOLEM Laser': '51909', 'ABYSSAL SERPENT Phantom': '51953',
           'ICHTHYOSAURUS Corrosion Orb': '51954', 'Lucky Dragon Qian': '51955'}
base = {}
for k, v in t.items():
    for part in k.split('|'):
        m = re.match(r'seasonpassive_desc_4008_(\d+)_3$', part)
        if m:
            for n, i in base_id.items():
                if i == m.group(1):
                    base[n] = clean(v)

# Affixes and jades: name + level-3 (or highest) intro.
name, intro = {}, collections.defaultdict(dict)
for k, v in t.items():
    for part in k.split('|'):
        m = re.match(r's8ability_name_(\d+)$', part)
        if m: name[m.group(1)] = v
        m = re.match(r's8ability_intro_(\d+)_(\d+)$', part)
        if m: intro[m.group(1)][int(m.group(2))] = v
DRAGON = {'51836', '51837', '51838', '51839', '51840', '51841', '51842'}
ORB = {'51843', '51844', '51847', '51848', '51849', '51850'}
aff = collections.defaultdict(list)
jade_desc = {}
for i, lv in intro.items():
    txt = lv[max(lv)]
    n = name.get(i, '')
    m = re.search(r'<sprite name=(img_\w+)>', txt)
    typ = TYPE.get(m.group(1), 'any') if m else 'any'
    owner = None
    if n.endswith(' Affix'): owner = n[:-6]
    elif n == 'YORUHIME-MARU Jellyfish': owner = n
    elif i in DRAGON: owner = 'Lucky Dragon Qian'
    elif i in ORB: owner = 'ICHTHYOSAURUS Corrosion Orb'
    if owner:
        aff[owner].append({'t': typ, 'x': clean(txt)})
    elif n:
        jade_desc[n] = clean(txt)

TN = {'weapon': 'Weapon', 'prim': 'Primary skill', 'sec': 'Secondary skill', 'pend': 'Pendant damage', 'luck': 'Loot', 'any': 'Any build'}
old = {p['n']: p for p in d['s8']['pend']}
REN = {'Pole Monarch Orb': 'POLE MONARCH Orb', 'Gluttony': "GLUTTONY'S Devour", 'Lu Wu (shield)': 'LU WU Shield'}
order = ['POLE MONARCH Orb', 'WIND GOD Tornado', "GLUTTONY'S Devour", 'LU WU Shield', 'GOLEM Laser', 'YORUHIME-MARU Jellyfish',
         'ICHTHYOSAURUS Corrosion Orb', 'ABYSSAL SERPENT Phantom', 'Lucky Dragon Qian']
when = {'POLE MONARCH Orb': 'Launch', 'WIND GOD Tornado': 'Launch', "GLUTTONY'S Devour": 'Launch', 'LU WU Shield': 'Launch',
        'GOLEM Laser': 'Added 7/30', 'YORUHIME-MARU Jellyfish': 'Added 7/30', 'ICHTHYOSAURUS Corrosion Orb': 'Added 9/10',
        'ABYSSAL SERPENT Phantom': 'Added 9/10', 'Lucky Dragon Qian': 'Added 10/30'}
inv = {v: k for k, v in REN.items()}
newp = []
for n in order:
    o = old.get(n) or old.get(inv.get(n, ''), {})
    say = o.get('t', '')
    say = re.sub(r'^(Launch pendant|Launch-era|Added [\d/]+)[^.]*\.\s*', '', say)
    say = re.sub(r'^Official: [^.]*\.\s*', '', say)
    newp.append({'n': n, 'o': 1, 'when': when[n], 'base': base.get(n, ''), 'aff': sorted(aff.get(n, []), key=lambda a: list(TN).index(a['t'])),
                 't': ('Players: ' + say.replace('Players: ', '')) if say else ''})
d['s8']['pend'] = newp
d['s8']['tn'] = TN


def ren(s):
    for a, b in [('Pole Monarch Orb', 'POLE MONARCH Orb'), ('Lu Wu (shield)', 'LU WU Shield')]:
        s = s.replace(a, b)
    return s


for b in d['builds']:
    s = b.get('s8')
    if not s: continue
    for f in ('pend', 'alt'):
        if s.get(f): s[f] = REN.get(s[f], s[f])
    for f in ('why', 'pri'):
        s[f] = ren(s[f])
    b['t'] = ren(b['t']); b['n'] = ren(b['n'])
    if 'Blood Pact' in b['t'] + s['pri']:
        s['pri'] = s['pri'].replace('then add Blood Pact', 'then add the Blood Pact Soul Jade')

seal_names = {'52701': 'Initial', '52702': 'Tempered', '52703': 'Overdraft', '52704': 'Artisan', '52705': 'Fortune'}
seals = []
for i, n in seal_names.items():
    k = next((k for k in t if f's8specialpassive_desc_{i}' in k.split('|')), None)
    if k and i != '52701':
        seals.append([n, clean(t[k])])
d['s8']['seals'] = seals
d['s8']['jadedesc'] = jade_desc
d['s8']['jades'] = sorted(jade_desc)
for n, x in jade_desc.items():
    d['desc'][re.sub(r'[^a-z]', '', n.lower())] = x
d['s8']['how'] = ("From the game's own text export: each Soul Pendant casts a boss skill using its own Energy, and its affixes each feed one build type "
                  "(weapon, primary skill, secondary skill or pendant damage). Soul Jades are bought from the Soul Pendant Merchant with Soul Sand. "
                  "Pendant and jade text below is official; which pendant suits which build is still our analysis, not tested in game.")
d['s8']['gap'] = "Still untested: real damage numbers and which pairings actually win at Reincarnation 10. Player verdicts are marked 'Players'."
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({p['n']: (len(p['aff']), bool(p['base'])) for p in newp}, len(jade_desc))
