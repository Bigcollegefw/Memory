# ChooseTroops  `q7ulnie0`

## Assets

- **Atlas**: ``
- **Image**: `bg_battle_00`, `bg_battle_01`, `bg_battle_sbbz`, `bg_czbz00`, `bg_czbz01`, `bg_forecast_01`, `bg_forecast_02`, `bg_forecast_03`, `bg_forecast_04`, `bg_jiahao`, `bg_jiahao_di`, `bg_pianhao_02`, `bg_tg`, `bg_tips_dz`, `bg_tips_gh`, `bg_tishi`, `bg_wtdi02`, `bg_yzbq`, `btn_cha`, `btn_gou`, `btn_xiangqing`, `btn_zb`, `btn_zdzb_01`, `btn_zdzb_02`, `icon_zdzb_lc_01`, `icon_zdzb_lc_21`, `icon_zdzb_ybb_01`, `icon_zdzb_ybb_02`, `icon_zhiling_qianwang`, `icon_zyd`, `img_cunmin`, `img_kuojian`

---

## Button_tanhao  `pmi41w9zntg`

ctrl: `button`[up,down]
- Image `btn_tishi`  · xy=-5,-5 wh=50x50 · gear=Color:button · rel→

---

## ButtonAsCaptain  `wl3t1w9zntt`

ctrl: `button`[up,down]
- Image `n44`  · xy=0,6 wh=76x28 · grp=groupUp
- TextField `labelUp`  · data=text=6836----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupUp
- Group `groupUp`  · xy=0,4 wh=76x32 · gear=Disp:button[up]
- Image `n45`  · xy=0,6 wh=76x28 · grp=groupDown
- TextField `labelDown`  · data=text=7516----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupDown
- Group `groupDown`  · xy=0,4 wh=76x32 · gear=Disp:button[down]

---

## ButtonAutoBack  `f8e8ox`

ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
- Graph `imgBg`  · xy=0,0 wh=228x38
- Image `imgCheckBox`  · xy=209,19 wh=40x40
- Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · data=text=12434----<autogen-end>---- · xy=112,18 wh=144x29
- Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
  - Image `imageInfo`  · xy=0,0 wh=46x46

---

## ButtonCampRule  `s0s31w9znth`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=0,0 wh=224x34
- TextField `title`  · data=text=5902----<autogen-end>---- · xy=112,17 wh=84x29

---

## ButtonCampTips  `fk841w9znsy`

- Image `imgRule`  · xy=112,17 wh=224x34
- TextField `labelCampRule`  · data=text=5902----<autogen-end>---- · xy=112,17 wh=84x29
- Image `imgTips`  · xy=5,2 wh=30x30

---

## ButtonCheckBox  `dsrook`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=0,0 wh=183x38
- Image `imgCheckBox`  · xy=3,-1 wh=40x40
- Image `imgOn`  · xy=5,5 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · text=@标题 · xy=52,18 wh=110x29

---

## ButtonInfo  `mkde1w9znu2`

- Image `imageInfo`  · xy=0,0 wh=46x46

---

## Buttonkaizhan  `v7zf1w9znu6`

ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
- Image `imgBg`  · xy=114,19 wh=228x38 · rel→title,
- Image `imgCheckBox`  · xy=209,19 wh=40x40 · rel→imgBg
- Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down] · rel→imgBg
- TextField `title`  · xy=112,18 wh=144x29 · rel→imgBg
- Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示] · rel→imgBg
  - Image `imageInfo`  · xy=0,0 wh=46x46

---

## ButtonOperation  `dsrooj`

- extGLoader `icon`  · xy=25,25 wh=38x38

---

## ButtonScreenCheckbox  `sch11w9znu9`

ctrl: `button`[up,down]
- Image `n10`  · xy=21,19 wh=40x40
- Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · data=text=12435----<autogen-end>---- · xy=39,33 wh=124x29

---

## ButtonTeamAdd  `stmsp2`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=3,0 wh=38x38 · rel→

---

## ChooseCollectionTroops  `j7bloz`

ctrl: `State`[可前往,关隘未通,超过行军距离,未有编队,目的地为非相邻州] `sel`[选中,未选中] `NoTime`[否,是]
trans: `in`
- Graph `clickBg`  · xy=0,0 wh=1280x720 · rel→
- Image `imgBg1`  · xy=-159,290 wh=1580x430 · rel→
- Image `n7`  · xy=-159,290 wh=1580x430 · rel→
- List `listCollectionTroop`  → item: `ui://q7ulnie0j7blp0`  · xy=10,285 wh=817x420 · rel→
- Image `n33`  · xy=842,461 wh=410x107 · grp=groupDeploy
- Image `n16`  · xy=1040,384 wh=420x78 · grp=groupDeploy
- TextField `labelFarmerFree`  · data=text=6596----<autogen-end>---- · xy=1099,416 wh=104x29 · grp=groupDeploy
- TextField `txtFarmerFree`  · text=121 · xy=1204,416 wh=30x29 · grp=groupDeploy
- Graph `n19`  · xy=881,469 wh=160x36 · grp=groupDeploy
- Image `imgFuzhong`  · xy=845,466 wh=40x40 · grp=groupDeploy
- TextField `labelFuzhong`  · data=text=6595----<autogen-end>---- · xy=882,471 wh=104x29 · grp=groupDeploy
- TextField `txtFuzhong`  · text=132122 · xy=980,471 wh=60x29 · grp=groupDeploy
- Graph `n21`  · xy=1089,468 wh=156x36 · grp=groupDeploy
- Image `imgFarmer`  · xy=1051,468 wh=36x36 · grp=groupDeploy
- TextField `labelFarmerTake`  · data=text=6304----<autogen-end>---- · xy=1086,471 wh=104x29 · grp=groupDeploy
- TextField `txtFarmerNow`  · data=text=3801----<autogen-end>---- · xy=1188,472 wh=22x29 · grp=groupDeploy
- TextField `labelXiegang`  · data=text=3221----<autogen-end>---- · xy=1208,472 wh=12x29 · grp=groupDeploy
- TextField `txtFarmerLimit`  · data=text=3801----<autogen-end>---- · xy=1219,471 wh=22x29 · grp=groupDeploy
- Image `imgLine2`  · xy=848,508 wh=396x1 · grp=groupDeploy
- Slider `progressFarmer`  · xy=915,532 wh=267x8 · grp=groupDeploy
  - Image `Bg`  · xy=0,0 wh=267x8 · rel→progressFarmer
  - Image `bar`  · xy=0,0 wh=0x8 · rel→progressFarmer
  - Button `grip`  · xy=-19,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnAddFarmer`  · xy=1190,509 wh=62x62 · grp=groupDeploy  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnAddFarmer
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnAddFarmer
- Button `btnSubFarmer`  · xy=847,508 wh=62x62 · grp=groupDeploy  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnSubFarmer
- Group `groupDeploy`  · xy=830,384 wh=422x184 · rel→
- TextField `labelGoTips`  · data=text=5923----gearText=3,6-text_12436|text_12437-text_5923---… · text=无法前往，行军路线未连通 · xy=1050,590 wh=340x26 · gear=Disp:State[关隘未通,未有编队,目的地为非相邻州],Text:State · rel→
- Image `imgBg2`  · xy=1060,591 wh=226x36 · grp=groupTime
- Image `imgTimeIcon`  · xy=959,580 wh=23x22 · grp=groupTime
- TextField `labelTime`  · data=text=5443----<autogen-end>---- · xy=986,591 wh=84x29 · grp=groupTime
- TextField `txtTime`  · xy=1166,591 wh=72x29 · grp=groupTime
- Group `groupTime`  · xy=947,573 wh=226x36 · gear=Disp:State[可前往,7],Disp2:NoTime · rel→
- TextField `labelGoTips2`  · xy=1050,591 wh=230x26 · gear=Disp:State[超过行军距离] · rel→
- Button `btnConfirm`  · data=title=1088----<autogen-end>---- · title=前往 · xy=1047,643 wh=402x68 · gear=Look:State · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=402x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=402x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=前往 · xy=201,34 wh=372x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=389,12 wh=0x0 · rel→btnConfirm
- Graph `range`  · xy=831,380 wh=431x336 · gear=Disp:State[未有编队] · rel→
- Graph `guide1`  · xy=13,377 wh=813x300 · rel→
- Graph `guide2`  · xy=830,381 wh=432x191 · rel→
- Graph `locationGuide1`  · xy=866,378 wh=0x0 · rel→guide1
- Graph `locationGuide2`  · xy=475,381 wh=0x0 · rel→guide2

---

## ChooseTroops  `dsroog`

ctrl: `MoreSelcet`[否,是] `UsePower`[否,是] `HaveBattle`[否,是] `AutoBack`[不可自动回城,可自动回城] `State`[可出征,无法前往] `IfMoveSelect`[是,否] `Info`[无,披沙沥金,讨凶轸逆] `showAutoDef`[隐藏,展示] `LoadWeight`[否,是] `isRally`[否,是] `TscDef`[否,是] `hasLimitLevel`[无,有] `hasLimitNum`[无,有] `TogetherFight`[隐藏,显示] `leftSCnt`[无,酣斗小霸王] `showJingJie`[不是,是] `togetherSpeed`[隐藏,显示] `isPersonRally`[否,是] `joinRally`[否,是] `IfAddSol`[否,是] `expLimit`[隐藏,显示] `isJungleTroops`[否,冷却中,冷却完毕] `Underpass`[否,是] `isKaiFa`[否,是] `camp`[否,前往建造,前往补给,前往驻防] `Is0Power`[消耗,不消耗] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Graph `clickBg`  · xy=0,0 wh=1280x720 · grp=groupChooseTroop · rel→
- Graph `clickMask`  · xy=0,359 wh=1280x361 · grp=groupChooseTroop · rel→
- Image `imgBgList`  · xy=-150,372 wh=1580x348 · grp=groupChooseTroop · rel→
- Component `listTroop`  · xy=20,358 wh=960x348 · grp=groupChooseTroop · rel→
  - Graph `mask`  · xy=0,0 wh=960x348 · rel→listTroop
  - List `listChooseTroop`  → item: `ui://q7ulnie0dsrooi`  · xy=2,-10 wh=956x358 · rel→listTroop
- Component `comLimit`  · xy=1013,553 wh=228x36 · grp=groupWildBox  · ctrl: `Conditions`[满足,不满足] `Limit`[兵力要求,兵种等级要求]
  - Graph `bg`  · xy=0,0 wh=228x36 · rel→comLimit
  - TextField `n9`  · data=text=6247----gearText=0,1-text_6247|text_6248----<autogen-en… · text=士兵数量要求 · xy=2,3 wh=84x29 · gear=Text:Limit
  - TextField `n10`  · data=gearText=1-text_11001----<autogen-end>---- · text=5000 · xy=134,3 wh=45x29 · gear=Color:Conditions,Text:Limit
  - Image `imgRight`  · xy=181,5 wh=42x30 · gear=Disp:Conditions[满足]
  - Image `imgClose`  · xy=188,1 wh=40x36 · gear=Disp:Conditions[不满足]
  - Image `n16`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[满足]
  - Image `n17`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[不满足]
- Component `comLimit1`  · xy=1013,592 wh=228x36 · grp=groupWildBox  · ctrl: `Conditions`[满足,不满足] `Limit`[兵力要求,兵种等级要求]
  - Graph `bg`  · xy=0,0 wh=228x36 · rel→comLimit1
  - TextField `n9`  · data=text=6247----gearText=0,1-text_6247|text_6248----<autogen-en… · text=士兵等级要求 · xy=2,3 wh=84x29 · gear=Text:Limit
  - TextField `n10`  · data=gearText=1-text_11001----<autogen-end>---- · text=2级 · xy=134,3 wh=34x29 · gear=Color:Conditions,Text:Limit
  - Image `imgRight`  · xy=181,5 wh=42x30 · gear=Disp:Conditions[满足]
  - Image `imgClose`  · xy=188,1 wh=40x36 · gear=Disp:Conditions[不满足]
  - Image `n16`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[满足]
  - Image `n17`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[不满足]
- Group `groupWildBox`  · xy=1013,553 wh=228x75 · grp=groupInfo · gear=Disp:Info[披沙沥金]
- Graph `imgBg1`  · xy=1133,481 wh=224x36 · grp=groupPower · gear=XY:area,Size:area
- TextField `txtPower`  · xy=1242,480 wh=22x29 · grp=n273
- Button `btnGround0Power`  · xy=1237,452 wh=36x53 · grp=n273 · gear=Disp:Is0Power[不消耗]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `img`  · xy=-7,1 wh=50x50 · rel→btnGround0Power
- Image `bgIcon04`  · xy=1017,463 wh=36x36 · grp=groupPower · gear=XY:area
- Group `n273`  · xy=1220,465 wh=22x29 · grp=groupPower · gear=XY:area · rel→imgBg1
- Group `groupPower`  · xy=1017,463 wh=228x36 · grp=groupBaseInfo · gear=Disp:UsePower[是]
- Graph `imgTimeBg1`  · xy=1133,481 wh=224x36 · grp=groupTotalTroops
- Image `bgIcon021`  · xy=1017,463 wh=36x36 · grp=groupTotalTroops
- Image `imgTroopsIcon1`  · xy=1035,481 wh=30x30 · grp=groupTotalTroops
- TextField `labelTotalTroops`  · data=text=1094----<autogen-end>---- · xy=1053,481 wh=64x29 · grp=groupTotalTroops
- TextField `txtTotalTroops`  · xy=1232,481 wh=70x29 · grp=groupTotalTroops
- Group `groupTotalTroops`  · xy=1017,463 wh=228x36 · grp=groupBaseInfo · gear=Disp:MoreSelcet[是],Disp2:IfMoveSelect
- Graph `imgTimeBg`  · xy=1133,481 wh=224x36 · grp=groupIsRally
- Image `bgIcon02`  · xy=1017,463 wh=36x36 · grp=groupIsRally
- Image `imgTroopsIcon`  · xy=1035,481 wh=26x26 · grp=groupIsRally
- TextField `labelRally`  · data=text=7826----<autogen-end>---- · xy=1053,480 wh=84x29 · grp=groupIsRally
- TextField `labelRallyNum`  · xy=1233,481 wh=49x29 · grp=groupIsRally
- Group `groupIsRally`  · xy=1017,463 wh=228x36 · grp=groupBaseInfo · gear=Disp:isRally[是]
- Image `imgPowerIcon`  · xy=1035,481 wh=30x30 · grp=groupPower · gear=XY:area
- TextField `labelPower`  · data=text=5444----<autogen-end>---- · xy=1053,481 wh=84x29 · grp=groupPower · gear=XY:area,Size:area
- Graph `imgLW`  · xy=1133,481 wh=224x36 · grp=groupWeight
- Image `bgIcon05`  · xy=1017,463 wh=36x36 · grp=groupWeight
- Image `n178`  · xy=1020,466 wh=30x30 · grp=groupWeight
- TextField `labelWeight`  · data=text=7822----<autogen-end>---- · xy=1053,481 wh=84x29 · grp=groupWeight
- TextField `txtWeight`  · xy=1233,481 wh=58x29 · grp=groupWeight
- Group `groupWeight`  · xy=1017,463 wh=228x36 · grp=groupBaseInfo · gear=Disp:LoadWeight[是]
- List `listSolCost`  → item: `ui://q7ulnie0tw6o1w9znuq`  · xy=1016,463 wh=228x127 · grp=groupBaseInfo · gear=Disp:IfAddSol[是] · rel→groupTotalTroops
- Group `groupBaseInfo`  · xy=1017,463 wh=228x36 · grp=groupInfo
- Component `labelPrediction`  · xy=1017,605 wh=228x30 · grp=groupInfo · gear=Disp:HaveBattle[是]  · ctrl: `result`[大胜,小胜,势均力敌,大败,评估中,征兵中，无法预测]
  - extGLoader `imgBattleBg`  · data=gearIcon=0,1,2,3,4-ui://q7ulnie0esbe1w9zntw|ui://q7ulnie0esb… · icon=q7ulnie0esbe1w9zntw · xy=114,15 wh=228x30 · grp=groupBattle · gear=Icon:result
  - TextField `labelBattle`  · data=text=9225----gearText=0,1,2,3,4,5-text_12446|text_12447|text… · text=优势明显，稳操胜券 · xy=114,15 wh=222x29 · grp=groupBattle · gear=Color:result,Text:result
  - Group `groupBattle`  · xy=0,0 wh=228x30
- Group `groupInfo`  · xy=1013,463 wh=232x172 · grp=groupChooseTroop · gear=Disp:State[可出征,1] · rel→btnConfirm
- TextField `labelGoTips`  · data=text=8097----<autogen-end>---- · xy=1131,621 wh=184x26 · grp=groupChooseTroop · gear=Disp:State[无法前往] · rel→,btnConfirm
- TextField `labelJingJieTips`  · data=text=11573----<autogen-end>---- · xy=1017,607 wh=226x52 · grp=groupChooseTroop · gear=Disp:State[可出征],Disp2:showJingJie · rel→,btnConfirm
- Button `btnMoreSelect`  · data=title=5442----<autogen-end>---- · title=多选 · xy=20,349 wh=183x38 · grp=groupBtn · gear=Disp:IfMoveSelect[是] · rel→imgBg  · ctrl: `button`[up,down]
  - Image `imgBg`  · xy=0,0 wh=183x38
  - Image `imgCheckBox`  · xy=3,-1 wh=40x40
  - Image `imgOn`  · xy=5,5 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · text=多选 · xy=52,18 wh=110x29
- Button `btntogetherFight`  · data=title=13223----<autogen-end>---- · title=多部队同时开战 · xy=349,368 wh=228x38 · grp=groupBtn · gear=Disp:TogetherFight[显示],Disp2:MoreSelcet · rel→btnMoreSelect  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Image `imgBg`  · xy=114,19 wh=228x38 · rel→title,btntogetherFight
  - Image `imgCheckBox`  · xy=209,19 wh=40x40 · rel→imgBg
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down] · rel→imgBg
  - TextField `title`  · text=多部队同时开战 · xy=112,18 wh=144x29 · rel→imgBg
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示] · rel→imgBg
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Button `btntogetherSpeed`  · data=title=9286----<autogen-end>---- · title=同速行军 · xy=609,368 wh=228x38 · grp=groupBtn · gear=Disp:togetherSpeed[显示],Disp2:MoreSelcet · rel→btnMoreSelect  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Image `imgBg`  · xy=114,19 wh=228x38 · rel→title,btntogetherSpeed
  - Image `imgCheckBox`  · xy=209,19 wh=40x40 · rel→imgBg
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down] · rel→imgBg
  - TextField `title`  · text=同速行军 · xy=112,18 wh=144x29 · rel→imgBg
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示] · rel→imgBg
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Group `groupBtn`  · xy=20,349 wh=703x38 · grp=groupChooseTroop · gear=Disp:IfMoveSelect[是],Disp2:camp · rel→groupTime
- Image `n210`  · xy=211,348 wh=829x38 · grp=groupTime · gear=Size:isPersonRally
- TextField `txtPreTime`  · data=text=12438----<autogen-end>---- · xy=226,351 wh=92x32 · grp=groupTime
- Button `btnTime1`  · title=5分钟 · xy=334,349 wh=99x38 · grp=groupTime  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=5分钟 · xy=39,33 wh=124x29
- Button `btnTime2`  · title=15分钟 · xy=445,349 wh=99x38 · grp=groupTime  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=15分钟 · xy=39,33 wh=124x29
- Button `btnTime3`  · data=title=5058----<autogen-end>---- · title=30分钟 · xy=559,350 wh=99x38 · grp=groupTime  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=30分钟 · xy=39,33 wh=124x29
- Button `btnTime4`  · title=60分钟 · xy=680,349 wh=99x38 · grp=groupTime  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=60分钟 · xy=39,33 wh=124x29
- Button `btnTeamInfo`  · data=title=12435----<autogen-end>---- · title=发送组队信息 · xy=861,349 wh=168x38 · grp=groupTime · gear=Disp:isPersonRally[否]  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=发送组队信息 · xy=39,33 wh=124x29
- Group `groupTime`  · xy=211,348 wh=829x40 · grp=groupChooseTroop · gear=Disp:isRally[是],XY:IfMoveSelect,Disp2:joinRally · rel→
- Button `btnConfirm`  · data=title=5757----gearText=1,2,3-text_5757|text_14173|text_14174… · title=前往 · xy=1130,664 wh=238x68 · grp=groupChooseTroop · gear=Text:camp · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=前往 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnConfirm
- Image `n189`  · xy=1016,604 wh=228x30 · grp=n190
- TextField `n188`  · data=text=8540----<autogen-end>---- · xy=1130,604 wh=164x29 · grp=n190
- Group `n190`  · xy=1016,604 wh=228x30 · grp=groupChooseTroop · gear=Disp:TscDef[是] · rel→btnConfirm
- TextField `n191`  · data=text=8566----<autogen-end>---- · xy=1127,634 wh=86x26 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有]
- TextField `txtLevel`  · data=text=3794----<autogen-end>---- · xy=1208,634 wh=13x26 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有]
- Graph `n196`  · xy=1216,642 wh=13x10 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有],Disp2:hasLimitNum
- TextField `n193`  · data=text=8567----<autogen-end>---- · xy=1127,633 wh=86x26 · grp=groupSoldierLimit · gear=Disp:hasLimitNum[有]
- TextField `txtNum`  · text=99999 · xy=1208,633 wh=49x26 · grp=groupSoldierLimit · gear=Disp:hasLimitNum[有]
- Group `groupSoldierLimit`  · xy=1127,634 wh=0x0 · grp=groupChooseTroop · rel→btnConfirm
- Button `btnAutoDef`  · data=title=7756----<autogen-end>---- · title=建造完自动驻防 · xy=1130,526 wh=228x34 · grp=groupBtnRight · gear=Disp:showAutoDef[展示]  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Graph `imgBg`  · xy=0,0 wh=228x38
  - Image `imgCheckBox`  · xy=209,19 wh=40x40
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12434----<autogen-end>---- · text=建造完自动驻防 · xy=112,18 wh=124x29
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Button `btnAutoBack`  · data=title=7757----<autogen-end>---- · title=自动回城 · xy=1130,577 wh=228x34 · grp=groupBtnRight · gear=Disp:AutoBack[可自动回城,2,3,4,5]  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Graph `imgBg`  · xy=0,0 wh=228x38
  - Image `imgCheckBox`  · xy=209,19 wh=40x40
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12434----<autogen-end>---- · text=自动回城 · xy=112,18 wh=84x29
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Group `groupBtnRight`  · xy=1016,509 wh=228x85 · grp=groupChooseTroop · rel→btnConfirm
- TextField `n202`  · data=text=12439----<autogen-end>---- · xy=1020,509 wh=144x29 · grp=n201
- TextField `n203`  · text=3044 · xy=1198,509 wh=44x29 · grp=n201
- Group `n201`  · xy=1020,509 wh=222x29 · grp=groupChooseTroop · gear=Disp:leftSCnt[酣斗小霸王] · rel→groupBtnRight
- TextField `n205`  · data=text=12440----<autogen-end>---- · xy=1040,476 wh=124x29 · grp=n207
- TextField `n206`  · data=text=3792----<autogen-end>---- · xy=1200,475 wh=12x29 · grp=n207
- TextField `n208`  · data=text=12441----<autogen-end>---- · xy=1042,602 wh=184x29 · grp=n207
- Group `n207`  · xy=1040,475 wh=186x156 · grp=groupChooseTroop · gear=Disp:Info[讨凶轸逆] · rel→btnConfirm
- Graph `n235`  · xy=1013,566 wh=233x38 · grp=n234 · gear=Color:isJungleTroops
- TextField `n231`  · data=text=11130----<autogen-end>---- · xy=1018,571 wh=104x29 · grp=n234 · gear=Disp:isJungleTroops[冷却中],Color:isJungleTroops
- TextField `countDown`  · text=00:00:00 · xy=1133,571 wh=78x29 · grp=n234 · gear=Color:isJungleTroops
- Button `n233`  · xy=1210,565 wh=40x40 · grp=n234  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-5,-5 wh=50x50 · gear=Color:button · rel→n233
- TextField `n236`  · data=text=10873----<autogen-end>---- · xy=1018,571 wh=84x29 · grp=n234 · gear=Disp:isJungleTroops[冷却完毕],Color:isJungleTroops
- Group `n234`  · xy=1013,565 wh=237x40 · grp=groupChooseTroop · gear=Disp:isJungleTroops[冷却中,冷却完毕] · rel→
- Graph `n245`  · xy=1017,502 wh=228x33 · grp=n240
- Graph `n246`  · xy=1017,538 wh=228x33 · grp=n240
- Graph `n247`  · xy=1017,574 wh=228x33 · grp=n240
- TextField `n237`  · data=text=13173----<autogen-end>---- · xy=1020,504 wh=144x29 · grp=n240
- TextField `n238`  · xy=1192,504 wh=40x29 · grp=n240
- TextField `n241`  · data=text=13174----<autogen-end>---- · xy=1021,576 wh=144x29 · grp=n240
- TextField `n242`  · data=text=3792----<autogen-end>---- · xy=1221,576 wh=12x29 · grp=n240
- TextField `n243`  · data=text=8443----<autogen-end>---- · xy=1021,540 wh=124x29 · grp=n240
- TextField `n244`  · xy=1155,540 wh=78x29 · grp=n240
- Group `n240`  · xy=1017,502 wh=228x105 · grp=groupChooseTroop · gear=Disp:Underpass[是] · rel→btnConfirm
- Graph `imgTimeBg6`  · xy=1133,435 wh=224x36 · grp=groupLevelUp
- Image `bgIcon030`  · xy=1017,417 wh=36x36 · grp=groupLevelUp
- TextField `n254`  · data=text=8586----<autogen-end>---- · xy=1052,420 wh=104x29 · grp=n260
- Image `n263`  · xy=1018,418 wh=34x34 · grp=n260
- TextField `txtPreviousLevel`  · data=text=3801----<autogen-end>---- · xy=1156,420 wh=22x29 · grp=n260
- Image `n257`  · xy=1188,435 wh=31x16 · grp=n260
- TextField `txtAfterUpgrade`  · xy=1196,420 wh=22x29 · grp=n260
- Group `n260`  · xy=1018,418 wh=200x34 · grp=groupLevelUp
- Button `btnGroundLvHelp`  · xy=1202,407 wh=56x56 · grp=groupLevelUp  · ctrl: `button`[up,down,over,selectedOver]
  - Image `img`  · xy=3,3 wh=50x50 · rel→btnGroundLvHelp
- Group `groupLevelUp`  · xy=1017,407 wh=241x56 · grp=groupChooseTroop · gear=Disp:isKaiFa[是] · rel→btnConfirm
- Group `groupChooseTroop`  · xy=-150,0 wh=1580x720
- Image `n268`  · xy=178,349 wh=238x20 · grp=groupCamp
- Image `n269`  · xy=719,349 wh=238x20 · grp=groupCamp
- Image `n274`  · xy=20,350 wh=279x36 · grp=groupCamp · rel→n270
- TextField `n270`  · data=text=14172----<autogen-end>---- · xy=35,351 wh=244x34 · grp=groupCamp
- Group `groupCamp`  · xy=20,349 wh=937x37 · gear=Disp:camp[前往建造] · rel→
- Image `bgExpLimit`  · xy=674,367 wh=407x38 · grp=groupExpLimit · rel→txtExpLimit
- TextField `txtExpLimit`  · text=武将等级过低[color=#e0b866]%s[/color… · xy=500,366 wh=267x29 · grp=groupExpLimit
- Group `groupExpLimit`  · xy=470,348 wh=487x38 · gear=Disp:expLimit[显示],XY:IfMoveSelect · rel→
- Graph `guide1`  · xy=11,393 wh=540x307 · rel→
- Graph `guide2`  · xy=11,393 wh=274x307 · rel→
- Graph `locationGuide1`  · xy=591,393 wh=0x0 · rel→guide1
- Graph `locationGuide2`  · xy=320,393 wh=0x0 · rel→guide1
- Button `n181`  · xy=1192,334 wh=50x50 · gear=XY:Info · rel→btnConfirm  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→n181

---

## ComAddSolState  `pts81w9znua`

ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
- Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→
- Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→
- Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
- Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
- Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
- Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
- Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
- Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
- Group `n14`  · xy=48,-4 wh=34x34 · rel→

---

## ComboBox1  `uvjc1w9zntf`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=270x38 · rel→
- TextField `title`  · text=标题字 · xy=5,0 wh=257x38 · rel→
- Image `n2`  · xy=227,15 wh=16x9 · gear=Disp:button[down]
- Image `n4`  · xy=227,15 wh=16x9 · gear=Disp:button[up]

---

## ComboBox1_item  `uvjc1w9zntd`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=245x38 · gear=Disp:button[up,2] · rel→
- Image `n1`  · xy=0,0 wh=245x38 · gear=Disp:button[down,3] · rel→
- TextField `title`  · text=标题字 · xy=0,0 wh=245x38 · gear=Color:button · rel→

---

## ComboBox1_popup  `uvjc1w9znte`

- Image `n0`  · xy=0,4 wh=256x284 · rel→
- List `list`  → item: `ui://q7ulnie0uvjc1w9zntd`  · xy=4,9 wh=247x274 · rel→

---

## ComBuffIcon  `ftgu1w9znt0`

ctrl: `Icon`[负重,采矿速度加成,建设速度加成,资源运输速度加成,军垦产量加成,商队铜币]
- extGLoader `loaderIcon`  · data=gearIcon=1,2,3,6,7-ui://hz0pqm7ntcxripkft1|ui://hz0pqm7ntcxr… · icon=hz0pqm7np48lipkfra · xy=20,20 wh=40x40 · gear=Icon:Icon

---

## ComCollectionTroopCard  `j7blp0`

ctrl: `State`[已上阵且选中,已上阵未选中,已解锁未上阵] `outside`[未出征,已出征] `BuffCnt`[无加成,一项加成,两项加成] `target`[目标与偏好一致,目标与偏好不同] `gate`[洲内,相邻州,跨多个州] `NoFarmer`[否,是] `NoDist`[否,是] `EnChoose`[可选,不可选]
- ComboBox `btnChoose`  · data=title=5385----title=1360----<autogen-end>---- · title=采集铁矿 · xy=1,4 wh=270x38 · grp=groupTroopCard · gear=Disp:State[已上阵且选中,已上阵未选中]  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=270x38 · rel→btnChoose
  - TextField `title`  · text=采集铁矿 · xy=5,0 wh=257x38 · rel→btnChoose
  - Image `n2`  · xy=227,15 wh=16x9 · gear=Disp:button[down]
  - Image `n4`  · xy=227,15 wh=16x9 · gear=Disp:button[up]
- extGLoader `imgBg`  · data=gearIcon=3-ui://q7ulnie0f8e8oq----<autogen-end>---- · icon=q7ulnie0f8e8oq · xy=138,197 wh=258x294 · grp=groupTroopCard · gear=Color:State,Icon:State
- Component `n24`  · xy=78,100 wh=116x116 · grp=groupTroopCard · gear=Disp:State[已上阵且选中,已上阵未选中]  · ctrl: `Grade`[橙,紫] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,未派遣武将工作中] `Kind`[政务将（政）,学识将（学）,名声将（魅）,不显示] `Star`[0星,1星,2星,3星,4星,5星] `Name`[显示,不显示] `Situation`[显示星级和等级,不显示星级和等级] `Round`[方形头像,圆形头像] `Choose`[未选中,选中 ] `PolStateIcon`[显示,隐藏] `lock`[已拥有,未有]
  - extGLoader `imgRankKuang`  · data=gearIcon=1-ui://hz0pqm7noeptipkfr8----<autogen-end>---- · icon=hz0pqm7noeptipkfr8 · xy=0,1 wh=116x115 · grp=PolHero · gear=Disp:SlotState[已派遣武将],Icon:Grade
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=58,58 wh=114x114 · grp=PolHero · gear=Disp:SlotState[已派遣武将,未派遣武将工作中]
  - extGLoader `imgFrame`  · data=gearIcon=1,0-ui://hz0pqm7nhwvuipkfgz|ui://hz0pqm7nhwvuipkfgy… · icon=hz0pqm7nhwvuipkfgz · xy=0,0 wh=116x116 · grp=PolHero · gear=Disp:SlotState[已派遣武将,未派遣武将工作中],Icon:Grade
  - Image `imgBg`  · xy=60,62 wh=126x126 · grp=PolHero · gear=Disp:SlotState[未派遣武将,槽位未解锁,未派遣武将工作中]
  - Image `imgEmptyTroop`  · xy=60,62 wh=126x126 · grp=PolHero · gear=Disp:SlotState[未派遣武将工作中]
  - Image `img_kuang`  · xy=0,0 wh=116x116 · grp=PolHero · gear=Disp:Choose[选中 ]
  - Group `PolHero`  · xy=-3,-1 wh=126x126 · gear=Disp:Round[方形头像]
  - Image `n77`  · xy=60,58 wh=106x106 · grp=groupRound · gear=Disp:Choose[选中 ]
  - extGLoader `imgRankRound`  · data=gearIcon=1,0-ui://hz0pqm7nf1f4ipkfp0|ui://hz0pqm7nf1f4ipkfp2… · icon=hz0pqm7nf1f4ipkfp0 · xy=59,59 wh=100x100 · grp=groupRound · gear=Disp:SlotState[已派遣武将],Icon:Grade
  - Component `n76`  · xy=59,59 wh=84x84 · grp=groupRound · gear=Disp:SlotState[已派遣武将]  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=84x84 · rel→n76
    - Graph `imgMask`  · xy=0,1 wh=84x84 · gear=XY:item,Size:item,Look:item · rel→n76
  - extGLoader `imgK2`  · data=gearIcon=0-ui://hz0pqm7na2rqlm8a04----<autogen-end>---- · icon=hz0pqm7na2rqlm8a03 · xy=16,15 wh=88x88 · grp=groupRound · gear=Disp:Round[圆形头像],Icon:Grade
  - Image `n90`  · xy=14,15 wh=122x122 · grp=groupRound · gear=Disp:lock[未有]
  - Image `imgNotHave`  · xy=88,87 wh=28x28 · grp=groupRound · gear=Disp:lock[未有]
  - Image `n88`  · xy=71,66 wh=48x48 · grp=groupLv · gear=Disp:Grade[橙],Disp2:lock
  - Image `n89`  · xy=70,65 wh=50x50 · grp=groupLv · gear=Disp:Grade[紫],Disp2:lock
  - TextField `txtLvRound`  · text=11 · xy=84,73 wh=23x34 · grp=groupLv · gear=Disp:lock[已拥有]
  - Group `groupLv`  · xy=70,65 wh=50x50 · grp=groupRound · gear=Disp:Situation[显示星级和等级]
  - Group `groupRound`  · xy=-23,-24 wh=167x165 · gear=Disp:Round[圆形头像]
  - Image `starBg`  · xy=4,81 wh=108x31 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Image `starBg2`  · xy=4,81 wh=108x31 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - extGLoader `Star_01`  · data=gearIcon=1,2,3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kf… · icon=hz0pqm7nhlyj1z · xy=9,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_02`  · data=gearIcon=2,3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo… · icon=hz0pqm7nhlyj1z · xy=23,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_03`  · data=gearIcon=3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo|u… · icon=hz0pqm7nhlyj1z · xy=37,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_04`  · data=gearIcon=4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo----… · icon=hz0pqm7nhlyj1z · xy=51,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_05`  · data=gearIcon=5-ui://hz0pqm7ndwz1kfeo----<autogen-end>---- · icon=hz0pqm7nhlyj1z · xy=65,94 wh=14x15 · grp=star · gear=Icon:Star
  - Group `star`  · xy=9,94 wh=70x15 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Image `imgNameBg`  · xy=58,130 wh=114x28 · grp=Shuxing · gear=Disp:Name[显示]
  - TextField `txt_PolHeroName`  · xy=8,116 wh=98x29 · grp=Shuxing · gear=Disp:Name[显示],Color:Grade
  - Image `bgLv`  · xy=84,74 wh=31x50 · grp=Shuxing
  - TextField `txt_dengji`  · data=text=3801----<autogen-end>---- · xy=86,83 wh=24x32 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Group `Shuxing`  · xy=1,74 wh=114x71 · gear=Disp:SlotState[已派遣武将],Disp2:Round
  - Graph `effPoint`  · xy=59,59 wh=0x0
  - Graph `effReward`  · xy=59,59 wh=0x0
  - extGLoader `Kind`  · data=gearIcon=0,1,2-ui/hero/icon_zheng.png|ui/hero/icon_xue.png|u… · icon=bav2t8sjghbpubin88 · xy=-5,-3 wh=42x42 · gear=Disp:SlotState[已派遣武将],Icon:Kind,Disp2:Kind
  - Image `imgLock`  · xy=58,58 wh=48x30 · gear=Disp:SlotState[槽位未解锁]
  - Image `imgAdd`  · xy=61,58 wh=42x47 · gear=Disp:SlotState[未派遣武将],XY:Round,Size:Round
  - Component `comState`  · xy=89,37 wh=46x46 · grp=n82 · gear=Disp:SlotState[已派遣武将],Disp2:Round  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Group `n82`  · xy=66,14 wh=46x46 · gear=Disp:PolStateIcon[显示]
  - Graph `effUp`  · xy=94,31 wh=0x0 · gear=Disp:lock[已拥有]
  - Graph `n93`  · xy=-1,-1 wh=118x146 · gear=Disp:Round[方形头像],Disp2:lock
  - Image `n94`  · xy=82,82 wh=28x28 · gear=Disp:lock[未有],Disp2:Round
- TextField `txtTroopName`  · data=text=12442----<autogen-end>---- · xy=22,75 wh=148x34 · grp=groupTroopCard · gear=Color:State
- Component `comTroopState`  · xy=165,50 wh=46x46 · grp=groupTroopCard · gear=Disp:State[已上阵且选中,已上阵未选中] · rel→txtTroopName  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- Image `imgAddBg`  · xy=138,202 wh=116x114 · grp=groupAdd
- Button `BtnAdd`  · xy=116,181 wh=44x44 · grp=groupAdd  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=3,0 wh=38x38 · rel→BtnAdd
- Group `groupAdd`  · xy=80,145 wh=116x114 · grp=groupTroopCard · gear=Disp:State[已解锁未上阵]
- extGLoader `imgState`  · icon=hz0pqm7nrio9ipkfmb · xy=224,57 wh=36x36 · grp=edit · gear=Disp:outside[已出征]
- Button `btnSet`  · icon=hz0pqm7nrio9ipkfm8 · xy=217,50 wh=50x50 · grp=edit · gear=Disp:outside[未出征]
  - extGLoader `icon`  · icon=hz0pqm7nrio9ipkfm8 · xy=25,25 wh=50x50
- Group `edit`  · xy=217,50 wh=50x50 · grp=groupTroopCard · gear=Disp:State[已上阵且选中,已上阵未选中]
- TextField `txtNone`  · data=text=12443----<autogen-end>---- · xy=139,233 wh=124x29 · grp=groupBuff · gear=Disp:BuffCnt[无加成],Color:State,Disp2:State
- Graph `bg02`  · xy=67,221 wh=175x32 · grp=groupAttrBuff
- Component `comIcon1`  · xy=29,219 wh=40x40 · grp=groupAttrBuff  · ctrl: `Icon`[负重,采矿速度加成,建设速度加成,资源运输速度加成,军垦产量加成,商队铜币]
  - extGLoader `loaderIcon`  · data=gearIcon=1,2,3,6,7-ui://hz0pqm7ntcxripkft1|ui://hz0pqm7ntcxr… · icon=hz0pqm7np48lipkfra · xy=20,20 wh=40x40 · gear=Icon:Icon
- TextField `txtAttrBuff`  · text=8.60% · xy=75,237 wh=164x32 · grp=groupAttrBuff · gear=Color:State
- Group `groupAttrBuff`  · xy=29,219 wh=213x40 · grp=groupBuff · gear=Disp:BuffCnt[一项加成,两项加成]
- Graph `bg03`  · xy=67,259 wh=175x32 · grp=groupAttrBuff2
- Component `comIcon2`  · xy=29,257 wh=40x40 · grp=groupAttrBuff2  · ctrl: `Icon`[负重,采矿速度加成,建设速度加成,资源运输速度加成,军垦产量加成,商队铜币]
  - extGLoader `loaderIcon`  · data=gearIcon=1,2,3,6,7-ui://hz0pqm7ntcxripkft1|ui://hz0pqm7ntcxr… · icon=hz0pqm7np48lipkfra · xy=20,20 wh=40x40 · gear=Icon:Icon
- TextField `txtAttrBuff2`  · data=text=5973----<autogen-end>---- · xy=74,275 wh=166x32 · grp=groupAttrBuff2 · gear=Color:State
- Group `groupAttrBuff2`  · xy=29,257 wh=213x40 · grp=groupBuff · gear=Disp:BuffCnt[两项加成]
- Group `groupBuff`  · xy=29,219 wh=213x78 · grp=groupTroopCard · gear=Disp:State[已上阵且选中,已上阵未选中]
- Graph `bg01`  · xy=67,297 wh=175x32 · grp=groupDist
- Image `imgBgDist`  · xy=47,312 wh=32x32 · grp=groupDist
- Image `imgDist`  · xy=47,312 wh=16x24 · grp=groupDist
- TextField `n63`  · xy=75,312 wh=146x32 · grp=groupDist · gear=Disp:outside[未出征],Color:State,Disp2:gate
- TextField `txtOutTips`  · data=text=6178----<autogen-end>---- · xy=70,312 wh=124x34 · grp=groupDist · gear=Disp:outside[已出征],Color:State
- TextField `txttips2`  · data=text=7447----<autogen-end>---- · xy=74,312 wh=48x32 · grp=groupDist · gear=Disp:gate[跨多个州],Color:State,Disp2:outside
- Button `btnPassGate`  · xy=241,312 wh=54x54 · grp=groupDist · gear=Disp:gate[相邻州]  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=27,27 wh=50x50 · gear=Color:button · rel→btnPassGate
- Group `groupDist`  · xy=31,285 wh=237x54 · grp=groupInfo · gear=Disp:State[已上阵且选中,已上阵未选中],Disp2:NoDist
- Group `groupInfo`  · xy=31,285 wh=237x54 · grp=groupTroopCard · gear=Disp:outside[未出征] · rel→groupBuff
- Image `imgMask`  · xy=8,50 wh=259x294 · grp=groupEnChoose · gear=Disp:State[已上阵未选中,5]
- Image `imgUnableBg`  · xy=138,191 wh=259x34 · grp=groupUnableTips
- TextField `txtUnableTips`  · data=text=12444----<autogen-end>---- · xy=137,191 wh=104x29 · grp=groupUnableTips
- Group `groupUnableTips`  · xy=8,174 wh=259x34 · grp=groupEnChoose · gear=Disp:State[已上阵未选中,5]
- Group `groupEnChoose`  · xy=8,50 wh=259x294 · grp=groupTroopCard · gear=Disp:EnChoose[不可选]
- Group `groupTroopCard`  · xy=1,4 wh=270x340 · gear=XY:State

---

## ComHeroIcon  `dsrooh`

ctrl: `HaveHero`[否,是]
- Component `comHeroHead`  · xy=0,-1 wh=108x108 · grp=groupHeroIcon  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
  - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
  - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
  - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
  - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
  - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
  - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
  - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
  - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
  - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
  - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
  - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
  - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
  - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
  - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=71,3 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
  - TextField `txtHeroLv`  · xy=101,19 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
  - Group `groupLv`  · xy=71,0 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
  - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
  - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
  - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
  - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
  - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
  - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
  - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
  - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `imgAdd`  · xy=53,53 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
  - Image `imgLock`  · xy=55,55 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
  - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
  - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
  - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
  - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
  - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
  - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
  - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
  - Graph `effProUp`  · xy=58,56 wh=0x0
  - Image `imgTroopBg`  · xy=0,0 wh=32x36 · grp=groupTroop
  - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=16,-2 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
  - Group `groupTroop`  · xy=0,-2 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
  - Component `comTroopState`  · xy=79,0 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Image `imgSoldierBg`  · xy=107,87 wh=38x38 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgSoldierBg01`  · xy=107,87 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
  - Image `imgOSoldierBg`  · xy=108,87 wh=38x38 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgOSoldierBg01`  · xy=108,87 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
  - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=107,87 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
  - Graph `effSoldierType`  · xy=102,79 wh=0x0
  - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
  - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
  - Graph `effReward`  · xy=60,59 wh=0x0
  - Graph `effNew2`  · xy=26,29 wh=0x0
  - Graph `effUp`  · xy=19,27 wh=0x0
  - Graph `effNode`  · xy=54,54 wh=0x0
  - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
  - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
  - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
  - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
  - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
  - List `listStar`  · xy=12,84 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
  - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
  - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
  - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
  - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
  - Component `redPoint`  · xy=100,30 wh=0x0
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
  - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
  - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
  - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
  - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
- Graph `imgMask`  · xy=32,74 wh=64x20 · grp=groupPower
- Image `imgPower`  · xy=22,76 wh=20x20 · grp=groupPowerValue
- TextField `txtPowerValue`  · xy=42,75 wh=22x26 · grp=groupPowerValue
- Group `groupPowerValue`  · xy=12,62 wh=41x26 · grp=groupPower · rel→imgMask
- Group `groupPower`  · xy=0,62 wh=64x26 · grp=groupHeroIcon · gear=Disp:HaveHero[是]
- Group `groupHeroIcon`  · xy=0,-1 wh=106x106

---

## ComInfoTIps  `r7xk1w9znu4`

ctrl: `tips`[多部队出征]
- Image `imgBg`  · xy=-1,1 wh=400x85
- TextField `txtDes`  · data=text=12445----<autogen-end>---- · xy=17,7 wh=363x74 · gear=Disp:tips[多部队出征]

---

## ComLimit  `ie5p1w9znt9`

ctrl: `Conditions`[满足,不满足] `Limit`[兵力要求,兵种等级要求]
- Graph `bg`  · xy=0,0 wh=226x36 · rel→
- TextField `n9`  · data=text=6247----gearText=0,1-text_6247|text_6248----<autogen-en… · text=士兵数量要求 · xy=2,3 wh=84x29 · gear=Text:Limit
- TextField `n10`  · data=gearText=1-text_11001----<autogen-end>---- · text=5000 · xy=134,3 wh=45x29 · gear=Color:Conditions,Text:Limit
- Image `imgRight`  · xy=181,5 wh=42x30 · gear=Disp:Conditions[满足]
- Image `imgClose`  · xy=188,1 wh=40x36 · gear=Disp:Conditions[不满足]
- Image `n16`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[满足]
- Image `n17`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[不满足]

---

## ComListTroop  `uz571w9znsz`

- Graph `mask`  · xy=0,0 wh=960x358 · rel→
- List `listChooseTroop`  → item: `ui://q7ulnie0dsrooi`  · xy=2,0 wh=956x358 · rel→

---

## ComPrediction  `gsyr1w9znts`

ctrl: `result`[大胜,小胜,势均力敌,大败,评估中,征兵中，无法预测]
- extGLoader `imgBattleBg`  · data=gearIcon=0,1,2,3,4-ui://q7ulnie0esbe1w9zntw|ui://q7ulnie0esb… · icon=q7ulnie0esbe1w9zntw · xy=114,15 wh=228x30 · grp=groupBattle · gear=Icon:result
- TextField `labelBattle`  · data=text=9225----gearText=0,1,2,3,4,5-text_12446|text_12447|text… · text=优势明显，稳操胜券 · xy=114,15 wh=222x29 · grp=groupBattle · gear=Color:result,Text:result
- Group `groupBattle`  · xy=0,0 wh=228x30

---

## ComResources  `ie5p1w9znt8`

ctrl: `Resources`[木材,铜币]
- Image `imgWoodBg`  · xy=20,20 wh=40x40
- Graph `bgWood`  · xy=40,20 wh=188x36
- Image `imgCoin`  · xy=21,20 wh=40x40 · gear=Disp:Resources[铜币]
- Image `imgWood`  · xy=20,20 wh=40x40 · gear=Disp:Resources[木材]
- TextField `txtWoodHave`  · xy=137,20 wh=53x29 · grp=groupWoodNum
- TextField `labelXiegang1`  · data=text=3221----<autogen-end>---- · xy=168,20 wh=13x29 · grp=groupWoodNum
- TextField `txtWoodNeed`  · xy=199,20 wh=53x29 · grp=groupWoodNum
- Group `groupWoodNum`  · xy=110,5 wh=115x29 · rel→bgWood

---

## ComSolCost  `tw6o1w9znuq`

ctrl: `Relation`[我的,盟友的] `S4+`[否,是]
- Graph `n4`  · xy=0,0 wh=228x90 · gear=Size:S4+
- Graph `n0`  · xy=0,0 wh=228x29 · grp=n2
- TextField `n1`  · data=text=13832----gearText=0-text_12451-text_13832----<autogen-e… · text=我的预备兵消耗 · xy=120,14 wh=124x29 · grp=n2 · gear=Disp:Relation[我的],Text:S4+
- TextField `txtName`  · data=gearText=1-none----<autogen-end>---- · text=玩家名称六字预备兵消耗 · xy=114,15 wh=204x29 · grp=n2 · gear=Disp:Relation[盟友的],Text:S4+
- TextField `n5`  · data=text=5068----<autogen-end>---- · xy=2,43 wh=64x29 · grp=groupSolCnt
- TextField `txtSolCurCnt`  · text=320000 · xy=151,44 wh=65x29 · grp=groupSolCnt · rel→txtSolSubCnt
- TextField `txtSolSubCnt`  · text=(-25000) · xy=229,44 wh=81x29 · grp=groupSolCnt
- Group `groupSolCnt`  · xy=2,29 wh=227x30 · grp=n18
- TextField `n14`  · data=text=13544----<autogen-end>---- · xy=2,73 wh=84x29 · grp=groupSpSolCnt
- TextField `txtSpSolCurCnt`  · text=320000 · xy=151,73 wh=65x29 · grp=groupSpSolCnt · rel→txtSpSolSubCnt
- TextField `txtSpSolSubCnt`  · text=(-25000) · xy=229,73 wh=81x29 · grp=groupSpSolCnt
- Group `groupSpSolCnt`  · xy=2,59 wh=227x29 · grp=n18 · gear=Disp:S4+[是]
- TextField `n6`  · data=text=12452----<autogen-end>---- · xy=2,74 wh=84x29 · grp=groupLimitSolCnt
- TextField `txtSolLCurCnt`  · text=320000 · xy=151,73 wh=65x29 · grp=groupLimitSolCnt · rel→txtSolLSubCnt
- TextField `txtSolLSubCnt`  · text=(-25000) · xy=229,73 wh=81x29 · grp=groupLimitSolCnt
- Group `groupLimitSolCnt`  · xy=2,59 wh=227x30 · grp=n18
- Group `n18`  · xy=2,29 wh=227x60 · grp=n2
- Group `n2`  · xy=0,0 wh=229x89

---

## ComSoldierIcon  `f8e8ow`

ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
- Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
- extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→

---

## ComStateTips  `bia91w9zntp`

- Image `imgBg`  · xy=-35,-385 wh=418x291
- Image `imgArrow`  · xy=-3,-88 wh=12x16
- TextField `labelTitle`  · data=text=4007----<autogen-end>---- · xy=-25,-367 wh=92x32
- Image `imgLine`  · xy=-25,-352 wh=380x1
- List `listState`  → item: `ui://8j9fnm87f4smipkfek`  · xy=-19,-346 wh=490x301

---

## ComTarget  `12p2x1w9znsw`

ctrl: `IfInside`[否,是] `ShowInfo`[否,是] `ShowRestrain`[否,是]
- Image `imgInside`  · xy=0,0 wh=152x106 · gear=Disp:IfInside[是]
- extGLoader `imgIcon`  · xy=0,0 wh=104x155
- Graph `effNode`  · xy=0,0 wh=0x0
- List `listInfo`  → item: `ui://8j9fnm87s9uzlm89rp`  · xy=0,-84 wh=120x90 · gear=Disp:ShowInfo[是]
- Component `comRestrain`  · xy=0,-196 wh=152x36 · gear=Disp:ShowRestrain[是]  · ctrl: `Kz`[克制,被克] `SoldierType`[盾,弓,骑]
  - Image `n0`  · xy=0,0 wh=152x36 · gear=Disp:Kz[克制] · rel→comRestrain
  - Image `n1`  · xy=0,0 wh=152x36 · gear=Disp:Kz[被克] · rel→comRestrain
  - Image `n2`  · xy=35,19 wh=80x12 · gear=Disp:Kz[克制] · rel→comRestrain
  - Image `n3`  · xy=32,19 wh=80x12 · gear=Disp:Kz[被克] · rel→comRestrain
  - TextField `txtBkz`  · data=text=5456----<autogen-end>---- · xy=77,17 wh=64x29 · gear=Disp:Kz[被克] · rel→comRestrain
  - TextField `txtKz`  · data=text=5455----<autogen-end>---- · xy=52,3 wh=44x29 · gear=Disp:Kz[克制] · rel→comRestrain
  - extGLoader `iconSoldierType`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=6,4 wh=28x28 · gear=Icon:SoldierType · rel→comRestrain
  - extGLoader `iconSoldierType2`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=117,4 wh=28x28 · gear=Icon:SoldierType · rel→comRestrain
  - Graph `effPoint1`  · xy=71,16 wh=0x0 · gear=Disp:Kz[克制] · rel→comRestrain
  - Graph `effPoint2`  · xy=71,16 wh=0x0 · gear=Disp:Kz[被克] · rel→comRestrain

---

## ComTeamstate  `wrdy1w9zntb`

ctrl: `c1`[部队驻守器械,部队操作器械,部队触发陷阱]
- extGLoader `n0`  · data=gearIcon=0,1,2-ui://hz0pqm7nwrdylm89zo|ui://hz0pqm7nwrdylm89… · icon=hz0pqm7nwrdylm89zo · xy=0,0 wh=46x46 · gear=Icon:c1

---

## ComTroopCard  `dsrooi`

ctrl: `State`[已上阵,已上阵且选中,未上阵,未解锁,不可出征,距离过远] `MoreSelect`[否,是,多选-无法前往] `Outside`[否,是] `TeamState`[不显示,显示] `assistForce`[不显示,显示] `Distance`[否,是] `RallyCaptain`[隐藏,显示] `Restrain`[不显示,显示] `isAddSoidier`[否,是] `MyTroop`[我的部曲,托管部曲] `MyOp`[未委托,委托，未被操控,委托，已被操控] `TransportCd`[隐藏,显示] `Tip`[显示,隐藏] `IfAddSol`[否,是] `ship`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Graph `touchArea`  · xy=0,8 wh=258x357 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远]
- Component `n146`  · xy=-1,78 wh=258x36 · grp=groupTroopCard · gear=Disp:Restrain[显示]  · ctrl: `Kz`[克制,被克] `SoldierType`[盾,弓,骑]
  - Image `n0`  · xy=0,0 wh=258x36 · gear=Disp:Kz[克制] · rel→n146
  - Image `n1`  · xy=0,0 wh=258x36 · gear=Disp:Kz[被克] · rel→n146
  - Image `n2`  · xy=88,19 wh=80x12 · gear=Disp:Kz[克制] · rel→n146
  - Image `n3`  · xy=85,19 wh=80x12 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtBkz`  · data=text=5456----<autogen-end>---- · xy=130,17 wh=64x29 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtKz`  · data=text=5455----<autogen-end>---- · xy=105,3 wh=44x29 · gear=Disp:Kz[克制] · rel→n146
  - extGLoader `iconSoldierType`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=59,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - extGLoader `iconSoldierType2`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=170,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - Graph `effPoint1`  · xy=124,16 wh=0x0 · gear=Disp:Kz[克制] · rel→n146
  - Graph `effPoint2`  · xy=124,16 wh=0x0 · gear=Disp:Kz[被克] · rel→n146
- extGLoader `imgBg`  · data=gearIcon=0,4,5-ui://q7ulnie0f8e8op|ui://q7ulnie0f8e8op|ui://… · icon=q7ulnie0f8e8op · xy=-1,114 wh=258x236 · grp=groupTroopCard · gear=Icon:State
- Image `n170`  · xy=-1,124 wh=62x28 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Graph `n141`  · xy=-1,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵,未上阵,未解锁,不可出征,距离过远]
- Graph `n145`  · xy=16,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵且选中],Disp2:RallyCaptain
- Graph `n144`  · xy=33,130 wh=76x20 · grp=groupName · gear=Disp:RallyCaptain[显示],Disp2:State
- TextField `txtName`  · data=text=11358----<autogen-end>---- · xy=127,139 wh=70x32 · grp=groupName · gear=Color:State
- TextField `n171`  · data=text=11490----<autogen-end>---- · xy=5,122 wh=48x32 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Group `groupName`  · xy=-1,122 wh=163x33 · grp=groupTroopCard · gear=Disp:MyTroop[我的部曲]
- Image `n165`  · xy=-1,124 wh=62x28 · grp=n158 · gear=Disp:MyTroop[托管部曲]
- TextField `n156`  · data=text=11490----<autogen-end>---- · xy=5,138 wh=48x32 · grp=n158
- TextField `txtAName`  · text=玩家名称六字 · xy=128,138 wh=136x32 · grp=n158 · gear=Color:State
- Group `n158`  · xy=-1,122 wh=197x32 · grp=groupTroopCard · gear=Disp:MyTroop[托管部曲]
- Component `comTroopState`  · xy=219,139 wh=0x46 · grp=groupTroopCard · gear=Disp:Outside[是] · rel→imgBg  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- List `listHeroIcon`  → item: `ui://q7ulnie0dsrooh`  · xy=0,166 wh=248x68 · grp=groupTroopCard · gear=Look:State
- Image `imgBgDist`  · xy=21,299 wh=36x36 · grp=groupDistance
- Image `imgDist`  · xy=21,299 wh=16x24 · grp=groupDistance
- TextField `txtDistLocal`  · xy=42,299 wh=35x29 · grp=n191 · gear=Color:State
- TextField `labelDist1`  · data=text=5600----<autogen-end>---- · xy=77,299 wh=24x29 · grp=n191 · gear=Color:State · rel→txtDistLocal
- Group `n191`  · xy=42,284 wh=59x29 · grp=groupDistance
- Group `groupDistance`  · xy=3,281 wh=98x36 · grp=groupTroopCard · gear=Disp:Distance[是]
- Graph `imgBg3`  · xy=-1,351 wh=258x34 · grp=n151
- TextField `txtTime`  · xy=55,368 wh=70x29 · grp=n151
- Image `imgTime`  · xy=20,357 wh=23x22 · grp=n151
- Group `n151`  · xy=-1,351 wh=258x34 · grp=groupTime
- Group `groupTime`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[否,是],Disp2:State
- Graph `imgGoTips`  · xy=-1,351 wh=258x34 · grp=groupGoTips
- TextField `labelGoTips`  · data=text=5935----<autogen-end>---- · xy=127,368 wh=76x26 · grp=groupGoTips · rel→imgGoTips
- Group `groupGoTips`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[多选-无法前往],Disp2:State
- Component `comAutoUseFood`  · xy=-1,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseFood
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseFood
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseFood
- Component `comAutoUseSol`  · xy=128,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseSol
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseSol
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseSol
- List `listTeamstate`  → item: `ui://q7ulnie0wrdy1w9zntb`  · xy=108,116 wh=137x46 · grp=groupTroopCard · gear=Disp:TeamState[显示]
- Button `btnEdit`  · icon=hz0pqm7nrio9ipkfm8 · xy=206,114 wh=50x50 · grp=groupTroopCard · gear=Disp:Outside[否],Disp2:MyTroop
  - extGLoader `icon`  · icon=hz0pqm7nrio9ipkfm8 · xy=25,25 wh=50x50
- Image `imgBgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `imgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `n190`  · xy=155,287 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵且选中] · rel→txtShipName
- Image `n189`  · xy=155,287 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵,不可出征,距离过远] · rel→txtShipName
- TextField `txtShipName`  · xy=156,299 wh=85x26 · grp=groupShip · gear=Color:State
- Group `groupShip`  · xy=115,281 wh=131x36 · grp=groupTroopCard · gear=Disp:ship[显示]
- Image `imgMask`  · xy=-1,114 wh=259x236 · grp=groupTroopCard · gear=Disp:State[不可出征,距离过远]
- Component `comSoldierIcon`  · xy=21,260 wh=36x36 · grp=groupTroopCard  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon
- Button `btnAddTroops`  · icon=hz0pqm7nogs2q46s · xy=3,242 wh=36x36 · grp=n152 · gear=Disp:Outside[否],Disp2:MyTroop  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=36x36 · gear=Disp:button[] · rel→btnAddTroops
  - Component `comRedPoint`  · xy=33,1 wh=0x0 · rel→btnAddTroops
- Group `n152`  · xy=3,242 wh=36x36 · grp=groupTroopCard
- TextField `txtTroopsNow`  · xy=196,254 wh=50x29 · grp=groupTroops · gear=Color:State · rel→labelXieGang
- TextField `labelXieGang`  · data=text=3221----<autogen-end>---- · xy=204,254 wh=12x29 · grp=groupTroops · gear=Color:State · rel→txtTroopsFull
- TextField `txtTroopsFull`  · xy=252,254 wh=52x29 · grp=groupTroops · gear=Color:State
- Group `groupTroops`  · xy=146,240 wh=106x29 · grp=groupTroopCard · gear=Disp:IfAddSol[否]
- TextField `txtSolCurCnt`  · text=24000 · xy=189,257 wh=55x29 · grp=groupAddSol · rel→txtSolAddCnt
- TextField `txtSolAddCnt`  · text=+25000 · xy=251,257 wh=65x29 · grp=groupAddSol
- Group `groupAddSol`  · xy=134,242 wh=117x29 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
- ProgressBar `progressSoldier`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[否]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progressSoldier
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progressSoldier
- ProgressBar `progAddSol`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progAddSol
  - Graph `addSol`  · xy=1,1 wh=208x6 · rel→progAddSol
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progAddSol
- Image `n166`  · xy=42,243 wh=105x26 · grp=groupTroopCard · gear=Disp:State[已上阵,不可出征,距离过远]
- Image `n168`  · xy=42,243 wh=105x26 · grp=groupTroopCard · gear=Disp:State[已上阵且选中]
- TextField `n167`  · data=text=5499----<autogen-end>---- · xy=42,242 wh=102x26 · grp=groupTroopCard · gear=Color:State
- Graph `n150`  · xy=-1,207 wh=258x40 · grp=groupAddSoldier
- TextField `txtAddSoldier`  · xy=129,226 wh=34x29 · grp=groupAddSoldier
- Group `groupAddSoldier`  · xy=-1,207 wh=258x40 · grp=n164 · gear=Disp:isAddSoidier[是]
- Image `imgUnableBg`  · xy=129,224 wh=259x35 · grp=n178
- TextField `txtUnableTips`  · xy=128,224 wh=246x29 · grp=n178
- Group `n178`  · xy=0,207 wh=259x35 · grp=groupUnableTips · gear=Disp:Tip[显示]
- Group `groupUnableTips`  · xy=0,207 wh=259x35 · grp=n164 · gear=Disp:State[不可出征,距离过远],Disp2:MyOp
- Image `n159`  · xy=-1,207 wh=258x65 · grp=groupUnableOp · gear=Size:MyOp
- TextField `txtUnableOp`  · data=text=9569----<autogen-end>---- · xy=128,237 wh=228x29 · grp=n172
- TextField `txtOpName`  · xy=128,266 wh=124x29 · grp=n172 · gear=Disp:MyOp[委托，已被操控]
- Group `n172`  · xy=14,223 wh=228x29 · grp=groupUnableOp · rel→n159
- Group `groupUnableOp`  · xy=-1,207 wh=258x65 · grp=n164 · gear=Disp:MyOp[委托，未被操控,委托，已被操控],Disp2:State
- Image `n173`  · xy=-1,242 wh=258x65 · grp=groupTransportCd
- TextField `txtTransCd`  · data=text=11130----<autogen-end>---- · xy=128,258 wh=246x29 · grp=n176
- TextField `txtTansCdTime`  · xy=128,287 wh=75x29 · grp=n176
- Group `n176`  · xy=5,244 wh=246x58 · grp=groupTransportCd · rel→n173
- Group `groupTransportCd`  · xy=-1,242 wh=258x65 · grp=n164 · gear=Disp:TransportCd[显示],Disp2:State
- Group `n164`  · xy=0,207 wh=0x0 · grp=groupTroopCard · rel→
- Group `groupTroopCard`  · xy=-1,78 wh=259x307 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远],XY:State · rel→
- Image `imgBg4`  · xy=0,114 wh=258x236 · grp=groupFree
- TextField `labelFree`  · data=text=1971----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupFree
- Image `imgAddIcon`  · xy=129,244 wh=44x44 · grp=groupFree
- Group `groupFree`  · xy=0,114 wh=258x236 · gear=Disp:State[未上阵]
- Image `imgBg5`  · xy=0,114 wh=258x236 · grp=groupLock
- TextField `labelLock`  · data=text=2605----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupLock
- Component `UnlockSkip`  · xy=17,197 wh=222x100 · grp=groupLock
  - RichTextField `txtUnlockTips`  · data=text=12036----<autogen-end>---- · xy=190,48 wh=156x26 · grp=groupUnlock
  - Image `imgArrow`  · xy=197,48 wh=15x22 · grp=groupUnlock
  - Group `groupUnlock`  · xy=34,35 wh=171x26
- Group `groupLock`  · xy=0,114 wh=258x236 · gear=Disp:State[未解锁]
- Image `n127`  · xy=0,0 wh=258x50 · grp=groupXieZhu
- Component `npcForce`  · xy=9,-5 wh=120x116 · grp=groupXieZhu  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
  - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
  - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
  - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
  - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
  - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
  - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
  - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
  - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
  - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
  - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
  - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
  - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
  - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
  - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=64,59 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
  - TextField `txtHeroLv`  · xy=94,75 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
  - Group `groupLv`  · xy=64,56 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
  - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
  - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
  - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
  - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
  - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
  - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
  - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
  - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `imgAdd`  · xy=54,54 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
  - Image `imgLock`  · xy=55,60 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
  - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
  - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
  - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
  - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
  - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
  - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
  - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
  - Graph `effProUp`  · xy=58,56 wh=0x0
  - Image `imgTroopBg`  · xy=74,13 wh=32x36 · grp=groupTroop
  - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=90,11 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
  - Group `groupTroop`  · xy=74,11 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
  - Component `comTroopState`  · xy=77,7 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Image `imgSoldierBg`  · xy=102,79 wh=46x46 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgSoldierBg01`  · xy=102,79 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
  - Image `imgOSoldierBg`  · xy=102,78 wh=46x46 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgOSoldierBg01`  · xy=108,83 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
  - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=102,79 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
  - Graph `effSoldierType`  · xy=102,79 wh=0x0
  - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
  - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
  - Graph `effReward`  · xy=60,59 wh=0x0
  - Graph `effNew2`  · xy=26,29 wh=0x0
  - Graph `effUp`  · xy=19,27 wh=0x0
  - Graph `effNode`  · xy=54,54 wh=0x0
  - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
  - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
  - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
  - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
  - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
  - List `listStar`  · xy=13,93 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
  - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
  - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
  - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
  - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
  - Component `redPoint`  · xy=100,30 wh=0x0
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
  - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
  - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
  - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
  - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
- TextField `txtHero`  · data=text=12453----<autogen-end>---- · xy=74,-1 wh=136x32 · grp=groupXieZhu
- Component `comSoldierIcon1`  · xy=84,36 wh=36x36 · grp=groupXieZhu  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon1
- TextField `txtTroopsNow1`  · xy=93,34 wh=40x29 · grp=groupTroopsXieZhu
- TextField `labelXieGang1`  · data=text=3221----<autogen-end>---- · xy=133,34 wh=12x29 · grp=groupTroopsXieZhu
- TextField `txtTroopsFull1`  · xy=147,34 wh=52x29 · grp=groupTroopsXieZhu
- Group `groupTroopsXieZhu`  · xy=93,19 wh=108x29 · grp=groupXieZhu
- Graph `graphAssistEff`  · xy=123,26 wh=0x0 · grp=groupXieZhu
- Group `groupXieZhu`  · xy=0,-5 wh=258x116 · gear=Disp:assistForce[显示],Disp2:State
- Button `btnCaptain`  · title=作为集结队长 · xy=0,92 wh=76x40 · gear=Disp:RallyCaptain[显示],Disp2:State  · ctrl: `button`[up,down]
  - Image `n44`  · xy=0,6 wh=76x28 · grp=groupUp
  - TextField `labelUp`  · data=text=6836----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupUp
  - Group `groupUp`  · xy=0,4 wh=76x32 · gear=Disp:button[up]
  - Image `n45`  · xy=0,6 wh=76x28 · grp=groupDown
  - TextField `labelDown`  · data=text=7516----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupDown
  - Group `groupDown`  · xy=0,4 wh=76x32 · gear=Disp:button[down]

---

## ComUnlock  `ijk41w9zntz`

- RichTextField `txtUnlockTips`  · data=text=12036----<autogen-end>---- · xy=190,48 wh=156x26 · grp=groupUnlock
- Image `imgArrow`  · xy=197,48 wh=15x22 · grp=groupUnlock
- Group `groupUnlock`  · xy=34,35 wh=171x26

---

## kr/ComTroopCard  `ky7e1w9znv0`

ctrl: `State`[已上阵,已上阵且选中,未上阵,未解锁,不可出征,距离过远] `MoreSelect`[否,是,多选-无法前往] `Outside`[否,是] `TeamState`[不显示,显示] `assistForce`[不显示,显示] `Distance`[否,是] `RallyCaptain`[隐藏,显示] `Restrain`[不显示,显示] `isAddSoidier`[否,是] `MyTroop`[我的部曲,托管部曲] `MyOp`[未委托,委托，未被操控,委托，已被操控] `TransportCd`[隐藏,显示] `Tip`[显示,隐藏] `IfAddSol`[否,是] `ship`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Graph `touchArea`  · xy=0,8 wh=258x357 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远]
- Component `n146`  · xy=-1,78 wh=258x36 · grp=groupTroopCard · gear=Disp:Restrain[显示]  · ctrl: `Kz`[克制,被克] `SoldierType`[盾,弓,骑]
  - Image `n0`  · xy=0,0 wh=258x36 · gear=Disp:Kz[克制] · rel→n146
  - Image `n1`  · xy=0,0 wh=258x36 · gear=Disp:Kz[被克] · rel→n146
  - Image `n2`  · xy=88,19 wh=80x12 · gear=Disp:Kz[克制] · rel→n146
  - Image `n3`  · xy=85,19 wh=80x12 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtBkz`  · data=text=5456----<autogen-end>---- · xy=130,17 wh=64x29 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtKz`  · data=text=5455----<autogen-end>---- · xy=105,3 wh=44x29 · gear=Disp:Kz[克制] · rel→n146
  - extGLoader `iconSoldierType`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=59,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - extGLoader `iconSoldierType2`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=170,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - Graph `effPoint1`  · xy=124,16 wh=0x0 · gear=Disp:Kz[克制] · rel→n146
  - Graph `effPoint2`  · xy=124,16 wh=0x0 · gear=Disp:Kz[被克] · rel→n146
- extGLoader `imgBg`  · data=gearIcon=0,4,5-ui://q7ulnie0f8e8op|ui://q7ulnie0f8e8op|ui://… · icon=q7ulnie0f8e8op · xy=-1,114 wh=258x236 · grp=groupTroopCard · gear=Icon:State
- Image `n170`  · xy=-1,124 wh=62x28 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Graph `n141`  · xy=-1,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵,未上阵,未解锁,不可出征,距离过远]
- Graph `n145`  · xy=16,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵且选中],Disp2:RallyCaptain
- Graph `n144`  · xy=33,130 wh=76x20 · grp=groupName · gear=Disp:RallyCaptain[显示],Disp2:State
- TextField `txtName`  · data=text=11358----<autogen-end>---- · xy=127,139 wh=70x32 · grp=groupName · gear=Color:State
- TextField `n171`  · data=text=11490----<autogen-end>---- · xy=5,122 wh=48x32 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Group `groupName`  · xy=-1,122 wh=163x33 · grp=groupTroopCard · gear=Disp:MyTroop[我的部曲]
- Image `n165`  · xy=-1,124 wh=62x28 · grp=n158 · gear=Disp:MyTroop[托管部曲]
- TextField `n156`  · data=text=11490----<autogen-end>---- · xy=5,138 wh=48x32 · grp=n158
- TextField `txtAName`  · text=玩家名称六字 · xy=128,138 wh=136x32 · grp=n158 · gear=Color:State
- Group `n158`  · xy=-1,122 wh=197x32 · grp=groupTroopCard · gear=Disp:MyTroop[托管部曲]
- Component `comTroopState`  · xy=219,139 wh=0x46 · grp=groupTroopCard · gear=Disp:Outside[是] · rel→imgBg  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- List `listHeroIcon`  → item: `ui://q7ulnie0dsrooh`  · xy=0,166 wh=248x68 · grp=groupTroopCard · gear=Look:State
- Image `imgBgDist`  · xy=21,299 wh=36x36 · grp=groupDistance
- Image `imgDist`  · xy=21,299 wh=16x24 · grp=groupDistance
- TextField `txtDistLocal`  · xy=42,299 wh=35x29 · grp=n191 · gear=Color:State
- TextField `labelDist1`  · data=text=5600----<autogen-end>---- · xy=77,299 wh=24x29 · grp=n191 · gear=Color:State · rel→txtDistLocal
- Group `n191`  · xy=42,284 wh=59x29 · grp=groupDistance
- Group `groupDistance`  · xy=3,281 wh=98x36 · grp=groupTroopCard · gear=Disp:Distance[是]
- Graph `imgBg3`  · xy=-1,351 wh=258x34 · grp=n151
- TextField `txtTime`  · xy=55,368 wh=70x29 · grp=n151
- Image `imgTime`  · xy=20,357 wh=23x22 · grp=n151
- Group `n151`  · xy=-1,351 wh=258x34 · grp=groupTime
- Group `groupTime`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[否,是],Disp2:State
- Graph `imgGoTips`  · xy=-1,351 wh=258x34 · grp=groupGoTips
- TextField `labelGoTips`  · data=text=5935----<autogen-end>---- · xy=127,368 wh=76x26 · grp=groupGoTips · rel→imgGoTips
- Group `groupGoTips`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[多选-无法前往],Disp2:State
- Component `comAutoUseFood`  · xy=-1,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseFood
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseFood
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseFood
- Component `comAutoUseSol`  · xy=128,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseSol
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseSol
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseSol
- List `listTeamstate`  → item: `ui://q7ulnie0wrdy1w9zntb`  · xy=108,116 wh=137x46 · grp=groupTroopCard · gear=Disp:TeamState[显示]
- Button `btnEdit`  · icon=hz0pqm7nrio9ipkfm8 · xy=206,114 wh=50x50 · grp=groupTroopCard · gear=Disp:Outside[否],Disp2:MyTroop
  - extGLoader `icon`  · icon=hz0pqm7nrio9ipkfm8 · xy=25,25 wh=50x50
- Image `imgBgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `imgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `n190`  · xy=155,282 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵且选中] · rel→txtShipName
- Image `n189`  · xy=155,282 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵,不可出征,距离过远] · rel→txtShipName
- TextField `txtShipName`  · xy=156,294 wh=85x26 · grp=groupShip · gear=Color:State
- ProgressBar `progressBarSQ`  · xy=154,309 wh=98x8 · grp=groupShip
  - Graph `n0`  · xy=0,0 wh=98x8 · rel→progressBarSQ
  - Image `bar`  · xy=2,2 wh=94x4 · rel→progressBarSQ
- Group `groupShip`  · xy=115,281 wh=137x36 · grp=groupTroopCard · gear=Disp:ship[显示]
- Image `imgMask`  · xy=-1,114 wh=259x236 · grp=groupTroopCard · gear=Disp:State[不可出征,距离过远]
- Component `comSoldierIcon`  · xy=21,260 wh=36x36 · grp=groupTroopCard  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon
- Button `btnAddTroops`  · icon=hz0pqm7nogs2q46s · xy=3,242 wh=36x36 · grp=n152 · gear=Disp:Outside[否],Disp2:MyTroop  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=36x36 · gear=Disp:button[] · rel→btnAddTroops
  - Component `comRedPoint`  · xy=33,1 wh=0x0 · rel→btnAddTroops
- Group `n152`  · xy=3,242 wh=36x36 · grp=groupTroopCard
- TextField `txtTroopsNow`  · xy=196,254 wh=50x29 · grp=groupTroops · gear=Color:State · rel→labelXieGang
- TextField `labelXieGang`  · data=text=3221----<autogen-end>---- · xy=204,254 wh=12x29 · grp=groupTroops · gear=Color:State · rel→txtTroopsFull
- TextField `txtTroopsFull`  · xy=252,254 wh=52x29 · grp=groupTroops · gear=Color:State
- Group `groupTroops`  · xy=146,240 wh=106x29 · grp=groupTroopCard · gear=Disp:IfAddSol[否]
- TextField `txtSolCurCnt`  · text=24000 · xy=189,257 wh=55x29 · grp=groupAddSol · rel→txtSolAddCnt
- TextField `txtSolAddCnt`  · text=+25000 · xy=251,257 wh=65x29 · grp=groupAddSol
- Group `groupAddSol`  · xy=134,242 wh=117x29 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
- ProgressBar `progressSoldier`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[否]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progressSoldier
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progressSoldier
- ProgressBar `progAddSol`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progAddSol
  - Graph `addSol`  · xy=1,1 wh=208x6 · rel→progAddSol
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progAddSol
- Image `n166`  · xy=42,243 wh=95x26 · grp=groupTroopCard · gear=Disp:State[已上阵,不可出征,距离过远]
- Image `n168`  · xy=42,243 wh=95x26 · grp=groupTroopCard · gear=Disp:State[已上阵且选中]
- TextField `n167`  · data=text=5499----<autogen-end>---- · xy=42,242 wh=88x26 · grp=groupTroopCard · gear=Color:State
- Graph `n150`  · xy=-1,207 wh=258x40 · grp=groupAddSoldier
- TextField `txtAddSoldier`  · xy=129,226 wh=34x29 · grp=groupAddSoldier
- Group `groupAddSoldier`  · xy=-1,207 wh=258x40 · grp=n164 · gear=Disp:isAddSoidier[是]
- Image `imgUnableBg`  · xy=129,224 wh=259x35 · grp=n178
- TextField `txtUnableTips`  · xy=128,224 wh=34x29 · grp=n178
- Group `n178`  · xy=-1,207 wh=259x35 · grp=groupUnableTips · gear=Disp:Tip[显示]
- Group `groupUnableTips`  · xy=-1,207 wh=259x35 · grp=n164 · gear=Disp:State[不可出征,距离过远],Disp2:MyOp
- Image `n159`  · xy=-1,207 wh=258x65 · grp=groupUnableOp · gear=Size:MyOp
- TextField `txtUnableOp`  · data=text=9569----<autogen-end>---- · xy=128,237 wh=64x29 · grp=n172
- TextField `txtOpName`  · xy=128,266 wh=124x29 · grp=n172 · gear=Disp:MyOp[委托，已被操控]
- Group `n172`  · xy=96,223 wh=64x29 · grp=groupUnableOp · rel→n159
- Group `groupUnableOp`  · xy=-1,207 wh=258x65 · grp=n164 · gear=Disp:MyOp[委托，未被操控,委托，已被操控],Disp2:State
- Image `n173`  · xy=-1,242 wh=258x65 · grp=groupTransportCd
- TextField `txtTransCd`  · data=text=11130----<autogen-end>---- · xy=128,259 wh=104x29 · grp=n176
- TextField `txtTansCdTime`  · xy=128,288 wh=75x29 · grp=n176
- Group `n176`  · xy=76,244 wh=104x58 · grp=groupTransportCd · rel→n173
- Group `groupTransportCd`  · xy=-1,242 wh=258x65 · grp=n164 · gear=Disp:TransportCd[显示],Disp2:State
- Group `n164`  · xy=-1,207 wh=0x0 · grp=groupTroopCard · rel→
- Group `groupTroopCard`  · xy=-1,78 wh=259x307 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远],XY:State · rel→
- Image `imgBg4`  · xy=0,114 wh=258x236 · grp=groupFree
- TextField `labelFree`  · data=text=1971----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupFree
- Image `imgAddIcon`  · xy=129,244 wh=44x44 · grp=groupFree
- Group `groupFree`  · xy=0,114 wh=258x236 · gear=Disp:State[未上阵]
- Image `imgBg5`  · xy=0,114 wh=258x236 · grp=groupLock
- TextField `labelLock`  · data=text=2605----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupLock
- Component `UnlockSkip`  · xy=17,197 wh=222x100 · grp=groupLock
  - RichTextField `txtUnlockTips`  · data=text=12036----<autogen-end>---- · xy=190,48 wh=156x26 · grp=groupUnlock
  - Image `imgArrow`  · xy=197,48 wh=15x22 · grp=groupUnlock
  - Group `groupUnlock`  · xy=34,35 wh=171x26
- Group `groupLock`  · xy=0,114 wh=258x236 · gear=Disp:State[未解锁]
- Image `n127`  · xy=0,0 wh=258x50 · grp=groupXieZhu
- Component `npcForce`  · xy=9,-5 wh=120x116 · grp=groupXieZhu  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
  - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
  - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
  - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
  - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
  - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
  - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
  - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
  - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
  - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
  - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
  - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
  - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
  - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
  - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=64,59 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
  - TextField `txtHeroLv`  · xy=94,75 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
  - Group `groupLv`  · xy=64,56 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
  - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
  - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
  - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
  - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
  - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
  - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
  - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
  - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `imgAdd`  · xy=54,54 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
  - Image `imgLock`  · xy=55,60 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
  - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
  - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
  - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
  - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
  - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
  - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
  - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
  - Graph `effProUp`  · xy=58,56 wh=0x0
  - Image `imgTroopBg`  · xy=74,13 wh=32x36 · grp=groupTroop
  - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=90,11 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
  - Group `groupTroop`  · xy=74,11 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
  - Component `comTroopState`  · xy=77,7 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Image `imgSoldierBg`  · xy=102,79 wh=46x46 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgSoldierBg01`  · xy=102,79 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
  - Image `imgOSoldierBg`  · xy=102,78 wh=46x46 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgOSoldierBg01`  · xy=108,83 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
  - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=102,79 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
  - Graph `effSoldierType`  · xy=102,79 wh=0x0
  - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
  - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
  - Graph `effReward`  · xy=60,59 wh=0x0
  - Graph `effNew2`  · xy=26,29 wh=0x0
  - Graph `effUp`  · xy=19,27 wh=0x0
  - Graph `effNode`  · xy=54,54 wh=0x0
  - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
  - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
  - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
  - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
  - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
  - List `listStar`  · xy=13,93 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
  - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
  - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
  - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
  - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
  - Component `redPoint`  · xy=100,30 wh=0x0
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
  - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
  - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
  - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
  - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
- TextField `txtHero`  · data=text=12453----<autogen-end>---- · xy=74,-1 wh=136x32 · grp=groupXieZhu
- Component `comSoldierIcon1`  · xy=84,36 wh=36x36 · grp=groupXieZhu  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon1
- TextField `txtTroopsNow1`  · xy=93,34 wh=40x29 · grp=groupTroopsXieZhu
- TextField `labelXieGang1`  · data=text=3221----<autogen-end>---- · xy=133,34 wh=12x29 · grp=groupTroopsXieZhu
- TextField `txtTroopsFull1`  · xy=147,34 wh=52x29 · grp=groupTroopsXieZhu
- Group `groupTroopsXieZhu`  · xy=93,19 wh=108x29 · grp=groupXieZhu
- Graph `graphAssistEff`  · xy=123,26 wh=0x0 · grp=groupXieZhu
- Group `groupXieZhu`  · xy=0,-5 wh=258x116 · gear=Disp:assistForce[显示],Disp2:State
- Button `btnCaptain`  · title=作为集结队长 · xy=0,92 wh=76x40 · gear=Disp:RallyCaptain[显示],Disp2:State  · ctrl: `button`[up,down]
  - Image `n44`  · xy=0,6 wh=76x28 · grp=groupUp
  - TextField `labelUp`  · data=text=6836----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupUp
  - Group `groupUp`  · xy=0,4 wh=76x32 · gear=Disp:button[up]
  - Image `n45`  · xy=0,6 wh=76x28 · grp=groupDown
  - TextField `labelDown`  · data=text=7516----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupDown
  - Group `groupDown`  · xy=0,4 wh=76x32 · gear=Disp:button[down]

---

## ProgressBar01_But_up  `jtqq1w9znui`

ctrl: `button`[up,down,disable]
- Image `n0`  · xy=0,0 wh=36x36 · gear=Disp:button[] · rel→
- Component `comRedPoint`  · xy=33,1 wh=0x0 · rel→

---

## ResGroundUpTip  `rmm31w9znuo`

- Image `n28`  · xy=1,-193 wh=151x31 · rel→n29
- TextField `n29`  · text=扩建至15级农田 · xy=1,-194 wh=112x32

---

## vi/ButtonAutoBack  `qoqu1w9znuz`

ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
- Graph `imgBg`  · xy=0,0 wh=228x38
- Image `imgCheckBox`  · xy=209,19 wh=40x40
- Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · data=text=12434----<autogen-end>---- · xy=113,18 wh=164x41
- Button `btnInfo`  · xy=-6,-4 wh=46x46 · gear=Disp:btnInfo[显示]
  - Image `imageInfo`  · xy=0,0 wh=46x46

---

## vi/ButtonCheckBox  `qoqu1w9znuw`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=0,0 wh=112x38 · rel→title
- Image `imgCheckBox`  · xy=4,0 wh=40x40
- Image `imgOn`  · xy=5,5 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · text=@标题 · xy=41,4 wh=58x29

---

## vi/Buttonkaizhan  `qoqu1w9znux`

ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
- Image `imgBg`  · xy=0,0 wh=207x38 · rel→,title
- Image `imgCheckBox`  · xy=162,-1 wh=40x40 · rel→title
- Image `imgOn`  · xy=164,3 wh=42x30 · gear=Disp:button[down] · rel→imgCheckBox
- TextField `title`  · xy=38,18 wh=124x26
- Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
  - Image `imageInfo`  · xy=0,0 wh=46x46

---

## vi/ChooseTroops  `qoqu1w9znuu`

ctrl: `MoreSelcet`[否,是] `UsePower`[否,是] `HaveBattle`[否,是] `AutoBack`[不可自动回城,可自动回城] `State`[可出征,无法前往] `IfMoveSelect`[是,否] `Info`[无,披沙沥金,讨凶轸逆] `showAutoDef`[隐藏,展示] `LoadWeight`[否,是] `isRally`[否,是] `TscDef`[否,是] `hasLimitLevel`[无,有] `hasLimitNum`[无,有] `TogetherFight`[隐藏,显示] `leftSCnt`[无,酣斗小霸王] `showJingJie`[不是,是] `togetherSpeed`[隐藏,显示] `isPersonRally`[否,是] `joinRally`[否,是] `IfAddSol`[否,是] `expLimit`[隐藏,显示] `isJungleTroops`[否,冷却中,冷却完毕] `Underpass`[否,是] `isKaiFa`[否,是] `camp`[否,前往建造,前往补给,前往驻防] `Is0Power`[消耗,不消耗] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Graph `clickBg`  · xy=0,0 wh=1280x720 · grp=groupChooseTroop · rel→
- Graph `clickMask`  · xy=0,359 wh=1280x361 · grp=groupChooseTroop · rel→
- Image `imgBgList`  · xy=-150,372 wh=1580x348 · grp=groupChooseTroop · rel→
- Component `listTroop`  · xy=20,395 wh=960x311 · grp=groupChooseTroop · rel→
  - Graph `mask`  · xy=0,0 wh=960x311 · rel→listTroop
  - List `listChooseTroop`  → item: `ui://q7ulnie0dsrooi`  · xy=2,-47 wh=956x358 · rel→listTroop
- Component `comLimit`  · xy=1013,553 wh=228x36 · grp=groupWildBox  · ctrl: `Conditions`[满足,不满足] `Limit`[兵力要求,兵种等级要求]
  - Graph `bg`  · xy=0,0 wh=228x36 · rel→comLimit
  - TextField `n9`  · data=text=6247----gearText=0,1-text_6247|text_6248----<autogen-en… · text=士兵数量要求 · xy=2,3 wh=84x29 · gear=Text:Limit
  - TextField `n10`  · data=gearText=1-text_11001----<autogen-end>---- · text=5000 · xy=134,3 wh=45x29 · gear=Color:Conditions,Text:Limit
  - Image `imgRight`  · xy=181,5 wh=42x30 · gear=Disp:Conditions[满足]
  - Image `imgClose`  · xy=188,1 wh=40x36 · gear=Disp:Conditions[不满足]
  - Image `n16`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[满足]
  - Image `n17`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[不满足]
- Component `comLimit1`  · xy=1013,592 wh=228x36 · grp=groupWildBox  · ctrl: `Conditions`[满足,不满足] `Limit`[兵力要求,兵种等级要求]
  - Graph `bg`  · xy=0,0 wh=228x36 · rel→comLimit1
  - TextField `n9`  · data=text=6247----gearText=0,1-text_6247|text_6248----<autogen-en… · text=士兵等级要求 · xy=2,3 wh=84x29 · gear=Text:Limit
  - TextField `n10`  · data=gearText=1-text_11001----<autogen-end>---- · text=2级 · xy=134,3 wh=34x29 · gear=Color:Conditions,Text:Limit
  - Image `imgRight`  · xy=181,5 wh=42x30 · gear=Disp:Conditions[满足]
  - Image `imgClose`  · xy=188,1 wh=40x36 · gear=Disp:Conditions[不满足]
  - Image `n16`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[满足]
  - Image `n17`  · xy=197,5 wh=26x26 · gear=Disp:Conditions[不满足]
- Group `groupWildBox`  · xy=1013,553 wh=228x75 · grp=groupInfo · gear=Disp:Info[披沙沥金]
- Graph `imgBg1`  · xy=1133,483 wh=224x36 · grp=groupPower · gear=XY:area,Size:area
- TextField `txtPower`  · xy=1245,490 wh=74x26 · grp=n273
- Button `btnGround0Power`  · xy=1238,462 wh=36x53 · grp=n273 · gear=Disp:Is0Power[不消耗]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `img`  · xy=-7,1 wh=50x50 · rel→btnGround0Power
- Group `n273`  · xy=1171,477 wh=74x26 · grp=groupPower · gear=XY:area · rel→imgBg1
- Group `groupPower`  · xy=1017,462 wh=228x41 · grp=groupBaseInfo · gear=Disp:UsePower[是]
- Graph `imgTimeBg1`  · xy=1133,481 wh=224x36 · grp=groupTotalTroops
- Image `bgIcon021`  · xy=1017,463 wh=36x36 · grp=groupTotalTroops
- Image `imgTroopsIcon1`  · xy=1035,481 wh=30x30 · grp=groupTotalTroops
- TextField `labelTotalTroops`  · data=text=1094----<autogen-end>---- · xy=1053,481 wh=135x26 · grp=groupTotalTroops
- TextField `txtTotalTroops`  · xy=1245,481 wh=55x29 · grp=groupTotalTroops
- Group `groupTotalTroops`  · xy=1017,463 wh=228x36 · grp=groupBaseInfo · gear=Disp:MoreSelcet[是],Disp2:IfMoveSelect
- Graph `imgTimeBg`  · xy=1133,517 wh=224x36 · grp=groupIsRally
- Image `bgIcon02`  · xy=1017,499 wh=36x36 · grp=groupIsRally
- Image `imgTroopsIcon`  · xy=1035,517 wh=26x26 · grp=groupIsRally
- TextField `labelRally`  · data=text=7826----<autogen-end>---- · xy=1053,516 wh=127x29 · grp=groupIsRally
- TextField `labelRallyNum`  · xy=1233,517 wh=49x29 · grp=groupIsRally
- Group `groupIsRally`  · xy=1017,499 wh=228x36 · grp=groupBaseInfo · gear=Disp:isRally[是]
- Image `bgIcon04`  · xy=1017,465 wh=36x36 · grp=groupPower · gear=XY:area
- Image `imgPowerIcon`  · xy=1035,483 wh=30x30 · grp=groupPower · gear=XY:area
- TextField `labelPower`  · data=text=5444----<autogen-end>---- · xy=1053,483 wh=124x41 · grp=groupPower · gear=XY:area,Size:area
- Graph `imgLW`  · xy=1133,609 wh=224x36 · grp=groupWeight
- Image `bgIcon05`  · xy=1017,591 wh=36x36 · grp=groupWeight
- Image `n178`  · xy=1020,594 wh=30x30 · grp=groupWeight
- TextField `labelWeight`  · data=text=7822----<autogen-end>---- · xy=1053,609 wh=84x29 · grp=groupWeight
- TextField `txtWeight`  · xy=1233,609 wh=58x29 · grp=groupWeight
- Group `groupWeight`  · xy=1017,591 wh=228x36 · grp=groupBaseInfo · gear=Disp:LoadWeight[是]
- List `listSolCost`  → item: `ui://q7ulnie0tw6o1w9znuq`  · xy=1016,627 wh=228x127 · grp=groupBaseInfo · gear=Disp:IfAddSol[是] · rel→groupTotalTroops
- Group `groupBaseInfo`  · xy=1017,463 wh=0x0 · grp=groupInfo
- Component `labelPrediction`  · xy=1017,605 wh=228x30 · grp=groupInfo · gear=Disp:HaveBattle[是]  · ctrl: `result`[大胜,小胜,势均力敌,大败,评估中,征兵中，无法预测]
  - extGLoader `imgBattleBg`  · data=gearIcon=0,1,2,3,4-ui://q7ulnie0esbe1w9zntw|ui://q7ulnie0esb… · icon=q7ulnie0esbe1w9zntw · xy=114,15 wh=228x30 · grp=groupBattle · gear=Icon:result
  - TextField `labelBattle`  · data=text=9225----gearText=0,1,2,3,4,5-text_12446|text_12447|text… · text=优势明显，稳操胜券 · xy=114,15 wh=222x29 · grp=groupBattle · gear=Color:result,Text:result
  - Group `groupBattle`  · xy=0,0 wh=228x30
- Group `groupInfo`  · xy=1013,463 wh=232x172 · grp=groupChooseTroop · gear=Disp:State[可出征,1] · rel→btnConfirm
- TextField `labelGoTips`  · data=text=8097----<autogen-end>---- · xy=1131,621 wh=184x26 · grp=groupChooseTroop · gear=Disp:State[无法前往] · rel→,btnConfirm
- TextField `labelJingJieTips`  · data=text=11573----<autogen-end>---- · xy=1017,607 wh=226x52 · grp=groupChooseTroop · gear=Disp:State[可出征],Disp2:showJingJie · rel→,btnConfirm
- Button `btnMoreSelect`  · data=title=5442----<autogen-end>---- · title=多选 · xy=20,349 wh=130x38 · grp=groupBtn · gear=Disp:IfMoveSelect[是] · rel→imgBg  · ctrl: `button`[up,down]
  - Image `imgBg`  · xy=0,0 wh=183x38
  - Image `imgCheckBox`  · xy=3,-1 wh=40x40
  - Image `imgOn`  · xy=5,5 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · text=多选 · xy=52,18 wh=110x29
- Button `btntogetherFight`  · data=title=13223----<autogen-end>---- · title=多部队同时开战 · xy=250,349 wh=235x38 · grp=groupBtn · gear=Disp:TogetherFight[显示],Disp2:MoreSelcet · rel→btnMoreSelect  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Image `imgBg`  · xy=117,19 wh=228x38 · rel→title,btntogetherFight
  - Image `imgCheckBox`  · xy=212,19 wh=40x40 · rel→imgBg
  - Image `imgOn`  · xy=193,3 wh=42x30 · gear=Disp:button[down] · rel→imgBg
  - TextField `title`  · text=多部队同时开战 · xy=115,18 wh=144x29 · rel→imgBg
  - Button `btnInfo`  · xy=0,-4 wh=46x46 · gear=Disp:btnInfo[显示] · rel→imgBg
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Button `btntogetherSpeed`  · data=title=9286----<autogen-end>---- · title=同速行军 · xy=458,349 wh=239x38 · grp=groupBtn · gear=Disp:togetherSpeed[显示],Disp2:MoreSelcet  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Image `imgBg`  · xy=119,19 wh=228x38 · rel→title,btntogetherSpeed
  - Image `imgCheckBox`  · xy=214,19 wh=40x40 · rel→imgBg
  - Image `imgOn`  · xy=195,3 wh=42x30 · gear=Disp:button[down] · rel→imgBg
  - TextField `title`  · text=同速行军 · xy=117,18 wh=144x29 · rel→imgBg
  - Button `btnInfo`  · xy=2,-4 wh=46x46 · gear=Disp:btnInfo[显示] · rel→imgBg
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Group `groupBtn`  · xy=20,349 wh=130x38 · grp=groupChooseTroop · gear=Disp:IfMoveSelect[是],Disp2:camp · rel→groupTime
- Image `n210`  · xy=168,348 wh=829x38 · grp=groupTime · gear=Size:isPersonRally · rel→btnTeamInfo
- TextField `txtPreTime`  · data=text=12438----<autogen-end>---- · xy=183,351 wh=92x32 · grp=groupTime
- Button `btnTime1`  · title=5分钟 · xy=291,349 wh=99x38 · grp=groupTime · rel→txtPreTime  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=5分钟 · xy=39,33 wh=124x29
- Button `btnTime2`  · title=15分钟 · xy=402,349 wh=99x38 · grp=groupTime · rel→btnTime1  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=15分钟 · xy=39,33 wh=124x29
- Button `btnTime3`  · data=title=5058----<autogen-end>---- · title=30分钟 · xy=516,350 wh=99x38 · grp=groupTime · rel→btnTime2  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=30分钟 · xy=39,33 wh=124x29
- Button `btnTime4`  · title=60分钟 · xy=637,349 wh=99x38 · grp=groupTime · rel→btnTime3  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=60分钟 · xy=39,33 wh=124x29
- Button `btnTeamInfo`  · data=title=12435----<autogen-end>---- · title=发送组队信息 · xy=818,349 wh=168x38 · grp=groupTime · gear=Disp:isPersonRally[否] · rel→btnTime4  · ctrl: `button`[up,down]
  - Image `n10`  · xy=21,19 wh=40x40
  - Image `imgGou`  · xy=3,2 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12435----<autogen-end>---- · text=发送组队信息 · xy=39,33 wh=124x29
- Group `groupTime`  · xy=168,348 wh=829x40 · grp=groupChooseTroop · gear=Disp:isRally[是],XY:IfMoveSelect,Disp2:joinRally · rel→
- Button `btnConfirm`  · data=title=5757----gearText=1,2,3-text_5757|text_14173|text_14174… · title=前往 · xy=1130,664 wh=238x68 · grp=groupChooseTroop · gear=Text:camp · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=前往 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnConfirm
- Image `n189`  · xy=1016,604 wh=228x30 · grp=n190
- TextField `n188`  · data=text=8540----<autogen-end>---- · xy=1130,604 wh=164x29 · grp=n190
- Group `n190`  · xy=1016,604 wh=228x30 · grp=groupChooseTroop · gear=Disp:TscDef[是] · rel→btnConfirm
- TextField `n191`  · data=text=8566----<autogen-end>---- · xy=1126,634 wh=94x26 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有]
- TextField `txtLevel`  · data=text=3794----<autogen-end>---- · xy=1215,634 wh=13x26 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有]
- Graph `n196`  · xy=1215,642 wh=13x10 · grp=groupSoldierLimit · gear=Disp:hasLimitLevel[有],Disp2:hasLimitNum
- TextField `n193`  · data=text=8567----<autogen-end>---- · xy=1126,633 wh=94x26 · grp=groupSoldierLimit · gear=Disp:hasLimitNum[有]
- TextField `txtNum`  · text=99999 · xy=1215,633 wh=49x26 · grp=groupSoldierLimit · gear=Disp:hasLimitNum[有]
- Group `groupSoldierLimit`  · xy=1126,634 wh=0x0 · grp=groupChooseTroop · rel→btnConfirm
- Button `btnAutoDef`  · data=title=7756----<autogen-end>---- · title=建造完自动驻防 · xy=1130,526 wh=228x34 · grp=groupBtnRight · gear=Disp:showAutoDef[展示]  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Graph `imgBg`  · xy=0,0 wh=228x38
  - Image `imgCheckBox`  · xy=209,19 wh=40x40
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12434----<autogen-end>---- · text=建造完自动驻防 · xy=112,18 wh=124x29
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Button `btnAutoBack`  · data=title=7757----<autogen-end>---- · title=自动回城 · xy=1130,577 wh=228x34 · grp=groupBtnRight · gear=Disp:AutoBack[可自动回城,2,3,4,5]  · ctrl: `button`[up,down] `btnInfo`[隐藏,显示]
  - Graph `imgBg`  · xy=0,0 wh=228x38
  - Image `imgCheckBox`  · xy=209,19 wh=40x40
  - Image `imgOn`  · xy=190,3 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · data=text=12434----<autogen-end>---- · text=自动回城 · xy=112,18 wh=84x29
  - Button `btnInfo`  · xy=-3,-4 wh=46x46 · gear=Disp:btnInfo[显示]
    - Image `imageInfo`  · xy=0,0 wh=46x46
- Group `groupBtnRight`  · xy=1016,509 wh=228x85 · grp=groupChooseTroop · rel→btnConfirm
- TextField `n202`  · data=text=12439----<autogen-end>---- · xy=1020,509 wh=144x29 · grp=n201
- TextField `n203`  · text=3044 · xy=1198,509 wh=44x29 · grp=n201
- Group `n201`  · xy=1020,509 wh=222x29 · grp=groupChooseTroop · gear=Disp:leftSCnt[酣斗小霸王] · rel→groupBtnRight
- TextField `n205`  · data=text=12440----<autogen-end>---- · xy=1040,476 wh=124x29 · grp=n207
- TextField `n206`  · data=text=3792----<autogen-end>---- · xy=1200,475 wh=12x29 · grp=n207
- TextField `n208`  · data=text=12441----<autogen-end>---- · xy=1042,602 wh=184x29 · grp=n207
- Group `n207`  · xy=1040,475 wh=186x156 · grp=groupChooseTroop · gear=Disp:Info[讨凶轸逆] · rel→btnConfirm
- Graph `n235`  · xy=1013,566 wh=233x38 · grp=n234 · gear=Color:isJungleTroops
- TextField `n231`  · data=text=11130----<autogen-end>---- · xy=1018,571 wh=104x29 · grp=n234 · gear=Disp:isJungleTroops[冷却中],Color:isJungleTroops
- TextField `countDown`  · text=00:00:00 · xy=1133,571 wh=78x29 · grp=n234 · gear=Color:isJungleTroops
- Button `n233`  · xy=1210,565 wh=40x40 · grp=n234  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-5,-5 wh=50x50 · gear=Color:button · rel→n233
- TextField `n236`  · data=text=10873----<autogen-end>---- · xy=1018,571 wh=84x29 · grp=n234 · gear=Disp:isJungleTroops[冷却完毕],Color:isJungleTroops
- Group `n234`  · xy=1013,565 wh=237x40 · grp=groupChooseTroop · gear=Disp:isJungleTroops[冷却中,冷却完毕] · rel→
- Graph `n245`  · xy=1017,502 wh=228x33 · grp=n240
- Graph `n246`  · xy=1017,538 wh=228x33 · grp=n240
- Graph `n247`  · xy=1017,574 wh=228x33 · grp=n240
- TextField `n237`  · data=text=13173----<autogen-end>---- · xy=1020,504 wh=144x29 · grp=n240
- TextField `n238`  · xy=1192,504 wh=40x29 · grp=n240
- TextField `n241`  · data=text=13174----<autogen-end>---- · xy=1021,576 wh=144x29 · grp=n240
- TextField `n242`  · data=text=3792----<autogen-end>---- · xy=1221,576 wh=12x29 · grp=n240
- TextField `n243`  · data=text=8443----<autogen-end>---- · xy=1021,540 wh=124x29 · grp=n240
- TextField `n244`  · xy=1155,540 wh=78x29 · grp=n240
- Group `n240`  · xy=1017,502 wh=228x105 · grp=groupChooseTroop · gear=Disp:Underpass[是] · rel→btnConfirm
- Graph `imgTimeBg6`  · xy=1133,435 wh=224x36 · grp=groupLevelUp
- Image `bgIcon030`  · xy=1017,417 wh=36x36 · grp=groupLevelUp
- TextField `n254`  · data=text=8586----<autogen-end>---- · xy=1052,420 wh=104x29 · grp=n260
- Image `n263`  · xy=1018,418 wh=34x34 · grp=n260
- TextField `txtPreviousLevel`  · data=text=3801----<autogen-end>---- · xy=1156,420 wh=22x29 · grp=n260
- Image `n257`  · xy=1188,435 wh=31x16 · grp=n260
- TextField `txtAfterUpgrade`  · xy=1196,420 wh=22x29 · grp=n260
- Group `n260`  · xy=1018,418 wh=200x34 · grp=groupLevelUp
- Button `btnGroundLvHelp`  · xy=1202,407 wh=56x56 · grp=groupLevelUp  · ctrl: `button`[up,down,over,selectedOver]
  - Image `img`  · xy=3,3 wh=50x50 · rel→btnGroundLvHelp
- Group `groupLevelUp`  · xy=1017,407 wh=241x56 · grp=groupChooseTroop · gear=Disp:isKaiFa[是] · rel→btnConfirm
- Group `groupChooseTroop`  · xy=-150,0 wh=1580x720
- Image `n268`  · xy=178,349 wh=238x20 · grp=groupCamp
- Image `n269`  · xy=719,349 wh=238x20 · grp=groupCamp
- Image `n274`  · xy=20,350 wh=219x36 · grp=groupCamp · rel→n270
- TextField `n270`  · data=text=14172----<autogen-end>---- · xy=39,354 wh=184x26 · grp=groupCamp
- Group `groupCamp`  · xy=20,349 wh=937x37 · gear=Disp:camp[前往建造] · rel→
- Image `bgExpLimit`  · xy=870,368 wh=407x38 · grp=groupExpLimit · rel→txtExpLimit
- TextField `txtExpLimit`  · text=武将等级过低[color=#e0b866]%s[/color… · xy=638,368 wh=267x29 · grp=groupExpLimit
- Group `groupExpLimit`  · xy=626,349 wh=487x38 · gear=Disp:expLimit[显示],XY:IfMoveSelect · rel→
- Graph `guide1`  · xy=11,393 wh=540x307 · rel→
- Graph `guide2`  · xy=11,393 wh=274x307 · rel→
- Graph `locationGuide1`  · xy=591,393 wh=0x0 · rel→guide1
- Graph `locationGuide2`  · xy=320,393 wh=0x0 · rel→guide1
- Button `n181`  · xy=1192,334 wh=50x50 · gear=XY:Info · rel→btnConfirm  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→n181

---

## vi/ComListTroop  `qoqu1w9znuy`

- Graph `mask`  · xy=0,0 wh=960x358 · rel→
- List `listChooseTroop`  → item: `ui://q7ulnie0dsrooi`  · xy=2,0 wh=956x358 · rel→

---

## vi/ComTroopCard  `qoqu1w9znuv`

ctrl: `State`[已上阵,已上阵且选中,未上阵,未解锁,不可出征,距离过远] `MoreSelect`[否,是,多选-无法前往] `Outside`[否,是] `TeamState`[不显示,显示] `assistForce`[不显示,显示] `Distance`[否,是] `RallyCaptain`[隐藏,显示] `Restrain`[不显示,显示] `isAddSoidier`[否,是] `MyTroop`[我的部曲,托管部曲] `MyOp`[未委托,委托，未被操控,委托，已被操控] `TransportCd`[隐藏,显示] `Tip`[显示,隐藏] `IfAddSol`[否,是] `ship`[隐藏,显示]
- Graph `touchArea`  · xy=0,8 wh=258x357 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远]
- Component `n146`  · xy=-1,78 wh=258x36 · grp=groupTroopCard · gear=Disp:Restrain[显示]  · ctrl: `Kz`[克制,被克] `SoldierType`[盾,弓,骑]
  - Image `n0`  · xy=0,0 wh=258x36 · gear=Disp:Kz[克制] · rel→n146
  - Image `n1`  · xy=0,0 wh=258x36 · gear=Disp:Kz[被克] · rel→n146
  - Image `n2`  · xy=88,19 wh=80x12 · gear=Disp:Kz[克制] · rel→n146
  - Image `n3`  · xy=85,19 wh=80x12 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtBkz`  · data=text=5456----<autogen-end>---- · xy=130,17 wh=64x29 · gear=Disp:Kz[被克] · rel→n146
  - TextField `txtKz`  · data=text=5455----<autogen-end>---- · xy=105,3 wh=44x29 · gear=Disp:Kz[克制] · rel→n146
  - extGLoader `iconSoldierType`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=59,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - extGLoader `iconSoldierType2`  · data=gearIcon=0,1,2-ui://hz0pqm7nyzn31w9zogh|ui://hz0pqm7nyzn31w9… · icon=hz0pqm7nyzn31w9zogh · xy=170,4 wh=28x28 · gear=Icon:SoldierType · rel→n146
  - Graph `effPoint1`  · xy=124,16 wh=0x0 · gear=Disp:Kz[克制] · rel→n146
  - Graph `effPoint2`  · xy=124,16 wh=0x0 · gear=Disp:Kz[被克] · rel→n146
- extGLoader `imgBg`  · data=gearIcon=0,4,5-ui://q7ulnie0f8e8op|ui://q7ulnie0f8e8op|ui://… · icon=q7ulnie0f8e8op · xy=-1,114 wh=258x236 · grp=groupTroopCard · gear=Icon:State
- Image `n170`  · xy=-1,124 wh=62x28 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Graph `n141`  · xy=-1,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵,未上阵,未解锁,不可出征,距离过远]
- Graph `n145`  · xy=16,130 wh=12x20 · grp=groupName · gear=Disp:State[已上阵且选中],Disp2:RallyCaptain
- Graph `n144`  · xy=33,130 wh=76x20 · grp=groupName · gear=Disp:RallyCaptain[显示],Disp2:State
- TextField `txtName`  · data=text=11358----<autogen-end>---- · xy=127,139 wh=170x32 · grp=groupName · gear=Color:State
- TextField `n171`  · data=text=11490----<autogen-end>---- · xy=5,122 wh=48x32 · grp=groupName · gear=Disp:MyTroop[我的部曲],Disp2:MyOp
- Group `groupName`  · xy=-1,122 wh=213x33 · grp=groupTroopCard · gear=Disp:MyTroop[我的部曲]
- Image `n165`  · xy=-1,124 wh=62x28 · grp=n158 · gear=Disp:MyTroop[托管部曲]
- TextField `n156`  · data=text=11490----<autogen-end>---- · xy=5,138 wh=48x32 · grp=n158
- TextField `txtAName`  · text=玩家名称六字 · xy=128,138 wh=136x32 · grp=n158 · gear=Color:State
- Group `n158`  · xy=-1,122 wh=197x32 · grp=groupTroopCard · gear=Disp:MyTroop[托管部曲]
- Component `comTroopState`  · xy=219,139 wh=0x46 · grp=groupTroopCard · gear=Disp:Outside[是] · rel→imgBg  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- List `listHeroIcon`  → item: `ui://q7ulnie0dsrooh`  · xy=0,166 wh=248x68 · grp=groupTroopCard · gear=Look:State
- Image `imgBgDist`  · xy=21,299 wh=36x36 · grp=groupDistance
- Image `imgDist`  · xy=21,299 wh=16x24 · grp=groupDistance
- TextField `txtDistLocal`  · xy=42,299 wh=35x29 · grp=n191 · gear=Color:State
- TextField `labelDist1`  · data=text=5600----<autogen-end>---- · xy=78,299 wh=24x29 · grp=n191 · gear=Color:State · rel→txtDistLocal
- Group `n191`  · xy=42,284 wh=60x29 · grp=groupDistance
- Group `groupDistance`  · xy=3,281 wh=99x36 · grp=groupTroopCard · gear=Disp:Distance[是]
- Graph `imgBg3`  · xy=-1,351 wh=258x34 · grp=n151
- TextField `txtTime`  · xy=55,368 wh=70x29 · grp=n151
- Image `imgTime`  · xy=20,357 wh=23x22 · grp=n151
- Group `n151`  · xy=-1,351 wh=258x34 · grp=groupTime
- Group `groupTime`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[否,是],Disp2:State
- Graph `imgGoTips`  · xy=-1,351 wh=258x34 · grp=groupGoTips
- TextField `labelGoTips`  · data=text=5935----<autogen-end>---- · xy=127,368 wh=76x26 · grp=groupGoTips · rel→imgGoTips
- Group `groupGoTips`  · xy=-1,351 wh=258x34 · grp=groupTroopCard · gear=Disp:MoreSelect[多选-无法前往],Disp2:State
- Component `comAutoUseFood`  · xy=-1,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseFood
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseFood
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseFood
- Component `comAutoUseSol`  · xy=128,325 wh=130x26 · grp=groupTroopCard  · ctrl: `kind`[自动征兵,自动预备兵] `En`[生效,未生效]
  - Image `n6`  · xy=0,0 wh=130x26 · gear=Disp:En[未生效] · rel→comAutoUseSol
  - Image `n13`  · xy=0,0 wh=130x26 · gear=Disp:En[生效] · rel→comAutoUseSol
  - Image `n7`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[未生效]
  - Image `n8`  · xy=65,13 wh=34x34 · grp=n11 · gear=Disp:En[生效]
  - Group `n11`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动征兵]
  - Image `n9`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[未生效]
  - Image `n10`  · xy=65,13 wh=34x34 · grp=n12 · gear=Disp:En[生效]
  - Group `n12`  · xy=48,-4 wh=34x34 · grp=n14 · gear=Disp:kind[自动预备兵]
  - Group `n14`  · xy=48,-4 wh=34x34 · rel→comAutoUseSol
- List `listTeamstate`  → item: `ui://q7ulnie0wrdy1w9zntb`  · xy=108,116 wh=137x46 · grp=groupTroopCard · gear=Disp:TeamState[显示]
- Button `btnEdit`  · icon=hz0pqm7nrio9ipkfm8 · xy=206,114 wh=50x50 · grp=groupTroopCard · gear=Disp:Outside[否],Disp2:MyTroop
  - extGLoader `icon`  · icon=hz0pqm7nrio9ipkfm8 · xy=25,25 wh=50x50
- Image `imgBgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `imgShip`  · xy=133,299 wh=36x36 · grp=groupShip
- Image `n190`  · xy=155,282 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵且选中] · rel→txtShipName
- Image `n189`  · xy=155,282 wh=91x26 · grp=groupShip · gear=Disp:State[已上阵,不可出征,距离过远] · rel→txtShipName
- TextField `txtShipName`  · xy=156,294 wh=85x26 · grp=groupShip · gear=Color:State
- ProgressBar `progressBarSQ`  · xy=154,309 wh=98x8 · grp=groupShip
  - Graph `n0`  · xy=0,0 wh=98x8 · rel→progressBarSQ
  - Image `bar`  · xy=2,2 wh=94x4 · rel→progressBarSQ
- Group `groupShip`  · xy=115,281 wh=137x36 · grp=groupTroopCard · gear=Disp:ship[显示]
- Image `imgMask`  · xy=-1,114 wh=259x236 · grp=groupTroopCard · gear=Disp:State[不可出征,距离过远]
- Component `comSoldierIcon`  · xy=21,260 wh=36x36 · grp=groupTroopCard  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon
- Button `btnAddTroops`  · icon=hz0pqm7nogs2q46s · xy=3,242 wh=36x36 · grp=n152 · gear=Disp:Outside[否],Disp2:MyTroop  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=36x36 · gear=Disp:button[] · rel→btnAddTroops
  - Component `comRedPoint`  · xy=33,1 wh=0x0 · rel→btnAddTroops
- Group `n152`  · xy=3,242 wh=36x36 · grp=groupTroopCard
- TextField `txtTroopsNow`  · xy=200,255 wh=50x26 · grp=groupTroops · gear=Color:State · rel→labelXieGang
- TextField `labelXieGang`  · data=text=3221----<autogen-end>---- · xy=209,242 wh=11x26 · grp=groupTroops · gear=Color:State · rel→txtTroopsFull
- TextField `txtTroopsFull`  · xy=255,255 wh=50x26 · grp=groupTroops · gear=Color:State
- Group `groupTroops`  · xy=150,242 wh=105x26 · grp=groupTroopCard · gear=Disp:IfAddSol[否] · rel→
- TextField `txtSolCurCnt`  · text=24000 · xy=199,255 wh=50x26 · grp=groupAddSol · rel→txtSolAddCnt
- TextField `txtSolAddCnt`  · text=+25000 · xy=255,255 wh=59x26 · grp=groupAddSol
- Group `groupAddSol`  · xy=149,242 wh=106x26 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
- ProgressBar `progressSoldier`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[否]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progressSoldier
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progressSoldier
- ProgressBar `progAddSol`  · xy=42,270 wh=210x8 · grp=groupTroopCard · gear=Disp:IfAddSol[是]
  - Graph `n0`  · xy=0,0 wh=210x8 · rel→progAddSol
  - Graph `addSol`  · xy=1,1 wh=208x6 · rel→progAddSol
  - Graph `bar`  · xy=1,1 wh=104x6 · rel→progAddSol
- Image `n166`  · xy=42,243 wh=96x26 · grp=groupTroopCard · gear=Disp:State[已上阵,不可出征,距离过远]
- Image `n168`  · xy=42,243 wh=96x26 · grp=groupTroopCard · gear=Disp:State[已上阵且选中]
- TextField `n167`  · data=text=5499----<autogen-end>---- · xy=42,243 wh=90x24 · grp=groupTroopCard · gear=Color:State
- Graph `n150`  · xy=-1,207 wh=258x40 · grp=groupAddSoldier
- TextField `txtAddSoldier`  · xy=129,226 wh=34x29 · grp=groupAddSoldier
- Group `groupAddSoldier`  · xy=-1,207 wh=258x40 · grp=n164 · gear=Disp:isAddSoidier[是]
- Image `imgUnableBg`  · xy=129,224 wh=259x35 · grp=n178
- TextField `txtUnableTips`  · xy=128,224 wh=245x26 · grp=n178
- Group `n178`  · xy=-1,207 wh=259x35 · grp=groupUnableTips · gear=Disp:Tip[显示]
- Group `groupUnableTips`  · xy=-1,207 wh=259x35 · grp=n164 · gear=Disp:State[不可出征,距离过远],Disp2:MyOp
- Image `n159`  · xy=-1,207 wh=258x65 · grp=groupUnableOp · gear=Size:MyOp
- TextField `txtUnableOp`  · data=text=9569----<autogen-end>---- · xy=128,237 wh=64x29 · grp=n172
- TextField `txtOpName`  · xy=128,266 wh=124x29 · grp=n172 · gear=Disp:MyOp[委托，已被操控]
- Group `n172`  · xy=96,223 wh=64x29 · grp=groupUnableOp · rel→n159
- Group `groupUnableOp`  · xy=-1,207 wh=258x65 · grp=n164 · gear=Disp:MyOp[委托，未被操控,委托，已被操控],Disp2:State
- Image `n173`  · xy=-1,242 wh=258x65 · grp=groupTransportCd
- TextField `txtTransCd`  · data=text=11130----<autogen-end>---- · xy=128,259 wh=104x29 · grp=n176
- TextField `txtTansCdTime`  · xy=128,288 wh=75x29 · grp=n176
- Group `n176`  · xy=76,244 wh=104x58 · grp=groupTransportCd · rel→n173
- Group `groupTransportCd`  · xy=-1,242 wh=258x65 · grp=n164 · gear=Disp:TransportCd[显示],Disp2:State
- Group `n164`  · xy=-1,207 wh=0x0 · grp=groupTroopCard · rel→
- Group `groupTroopCard`  · xy=-1,78 wh=259x307 · gear=Disp:State[已上阵,已上阵且选中,不可出征,距离过远],XY:State · rel→
- Image `imgBg4`  · xy=0,114 wh=258x236 · grp=groupFree
- TextField `labelFree`  · data=text=1971----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupFree
- Image `imgAddIcon`  · xy=129,244 wh=44x44 · grp=groupFree
- Group `groupFree`  · xy=0,114 wh=258x236 · gear=Disp:State[未上阵]
- Image `imgBg5`  · xy=0,114 wh=258x236 · grp=groupLock
- TextField `labelLock`  · data=text=2605----<autogen-end>---- · xy=13,122 wh=76x34 · grp=groupLock
- Component `UnlockSkip`  · xy=17,197 wh=222x100 · grp=groupLock
  - RichTextField `txtUnlockTips`  · data=text=12036----<autogen-end>---- · xy=190,48 wh=156x26 · grp=groupUnlock
  - Image `imgArrow`  · xy=197,48 wh=15x22 · grp=groupUnlock
  - Group `groupUnlock`  · xy=34,35 wh=171x26
- Group `groupLock`  · xy=0,114 wh=258x236 · gear=Disp:State[未解锁]
- Image `n127`  · xy=0,0 wh=258x50 · grp=groupXieZhu
- Component `npcForce`  · xy=9,-5 wh=120x116 · grp=groupXieZhu  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
  - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
  - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
  - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
  - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
  - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
  - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
  - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
  - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
  - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
  - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
  - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
  - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
  - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
  - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=64,59 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
  - TextField `txtHeroLv`  · xy=94,75 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
  - Group `groupLv`  · xy=64,56 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
  - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
  - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
  - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
  - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
  - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
  - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
  - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
  - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `imgAdd`  · xy=54,54 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
  - Image `imgLock`  · xy=55,60 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
  - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
  - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
  - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
  - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
  - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
  - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
  - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
  - Graph `effProUp`  · xy=58,56 wh=0x0
  - Image `imgTroopBg`  · xy=74,13 wh=32x36 · grp=groupTroop
  - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=90,11 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
  - Group `groupTroop`  · xy=74,11 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
  - Component `comTroopState`  · xy=77,7 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Image `imgSoldierBg`  · xy=102,79 wh=46x46 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgSoldierBg01`  · xy=102,79 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
  - Image `imgOSoldierBg`  · xy=102,78 wh=46x46 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgOSoldierBg01`  · xy=108,83 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
  - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=102,79 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
  - Graph `effSoldierType`  · xy=102,79 wh=0x0
  - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
  - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
  - Graph `effReward`  · xy=60,59 wh=0x0
  - Graph `effNew2`  · xy=26,29 wh=0x0
  - Graph `effUp`  · xy=19,27 wh=0x0
  - Graph `effNode`  · xy=54,54 wh=0x0
  - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
  - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
  - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
  - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
  - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
  - List `listStar`  · xy=13,93 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
  - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
  - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
  - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
  - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
  - Component `redPoint`  · xy=100,30 wh=0x0
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
  - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
  - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
  - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
  - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
- TextField `txtHero`  · data=text=12453----<autogen-end>---- · xy=74,-1 wh=136x32 · grp=groupXieZhu
- Component `comSoldierIcon1`  · xy=84,36 wh=36x36 · grp=groupXieZhu  · ctrl: `SoldierType`[盾兵,弓兵,骑兵,枪兵] `bg`[有,无]
  - Image `imgBg`  · xy=0,0 wh=36x36 · gear=Disp:bg[有]
  - extGLoader `icon`  · data=gearIcon=0,1,2,3-ui://hz0pqm7ntcxripkfsw|ui://hz0pqm7ntcxrip… · icon=hz0pqm7ntcxripkfsw · xy=2,2 wh=32x32 · gear=Icon:SoldierType · rel→comSoldierIcon1
- TextField `txtTroopsNow1`  · xy=93,34 wh=40x29 · grp=groupTroopsXieZhu
- TextField `labelXieGang1`  · data=text=3221----<autogen-end>---- · xy=133,34 wh=12x29 · grp=groupTroopsXieZhu
- TextField `txtTroopsFull1`  · xy=147,34 wh=52x29 · grp=groupTroopsXieZhu
- Group `groupTroopsXieZhu`  · xy=93,19 wh=108x29 · grp=groupXieZhu
- Graph `graphAssistEff`  · xy=123,26 wh=0x0 · grp=groupXieZhu
- Group `groupXieZhu`  · xy=0,-5 wh=258x116 · gear=Disp:assistForce[显示],Disp2:State
- Button `btnCaptain`  · title=作为集结队长 · xy=0,92 wh=76x40 · gear=Disp:RallyCaptain[显示],Disp2:State  · ctrl: `button`[up,down]
  - Image `n44`  · xy=0,6 wh=76x28 · grp=groupUp
  - TextField `labelUp`  · data=text=6836----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupUp
  - Group `groupUp`  · xy=0,4 wh=76x32 · gear=Disp:button[up]
  - Image `n45`  · xy=0,6 wh=76x28 · grp=groupDown
  - TextField `labelDown`  · data=text=7516----<autogen-end>---- · xy=35,20 wh=48x32 · grp=groupDown
  - Group `groupDown`  · xy=0,4 wh=76x32 · gear=Disp:button[down]

---

