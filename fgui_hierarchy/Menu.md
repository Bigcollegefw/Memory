# Menu  `1s20zv9f`

## Assets

- **Atlas**: ``
- **Image**: `bg_biaoji2`, `bg_biaoji3`, `bg_cityname`, `bg_daojishi_shengbei`, `bg_fenxiang0`, `bg_fenxiang1`, `bg_name_01`, `bg_nutai_00`, `bg_nutai_01`, `bg_nutai_02`, `bg_sd`, `bg_sd1`, `bg_sd2`, `bg_tese`, `bg_warfree`, `bg_wgdk`, `bg_xq1`, `bg_xq2`, `bg_yj`, `bg_ysdjs`, `bg_zb`, `bg_zuobiao`, `bnt_gaiming`, `bnt_gaiming01`, `btn_chat`, `btn_jice_diban`, `btn_mw`, `btn_sxz`, `btn_xianshi_00`, `btn_zf`, `cc_icon`, `icon_fsjl`, `icon_ga`, `icon_gaodi`, `icon_gf`, `icon_jiu`, `icon_ks`, `icon_pobai`, `icon_sf`, `icon_shi`, `icon_ss`, `icon_talk`, `icon_teshu`, `icon_tsc`, `icon_you`, `icon_zhenbao`, `icon_zidongchubing`, `icon_ziyuan`, `img_fsjl_ct`, `img_fsjl_di`, `img_hong`, `img_lan`, `img_outside_cc01`, `img_outside_cc02`, `img_outside_cc03`, `img_outside_cc04`, `img_outside_didao`, `img_outside_ga`, `img_outside_jy`, `tili_icon`, `vi/bg_cityname`, `vi/bg_nutai_00`

---

## Btn_biaoji  `v23r1w9zo5y`

ctrl: `button`[up,down] `mark`[未标记,已标记]
- Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→
- Image `n1`  · xy=-6,-6 wh=58x58 · gear=Disp:mark[已标记]

---

## Btn_fenxiang  `llql1w9zo71`

ctrl: `button`[up,down] `mark`[未标记,已标记]
- Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→
- Image `n1`  · xy=-1,-1 wh=48x48 · gear=Disp:mark[已标记]

---

## BtnCityHelp  `hhg81w9zoa4`

ctrl: `button`[up,down]
- Image `n3`  · xy=0,0 wh=242x41
- TextField `title`  · data=text=10636----<autogen-end>---- · xy=112,17 wh=92x32
- Image `n5`  · xy=162,11 wh=10x15

---

## BtnCityReward  `io8t1w9zobi`

ctrl: `button`[up,down] `RewardState`[未被领取,已被领取]
- Image `n8`  · xy=0,0 wh=62x60 · gear=Look:RewardState
- TextField `title`  · data=text=14599----<autogen-end>---- · xy=32,54 wh=84x29 · rel→

---

## BtnRecord  `z6yu1w9zoa8`

ctrl: `button`[up,down]
- Image `n7`  · xy=0,-2 wh=294x40 · rel→
- TextField `title`  · data=text=10636----<autogen-end>---- · xy=147,1 wh=280x32 · rel→

---

## BuildInfo  `ovlm1w9znse`

ctrl: `LevelVisible`[隐藏,显示] `UnionVisible`[隐藏,显示] `PlayerVisible`[隐藏,显示] `relationship`[自己,联盟,同盟,敌对,中立,阵营] `LocationVisible`[隐藏,显示] `NameVisible`[隐藏,显示] `BuildState`[默认,未建造,未生效,加速中] `QuitAttack`[否,是] `TravelLightBelong`[玩家本人,其他玩家] `TravelLightState`[未探索,探索中] `TravelBlack`[否,是] `UnionMark`[隐藏,显示] `NoneUnion`[否,是] `PersonalMark`[隐藏,显示] `Introduction`[无,有] `PosShare`[隐藏,显示] `UnionBuildName`[隐藏,显示] `CityProtect`[否,是,未解锁] `ShowRes`[否,是] `Stele`[争夺中,等待开启] `ShowSide`[隐藏,显示S4阵营] `Rename`[否,是] `WearChampion`[未装配,已装配]
- List `listButton`  · xy=137,-178 wh=300x357
- Image `n60`  · xy=0,-199 wh=224x38 · grp=groupName
- TextField `txtBuildNameWxz`  · xy=0,-199 wh=160x34 · grp=groupName
- Button `btnRename`  · xy=84,-219 wh=40x40 · grp=groupName · gear=Disp:Rename[是] · rel→n60  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=40x40 · rel→btnRename
- extGLoader `n61`  · icon=1dyq9ofssod81w9znsl · xy=-127,-222 wh=42x42 · grp=groupLevel
- TextField `txtBuildLvWxz`  · data=text=3792----<autogen-end>---- · xy=-120,-215 wh=32x32 · grp=groupLevel
- Group `groupLevel`  · xy=-127,-222 wh=42x42 · grp=groupName · gear=Disp2:LevelVisible
- Group `groupName`  · xy=-127,-222 wh=251x43 · gear=Disp:NameVisible[显示]
- Component `nameContainer`  · xy=0,-199 wh=0x0
- Image `n237`  · xy=0,-161 wh=223x26 · grp=groupPlayerInfo · gear=Size:PlayerVisible
- Button `btnChat`  · xy=104,-161 wh=40x40 · grp=groupPlayerInfo · gear=Disp:relationship[联盟,同盟,敌对],Disp2:PlayerVisible  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=2,2 wh=36x36
- Component `comSide`  · xy=-80,-176 wh=28x30 · grp=n176 · gear=Disp:ShowSide[显示S4阵营]  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- TextField `txtUnionName`  · text=[简]联盟名称六字 · xy=0,-160 wh=160x29 · grp=n176 · gear=Disp:NoneUnion[否],Color:relationship
- TextField `txtPlayerName`  · data=text=10775----<autogen-end>---- · xy=78,-175 wh=114x29 · grp=n176 · gear=Disp:PlayerVisible[显示],Color:relationship
- Group `n176`  · xy=-80,-174 wh=160x29 · grp=groupPlayerInfo · rel→n237
- Group `groupPlayerInfo`  · xy=-111,-181 wh=235x40 · gear=Disp:UnionVisible[显示]
- Component `baseInfoContainer`  · xy=-433,-216 wh=0x0
- Component `comLocation`  · xy=0,32 wh=0x0 · gear=Disp:LocationVisible[显示]  · ctrl: `CityTypeShow`[否,是]
  - Image `imgBgLocation`  · xy=0,36 wh=206x75 · grp=groupLocation · rel→groupPos
  - TextField `txtLocation`  · data=text=3378----<autogen-end>---- · xy=-63,35 wh=40x26 · grp=groupPos · gear=Disp:CityTypeShow[是]
  - TextField `txtCoordinate`  · xy=0,35 wh=126x26 · grp=groupPos
  - Group `groupPos`  · xy=-63,22 wh=126x26 · grp=groupLocation · rel→imgBgLocation
  - Button `btnShare`  · xy=-23,60 wh=48x48 · grp=groupLocation  · ctrl: `BtnKind`[分享按钮]
    - Image `icon`  · data=gearIcon=-----<autogen-end>---- · xy=24,24 wh=48x48 · gear=Icon:BtnKind
  - Group `groupLocation`  · xy=-103,-1 wh=206x109
- Component `infoContainer`  · xy=-433,-216 wh=0x0
- Component `infoContainerFight`  · xy=-433,-115 wh=0x0
- Component `MidContainer`  · xy=-110,-290 wh=0x0
- Component `CenterContainer`  · xy=0,0 wh=0x0
- Graph `n154`  · xy=0,-233 wh=222x30 · grp=groupQuitAttack
- TextField `labelQuitAttack`  · data=text=6063----<autogen-end>---- · xy=-90,-233 wh=64x29 · grp=groupQuitAttack
- TextField `txtQuitAttack`  · xy=90,-233 wh=68x29 · grp=groupQuitAttack
- Group `groupQuitAttack`  · xy=-111,-248 wh=222x30 · gear=Disp:QuitAttack[是]
- Image `n184`  · xy=-97,-259 wh=194x56 · grp=n185
- Image `n183`  · xy=-67,-243 wh=22x24 · grp=n185 · gear=Disp:BuildState[未建造]
- TextField `txtNotBuild`  · data=text=5759----<autogen-end>---- · xy=-41,-251 wh=108x36 · grp=n185 · gear=Disp:BuildState[未建造]
- TextField `txtState`  · data=text=5759----gearText=8,9-text_7284|text_7283-text_5759----<… · text=破败状态 · xy=-54,-252 wh=108x36 · grp=n185 · gear=Disp:BuildState[未生效,加速中],Color:BuildState,Text:BuildState
- Group `n185`  · xy=-97,-259 wh=194x56 · gear=Disp:BuildState[未建造,未生效,加速中],Disp2:NameVisible
- Graph `n205`  · xy=0,-233 wh=222x30 · grp=groupLightTips
- TextField `labelLightTips`  · data=text=6897----<autogen-end>---- · xy=0,-233 wh=164x29 · grp=groupLightTips
- Group `groupLightTips`  · xy=-111,-248 wh=222x30 · grp=groupTravelLight · gear=Disp:TravelLightBelong[其他玩家]
- Graph `n211`  · xy=0,-233 wh=222x30 · grp=groupLightExplore
- TextField `labelLightExplore`  · data=text=2971----<autogen-end>---- · xy=-90,-233 wh=64x29 · grp=groupLightExplore
- TextField `txtLightExplore`  · xy=90,-233 wh=68x29 · grp=groupLightExplore
- Group `groupLightExplore`  · xy=-111,-248 wh=222x30 · grp=groupTravelLight · gear=Disp:TravelLightState[探索中],Disp2:TravelLightBelong
- Group `groupTravelLight`  · xy=-111,-248 wh=222x30
- Component `comTravelBlack`  · xy=-111,-248 wh=222x30 · gear=Disp:TravelBlack[是]  · ctrl: `State`[恢复倒计时,剿灭倒计时]
  - Graph `n67`  · xy=111,15 wh=222x30
  - TextField `labelBlackRun`  · data=text=6939----<autogen-end>---- · xy=21,15 wh=64x29 · gear=Disp:State[剿灭倒计时]
  - TextField `txtBlackRun`  · xy=201,15 wh=68x29 · gear=Disp:State[剿灭倒计时]
  - TextField `txtCanFight`  · xy=111,15 wh=150x29 · gear=Disp:State[恢复倒计时]
- Button `btnMark`  · xy=24,218 wh=46x50 · grp=groupBtnMark · gear=Disp:UnionMark[显示]  · ctrl: `button`[up,down,over,selectedOver] `mark`[未标记,已标记]
  - Image `n0`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记] · rel→btnMark
  - Image `n4`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
- Button `btnMarkSig`  · xy=84,218 wh=46x50 · grp=groupBtnMark · gear=Disp:UnionMark[显示]  · ctrl: `button`[up,down,over,selectedOver] `mark`[未标记,已标记]
  - Image `n0`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记] · rel→btnMarkSig
  - Image `n7`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记]
  - Image `n4`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
  - Image `n5`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
- Group `groupBtnMark`  · xy=1,193 wh=0x0 · rel→,comLocation
- Button `btnShowRes`  · xy=23,157 wh=46x46 · grp=groupBtnBottom · gear=Disp:ShowRes[是]  · ctrl: `button`[up,down,disable] `Show`[未隐藏,已隐藏]
  - Image `n9`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[未隐藏]
  - Image `n10`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[已隐藏]
- Button `btnFunction`  · title=教程 · xy=83,157 wh=46x46 · grp=groupBtnBottom · gear=Disp:Introduction[有] · rel→  · ctrl: `button`[up,down,disable]
  - Image `n8`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-7,-7 wh=46x46 · gear=Disp:button[disable]
  - Image `btn_blue_00`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-1,-1 wh=46x46 · gear=Disp:button[up,down]
- Button `btnPersonalMark`  · xy=83,157 wh=46x46 · grp=groupBtnBottom · gear=Disp:PersonalMark[显示]  · ctrl: `button`[up,down] `mark`[未标记,已标记]
  - Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→btnPersonalMark
  - Image `n1`  · xy=-6,-6 wh=58x58 · gear=Disp:mark[已标记]
- Button `btnShare`  · xy=83,157 wh=46x46 · grp=groupBtnBottom · gear=Disp:PosShare[显示]  · ctrl: `button`[up,down] `mark`[未标记,已标记]
  - Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→btnShare
  - Image `n1`  · xy=-1,-1 wh=48x48 · gear=Disp:mark[已标记]
- Group `groupBtnBottom`  · xy=0,134 wh=0x0 · rel→,comLocation
- Component `ContainerCDT`  · xy=0,-232 wh=0x0
- Graph `n245`  · xy=0,-233 wh=222x30 · grp=groupCityProtect
- TextField `labelCityProtect`  · data=text=15225----gearText=8-text_15225-text_8126----<autogen-en… · text=保护中 · xy=-90,-233 wh=64x29 · grp=n272 · gear=Text:CityProtect
- TextField `txtCityProtect`  · xy=92,-233 wh=78x29 · grp=n272
- Group `n272`  · xy=-90,-247 wh=182x29 · grp=groupCityProtect
- Group `groupCityProtect`  · xy=-111,-248 wh=222x30 · gear=Disp:CityProtect[是,未解锁]
- Component `infoNode1`  · xy=0,0 wh=0x0
- Image `n260`  · xy=0,-235 wh=262x26 · grp=groupStele
- TextField `labelStele`  · data=text=7663----<autogen-end>---- · xy=-107,-235 wh=124x29 · grp=groupStele
- TextField `txtStele`  · xy=108,-235 wh=98x29 · grp=groupStele
- Group `groupStele`  · xy=-131,-249 wh=262x29 · gear=Disp:Stele[等待开启]
- Image `n267`  · xy=0,-235 wh=327x33 · grp=groupChampion
- TextField `txtChampionTips`  · text=耀世服·城池旗帜装配中 · xy=0,-235 wh=224x29 · grp=groupChampion
- Group `groupChampion`  · xy=-163,-251 wh=327x33 · gear=Disp:WearChampion[已装配],Disp2:CityProtect

---

## Button_exchange  `siix1w9zoaw`

ctrl: `button`[up,down]
- Image `n0`  · xy=14,16 wh=22x18 · rel→

---

## ButtonAtkCnt  `rqsd1w9zoaf`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=87x44 · gear=Disp:button[down] · rel→
- TextField `title`  · text=@标题 · xy=0,1 wh=86x42 · gear=Disp:button[up,down],Color:button · rel→
- Component `comRedPoint`  · xy=215,6 wh=0x0

---

## ButtonBoss  `hqxh1w9zoax`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=1s20zv9fplst1w9zob0 · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- TextField `n1`  · data=text=9831----<autogen-end>---- · xy=9,41 wh=44x29

---

## ButtonBuildMini  `lius1w9znu0`

ctrl: `BtnKind`[分享按钮]
- Image `icon`  · data=gearIcon=-----<autogen-end>---- · xy=24,24 wh=48x48 · gear=Icon:BtnKind

---

## ButtonChat  `93yw1w9zo8b`

ctrl: `button`[up,down,over,selectedOver]
- Image `n1`  · xy=2,2 wh=36x36

---

## Buttonjiaoxue  `m0nu1w9zo2l`

ctrl: `button`[up,down,disable]
- Image `n8`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-7,-7 wh=46x46 · gear=Disp:button[disable]
- Image `btn_blue_00`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-1,-1 wh=46x46 · gear=Disp:button[up,down]

---

## ButtonJump  `t7nt1w9zoa9`

ctrl: `button`[up,down,disable]
- Image `n9`  · xy=0,0 wh=10x15 · rel→

---

## ButtonRename  `fwxp1w9zobo`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=46x46 · rel→

---

## ButtonSetPoint  `dvfo1w9zoaq`

ctrl: `button`[up,down]
- Image `n6`  · xy=0,4 wh=280x42
- TextField `title`  · text=@标题 · xy=147,25 wh=63x32

---

## ButtonShowRes  `ffio1w9zo9n`

ctrl: `button`[up,down,disable] `Show`[未隐藏,已隐藏]
- Image `n9`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[未隐藏]
- Image `n10`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[已隐藏]

---

## ButtonSideGate  `gj441w9zobd`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=1s20zv9fw5xd1w9zobe · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- TextField `title`  · data=text=13175----<autogen-end>---- · xy=-11,41 wh=84x29

---

## ButtonSideSoldier  `kis51w9zob5`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=1s20zv9fnyqy1w9zoba · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- TextField `title`  · data=text=11118----<autogen-end>---- · xy=-11,41 wh=84x29

---

## CityReward  `io8t1w9zobj`

ctrl: `RewardState`[未被获取,已被获取] `Side`[否,是] `Kind`[联盟,本阵营]
- Label `n0`  · data=title=14599----<autogen-end>---- · title=城池犒赏 · xy=-296,-145 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→n0
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=城池犒赏 · xy=639,172 wh=64x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=678,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `n1`  · xy=27,164 wh=632x116
- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=427,169 wh=218x106
- TextField `n3`  · data=text=15578----gearText=1-text_15578-text_14600----<autogen-e… · text=首次占领本座城池的联盟可额外获得城池犒赏奖励，全盟成员可获得… · xy=27,83 wh=631x74 · gear=Text:Kind
- Graph `n9`  · xy=27,280 wh=632x34
- TextField `n4`  · data=text=4083----gearText=1-text_4083-text_14601----<autogen-end… · text=获赏联盟 · xy=31,280 wh=76x34 · gear=Text:Kind
- TextField `n5`  · data=text=6757----gearText=1-text_6757-text_14602----<autogen-end… · text=暂未有联盟获得 · xy=482,280 wh=172x34 · gear=Disp:RewardState[未被获取],Text:Kind
- Component `comSide`  · xy=426,280 wh=31x33 · grp=n8 · gear=Disp:Side[是] · rel→txtUnionName  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- TextField `txtUnionName`  · xy=464,280 wh=191x34 · grp=n8 · gear=Disp:RewardState[已被获取]
- Group `n8`  · xy=426,280 wh=229x34 · gear=Disp:RewardState[已被获取]

---

## ComAtkCnt  `p5mm1w9znul`

- Image `n9`  · xy=0,27 wh=260x46
- Image `n7`  · xy=130,12 wh=260x26
- List `n6`  → item: `ui://1s20zv9frqsd1w9zoaf`  · xy=1,28 wh=260x42
- TextField `txtPower`  · xy=39,13 wh=81x29
- Image `n14`  · xy=17,3 wh=20x20
- TextField `n12`  · data=text=1010----<autogen-end>---- · xy=136,12 wh=44x29 · grp=n16
- TextField `txtadd`  · data=text=2969----<autogen-end>---- · xy=180,-2 wh=14x29 · grp=n16
- TextField `txtExp`  · xy=194,-2 wh=49x29 · grp=n16
- Group `n16`  · xy=136,-2 wh=107x29

---

## ComBaseInfoPoint  `fho11w9znx4`

*(no children)*

---

## ComBlock  `plru1w9znv8`

ctrl: `type`[外城,内城]
- Image `imgNameBg`  · xy=108,60 wh=216x32 · grp=groupBlock
- Image `imgBgLocation`  · xy=108,98 wh=268x52 · grp=groupBlock · gear=Disp:type[外城]
- TextField `txtBlock`  · data=text=12492----<autogen-end>---- · xy=108,60 wh=52x34 · grp=groupBlock
- TextField `txtCoordinateBlock`  · xy=108,96 wh=127x26 · grp=groupBlock · gear=Disp:type[外城]
- TextField `txtBlockDes`  · data=text=12493----<autogen-end>---- · xy=108,30 wh=202x32 · grp=groupBlock
- Button `btnShare`  · xy=108,134 wh=48x48 · grp=groupBlock  · ctrl: `BtnKind`[分享按钮]
  - Image `icon`  · data=gearIcon=-----<autogen-end>---- · xy=24,24 wh=48x48 · gear=Icon:BtnKind
- Group `groupBlock`  · xy=-26,14 wh=268x144

---

## ComBuildInfo  `tegg1w9zntx`

ctrl: `BuildBelong`[本人,他人] `Defend`[可援防,不可援防] `Des`[无,有] `Prepose`[否,是] `CityLv`[否,是] `CityGate`[否,是] `CitySp`[否,是] `OccupyRecord`[否,是] `SetPoint`[隐藏,显示] `Boss`[无神兽,有神兽未挑战] `SideSoldier`[隐藏,显示] `SideGate`[隐藏,显示] `WaterCity`[否,是] `玄工投石车攻击上限`[隐藏,显示] `classicsCar`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp] `CityReward`[隐藏,显示]
- Image `imgBg1`  · xy=0,0 wh=294x164 · grp=groupPanel · rel→groupInfo
- Component `comCrossbow`  · xy=0,167 wh=294x200 · grp=groupPanel · gear=Disp:CityGate[是]
  - Image `imgBg`  · xy=0,1 wh=294x206
  - Image `n11`  · xy=146,5 wh=2x157
  - Image `n7`  · xy=2,3 wh=24x99 · grp=groupLeft
  - TextField `labelLeft`  · data=text=7863----<autogen-end>---- · xy=0,3 wh=28x89 · grp=groupLeft
  - Component `comCrossbowLeft`  · xy=75,84 wh=140x160 · grp=groupLeft  · ctrl: `State`[未布设,已布设]
    - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
    - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
    - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
  - Group `groupLeft`  · xy=0,3 wh=145x161
  - Image `n9`  · xy=268,3 wh=24x99 · grp=groupRight
  - TextField `labelRight`  · data=text=7864----<autogen-end>---- · xy=266,3 wh=28x89 · grp=groupRight
  - Component `comCrossbowRight`  · xy=219,84 wh=140x160 · grp=groupRight  · ctrl: `State`[未布设,已布设]
    - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
    - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
    - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
  - Group `groupRight`  · xy=149,3 wh=145x161
  - Graph `n15`  · xy=39,182 wh=248x36 · grp=groupAtk
  - Image `n22`  · xy=3,164 wh=36x36 · grp=groupAtk
  - Image `n16`  · xy=6,167 wh=30x30 · grp=groupAtk
  - TextField `labelAtk`  · data=text=7865----<autogen-end>---- · xy=45,182 wh=144x29 · grp=groupAtk
  - TextField `txtAtk`  · xy=277,182 wh=34x29 · grp=groupAtk
  - Group `groupAtk`  · xy=3,164 wh=284x36
- Button `btnRecord`  · data=title=8705----<autogen-end>---- · title=首占排行及占领历史 · xy=0,167 wh=294x36 · grp=groupPanel · gear=Disp:OccupyRecord[是]  · ctrl: `button`[up,down]
  - Image `n7`  · xy=0,-2 wh=294x40 · rel→btnRecord
  - TextField `title`  · data=text=10636----<autogen-end>---- · text=首占排行及占领历史 · xy=147,1 wh=280x32 · rel→btnRecord
- Group `groupPanel`  · xy=0,0 wh=294x279
- Component `comCityLv`  · xy=0,0 wh=294x76 · gear=Disp:CityLv[是]  · ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）,军团营地] `CitySp`[否,是]
  - extGLoader `img`  · data=gearIcon=1,2,3,5,6,7-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk… · icon=1s20zv9fsvlx1w9zo23 · xy=0,0 wh=294x76 · gear=Icon:CityLv
  - Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
  - List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
  - Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
  - Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
  - Image `n15`  · xy=257,6 wh=30x62 · grp=groupMainCity
  - TextField `n16`  · data=text=15230----gearText=3,5,7-text_3375|none|text_15230-text_… · text=主殿 · xy=260,11 wh=24x53 · grp=groupMainCity · gear=Text:CityLv
  - Group `groupMainCity`  · xy=257,6 wh=30x62
  - extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=0,-25 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
  - TextField `n20`  · data=text=8355----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=主殿 · xy=6,-27 wh=44x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
  - Group `groupStateCity`  · xy=0,-27 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]
- Graph `range1`  · xy=0,5 wh=294x70 · grp=groupInfo · gear=Disp:CityLv[是]
- List `listAttr`  → item: `ui://1dyq9ofslwbv1w9znvj`  · xy=7,5 wh=278x110 · grp=groupInfo
- Component `comDes`  · xy=6,197 wh=269x60 · grp=groupInfo · gear=Disp:Des[有] · rel→txtDes
  - Graph `imgDesBg`  · xy=0,0 wh=280x60 · rel→txtDes
  - RichTextField `txtDes`  · xy=2,2 wh=265x56
- Graph `range3`  · xy=0,263 wh=294x0 · grp=groupInfo · gear=Disp:Des[有]
- Component `ComMyTroops`  · xy=0,121 wh=294x38 · grp=groupInfo · gear=Disp:BuildBelong[本人],Disp2:Defend · rel→bgList  · ctrl: `IfYbb`[否,是]
  - Graph `bgList`  · xy=7,0 wh=280x34 · grp=groupMain · gear=Size:IfYbb
  - TextField `labelTroops`  · data=text=7495----<autogen-end>---- · xy=12,16 wh=104x29 · grp=groupMain
  - Image `n87`  · xy=256,16 wh=30x30 · grp=groupMain · rel→txtTroops
  - TextField `txtTroops`  · data=text=3795----<autogen-end>---- · xy=282,16 wh=14x29 · grp=groupMain
  - Image `n69`  · xy=12,32 wh=270x1 · grp=groupYbb
  - TextField `labelYbb`  · data=text=7496----<autogen-end>---- · xy=12,48 wh=104x29 · grp=groupYbb
  - Image `n86`  · xy=216,48 wh=32x32 · grp=groupYbb · rel→txtYbb
  - TextField `txtYbb`  · xy=282,48 wh=54x29 · grp=groupYbb
  - Group `groupYbb`  · xy=12,32 wh=270x32 · grp=groupMain · gear=Disp:IfYbb[是]
  - Group `groupMain`  · xy=7,0 wh=280x65
- Graph `n111`  · xy=147,179 wh=280x36 · grp=groupCarLimit
- TextField `n112`  · data=text=14713----<autogen-end>---- · xy=11,179 wh=164x29 · grp=groupCarLimit
- TextField `txtCarLimit`  · xy=281,179 wh=35x29 · grp=groupCarLimit
- Group `groupCarLimit`  · xy=7,161 wh=280x36 · grp=groupInfo · gear=Disp:classicsCar[显示],Disp2:BuildBelong
- Component `comPrepose`  · xy=0,203 wh=294x65 · grp=groupInfo · gear=Disp:Prepose[是] · rel→groupMain  · ctrl: `Title`[攻占条件,宣战条件,激活条件]
  - Graph `n74`  · xy=7,0 wh=280x65 · rel→groupMain
  - TextField `labelTitle`  · data=text=15074----gearText=1,69-text_7367|text_15074-text_6735--… · text=攻占条件 · xy=11,13 wh=64x29 · grp=groupMain · gear=Text:Title
  - List `listcCondition`  → item: `ui://1s20zv9fi0ye1w9zo75`  · xy=12,31 wh=277x32 · grp=groupMain
  - Group `groupMain`  · xy=11,-1 wh=278x64
- Component `comCitySp`  · xy=9,345 wh=276x64 · grp=groupInfo · gear=Disp:CitySp[是] · rel→listSp
  - List `listSp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=0,0 wh=276x64
- Component `comSetPoint`  · xy=7,161 wh=280x46 · grp=groupInfo · gear=Disp:SetPoint[显示] · rel→n4  · ctrl: `auth`[有权限,没有权限] `point`[否,是]
  - Button `btnSet`  · data=title=12338----gearText=1,0-text_12337|text_12338----<autoge… · title=设为补给点 · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[有权限],Look:point,Text:point  · ctrl: `button`[up,down]
    - Image `n6`  · xy=0,4 wh=280x42
    - TextField `title`  · text=设为补给点 · xy=147,25 wh=92x32
  - Graph `n5`  · xy=0,0 wh=280x6 · grp=n3
  - Graph `n1`  · xy=0,4 wh=280x42 · grp=n3
  - TextField `n2`  · data=text=12259----<autogen-end>---- · xy=140,25 wh=114x32 · grp=n3
  - Group `n3`  · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[没有权限],Disp2:point
  - Group `n4`  · xy=0,0 wh=280x46
- Component `comWaterCity`  · xy=0,161 wh=294x109 · grp=groupInfo · gear=Disp:WaterCity[是] · rel→n74
  - Graph `n74`  · xy=7,0 wh=280x109 · rel→groupMain
  - TextField `labelTitle`  · text=宣战须知 · xy=8,13 wh=44x29 · grp=groupMain
  - extGLoader `imgReach`  · icon=1s20zv9fwihb1w9zobv · xy=24,40 wh=26x26 · grp=groupMain
  - RichTextField `txtDes`  · text=本城池的主殿、城门耐久无法通过投石车拆除，仅可使用部曲拆除 · xy=38,24 wh=250x83 · grp=groupMain
  - Group `groupMain`  · xy=8,-1 wh=280x108
- Group `groupInfo`  · xy=0,5 wh=294x150
- Button `btnBoss`  · icon=1s20zv9fplst1w9zob0 · xy=14,6 wh=62x60 · grp=n107 · gear=Disp:Boss[有神兽未挑战],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fplst1w9zob0 · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `n1`  · data=text=9831----<autogen-end>---- · xy=9,41 wh=44x29
- Button `btnSideSoldier`  · data=title=13231----<autogen-end>---- · title=雄师临关 · icon=1s20zv9fnyqy1w9zoba · xy=14,7 wh=62x60 · grp=n107 · gear=Disp:SideSoldier[显示],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fnyqy1w9zoba · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `title`  · data=text=11118----<autogen-end>---- · text=雄师临关 · xy=9,41 wh=44x29
- Button `btnSideGate`  · icon=1s20zv9fw5xd1w9zobe · xy=14,7 wh=62x60 · grp=n107 · gear=Disp:SideGate[显示],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fw5xd1w9zobe · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `title`  · data=text=13175----<autogen-end>---- · xy=-11,41 wh=84x29
- Button `btnCityReward`  · xy=14,7 wh=62x60 · grp=n107 · gear=Disp:CityReward[显示]  · ctrl: `button`[up,down] `RewardState`[未被领取,已被领取]
  - Image `n8`  · xy=0,0 wh=62x60 · gear=Look:RewardState
  - TextField `title`  · data=text=14599----<autogen-end>---- · xy=32,54 wh=84x29 · rel→btnCityReward
- Group `n107`  · xy=14,7 wh=0x0

---

## ComBuildInfoCDT  `wfta1w9zo60`

ctrl: `Type`[占领领地,占领资源地,反击军抢占,哨塔烽火台,扎营,建造望楼,流寇侵袭,抢资源地] `relationship`[自己,联盟,同盟,敌对,中立] `State`[读条中,读条中止]
- Image `bgRob`  · xy=70,16 wh=140x28 · grp=groupRob
- TextField `txtRob`  · data=text=7699----<autogen-end>---- · xy=0,1 wh=64x29 · grp=groupRob · gear=Color:relationship
- Group `groupRob`  · xy=0,1 wh=140x29 · gear=Disp:Type[流寇侵袭]
- Image `imgBgResGround`  · xy=0,0 wh=140x30 · gear=Disp:Type[占领领地,占领资源地,反击军抢占,哨塔烽火台,扎营,建造望楼,抢资源地]
- TextField `txtOccupy`  · data=text=6964----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[占领领地],Color:relationship
- TextField `labelRetake`  · data=text=7262----<autogen-end>---- · xy=0,12 wh=64x29 · grp=n15 · gear=Disp:Type[反击军抢占],Color:relationship
- TextField `txtOccupyResGround`  · data=text=12494----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[占领资源地],Color:relationship
- TextField `labelState`  · data=text=5299----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[扎营],Color:relationship
- TextField `labelAttackCastle`  · data=text=7115----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[哨塔烽火台],Color:relationship
- TextField `txtTime`  · xy=139,-2 wh=70x29 · grp=n15 · gear=XY:Type,Color:relationship
- ProgressBar `progress`  · xy=0,24 wh=140x6 · grp=n15 · gear=Disp:Type[占领领地,占领资源地,反击军抢占,哨塔烽火台,扎营,建造望楼,抢资源地]
  - Graph `n0`  · xy=0,0 wh=140x6 · rel→progress
  - Graph `bar`  · xy=1,1 wh=59x4 · rel→progress
- TextField `labelWanglou`  · data=text=1020----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[建造望楼],Color:relationship
- TextField `txtOccupyRes`  · data=text=7540----<autogen-end>---- · xy=0,-2 wh=64x29 · grp=n15 · gear=Disp:Type[抢资源地],Color:relationship
- Group `n15`  · xy=0,-2 wh=140x32 · gear=Disp:State[读条中]
- TextField `labelStopTips`  · data=text=7264----gearText=1,2,6-text_12495|text_7265|text_7263-t… · text=占领中断 · xy=70,15 wh=64x29 · gear=Disp:State[读条中止],Text:Type
- TextField `txtCastleUnion`  · data=text=1042----<autogen-end>---- · xy=70,-16 wh=124x29 · gear=Disp:Type[哨塔烽火台],Color:relationship,Disp2:relationship

---

## ComBuildTroops  `s21s1w9znzz`

ctrl: `IfYbb`[否,是]
- Graph `bgList`  · xy=7,0 wh=280x34 · grp=groupMain · gear=Size:IfYbb
- TextField `labelTroops`  · data=text=7495----<autogen-end>---- · xy=12,16 wh=104x29 · grp=groupMain
- Image `n87`  · xy=256,16 wh=30x30 · grp=groupMain · rel→txtTroops
- TextField `txtTroops`  · data=text=3795----<autogen-end>---- · xy=282,16 wh=14x29 · grp=groupMain
- Image `n69`  · xy=12,32 wh=270x1 · grp=groupYbb
- TextField `labelYbb`  · data=text=7496----<autogen-end>---- · xy=12,48 wh=104x29 · grp=groupYbb
- Image `n86`  · xy=216,48 wh=32x32 · grp=groupYbb · rel→txtYbb
- TextField `txtYbb`  · xy=282,48 wh=54x29 · grp=groupYbb
- Group `groupYbb`  · xy=12,32 wh=270x32 · grp=groupMain · gear=Disp:IfYbb[是]
- Group `groupMain`  · xy=7,0 wh=280x65

---

## ComCityCondition  `hhg81w9zoa2`

- Image `imgBg1`  · xy=0,0 wh=242x110 · grp=groupCondition · rel→listCondition
- List `listCondition`  → item: `ui://1s20zv9fhhg81w9zoa3`  · xy=7,7 wh=228x58 · grp=groupCondition
- Group `groupCondition`  · xy=0,0 wh=242x110 · grp=groupMain
- Button `btnHelp`  · data=title=8886----<autogen-end>---- · title=玩法攻略 · xy=0,69 wh=242x42 · grp=groupMain · rel→imgBg1  · ctrl: `button`[up,down]
  - Image `n3`  · xy=0,0 wh=242x41
  - TextField `title`  · data=text=10636----<autogen-end>---- · text=玩法攻略 · xy=112,17 wh=70x32
  - Image `n5`  · xy=162,11 wh=10x15
- Group `groupMain`  · xy=0,0 wh=242x111

---

## ComCityConditionItem  `hhg81w9zoa3`

ctrl: `Type`[攻城时间,城门摧毁,天下大势解锁]
- Graph `n0`  · xy=0,0 wh=228x28
- TextField `n1`  · data=text=8602----<autogen-end>---- · xy=64,14 wh=76x26 · grp=groupTime
- TextField `txtTime`  · xy=155,14 wh=91x26 · grp=groupTime
- Group `groupTime`  · xy=26,1 wh=175x26 · gear=Disp:Type[攻城时间] · rel→n0
- TextField `n4`  · data=text=8601----<autogen-end>---- · xy=115,14 wh=220x26 · gear=Disp:Type[城门摧毁]
- RichTextField `txtTrend`  · xy=114,14 wh=207x26 · gear=Disp:Type[天下大势解锁]

---

## ComCityLv  `uune1w9zo26`

ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）,军团营地] `CitySp`[否,是]
- extGLoader `img`  · data=gearIcon=1,2,3,5,6,7-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk… · icon=1s20zv9fsvlx1w9zo23 · xy=0,0 wh=294x76 · gear=Icon:CityLv
- Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
- List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
- Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
- Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
- Image `n15`  · xy=257,6 wh=30x62 · grp=groupMainCity
- TextField `n16`  · data=text=15230----gearText=3,5,7-text_3375|none|text_15230-text_… · text=主殿 · xy=260,11 wh=24x53 · grp=groupMainCity · gear=Text:CityLv
- Group `groupMainCity`  · xy=257,6 wh=30x62
- extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=0,-25 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
- TextField `n20`  · data=text=8355----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=主殿 · xy=6,-27 wh=44x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
- Group `groupStateCity`  · xy=0,-27 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]

---

## ComCitySp  `s88l1w9zo9a`

ctrl: `Type`[资源盛产,征兵加速,酒肆,兵策府,攻防提升,城池领地加成,出生州加成,大营调动,险要之地,战略要地]
- Image `n16`  · xy=0,0 wh=136x30
- TextField `txtName`  · xy=84,15 wh=96x29 · grp=groupLabel
- Group `groupLabel`  · xy=36,0 wh=96x29 · rel→n16
- Image `n28`  · xy=25,15 wh=26x18 · gear=Disp:Type[资源盛产] · rel→groupLabel
- Image `n27`  · xy=27,15 wh=24x24 · gear=Disp:Type[征兵加速] · rel→groupLabel
- Image `n29`  · xy=29,15 wh=21x24 · gear=Disp:Type[酒肆] · rel→groupLabel
- Image `n35`  · xy=28,15 wh=24x26 · gear=Disp:Type[出生州加成] · rel→groupLabel
- Image `n33`  · xy=16,2 wh=25x27 · gear=Disp:Type[攻防提升] · rel→groupLabel
- Image `n34`  · xy=17,3 wh=22x24 · gear=Disp:Type[城池领地加成] · rel→groupLabel
- Image `n36`  · xy=6,6 wh=29x18 · gear=Disp:Type[大营调动] · rel→groupLabel
- Image `n39`  · xy=11,4 wh=28x22 · gear=Disp:Type[险要之地] · rel→groupLabel
- Image `n40`  · xy=9,1 wh=31x27 · gear=Disp:Type[战略要地] · rel→groupLabel

---

## ComCitySpList  `x7dh1w9zo9c`

- List `listSp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=0,0 wh=276x64

---

## ComClassics  `8gwr1w9zoaz`

ctrl: `kind`[显示精力消耗,显示冷却时间,已设置为军屯（破军）,剩余采集次数（破军）,目标已被投毒（诡谋）,已强化（玄工）,已加固（玄工）]
- Image `n7`  · xy=130,8 wh=260x26
- TextField `txtTitle`  · data=text=12275----<autogen-end>---- · xy=75,8 wh=64x29 · grp=groupCost
- TextField `txtPower`  · xy=133,9 wh=35x29 · grp=groupCost
- TextField `txtPowerCost`  · xy=168,8 wh=50x29 · grp=groupCost · rel→txtPower
- extGLoader `n14`  · icon=hz0pqm7nh03s1w9zonm · xy=49,-4 wh=42x42 · grp=groupCost
- Group `groupCost`  · xy=49,-6 wh=169x44 · gear=Disp:kind[显示精力消耗]
- TextField `txtCDTitle`  · data=text=9359----<autogen-end>---- · xy=55,8 wh=84x29 · grp=groupCD
- TextField `txtCDTime`  · xy=128,9 wh=77x29 · grp=groupCD
- Group `groupCD`  · xy=55,-6 wh=150x30 · gear=Disp:kind[显示冷却时间]
- TextField `txtCJTitle`  · data=text=10711----<autogen-end>---- · xy=55,8 wh=144x29 · grp=groupCJ
- TextField `txtCJNum`  · data=text=8681----<autogen-end>---- · xy=192,9 wh=26x29 · grp=groupCJ
- Group `groupCJ`  · xy=55,-6 wh=163x30 · gear=Disp:kind[剩余采集次数（破军）]
- TextField `txtTips`  · data=text=10711----gearText=2,4,5,6-text_10710|text_10712|text_10… · text=剩余采集次数： · xy=130,8 wh=124x29 · grp=groupTips · gear=Color:kind,Text:kind
- Group `groupTips`  · xy=58,-6 wh=144x29 · gear=Disp:kind[已设置为军屯（破军）,目标已被投毒（诡谋）,已强化（玄工）,已加固（玄工）]

---

## ComContainer  `t5uf1w9zns2`

*(no children)*

---

## ComCrossbow  `iqcm1w9zo8r`

- Image `imgBg`  · xy=0,1 wh=294x206
- Image `n11`  · xy=146,5 wh=2x157
- Image `n7`  · xy=2,3 wh=24x99 · grp=groupLeft
- TextField `labelLeft`  · data=text=7863----<autogen-end>---- · xy=0,3 wh=28x89 · grp=groupLeft
- Component `comCrossbowLeft`  · xy=75,84 wh=140x160 · grp=groupLeft  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Group `groupLeft`  · xy=0,3 wh=145x161
- Image `n9`  · xy=268,3 wh=24x99 · grp=groupRight
- TextField `labelRight`  · data=text=7864----<autogen-end>---- · xy=266,3 wh=28x89 · grp=groupRight
- Component `comCrossbowRight`  · xy=219,84 wh=140x160 · grp=groupRight  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Group `groupRight`  · xy=149,3 wh=145x161
- Graph `n15`  · xy=39,182 wh=248x36 · grp=groupAtk
- Image `n22`  · xy=3,164 wh=36x36 · grp=groupAtk
- Image `n16`  · xy=6,167 wh=30x30 · grp=groupAtk
- TextField `labelAtk`  · data=text=7865----<autogen-end>---- · xy=45,182 wh=144x29 · grp=groupAtk
- TextField `txtAtk`  · xy=277,182 wh=34x29 · grp=groupAtk
- Group `groupAtk`  · xy=3,164 wh=284x36

---

## ComCrossbowItem  `iqcm1w9zo8s`

ctrl: `State`[未布设,已布设]
- Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
- Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
- TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]

---

## ComGateInfo  `nibq1w9zob8`

- Image `imgBg1`  · xy=0,0 wh=294x156 · grp=groupPanel · rel→groupInfo
- Group `groupPanel`  · xy=0,0 wh=294x156
- Component `comCityLv`  · xy=0,0 wh=294x76  · ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）,军团营地] `CitySp`[否,是]
  - extGLoader `img`  · data=gearIcon=1,2,3,5,6,7-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk… · icon=1s20zv9fcp611w9zo2a · xy=0,0 wh=294x76 · gear=Icon:CityLv
  - Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
  - List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
  - Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
  - Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
  - Image `n15`  · xy=257,6 wh=30x62 · grp=groupMainCity
  - TextField `n16`  · data=text=15230----gearText=3,5,7-text_3375|none|text_15230-text_… · text=关隘 · xy=260,23 wh=24x29 · grp=groupMainCity · gear=Text:CityLv
  - Group `groupMainCity`  · xy=257,6 wh=30x62
  - extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=0,-25 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
  - TextField `n20`  · data=text=8355----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=关隘 · xy=16,-27 wh=24x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
  - Group `groupStateCity`  · xy=0,-27 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]
- Graph `range1`  · xy=0,5 wh=294x70 · grp=groupInfo
- Component `comDes`  · xy=6,81 wh=269x60 · grp=groupInfo · rel→txtDes
  - Graph `imgDesBg`  · xy=0,0 wh=280x60 · rel→txtDes
  - RichTextField `txtDes`  · xy=2,2 wh=265x56
- Graph `range3`  · xy=0,147 wh=294x0 · grp=groupInfo
- Group `groupInfo`  · xy=0,5 wh=294x142

---

## ComGroupAtk  `qnbx1w9zoan`

- Image `n9`  · xy=0,-1 wh=260x46
- List `n6`  → item: `ui://1s20zv9frqsd1w9zoaf`  · xy=1,0 wh=260x42

---

## ComJungleTipsDeclare  `eida1w9zob6`

ctrl: `Condition`[满足,未满足]
- Image `n1`  · xy=130,-1 wh=260x84 · rel→n3
- Image `n5`  · xy=5,5 wh=248x28 · grp=n7 · gear=Disp:Condition[未满足] · rel→txttTips
- Image `n6`  · xy=5,5 wh=248x28 · grp=n7 · gear=Disp:Condition[满足] · rel→txttTips
- TextField `txttTips`  · data=text=11140----<autogen-end>---- · xy=130,6 wh=260x26 · grp=n7 · gear=Color:Condition
- Group `n7`  · xy=0,5 wh=260x28 · grp=n3 · gear=Disp:Condition[未满足]
- Button `btnDetail`  · data=title=11133----<autogen-end>---- · title=大营调动条件详情 · xy=4,37 wh=250x40 · grp=n3  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=250x40 · gear=Look:Button · rel→btnDetail
  - TextField `title`  · text=大营调动条件详情 · xy=125,19 wh=104x29 · rel→btnDetail
- Group `n3`  · xy=0,5 wh=260x72

---

## ComName  `vn0x1w9zoao`

ctrl: `relationship`[自己,联盟,同盟,敌对,中立]
- Image `n0`  · xy=0,-162 wh=223x26 · grp=groupPlayerInfo02
- TextField `txtPlayerName`  · data=text=13009----<autogen-end>---- · xy=0,-162 wh=84x29 · grp=n2 · gear=Color:relationship
- Group `n2`  · xy=-42,-177 wh=84x29 · grp=groupPlayerInfo02 · rel→n0
- Group `groupPlayerInfo02`  · xy=-111,-177 wh=223x29

---

## ComPowerSkill  `dy5o1w9zobn`

ctrl: `kind`[空状态,显示冷却时间,已设置为军屯（破军）,剩余采集次数（破军）,已强化（玄工）,已加固（玄工）]
- Image `n7`  · xy=130,8 wh=260x26
- TextField `txtCDTitle`  · data=text=9359----<autogen-end>---- · xy=55,8 wh=84x29 · grp=groupCD
- TextField `txtCDTime`  · xy=128,9 wh=77x29 · grp=groupCD
- Group `groupCD`  · xy=55,-6 wh=150x30 · gear=Disp:kind[显示冷却时间]
- TextField `txtCJTitle`  · data=text=10711----<autogen-end>---- · xy=55,8 wh=144x29 · grp=groupCJ
- TextField `txtCJNum`  · data=text=8681----<autogen-end>---- · xy=192,9 wh=26x29 · grp=groupCJ
- Group `groupCJ`  · xy=55,-6 wh=163x30 · gear=Disp:kind[剩余采集次数（破军）]
- TextField `txtTips`  · data=text=10711----gearText=2,5,6-text_10710|text_10709|text_1070… · text=剩余采集次数： · xy=130,8 wh=124x29 · grp=groupTips · gear=Color:kind,Text:kind
- Group `groupTips`  · xy=58,-6 wh=144x29 · gear=Disp:kind[已设置为军屯（破军）,4,已强化（玄工）,已加固（玄工）]

---

## ComPrepose  `nr6u1w9zo22`

ctrl: `Title`[攻占条件,宣战条件,激活条件]
- Graph `n74`  · xy=7,0 wh=280x65 · rel→groupMain
- TextField `labelTitle`  · data=text=15074----gearText=1,69-text_7367|text_15074-text_6735--… · text=攻占条件 · xy=11,13 wh=64x29 · grp=groupMain · gear=Text:Title
- List `listcCondition`  → item: `ui://1s20zv9fi0ye1w9zo75`  · xy=12,31 wh=277x32 · grp=groupMain
- Group `groupMain`  · xy=11,-1 wh=278x64

---

## ComPreposeItem  `i0ye1w9zo75`

ctrl: `Reach`[否,是]
- Image `n84`  · xy=0,0 wh=32x32 · grp=groupMain
- RichTextField `txtDes`  · xy=32,16 wh=245x29 · grp=groupMain · gear=Color:Reach
- extGLoader `imgReach`  · data=gearIcon=0,1-ui://hz0pqm7nl5hrlm8a0h|ui://hz0pqm7nl5hrlm8a0i… · icon=hz0pqm7nl5hrlm8a0h · xy=16,16 wh=30x30 · grp=groupMain · gear=Icon:Reach
- Group `groupMain`  · xy=0,0 wh=277x32

---

## ComProtectTime  `wfta1w9zo61`

ctrl: `ProtectTimeVisible`[免战中,不展示免战时间] `area`[cn,zh,vi,th,en,kr,jp]
- Image `imgBgTime`  · xy=112,15 wh=212x24 · grp=groupTime · rel→txtNonCombatable,txtNonCombatableTime
- TextField `txtNonCombatable`  · data=text=5833----<autogen-end>---- · xy=91,15 wh=64x29 · grp=groupNonCombatable
- TextField `txtNonCombatableTime`  · xy=196,15 wh=75x29 · grp=groupNonCombatable · gear=Disp:ProtectTimeVisible[免战中]
- Group `groupNonCombatable`  · xy=27,0 wh=169x29 · grp=groupTime
- Group `groupTime`  · xy=6,0 wh=212x29 · gear=XY:area · rel→

---

## ComSetPoint  `dvfo1w9zoap`

ctrl: `auth`[有权限,没有权限] `point`[否,是]
- Button `btnSet`  · data=title=12338----gearText=1,0-text_12337|text_12338----<autoge… · title=设为补给点 · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[有权限],Look:point,Text:point  · ctrl: `button`[up,down]
  - Image `n6`  · xy=0,4 wh=280x42
  - TextField `title`  · text=设为补给点 · xy=147,25 wh=92x32
- Graph `n5`  · xy=0,0 wh=280x6 · grp=n3
- Graph `n1`  · xy=0,4 wh=280x42 · grp=n3
- TextField `n2`  · data=text=12259----<autogen-end>---- · xy=140,25 wh=114x32 · grp=n3
- Group `n3`  · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[没有权限],Disp2:point
- Group `n4`  · xy=0,0 wh=280x46

---

## ComShip  `axup1w9zob3`

- Image `n7`  · xy=130,9 wh=260x26 · rel→groupCost
- TextField `txtTitle`  · xy=44,8 wh=144x29 · grp=groupCost
- TextField `txtNum_01`  · data=text=3795----<autogen-end>---- · xy=175,8 wh=14x29 · grp=n31
- TextField `txtGang`  · data=text=3221----<autogen-end>---- · xy=189,8 wh=12x29 · grp=n31
- TextField `txtNum_02`  · data=text=3797----<autogen-end>---- · xy=201,8 wh=14x29 · grp=n31
- Group `n31`  · xy=175,-6 wh=40x29 · grp=groupCost · rel→txtTitle
- Group `groupCost`  · xy=44,-6 wh=171x29 · rel→n7

---

## ComStratagemTime  `ncyw1w9zoac`

ctrl: `kind`[烽火台保护,城池保护,烽火台耐久恢复,城池关隘领地加成,烽火台领地加成,城池阵营积分,设置同盟补给点] `AllianceAP`[准备中,生效中]
- Image `n6`  · xy=121,16 wh=221x37 · grp=groupTime
- Image `n5`  · data=src=ui/menu/btn_jice.png----<autogen-end>---- · xy=-1,0 wh=34x34 · grp=groupTime
- TextField `n8`  · data=text=13339----<autogen-end>---- · xy=125,16 wh=164x29 · grp=groupTime · gear=Disp:kind[城池阵营积分]
- TextField `n1`  · data=text=9925----gearText=10,11,12-text_12491|text_9925|text_992… · text=计策保护中 · xy=30,16 wh=104x29 · grp=n7 · gear=Text:kind
- TextField `txtTime`  · xy=220,17 wh=75x29 · grp=n7
- Group `n7`  · xy=30,1 wh=190x30 · grp=groupTime · gear=Disp:kind[烽火台保护,城池保护,烽火台耐久恢复,城池关隘领地加成,烽火台领地加成,设置同盟补给点]
- TextField `n9`  · xy=239,0 wh=10x29 · grp=groupTime
- Image `n10`  · xy=232,3 wh=73x28 · grp=n12
- TextField `n11`  · data=text=5619----gearText=1-text_8490-text_5619----<autogen-end>… · text=准备中 · xy=268,16 wh=64x29 · grp=n12 · gear=Text:AllianceAP
- Group `n12`  · xy=232,2 wh=73x29 · grp=groupTime · gear=Disp:kind[设置同盟补给点]
- Group `groupTime`  · xy=-1,-2 wh=306x37

---

## ComStratagemTimeList  `zia71w9zoad`

ctrl: `kind`[烽火台保护,城池保护,烽火台耐久恢复]
- List `n5`  → item: `ui://1s20zv9fncyw1w9zoac`  · xy=176,63 wh=398x67 · rel→

---

## ComTips  `rqsd1w9zoae`

- Image `n1`  · xy=130,-8 wh=260x30 · grp=n3 · rel→txttTips
- TextField `txttTips`  · data=text=12496----<autogen-end>---- · xy=130,-6 wh=260x26 · grp=n3
- Group `n3`  · xy=0,-8 wh=260x30 · rel→

---

## ComTipsAtk  `x34z1w9zobx`

ctrl: `Condition`[满足,未满足]
- Image `n1`  · xy=130,-7 wh=260x40
- Image `n5`  · xy=5,0 wh=248x28 · grp=n7 · gear=Disp:Condition[未满足] · rel→txttTips
- Image `n6`  · xy=5,0 wh=248x28 · grp=n7 · gear=Disp:Condition[满足] · rel→txttTips
- TextField `txttTips`  · data=text=12497----gearText=0,1-text_12497|text_12499----<autogen… · text=联盟领地已接壤，可讨伐 · xy=130,1 wh=260x26 · grp=n7 · gear=Color:Condition,Text:Condition
- Group `n7`  · xy=0,0 wh=260x28

---

## ComTipsBM  `fuk51w9zoav`

ctrl: `Condition`[满足,未满足] `Kind`[寨门,营寨]
- Image `n1`  · xy=130,-7 wh=260x36 · rel→n11
- extGLoader `n10`  · icon=1s20zv9fhw9m1w9zoat · xy=5,-3 wh=248x28 · gear=Icon:Condition · rel→txttTips
- TextField `txttTips`  · data=text=12497----gearText=0,1-text_12497|text_12499----<autogen… · text=联盟领地已接壤，可讨伐 · xy=130,-2 wh=248x26 · grp=n11 · gear=Color:Condition,Text:Condition
- TextField `n8`  · data=text=12500----<autogen-end>---- · xy=7,24 wh=244x50 · grp=n11 · gear=Disp:Kind[营寨] · rel→txttTips
- Group `n11`  · xy=6,-2 wh=248x26

---

## ComTipsCheck  `p3is1w9zoab`

- Image `n1`  · xy=0,0 wh=260x50
- TextField `txttTips`  · data=text=12498----<autogen-end>---- · xy=151,26 wh=208x26
- Button `btnCheck`  · xy=0,-5 wh=60x60  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnCheck
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnCheck
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]

---

## ComTipsDeclare  `qifx1w9zoar`

ctrl: `Condition`[满足,未满足]
- Image `n1`  · xy=130,-7 wh=260x84 · rel→n3
- Image `n5`  · xy=5,0 wh=248x28 · grp=n7 · gear=Disp:Condition[未满足] · rel→txttTips
- Image `n6`  · xy=5,0 wh=248x28 · grp=n7 · gear=Disp:Condition[满足] · rel→txttTips
- TextField `txttTips`  · data=text=12496----<autogen-end>---- · xy=130,1 wh=260x26 · grp=n7 · gear=Color:Condition
- Group `n7`  · xy=0,0 wh=260x28 · grp=n3
- Button `btnDetail`  · data=title=14950----<autogen-end>---- · title=宣战条件详情 · xy=4,32 wh=250x40 · grp=n3  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=250x40 · gear=Look:Button · rel→btnDetail
  - TextField `title`  · text=宣战条件详情 · xy=125,19 wh=64x29 · rel→btnDetail
- Group `n3`  · xy=0,0 wh=260x72

---

## ComTravelBlack  `cktl1w9zo3n`

ctrl: `State`[恢复倒计时,剿灭倒计时]
- Graph `n67`  · xy=111,15 wh=222x30
- TextField `labelBlackRun`  · data=text=6939----<autogen-end>---- · xy=21,15 wh=64x29 · gear=Disp:State[剿灭倒计时]
- TextField `txtBlackRun`  · xy=201,15 wh=68x29 · gear=Disp:State[剿灭倒计时]
- TextField `txtCanFight`  · xy=111,15 wh=150x29 · gear=Disp:State[恢复倒计时]

---

## ComUnderpassInfo  `ca101w9zob9`

- Image `imgBg1`  · xy=0,0 wh=294x156 · grp=groupPanel · rel→groupInfo
- Group `groupPanel`  · xy=0,0 wh=294x156
- Component `comCityLv`  · xy=0,0 wh=294x76  · ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）,军团营地] `CitySp`[否,是]
  - extGLoader `img`  · data=gearIcon=1,2,3,5,6,7-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk… · icon=1s20zv9fnyqy1w9zobb · xy=0,0 wh=294x76 · gear=Icon:CityLv
  - Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
  - List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
  - Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
  - Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
  - Image `n15`  · xy=257,6 wh=30x62 · grp=groupMainCity
  - TextField `n16`  · data=text=15230----gearText=3,5,7-text_3375|none|text_15230-text_… · text=地道 · xy=260,23 wh=24x29 · grp=groupMainCity · gear=Text:CityLv
  - Group `groupMainCity`  · xy=257,6 wh=30x62
  - extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=0,-25 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
  - TextField `n20`  · data=text=8355----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=地道 · xy=16,-27 wh=24x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
  - Group `groupStateCity`  · xy=0,-27 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]
- Graph `range1`  · xy=0,5 wh=294x70 · grp=groupInfo
- Component `comDes`  · xy=6,81 wh=269x60 · grp=groupInfo · rel→txtDes
  - Graph `imgDesBg`  · xy=0,0 wh=280x60 · rel→txtDes
  - RichTextField `txtDes`  · xy=2,2 wh=265x56
- Graph `range3`  · xy=0,147 wh=294x0 · grp=groupInfo
- Group `groupInfo`  · xy=0,5 wh=294x142

---

## ComWarning  `soxd1w9zobu`

- Image `n9`  · xy=0,1 wh=260x46
- TextField `n12`  · data=text=14650----<autogen-end>---- · xy=26,24 wh=247x29 · rel→

---

## ComWaterCity  `lq0u1w9zobr`

- Graph `n74`  · xy=7,0 wh=280x109 · rel→groupMain
- TextField `labelTitle`  · text=宣战须知 · xy=8,13 wh=44x29 · grp=groupMain
- extGLoader `imgReach`  · icon=1s20zv9fwihb1w9zobv · xy=24,40 wh=26x26 · grp=groupMain
- RichTextField `txtDes`  · text=本城池的主殿、城门耐久无法通过投石车拆除，仅可使用部曲拆除 · xy=38,24 wh=250x83 · grp=groupMain
- Group `groupMain`  · xy=8,-1 wh=280x108

---

## ComWaterCity2  `lq0u1w9zobs`

- Graph `n74`  · xy=0,0 wh=278x30
- extGLoader `imgReach`  · icon=1s20zv9fwihb1w9zobv · xy=17,15 wh=26x26
- RichTextField `txtDes`  · text=耐久仅可使用部曲拆除 · xy=38,0 wh=104x29

---

## en/ComCityLv  `6fg81w9zoc2`

ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）] `CitySp`[否,是]
- extGLoader `img`  · data=gearIcon=1,2,3,5,6-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk7a… · icon=1s20zv9fsvlx1w9zo23 · xy=0,0 wh=294x76 · gear=Icon:CityLv
- Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
- List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
- Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
- Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
- Image `n15`  · xy=239,0 wh=54x29 · grp=groupMainCity · rel→n16
- TextField `n16`  · data=text=8355----gearText=3,5-text_3375|none-text_8355----<autog… · text=主殿 · xy=245,1 wh=44x29 · grp=groupMainCity · gear=Text:CityLv
- Group `groupMainCity`  · xy=239,0 wh=54x30
- extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=1,0 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv · rel→n20
- TextField `n20`  · data=text=6507----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=主殿 · xy=7,-2 wh=44x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
- Group `groupStateCity`  · xy=1,-2 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]

---

## en/ComCrossbow  `6fg81w9zoc3`

- Image `imgBg`  · xy=0,1 wh=294x206
- Image `n11`  · xy=146,5 wh=2x157
- Component `comCrossbowLeft`  · xy=75,84 wh=140x160 · grp=groupLeft  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Image `n7`  · xy=0,2 wh=85x24 · grp=groupLeft · rel→labelLeft
- TextField `labelLeft`  · data=text=7863----<autogen-end>---- · xy=1,1 wh=76x26 · grp=groupLeft
- Group `groupLeft`  · xy=0,1 wh=145x163
- Component `comCrossbowRight`  · xy=219,84 wh=140x160 · grp=groupRight  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Image `n9`  · xy=209,2 wh=85x24 · grp=groupRight · rel→labelRight
- TextField `labelRight`  · data=text=7864----<autogen-end>---- · xy=218,1 wh=76x26 · grp=groupRight
- Group `groupRight`  · xy=149,1 wh=145x163
- Graph `n15`  · xy=39,182 wh=248x36 · grp=groupAtk
- Image `n22`  · xy=3,164 wh=36x36 · grp=groupAtk
- Image `n16`  · xy=6,167 wh=30x30 · grp=groupAtk
- TextField `labelAtk`  · data=text=7865----<autogen-end>---- · xy=45,182 wh=144x29 · grp=groupAtk
- TextField `txtAtk`  · xy=277,182 wh=34x29 · grp=groupAtk
- Group `groupAtk`  · xy=3,164 wh=284x36

---

## LocationPoint  `s21s1w9zo00`

ctrl: `CityTypeShow`[否,是]
- Image `imgBgLocation`  · xy=0,36 wh=206x75 · grp=groupLocation · rel→groupPos
- TextField `txtLocation`  · data=text=3378----<autogen-end>---- · xy=-63,35 wh=40x26 · grp=groupPos · gear=Disp:CityTypeShow[是]
- TextField `txtCoordinate`  · xy=0,35 wh=126x26 · grp=groupPos
- Group `groupPos`  · xy=-63,22 wh=126x26 · grp=groupLocation · rel→imgBgLocation
- Button `btnShare`  · xy=-23,60 wh=48x48 · grp=groupLocation  · ctrl: `BtnKind`[分享按钮]
  - Image `icon`  · data=gearIcon=-----<autogen-end>---- · xy=24,24 wh=48x48 · gear=Icon:BtnKind
- Group `groupLocation`  · xy=-103,-1 wh=206x109

---

## TroopSceneCtr  `mw6a7n`

ctrl: `Control`[未被操控,已被操控]
- Image `n0`  · xy=0,-161 wh=234x46 · rel→n3
- TextField `n1`  · data=text=13396----gearText=1-text_13396-text_13397----<autogen-e… · text=委托中： · xy=-109,-185 wh=92x32 · grp=n3 · gear=Color:Control,Text:Control
- TextField `n2`  · data=text=13398----<autogen-end>---- · xy=109,-185 wh=136x32 · grp=n3 · gear=Disp:Control[未被操控]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=109,-185 wh=136x32 · grp=n3 · gear=Disp:Control[已被操控]
- Group `n3`  · xy=-109,-201 wh=218x32 · rel→n0

---

## vi/BuildInfo  `nluh1w9zoc9`

ctrl: `LevelVisible`[隐藏,显示] `UnionVisible`[隐藏,显示] `PlayerVisible`[隐藏,显示] `relationship`[自己,联盟,同盟,敌对,中立,阵营] `LocationVisible`[隐藏,显示] `NameVisible`[隐藏,显示] `BuildState`[默认,未建造,未生效,加速中] `QuitAttack`[否,是] `TravelLightBelong`[玩家本人,其他玩家] `TravelLightState`[未探索,探索中] `TravelBlack`[否,是] `UnionMark`[隐藏,显示] `NoneUnion`[否,是] `PersonalMark`[隐藏,显示] `Introduction`[无,有] `PosShare`[隐藏,显示] `UnionBuildName`[隐藏,显示] `CityProtect`[否,是,未解锁] `ShowRes`[否,是] `Stele`[争夺中,等待开启] `ShowSide`[隐藏,显示S4阵营] `Rename`[否,是] `WearChampion`[未装配,已装配]
- List `listButton`  · xy=137,-178 wh=300x357
- Image `n60`  · xy=0,-199 wh=224x38 · grp=groupName
- TextField `txtBuildNameWxz`  · xy=0,-199 wh=160x34 · grp=groupName
- Button `btnRename`  · xy=84,-219 wh=40x40 · grp=groupName · gear=Disp:Rename[是] · rel→n60  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=40x40 · rel→btnRename
- extGLoader `n61`  · icon=1dyq9ofssod81w9znsl · xy=-127,-222 wh=42x42 · grp=groupLevel
- TextField `txtBuildLvWxz`  · data=text=3792----<autogen-end>---- · xy=-120,-215 wh=32x32 · grp=groupLevel
- Group `groupLevel`  · xy=-127,-222 wh=42x42 · grp=groupName · gear=Disp2:LevelVisible
- Group `groupName`  · xy=-127,-222 wh=251x43 · gear=Disp:NameVisible[显示]
- Component `nameContainer`  · xy=0,-199 wh=0x0
- Image `n237`  · xy=0,-161 wh=223x26 · grp=groupPlayerInfo · gear=Size:PlayerVisible
- Button `btnChat`  · xy=104,-161 wh=40x40 · grp=groupPlayerInfo · gear=Disp:relationship[联盟,同盟,敌对],Disp2:PlayerVisible  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=2,2 wh=36x36
- Component `comSide`  · xy=-80,-176 wh=28x30 · grp=n176 · gear=Disp:ShowSide[显示S4阵营]  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- TextField `txtUnionName`  · text=[简]联盟名称六字 · xy=0,-160 wh=160x29 · grp=n176 · gear=Disp:NoneUnion[否],Color:relationship
- TextField `txtPlayerName`  · data=text=10775----<autogen-end>---- · xy=78,-175 wh=124x29 · grp=n176 · gear=Disp:PlayerVisible[显示],Color:relationship
- Group `n176`  · xy=-80,-174 wh=160x29 · grp=groupPlayerInfo · rel→n237
- Group `groupPlayerInfo`  · xy=-111,-181 wh=235x40 · gear=Disp:UnionVisible[显示]
- Component `baseInfoContainer`  · xy=-433,-216 wh=0x0
- Component `comLocation`  · xy=0,32 wh=0x0 · gear=Disp:LocationVisible[显示]  · ctrl: `CityTypeShow`[否,是]
  - Image `imgBgLocation`  · xy=0,36 wh=206x75 · grp=groupLocation · rel→groupPos
  - TextField `txtLocation`  · data=text=3378----<autogen-end>---- · xy=-63,35 wh=40x26 · grp=groupPos · gear=Disp:CityTypeShow[是]
  - TextField `txtCoordinate`  · xy=0,35 wh=126x26 · grp=groupPos
  - Group `groupPos`  · xy=-63,22 wh=126x26 · grp=groupLocation · rel→imgBgLocation
  - Button `btnShare`  · xy=-23,60 wh=48x48 · grp=groupLocation  · ctrl: `BtnKind`[分享按钮]
    - Image `icon`  · data=gearIcon=-----<autogen-end>---- · xy=24,24 wh=48x48 · gear=Icon:BtnKind
  - Group `groupLocation`  · xy=-103,-1 wh=206x109
- Component `infoContainer`  · xy=-433,-216 wh=0x0
- Component `infoContainerFight`  · xy=-433,-115 wh=0x0
- Component `MidContainer`  · xy=-110,-290 wh=0x0
- Component `CenterContainer`  · xy=0,0 wh=0x0
- Graph `n154`  · xy=0,-233 wh=222x30 · grp=groupQuitAttack
- TextField `labelQuitAttack`  · data=text=6063----<autogen-end>---- · xy=-90,-233 wh=90x29 · grp=groupQuitAttack
- TextField `txtQuitAttack`  · xy=90,-233 wh=68x29 · grp=groupQuitAttack
- Group `groupQuitAttack`  · xy=-111,-248 wh=222x30 · gear=Disp:QuitAttack[是]
- Image `n184`  · xy=-97,-259 wh=194x56 · grp=n185
- Image `n183`  · xy=-67,-243 wh=22x24 · grp=n185 · gear=Disp:BuildState[未建造]
- TextField `txtNotBuild`  · data=text=5759----<autogen-end>---- · xy=-41,-251 wh=108x36 · grp=n185 · gear=Disp:BuildState[未建造]
- TextField `txtState`  · data=text=5759----gearText=8,9-text_7284|text_7283-text_5759----<… · text=破败状态 · xy=-54,-252 wh=108x36 · grp=n185 · gear=Disp:BuildState[未生效,加速中],Color:BuildState,Text:BuildState
- Group `n185`  · xy=-97,-259 wh=194x56 · gear=Disp:BuildState[未建造,未生效,加速中],Disp2:NameVisible
- Graph `n205`  · xy=0,-233 wh=222x30 · grp=groupLightTips
- TextField `labelLightTips`  · data=text=6897----<autogen-end>---- · xy=0,-233 wh=216x29 · grp=groupLightTips
- Group `groupLightTips`  · xy=-111,-248 wh=222x30 · grp=groupTravelLight · gear=Disp:TravelLightBelong[其他玩家]
- Graph `n211`  · xy=0,-233 wh=222x30 · grp=groupLightExplore
- TextField `labelLightExplore`  · data=text=2971----<autogen-end>---- · xy=-90,-233 wh=102x29 · grp=groupLightExplore
- TextField `txtLightExplore`  · xy=90,-233 wh=68x29 · grp=groupLightExplore
- Group `groupLightExplore`  · xy=-111,-248 wh=222x30 · grp=groupTravelLight · gear=Disp:TravelLightState[探索中],Disp2:TravelLightBelong
- Group `groupTravelLight`  · xy=-111,-248 wh=222x30
- Component `comTravelBlack`  · xy=-111,-248 wh=222x30 · gear=Disp:TravelBlack[是]  · ctrl: `State`[恢复倒计时,剿灭倒计时]
  - Graph `n67`  · xy=111,15 wh=222x30
  - TextField `labelBlackRun`  · data=text=6939----<autogen-end>---- · xy=21,15 wh=64x29 · gear=Disp:State[剿灭倒计时]
  - TextField `txtBlackRun`  · xy=201,15 wh=68x29 · gear=Disp:State[剿灭倒计时]
  - TextField `txtCanFight`  · xy=111,15 wh=150x29 · gear=Disp:State[恢复倒计时]
- Button `btnMark`  · xy=24,218 wh=46x50 · grp=groupBtnMark · gear=Disp:UnionMark[显示]  · ctrl: `button`[up,down,over,selectedOver] `mark`[未标记,已标记]
  - Image `n0`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记] · rel→btnMark
  - Image `n4`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
- Button `btnMarkSig`  · xy=84,218 wh=46x50 · grp=groupBtnMark · gear=Disp:UnionMark[显示]  · ctrl: `button`[up,down,over,selectedOver] `mark`[未标记,已标记]
  - Image `n0`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记] · rel→btnMarkSig
  - Image `n7`  · xy=-1,1 wh=48x48 · gear=Disp:mark[未标记]
  - Image `n4`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
  - Image `n5`  · xy=-1,1 wh=48x48 · gear=Disp:mark[已标记]
- Group `groupBtnMark`  · xy=1,193 wh=0x0 · rel→,comLocation
- Button `btnShowRes`  · xy=0,111 wh=46x46 · grp=groupBtnBottom · gear=Disp:ShowRes[是]  · ctrl: `button`[up,down,disable] `Show`[未隐藏,已隐藏]
  - Image `n9`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[未隐藏]
  - Image `n10`  · xy=-1,-1 wh=48x48 · gear=Disp:Show[已隐藏]
- Button `btnFunction`  · title=教程 · xy=0,111 wh=46x46 · grp=groupBtnBottom · gear=Disp:Introduction[有] · rel→  · ctrl: `button`[up,down,disable]
  - Image `n8`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-7,-7 wh=46x46 · gear=Disp:button[disable]
  - Image `btn_blue_00`  · data=src=ui/menu/btn_jx.png----<autogen-end>---- · xy=-1,-1 wh=46x46 · gear=Disp:button[up,down]
- Button `btnPersonalMark`  · xy=60,111 wh=46x46 · grp=groupBtnBottom · gear=Disp:PersonalMark[显示]  · ctrl: `button`[up,down] `mark`[未标记,已标记]
  - Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→btnPersonalMark
  - Image `n1`  · xy=-6,-6 wh=58x58 · gear=Disp:mark[已标记]
- Button `btnShare`  · xy=0,111 wh=46x46 · grp=groupBtnBottom · gear=Disp:PosShare[显示]  · ctrl: `button`[up,down] `mark`[未标记,已标记]
  - Image `n0`  · xy=0,0 wh=46x46 · gear=Disp:mark[未标记] · rel→btnShare
  - Image `n1`  · xy=-1,-1 wh=48x48 · gear=Disp:mark[已标记]
- Group `groupBtnBottom`  · xy=-23,88 wh=46x46 · rel→,comLocation
- Component `ContainerCDT`  · xy=0,-232 wh=0x0
- Graph `n245`  · xy=0,-233 wh=222x30 · grp=groupCityProtect
- TextField `labelCityProtect`  · data=text=15225----gearText=8-text_15225-text_8126----<autogen-en… · text=保护中 · xy=-90,-233 wh=64x29 · grp=n272 · gear=Text:CityProtect
- TextField `txtCityProtect`  · xy=82,-233 wh=68x29 · grp=n272
- Group `n272`  · xy=-90,-247 wh=172x29 · grp=groupCityProtect
- Group `groupCityProtect`  · xy=-111,-248 wh=222x30 · gear=Disp:CityProtect[是,未解锁]
- Component `infoNode1`  · xy=0,0 wh=0x0
- Image `n260`  · xy=0,-235 wh=262x26 · grp=groupStele
- TextField `labelStele`  · data=text=7663----<autogen-end>---- · xy=-116,-236 wh=126x29 · grp=groupStele
- TextField `txtStele`  · xy=111,-235 wh=100x29 · grp=groupStele
- Group `groupStele`  · xy=-131,-250 wh=262x30 · gear=Disp:Stele[等待开启]
- Image `n267`  · xy=0,-235 wh=327x33 · grp=groupChampion
- TextField `txtChampionTips`  · text=耀世服·城池旗帜装配中 · xy=0,-235 wh=224x29 · grp=groupChampion
- Group `groupChampion`  · xy=-163,-251 wh=327x33 · gear=Disp:WearChampion[已装配],Disp2:CityProtect

---

## vi/ComBuildInfo  `wm1a1w9zocb`

ctrl: `BuildBelong`[本人,他人] `Defend`[可援防,不可援防] `Des`[无,有] `Prepose`[否,是] `CityLv`[否,是] `CityGate`[否,是] `CitySp`[否,是] `OccupyRecord`[否,是] `SetPoint`[隐藏,显示] `Boss`[无神兽,有神兽未挑战] `SideSoldier`[隐藏,显示] `SideGate`[隐藏,显示] `WaterCity`[否,是] `玄工投石车攻击上限`[隐藏,显示] `classicsCar`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp] `CityReward`[隐藏,显示]
- Image `imgBg1`  · xy=0,0 wh=294x240 · grp=groupPanel · rel→groupInfo
- Component `comCrossbow`  · xy=0,167 wh=294x200 · grp=groupPanel · gear=Disp:CityGate[是]
  - Image `imgBg`  · xy=0,1 wh=294x206
  - Image `n11`  · xy=146,5 wh=2x157
  - Image `n7`  · xy=2,3 wh=24x99 · grp=groupLeft
  - TextField `labelLeft`  · data=text=7863----<autogen-end>---- · xy=0,3 wh=28x89 · grp=groupLeft
  - Component `comCrossbowLeft`  · xy=75,84 wh=140x160 · grp=groupLeft  · ctrl: `State`[未布设,已布设]
    - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
    - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
    - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
  - Group `groupLeft`  · xy=0,3 wh=145x161
  - Image `n9`  · xy=268,3 wh=24x99 · grp=groupRight
  - TextField `labelRight`  · data=text=7864----<autogen-end>---- · xy=266,3 wh=28x89 · grp=groupRight
  - Component `comCrossbowRight`  · xy=219,84 wh=140x160 · grp=groupRight  · ctrl: `State`[未布设,已布设]
    - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
    - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
    - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
  - Group `groupRight`  · xy=149,3 wh=145x161
  - Graph `n15`  · xy=39,182 wh=248x36 · grp=groupAtk
  - Image `n22`  · xy=3,164 wh=36x36 · grp=groupAtk
  - Image `n16`  · xy=6,167 wh=30x30 · grp=groupAtk
  - TextField `labelAtk`  · data=text=7865----<autogen-end>---- · xy=45,182 wh=144x29 · grp=groupAtk
  - TextField `txtAtk`  · xy=277,182 wh=34x29 · grp=groupAtk
  - Group `groupAtk`  · xy=3,164 wh=284x36
- Button `btnRecord`  · data=title=8705----<autogen-end>---- · title=首占排行及占领历史 · xy=0,167 wh=294x36 · grp=groupPanel · gear=Disp:OccupyRecord[是]  · ctrl: `button`[up,down]
  - Image `n7`  · xy=0,-2 wh=294x40 · rel→btnRecord
  - TextField `title`  · data=text=10636----<autogen-end>---- · text=首占排行及占领历史 · xy=147,1 wh=280x32 · rel→btnRecord
- Group `groupPanel`  · xy=0,0 wh=294x240
- Component `comCityLv`  · xy=0,0 wh=294x76 · gear=Disp:CityLv[是]  · ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）,军团营地] `CitySp`[否,是]
  - extGLoader `img`  · data=gearIcon=1,2,3,5,6,7-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk… · icon=1s20zv9fsvlx1w9zo23 · xy=0,0 wh=294x76 · gear=Icon:CityLv
  - Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
  - List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
  - Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
  - Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
  - Image `n15`  · xy=257,6 wh=30x62 · grp=groupMainCity
  - TextField `n16`  · data=text=15230----gearText=3,5,7-text_3375|none|text_15230-text_… · text=主殿 · xy=260,11 wh=24x53 · grp=groupMainCity · gear=Text:CityLv
  - Group `groupMainCity`  · xy=257,6 wh=30x62
  - extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=0,-25 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
  - TextField `n20`  · data=text=8355----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=主殿 · xy=6,-27 wh=44x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
  - Group `groupStateCity`  · xy=0,-27 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]
- Graph `range1`  · xy=0,5 wh=294x70 · grp=groupInfo · gear=Disp:CityLv[是]
- List `listAttr`  → item: `ui://1dyq9ofslwbv1w9znvj`  · xy=7,81 wh=278x110 · grp=groupInfo
- Component `comDes`  · xy=6,197 wh=269x60 · grp=groupInfo · gear=Disp:Des[有] · rel→txtDes
  - Graph `imgDesBg`  · xy=0,0 wh=280x60 · rel→txtDes
  - RichTextField `txtDes`  · xy=2,2 wh=265x56
- Graph `range3`  · xy=0,263 wh=294x0 · grp=groupInfo · gear=Disp:Des[有]
- Component `ComMyTroops`  · xy=0,197 wh=294x38 · grp=groupInfo · gear=Disp:BuildBelong[本人],Disp2:Defend · rel→bgList  · ctrl: `IfYbb`[否,是]
  - Graph `bgList`  · xy=7,0 wh=280x34 · grp=groupMain · gear=Size:IfYbb
  - TextField `labelTroops`  · data=text=7495----<autogen-end>---- · xy=12,16 wh=104x29 · grp=groupMain
  - Image `n87`  · xy=256,16 wh=30x30 · grp=groupMain · rel→txtTroops
  - TextField `txtTroops`  · data=text=3795----<autogen-end>---- · xy=282,16 wh=14x29 · grp=groupMain
  - Image `n69`  · xy=12,32 wh=270x1 · grp=groupYbb
  - TextField `labelYbb`  · data=text=7496----<autogen-end>---- · xy=12,48 wh=104x29 · grp=groupYbb
  - Image `n86`  · xy=216,48 wh=32x32 · grp=groupYbb · rel→txtYbb
  - TextField `txtYbb`  · xy=282,48 wh=54x29 · grp=groupYbb
  - Group `groupYbb`  · xy=12,32 wh=270x32 · grp=groupMain · gear=Disp:IfYbb[是]
  - Group `groupMain`  · xy=7,0 wh=280x65
- Graph `n111`  · xy=147,179 wh=280x36 · grp=groupCarLimit
- TextField `n112`  · data=text=14713----<autogen-end>---- · xy=11,179 wh=164x29 · grp=groupCarLimit
- TextField `txtCarLimit`  · xy=281,179 wh=35x29 · grp=groupCarLimit
- Group `groupCarLimit`  · xy=7,161 wh=280x36 · grp=groupInfo · gear=Disp:classicsCar[显示],Disp2:BuildBelong
- Component `comPrepose`  · xy=0,203 wh=294x65 · grp=groupInfo · gear=Disp:Prepose[是] · rel→groupMain  · ctrl: `Title`[攻占条件,宣战条件,激活条件]
  - Graph `n74`  · xy=7,0 wh=280x65 · rel→groupMain
  - TextField `labelTitle`  · data=text=15074----gearText=1,69-text_7367|text_15074-text_6735--… · text=攻占条件 · xy=11,13 wh=64x29 · grp=groupMain · gear=Text:Title
  - List `listcCondition`  → item: `ui://1s20zv9fi0ye1w9zo75`  · xy=12,31 wh=277x32 · grp=groupMain
  - Group `groupMain`  · xy=11,-1 wh=278x64
- Component `comCitySp`  · xy=9,345 wh=276x64 · grp=groupInfo · gear=Disp:CitySp[是] · rel→listSp
  - List `listSp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=0,0 wh=276x64
- Component `comSetPoint`  · xy=7,161 wh=280x46 · grp=groupInfo · gear=Disp:SetPoint[显示] · rel→n4  · ctrl: `auth`[有权限,没有权限] `point`[否,是]
  - Button `btnSet`  · data=title=12338----gearText=1,0-text_12337|text_12338----<autoge… · title=设为补给点 · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[有权限],Look:point,Text:point  · ctrl: `button`[up,down]
    - Image `n6`  · xy=0,4 wh=280x42
    - TextField `title`  · text=设为补给点 · xy=147,25 wh=92x32
  - Graph `n5`  · xy=0,0 wh=280x6 · grp=n3
  - Graph `n1`  · xy=0,4 wh=280x42 · grp=n3
  - TextField `n2`  · data=text=12259----<autogen-end>---- · xy=140,25 wh=114x32 · grp=n3
  - Group `n3`  · xy=0,0 wh=280x46 · grp=n4 · gear=Disp:auth[没有权限],Disp2:point
  - Group `n4`  · xy=0,0 wh=280x46
- Component `comWaterCity`  · xy=0,415 wh=294x109 · grp=groupInfo · gear=Disp:WaterCity[是] · rel→n74
  - Graph `n74`  · xy=7,0 wh=280x109 · rel→groupMain
  - TextField `labelTitle`  · text=宣战须知 · xy=8,13 wh=44x29 · grp=groupMain
  - extGLoader `imgReach`  · icon=1s20zv9fwihb1w9zobv · xy=24,40 wh=26x26 · grp=groupMain
  - RichTextField `txtDes`  · text=本城池的主殿、城门耐久无法通过投石车拆除，仅可使用部曲拆除 · xy=38,24 wh=250x83 · grp=groupMain
  - Group `groupMain`  · xy=8,-1 wh=280x108
- Group `groupInfo`  · xy=0,5 wh=294x226
- Button `btnBoss`  · icon=1s20zv9fplst1w9zob0 · xy=14,6 wh=62x60 · grp=n107 · gear=Disp:Boss[有神兽未挑战],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fplst1w9zob0 · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `n1`  · data=text=9831----<autogen-end>---- · xy=9,41 wh=44x29
- Button `btnSideSoldier`  · data=title=13231----<autogen-end>---- · title=雄师临关 · icon=1s20zv9fnyqy1w9zoba · xy=14,7 wh=62x60 · grp=n107 · gear=Disp:SideSoldier[显示],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fnyqy1w9zoba · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `title`  · data=text=11118----<autogen-end>---- · text=雄师临关 · xy=9,41 wh=44x29
- Button `btnSideGate`  · icon=1s20zv9fw5xd1w9zobe · xy=14,7 wh=62x60 · grp=n107 · gear=Disp:SideGate[显示],Disp2:CityGate  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=1s20zv9fw5xd1w9zobe · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
  - TextField `title`  · data=text=13175----<autogen-end>---- · xy=-11,41 wh=84x29
- Button `btnCityReward`  · xy=95,6 wh=62x60 · grp=n107 · gear=Disp:CityReward[显示]  · ctrl: `button`[up,down] `RewardState`[未被领取,已被领取]
  - Image `n8`  · xy=0,0 wh=62x60 · gear=Look:RewardState
  - TextField `title`  · data=text=14599----<autogen-end>---- · xy=32,54 wh=84x29 · rel→btnCityReward
- Group `n107`  · xy=14,6 wh=62x60

---

## vi/ComCityLv  `q95s1w9zoc5`

ctrl: `CityLv`[县城（101）,郡城（102）,首府（103）,关隘,小镇（100）,地道,州府（103）] `CitySp`[否,是]
- extGLoader `img`  · data=gearIcon=1,2,3,5,6-ui://1s20zv9fsvlx1w9zo24|ui://1s20zv9fk7a… · icon=1s20zv9fsvlx1w9zo23 · xy=0,0 wh=294x76 · gear=Icon:CityLv
- Graph `n8`  · xy=3,42 wh=120x30 · grp=groupCitySp · rel→listCitySp
- List `listCitySp`  → item: `ui://1s20zv9fs88l1w9zo9a`  · xy=3,42 wh=120x30 · grp=groupCitySp
- Graph `rangeTouch`  · xy=0,40 wh=124x36 · grp=groupCitySp · rel→listCitySp
- Group `groupCitySp`  · xy=0,40 wh=124x36 · gear=Disp:CitySp[是]
- Image `n15`  · xy=192,0 wh=101x30 · grp=groupMainCity
- TextField `n16`  · data=text=8355----gearText=3,5-text_3375|none-text_8355----<autog… · text=主殿 · xy=195,1 wh=96x29 · grp=groupMainCity · gear=Text:CityLv
- Group `groupMainCity`  · xy=192,0 wh=101x30
- extGLoader `n22`  · data=gearIcon=6-ui://1s20zv9fk7aw1w9zobz----<autogen-end>---- · icon=1s20zv9fk7aw1w9zoby · xy=1,0 wh=90x28 · grp=groupStateCity · gear=Icon:CityLv
- TextField `n20`  · data=text=6507----gearText=2,3,5,6-text_6507|text_3375|none|text_… · text=主殿 · xy=1,-2 wh=56x29 · grp=groupStateCity · gear=Color:CityLv,Text:CityLv
- Group `groupStateCity`  · xy=1,-2 wh=90x30 · gear=Disp:CityLv[首府（103）,州府（103）]

---

## vi/ComCrossbow  `n8zi1w9zoc7`

- Image `imgBg`  · xy=0,1 wh=294x206
- Image `n11`  · xy=146,5 wh=2x157
- Component `comCrossbowLeft`  · xy=75,84 wh=140x160 · grp=groupLeft  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Image `n7`  · xy=2,3 wh=24x99 · grp=groupLeft
- TextField `labelLeft`  · data=text=7863----<autogen-end>---- · xy=1,1 wh=98x29 · grp=groupLeft
- Group `groupLeft`  · xy=1,1 wh=144x163
- Component `comCrossbowRight`  · xy=219,84 wh=140x160 · grp=groupRight  · ctrl: `State`[未布设,已布设]
  - Image `imgIcon`  · xy=74,71 wh=433x433 · gear=Disp:State[已布设]
  - Image `n15`  · xy=70,84 wh=388x388 · gear=Disp:State[未布设]
  - TextField `labelNoSet`  · data=text=7853----<autogen-end>---- · xy=70,84 wh=64x29 · gear=Disp:State[未布设]
- Image `n9`  · xy=195,4 wh=24x99 · grp=groupRight
- TextField `labelRight`  · data=text=7864----<autogen-end>---- · xy=196,2 wh=98x29 · grp=groupRight
- Group `groupRight`  · xy=149,2 wh=145x162
- Graph `n15`  · xy=39,182 wh=248x36 · grp=groupAtk
- Image `n22`  · xy=3,164 wh=36x36 · grp=groupAtk
- Image `n16`  · xy=6,167 wh=30x30 · grp=groupAtk
- TextField `labelAtk`  · data=text=7865----<autogen-end>---- · xy=45,182 wh=144x29 · grp=groupAtk
- TextField `txtAtk`  · xy=277,182 wh=34x29 · grp=groupAtk
- Group `groupAtk`  · xy=3,164 wh=284x36

---

## vi/ComPrepose  `wm1a1w9zocc`

ctrl: `Title`[攻占条件,宣战条件,激活条件]
- Graph `n74`  · xy=7,0 wh=280x65 · rel→groupMain
- TextField `labelTitle`  · data=text=15074----gearText=1,69-text_7367|text_15074-text_6735--… · text=攻占条件 · xy=11,13 wh=64x29 · grp=groupMain · gear=Text:Title
- List `listcCondition`  → item: `ui://1s20zv9fi0ye1w9zo75`  · xy=12,31 wh=277x32 · grp=groupMain
- Group `groupMain`  · xy=11,-1 wh=278x64

---

## vi/ComPreposeItem  `wm1a1w9zocd`

ctrl: `Reach`[否,是]
- Image `n84`  · xy=0,0 wh=32x32 · grp=groupMain
- RichTextField `txtDes`  · xy=32,1 wh=245x29 · grp=groupMain · gear=Color:Reach
- extGLoader `imgReach`  · data=gearIcon=0,1-ui://hz0pqm7nl5hrlm8a0h|ui://hz0pqm7nl5hrlm8a0i… · icon=hz0pqm7nl5hrlm8a0h · xy=16,16 wh=30x30 · grp=groupMain · gear=Icon:Reach
- Group `groupMain`  · xy=0,0 wh=277x32

---

