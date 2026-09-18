# ChooseHero  `tkcol22a`

## Assets

- **Atlas**: ``
- **Image**: `bg_hero_shangzhenzhong`, `bg_hero_xuanze`, `bg_hero_xuanzhong`, `bg_list_hero`, `list_hero_xuanzhong`

---

## ChooseHeroTroops  `c0ek0`

ctrl: `HeroType`[收起,展开]
- Label `comBg`  · data=title=5095----<autogen-end>---- · title=上阵武将 · xy=-96,-85 wh=1280x720 · grp=groupChooseHero  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→comBg
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→comBg
  - TextField `title`  · text=上阵武将 · xy=577,62 wh=124x42 · rel→comBg
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→comBg
- List `listHeroCard`  → item: `ui://tkcol22asqpm7`  · xy=98,48 wh=140x490 · grp=groupChooseHero
- TextField `txtCostValue`  · xy=287,76 wh=52x29 · grp=groupCost
- Image `imgCostIcon`  · xy=272,77 wh=27x30 · grp=groupCost
- Group `groupCost`  · xy=258,62 wh=80x30 · grp=groupChooseHero
- TextField `txtTroopTitle`  · xy=525,76 wh=180x32 · grp=groupChooseHero
- Label `imgTitleBg`  · xy=658,114 wh=800x29 · grp=groupTitle
  - Graph `n2`  · xy=0,0 wh=800x34 · rel→imgTitleBg
  - Graph `n3`  · xy=0,33 wh=800x1 · rel→imgTitleBg
- TextField `labelTitleName`  · data=text=1315----<autogen-end>---- · xy=296,101 wh=44x29 · grp=groupTitle
- List `listTitle`  → item: `ui://8j9fnm87c0ekipkfgj`  · xy=383,101 wh=670x29 · grp=groupTitle
- Group `groupTitle`  · xy=258,99 wh=800x30 · grp=groupChooseHero
- List `listHeroInfo`  → item: `ui://tkcol22ac0ek1`  · xy=258,137 wh=800x394 · grp=groupChooseHero
- ComboBox `btnHeroType`  · title=筛选 · xy=975,72 wh=170x42 · grp=groupHeroTap  · ctrl: `button`[up,down] `lock`[已解锁,未解锁] `empty`[否,是] `Enable`[多目标可选（显示）,一个生产目标（隐藏）]
  - Image `n0`  · xy=0,1 wh=170x40 · gear=Disp:button[] · rel→btnHeroType
  - Image `icon_01`  · xy=132,16 wh=16x9 · gear=Disp:button[down],Disp2:Enable · rel→n0
  - Image `icon_02`  · xy=132,16 wh=16x9 · gear=Disp:button[up],Look:button,Disp2:Enable · rel→n0
  - TextField `title`  · text=筛选 · xy=73,20 wh=26x32 · gear=Disp:empty[否] · rel→btnHeroType
  - Image `imgLock`  · xy=20,22 wh=24x24 · gear=Disp:lock[未解锁]
  - TextField `txtEmpty`  · data=text=11214----<autogen-end>---- · xy=73,20 wh=76x34 · gear=Disp:empty[是] · rel→btnHeroType
- Component `imgTapBtnBg`  · xy=975,88 wh=144x191 · grp=groupListHeroType
  - Image `n0`  · xy=0,0 wh=166x187 · rel→list
  - List `list`  → item: `ui://8j9fnm87kcicipkff3`  · xy=0,0 wh=166x187
- List `listTapHeroType`  → item: `ui://8j9fnm87kcicipkff3`  · xy=975,90 wh=140x196 · grp=groupListHeroType
- Group `groupListHeroType`  · xy=903,88 wh=144x200 · grp=groupHeroTap · gear=Disp:HeroType[展开]
- Group `groupHeroTap`  · xy=892,50 wh=166x238 · grp=groupChooseHero
- Group `groupChooseHero`  · xy=-96,-85 wh=1280x720

---

## ComHeroInfo  `c0ek1`

ctrl: `BgType`[单数行,双数行] `CanSelect`[否,是] `Choose`[否,是]
- extGLoader `imgInfoBg`  · data=gearIcon=0,1-ui://tkcol22ao8pj5|ui://tkcol22ao8pj5----<autog… · icon=tkcol22ao8pj5 · xy=400,25 wh=800x50 · grp=groupInfo · gear=Disp:Choose[否],Icon:BgType
- Image `imgChoose`  · xy=400,25 wh=800x50 · grp=groupInfo · gear=Disp:Choose[是]
- RichTextField `txtName`  · data=text=1232----<autogen-end>---- · xy=61,25 wh=92x32 · grp=groupInfo
- TextField `txtLevel`  · xy=151,25 wh=40x32 · grp=groupAttribute
- TextField `txtCost`  · xy=251,25 wh=30x32 · grp=groupAttribute
- TextField `txtTroop`  · data=text=1971----<autogen-end>---- · xy=328,25 wh=70x32 · grp=groupAttribute
- TextField `txtSoldierQi`  · xy=415,25 wh=24x32 · grp=groupAttribute
- TextField `txtSoldierDun`  · xy=503,25 wh=24x32 · grp=groupAttribute
- TextField `txtSoldierGong`  · xy=589,25 wh=24x32 · grp=groupAttribute
- TextField `txtSoldierQiang`  · xy=677,25 wh=24x32 · grp=groupAttribute
- Group `groupAttribute`  · xy=131,9 wh=558x32 · grp=groupInfo
- Button `btnSelect`  · data=title=3217----<autogen-end>---- · title=上阵 · xy=758,24 wh=82x46 · grp=groupInfo · gear=Disp:CanSelect[是]  · ctrl: `button`[up,down,disable] `style`[黄,灰] `size`[20,18]
  - Image `n8`  · xy=0,0 wh=82x46 · gear=Disp:button[disable],Disp2:style
  - Image `btn_yellow_00`  · xy=0,0 wh=82x46 · gear=Disp:button[up,down],Disp2:style · rel→btnSelect
  - TextField `title`  · text=上阵 · xy=7,7 wh=67x32 · gear=Disp:button[up,down,2,disable],Color:button,FontSz:size · rel→btn_yellow_00
- Group `groupInfo`  · xy=0,0 wh=800x50

---

## ComListHeroCard  `sqpm7`

ctrl: `State`[选中-位置3,未选中-位置2和4,未选中-位置1和5] `WorkStage`[上阵中,空闲]
- Image `imgBgUp`  · xy=70,90 wh=138x179 · grp=groupCard · gear=Size:State
- Image `imgBgDown`  · xy=70,89 wh=141x179 · grp=groupCard · gear=Disp:State[选中-位置3],Size:State
- Component `comHeroIcon`  · xy=70,76 wh=126x126 · grp=groupCard · gear=XY:State,Size:State  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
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
- Group `groupCard`  · xy=0,0 wh=141x180
- Image `n83`  · xy=27,4 wh=110x26 · grp=groupInBattle · gear=XY:State,Size:State
- TextField `txtTroopNum`  · xy=86,4 wh=100x26 · grp=groupInBattle · gear=XY:State,Size:State
- Group `groupInBattle`  · xy=31,37 wh=124x26 · gear=Disp:State[选中-位置3,未选中-位置2和4,未选中-位置1和5],Disp2:WorkStage

---

