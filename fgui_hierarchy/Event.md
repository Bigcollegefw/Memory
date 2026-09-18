# Event  `6n9lbyma`

## Assets

- **Atlas**: ``
- **Image**: `bg_black2`, `bg_fire`, `bg_jl`, `bg_npc_chahua`, `bg_npc_di`, `bg_tese`, `btn_xq`, `icon_chenglou`, `icon_gf`, `icon_jian`, `icon_jiu`, `icon_lianjie`, `icon_suo`, `icon_teshu`, `icon_zhenbao`, `icon_ziyuan`, `img_buildbg`, `img_line`, `img_st`, `img_title2`

---

## ButtonRank  `fubr1j`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=150x46 · rel→
- TextField `title`  · xy=75,22 wh=58x29 · rel→

---

## CityWarStart  `xw4jy`

trans: `Ani`
- Graph `n24`  · xy=-160,-120 wh=1600x960 · rel→
- Image `imgBg2`  · xy=-158,-731 wh=1599x977 · rel→
- Image `n22`  · xy=367,-4 wh=546x587 · grp=groupWarTips
- Image `n21`  · xy=178,-120 wh=923x923 · grp=groupWarTips
- Image `imgBg`  · xy=640,382 wh=910x90 · grp=groupWarTips
- Image `n20`  · xy=520,214 wh=240x124 · grp=groupWarTips
- Image `n28`  · data=src=ui/event/bg_title.png----<autogen-end>---- · xy=463,328 wh=463x86 · grp=groupWarTips
- TextField `txtWar`  · data=text=11911----<autogen-end>---- · xy=640,449 wh=148x49 · grp=groupWarTips
- Group `groupWarTips`  · xy=178,-120 wh=923x923 · rel→

---

## ComAttackTips  `wwcxu`

ctrl: `CitySp`[否,有] `success`[成功,失败] `FirstOccupy`[否,是] `NoRank`[否,是] `LastShot`[无最后一击,有最后一击]
trans: `t0`
- Graph `effBg`  · xy=640,327 wh=0x0 · rel→
- Graph `effWin`  · xy=640,327 wh=0x0 · rel→
- extGLoader `titlebg`  · xy=-150,32 wh=1600x521 · rel→
- Graph `block`  · xy=0,135 wh=1280x447 · rel→
- TextField `txtContinue`  · data=text=8771----<autogen-end>---- · xy=640,592 wh=290x36 · rel→
- extGLoader `imgTitle`  · icon=bav2t8sjszohubin72 · xy=87,353 wh=118x282 · grp=groupMain
- extGLoader `imgTitle_add`  · icon=bav2t8sjszohubin72 · xy=87,353 wh=118x282 · grp=groupMain · gear=Disp:success[成功]
- Graph `effNode`  · data=uiEffect=10309 · xy=67,527 wh=0x0 · grp=groupFirstOccupy
- TextField `n24`  · xy=70,522 wh=10x42 · grp=groupFirstOccupy
- Image `n49`  · data=src=ui/event/img_zlcc.png----<autogen-end>---- · xy=177,325 wh=58x100 · grp=groupFirstOccupy
- Group `groupFirstOccupy`  · xy=65,275 wh=141x268 · grp=groupMain · gear=Disp:FirstOccupy[是]
- Group `groupMain`  · xy=28,212 wh=178x331 · rel→
- extGLoader `imgTips`  · icon=bav2t8sjvdt41w9zp2x · xy=975,220 wh=414x44 · grp=groupInfo
- Graph `n29`  · xy=770,245 wh=410x30 · grp=groupOccupy
- TextField `txtOccupy`  · data=text=12727----<autogen-end>---- · xy=774,259 wh=104x29 · grp=groupOccupy · gear=Color:success
- TextField `txtCityName`  · data=text=12154----<autogen-end>---- · xy=1136,259 wh=64x29 · grp=groupOccupy · rel→txtCityLv
- TextField `txtCityLv`  · xy=1175,259 wh=34x29 · grp=groupOccupy
- Group `groupOccupy`  · xy=770,245 wh=410x30 · grp=groupCityInfo
- Graph `n30`  · xy=770,277 wh=410x30 · grp=groupCitySp
- TextField `n5`  · data=text=8700----<autogen-end>---- · xy=774,291 wh=104x29 · grp=groupCitySp · gear=Color:success
- List `listCitySp`  → item: `ui://6n9lbymafubr1b`  · xy=1180,292 wh=307x30 · grp=groupCitySp
- Group `groupCitySp`  · xy=770,277 wh=410x30 · grp=groupCityInfo · gear=Disp:CitySp[有]
- Group `groupCityInfo`  · xy=770,245 wh=410x62 · grp=groupInfo
- TextField `n26`  · data=text=8701----<autogen-end>---- · xy=975,501 wh=184x29 · grp=groupInfo · gear=Disp:FirstOccupy[是]
- Group `groupInfo`  · xy=768,198 wh=414x332 · rel→groupMain
- Graph `n54`  · xy=769,342 wh=410x118 · grp=groupRank
- Graph `n60`  · xy=769,310 wh=410x30 · grp=groupRank
- Button `btnRank`  · data=title=8704----<autogen-end>---- · title=排行详情 · xy=974,478 wh=410x40 · grp=groupRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=410x40 · rel→btnRank
  - TextField `title`  · text=排行详情 · xy=205,19 wh=64x29 · rel→btnRank
- Group `groupRank`  · xy=769,310 wh=410x188 · gear=Disp:NoRank[否] · rel→imgTips
- TextField `n38`  · data=text=9322----<autogen-end>---- · xy=903,326 wh=104x29 · grp=n72 · gear=Color:success
- Component `comHeadKill`  · xy=905,403 wh=122x124 · grp=n72  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n72`  · xy=844,311 wh=122x153 · grp=n64
- TextField `n70`  · data=text=13761----<autogen-end>---- · xy=1041,326 wh=104x29 · grp=n74 · gear=Color:success
- Component `comChaiqian`  · xy=1046,403 wh=124x124 · grp=n74  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n74`  · xy=984,311 wh=124x153 · grp=n64
- TextField `n62`  · data=text=9323----<autogen-end>---- · xy=1189,326 wh=95x29 · grp=n73 · gear=Color:success
- Component `comLastKill`  · xy=1187,403 wh=123x124 · grp=n73  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n73`  · xy=1126,312 wh=123x153 · grp=n64 · gear=Disp:LastShot[有最后一击]
- Group `n64`  · xy=844,311 wh=264x153 · gear=XY:LastShot · rel→imgTips

---

## ComCitySp  `fubr1b`

ctrl: `Type`[资源盛产,征兵加速,酒肆,兵策府,攻防提升,城池领地加成,出生州加成,大营调动,险要之地,战略要地]
- Graph `n34`  · xy=1,1 wh=134x28
- Image `n16`  · xy=0,0 wh=136x30
- TextField `txtName`  · xy=78,15 wh=84x29 · grp=groupLabel
- Group `groupLabel`  · xy=36,0 wh=84x29 · rel→n16
- Image `n28`  · xy=25,15 wh=26x18 · gear=Disp:Type[资源盛产] · rel→groupLabel
- Image `n27`  · xy=27,15 wh=24x24 · gear=Disp:Type[征兵加速] · rel→groupLabel
- Image `n29`  · xy=29,15 wh=21x24 · gear=Disp:Type[酒肆] · rel→groupLabel
- Image `n36`  · xy=28,15 wh=24x26 · gear=Disp:Type[出生州加成] · rel→groupLabel
- Image `n33`  · xy=16,2 wh=25x27 · gear=Disp:Type[攻防提升] · rel→groupLabel
- Image `n35`  · xy=18,3 wh=22x24 · gear=Disp:Type[城池领地加成] · rel→groupLabel
- Image `n37`  · xy=11,6 wh=29x18 · gear=Disp:Type[大营调动] · rel→groupLabel
- Image `n38`  · xy=12,5 wh=28x22 · gear=Disp:Type[险要之地] · rel→groupLabel
- Image `n40`  · xy=9,1 wh=31x27 · gear=Disp:Type[战略要地] · rel→groupLabel

---

## ComRankHead  `fubr1i`

ctrl: `IfMe`[否,是]
- Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe

---

## vi/ComAttackTips  `sb7a1t`

ctrl: `CitySp`[否,有] `success`[成功,失败] `FirstOccupy`[否,是] `NoRank`[否,是] `LastShot`[无最后一击,有最后一击]
trans: `t0`
- Graph `effBg`  · xy=640,327 wh=0x0 · rel→
- Graph `effWin`  · xy=640,327 wh=0x0 · rel→
- extGLoader `titlebg`  · xy=-150,32 wh=1600x521 · rel→
- Graph `block`  · xy=0,135 wh=1280x447 · rel→
- TextField `txtContinue`  · data=text=8771----<autogen-end>---- · xy=640,592 wh=290x36 · rel→
- extGLoader `imgTitle`  · icon=bav2t8sjszohubin72 · xy=334,377 wh=118x282 · grp=groupMain
- extGLoader `imgTitle_add`  · icon=bav2t8sjszohubin72 · xy=334,377 wh=118x282 · grp=groupMain · gear=Disp:success[成功]
- Graph `effNode`  · data=uiEffect=10309 · xy=314,494 wh=0x0 · grp=groupFirstOccupy
- TextField `n24`  · xy=317,489 wh=10x42 · grp=groupFirstOccupy
- Image `n49`  · data=src=ui/event/img_zlcc.png----<autogen-end>---- · xy=424,292 wh=58x100 · grp=groupFirstOccupy
- Group `groupFirstOccupy`  · xy=312,242 wh=141x268 · grp=groupMain · gear=Disp:FirstOccupy[是]
- Group `groupMain`  · xy=275,236 wh=178x282 · rel→
- extGLoader `imgTips`  · icon=bav2t8sjvdt41w9zp2x · xy=975,220 wh=414x44 · grp=groupInfo
- Graph `n29`  · xy=770,245 wh=410x30 · grp=groupOccupy
- TextField `txtOccupy`  · data=text=12727----<autogen-end>---- · xy=774,259 wh=166x29 · grp=groupOccupy · gear=Color:success
- TextField `txtCityName`  · data=text=12154----<autogen-end>---- · xy=1136,259 wh=64x29 · grp=groupOccupy · rel→txtCityLv
- TextField `txtCityLv`  · xy=1175,259 wh=34x29 · grp=groupOccupy
- Group `groupOccupy`  · xy=770,244 wh=410x30 · grp=groupCityInfo
- Graph `n30`  · xy=770,277 wh=410x31 · grp=groupCitySp
- TextField `n5`  · data=text=8700----<autogen-end>---- · xy=770,294 wh=164x31 · grp=groupCitySp · gear=Color:success
- List `listCitySp`  → item: `ui://6n9lbymafubr1b`  · xy=1178,292 wh=243x30 · grp=groupCitySp
- Group `groupCitySp`  · xy=770,277 wh=410x32 · grp=groupCityInfo · gear=Disp:CitySp[有]
- Group `groupCityInfo`  · xy=770,244 wh=410x65 · grp=groupInfo
- TextField `n26`  · data=text=8701----<autogen-end>---- · xy=975,501 wh=184x29 · grp=groupInfo · gear=Disp:FirstOccupy[是]
- Group `groupInfo`  · xy=768,198 wh=414x332 · rel→groupMain
- Graph `n54`  · xy=769,342 wh=410x118 · grp=groupRank
- Graph `n60`  · xy=769,310 wh=410x30 · grp=groupRank
- Button `btnRank`  · data=title=8704----<autogen-end>---- · title=排行详情 · xy=974,478 wh=410x40 · grp=groupRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=410x40 · rel→btnRank
  - TextField `title`  · text=排行详情 · xy=205,19 wh=64x29 · rel→btnRank
- Group `groupRank`  · xy=769,310 wh=410x188 · gear=Disp:NoRank[否] · rel→imgTips
- TextField `n38`  · data=text=9322----<autogen-end>---- · xy=903,326 wh=94x29 · grp=n72 · gear=Color:success
- Component `comHeadKill`  · xy=905,403 wh=122x124 · grp=n72  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n72`  · xy=844,312 wh=122x153 · grp=n64
- TextField `n70`  · data=text=13761----<autogen-end>---- · xy=1043,326 wh=117x29 · grp=n74 · gear=Color:success
- Component `comChaiqian`  · xy=1046,403 wh=124x124 · grp=n74  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n74`  · xy=984,311 wh=124x153 · grp=n64
- TextField `n62`  · data=text=9323----<autogen-end>---- · xy=1189,326 wh=95x29 · grp=n73 · gear=Color:success
- Component `comLastKill`  · xy=1187,403 wh=123x124 · grp=n73  · ctrl: `IfMe`[否,是]
  - Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe
- Group `n73`  · xy=1126,312 wh=123x153 · grp=n64 · gear=Disp:LastShot[有最后一击]
- Group `n64`  · xy=844,311 wh=264x153 · gear=XY:LastShot · rel→imgTips

---

## vi/ComCitySp  `sb7a1u`

ctrl: `Type`[资源盛产,征兵加速,酒肆,兵策府,攻防提升,城池领地加成,出生州加成,大营调动,险要之地,战略要地]
- Graph `n34`  · xy=1,1 wh=149x28
- Image `n16`  · xy=0,0 wh=150x30
- TextField `txtName`  · xy=89,16 wh=102x24 · grp=groupLabel
- Group `groupLabel`  · xy=38,4 wh=102x24 · rel→n16
- Image `n28`  · xy=25,16 wh=26x18 · gear=Disp:Type[资源盛产] · rel→groupLabel
- Image `n27`  · xy=29,15 wh=24x24 · gear=Disp:Type[征兵加速] · rel→groupLabel
- Image `n29`  · xy=31,15 wh=21x24 · gear=Disp:Type[酒肆] · rel→groupLabel
- Image `n36`  · xy=30,15 wh=24x26 · gear=Disp:Type[出生州加成] · rel→groupLabel
- Image `n33`  · xy=18,2 wh=25x27 · gear=Disp:Type[攻防提升] · rel→groupLabel
- Image `n35`  · xy=20,3 wh=22x24 · gear=Disp:Type[城池领地加成] · rel→groupLabel
- Image `n37`  · xy=13,6 wh=29x18 · gear=Disp:Type[大营调动] · rel→groupLabel
- Image `n38`  · xy=14,5 wh=28x22 · gear=Disp:Type[险要之地] · rel→groupLabel
- Image `n40`  · xy=11,1 wh=31x27 · gear=Disp:Type[战略要地] · rel→groupLabel

---

