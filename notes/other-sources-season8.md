# Season 8 build sources beyond Bilibili — read 2026-12-03

## Access
| Source | Result |
|---|---|
| NGA (bbs.nga.cn) | Search needs a login ("注册用户/威望大于0方可使用搜索"). No dedicated Gunfire Reborn board found. |
| Baidu Tieba (枪火重生吧) | Baidu security check (CAPTCHA), HTTP 403. Blocked. |
| Xiaoheihe | App-only; no web pages indexed. |
| TapTap | Reachable. PC forum (app 742521) has 13 posts; mobile forum (app 229870) guides are 3-4 years old. Nothing for Season 8. |
| 18183.com | Press release only (Season 8 announced for June 12). |
| Steam guides | Reachable. Few Season 8 guides; useful season-independent ones below. |
| YouTube | Reachable. Transcripts load via the "Show transcript" panel (the timedtext API returns empty). |
| Douyin | Search needs a login. |

## YouTube (Season 8)
**Rogue-Lover Kuki, GOLEM Laser guide** (w8U0hWRKuWk, Aug 7, mid-season). Same hero picks as the official 枪火补给站 guide, so probably a translation of it.
- Affix order: weapon linkage, restore Energy on kill, extra laser per 30 Max Energy.
- Top jade: Ricochet Shot.
- Xing Zhe: Primordial Unity; scrolls Bluff, Vindictive Nature, weapon-damage scrolls.
- Yoyo: Spiritual Domain plus the Photosynthesis talent (E refunds weapon skill; weapon skills in the domain restore pendant Energy).
- Lei Luo: Gradual Improvement with a sniper; Voltage Surge, Thunder Turbo; Hawkeye Sight, Preemptive Strike. GOLEM's true damage gets past the weapon damage cap.

**Rogue-Lover Kuki, Corrosion Orb guide** (Ud5WdSXCckk, Sep 15).
- Affix order: pendant damage, extra projectile, frequency (ring interval).
- Jades: Focus Regeneration first, then Energy Flow and Element Resonance.
- Crown Prince: Demon Soul Surge, then Elemental Mist; scrolls Elemental Relic, Elemental Convergence.
- Yoyo: Demon Soul Surge, then Corrosive Wither.
- Play: save Energy and throw one big orb.

**Eotidiss, "Telling you everything I know"** (khKwpJ4vsmg, Jun 24, launch pendants only).
- Pendant ranking: WIND GOD Tornado S (90% damage reduction, scales with skill damage, works on every hero) > POLE MONARCH Orb A/S (weapon runs; true damage carries into Endless; no energy worries) > LU WU Shield > GLUTTONY'S Devour (purely reactive healing, normal damage, needs investment, HP synergies only on Ao Bai and Cang Jue).
- WIND GOD quirks: Momo can enter Ink Form while a tornado; Lei Luo must leave the tornado to cast Fatal Current (3s cooldown after). Starfly still fires and Phoenix Roar's auto-cast skill still triggers in tornado form.
- Season blessings:
  - Demon Soul Surge: an easy pick for pendant-damage runs.
  - Jade Slot Expansion: weak early (the 3 extra slots stay locked until every other slot is open, so it is dead until act 3-4). Good for Endless or Boundless Dream loops.
  - Jade Inlay Master: +10 pack charge per jade inlaid, so legendary packs by act 2. Better than Jade Slot Expansion as an opener, arguably better than Demon Soul Surge.
- Jades:
  - Level Infusion: temporary weapon levels count toward level 5, which guarantees a Gemini on the next etch (early Gemini in act 1).
  - Ricochet Shot: damage passes through enemy shields.
  - Inner Force Recovery: almost always worth taking on heroes with a skill resource.
  - Mana Haste: 23% primary cooldown, 45% while the pendant is active.
  - Spirit Surge: at least +27% secondary range and targets.

**CtrlAltDel1337**: run videos only (Yoyo corrosive weapon + LU WU with Corrosive Wither, Jul 2; Lyn + Jellyfish primary build, Aug 1, "Jellyfish strong on primary skill builds"; Lei Luo crit with GOLEM "good results").

**Schizo, Lyn "Thanos snap"** (l1lu5Bo1170, Aug 27). Cold Silence tree, Chill Overflow talent, Ultimate Execution blessing, Tracker weapon, Frosty Gaze; scrolls Deflection Shield, Deadly Curse, Spirit Bible; Crippling Torment. Pendant: GOLEM Laser with Mana Reserve and Energy Storage jades for extra ults. Ultimate Gambler when solo.

## Steam guides
- **Sniper Lei Luo for R10** (3678642345, Hydro, Mar 2026, Season 7). Must: Magical Supply, Storm Blast, Voltaic Aegis, Lightning Governor, Bolt from the Blue, Lightning from Void, Super Charge. Avoid: Shadow Knight, Voltage Surge, Eye of the Storm, Fulminous Zap, Thunderbolt Converter. Snipers: Bloody Drill best (bleed spreads on crit), Golden Bow highest DPS, Goshawk highest per shot. Blessing: Gradual Improvement. Key scrolls: Hawkeye Sight, Spirit Bible, Merciless Strike, Penetration Bullet, Gold Medal, Preemptive Strike, Bluff.
- **Tao Spores** (3597993737, Nov 2025). Gemini Spores on two weapons (Rainbow or Radioactive Gauntlet + Hell or Argus shotgun); Warlike Blade first, then Selfless Dedication, Swordsman; infinite-magazine scrolls Genesis, Against the Flow, Deft Hands, Advanced Depot; Arms Dealer, Merciless Combo. A Gemini is guaranteed when etching a level-5 weapon or one with 4 inscriptions.
- **Yoyo Autotrigger** (3719496609, May 2026, Season 7 runes): Leaf Spirit hits detonate Phoenix Roar marks; Spiritual Shrine blessing; Energy Recall, Spirit Enhancement. Season 7 only (runes, Arcane Box).

## Against builds.json
- GOLEM builds use affixes [0,3,5]; the guide's order is [0,6,3] (restore Energy on kill instead of +100% first laser), with Ricochet Shot as the top jade.
- Corrosion Orb pendant-type builds use [2,3,5]; the guide agrees on 2 and 3. Its jades (Focus Regeneration, Energy Flow, Element Resonance) differ from our Element Surge / Power Boost keys.
- Lyn Frost Burial Reset uses Jellyfish; this video uses GOLEM for extra ults. Add GOLEM as the alternative.
- Sniper Lei Luo: Hydro's must-list (Storm Blast, Super Charge, Voltaic Aegis) is missing from our Powerful Weapon (Sniper) build; Hydro rates Voltage Surge and Fulminous Zap low, while the GOLEM guide and the Bilibili Thunder Tiger use them (crit and skill builds respectively).
- Season blessing: we default non-pendant builds to Jade Slot Expansion. Eotidiss says it is dead early and only good in long Endless runs, and Jade Inlay Master is the better opener. This lines up with the new R10/Endless marks.
