# UnionCity  `ox1sqq2x`

## Assets

- **Atlas**: ``
- **Image**: `bg_city_map`, `bg_soldier_txk`, `bg_sp_soldiername`, `bg_union_sq_01`, `bg_union_sq_02`, `bg_unioncity_list_01`, `bg_unioncity_list_02`, `bg_zl`, `btn_down`, `btn_union_pl_00`, `btn_union_pl_01`, `icon_city_0`, `icon_city_1`, `icon_city_dian_00`, `icon_city_dian_01`, `icon_city_dian_02`, `icon_jxzhong`, `icon_ss`, `img_city_di`, `img_city_di2`, `img_city_map`, `soldier_tx`

---

## BtnBox2  `iri3ig`

ctrl: `button`[up,down]
- Image `n4`  · xy=0,0 wh=170x38 · gear=Disp:button[] · rel→
- Image `icon_01`  · xy=128,16 wh=16x9 · gear=Disp:button[down] · rel→n4
- Image `icon_02`  · xy=128,16 wh=16x9 · gear=Disp:button[up],Look:button · rel→n4
- TextField `title`  · text=标题字 · xy=85,19 wh=76x34 · rel→n4

---

## ButtonCheck  `iri3ic`

ctrl: `button`[up,down,over,selectedOver]
- Image `imgCheckUp`  · xy=22,22 wh=29x29 · gear=Disp:button[up,over]
- Image `imgCheckDown`  · xy=22,22 wh=29x29 · gear=Disp:button[down,selectedOver]

---

## ButtonCity  `iri3gp`

ctrl: `button`[up,down] `drop`[正常,放弃城市] `ArouseSoldier`[未开启,开启] `stage`[正攻击,正防守] `atWar`[否,是]
- Image `imgBg`  · xy=0,0 wh=303x66 · gear=Disp:button[up]
- Image `imgSelect`  · xy=0,0 wh=303x67 · gear=Disp:button[down]
- extGLoader `loaderCityImg`  · icon=ox1sqq2xiri3lb · xy=15,16 wh=40x30 · grp=groupCityInfo
- Image `n16`  · xy=0,43 wh=197x23 · grp=groupCityInfo · gear=Disp:drop[放弃城市]
- TextField `txtCityName`  · data=text=11438----<autogen-end>---- · xy=60,15 wh=52x34 · grp=groupCityInfo · gear=Color:button
- TextField `txtCityLv`  · text=Lv.8 · xy=153,15 wh=23x34 · grp=groupCityInfo · gear=Color:button · rel→txtCityName
- TextField `txtTime`  · text=12:00:00 · xy=97,41 wh=68x26 · grp=groupCityInfo · gear=Disp:drop[放弃城市]
- TextField `txt2`  · data=text=5545----<autogen-end>---- · xy=21,41 wh=76x26 · grp=groupCityInfo · gear=Disp:drop[放弃城市]
- TextField `txtTipsArouse`  · data=text=11455----<autogen-end>---- · xy=112,55 wh=104x29 · grp=groupCityInfo · gear=Disp:ArouseSoldier[开启]
- Group `groupCityInfo`  · xy=0,15 wh=197x54
- Component `comRedPoint`  · xy=293,9 wh=0x0
- Image `n20`  · xy=188,16 wh=107x34 · gear=Disp:atWar[是],Color:stage
- TextField `n19`  · data=text=5556----gearText=1,2-text_5556|text_5557----<autogen-en… · text=进攻中 · xy=204,16 wh=79x34 · gear=Disp:atWar[是],Text:stage

---

## ButtonCityTab  `iri3gq`

ctrl: `button`[up,down,reverse]
- Image `imgUp`  · xy=0,0 wh=150x50 · gear=Disp:button[up,reverse]
- Image `imgDown`  · xy=0,0 wh=150x50 · gear=Disp:button[down]
- TextField `title`  · xy=44,10 wh=62x29 · rel→

---

## ButtonNeedApply  `ljyduf`

ctrl: `button`[up,down]
- Image `n4`  · xy=0,0 wh=120x32 · gear=Disp:button[down]
- Image `n5`  · xy=0,0 wh=120x32 · gear=Disp:button[up]
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=36,0 wh=48x32 · gear=Color:button

---

## ButtonSoldier  `ljydu8`

ctrl: `lock`[已解锁,未解锁] `button`[up,down] `ifName`[是,否]
- Image `n35`  · xy=3,9 wh=92x90 · grp=groupBtn
- extGLoader `n34`  · icon=ox1sqq2xljydue · xy=14,0 wh=72x96 · grp=groupBtn
- Image `imgTittleBg`  · xy=5,84 wh=88x24 · grp=groupBtn · gear=Disp:ifName[是]
- TextField `txtLv`  · xy=18,81 wh=61x29 · grp=groupBtn · gear=Disp:ifName[是],Color:button
- Group `groupBtn`  · xy=3,0 wh=92x110

---

## ButtonTab  `wgb7u7`

ctrl: `Button`[up,down]
- Image `n9`  · xy=0,0 wh=226x46
- Image `n8`  · xy=0,0 wh=226x46 · gear=Disp:Button[up]
- Image `n2`  · xy=0,0 wh=226x46 · gear=Disp:Button[down,3] · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=89,7 wh=48x32 · gear=Color:Button · rel→
- Component `comRedPoint`  · xy=221,7 wh=0x0 · rel→

---

## ButtonTanhao  `iri3i6`

ctrl: `button`[up,down]
- Image `btn_tishi`  · xy=20,20 wh=50x50 · gear=Color:button · rel→

---

## ButtonUnionCiytXl  `iri3k1`

ctrl: `button`[up,down,selectedOver]
- Image `n0`  · xy=10,10 wh=29x21 · gear=Disp:button[up] · rel→
- Image `n2`  · xy=10,10 wh=29x21 · gear=Disp:button[down] · rel→

---

## ComBgPoint  `iri3ko`

- Image `bgPoint`  · xy=70,70 wh=164x164

---

## ComCityLocation  `iri3kn`

- Graph `n0`  · xy=10,10 wh=20x20

---

## ComCityMember  `iri3jk`

ctrl: `c1`[自己,别人] `otherMember`[主城,地基,地基建设前往] `stage`[其他成员,暂无成员] `ApplyAuth`[可入驻,不可入驻] `cd`[未在冷却,冷却中]
- Image `n23`  · xy=0,0 wh=921x92
- RichTextField `txtMemberName`  · data=text=1180----<autogen-end>---- · xy=127,45 wh=136x32 · grp=groupMember · gear=Disp:stage[3,其他成员],Color:c1
- Component `comTouXiang`  · xy=86,46 wh=110x110 · grp=groupMember · gear=Disp:stage[3,其他成员]  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comTouXiang
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comTouXiang
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comTouXiang
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtNone`  · data=text=5666----<autogen-end>---- · xy=131,45 wh=92x32 · grp=groupMember · gear=Disp:stage[暂无成员]
- Group `groupMember`  · xy=31,-9 wh=232x110
- RichTextField `txtCity`  · data=text=2159----gearText=1,4-text_3893|text_1020-text_2159----<… · text=主城 · xy=820,44 wh=48x32 · grp=groupCity · gear=Disp:otherMember[主城,地基],Color:c1,Text:otherMember
- Image `n7`  · xy=759,43 wh=60x36 · grp=groupCity · gear=Disp:otherMember[地基],XY:otherMember
- Image `n8`  · xy=794,43 wh=40x30 · grp=groupCity · gear=Disp:otherMember[主城],XY:otherMember
- RichTextField `txtGo`  · data=text=6803----<autogen-end>---- · xy=809,28 wh=114x32 · grp=groupCity · gear=Disp:otherMember[地基建设前往],Color:c1
- RichTextField `txtGoTime`  · xy=809,66 wh=84x32 · grp=groupCity · gear=Disp:otherMember[地基建设前往],Color:c1
- Group `groupCity`  · xy=729,12 wh=139x70 · gear=Disp:stage[3,其他成员]
- RichTextField `txtPosition`  · xy=380,45 wh=59x32 · grp=groupPosition · gear=Disp:stage[3,其他成员],Color:c1
- RichTextField `txtPosition1`  · xy=381,45 wh=59x32 · grp=groupPosition · gear=Disp:stage[暂无成员]
- Group `groupPosition`  · xy=350,29 wh=60x32
- RichTextField `txtPowerPoints0`  · data=text=4037----<autogen-end>---- · xy=589,47 wh=15x32 · grp=groupPowerPoints · gear=Disp:stage[暂无成员]
- RichTextField `txtPowerPoints`  · xy=588,45 wh=49x32 · grp=groupPowerPoints · gear=Disp:stage[3,其他成员],Color:c1
- Group `groupPowerPoints`  · xy=563,29 wh=49x34
- TextField `txtCd`  · data=text=3412----<autogen-end>---- · xy=809,24 wh=76x34 · grp=groupCd
- TextField `txtCdTime`  · text=20:20:20 · xy=809,65 wh=91x34 · grp=groupCd
- Group `groupCd`  · xy=763,7 wh=91x75 · gear=Disp:cd[冷却中]
- Button `btnRuzhu`  · data=title=3394----<autogen-end>---- · title=入驻 · xy=809,47 wh=144x48 · grp=groupApply · gear=Disp2:ApplyAuth  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnRuzhu
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnRuzhu
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→btnRuzhu
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=入驻 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnRuzhu
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- TextField `n29`  · data=text=11616----<autogen-end>---- · xy=809,47 wh=100x34 · grp=groupApply · gear=Disp:ApplyAuth[不可入驻]
- Group `groupApply`  · xy=737,23 wh=144x48 · gear=Disp:stage[暂无成员],Disp2:cd

---

## ComCityMemberApply  `iri3kl`

ctrl: `VerrifyState`[待审批,已审批]
- Image `n23`  · xy=0,0 wh=879x92
- RichTextField `txtMemberName`  · data=text=1180----<autogen-end>---- · xy=127,45 wh=136x32 · grp=groupMember
- Component `comTouXiang`  · xy=86,46 wh=110x110 · grp=groupMember  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comTouXiang
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comTouXiang
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comTouXiang
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- Group `groupMember`  · xy=31,-9 wh=232x110
- Button `btnReject`  · data=title=2565----<autogen-end>---- · title=拒绝 · xy=656,22 wh=82x46 · grp=groupVerify · gear=Disp:VerrifyState[待审批]  · ctrl: `button`[up,down,disable] `size`[20,18]
  - Image `n8`  · xy=0,0 wh=82x46 · gear=Disp:button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=82x46 · gear=Disp:button[up,down] · rel→btnReject
  - TextField `title`  · text=拒绝 · xy=8,8 wh=65x31 · gear=Disp:button[up,down,2,disable],Color:button,FontSz:size · rel→btn_blue_00
- Button `btnAgree`  · data=title=1466----<autogen-end>---- · title=同意 · xy=752,22 wh=82x46 · grp=groupVerify · gear=Disp:VerrifyState[待审批]  · ctrl: `button`[up,down,disable] `style`[黄,灰] `size`[20,18]
  - Image `n8`  · xy=0,0 wh=82x46 · gear=Disp:button[disable],Disp2:style
  - Image `btn_yellow_00`  · xy=0,0 wh=82x46 · gear=Disp:button[up,down],Disp2:style · rel→btnAgree
  - TextField `title`  · text=同意 · xy=7,7 wh=67x32 · gear=Disp:button[up,down,2,disable],Color:button,FontSz:size · rel→btn_yellow_00
- Button `btnCancle`  · data=title=7417----<autogen-end>---- · title=撤销权限 · xy=673,22 wh=144x48 · grp=groupVerify · gear=Disp:VerrifyState[已审批]  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=144x48 · gear=Disp:Button[up,down] · rel→btnCancle
  - TextField `title`  · text=撤销权限 · xy=8,7 wh=129x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnCancle
  - Component `comRedPoint`  · xy=140,3 wh=0x0 · rel→btnCancle
- Group `groupVerify`  · xy=656,22 wh=178x48
- RichTextField `txtPowerPoints`  · xy=451,45 wh=47x32

---

## ComCityMemberCity  `iri3jl`

ctrl: `IfSelect`[否,是] `otherMember`[主城,地基,地基建设中] `stage`[其他成员,暂无成员] `ApplyAuth`[已有权限,无权限] `cd`[未在冷却,冷却中]
- Image `n33`  · xy=0,0 wh=488x66
- extGLoader `imgBg`  · data=gearIcon=0,1-|ui://ox1sqq2xiri3sg----<autogen-end>---- · xy=0,0 wh=488x66 · gear=Icon:IfSelect
- Image `n34`  · xy=0,0 wh=488x66 · gear=Disp:stage[暂无成员],Disp2:IfSelect
- RichTextField `txtMemberName`  · data=text=1180----<autogen-end>---- · xy=88,32 wh=124x29 · grp=groupMember · gear=Disp:stage[3,其他成员],Color:IfSelect
- TextField `txtNone`  · data=text=5666----<autogen-end>---- · xy=88,32 wh=84x29 · grp=groupMember · gear=Disp:stage[暂无成员],Color:IfSelect
- Group `groupMember`  · xy=26,17 wh=124x29
- RichTextField `txtCity`  · data=text=1020----gearText=1,5-text_3893|text_1020-text_2159----<… · text=主城 · xy=405,32 wh=44x29 · grp=groupCity · gear=Disp:otherMember[主城,地基],Color:IfSelect,Text:otherMember
- Image `n7`  · xy=391,32 wh=38x27 · grp=groupCity · gear=Disp:otherMember[地基]
- Image `n8`  · xy=391,32 wh=40x30 · grp=groupCity · gear=Disp:otherMember[主城]
- RichTextField `txtGo`  · data=text=6803----<autogen-end>---- · xy=414,23 wh=104x29 · grp=groupCity · gear=Disp:otherMember[地基建设中],Color:IfSelect
- RichTextField `txtGoTime`  · xy=414,42 wh=83x32 · grp=groupCity · gear=Disp:otherMember[地基建设中],Color:IfSelect
- Group `groupCity`  · xy=362,8 wh=107x49 · gear=Disp:stage[3,其他成员]
- RichTextField `txtPosition`  · xy=252,32 wh=54x29 · grp=groupPosition · gear=Disp:stage[3,其他成员],Color:IfSelect
- RichTextField `txtPosition1`  · xy=252,32 wh=54x29 · grp=groupPosition · gear=Disp:stage[暂无成员],Color:IfSelect
- Group `groupPosition`  · xy=225,17 wh=54x29
- Graph `clickarea`  · xy=0,0 wh=488x66
- TextField `txtCd`  · data=text=3412----<autogen-end>---- · xy=409,20 wh=64x29 · grp=groupCd
- TextField `txtCdTime`  · text=20:20:20 · xy=409,49 wh=77x29 · grp=groupCd
- Group `groupCd`  · xy=370,5 wh=77x58 · gear=Disp:cd[冷却中]
- Button `btnApply`  · data=title=3394----<autogen-end>---- · title=入驻 · xy=371,10 wh=82x46 · grp=groupApply · gear=Disp:ApplyAuth[已有权限]  · ctrl: `button`[up,down,disable] `style`[黄,灰] `size`[20,18]
  - Image `n8`  · xy=0,0 wh=82x46 · gear=Disp:button[disable],Disp2:style
  - Image `btn_yellow_00`  · xy=0,0 wh=82x46 · gear=Disp:button[up,down],Disp2:style · rel→btnApply
  - TextField `title`  · text=入驻 · xy=7,7 wh=67x32 · gear=Disp:button[up,down,2,disable],Color:button,FontSz:size · rel→btn_yellow_00
- TextField `txtNoneApply`  · data=text=11616----<autogen-end>---- · xy=412,32 wh=84x29 · grp=groupApply · gear=Disp:ApplyAuth[无权限],Color:IfSelect
- Group `groupApply`  · xy=370,10 wh=84x46 · gear=Disp:stage[暂无成员],Disp2:cd

---

## ComPointState  `iri3km`

ctrl: `State`[未入驻,已有入驻,我的入驻]
- extGLoader `n1`  · data=gearIcon=1,2-ui://ox1sqq2xiri3se|ui://ox1sqq2xiri3sf----<aut… · icon=ox1sqq2xiri3sd · xy=0,0 wh=14x14 · gear=Icon:State

---

## ComSubParent  `iri3u4`

*(no children)*

---

## Progress_Round  `iri3kd`

- Image `bg`  · xy=74,74 wh=87x62
- Image `barBg`  · xy=75,70 wh=74x74 · rel→
- extGLoader `bar`  · icon=hz0pqm7n846mlm89za · xy=75,70 wh=74x74
- TextField `txtTime`  · text=00:00:00 · xy=75,83 wh=71x26 · rel→
- TextField `txtTitle`  · data=text=12006----<autogen-end>---- · xy=75,60 wh=58x26 · rel→

---

## ProgressBar_BuildHp  `iri3ih`

- Graph `n0`  · xy=0,0 wh=126x9 · rel→
- Graph `bar`  · xy=1,1 wh=124x7 · rel→
- TextField `n2`  · text=1234 · xy=63,4 wh=34x24 · grp=groupNum
- Group `groupNum`  · xy=46,-8 wh=34x24 · rel→

---

## UnionCityMemberList  `iri3t6`

ctrl: `AuthState`[未申请,申请中,有入驻权限] `authset`[审批入驻,无需审批]
- Image `imgListBg`  · xy=-40,-120 wh=1580x960 · rel→
- List `listMember`  → item: `ui://ox1sqq2xiri3jl`  · xy=763,159 wh=488x493 · grp=n232 · rel→
- Image `n254`  · xy=761,105 wh=492x6 · grp=n265
- TextField `txtCityMember`  · data=text=12004----<autogen-end>---- · xy=1085,71 wh=87x34 · grp=n265 · rel→txtCityMemberNum
- TextField `txtCityMemberNum`  · text=13/30 · xy=1166,71 wh=75x34 · grp=n265
- TextField `n256`  · data=text=12005----<autogen-end>---- · xy=769,65 wh=148x49 · grp=n265
- Group `n265`  · xy=761,65 wh=492x49 · grp=n232 · rel→
- Button `n257`  · data=title=2455----<autogen-end>---- · title=成员 · xy=763,119 wh=170x36 · grp=n266  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=170x36 · gear=Disp:bg[有底] · rel→n257
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=成员 · xy=24,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Button `n258`  · data=title=6792----<autogen-end>---- · title=驻地编号 · xy=933,119 wh=164x36 · grp=n266  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=164x36 · gear=Disp:bg[有底] · rel→n258
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=驻地编号 · xy=21,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Button `n259`  · data=title=2824----<autogen-end>---- · title=操作 · xy=1097,119 wh=154x36 · grp=n266  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=154x36 · gear=Disp:bg[有底] · rel→n259
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=操作 · xy=16,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Group `n266`  · xy=763,119 wh=488x36 · grp=n232 · rel→
- Graph `n260`  · xy=763,661 wh=489x44 · grp=n267
- Button `btnApply`  · data=title=6794----<autogen-end>---- · title=申请入驻 · xy=1109,659 wh=144x48 · grp=n267 · gear=Disp:AuthState[未申请]  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnApply
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnApply
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→btnApply
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=申请入驻 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnApply
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- Image `n268`  · xy=1112,661 wh=140x44 · grp=n267 · gear=Disp:AuthState[申请中]
- Image `n269`  · xy=1112,661 wh=140x44 · grp=n267 · gear=Disp:AuthState[有入驻权限]
- TextField `txtApplyAuth`  · data=text=6793----<autogen-end>---- · xy=780,667 wh=114x32 · grp=n267
- TextField `txtAuthState`  · data=text=5539----gearText=1-text_5540-text_5539----<autogen-end>… · text=审批入驻 · xy=882,667 wh=70x32 · grp=n267 · gear=Text:authset
- TextField `txtApplyState`  · data=text=6800----gearText=0-text_6801-text_6800----<autogen-end>… · text=申请中 · xy=1182,683 wh=52x34 · grp=n267 · gear=Disp:AuthState[申请中,有入驻权限],Color:AuthState,Text:AuthState
- Group `n267`  · xy=763,659 wh=490x48 · grp=n232 · rel→
- Group `n232`  · xy=761,65 wh=492x642
- Image `n261`  · xy=0,373 wh=449x347 · grp=n250
- Component `bgPoint`  · xy=132,585 wh=140x140 · grp=n250
  - Image `bgPoint`  · xy=70,70 wh=164x164
- TextField `n246`  · data=text=6798----<autogen-end>---- · xy=117,467 wh=30x36 · grp=n250
- TextField `n247`  · data=text=6796----<autogen-end>---- · xy=117,667 wh=30x36 · grp=n250
- TextField `n248`  · data=text=6797----<autogen-end>---- · xy=19,567 wh=30x36 · grp=n250
- TextField `n249`  · data=text=6795----<autogen-end>---- · xy=214,567 wh=30x36 · grp=n250
- Group `n250`  · xy=0,373 wh=449x347 · rel→
- Label `labelTitlePanel`  · data=title=12005----<autogen-end>---- · title=驻地详情 · xy=0,0 wh=1280x70 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→labelTitlePanel
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→labelTitlePanel
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=驻地详情 · xy=122,6 wh=60x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=206,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→labelTitlePanel
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→labelTitlePanel  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n9`  · xy=1,1 wh=162x32 · rel→title
    - TextField `title`  · data=text=15395----<autogen-end>---- · xy=54,1 wh=92x32
    - Image `n8`  · xy=23,4 wh=28x24
  - Button `ls`  · icon=hz0pqm7nmono39 · xy=1281,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,17],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7ncrib49 · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `mt`  · xy=1281,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,建造地基],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7nssacipkfkj · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `tk`  · icon=hz0pqm7nmono3a · xy=1401,5 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - Image `icon`  · xy=19,22 wh=40x40 · gear=XY:State,Size:State
    - TextField `quantity`  · data=text=4037----gearText=1,6-text_4037|none----<autogen-end>---… · text=- · xy=36,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,20 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State · rel→icon
  - Button `coin`  · icon=hz0pqm7ncrib4n · xy=1521,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,建造地基],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[个人资源,联盟资源]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `icon`  · data=gearIcon=1-ui://hz0pqm7nwxwtlm8a0e----<autogen-end>---- · icon=hz0pqm7ncrib4n · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:Type
    - TextField `quantity`  · data=text=4037----gearText=1,4-text_4037|none----<autogen-end>---… · text=- · xy=37,23 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Component `ybtec`  · xy=1641,5 wh=150x50 · grp=groupPersonalRes · gear=Disp:resources[仅资源],Disp2:Transparency  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=142x24 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→ybtec
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yu_reak`  · xy=1281,5 wh=150x50 · grp=groupPersonalRes · gear=Disp:resources[仅资源,S4+征兵],Disp2:Transparency  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=1,22 wh=142x24 · gear=Size:add
    - Image `n1`  · xy=15,19 wh=50x50 · rel→yu_reak
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `acc`  · xy=1281,7 wh=150x43 · grp=groupPersonalRes · gear=Disp:accelerateType[建筑加速,科技加速,征兵加速],Disp2:Transparency  · ctrl: `accelerateType`[建筑加速,科技加速,征兵加速]
    - Image `n140`  · xy=1,8 wh=146x24 · grp=groupAcce
    - TextField `n133`  · text=00:00:00 · xy=34,5 wh=78x29 · grp=groupAcce
    - Image `n138`  · xy=8,10 wh=20x20 · grp=groupAcce
    - Group `groupAcce`  · xy=1,5 wh=146x29 · grp=n156 · gear=Disp:accelerateType[建筑加速,科技加速,征兵加速]
    - Group `n156`  · xy=1,5 wh=146x29
    - Button `n153`  · xy=110,-1 wh=43x43 · rel→n133  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n0`  · xy=6,6 wh=31x31 · rel→n153
      - Component `comRedPoint`  · xy=33,10 wh=0x0 · rel→n153
  - Group `groupPersonalRes`  · xy=1281,4 wh=0x0 · grp=n50 · rel→n49
  - Component `Fangshi`  · xy=1281,4 wh=150x44 · grp=n50 · gear=Disp:resources[钱庄]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7ntt0dipkffg · xy=14,20 wh=40x40
  - Component `db`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[福利商城],Disp2:rechargeCost
    - Image `n6`  · xy=65,22 wh=126x24
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7ni0e11w9zonj · xy=16,20 wh=40x40
  - Component `wjj`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[大卡池卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nmxawlm8a2y · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `zwd`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[大卡池专武卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=34,22 wh=86x32 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7n9s6u1w9zok9 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `zwx`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[小卡池专武卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=34,22 wh=86x32 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nngo41w9zokk · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `chapterpool`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[主线卡池和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7np2pw1w9zoo3 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `seasonpool`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[赛季卡池和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=8j9fnm87og0qvb3q71 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `sbj`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[小卡池卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n8`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - Image `n9`  · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
    - TextField `quantity`  · text=9999999999 · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
  - Component `zxl`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[新手卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nc6gi1w9zoh2 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `jinqi`  · xy=1281,4 wh=150x50 · grp=n49 · gear=Disp:resources[福利商店每日礼包页面]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→jinqi
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yb`  · xy=1281,4 wh=150x50 · grp=n49 · gear=Disp:resources[全资源,仅元宝,大卡池卷和元宝,小卡池卷和元宝,新手卷和元宝,特效抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,福利商城,主线卡池和元宝,赛季卡池和元宝,福利商店每日礼包页面,bp兑换商店,步定乾坤活动,台湾限定商店1088]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→yb
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yb_reak`  · xy=1431,4 wh=150x50 · grp=n49 · gear=Disp:resources[全资源,仅元宝,大卡池卷和元宝,小卡池卷和元宝,新手卷和元宝,特效抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,福利商城,主线卡池和元宝,赛季卡池和元宝,福利商店每日礼包页面,bp兑换商店,步定乾坤活动,台湾限定商店1088,cg皮肤抽取,星石抽取]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=1,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=15,19 wh=50x50 · rel→yb_reak
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `jfjf`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[心愿招募]  · ctrl: `c1`[将符积分,专武积分] `add`[无加号,有加号]
    - Image `n6`  · xy=65,22 wh=144x24
    - Button `btnAdd`  · xy=-18,8 wh=154x36 · gear=Disp:add[有加号] · rel→jfjf  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,4 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7nv6dm1w9zokb----<autogen-end>---- · icon=hz0pqm7nwni81w9zok1 · xy=7,21 wh=52x52 · gear=Icon:c1
    - Button `btnWeaponStore`  · xy=99,-6 wh=56x56 · gear=Disp:c1[专武积分]  · ctrl: `button`[up,down]
      - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWeaponStore
  - Component `lcjf`  · xy=1731,4 wh=150x44 · grp=n49 · gear=Disp:resources[福利商城,福利商店每日礼包页面]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7npp8s1w9zoit · xy=15,25 wh=40x40
  - Component `givegift_s`  · xy=1281,5 wh=150x44 · grp=n49 · gear=Disp:resources[礼赠月卡]  · ctrl: `type`[小月卡,大月卡]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=81,21 wh=73x29
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7ncia71w9zomm----<autogen-end>---- · icon=hz0pqm7ncia71w9zoml · xy=17,20 wh=40x40 · gear=Icon:type
  - Component `givegift_l`  · xy=1431,5 wh=150x44 · grp=n49 · gear=Disp:resources[礼赠月卡]  · ctrl: `type`[小月卡,大月卡]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=81,21 wh=73x29
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7ncia71w9zomm----<autogen-end>---- · icon=hz0pqm7ncia71w9zomm · xy=17,20 wh=40x40 · gear=Icon:type
  - Component `jl`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[精力相关]
    - Image `n6`  · xy=65,22 wh=126x24
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nh03s1w9zonm · xy=16,22 wh=40x40
    - Button `btnWeaponStore`  · xy=97,-6 wh=56x56  · ctrl: `button`[up,down]
      - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWeaponStore
  - Component `comyy`  · xy=1581,4 wh=150x44 · grp=n49 · gear=Disp:resources[bp兑换商店]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=-6,0 wh=40x40
  - Component `comjy`  · xy=1731,6 wh=150x44 · grp=n49 · gear=Disp:resources[bp兑换商店]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=-6,-1 wh=40x40
  - Component `zyj`  · xy=1281,6 wh=150x44 · grp=n49 · gear=Disp:resources[战意技洗练]  · ctrl: `cost`[显示,隐藏] `type`[隐身,陷坑,无敌护盾,穿透矛,禁锢箭,英魂附体,无畏冲锋,治愈]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nigbc1w9zorj · xy=5,5 wh=114x114 · gear=Icon:type
  - Component `n265`  · xy=1581,4 wh=150x44 · grp=n49 · gear=Disp:resources[步定乾坤活动]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=0,5 wh=36x34
  - Component `n266`  · xy=1581,3 wh=150x44 · grp=n49 · gear=Disp:resources[台湾限定商店1088]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=0,5 wh=114x114
  - Component `shipGZ`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[战船部件改造]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nigbc1w9zorr · xy=5,5 wh=114x114 · gear=Disp:cost[显示]
  - Component `n284`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[士兵装备打造积分]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7nleeu1w9zorw · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `shipRageXL`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[战船图纸洗练]  · ctrl: `cost`[显示,隐藏] `type`[贯日刃,定军矢,战魂引,巨石,反伤盾,火箭,毒雾,加速盾]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nh5ln1w9zos8 · xy=5,5 wh=114x114 · gear=Icon:type
  - Component `n287`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[钓鱼鱼饵]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7niigj1w9zos7 · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `comRefine`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[洗炼道具]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7nigbc1w9zorq · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `comJewelRaffle`  · xy=1431,4 wh=150x44 · grp=n49 · gear=Disp:resources[星石抽取]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=8j9fnm87nfyb1sefwfo · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
    - Button `btnAdd`  · xy=-19,4 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→labelTitlePanel
  - Component `GiftRes_2`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[特效抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok2 · xy=14,20 wh=40x40
  - Component `GiftRes_1`  · xy=1451,3 wh=150x44 · grp=n185 · gear=Disp:resources[特效抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok5 · xy=11,21 wh=40x40
  - Component `GiftRes_3`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[主城外观抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok3 · xy=17,20 wh=40x40
  - Component `GiftRes_4`  · xy=1451,3 wh=150x44 · grp=n185 · gear=Disp:resources[主城外观抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nsx651w9zori · xy=19,20 wh=40x40
  - Component `GiftRes_5`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[cg皮肤抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nsx651w9zori · xy=19,20 wh=40x40
  - Group `n185`  · xy=1281,3 wh=0x0 · grp=n50
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→labelTitlePanel
  - Button `btbJuntuan`  · icon=hz0pqm7nmono39 · xy=1259,2 wh=120x45 · grp=groupZB · gear=Disp:resources[S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[盾兵虎符,弓兵兵符,骑兵兵符,军团虎符]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=65,23 wh=14x29 · gear=Color:enough,Text:State
    - Image `n7`  · xy=-4,8 wh=33x32 · gear=Disp:Type[盾兵虎符]
    - Image `n9`  · xy=-4,8 wh=33x32 · gear=Disp:Type[弓兵兵符]
    - Image `n11`  · xy=-4,8 wh=33x32 · gear=Disp:Type[骑兵兵符]
    - Image `n12`  · xy=0,7 wh=33x32 · gear=Disp:Type[军团虎符]
  - Button `btbBingFu`  · icon=hz0pqm7nmono39 · xy=1259,2 wh=120x45 · grp=groupZB · gear=Disp:resources[S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[盾兵虎符,弓兵兵符,骑兵兵符,军团虎符]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=65,23 wh=14x29 · gear=Color:enough,Text:State
    - Image `n7`  · xy=-4,8 wh=33x32 · gear=Disp:Type[盾兵虎符]
    - Image `n9`  · xy=-4,8 wh=33x32 · gear=Disp:Type[弓兵兵符]
    - Image `n11`  · xy=-4,8 wh=33x32 · gear=Disp:Type[骑兵兵符]
    - Image `n12`  · xy=0,7 wh=33x32 · gear=Disp:Type[军团虎符]
  - Button `btbZizhong`  · icon=hz0pqm7nmono39 · xy=1259,3 wh=120x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵],Disp2:showZizhong  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=8j9fnm87clac1sefwe1 · xy=18,24 wh=32x32 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `btbFood`  · icon=hz0pqm7nmono39 · xy=1379,2 wh=120x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7ncrib49 · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `btbLeftYbb`  · xy=1499,2 wh=121x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,S4+征兵,仅显示预备兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
    - Image `n6`  · xy=5,9 wh=28x28
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→labelTitlePanel
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→labelTitlePanel
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→labelTitlePanel  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→labelTitlePanel  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Component `n248`  · xy=1259,35 wh=150x44 · grp=groupUnion · gear=Disp:resources[建造烽火台（征工令）]  · ctrl: `cost`[显示,隐藏]
    - Image `n5`  · xy=67,22 wh=114x24 · gear=Disp:cost[显示]
    - Image `n6`  · xy=20,21 wh=40x40 · gear=Disp:cost[显示]
    - TextField `quantity`  · text=1/3 · xy=107,22 wh=30x29 · gear=Disp:cost[显示]
  - Button `lmlc`  · xy=1259,34 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7no6x8ipkfuu · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `lmmc`  · xy=1409,34 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源,建造烽火台（征工令）,建造烽火台眼]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7no6x8ipkfuv · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `lmtb`  · xy=1499,34 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7nwxwtlm8a0e · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Group `groupUnion`  · xy=1259,34 wh=0x0 · rel→labelTitlePanel
  - Image `n74`  · xy=708,23 wh=170x24 · grp=n214
  - Button `btnContriTips`  · xy=834,8 wh=56x56 · grp=n214  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnContriTips
  - TextField `txtContriCnt`  · text=99999999 · xy=795,35 wh=99x34 · grp=n214
  - extGLoader `iconContri`  · icon=hz0pqm7nytlhlm89zr · xy=707,14 wh=40x40 · grp=n214
  - Graph `guide1`  · xy=708,13 wh=172x43 · grp=n214 · rel→btnContriTips
  - Group `n214`  · xy=707,8 wh=183x56 · grp=groupContri
  - ProgressBar `proDailyLimit`  · xy=1082,21 wh=149x26 · grp=groupContri
    - Graph `imgBlueBg`  · xy=0,0 wh=149x26 · rel→proDailyLimit
    - Graph `bar`  · xy=1,1 wh=74x24 · rel→proDailyLimit
  - TextField `n218`  · data=text=11234----<autogen-end>---- · xy=1079,34 wh=92x32 · grp=groupContri
  - TextField `txtDailyLimit`  · text=15000/15000 · xy=1156,34 wh=141x32 · grp=groupContri
  - Group `groupContri`  · xy=707,8 wh=524x56 · gear=Disp:resources[贡献商店] · rel→labelTitlePanel
  - extGLoader `n226`  · icon=25tg4wtvoczvipkfmx · xy=1255,69 wh=106x106 · grp=n223 · rel→n222
  - TextField `n222`  · data=text=11235----<autogen-end>---- · xy=1540,86 wh=246x32 · grp=n223
  - Group `n223`  · xy=1255,69 wh=285x106 · grp=groupSpStr
  - TextField `txtOwnCnt4`  · text=999999 · xy=1600,102 wh=69x32 · grp=groupSpStr
  - Group `groupSpStr`  · xy=1255,69 wh=345x106 · grp=groupSteel · gear=Disp:resources[武将装备-打造专武,武将装备专武强化]
  - Component `comStrStone`  · xy=1255,34 wh=193x44 · grp=groupSteel · gear=Disp:resources[武将装备-强化装备,武将装备-详情]
    - Image `n6`  · xy=-9,22 wh=200x24 · rel→n1
    - extGLoader `n1`  · icon=hz0pqm7nvvnv1w9zog9 · xy=-6,21 wh=40x40 · rel→n8
    - TextField `txtOwnCnt`  · text=9999999 · xy=160,22 wh=80x32
    - TextField `n8`  · data=text=8370----<autogen-end>---- · xy=4,22 wh=70x32 · rel→txtOwnCnt
    - Button `btnAdd`  · xy=41,2 wh=150x50  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,11 wh=20x20 · gear=Color:button · rel→btnAdd
  - Component `comChangeStone`  · xy=1468,34 wh=220x44 · grp=groupSteel · gear=Disp:resources[武将装备-详情]
    - Image `n6`  · xy=2,22 wh=211x24
    - extGLoader `n1`  · icon=hz0pqm7nwts21w9zogy · xy=11,21 wh=40x40
    - TextField `n8`  · data=text=8371----<autogen-end>---- · xy=33,22 wh=70x32
    - Button `btnAdd`  · xy=66,2 wh=150x50  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=190,22 wh=80x32
  - Group `groupSteel`  · xy=1255,34 wh=0x0 · rel→labelTitlePanel
  - Image `n177`  · xy=1117,25 wh=236x30 · grp=n162 · rel→n160
  - Image `n179`  · xy=1008,5 wh=40x40 · grp=n160 · rel→txtCeShu
  - TextField `txtCeShu`  · data=text=8581----<autogen-end>---- · xy=1138,25 wh=92x32 · grp=n160 · rel→txttxtCeShuNum
  - TextField `txttxtCeShuNum`  · data=text=3792----<autogen-end>---- · xy=1151,25 wh=13x32 · grp=n160 · rel→txtCeShuLine
  - TextField `txtCeShuLine`  · data=text=3221----<autogen-end>---- · xy=1159,25 wh=13x32 · grp=n160 · rel→txtCeShuLimit
  - TextField `txtCeShuLimit`  · data=text=5973----<autogen-end>---- · xy=1191,25 wh=26x32 · grp=n160
  - Group `n160`  · xy=1008,5 wh=183x40 · grp=n162
  - Button `btnCeShu`  · xy=1187,-3 wh=56x56 · grp=n162  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnCeShu
  - Group `n162`  · xy=999,-3 wh=244x56 · grp=groupCeShu
  - Image `n163`  · xy=1064,49 wh=348x146 · grp=groupTipsCeShu
  - Image `n164`  · xy=902,85 wh=322x1 · grp=groupTipsCeShu
  - TextField `n165`  · data=text=8426----<autogen-end>---- · xy=1064,70 wh=70x32 · grp=groupTipsCeShu
  - TextField `n166`  · data=text=8441----<autogen-end>---- · xy=1064,102 wh=324x29 · grp=groupTipsCeShu
  - Graph `n167`  · xy=897,120 wh=334x33 · grp=groupCdCeShu
  - TextField `n168`  · data=text=8582----<autogen-end>---- · xy=903,136 wh=224x29 · grp=groupCdCeShu
  - TextField `n169`  · text=01:00:00 · xy=1227,137 wh=76x29 · grp=groupCdCeShu
  - Group `groupCdCeShu`  · xy=897,120 wh=334x33 · grp=groupTipsCeShu
  - Graph `n171`  · xy=897,157 wh=334x33 · grp=groupTimeCountCeShu
  - TextField `n172`  · data=text=8583----<autogen-end>---- · xy=903,173 wh=232x29 · grp=groupTimeCountCeShu
  - TextField `n173`  · text=01:00:00 · xy=1227,173 wh=76x29 · grp=groupTimeCountCeShu
  - Group `groupTimeCountCeShu`  · xy=897,157 wh=334x33 · grp=groupTipsCeShu
  - Group `groupTipsCeShu`  · xy=890,49 wh=348x146 · grp=groupCeShu · gear=Disp:isShowCeShu[是]
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→labelTitlePanel
  - Image `n192`  · xy=1104,22 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,6 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,33 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,14 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,11 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,6 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→labelTitlePanel
  - Image `n259`  · xy=904,22 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,33 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,11 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,11 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,11 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→labelTitlePanel
  - Image `n229`  · xy=1104,22 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,33 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,6 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,14 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,12 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,6 wh=182x56 · gear=Disp:resources[赛季商店] · rel→labelTitlePanel
  - Image `n242`  · xy=1103,21 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,31 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,17 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,11 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,11 wh=172x44 · gear=Disp:resources[星石] · rel→labelTitlePanel
  - Image `n267`  · xy=1060,21 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,12 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,6 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,16 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,6 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→labelTitlePanel

---

