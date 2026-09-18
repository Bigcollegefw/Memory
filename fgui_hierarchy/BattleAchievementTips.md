# BattleAchievementTips  `nqtgujdo`

## Assets

- **Atlas**: ``
- **Font**: `FontControlNum`, `FontLsNum`
- **Image**: `bg_battle_sh`, `bg_battle_sh_001`, `bg_name_kill`, `num_0`, `num_1`, `num_2`, `num_3`, `num_4`, `num_5`, `num_6`, `num_7`, `num_8`, `num_9`, `num_ls_0`, `num_ls_1`, `num_ls_2`, `num_ls_3`, `num_ls_4`, `num_ls_5`, `num_ls_6`, `num_ls_7`, `num_ls_8`, `num_ls_9`

---

## comAchievementControl  `qd2h1w9zo9r`

ctrl: `Controltype`[嘲讽,拦截]
trans: `out`
- extGLoader `n46`  · data=gearIcon=1-ui/battleachievementtips/txt_lj.png-ui/battleachi… · icon=bav2t8sjs65l1w9zrg6 · xy=-53,-77 wh=48x26 · grp=n49 · gear=Icon:Controltype
- TextField `txtNum`  · data=text=3796----<autogen-end>---- · xy=3,-65 wh=22x30 · grp=n49
- Image `n47`  · data=src=ui/battleachievementtips/txt_ren.png----<autogen-end>---… · xy=11,-77 wh=26x26 · grp=n49
- Group `n49`  · xy=-53,-80 wh=90x30 · rel→

---

## comAchievementKill  `q4jn1w9zoae`

ctrl: `type`[武勋,累计击杀] `playerType`[友方,敌方] `head`[无头像,有头像] `effhead`[不显示,显示]
trans: `out`
- Graph `effecthead`  · xy=135,70 wh=1x1 · gear=Size:type
- Graph `effectZDBB`  · xy=129,60 wh=1x1 · gear=Size:type
- extGLoader `n41`  · icon=nqtgujdov0d41w9zoaf · xy=131,67 wh=260x130 · grp=n38 · gear=Size:type · rel→
- Image `bgPlayName`  · xy=67,104 wh=129x24 · grp=groupName · rel→txtPlayerName
- TextField `txtPlayerName`  · xy=131,116 wh=105x29 · grp=groupName · gear=Color:playerType · rel→
- Group `groupName`  · xy=67,101 wh=129x29 · grp=n38
- extGLoader `n48`  · data=gearIcon=--ui/battleachievementtips/txt_wxw.png----<autogen-… · icon=bav2t8sjs65l1w9zrg9 · xy=131,78 wh=204x64 · grp=groupWuXun · gear=Icon:type
- Group `groupWuXun`  · xy=29,46 wh=204x64 · grp=n38 · gear=Disp:type[武勋] · rel→
- Image `n55`  · data=src=ui/battleachievementtips/txt_lianzhan.png----<autogen-en… · xy=120,82 wh=90x50 · grp=groupKillNum
- TextField `txtKillNum`  · xy=132,77 wh=67x72 · grp=groupKillNum
- Group `groupKillNum`  · xy=53,49 wh=156x72 · grp=n38 · gear=Disp:type[累计击杀]
- Group `n38`  · xy=29,16 wh=204x114
- Graph `effectZDBB2`  · xy=129,70 wh=1x1 · gear=Size:type
- Graph `marchhead`  · xy=-1,-109 wh=264x130 · gear=Size:head · rel→

---

## comAchievementTips  `ejvz1w9zo9j`

ctrl: `type`[伤害,承伤] `playerType`[友方,敌方]
trans: `out`
- Graph `effectZDBB`  · xy=146,50 wh=1x1
- extGLoader `n41`  · icon=nqtgujdoc5ab1w9zo9n · xy=-11,-13 wh=304x123 · grp=n38 · rel→
- Component `comTroopImg`  · xy=-19,-22 wh=120x120 · grp=n38
  - extGLoader `bg`  · icon=hz0pqm7ns1yt1w9zojw · xy=3,3 wh=114x114
  - Component `imgHeroRound`  · xy=5,5 wh=110x110  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=110x110 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=110x110 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - extGLoader `icon`  · icon=hz0pqm7nv56l1w9zokj · xy=0,0 wh=120x120
- TextField `txtPlayerName`  · data=text=1041----<autogen-end>---- · xy=68,9 wh=124x29 · grp=n38 · gear=Color:playerType
- extGLoader `n42`  · data=gearIcon=0-ui/battleachievementtips/txt_sh.png-ui/battleachi… · icon=bav2t8sjc5ab1w9zp44 · xy=91,51 wh=42x20 · grp=n47 · gear=Icon:type
- TextField `txtNum`  · text=999999 · xy=114,29 wh=102x39 · grp=n47
- Group `n47`  · xy=70,29 wh=146x39 · grp=n38 · gear=Disp:type[伤害,承伤]
- Group `n38`  · xy=-19,-22 wh=312x132

---

