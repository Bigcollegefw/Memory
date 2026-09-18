# TellMe  `w2p9frtd`

## Assets

- **Atlas**: ``
- **Image**: `bg_levelup`, `bg_levelup_yuan`, `bg_yipetips`, `icon_shangsheng_jiantou`, `img_gmdj`, `sl_di`, `sl_di2`

---

## Guidence  `dahnb`

- TextField `txtMsg`  · data=text=1000----<autogen-end>---- · xy=640,567 wh=52x34 · rel→

---

## LevelUp  `gkx8c`

ctrl: `SoldierNum`[显示,隐藏] `HeroResonance`[无武将共鸣,有武将共鸣]
trans: `in` `out`
- Image `n4`  · xy=3,13 wh=430x60
- Image `n10`  · xy=3,13 wh=430x60
- Component `n0`  · xy=36,-10 wh=108x108  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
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
- TextField `teamName`  · xy=154,16 wh=168x32 · grp=n8
- TextField `SoldierNum`  · xy=238,56 wh=156x29 · grp=n8 · gear=Disp:SoldierNum[显示]
- Group `n8`  · xy=154,16 wh=168x55 · rel→
- Graph `effNode`  · xy=218,43 wh=0x0 · rel→

---

## NewLvUp  `mrvdg`

ctrl: `SoldierNum`[显示,隐藏] `HeroResonance`[无武将共鸣,有武将共鸣]
trans: `t0` `t1` `out`
- Image `n17`  · xy=62,-3 wh=300x122 · grp=n15
- Image `n18`  · xy=165,2 wh=94x86 · grp=n15
- TextField `txtResonance`  · xy=194,22 wh=35x42 · grp=n15
- TextField `teamName`  · data=text=12965----<autogen-end>---- · xy=206,103 wh=141x32 · grp=n15
- Group `n15`  · xy=62,-3 wh=300x123 · grp=n16 · gear=Disp:HeroResonance[有武将共鸣]
- Image `n10`  · xy=-6,118 wh=440x104 · grp=n8
- List `listTeam`  → item: `ui://8j9fnm87uszo7v`  · xy=212,128 wh=677x133 · grp=n8
- TextField `SoldierNum`  · data=text=12966----<autogen-end>---- · xy=201,201 wh=158x32 · grp=n22 · gear=Disp:SoldierNum[显示] · rel→
- Image `n19`  · xy=284,186 wh=22x28 · grp=n22 · gear=Disp:SoldierNum[显示] · rel→SoldierNum
- Group `n22`  · xy=122,185 wh=184x32 · grp=n8
- Graph `eff_02`  · data=uiEffect=12131 · xy=212,182 wh=0x0 · grp=n8 · gear=Disp:HeroResonance[无武将共鸣]
- Group `n8`  · xy=-126,118 wh=677x143 · grp=n16
- Group `n16`  · xy=-126,-3 wh=677x264 · rel→
- Graph `eff_01`  · data=uiEffect=12259 · xy=209,38 wh=0x0 · gear=Disp:HeroResonance[有武将共鸣] · rel→

---

## TellMe  `j9c21`

ctrl: `TipsType`[普通提示,操作相关提示]
- Image `n0`  · data=gearIcon=1-ui://hz0pqm7nyviu5e----<autogen-end>---- · xy=24,0 wh=132x38 · gear=Icon:TipsType · rel→txtMsg
- RichTextField `txtMsg`  · data=text=1000----<autogen-end>---- · xy=90,19 wh=0x0 · gear=FontSz:TipsType

---

