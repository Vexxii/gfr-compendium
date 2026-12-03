"""Re-links each build to a Season 8 pendant from the Discord evidence only.
Rules: Monarch = hits that reach the damage cap. Wind God = secondary-skill spam (secondary affix).
Corrosion = builds that live on Decay / element fusions. Dragon = luck and scroll builds."""
import json
P='C:/dev/GFR Compendium/site/builds.json'
d=json.load(open(P,encoding='utf-8'));B=d['builds']
M,W,C,G='Monarch Orb','Wind God','Corrosion Orb','Dragon (Lucky Dragon Qian)'
WHY={
 'mw':'Big single weapon hits reach the damage cap, and Monarch Orb turns the overflow into true damage.',
 'ms':'The skill lands huge hits that pass the damage cap, so Monarch Orb has overflow to store.',
 'mp':'A single-target precision build. Monarch Orb for damage; Discord says Corrosion Orb or Wind God can add crowd control on precision heroes.',
 'w':'Spams the secondary skill, which is exactly how Wind God was used (with the secondary-skill affix) in the 933M Lei Luo run.',
 'c':'Damage depends on Decay and element fusions. Corrosion Orb acts like a second Smoke Grenade, spreading Decay so Fire (Combustion) and Lightning (Miasma) fusions fire everywhere.',
 'g':'Luck and scroll build. The Dragon pendant turns luck into extra scrolls, and Discord pairs it with Zi Xiao.',
 'd':'Defense is your build; Monarch Orb just shortens fights.',
}
# i: (pendant, alt, why-key, evidence)  evidence: D = Discord says so directly, I = inferred from the rules above
A={0:(M,C,'mw','I'),1:(C,M,'c','I'),2:(C,W,'c','D'),3:(C,None,'c','I'),4:(C,M,'c','I'),5:(C,W,'c','I'),
 6:(M,None,'mw','I'),7:(M,None,'mw','I'),8:(M,None,'mw','I'),9:(M,None,'d','I'),10:(M,W,'ms','I'),11:(M,None,'mw','I'),
 12:(M,None,'d','I'),13:(M,None,'mw','I'),14:(M,None,'mw','I'),15:(W,M,'w','I'),16:(M,None,'ms','I'),
 17:(M,C,'mp','I'),18:(M,C,'mp','I'),19:(W,M,'w','I'),20:(W,M,'w','D'),21:(M,None,'mw','I'),22:(M,None,'mw','I'),
 23:(M,None,'mw','I'),24:(C,M,'c','I'),25:(M,C,'mp','I'),26:(M,W,'mw','I'),27:(M,None,'ms','I'),28:(W,M,'w','I'),
 29:(M,None,'ms','I'),30:(M,C,'ms','I'),31:(M,None,'ms','I'),32:(W,M,'w','I'),33:(M,None,'ms','I'),34:(M,None,'mw','I'),
 35:(M,None,'mw','D'),36:(M,None,'mw','D'),37:(M,None,'mw','D'),38:(W,M,'w','I'),39:(M,G,'mw','D'),
 40:(M,C,'mw','I'),41:(C,M,'c','I'),42:(W,C,'w','I'),43:(C,M,'c','I'),44:(M,G,'ms','I'),45:(W,G,'w','I'),
 46:(M,None,'mw','I'),47:(G,None,'g','D'),48:(M,None,'mw','I'),49:(W,M,'w','I'),50:(M,None,'ms','I'),51:(M,None,'ms','I'),
 52:(M,W,'ms','I'),53:(M,None,'ms','I'),54:(M,None,'ms','I'),55:(M,C,'mp','I'),56:(W,M,'w','I'),57:(M,None,'ms','I'),
 58:(M,None,'mw','I'),59:(M,None,'ms','I'),60:(W,M,'w','I'),61:(M,None,'mw','I'),62:(M,None,'ms','I'),
 63:(C,None,'c','I'),64:(C,M,'c','I'),65:(M,None,'mw','D'),66:(M,G,'mw','D'),67:(W,None,'w','D'),68:(M,C,'mp','I'),
 69:(C,None,'c','D'),70:(G,None,'g','D'),71:(M,None,'ms','I'),72:(M,None,'mw','I'),73:(M,C,'mp','I'),74:(M,None,'mw','I'),75:(M,C,'mp','I')}
# extra notes where the rule needs a word of explanation
NOTE={44:"Falling Star is the primary skill, so Wind God's secondary affix doesn't feed it. Dragon is the alternative: Zi Xiao's 'chance to' ascensions scale with scroll count.",
 10:'The grenade is the secondary skill, but stacked grenade hits go far past the cap, so Monarch Orb gains more than Wind God would.',
 52:'The grenade loop is "functionally infinite" damage, so the cap is the limit and Monarch Orb stores the rest.',
 4:'Freeze hits are small and never reach the cap, so Monarch Orb would rarely charge.',
 43:'Spiritual Flame fires many small fireballs that never reach the cap. On Decayed targets each one can trigger Combustion.',
 64:'Spirits are Corrosion shooters making many small hits. Low confidence: the build is still a draft.',
 41:'Fire hits on Decayed enemies trigger Combustion, so a second Decay source multiplies the build.',
 24:'Miasma needs Shock + Decay; the pendant supplies the Decay without a Corrosion weapon.'}
OLD={'weapon','sec','elem','prim','luck','def'}
import importlib.util
spec=importlib.util.spec_from_file_location('aug','C:/dev/GFR Compendium/notes/_augment.py')
src=open('C:/dev/GFR Compendium/notes/_augment.py',encoding='utf-8').read()
ns={};exec(src.split('def arche')[0].split("d = json.load")[0]+src[src.index('A = {'):src.index('def arche')],ns)
ARCH,OVR=ns['A'],ns['OVR']
ARCH['prim']['pri']='Front-load big skill hits and cooldown resets. Hits past the damage cap charge the orb.'
for i,b in enumerate(B):
    p,alt,k,ev=A[i]
    a='def' if k=='d' else 'luck' if p==G else 'sec' if p==W else 'elem' if p==C else ('weapon' if b['m']=='Weapon' else 'prim')
    s=dict(ARCH[a]);s['type']=a;s['pend']=p
    s.update({x:y for x,y in OVR.get(i,{}).items() if x!='pend'})
    s['alt']=alt;s['why']=WHY[k]+(' '+NOTE[i] if i in NOTE else '');s['ev']=ev
    b['s8']=s
d['s8']['pend'][2]['t']+=' Its Decay also sets up fusions: Fire makes Combustion and Lightning makes Miasma.'
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
import collections;print(collections.Counter(b['s8']['pend'] for b in B))
