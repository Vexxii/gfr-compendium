"""Ascension priority order + core count, and new build types."""
import json
P='C:/dev/GFR Compendium/site/builds.json'
d=json.load(open(P,encoding='utf-8'));B=d['builds']
# core = how many leading ascensions the wiki/Discord flags as priority (0 = not ranked)
CORE={0:1,1:1,2:1,3:1,4:2,5:1,6:2,7:3,8:1,9:2,10:2,11:1,12:2,13:1,14:1,15:1,16:2,17:2,18:1,19:3,20:1,21:2,22:2,23:0,24:0,
 25:1,26:2,27:1,28:1,29:2,30:1,31:2,32:3,33:1,34:1,35:2,36:2,37:2,38:2,39:1,40:1,41:1,42:2,43:1,44:1,45:2,46:1,47:1,
 48:1,49:1,50:1,51:1,52:2,53:3,54:2,55:1,56:1,57:2,58:1,59:2,60:1,61:0,62:0,63:0,64:0,65:2,66:1,67:3,68:2,69:1,70:1,
 71:0,72:0,73:1,74:1,75:1}
ORDER={
 8:['Explosion Enhancement','Sustained Fire','Mad Bomber','Overloading','Precise Explosion'],
 16:['Regen Hit 2','Iron Scud','Nova Shockwave','Gigantic Explosion'],
 18:['Eye of the Storm','Voltaic Aegis','Thunder Turbo','Storm Blast'],
 29:['Sword Shadow','Luminous Heart','Epic Swordcraft','Sword Enthusiast','Sword Defense'],
 36:['Raging Waves','Critical Cudgel','Unstoppable Phantom','Total Eradication'],
 42:['Spiritual Meteor','Blazing Rain','Accurate Crush','Unceasing Blaze'],
 45:['Card Storm','Perfect Deck','Under Control','Lucky Day','Mirror Hand','Bet It All'],
}
for i,o in ORDER.items():
    assert sorted(o)==sorted(B[i]['asc']),i
    B[i]['asc']=o
for i,b in enumerate(B): b['core']=CORE[i]
PRI={4,16,27,29,30,31,33,43,44,50,51,53,54,57,59,62,63,64,71}
SEC={1,2,5,10,15,19,20,26,28,32,38,42,45,49,52,56,60}
SEA={65,67,69,70}
OTH={3,9,12,47}
for i,b in enumerate(B):
    b['m']='Season skill' if i in SEA else 'Primary skill' if i in PRI else 'Secondary skill' if i in SEC else 'Other' if i in OTH else 'Weapon'
    b.pop('d',None)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
import collections;print(collections.Counter(b['m'] for b in B))
