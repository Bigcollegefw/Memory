# NewGuide  `hma4sae6`

## Assets

- **Atlas**: ``
- **Image**: `bg_talk_xs`, `btn_ct`, `btn_gj`, `icon_talk`, `icon_talk2`, `icon_txt_zx`, `img_fanwei`, `img_maifu`, `img_xinshou`, `shengli_img`, `xinshou_di`, `xinshou_icon2`, `xl_bdan_01`, `xl_wjtb_01`

---

## BattleWon  `w8ht114fe4m`

ctrl: `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Image `imgBg`  · xy=-161,-124 wh=1600x960 · rel→
- Graph `graphBottomEff`  · xy=632,343 wh=0x0 · rel→
- Image `n27`  · xy=-18,188 wh=1300x310 · rel→
- Image `n26`  · data=src=ui/newguide/shengli_zi.png----<autogen-end>---- · xy=627,342 wh=509x107 · gear=XY:area · rel→n27,
- Graph `graphTopEff`  · xy=626,355 wh=0x0 · rel→

---

## BtnAttack  `pw5bxp`

ctrl: `Button`[up,down,disabled]
- Image `btn_blue_00`  · xy=0,0 wh=150x150
- TextField `title`  · data=text=2041----<autogen-end>---- · xy=51,87 wh=48x32

---

## BtnFallBack  `pw5bxo`

ctrl: `Button`[up,down,disabled] `c1`[,]
- Image `btn_blue_00`  · xy=0,0 wh=150x150
- TextField `title`  · data=text=1043----<autogen-end>---- · xy=51,87 wh=48x32

---

## ComAmbush  `tmf6114fe51`

trans: `in`
- Image `n1`  · data=src=ui/newguide/img_maifu.png----<autogen-end>---- · xy=4,-195 wh=290x40
- Graph `effPoint`  · xy=-1,-192 wh=0x0

---

## ComAttack  `g3ozxr`

trans: `in`
- Button `btnAttack`  · data=title=2041----<autogen-end>---- · title=攻击 · xy=-75,-191 wh=150x150  · ctrl: `Button`[up,down,disabled] `c1`[,]
  - Image `btn_blue_00`  · xy=0,0 wh=150x150
  - TextField `title`  · data=text=1043----<autogen-end>---- · text=攻击 · xy=51,87 wh=48x32

---

## ComAttributeTroops  `10k2xf`

ctrl: `Add`[默认,提升,减少] `AttrKind`[部曲攻击,部曲防御,部曲生命,部曲射程,部曲移速]
- extGLoader `IconAttribute`  · data=gearIcon=0,1,2,3,4-ui://wr6b0m6lsee9tdbu04|ui://wr6b0m6lsee9… · icon=wr6b0m6lsee9tdbu04 · xy=4,4 wh=22x22 · grp=groupAttribute · gear=Icon:AttrKind
- TextField `txtTtile`  · data=text=2041----gearText=0,1,2,3,4-text_2041|text_2177|text_993… · text=攻击 · xy=27,0 wh=44x29 · grp=groupAttribute · gear=Text:AttrKind
- TextField `txtValue`  · xy=85,15 wh=44x29 · grp=groupValue
- TextField `labelKuohao1`  · data=text=5836----<autogen-end>---- · xy=130,15 wh=11x26 · grp=groupAdd
- TextField `labelJiahao`  · data=text=2969----<autogen-end>---- · xy=134,15 wh=13x26 · grp=groupAdd
- TextField `txtAdd`  · xy=145,15 wh=40x26 · grp=groupAdd
- TextField `labelKuohao2`  · data=text=5837----<autogen-end>---- · xy=179,15 wh=11x26 · grp=groupAdd
- Group `groupAdd`  · xy=130,2 wh=58x26 · grp=groupValue · rel→txtValue
- Group `groupValue`  · xy=85,0 wh=44x29 · grp=groupAttribute · rel→
- Group `groupAttribute`  · xy=4,0 wh=125x29

---

## ComBtnFunction  `10k2x7`

ctrl: `button`[up,down,over,selectedOver] `btnFunction`[武将,编队]
- extGLoader `icon`  · data=gearIcon=0,4-ui://hma4sae610k2x5|ui://hma4sae610k2x4----<aut… · icon=hma4sae610k2x5 · xy=0,0 wh=118x75 · gear=Icon:btnFunction
- Component `RedPoint`  · xy=105,13 wh=0x0
- TextField `n8`  · data=text=1193----gearText=4-text_5033-text_1193----<autogen-end>… · text=武将 · xy=2,4 wh=27x67 · gear=Text:btnFunction

---

## ComBubble  `ovlqlm89q8`

ctrl: `Type`[部曲,NPC] `Color`[正常颜色,拉低亮度]
trans: `in`
- Image `imgBubble`  · xy=11,-96 wh=66x60 · gear=Disp:Type[],XY:Type,Color:Color
- Image `n47`  · xy=-9,-133 wh=10x10 · rel→imgBubble
- Image `n49`  · xy=5,-133 wh=10x10 · rel→imgBubble
- Image `n50`  · xy=19,-133 wh=10x10 · rel→imgBubble

---

## ComFallback  `g3ozxq`

- Button `btnFallback`  · data=title=1043----<autogen-end>---- · title=撤退 · xy=-75,-191 wh=150x150  · ctrl: `Button`[up,down,disabled] `c1`[,]
  - Image `btn_blue_00`  · xy=0,0 wh=150x150
  - TextField `title`  · data=text=1043----<autogen-end>---- · text=撤退 · xy=51,87 wh=48x32

---

## Comlist  `w8jf114fe4q`

ctrl: `c1`[进行中,已完成]
trans: `in`
- Graph `n0`  · xy=0,0 wh=242x50
- Image `n2`  · xy=5,21 wh=9x9
- TextField `n3`  · data=text=8263----<autogen-end>---- · xy=16,-1 wh=174x50
- Image `n4`  · data=src=ui/newguide/icon_wanc.png----<autogen-end>---- · xy=211,25 wh=57x29 · gear=Disp:c1[已完成] · rel→

---

## ComTaskList  `kvzb114fe4n`

ctrl: `ChapterStatus`[进行中,已完成]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=242x243 · gear=Disp:ChapterStatus[进行中,已完成] · rel→
- Image `n41`  · xy=1,3 wh=134x32
- List `n43`  → item: `ui://hma4sae6w8jf114fe4q`  · xy=0,37 wh=243x202 · grp=n39
- Group `n39`  · xy=0,37 wh=243x202
- TextField `txtTaskChapter`  · data=text=8283----<autogen-end>---- · xy=37,5 wh=84x29
- Graph `graphRwdEff`  · xy=121,63 wh=237x52 · grp=groupRwdEff
- Graph `graphRwdEff2`  · xy=121,63 wh=237x48 · grp=groupRwdEff
- Group `groupRwdEff`  · xy=2,37 wh=237x52
- Component `RedPoint`  · xy=43,12 wh=0x0
- Image `n44`  · xy=9,9 wh=28x22

---

## CursorEffect  `pw5bxh`

trans: `in`
- Image `Pointer`  · xy=40,-12 wh=71x75
- Graph `tap`  · xy=0,0 wh=80x80
- Image `n5`  · xy=38,40 wh=500x500
- Image `n6`  · xy=38,40 wh=500x500
- Image `n7`  · xy=38,40 wh=500x500
- Image `n8`  · xy=38,40 wh=500x500
- Image `n9`  · xy=38,40 wh=500x500
- Image `n10`  · xy=38,40 wh=500x500

---

## en/Intructions  `o5w4114fe52`

ctrl: `zhiyin`[默认,指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭]
- Image `n4`  · xy=88,-85 wh=364x61 · grp=lyzy · gear=XY:zhiyin,Size:zhiyin · rel→n5
- TextField `n5`  · data=text=7960----gearText=4,5,6,7,10,11-text_7959|text_7960|text… · text=撤退进入远处弓兵的射程范围内。 · xy=35,-71 wh=345x34 · grp=lyzy · gear=Disp:zhiyin[指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭],XY:zhiyin,Size:zhiyin,Text:zhiyin
- Group `lyzy`  · xy=-44,112 wh=279x61 · gear=Disp:zhiyin[指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭]

---

## Intructions  `pw5bxm`

ctrl: `zhiyin`[默认,指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭]
- Image `n4`  · xy=19,-85 wh=364x61 · grp=lyzy · gear=XY:zhiyin,Size:zhiyin · rel→n5
- TextField `n5`  · data=text=7961----gearText=4,5,6,7,10,11-text_7959|text_7960|text… · text=撤退进入远处弓兵的射程范围内。 · xy=35,-71 wh=345x34 · grp=lyzy · gear=Disp:zhiyin[指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭],XY:zhiyin,Size:zhiyin,Text:zhiyin
- Group `lyzy`  · xy=-208,-188 wh=519x61 · gear=Disp:zhiyin[指引玩家埋伏,指引关平追击,佯装撤退,指引弓兵射击,拖拽随从盾兵,指引关平偷袭]

---

## MainJM  `10k2x2`

ctrl: `Stage`[遇关平前,与关平同行,关平攻击贼寇,与关平同作战] `display`[否,是]
trans: `in`
- Component `tasklist`  · xy=28,132 wh=242x238 · gear=Disp:display[是] · rel→n39,  · ctrl: `ChapterStatus`[进行中,已完成]
  - Image `bgTaskbar`  · xy=0,0 wh=242x243 · gear=Disp:ChapterStatus[进行中,已完成] · rel→tasklist
  - Image `n41`  · xy=1,3 wh=134x32
  - List `n43`  → item: `ui://hma4sae6w8jf114fe4q`  · xy=0,37 wh=243x202 · grp=n39
  - Group `n39`  · xy=0,37 wh=243x202
  - TextField `txtTaskChapter`  · data=text=8283----<autogen-end>---- · xy=37,5 wh=84x29
  - Graph `graphRwdEff`  · xy=121,63 wh=237x52 · grp=groupRwdEff
  - Graph `graphRwdEff2`  · xy=121,63 wh=237x48 · grp=groupRwdEff
  - Group `groupRwdEff`  · xy=2,37 wh=237x52
  - Component `RedPoint`  · xy=43,12 wh=0x0
  - Image `n44`  · xy=9,9 wh=28x22
- Component `comHeroIcon`  · xy=1187,180 wh=108x108 · grp=groupHeroIcon  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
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
- Image `imgProgressBg`  · xy=1194,237 wh=48x8 · grp=groupHeroIcon
- ProgressBar `progressWound`  · xy=1197,239 wh=44x4 · grp=groupHeroIcon
  - Image `bar`  · xy=0,0 wh=44x4 · rel→progressWound
- ProgressBar `progressTroops`  · xy=1197,239 wh=44x4 · grp=groupHeroIcon
  - Image `bar`  · xy=0,0 wh=44x4 · rel→progressTroops
- Graph `maskHeroIcon`  · xy=1187,180 wh=120x122 · grp=groupHeroIcon · gear=Disp:Stage[与关平同行,与关平同作战]
- Group `groupHeroIcon`  · xy=1187,180 wh=120x122 · gear=Disp:Stage[与关平同行,关平攻击贼寇,与关平同作战] · rel→

---

## vi/BtnAttack  `gy7k114fe54`

ctrl: `Button`[up,down,disabled]
- Image `btn_blue_00`  · xy=0,0 wh=150x150
- TextField `title`  · data=text=2041----<autogen-end>---- · xy=29,87 wh=93x45

---

## vi/BtnFallBack  `gy7k114fe53`

ctrl: `Button`[up,down,disabled] `c1`[,]
- Image `btn_blue_00`  · xy=0,0 wh=150x150
- TextField `title`  · data=text=1043----<autogen-end>---- · xy=23,87 wh=106x45

---

