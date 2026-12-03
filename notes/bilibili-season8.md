# Season 8 (妖魂万象) builds on Bilibili — leads, read 2026-12-03

Not yet in builds.json. Chinese item names still need mapping to official English (see "Blocker").

## How to read Bilibili without logging in
- Search API works from the browser pane (on a bilibili.com page): `api.bilibili.com/x/web-interface/search/type?search_type=video&order=click|pubdate&keyword=...`
- Video info and description: `x/web-interface/view?bvid=`. Comments: `x/v2/reply?type=1&oid=<aid>&sort=1`.
- Subtitles need a login. Instead, open the video page, move the `<video>` element to fill the viewport and seek with `currentTime`, then take screenshots. 360p is enough to read the build-sheet slides.
- Covers are only 331×207, too small to read.

## Terms
- 魂坠 = Soul Pendant
- 魂玉 = Soul Jade
- 灵佑 = Blessing
- 觉醒 = Ascension
- 密卷 / 秘卷 = Scroll
- 轮回10 = Reincarnation 10
- bd思路 = build sheet
- 通脉 = Endless-mode layer count
- 稻草 = Scarecrow (damage-test dummy)
- 时停 = time stop
- 野排 = random matchmaking

## Hero nicknames
Checked against hero kits in notes/heroes.

| Nickname | Hero |
|---|---|
| 太子 / 猫 | Crown Prince |
| 狗 | Ao Bai |
| 鸟 | Qing Yan |
| 虎 / 雷落 | Lei Luo |
| 兔 | Tao |
| 龟 | Qian Sui (Aspis, slam, tsunami) |
| 猫头鹰 | Zi Xiao (cards) |
| 狐狸 | Li (Firefox) |
| 猴 | Xing Zhe (破魂 = Soul Strike) |
| 小玖 | Nona |
| 狮子 / 苍玦 | Cang Jue |
| 鹿 / 呦呦 | Yoyo |
| 墨咻 | probably Momo (unconfirmed) |
| 松鼠 | probably Lyn (unconfirmed) |

## Pendant names

| Chinese | Pendant |
|---|---|
| 风神龙卷 | WIND GOD Tornado |
| 妖王法球 / 极地妖王 | POLE MONARCH Orb |
| 吞天之噬 | GLUTTONY'S Devour |
| 陆吾护盾 | LU WU Shield |
| 连城激光 | GOLEM Laser |
| 水母 | YORUHIME-MARU Jellyfish |
| 鱼龙毒球 | ICHTHYOSAURUS Corrosion Orb |
| 好运钱龙 | Lucky Dragon Qian |

Other terms:
- 金爵 seems to be the gold-tier season talents.
- 魔法激荡 is a jade added at mid-season; probably Arcane Surge (to verify).

## Strongest leads (views, creator, BV id)

**Tao**
- **Flying-sword Tao** (飞剑兔), POLE MONARCH Orb.
  - Sources: BV1R8gV6xETq, BV1wNec6bESA (5.3k views, "most violent build of late season", 24 trillion damage on the Endless boss), BV1B7Jc6EEsR.
  - Each Orb triggers the sword talent and summons up to 22 flying swords (30 with Sword Mastery 剑术精研).
  - With a 90-Energy cap: about 33.26 billion damage per second.
  - Needs the Deep Awakening start (深度觉醒). Weak in stages 1-2, slow to start, bad in random matchmaking.
  - The mid-season jade 魔法激荡 made it viable.
- **Feral Hunt Tao** (魔丸狂猎兔), BV1BfjA67Ewx (11k views, "the only true god of the season", 2.8 trillion on the Scarecrow). Build sheet read from the video frames:
  - Start: Deep Awakening; first blessing 飞花之棘.
  - Later blessings: Sword Mastery 剑术精研, 以暴制暴, 融会贯通.
  - Scrolls (damage): 绝地反击, 福无双至, 强化元素弹匣.
  - Scrolls (cooldown): 怀表 Pocket Watch, 沙漏 Hourglass, 强化亦正亦邪.
  - Weapons: 狂猎 Wild Hunt late game, or 大河马 Big Hippo. Early game, take anything.
  - The video also has an ascension tier sheet (tiers 1, 2, 3).
- **Orb Tao rapid fire**, BV1o9NJ6vERr: POLE MONARCH Orb as a better LU WU Shield, with Rapidfire Upgrade jades giving +540% to +800% fire rate. Needs Immortal-type enemies to start.
- **Scalpel Tao** for comparison, from BV1R8gV6xETq: 7.17 billion per second without jades, 24.62 billion with a 120 Energy cap and 3 gold Rapidfire jades.

**Xing Zhe**
- **Auto Soul Strike** with POLE MONARCH Orb (自动破魂猴): BV1ym8Y65E87 (1 trillion on the Scarecrow) and BV1EnJx6WE9e.
  - 12.6 billion per second at a 90-Energy cap.
  - A co-developer's comment: open with Deep Awakening, not 抱元守一. 触类旁通 at level 3 is about 5× level 2.

**Lei Luo**
- **Thunder skill build** (惊雷虎): BV1ngu26sExE (16.7k views, called "T0 skill build", "simple and easy to complete") and BV1NHJF6oEWg. Boosted by the mid-season jade.

**Qian Sui**
- **Tornado slam** (龙卷猛撞龟), WIND GOD Tornado: BV1dVTr6FEE7, BV1EgyZzoEyu (called "this season's strongest skill build").
  - The creator's correction in a comment: swap affix picks 2 and 3; swap the Drain Shot and Mana Charge jade positions; Mana Infusion can be replaced by Energy Storage.

**Zi Xiao**
- **Auto cards** (妖王自动发牌猫头鹰), POLE MONARCH Orb: BV1wxHd6JEBb.
  - Jades listed in the description: gold Fire Conversion ×1, Level Infusion ×1, CritX ×2-3, Lucky Shot ×1, Rapidfire ×1 (optional), Spirit Charge, Energy Flow.
  - Energy and element jades should be gold.

**Yoyo**
- **Farming build** (种菜鹿), Lucky Dragon Qian: BV15S1Gz4Ekr.
  - Starts with the Overdraft seal and Mana Recovery to stack the blessing to 250 quickly.
  - Gold Corrosion Conversion and Element Resonance are required.
- **Yoyo Jellyfish** is called very strong in the GOLEM video comments: it chases spawns and hits air enemies.
- **Yoyo Tornado summons**: BV1Nk7a61EoA.

**Crown Prince**
- **Smoke grenade + ICHTHYOSAURUS Corrosion Orb**, Reincarnation 8: BV1eaeN6xEG5. Smoke triggers elements, which boost the orb, and orb casts boost the smoke.

**Li**
- **Weapon build** with a 570k shield: BV1nUgz6uEcF.

**Cang Jue**
- **Weapon build**, "no skill, only numbers": BV1DDMt6nEHd.

**Nona**
- **Star-ring Feral build**, 1 trillion in random matchmaking: BV1fdjA6JEt9.
- **Reincarnation 10 solo clear**: BV1QjLo6QEtx.

**Any hero**
- **Weapon build for new players**: BV1HMJW69EyY (25k views).

Official per-pendant guide series by channel 枪火补给站:
- WIND GOD: BV1HDjA69Eu8
- GOLEM: BV166MC6VEFd
- ICHTHYOSAURUS: BV1Lven6zEQH
- Lucky Dragon: BV1PQx96tEhA

## Name map (solved 2026-12-03)
`notes/zh_en.json` maps official Chinese names to English (2,643 names). Built by `notes/_zhmap.py` from `notes/lang_zh/#GF_default.xlsx`, the game's own Chinese export. Exact names map directly. Sheet shorthand needs a substring search, e.g. 怀表 = 魔术怀表 Magic Watch, 沙漏 = 陈年沙漏 Ancient Timer or 震荡沙漏 Vibrative Timer.

Feral Hunt Tao, decoded:
- Start blessing 深度觉醒 = Ultimate Gambler; first blessing 飞花之棘 = Thorny Bloom.
- Then Sword Mastery, Counterviolence, Field Proficiency.
- Damage scrolls: Deadly Counter, Fish or Bear Paw, enhanced Element Clip.
- Cooldown scrolls: Magic Watch, Timer, enhanced Good and Evil.
- Weapons: Wild Hunt or Big Hippo.

Other names:
- 魔法激荡 = Arcane Surge.
- 花剑相随 = Blade of Bloom.
- 金爵 = Golden Goblet (shop item).
- 墨咻 = Momo (confirmed).
- 紫鸮 = Zi Xiao.
- 璃 = Li.

## Against our builds.json (2026-12-03)
- Agrees:
  - Crown Prince Smoke Grenade + ICHTHYOSAURUS.
  - Qian Sui Striking Punch + WIND GOD.
  - Xing Zhe Sniper Soul Strike + POLE MONARCH.
  - Tao R10 High-RoF + POLE MONARCH.
- Differs:
  - Tao sword builds: we have Jellyfish and WIND GOD; Bilibili's top flying-sword Tao uses POLE MONARCH.
  - Zi Xiao Twisted Fate (cards): we have WIND GOD; Bilibili auto-cards uses POLE MONARCH.
  - Yoyo: our drafts use ICHTHYOSAURUS and LU WU; Bilibili favours Lucky Dragon (farming) and Jellyfish.
- Missing from ours:
  - Feral Hunt Tao (Wild Hunt / Big Hippo) with its full blessing and scroll sheet.
  - Lei Luo thunder "T0" (pendant not yet read).
