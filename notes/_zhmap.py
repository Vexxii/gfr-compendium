"""Builds notes/zh_en.json: official Chinese name -> English name, from the game's own Chinese text export
(notes/lang_zh/#GF_default.xlsx, made in game with language set to Simplified Chinese > Create translation)."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import import_translation as t
rows = t.read_xlsx(os.path.join(HERE, 'lang_zh', '#GF_default.xlsx'))
out = collections.defaultdict(dict)
for r in rows:
    if len(r) < 3 or not r[0] or not r[1] or not r[2]:
        continue
    keys, en, zh = r[0], r[1].strip(), r[2].strip()
    if len(zh) > 16 or '\n' in zh:
        continue
    for k in keys.split('|'):
        m = re.match(r'([a-z0-9]+?)_name', k)
        if m or re.match(r'(sublime|talent|benediction|weapon|scroll|inscription|seasonpassive|s8ability|s8gemitem|s8specialpassive|hero)\w*name', k):
            cat = (m.group(1) if m else k.split('_')[0])
            out[zh].setdefault(en, set()).add(cat)
res = {zh: {en: sorted(c) for en, c in v.items()} for zh, v in out.items()}
json.dump(res, open(os.path.join(HERE, 'zh_en.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(res), 'names')
