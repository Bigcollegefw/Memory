# Battle  `vvssl1de`

## Assets

- **Atlas**: ``
- **Font**: `damageCritfont`, `damagefont`, `FontResGround`
- **Image**: `3242`, `battle_progressba_zc_1`, `battle_progressba_zc_2`, `battle_progressbar_cq01`, `battle_progressbar_cq02`, `battle_progressbar_cq03`, `bg_attack_00`, `bg_attack_01`, `bg_battle_name`, `bg_bd_01`, `bg_bd_02`, `bg_bd_03`, `bg_bd_04`, `bg_building_name01`, `bg_building_name2`, `bg_building_namelv01`, `bg_building_namelv02`, `bg_building_namelv03`, `bg_cao`, `bg_cion1`, `bg_cion2`, `bg_hp_buildwall`, `bg_hp_buildwall2`, `bg_jiaji`, `bg_jiaji2`, `bg_jindutiao_00`, `bg_jindutiao_hong`, `bg_jindutiao_jineng`, `bg_jindutiao_lan`, `bg_jindutiao_lanlv`, `bg_jindutiao_zi`, `bg_jineng_jindu_02`, `bg_kaizhan`, `bg_loader`, `bg_nanme`, `bg_nanme(1)`, `bg_npclv`, `bg_npclv_bg`, `bg_npclv2`, `bg_npclv3`, `bg_npclv4`, `bg_npclv5`, `bg_npclv6`, `bg_npclv8`, `bg_qixie`, `bg_qixie2`, `bg_qixie3`, `bg_qixie4`, `bg_qixie5`, `bg_time`, `bg_tips`, `bg_tx_di`, `bg_tx_quan`, `bg_zdz`, `btn_shuyaodb`, `btn_touxiang_zhanshou_00`, `btn_touxiang_zhanshou_00(1)`, `btn_touxiang_zhanshou_hong`, `btn_touxiang_zhanshou_hong(1)`, `btn_touxiang_zhanshou_lan`, `btn_touxiang_zhanshou_lanlv`, `btn_touxiang_zhanshou_zi`, `head_baihu`, `head_qilin`, `head_xuanwu`, `icon_act`, `icon_baj`, `icon_battle_duiwu`, `icon_battle_ruo`, `icon_battle_xuetiao_00`, `icon_battle_xuetiao_01`, `icon_battle_xuetiao_02`, `icon_battle_xuetiao_03`, `icon_battle_xuetiao_04`, `icon_battle_xuetiao_ruo`, `icon_bd`, `icon_bj01`, `icon_bj02`, `icon_buildwall_jt`, `icon_buildwall_soldier01`, `icon_buildwall_soldier02`, `icon_buildwall_soldier03`, `icon_buildwall_union`, `icon_cf`, `icon_chengfang`, `icon_classics_jiagu`, `icon_classics_mianz`, `icon_flag`, `icon_fsjl`, `icon_hjyd`, `icon_hp`, `icon_jijie`, `icon_jingjie`, `icon_jsdy_02`, `icon_jzxz`, `icon_ks`, `icon_ld`, `icon_lm_ls`, `icon_lm_wood`, `icon_manwang0`, `icon_manwang1`, `icon_manwang2`, `icon_manwang3`, `icon_nt`, `icon_nutai`, `icon_qiehuan`, `icon_qx_lgc`, `icon_qx_nt`, `icon_qx_xk`, `icon_qzz`, `icon_shouzhan_ss`, `icon_sjsx`, `icon_stone`, `icon_stone01`, `icon_tb01`, `icon_tb02`, `icon_tb03`, `icon_tb04`, `icon_tb06`, `icon_tk`, `icon_tsc`, `icon_tsc2`, `icon_yuanbao`, `icon_zhiyuan`, `icon_zhujun`, `icon_zj_dy`, `icon_zj_dy01`, `img_dy`, `img_dy_bz`, `img_fighting_k0`, `img_fighting_k1`, `img_fighting_k2`, `img_fighting_k3`, `img_fighting_k4`, `img_fighting_k5`, `img_fighting_k6`, `img_toushiche`, `img_touxiang1`, `img_touxiang2`, `img_xs_cydi`, `img_xz_lbx`, `inputDmg_0`, `inputDmg_1`, `inputDmg_2`, `inputDmg_3`, `inputDmg_4`, `inputDmg_5`, `inputDmg_6`, `inputDmg_7`, `inputDmg_8`, `inputDmg_9`, `inputDmg_jian`, `inputDmgCrit_0`, `inputDmgCrit_1`, `inputDmgCrit_2`, `inputDmgCrit_3`, `inputDmgCrit_4`, `inputDmgCrit_5`, `inputDmgCrit_6`, `inputDmgCrit_7`, `inputDmgCrit_8`, `inputDmgCrit_9`, `inputDmgCrit_jia`, `inputDmgCrit_jian`, `jdt_1`, `jdt_attack`, `jdt_bg`, `line_head`, `progress_black`, `progress_blood`, `progress_blood_bg`, `progress_che0`, `progressba_1`, `progressba_zc_1`, `progressba_zc_2`, `zyd_0`, `zyd_1`, `zyd_2`, `zyd_3`, `zyd_4`, `zyd_5`, `zyd_6`, `zyd_7`, `zyd_8`, `zyd_9`

---

## BossBlood  `qldl1w9zobb`

ctrl: `SoldierType`[盾,弓,骑] `BossType`[小boss,大boss]
- ProgressBar `proHP`  · xy=-7,-21 wh=217x26 · grp=groupMain · gear=Size:BossType
  - Image `n0`  · xy=0,0 wh=313x28
  - Image `bar`  · xy=1,2 wh=215x24 · rel→proHP
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-90,-21 wh=30x30 · grp=groupBlood · gear=Icon:SoldierType
- TextField `n23`  · text=123456/123456(100%) · xy=-80,-22 wh=168x26 · grp=groupBlood
- Group `groupBlood`  · xy=-105,-36 wh=193x30 · grp=groupMain · gear=XY:BossType
- Image `n36`  · xy=-126,-58 wh=214x24 · grp=n39
- TextField `txtName`  · data=text=12134----<autogen-end>---- · xy=-100,-46 wh=114x32 · grp=n39
- Group `n39`  · xy=-126,-62 wh=214x32 · grp=groupMain · gear=XY:BossType
- Image `n35`  · xy=-169,-63 wh=72x62 · grp=n38
- extGLoader `imgBoss`  · data=gearIcon=-----<autogen-end>---- · icon=vvssl1deqldl1w9zobi · xy=-134,-32 wh=62x50 · grp=n38 · gear=Icon:BossType
- Image `n34`  · xy=-167,-61 wh=70x58 · grp=n38
- Group `n38`  · xy=-169,-63 wh=72x62 · grp=groupMain · gear=XY:BossType
- Group `groupMain`  · xy=-183,-63 wh=332x62

---

## BowAttack  `pts81w9zoa9`

- Image `imgFaceBg`  · xy=-1,-129 wh=75x88 · grp=n15
- extGLoader `buildIcon`  · icon=vvssl1desyvv1w9zoaf · xy=-32,-166 wh=61x61 · grp=n15
- Group `n15`  · xy=-38,-173 wh=75x88

---

## BuildBlood  `gr3442`

- ProgressBar `progressBuild`  · xy=0,0 wh=176x14
  - Image `n2`  · xy=0,0 wh=176x14
  - extGLoader `bar`  · icon=vvssl1deb1zd3j · xy=9,4 wh=158x6 · rel→progressBuild

---

## BuildCampPlayer  `10p181w9zoch`

ctrl: `noTroop`[是,否]
- Image `n18`  · xy=0,-84 wh=256x24 · gear=Size:noTroop
- ProgressBar `progressBuild`  · xy=0,-76 wh=250x18 · grp=groupBlood
  - Image `n0`  · xy=0,0 wh=250x18 · rel→progressBuild
  - Image `bar`  · xy=0,0 wh=250x18
- RichTextField `txtBlood`  · text=99999999999999/999999999 · xy=0,-77 wh=240x26 · grp=groupBlood · rel→progressBuild
- Group `groupBlood`  · xy=-125,-90 wh=250x26 · grp=groupMain · gear=XY:noTroop
- Graph `bgListTroops`  · xy=0,-70 wh=250x4 · grp=groupTroops
- List `listTroops`  → item: `ui://vvssl1dedkl81w9zobk`  · xy=0,-69 wh=250x4 · grp=groupTroops
- Group `groupTroops`  · xy=-125,-72 wh=250x5 · grp=groupMain · gear=Disp:noTroop[否]
- Group `groupMain`  · xy=-125,-90 wh=250x26 · rel→n18

---

## BuildInfo  `l75a1w9zo85`

ctrl: `type`[主城,营寨,城池,关隘,烽火台眼,烽火台,商队,地基,吕公车,黑山军弩台] `relation`[敌对,联盟,自己,同盟,阵营]
trans: `t0`
- Image `imgFaceBg`  · xy=0,-96 wh=114x114 · grp=groupHero
- extGLoader `buildIcon`  · data=gearIcon=0,2,3,4,5,6,9,10,11-ui://hz0pqm7numf2lm8a09|ui://hz… · icon=hz0pqm7numf2lm8a09 · xy=0,-96 wh=68x68 · grp=groupHero · gear=Icon:type
- extGLoader `imgFaceK`  · data=gearIcon=1,0,2,19-ui://vvssl1deogb44p|ui://vvssl1den5674m|ui… · icon=vvssl1den5674o · xy=0,-96 wh=126x126 · grp=groupHero · gear=Icon:relation
- Image `imgProgressBg`  · xy=0,-64 wh=64x8 · grp=groupHero
- ProgressBar `prgBlood`  · xy=-1,-64 wh=56x4 · grp=groupHero
  - Image `bar`  · xy=0,0 wh=56x4 · rel→prgBlood
- Group `groupHero`  · xy=-61,-157 wh=122x122 · grp=n15
- TextField `txtSoldierNum`  · xy=0,-50 wh=59x32 · grp=n15
- Group `n15`  · xy=-61,-157 wh=122x123

---

## BuildWall  `uein1w9zoag`

ctrl: `ShowTeam`[否,是] `ShowGuard`[否,是] `MulUnion`[否,是]
- Graph `n44`  · xy=0,-41 wh=308x18 · grp=groupRange · gear=Disp:ShowTeam[是]
- Graph `n45`  · xy=-10,-41 wh=288x18 · grp=groupRange · gear=Disp:ShowTeam[否] · rel→txtBlood
- Group `groupRange`  · xy=-154,-50 wh=308x18 · rel→,progressBuild
- Image `n18`  · xy=0,-72 wh=400x43 · gear=Disp:ShowTeam[是] · rel→groupMain
- Graph `n43`  · xy=-163,-79 wh=325x36 · grp=groupTeam
- Component `comAttack`  · xy=-155,-69 wh=82x18 · grp=groupTeam · rel→groupMain  · ctrl: `relation`[我盟,同盟,敌盟,多方]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://vvssl1dert3w1w9zo9y|ui://vvssl1dert3w1… · icon=vvssl1dert3w1w9zo9y · xy=10,9 wh=20x20 · grp=groupMain · gear=Icon:relation
  - TextField `txtNum`  · text=999999 · xy=18,9 wh=64x29 · grp=groupMain · gear=Color:relation
  - Group `groupMain`  · xy=0,-5 wh=82x29
- Image `iconJt`  · xy=-16,-65 wh=32x12 · grp=groupTeam
- Component `comDefend`  · xy=154,-69 wh=82x16 · grp=groupTeam · rel→groupMain  · ctrl: `relation`[我盟,同盟,敌盟]
  - TextField `txtNum`  · text=999999 · xy=64,9 wh=64x29 · grp=groupMain · gear=Color:relation
  - extGLoader `icon`  · data=gearIcon=0,1,2-ui://vvssl1dert3w1w9zo9y|ui://vvssl1dert3w1w9… · icon=vvssl1dert3w1w9zo9y · xy=72,9 wh=20x20 · grp=groupMain · gear=Icon:relation
  - Group `groupMain`  · xy=0,-5 wh=82x29
- Image `n37`  · xy=-49,-59 wh=20x20 · grp=groupUnion
- TextField `txtUnion`  · text=99 · xy=-41,-74 wh=24x29 · grp=groupUnion
- Group `groupUnion`  · xy=-59,-74 wh=42x29 · grp=groupTeam · gear=Disp:MulUnion[是]
- Group `groupTeam`  · xy=-163,-79 wh=325x36 · grp=groupMain · gear=Disp:ShowTeam[是]
- Image `bgProgressBuild`  · xy=-145,-50 wh=290x20 · grp=groupBlood · gear=Size:ShowTeam · rel→
- ProgressBar `progressBuild`  · xy=0,-40 wh=308x18 · grp=groupBlood · rel→groupRange
  - Image `n0`  · xy=0,0 wh=308x18 · rel→progressBuild
  - Image `bar`  · xy=0,0 wh=308x18
- RichTextField `txtBlood`  · text=99999999/99999999(100%) · xy=2,-41 wh=251x29 · grp=groupBlood
- Group `groupBlood`  · xy=-155,-56 wh=310x29 · grp=groupMain
- Group `groupMain`  · xy=-163,-79 wh=325x52 · rel→n18
- Component `comTeamAttack`  · xy=-190,-66 wh=30x30 · gear=Disp:ShowTeam[是] · rel→n18  · ctrl: `relation`[我盟,同盟,敌盟,多方]
  - TextField `txtNum`  · text=99 · xy=14,15 wh=29x34 · gear=Color:relation · rel→comTeamAttack
- Component `comTeamDefend`  · xy=160,-66 wh=30x30 · gear=Disp:ShowTeam[是] · rel→n18  · ctrl: `relation`[我盟,同盟,敌盟]
  - TextField `txtNum`  · text=99 · xy=15,15 wh=28x34 · gear=Color:relation · rel→comTeamDefend
- Graph `touchRange`  · xy=0,-72 wh=300x41 · gear=Disp:ShowTeam[是] · rel→n18
- Graph `n29`  · xy=-79,-6 wh=158x18 · grp=groupGuard · rel→listGuard
- List `listGuard`  → item: `ui://vvssl1dec12x1w9zo9p`  · xy=-188,-1 wh=376x8 · grp=groupGuard
- Group `groupGuard`  · xy=-188,-6 wh=376x18

---

## BuildWallCity  `sbu91w9zo9l`

ctrl: `MulUnion`[否,是] `showBattleTime`[不显示,显示] `ShowAtt`[隐藏,显示] `showBounty`[不显示,显示]
- Image `bgProgressBuild`  · xy=0,-113 wh=346x31 · rel→groupMain
- Graph `n43`  · xy=-163,-136 wh=325x36 · grp=groupTeam
- Group `groupTeam`  · xy=-163,-136 wh=325x36 · grp=groupMain
- ProgressBar `progressBuild`  · xy=0,-101 wh=340x18 · grp=groupBlood
  - Image `n0`  · xy=0,0 wh=340x18 · rel→progressBuild
  - Image `bar`  · xy=0,0 wh=340x18
- RichTextField `txtBlood`  · text=999999999/999999999(100%) · xy=4,-102 wh=253x26 · grp=groupBlood
- Group `groupBlood`  · xy=-170,-115 wh=340x26 · grp=groupMain
- Graph `n29`  · xy=-43,-120 wh=88x43 · grp=groupGuard · rel→listGuard
- Graph `bgListGuard`  · xy=-170,-89 wh=340x4 · grp=groupGuard
- List `listGuard`  → item: `ui://vvssl1dec12x1w9zo9p`  · xy=-170,-89 wh=340x4 · grp=groupGuard
- Group `groupGuard`  · xy=-170,-120 wh=340x43 · grp=groupMain
- Group `groupMain`  · xy=-170,-136 wh=340x59 · rel→bgProgressBuild
- Image `bgIcon`  · xy=-50,-88 wh=100x40 · gear=Disp:ShowAtt[显示]
- Image `iconSjsx`  · xy=-22,-80 wh=22x22 · grp=n55
- TextField `txtCnt`  · text=10 · xy=0,-85 wh=24x32 · grp=n55
- Group `n55`  · xy=-22,-85 wh=46x32 · gear=Disp:ShowAtt[显示] · rel→groupMain
- Component `comBattleTip`  · xy=0,-41 wh=0x0 · gear=Disp:showBattleTime[显示]  · ctrl: `ShowTips`[否,是] `Type`[城防,兵力]
  - Graph `rangeHead`  · xy=0,0 wh=0x0 · gear=Disp:Type[兵力]
  - Image `n85`  · xy=0,-90 wh=150x26 · grp=groupReady · rel→txtReady
  - TextField `txtReady`  · xy=0,-90 wh=134x29 · grp=groupReady
  - Group `groupReady`  · xy=-75,-105 wh=150x29 · grp=groupTips · gear=Disp:ShowTips[是]
  - Image `n84`  · xy=0,-90 wh=280x26 · grp=groupFight · rel→n81
  - TextField `n81`  · data=text=8542----<autogen-end>---- · xy=0,-90 wh=264x29 · grp=groupFight
  - Group `groupFight`  · xy=-140,-105 wh=280x29 · grp=groupTips · gear=Disp:Type[兵力]
  - Group `groupTips`  · xy=-140,-105 wh=280x29 · rel→rangeHead
- Component `comXuanShang`  · xy=179,-125 wh=60x60 · grp=n58 · gear=Disp:showBounty[显示]
  - Image `n0`  · xy=4,-1 wh=52x52 · grp=n3
  - Image `n1`  · xy=10,0 wh=42x42 · grp=n3
  - TextField `txtPrice`  · xy=30,44 wh=42x29 · grp=n3
  - Group `n3`  · xy=4,-1 wh=52x60 · rel→comXuanShang
- Graph `touch`  · xy=179,-130 wh=62x62 · grp=n58 · gear=Disp:showBounty[显示]
- Group `n58`  · xy=179,-130 wh=62x65 · rel→bgProgressBuild

---

## BuildWallElse  `p4ty1w9zoac`

ctrl: `ShowAtt`[隐藏,显示] `showBounty`[否,是]
- Image `bgProgressBuild`  · xy=-118,-94 wh=236x24 · grp=groupBlood
- ProgressBar `progressBuild`  · xy=0,-82 wh=230x18 · grp=groupBlood
  - Image `n0`  · xy=0,0 wh=230x18 · rel→progressBuild
  - Image `bar`  · xy=0,0 wh=230x18
- RichTextField `txtBlood`  · text=9999/99999999 · xy=0,-83 wh=192x26 · grp=groupBlood · rel→progressBuild
- Group `groupBlood`  · xy=-118,-96 wh=236x26
- Image `n18`  · xy=0,-74 wh=100x30 · gear=Disp:ShowAtt[显示] · rel→groupBlood
- Image `iconSjsx`  · xy=-22,-70 wh=22x22 · grp=n47
- TextField `txtCnt`  · text=10 · xy=24,-59 wh=24x32 · grp=n47
- Group `n47`  · xy=-22,-75 wh=46x32 · gear=Disp:ShowAtt[显示] · rel→groupBlood
- Component `comXuanShang`  · xy=121,-105 wh=58x54 · grp=n51
  - Image `n0`  · xy=3,-7 wh=52x52 · grp=n3
  - Image `n1`  · xy=9,-6 wh=42x42 · grp=n3
  - TextField `txtPrice`  · xy=29,38 wh=42x29 · grp=n3
  - Group `n3`  · xy=3,-7 wh=52x60 · rel→comXuanShang
- Graph `touch`  · xy=121,-111 wh=60x56 · grp=n51
- Group `n51`  · xy=121,-111 wh=60x60 · gear=Disp:showBounty[是] · rel→progressBuild

---

## BuildWallPlayer  `p4ty1w9zoab`

ctrl: `showBounty`[不显示,显示] `hasDefend`[否,是] `noTroop`[是,否]
- Image `n18`  · xy=0,-102 wh=200x24 · gear=Size:noTroop
- ProgressBar `progressBuild`  · xy=0,-90 wh=192x18 · grp=groupBlood
  - Image `n0`  · xy=0,0 wh=192x18 · rel→progressBuild
  - Image `bar`  · xy=0,0 wh=192x18
- RichTextField `txtBlood`  · text=99999999999999/999999999 · xy=0,-91 wh=192x22 · grp=groupBlood · rel→progressBuild
- Group `groupBlood`  · xy=-96,-102 wh=192x22 · grp=groupMain · gear=XY:noTroop
- Graph `bgListTroops`  · xy=-98,-80 wh=196x4 · grp=groupTroops
- List `listTroops`  → item: `ui://vvssl1dedkl81w9zobk`  · xy=-98,-80 wh=196x4 · grp=groupTroops
- Group `groupTroops`  · xy=-98,-80 wh=196x4 · grp=groupMain · gear=Disp:noTroop[否]
- Component `comXuanShang`  · xy=95,-117 wh=60x60 · grp=n61 · gear=Disp:showBounty[显示]
  - Image `n0`  · xy=4,-1 wh=52x52 · grp=n3
  - Image `n1`  · xy=10,0 wh=42x42 · grp=n3
  - TextField `txtPrice`  · xy=30,44 wh=42x29 · grp=n3
  - Group `n3`  · xy=4,-1 wh=52x60 · rel→comXuanShang
- Graph `touch`  · xy=100,-115 wh=50x50 · grp=n61 · gear=Disp:showBounty[显示]
- Group `n61`  · xy=95,-117 wh=60x60 · grp=groupMain · rel→n18
- Group `groupMain`  · xy=-98,-115 wh=252x60
- Image `n57`  · xy=-142,-108 wh=68x68 · grp=n58
- Component `HeadDefend`  · xy=-140,-106 wh=68x68 · grp=n58
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=68x68 · rel→HeadDefend
  - Graph `imgMask`  · xy=0,0 wh=68x68 · rel→HeadDefend
- Image `n56`  · xy=-142,-108 wh=68x68 · grp=n58
- Image `n59`  · xy=-122,-88 wh=46x46 · grp=n58
- Group `n58`  · xy=-142,-108 wh=70x70 · gear=Disp:hasDefend[是] · rel→n18

---

## ButtonAddCnt  `jmy11w9zoa5`

ctrl: `leader`[否,是] `button`[up,down]
- Image `n53`  · xy=-1,5 wh=62x50 · grp=n59
- Image `n55`  · xy=7,10 wh=48x40 · grp=n59
- Graph `n57`  · xy=10,8 wh=60x4 · grp=n59
- Group `n59`  · xy=-1,5 wh=71x50 · gear=Disp:leader[否]
- Image `n58`  · xy=-1,5 wh=62x50 · grp=n60
- Image `n61`  · xy=-4,-5 wh=126x126 · grp=n60
- Group `n60`  · xy=-4,-5 wh=126x126 · gear=Disp:leader[是]

---

## ButtonAssist  `p1wj3v`

- Image `img`  · xy=15,15 wh=30x30

---

## CityGuardTips  `embd1w9znyr`

ctrl: `ShowTips`[否,是] `Type`[城防,兵力]
- Graph `rangeHead`  · xy=0,0 wh=0x0 · gear=Disp:Type[兵力]
- Image `n85`  · xy=0,-90 wh=150x26 · grp=groupReady · rel→txtReady
- TextField `txtReady`  · xy=0,-90 wh=134x29 · grp=groupReady
- Group `groupReady`  · xy=-75,-105 wh=150x29 · grp=groupTips · gear=Disp:ShowTips[是]
- Image `n84`  · xy=0,-90 wh=280x26 · grp=groupFight · rel→n81
- TextField `n81`  · data=text=8542----<autogen-end>---- · xy=0,-90 wh=264x29 · grp=groupFight
- Group `groupFight`  · xy=-140,-105 wh=280x29 · grp=groupTips · gear=Disp:Type[兵力]
- Group `groupTips`  · xy=-140,-105 wh=280x29 · rel→rangeHead

---

## CityHomeTips  `yoqt1w9zo8c`

- Image `n19`  · xy=0,57 wh=184x47 · grp=groupInfo · rel→txtReadyTime
- TextField `txtReadyTime`  · xy=0,80 wh=110x29 · grp=groupInfo
- Group `groupInfo`  · xy=-92,57 wh=184x47

---

## CityWall  `lxme1w9zo9e`

- Image `n89`  · xy=0,-24 wh=360x52 · grp=groupWall · rel→groupWallNum
- ProgressBar `progressBlood`  · xy=0,-40 wh=280x8 · grp=groupWall
  - Image `n13`  · xy=0,0 wh=280x8 · rel→progressBlood
  - Image `bar`  · xy=3,2 wh=173x4 · rel→progressBlood
- Image `n87`  · xy=-130,-25 wh=32x32 · grp=groupWallNum · rel→groupWallNum
- TextField `txtWallNow`  · xy=-71,-25 wh=90x29 · grp=groupWallNum
- TextField `n84`  · data=text=3221----<autogen-end>---- · xy=-22,-25 wh=12x29 · grp=groupWallNum
- TextField `txtWallMax`  · xy=27,-25 wh=90x29 · grp=groupWallNum
- TextField `txtPercent`  · xy=104,-25 wh=68x29 · grp=groupWallNum
- Group `groupWallNum`  · xy=-146,-41 wh=284x32 · grp=groupWall · rel→progressBlood
- Group `groupWall`  · xy=-180,-50 wh=360x52

---

## ClassicsTankBlood  `nt7o1w9zocf`

ctrl: `ShowAtt`[隐藏,显示] `Relation`[联盟,同盟,敌方,阵营] `ShowAmmo`[否,是] `enough`[充足,不足] `clickOn`[否,是]
- ProgressBar `progressBuild`  · xy=-45,-36 wh=185x26 · grp=groupBlood  · ctrl: `relation`[联盟,同盟,敌对,阵营]
  - Image `n0`  · xy=0,0 wh=186x26 · rel→progressBuild
  - extGLoader `bar`  · icon=vvssl1deccsb1w9zoax · xy=0,0 wh=186x26 · gear=Icon:relation · rel→progressBuild
- RichTextField `txtBlood`  · xy=34,-26 wh=114x22 · grp=groupBlood · rel→progressBuild
- Image `n53`  · xy=-43,-56 wh=141x23 · grp=n55
- TextField `txtName`  · data=text=6559----<autogen-end>---- · xy=12,-45 wh=58x26 · grp=n55 · gear=Color:Relation · rel→txtUnion
- TextField `txtUnion`  · xy=-26,-58 wh=36x26 · grp=n55 · gear=Color:Relation
- TextField `txtPlayerName`  · xy=70,-61 wh=126x26 · grp=n55 · gear=Color:Relation · rel→txtName
- Group `n55`  · xy=-43,-61 wh=239x29 · grp=groupBlood
- Image `n49`  · xy=-78,-62 wh=72x62 · grp=n52
- extGLoader `buildIcon`  · icon=vvssl1delz9u1w9zobr · xy=-79,-63 wh=62x50 · grp=n52 · gear=Disp:ShowAmmo[是]
- extGLoader `imgBoss`  · data=gearIcon=-----<autogen-end>---- · icon=vvssl1deveh51w9zobn · xy=-48,-38 wh=62x50 · grp=n52 · gear=Disp:ShowAmmo[否]
- Graph `SelArea`  · xy=-75,-58 wh=66x52 · grp=n52
- Button `btnAdd`  · xy=-80,-69 wh=61x61 · grp=n52 · gear=Disp:enough[不足]  · ctrl: `leader`[否,是] `button`[up,down]
  - Image `n53`  · xy=-1,5 wh=62x50 · grp=n59
  - Image `n55`  · xy=7,10 wh=48x40 · grp=n59
  - Graph `n57`  · xy=10,8 wh=60x4 · grp=n59
  - Group `n59`  · xy=-1,5 wh=71x50 · gear=Disp:leader[否]
  - Image `n58`  · xy=-1,5 wh=62x50 · grp=n60
  - Image `n61`  · xy=-4,-5 wh=126x126 · grp=n60
  - Group `n60`  · xy=-4,-5 wh=126x126 · gear=Disp:leader[是]
- Image `n56`  · xy=-76,-60 wh=70x58 · grp=n52 · gear=Disp:Relation[联盟]
- Image `n57`  · xy=-76,-60 wh=70x58 · grp=n52 · gear=Disp:Relation[同盟]
- Image `n51`  · xy=-76,-60 wh=70x58 · grp=n52 · gear=Disp:Relation[敌方]
- Image `n76`  · xy=-77,-59 wh=70x58 · grp=n52 · gear=Disp:clickOn[是]
- Image `n77`  · xy=-76,-60 wh=70x58 · grp=n52 · gear=Disp:Relation[阵营]
- Group `n52`  · xy=-80,-69 wh=74x69 · grp=groupBlood
- Group `groupBlood`  · xy=-80,-69 wh=276x69
- Image `n18`  · xy=7,-17 wh=66x24 · grp=n47 · gear=Disp:ShowAtt[显示] · rel→groupBlood
- Image `iconSjsx`  · xy=-14,-16 wh=22x22 · grp=n47 · rel→txtCnt
- TextField `txtCnt`  · data=text=5590----<autogen-end>---- · xy=15,-8 wh=30x26 · grp=n47
- Group `n47`  · xy=-26,-21 wh=66x28 · gear=Disp:ShowAtt[显示],Disp2:ShowAmmo · rel→groupAtk
- ProgressBar `n64`  · xy=-33,-16 wh=159x8 · gear=Disp:ShowAmmo[是]  · ctrl: `colour`[红,蓝]
  - Image `bg`  · xy=0,0 wh=159x8 · rel→n64
  - Image `bar`  · xy=1,1 wh=157x6 · rel→n64
- Image `n62`  · xy=-76,-18 wh=66x24 · grp=groupAtk
- Component `comTankAttack`  · xy=-48,55 wh=0x0 · grp=groupAtk  · ctrl: `enough`[充足,不足]
  - Image `n81`  · xy=-30,-92 wh=24x24 · grp=n15 · rel→n80
  - TextField `n80`  · xy=8,-79 wh=33x29 · grp=n15 · gear=Color:enough
  - Group `n15`  · xy=-30,-93 wh=55x29
- Group `groupAtk`  · xy=-76,-18 wh=66x73 · rel→n52
- Component `comShouji`  · xy=-84,-66 wh=88x76 · gear=Disp:ShowAtt[显示]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Image `n72`  · xy=-49,-26 wh=55x16 · grp=groupZhuangTian · rel→n73
- TextField `n73`  · data=text=8379----<autogen-end>---- · xy=-49,-26 wh=49x23 · grp=groupZhuangTian
- Group `groupZhuangTian`  · xy=-76,-37 wh=55x23 · gear=Disp:ShowAmmo[是]

---

## ComBounty  `dpff1w9zob6`

- Image `n56`  · xy=-28,-179 wh=52x52 · grp=n59
- Image `n57`  · xy=-23,-174 wh=43x43 · grp=n59
- TextField `txtPrice`  · xy=0,-131 wh=42x29 · grp=n59
- Group `n59`  · xy=-28,-179 wh=52x62
- Graph `touch`  · xy=-37,-177 wh=76x77

---

## ComBuildBlood  `nrcn54`

- Component `bloodBar`  · xy=88,8 wh=0x0
  - ProgressBar `progressBuild`  · xy=0,0 wh=176x14
    - Image `n2`  · xy=0,0 wh=176x14
    - extGLoader `bar`  · icon=vvssl1deb1zd3j · xy=9,4 wh=158x6 · rel→progressBuild

---

## comDamageNum  `dbbp3q`

ctrl: `Object`[我方伤害数字,敌方伤害数字] `NoDamage`[否,是]
trans: `out`
- Image `n28`  · xy=-40,0 wh=28x34 · gear=Disp:Object[],Disp2:NoDamage · rel→DoDmg
- TextField `DoDmg`  · xy=0,0 wh=61x32 · gear=Disp:Object[我方伤害数字],Disp2:NoDamage
- Image `n29`  · xy=-40,0 wh=28x34 · gear=Disp:Object[我方伤害数字,敌方伤害数字],Disp2:NoDamage · rel→TarDmg
- TextField `TarDmg`  · xy=0,0 wh=61x32 · gear=Disp:Object[敌方伤害数字],Disp2:NoDamage
- Image `n32`  · xy=-38,0 wh=28x34 · gear=Disp:Object[],Disp2:NoDamage · rel→labelNoDamage1
- TextField `labelNoDamage1`  · data=text=7730----<autogen-end>---- · xy=0,0 wh=48x32 · gear=Disp:NoDamage[是],Disp2:Object
- Image `n33`  · xy=-38,0 wh=28x34 · gear=Disp:Object[我方伤害数字,敌方伤害数字],Disp2:NoDamage · rel→labelNoDamage2
- TextField `labelNoDamage2`  · data=text=7730----<autogen-end>---- · xy=0,0 wh=48x32 · gear=Disp:NoDamage[是],Disp2:Object

---

## comFightDmg  `h3yf4g`

ctrl: `Critical`[无,有]
trans: `out` `t1`
- Image `iconCritical`  · xy=-47,-11 wh=24x22 · gear=Disp:Critical[有] · rel→PgDmg
- TextField `PgDmg`  · xy=-23,0 wh=46x32

---

## comFightDmgSkill  `dasq1w9zo8i`

ctrl: `Critical`[无,有]
trans: `out` `t1`
- Image `iconCritical`  · xy=-47,-11 wh=24x22 · gear=Disp:Critical[有] · rel→SkillDmg
- TextField `SkillDmg`  · xy=-22,-2 wh=31x36

---

## comFightHeal  `zetu1w9zo8o`

trans: `out`
- TextField `PgDmg`  · xy=0,0 wh=100x32

---

## comFightIntercept  `q1dt1w9zoal`

trans: `out`
- Image `PgDmg`  · data=src=ui/battle/img_lanjie.png----<autogen-end>---- · xy=0,-80 wh=48x26

---

## comFightShield  `ucsb1w9zoaj`

trans: `out` `t1`
- TextField `PgDmg`  · xy=0,0 wh=100x32

---

## ComGTroopInfo  `7teq1w9zo8n`

ctrl: `isFight`[否,是] `BackLine`[隐藏,显示]
- Component `comName`  · xy=-1,6 wh=0x0 · grp=n2  · ctrl: `c1`[敌对,联盟成员,自己,同盟成员,中立]
  - TextField `txtName`  · data=text=1101----<autogen-end>---- · xy=0,-48 wh=92x32 · gear=Color:c1
- Component `comFight`  · xy=-3,-103 wh=0x0 · grp=n2 · gear=Disp:isFight[是]  · ctrl: `LowHP`[正常,残血] `showHead`[否,是] `c1`[敌对,联盟成员,自己,同盟成员,中立,敌对npc] `JoinRally`[已加入,未加入] `soldierKind`[盾兵,弓兵,枪兵,骑兵,集结头像] `c2`[否,是] `Rally`[否,是] `bush`[否,是] `rage`[否,是]
  - Image `n0`  · xy=0,0 wh=89x89 · gear=Disp:LowHP[残血]
  - Graph `skillEffNodeDown`  · xy=-1,0 wh=0x0
  - Image `imgFaceBg`  · xy=0,3 wh=114x114 · gear=Disp:showHead[否]
  - Component `loaderFace`  · xy=0,3 wh=110x110 · gear=Disp:showHead[否]
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=110x110 · rel→loaderFace
    - Graph `imgMask`  · xy=0,0 wh=110x110 · rel→loaderFace
  - extGLoader `imgFaceK`  · data=gearIcon=1,2,3,4,5-ui://vvssl1deogb44p|ui://vvssl1den5674m|u… · icon=vvssl1den5674o · xy=1,1 wh=126x126 · gear=Disp:showHead[否],Icon:c1
  - Graph `skillEffNodeTop`  · xy=-1,0 wh=0x0
  - Graph `redMask`  · xy=1,1 wh=126x126
  - Image `imgProgressBg`  · xy=-1,40 wh=62x8
  - ProgressBar `prgBlood`  · xy=-1,40 wh=58x4 · gear=Disp:LowHP[正常]
    - Image `bar`  · xy=0,0 wh=58x4 · rel→prgBlood
  - Image `imgSoldierBg1`  · xy=29,20 wh=34x34 · gear=Disp:JoinRally[已加入] · rel→imgSoldier
  - extGLoader `imgSoldier`  · data=gearIcon=1,2,3,4-ui://hz0pqm7nuyi9ipkfjb|ui://hz0pqm7nuyi9ip… · icon=hz0pqm7nuyi9ipkfjd · xy=29,21 wh=36x36 · gear=Disp:JoinRally[已加入],Icon:soldierKind
  - ProgressBar `n10`  · xy=-30,38 wh=58x4 · gear=Disp:LowHP[残血]
    - Image `bar`  · xy=0,0 wh=58x4
  - Image `n11`  · xy=19,-43 wh=21x27 · gear=Disp:LowHP[残血]
  - ProgressBar `n12`  · xy=-33,34 wh=68x10 · gear=Disp:c2[是]  · ctrl: `colour`[红,蓝]
    - Image `bg`  · xy=0,0 wh=68x10 · rel→n12
    - Graph `bar`  · xy=8,3 wh=26x4 · gear=Color:colour · rel→n12
  - Image `n16`  · xy=-47,-42 wh=44x42 · gear=Disp:Rally[是]
  - Image `bgSkill`  · xy=-32,44 wh=62x7 · grp=groupSkill
  - Image `imgSkillBg1`  · xy=-20,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
  - Image `imgSkillBg2`  · xy=-5,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
  - Image `imgSkillBg3`  · xy=10,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
  - Image `imgSkill1`  · xy=-20,48 wh=20x3 · grp=groupSkill
  - Image `imgSkill2`  · xy=-2,48 wh=20x3 · grp=groupSkill
  - Image `imgSkill3`  · xy=18,48 wh=20x3 · grp=groupSkill
  - Graph `n41`  · xy=-11,46 wh=2x3 · grp=groupSkill
  - Graph `n42`  · xy=9,46 wh=2x3 · grp=groupSkill
  - Graph `effPoint1`  · xy=-15,55 wh=0x0 · grp=groupSkill
  - Graph `effPoint2`  · xy=-1,55 wh=0x0 · grp=groupSkill
  - Graph `effPoint3`  · xy=13,55 wh=0x0 · grp=groupSkill
  - Group `groupSkill`  · xy=-51,44 wh=92x11 · gear=Disp:rage[是]
  - Image `n281`  · xy=34,21 wh=89x89 · grp=groupSmallIcon · gear=Disp:LowHP[残血]
  - Graph `skillEffNodeDown1`  · xy=34,21 wh=0x0 · grp=groupSmallIcon
  - Image `imgFaceBg1`  · xy=34,22 wh=114x114 · grp=groupSmallIcon · gear=Disp:showHead[否]
  - Component `loaderFace1`  · xy=34,22 wh=110x110 · grp=groupSmallIcon · gear=Disp:showHead[否]
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=110x110 · rel→loaderFace1
    - Graph `imgMask`  · xy=0,0 wh=110x110 · rel→loaderFace1
  - extGLoader `imgFaceK1`  · data=gearIcon=1,2,3,4,5-ui://vvssl1deogb44p|ui://vvssl1den5674m|u… · icon=vvssl1den5674o · xy=35,21 wh=126x126 · grp=groupSmallIcon · gear=Disp:showHead[否],Icon:c1
  - Graph `skillEffNodeTop1`  · xy=34,21 wh=0x0 · grp=groupSmallIcon
  - Group `groupSmallIcon`  · xy=-28,-42 wh=126x126
  - Image `n35`  · xy=19,-37 wh=36x36 · gear=Disp:bush[是]
- Group `n2`  · xy=-3,-103 wh=2x109 · gear=XY:BackLine

---

## comGuard  `c12x1w9zo9p`

trans: `out`
- Graph `n42`  · xy=0,0 wh=24x2 · rel→
- Graph `n43`  · xy=0,0 wh=24x2 · rel→

---

## ComLoadIcon  `aw071w9zoc3`

ctrl: `Type`[首占宝箱,挑战神兽,自动出兵,问鼎奖励,霸业奖励,犒赏,军团]
- extGLoader `icon`  · icon=hz0pqm7nyr9q1w9zonz · xy=15,15 wh=30x30 · gear=Icon:Type

---

## CompChaofeng  `hbvg1w9zo8e`

trans: `t0`
- Image `n2`  · xy=-7,6 wh=57x57

---

## ComShouji  `o0i31w9zobq`

ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
- Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
- Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
- Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
- Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
- Group `groupShouji`  · xy=10,3 wh=68x69

---

## comSkillText  `mae41w9zo93`

trans: `out`
- extGLoader `loaderSkill`  · icon=bav2t8sjmae41w9zomh · xy=0,0 wh=160x38

---

## comSoldierAttack  `sbu91w9zo9o`

ctrl: `relation`[我盟,同盟,敌盟,多方]
trans: `out`
- extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://vvssl1dert3w1w9zo9y|ui://vvssl1dert3w1… · icon=vvssl1dert3w1w9zo9y · xy=10,9 wh=20x20 · grp=groupMain · gear=Icon:relation
- TextField `txtNum`  · text=999999 · xy=18,9 wh=64x29 · grp=groupMain · gear=Color:relation
- Group `groupMain`  · xy=0,-5 wh=82x29

---

## comSoldierDefend  `c12x1w9zo9q`

ctrl: `relation`[我盟,同盟,敌盟]
trans: `out`
- TextField `txtNum`  · text=999999 · xy=64,9 wh=64x29 · grp=groupMain · gear=Color:relation
- extGLoader `icon`  · data=gearIcon=0,1,2-ui://vvssl1dert3w1w9zo9y|ui://vvssl1dert3w1w9… · icon=vvssl1dert3w1w9zo9y · xy=72,9 wh=20x20 · grp=groupMain · gear=Icon:relation
- Group `groupMain`  · xy=0,-5 wh=82x29

---

## comTeamAttack  `c12x1w9zo9s`

ctrl: `relation`[我盟,同盟,敌盟,多方]
trans: `out`
- TextField `txtNum`  · text=99 · xy=24,25 wh=29x34 · gear=Color:relation · rel→

---

## comTeamDefend  `c12x1w9zo9t`

ctrl: `relation`[我盟,同盟,敌盟]
trans: `out`
- TextField `txtNum`  · text=99 · xy=25,25 wh=28x34 · gear=Color:relation · rel→

---

## comTroops  `dkl81w9zobk`

trans: `out`
- Graph `n42`  · xy=0,0 wh=24x2 · rel→
- Graph `n43`  · xy=0,0 wh=24x2 · rel→

---

## ComXuanShang  `uu6l1w9zob9`

- Image `n0`  · xy=4,-1 wh=52x52 · grp=n3
- Image `n1`  · xy=10,0 wh=42x42 · grp=n3
- TextField `txtPrice`  · xy=30,44 wh=42x29 · grp=n3
- Group `n3`  · xy=4,-1 wh=52x60 · rel→

---

## Fight  `gkx81w9zo8p`

trans: `in`
- Image `n1`  · xy=-113,-88 wh=413x268
- Image `n0`  · data=src=ui/battle/txt_kaizhan.png----<autogen-end>---- · xy=93,46 wh=68x38
- Graph `effBg`  · data=uiEffect=12133 · xy=93,46 wh=0x0

---

## FightIcon  `h5xd1w9zo8a`

ctrl: `LowHP`[正常,残血] `showHead`[否,是] `c1`[敌对,联盟成员,自己,同盟成员,中立,敌对npc] `JoinRally`[已加入,未加入] `soldierKind`[盾兵,弓兵,枪兵,骑兵,集结头像] `c2`[否,是] `Rally`[否,是] `bush`[否,是] `rage`[否,是]
trans: `t0`
- Image `n0`  · xy=0,0 wh=89x89 · gear=Disp:LowHP[残血]
- Graph `skillEffNodeDown`  · xy=-1,0 wh=0x0
- Image `imgFaceBg`  · xy=0,3 wh=114x114 · gear=Disp:showHead[否]
- Component `loaderFace`  · xy=0,3 wh=110x110 · gear=Disp:showHead[否]
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=110x110 · rel→loaderFace
  - Graph `imgMask`  · xy=0,0 wh=110x110 · rel→loaderFace
- extGLoader `imgFaceK`  · data=gearIcon=1,2,3,4,5-ui://vvssl1deogb44p|ui://vvssl1den5674m|u… · icon=vvssl1den5674o · xy=1,1 wh=126x126 · gear=Disp:showHead[否],Icon:c1
- Graph `skillEffNodeTop`  · xy=-1,0 wh=0x0
- Graph `redMask`  · xy=1,1 wh=126x126
- Image `imgProgressBg`  · xy=-1,40 wh=62x8
- ProgressBar `prgBlood`  · xy=-1,40 wh=58x4 · gear=Disp:LowHP[正常]
  - Image `bar`  · xy=0,0 wh=58x4 · rel→prgBlood
- Image `imgSoldierBg1`  · xy=29,20 wh=34x34 · gear=Disp:JoinRally[已加入] · rel→imgSoldier
- extGLoader `imgSoldier`  · data=gearIcon=1,2,3,4-ui://hz0pqm7nuyi9ipkfjb|ui://hz0pqm7nuyi9ip… · icon=hz0pqm7nuyi9ipkfjd · xy=29,21 wh=36x36 · gear=Disp:JoinRally[已加入],Icon:soldierKind
- ProgressBar `n10`  · xy=-30,38 wh=58x4 · gear=Disp:LowHP[残血]
  - Image `bar`  · xy=0,0 wh=58x4
- Image `n11`  · xy=19,-43 wh=21x27 · gear=Disp:LowHP[残血]
- ProgressBar `n12`  · xy=-33,34 wh=68x10 · gear=Disp:c2[是]  · ctrl: `colour`[红,蓝]
  - Image `bg`  · xy=0,0 wh=68x10 · rel→n12
  - Graph `bar`  · xy=8,3 wh=26x4 · gear=Color:colour · rel→n12
- Image `n16`  · xy=-47,-42 wh=44x42 · gear=Disp:Rally[是]
- Image `bgSkill`  · xy=-32,44 wh=62x7 · grp=groupSkill
- Image `imgSkillBg1`  · xy=-20,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
- Image `imgSkillBg2`  · xy=-5,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
- Image `imgSkillBg3`  · xy=10,52 wh=62x7 · grp=groupSkill · rel→imgSoldier
- Image `imgSkill1`  · xy=-20,48 wh=20x3 · grp=groupSkill
- Image `imgSkill2`  · xy=-2,48 wh=20x3 · grp=groupSkill
- Image `imgSkill3`  · xy=18,48 wh=20x3 · grp=groupSkill
- Graph `n41`  · xy=-11,46 wh=2x3 · grp=groupSkill
- Graph `n42`  · xy=9,46 wh=2x3 · grp=groupSkill
- Graph `effPoint1`  · xy=-15,55 wh=0x0 · grp=groupSkill
- Graph `effPoint2`  · xy=-1,55 wh=0x0 · grp=groupSkill
- Graph `effPoint3`  · xy=13,55 wh=0x0 · grp=groupSkill
- Group `groupSkill`  · xy=-51,44 wh=92x11 · gear=Disp:rage[是]
- Image `n281`  · xy=34,21 wh=89x89 · grp=groupSmallIcon · gear=Disp:LowHP[残血]
- Graph `skillEffNodeDown1`  · xy=34,21 wh=0x0 · grp=groupSmallIcon
- Image `imgFaceBg1`  · xy=34,22 wh=114x114 · grp=groupSmallIcon · gear=Disp:showHead[否]
- Component `loaderFace1`  · xy=34,22 wh=110x110 · grp=groupSmallIcon · gear=Disp:showHead[否]
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=110x110 · rel→loaderFace1
  - Graph `imgMask`  · xy=0,0 wh=110x110 · rel→loaderFace1
- extGLoader `imgFaceK1`  · data=gearIcon=1,2,3,4,5-ui://vvssl1deogb44p|ui://vvssl1den5674m|u… · icon=vvssl1den5674o · xy=35,21 wh=126x126 · grp=groupSmallIcon · gear=Disp:showHead[否],Icon:c1
- Graph `skillEffNodeTop1`  · xy=34,21 wh=0x0 · grp=groupSmallIcon
- Group `groupSmallIcon`  · xy=-28,-42 wh=126x126
- Image `n35`  · xy=19,-37 wh=36x36 · gear=Disp:bush[是]

---

## ForceInfo  `xmm158`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员,中立] `Tired`[隐藏,显示] `PointLine`[否,是] `soldierKind`[盾兵,弓兵,枪兵,骑兵] `isFighting`[未发生战斗,发生战斗] `PrgTime`[否,是] `IfDead`[否,是] `WarFree`[否,是] `showHead`[否,是]
- Image `imgLine`  · xy=0,0 wh=4x162 · gear=Disp:PointLine[是]
- Image `imgFaceBg`  · xy=0,-95 wh=114x114 · grp=groupHero · gear=Disp:showHead[否]
- Component `loaderFace`  · xy=0,-95 wh=110x110 · grp=groupHero · gear=Disp:showHead[否]
  - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=110x110 · rel→loaderFace
  - Graph `imgMask`  · xy=0,0 wh=110x110 · rel→loaderFace
- extGLoader `imgFaceK`  · data=gearIcon=1,2,3,4,5-ui://vvssl1den5674o|ui://vvssl1deogb44p|u… · icon=vvssl1den5674o · xy=0,-95 wh=126x126 · grp=groupHero · gear=Disp:showHead[否],Icon:c1
- ProgressBar `progressRetake`  · xy=0,-95 wh=76x76 · grp=groupHero · gear=Disp:PrgTime[是],Disp2:showHead
  - extGLoader `bar`  · icon=hz0pqm7nb7wwipkft6 · xy=0,0 wh=76x76 · rel→progressRetake
- Image `imgProgressBg`  · xy=0,-63 wh=64x8 · grp=groupHero
- ProgressBar `prgBlood`  · xy=-2,-63 wh=54x4 · grp=groupHero
  - Image `bar`  · xy=0,0 wh=54x4 · rel→prgBlood
- Image `imgSoldierBg`  · xy=33,-73 wh=50x50 · grp=groupHero · gear=Disp:showHead[否]
- extGLoader `imgSoldier`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nuyi9ipkfjd|ui://hz0pqm7nuyi9ip… · icon=hz0pqm7nuyi9ipkfjd · xy=33,-73 wh=36x36 · grp=groupHero · gear=Disp:showHead[否],Icon:soldierKind
- Group `groupHero`  · xy=-61,-156 wh=122x122 · grp=n15 · gear=Disp:isFighting[发生战斗]
- TextField `txtRetakeTime`  · xy=0,-75 wh=46x29 · grp=n15 · gear=Disp:PrgTime[是]
- Image `imgWarFree`  · data=src=ui/common/icon_mianzhang.png----<autogen-end>---- · xy=-56,-48 wh=42x42 · grp=n15 · gear=Disp:WarFree[是] · rel→txtName
- TextField `txtName`  · data=text=1101----<autogen-end>---- · xy=0,-48 wh=84x29 · grp=n15 · gear=Color:c1
- Image `imgDead`  · xy=0,-94 wh=66x66 · grp=n15 · gear=Disp:IfDead[是] · rel→txtName
- Graph `effDead`  · xy=0,-94 wh=0x0 · grp=n15 · gear=Disp:IfDead[是] · rel→txtName
- TextField `txtSoldierNum`  · xy=0,-27 wh=54x29 · grp=n15 · gear=Disp:isFighting[发生战斗],Color:c1
- Group `n15`  · xy=-77,-156 wh=138x143 · gear=XY:PointLine

---

## GodBeastBlood  `104v71w9zoam`

ctrl: `relation`[联盟,同盟,敌对,阵营] `kind`[玄武,白虎,麒麟] `Skill`[否,是] `ShouJi`[否,是] `clickOn`[否,是] `Stratagem`[隐藏,显示]
- Image `n10`  · xy=-118,-272 wh=301x26
- ProgressBar `proBlood`  · xy=-116,-250 wh=246x26  · ctrl: `relation`[联盟,同盟,敌对,阵营]
  - Image `n0`  · xy=0,0 wh=247x26 · rel→proBlood
  - extGLoader `bar`  · icon=vvssl1deccsb1w9zoax · xy=0,0 wh=247x26 · gear=Icon:relation · rel→proBlood
- Image `n7`  · xy=-163,-278 wh=72x62
- Image `n18`  · xy=-157,-278 wh=110x110 · gear=Disp:kind[玄武]
- Image `n20`  · xy=-157,-278 wh=110x110 · gear=Disp:kind[白虎]
- Image `n19`  · xy=-157,-278 wh=110x110 · gear=Disp:kind[麒麟]
- extGLoader `iconHead`  · icon=vvssl1demikw1w9zoam · xy=-128,-249 wh=110x110 · gear=Icon:kind
- TextField `txtName`  · xy=-97,-259 wh=281x32 · gear=Color:relation
- ProgressBar `proSkill`  · xy=-91,-220 wh=228x7 · gear=Disp:Skill[是]  · ctrl: `State`[准备,读条]
  - Image `bg`  · xy=0,0 wh=228x8 · rel→proSkill
  - Image `bar`  · xy=1,1 wh=113x6 · rel→proSkill
  - TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=65,23 wh=84x29 · grp=n4
  - TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=156,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
  - Group `n4`  · xy=23,8 wh=182x29 · rel→proSkill
- Image `n15`  · xy=-161,-276 wh=70x58 · gear=Disp:relation[敌对]
- Image `n16`  · xy=-161,-276 wh=70x58 · gear=Disp:relation[联盟]
- Image `n17`  · xy=-161,-276 wh=70x58 · gear=Disp:relation[同盟]
- Image `n23`  · xy=-161,-276 wh=70x58 · gear=Disp:relation[阵营]
- Image `n22`  · xy=-162,-275 wh=70x58 · gear=Disp:clickOn[是]
- Component `comShouJi`  · xy=-172,-282 wh=88x76 · gear=Disp:ShouJi[是]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Graph `ClickArea`  · xy=-160,-274 wh=65x53
- Button `BtnStrategyTag`  · xy=199,-259 wh=36x36 · gear=Disp:Stratagem[显示] · rel→txtName  · ctrl: `button`[up,down,over,selectedOver]
  - Graph `n4`  · xy=0,0 wh=30x30 · grp=groupBuffM
  - TextField `n5`  · text=策 · xy=2,-1 wh=26x32 · grp=groupBuffM
  - Image `n7`  · xy=0,0 wh=36x36 · grp=groupBuffM
  - Group `groupBuffM`  · xy=0,-1 wh=36x37
- RichTextField `txtBlood`  · xy=11,-234 wh=216x26

---

## GTroopsInfo  `6tkyg5f`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员,中立]
trans: `t0`
- TextField `txtName`  · data=text=1101----<autogen-end>---- · xy=0,-48 wh=92x32 · gear=Color:c1

---

## LevelIcon  `qo7l1w9zo89`

ctrl: `levelType`[白波贼,黄巾军,青州贼,蛮兵,兽甲蛮兵,蛮王营帐,黑山军,霸王甲上营,世界boss] `soldierKind`[盾兵,弓兵,枪兵,骑兵,集结头像]
- extGLoader `bg`  · data=gearIcon=0,1,2,3,4,6,7,8-ui://vvssl1dejbil36|ui://vvssl1desn… · icon=vvssl1dejbil36 · xy=0,26 wh=34x44 · gear=Icon:levelType
- extGLoader `icon`  · data=gearIcon=0,1,3,4,5,7-ui://hz0pqm7ntib0ipkfrb|ui://vvssl1dei3… · icon=hz0pqm7ntib0ipkfrb · xy=-13,12 wh=26x26 · gear=Disp:levelType[霸王甲上营],XY:levelType,Icon:levelType
- extGLoader `soliderIcon`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-13,12 wh=26x26 · gear=Disp:levelType[白波贼,黄巾军,青州贼,蛮兵,兽甲蛮兵,蛮王营帐,黑山军,世界boss],Color:levelType,Icon:soldierKind
- Image `n3`  · xy=-15,36 wh=31x20 · gear=Disp:levelType[白波贼,黄巾军,青州贼,蛮兵,兽甲蛮兵,蛮王营帐,黑山军,霸王甲上营]
- TextField `txtLevel`  · text=14 · xy=-11,31 wh=22x29 · gear=Disp:levelType[白波贼,黄巾军,青州贼,蛮兵,兽甲蛮兵,蛮王营帐,黑山军,霸王甲上营] · rel→n3

---

## MainInfo  `uim02a`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员,中立,阵营,失效（灰色）] `showName`[是,否] `LevelShow`[否,是] `WarFree`[否,是] `Ruin`[否,是] `Act`[否,是] `BuildType`[大城池,中城池,小城池,洛阳,一级州小镇,水战城池] `stele`[不显示倒计时,显示倒计时,天枢台倒计时] `ShowSide`[隐藏,显示S4阵营] `isPassGate`[不显示,显示] `SpArea`[隐藏,显示] `classics`[否,是] `RewardCity`[隐藏,显示] `CityProtect`[隐藏,显示] `WaterCity`[否,是] `MinXin`[无,有] `MinXinStage`[阶段1,阶段2,阶段3,阶段4,阶段5] `ClaimBan`[隐藏,显示]
- Image `imgBg1`  · xy=-1,44 wh=185x32 · rel→groupInfo
- Image `bgLv02`  · xy=-88,27 wh=46x34 · grp=groupLv · gear=Disp:BuildType[大城池]
- Image `bgLv03`  · xy=-88,27 wh=46x34 · grp=groupLv · gear=Disp:BuildType[洛阳]
- Image `bgLv`  · xy=-71,45 wh=34x34 · grp=groupLv · gear=Disp:BuildType[中城池,小城池,一级州小镇,水战城池]
- TextField `txtLv`  · data=text=5973----<autogen-end>---- · xy=-65,44 wh=26x32 · grp=groupLv
- Group `groupLv`  · xy=-88,27 wh=46x35 · grp=groupInfo · gear=Disp:LevelShow[是]
- Component `comSide`  · xy=-25,43 wh=33x30 · grp=groupInfo · gear=Disp:ShowSide[显示S4阵营],Disp2:showName  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- TextField `txtName`  · xy=-88,29 wh=175x32 · grp=groupName · gear=Color:c1
- extGLoader `iconMinXin`  · data=gearIcon=0,1,5,6,7-ui://vvssl1demmuz1w9zocc|ui://vvssl1demmu… · icon=vvssl1demmuz1w9zocc · xy=86,30 wh=25x25 · grp=groupName · gear=Disp:MinXin[有],Icon:MinXinStage
- Group `groupName`  · xy=-88,29 wh=175x32 · grp=groupInfo · gear=Disp:showName[是]
- Group `groupInfo`  · xy=-88,29 wh=175x32 · rel→imgBg1
- Image `imgTroopIcon`  · xy=-159,47 wh=24x24 · grp=groupTroops1
- TextField `txtTroops`  · data=text=3793----<autogen-end>---- · xy=-135,45 wh=14x29 · grp=groupTroops1
- Group `groupTroops1`  · xy=-171,30 wh=50x29 · gear=Disp:c1[自己]
- Image `imgWarFree`  · data=src=ui/common/icon_mianzhang.png----<autogen-end>---- · xy=-108,44 wh=42x42 · grp=groupWarFree · gear=Disp2:LevelShow · rel→groupInfo
- Image `imgWarFree4`  · xy=89,44 wh=56x31 · grp=groupWarFree2
- TextField `labelWarFree3`  · data=text=3391----<autogen-end>---- · xy=89,44 wh=56x36 · grp=groupWarFree2
- Graph `effBg`  · xy=89,44 wh=0x0 · grp=groupWarFree2
- Group `groupWarFree2`  · xy=61,26 wh=56x36 · grp=groupWarFree · gear=Disp2:LevelShow · rel→groupInfo
- Group `groupWarFree`  · xy=-129,23 wh=247x42 · gear=Disp:WarFree[是]
- Image `imgRuin`  · xy=100,45 wh=60x32 · grp=groupRuin
- TextField `labelRuin`  · data=text=1388----<autogen-end>---- · xy=100,44 wh=56x36 · grp=groupRuin
- Group `groupRuin`  · xy=70,26 wh=60x36 · gear=Disp:Ruin[是] · rel→groupInfo
- Image `n80`  · xy=-23,-38 wh=44x44 · gear=Disp:Act[是]
- Image `n84`  · xy=11,83 wh=254x24 · grp=groupStele
- TextField `labelStele`  · data=text=14429----gearText=2-text_14429-text_7663----<autogen-en… · text=开启倒计时： · xy=-140,83 wh=124x29 · grp=groupStele · gear=XY:stele,Text:stele
- TextField `txtStele`  · data=gearText=-none----<autogen-end>---- · text=2天11:21:21 · xy=75,83 wh=98x29 · grp=groupStele · gear=XY:stele,Text:stele
- Group `groupStele`  · xy=-140,68 wh=278x29 · gear=Disp:stele[显示倒计时,天枢台倒计时]
- List `listIcon`  → item: `ui://vvssl1deaw071w9zoc3`  · xy=-1,20 wh=127x34 · rel→imgBg1
- Image `n94`  · xy=33,63 wh=32x32 · grp=n100 · gear=Disp:isPassGate[显示] · rel→groupInfo
- Image `n98`  · xy=-1,64 wh=94x32 · grp=n97
- TextField `n96`  · data=text=13928----<autogen-end>---- · xy=44,80 wh=92x32 · grp=n97
- Group `n97`  · xy=-1,64 wh=94x32 · grp=n100 · gear=Disp2:SpArea
- Image `n101`  · xy=-1,64 wh=94x32 · grp=n103
- TextField `n102`  · data=text=14384----<autogen-end>---- · xy=44,80 wh=48x32 · grp=n103
- Group `n103`  · xy=-1,64 wh=94x32 · grp=n100 · gear=Disp:RewardCity[显示]
- Image `imgClassics`  · xy=97,67 wh=26x26 · grp=n100 · gear=Disp:classics[是]
- Image `imgWarFree1`  · xy=110,80 wh=26x26 · grp=n100 · gear=Disp:CityProtect[显示]
- Image `n105`  · xy=-1,69 wh=26x26 · grp=n100 · gear=Disp:WaterCity[是]
- Image `n107`  · xy=-1,69 wh=26x26 · grp=n100 · gear=Disp:ClaimBan[显示]
- Group `n100`  · xy=-1,69 wh=0x0 · rel→imgBg1

---

## prgBuildBlood  `b0jp19`

- Image `n2`  · xy=0,0 wh=176x14
- extGLoader `bar`  · icon=vvssl1deb1zd3j · xy=9,4 wh=158x6 · rel→

---

## prgRetake  `bev841`

- extGLoader `bar`  · icon=hz0pqm7nb7wwipkft6 · xy=0,0 wh=71x71 · rel→

---

## prgTankAttack  `uauq1w9zo8v`

ctrl: `relation`[自己,联盟成员,同盟成员,敌对]
- Image `bar`  · data=gearIcon=2,1,3-ui://vvssl1denv953h|ui://vvssl1denv953g|ui://… · xy=0,0 wh=72x72 · gear=Icon:relation

---

## prgTroopsCityHP  `szoh2b`

- Image `n2`  · xy=0,0 wh=100x12
- Image `bar`  · xy=0,1 wh=100x10

---

## prgTroopsHP  `kej10`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员]
- Image `imgBg`  · xy=0,0 wh=72x72 · rel→
- extGLoader `bar`  · data=gearIcon=1,2,3-ui://vvssl1denv953g|ui://vvssl1denv953h|ui://… · icon=vvssl1denv953c · xy=4,4 wh=64x64 · gear=Icon:c1

---

## prgTroopsMainHP  `b0jp18`

- Image `n2`  · xy=0,0 wh=238x26
- Image `bar`  · xy=0,0 wh=238x26

---

## Progress_boss  `qldl1w9zobc`

- Image `n0`  · xy=0,0 wh=313x28
- Image `bar`  · xy=1,2 wh=310x24 · rel→

---

## ProgressBar_Beast  `mikw1w9zoan`

ctrl: `relation`[联盟,同盟,敌对,阵营]
- Image `n0`  · xy=0,0 wh=186x26 · rel→
- extGLoader `bar`  · icon=vvssl1deccsb1w9zoax · xy=0,0 wh=186x26 · gear=Icon:relation · rel→

---

## ProgressBar_BeastSmall  `nt7o1w9zocg`

ctrl: `relation`[联盟,同盟,敌对,阵营]
- Image `n0`  · xy=0,0 wh=248x26 · rel→
- extGLoader `bar`  · icon=vvssl1deccsb1w9zoax · xy=0,-1 wh=248x26 · gear=Icon:relation · rel→
- TextField `txtBlood`  · xy=123,11 wh=47x29

---

## ProgressBar_Build_Hp  `t57d1w9zo9c`

ctrl: `colour`[红,蓝]
- Image `bg`  · xy=0,0 wh=60x8 · rel→
- Image `bar`  · xy=1,1 wh=58x6 · rel→

---

## ProgressBar_BuildWall_Hp  `k8dg1w9zo9u`

- Image `n0`  · xy=0,0 wh=48x18 · rel→
- Image `bar`  · xy=0,0 wh=48x18

---

## ProgressBar_Skill  `mikw1w9zoao`

ctrl: `State`[准备,读条]
- Image `bg`  · xy=0,0 wh=226x8 · rel→
- Image `bar`  · xy=1,1 wh=224x6 · rel→
- TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=64,23 wh=84x29 · grp=n4
- TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=155,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
- Group `n4`  · xy=22,8 wh=182x29 · rel→

---

## ProgressBarCity  `lxme1w9zo9f`

- Image `n13`  · xy=0,0 wh=54x8 · rel→
- Image `bar`  · xy=3,2 wh=44x4 · rel→

---

## ResGroundIcon  `e4kd52`

*(no children)*

---

## ResIcon  `sw9l48`

ctrl: `relation`[联盟,同盟,敌对,中立,自己] `Name`[显示,隐藏]
- TextField `txtName`  · xy=1,73 wh=160x29 · grp=groupMain · gear=Disp:Name[显示],Color:relation
- extGLoader `iconbgEquipment`  · data=gearIcon=1,2,3-ui://vvssl1de9i661w9zo7z|ui://vvssl1dei9fr1w9… · icon=vvssl1den5674h · xy=-123,48 wh=44x52 · grp=groupIcon · gear=Icon:relation
- extGLoader `iconEquipment`  · icon=vvssl1den5674i · xy=-119,53 wh=36x42 · grp=groupIcon
- Group `groupIcon`  · xy=-123,48 wh=44x52 · grp=groupEquipment
- Group `groupEquipment`  · xy=-123,48 wh=44x52 · grp=groupMain · rel→txtName
- Group `groupMain`  · xy=-123,48 wh=204x52

---

## SkillBuff  `jb1f4f`

ctrl: `c1`[]
trans: `out`
- extGLoader `imgSkill`  · icon=kpgahe2lmn8ofp · xy=0,0 wh=50x50

---

## SkillName  `in251d`

ctrl: `c1`[]
trans: `out`
- extGLoader `imgSkill`  · icon=kpgahe2lmn8ofp · xy=0,0 wh=50x50

---

## SubInfo  `rprw35`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员]
- Image `n14`  · xy=-79,-53 wh=158x28 · rel→txtName
- TextField `txtName`  · data=text=1101----<autogen-end>---- · xy=0,-39 wh=92x32 · gear=Disp:c1[敌对,联盟成员,自己,同盟成员],Color:c1

---

## TankAttack  `uauq1w9zo8u`

ctrl: `enough`[充足,不足] `attack`[显示,隐藏]
- Image `imgFaceBg`  · xy=-1,-89 wh=75x88 · grp=groupHero
- extGLoader `buildIcon`  · icon=vvssl1deofu11w9zo8y · xy=-32,-126 wh=61x61 · grp=groupHero
- ProgressBar `progressAttackCD`  · xy=0,-96 wh=72x72 · grp=groupHero  · ctrl: `relation`[自己,联盟成员,同盟成员,敌对]
  - Image `bar`  · data=gearIcon=2,1,3-ui://vvssl1denv953h|ui://vvssl1denv953g|ui://… · xy=0,0 wh=72x72 · gear=Icon:relation
- Image `n79`  · xy=0,-145 wh=90x22 · grp=groupHero · rel→n34
- TextField `n34`  · data=text=8379----<autogen-end>---- · xy=0,-146 wh=64x29 · grp=groupHero
- Group `groupHero`  · xy=-45,-160 wh=90x115 · grp=n15 · gear=Disp:attack[显示]
- Button `btnAdd`  · xy=-32,-127 wh=61x61 · grp=n15 · gear=Disp:attack[隐藏],Disp2:enough  · ctrl: `leader`[否,是] `button`[up,down]
  - Image `n53`  · xy=-1,5 wh=62x50 · grp=n59
  - Image `n55`  · xy=7,10 wh=48x40 · grp=n59
  - Graph `n57`  · xy=10,8 wh=60x4 · grp=n59
  - Group `n59`  · xy=-1,5 wh=71x50 · gear=Disp:leader[否]
  - Image `n58`  · xy=-1,5 wh=62x50 · grp=n60
  - Image `n61`  · xy=-4,-5 wh=126x126 · grp=n60
  - Group `n60`  · xy=-4,-5 wh=126x126 · gear=Disp:leader[是]
- Group `n15`  · xy=-45,-160 wh=90x115

---

## TankAttackCnt  `p3is1w9zoa6`

ctrl: `enough`[充足,不足]
- Image `n81`  · xy=-30,-92 wh=24x24 · grp=n15 · rel→n80
- TextField `n80`  · xy=8,-79 wh=33x29 · grp=n15 · gear=Color:enough
- Group `n15`  · xy=-30,-93 wh=55x29

---

## TankBlood  `qldl1w9zoba`

ctrl: `ShowAtt`[隐藏,显示] `Relation`[联盟,同盟,敌方,阵营] `ShowAmmo`[否,是] `enough`[充足,不足] `clickOn`[否,是]
- ProgressBar `progressBuild`  · xy=-97,-93 wh=246x24 · grp=groupBlood  · ctrl: `relation`[联盟,同盟,敌对,阵营]
  - Image `n0`  · xy=0,0 wh=247x24 · rel→progressBuild
  - extGLoader `bar`  · icon=vvssl1deccsb1w9zoax · xy=0,0 wh=247x26 · gear=Icon:relation · rel→progressBuild
- RichTextField `txtBlood`  · xy=44,-79 wh=216x26 · grp=groupBlood · rel→progressBuild
- Image `n53`  · xy=-93,-116 wh=241x26 · grp=n55 · rel→n55
- TextField `txtName`  · data=text=6559----<autogen-end>---- · xy=-40,-104 wh=64x29 · grp=n55 · gear=Color:Relation · rel→txtUnion
- TextField `txtUnion`  · xy=-78,-118 wh=40x29 · grp=n55 · gear=Color:Relation
- TextField `txtPlayerName`  · xy=18,-118 wh=140x29 · grp=n55 · gear=Color:Relation · rel→txtName
- Group `n55`  · xy=-93,-118 wh=251x29 · grp=groupBlood
- Image `n49`  · xy=-138,-121 wh=72x62 · grp=n52
- extGLoader `buildIcon`  · icon=vvssl1delz9u1w9zobr · xy=-134,-115 wh=62x50 · grp=n52 · gear=Disp:ShowAmmo[是]
- extGLoader `imgBoss`  · data=gearIcon=-----<autogen-end>---- · icon=vvssl1deveh51w9zobn · xy=-103,-90 wh=62x50 · grp=n52 · gear=Disp:ShowAmmo[否]
- Graph `SelArea`  · xy=-135,-117 wh=66x52 · grp=n52
- Button `btnAdd`  · xy=-133,-121 wh=61x61 · grp=n52 · gear=Disp:enough[不足]  · ctrl: `leader`[否,是] `button`[up,down]
  - Image `n53`  · xy=-1,5 wh=62x50 · grp=n59
  - Image `n55`  · xy=7,10 wh=48x40 · grp=n59
  - Graph `n57`  · xy=10,8 wh=60x4 · grp=n59
  - Group `n59`  · xy=-1,5 wh=71x50 · gear=Disp:leader[否]
  - Image `n58`  · xy=-1,5 wh=62x50 · grp=n60
  - Image `n61`  · xy=-4,-5 wh=126x126 · grp=n60
  - Group `n60`  · xy=-4,-5 wh=126x126 · gear=Disp:leader[是]
- Image `n56`  · xy=-136,-119 wh=70x58 · grp=n52 · gear=Disp:Relation[联盟]
- Image `n57`  · xy=-136,-119 wh=70x58 · grp=n52 · gear=Disp:Relation[同盟]
- Image `n51`  · xy=-136,-119 wh=70x58 · grp=n52 · gear=Disp:Relation[敌方]
- Image `n76`  · xy=-137,-118 wh=70x58 · grp=n52 · gear=Disp:clickOn[是]
- Image `n77`  · xy=-136,-119 wh=70x58 · grp=n52 · gear=Disp:Relation[阵营]
- Group `n52`  · xy=-138,-121 wh=72x62 · grp=groupBlood
- Group `groupBlood`  · xy=-138,-121 wh=296x62
- Image `n18`  · xy=-30,-67 wh=66x24 · grp=n47 · gear=Disp:ShowAtt[显示] · rel→groupBlood
- Image `iconSjsx`  · xy=-56,-65 wh=22x22 · grp=n47 · rel→txtCnt
- TextField `txtCnt`  · data=text=5590----<autogen-end>---- · xy=-19,-55 wh=33x29 · grp=n47
- Group `n47`  · xy=-63,-69 wh=66x29 · gear=Disp:ShowAtt[显示],Disp2:ShowAmmo · rel→groupAtk
- ProgressBar `n64`  · xy=-65,-59 wh=220x8 · gear=Disp:ShowAmmo[是]  · ctrl: `colour`[红,蓝]
  - Image `bg`  · xy=0,0 wh=220x8 · rel→n64
  - Image `bar`  · xy=1,1 wh=218x6 · rel→n64
- Image `n62`  · xy=-135,-68 wh=66x24 · grp=groupAtk
- Component `comTankAttack`  · xy=-101,23 wh=0x0 · grp=groupAtk  · ctrl: `enough`[充足,不足]
  - Image `n81`  · xy=-30,-92 wh=24x24 · grp=n15 · rel→n80
  - TextField `n80`  · xy=8,-79 wh=33x29 · grp=n15 · gear=Color:enough
  - Group `n15`  · xy=-30,-93 wh=55x29
- Group `groupAtk`  · xy=-135,-68 wh=66x91 · rel→n52
- Component `comShouji`  · xy=-146,-128 wh=88x76 · gear=Disp:ShowAtt[显示]  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Image `n72`  · xy=-102,-83 wh=55x16 · grp=groupZhuangTian · rel→n73
- TextField `n73`  · data=text=8379----<autogen-end>---- · xy=-102,-84 wh=49x23 · grp=groupZhuangTian
- Group `groupZhuangTian`  · xy=-129,-95 wh=55x23 · gear=Disp:ShowAmmo[是]

---

## TradeCaravanInfo  `h97n1w9zo87`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员,中立]
- TextField `txtTransportName`  · xy=1,-88 wh=124x29 · gear=Color:c1

---

## TroopsBlood  `na7e53`

ctrl: `Type`[,]
- ProgressBar `progressBuild`  · xy=0,-64 wh=176x14 · gear=Disp:Type[]
  - Image `n2`  · xy=0,0 wh=176x14
  - extGLoader `bar`  · icon=vvssl1deb1zd3j · xy=9,4 wh=158x6 · rel→progressBuild
- ProgressBar `progressBuildHp`  · xy=0,-64 wh=176x14 · gear=Disp:Type[]  · ctrl: `colour`[红,蓝]
  - Image `bg`  · xy=0,0 wh=176x10 · rel→progressBuildHp
  - Graph `bar`  · xy=8,3 wh=0x4 · gear=Color:colour · rel→progressBuildHp

---

## TroopsInfo  `xtmro`

- Graph `clickArea`  · xy=1,-3 wh=80x80

---

## TscAtkBuff  `k71p1w9zo9j`

- Image `bgAtk`  · xy=-66,-44 wh=155x31 · grp=n5
- Image `n1`  · xy=-90,-48 wh=40x40 · grp=n5
- TextField `txtCurAtk`  · text=2500 · xy=-51,-29 wh=53x34 · grp=n5
- TextField `txtBuff`  · text=(+20%) · xy=0,-29 wh=76x34 · grp=n5 · rel→txtCurAtk
- Group `n5`  · xy=-90,-48 wh=179x40

---

