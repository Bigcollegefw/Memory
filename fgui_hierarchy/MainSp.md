# MainSp  `dx2ulg1z`

## Assets

- **Atlas**: ``
- **Image**: `bg_040`, `bg_blcx`, `bg_chatu_gongcheng`, `bg_chatu_heishan`, `bg_jiangli`, `bg_jinxingzhong`, `bg_liucheng_00`, `bg_liucheng_01`, `bg_liucheng_02`, `bg_liucheng_03`, `bg_liucheng_04`, `bg_liucheng_05`, `bg_rwlb_1`, `bg_title2`, `bg_title3`, `bg_title4`, `bg_tsc`, `bg_wu01`, `bg_xian_lianmeng`, `btn_guan`, `btn_guan_di`, `btn_kai`, `btn_qh`, `btn_sq`, `btn_sx`, `btn_zk`, `icon_bingzhongdi1`, `icon_bingzhongdi3`, `icon_blcx`, `icon_bzdi`, `icon_city`, `icon_city1`, `icon_owner`, `icon_shouzhan`, `icon_txt_blcx`, `icon_txt_city`, `icon_txt_ymr`, `icon_txt_zidongchubing`, `icon_txt_zx`, `icon_wu`, `icon_yg`, `icon_you`, `icon_zbxx_0`, `img_dd`, `img_line`, `img_line2`, `img_lmdi`, `img_point1`, `img_point2`, `img_ymr_di`, `zhiliao_di`

---

## BlackMountainRank  `vcqqau26`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害排行] `OurUnionFight`[否,是] `HaveUnion`[否,是] `relation`[进攻方,防守方] `State`[未进行,攻破寨门,剿灭贼兵,击败首领] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `range`  · xy=-99,-124 wh=1523x964
- Graph `mask`  · xy=1280,360 wh=590x720 · rel→
- TextField `labelTitle`  · data=text=8220----<autogen-end>---- · xy=720,64 wh=148x49 · grp=groupName
- Image `imgTitle`  · xy=718,90 wh=528x6 · grp=groupName
- Button `btnGuide`  · data=title=10642----<autogen-end>---- · title=讨伐攻略 · xy=1129,51 wh=118x34 · grp=groupName  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,-1 wh=118x40 · gear=Disp:button[] · rel→btnGuide
  - TextField `title`  · text=讨伐攻略 · xy=4,3 wh=111x27 · rel→btnGuide
- Group `groupName`  · xy=718,39 wh=529x53 · rel→
- Graph `n442`  · xy=720,148 wh=528x34 · grp=groupTitle
- TextField `n443`  · data=text=2007----<autogen-end>---- · xy=796,165 wh=44x29 · grp=groupTitle
- TextField `n475`  · data=text=2455----<autogen-end>---- · xy=944,165 wh=44x29 · grp=groupTitle
- TextField `n519`  · data=text=2455----gearText=1-text_8544-text_2455----<autogen-end>… · text=成员 · xy=1130,165 wh=24x29 · grp=groupTitle · gear=Text:Page
- Group `groupTitle`  · xy=720,148 wh=528x34 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comList`  · xy=720,184 wh=528x430 · grp=groupRank · gear=Disp:RankInfo[是] · rel→
  - Graph `mask`  · xy=0,0 wh=528x430 · rel→comList
  - List `listRank`  → item: `ui://dx2ulg1zaapl15`  · xy=0,0 wh=528x430 · rel→comList
- Group `groupRank`  · xy=720,148 wh=528x466 · gear=Disp:Page[伤害排行,3] · rel→
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=983,650 wh=535x68 · gear=Disp:Page[伤害排行,3] · rel→  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=535x68 · gear=Disp:button[disabled] · rel→btnRefresh
  - Image `btn_blue_00`  · xy=0,0 wh=535x68 · gear=Disp:button[up,down] · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=250,14 wh=32x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Component `comWarn`  · xy=966,343 wh=316x229 · grp=groupWarn  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,112 wh=200x184 · gear=Disp:bg[白底] · rel→comWarn
  - Image `n7`  · xy=158,114 wh=388x388 · gear=Color:bg · rel→comWarn
  - Image `n6`  · xy=158,114 wh=210x210 · gear=Color:bg · rel→comWarn
  - Image `n10`  · xy=158,114 wh=388x388 · rel→comWarn
- Image `n479`  · xy=846,408 wh=244x38 · grp=groupWarn
- TextField `labelNoUnion`  · data=text=7336----<autogen-end>---- · xy=968,427 wh=148x34 · grp=groupWarn
- Group `groupWarn`  · xy=808,228 wh=316x229 · gear=Disp:RankInfo[否],Disp2:Page · rel→
- Button `btnStep`  · data=title=8467----<autogen-end>---- · title=攻伐详情 · xy=720,100 wh=260x42 · grp=groupTab · gear=Size:relation  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=260x42 · gear=Disp:button[up] · rel→btnStep
  - Image `n0`  · xy=0,-1 wh=260x42 · gear=Disp:button[down,2,3] · rel→btnStep
  - TextField `title`  · text=攻伐详情 · xy=94,4 wh=70x32 · gear=Color:button · rel→btnStep
  - Component `comRedPoint`  · xy=255,5 wh=0x0 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=987,100 wh=260x42 · grp=groupTab · gear=Size:relation  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=260x42 · gear=Disp:button[up] · rel→btnKill
  - Image `n0`  · xy=0,-1 wh=260x42 · gear=Disp:button[down,2,3] · rel→btnKill
  - TextField `title`  · text=伤害承伤 · xy=105,4 wh=48x32 · gear=Color:button · rel→btnKill
  - Component `comRedPoint`  · xy=255,5 wh=0x0 · rel→btnKill
- Group `groupTab`  · xy=720,100 wh=527x42 · gear=Disp:OurUnionFight[是] · rel→
- Image `banner`  · xy=716,99 wh=528x80 · grp=groupMain
- TextField `n487`  · data=text=8229----<autogen-end>---- · xy=716,182 wh=100x34 · grp=groupTeam
- Graph `n489`  · xy=715,222 wh=529x35 · grp=groupTarget
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=1131,239 wh=13x32 · grp=groupTarget · gear=XY:area · rel→n492
- TextField `n492`  · data=text=1532----<autogen-end>---- · xy=1157,240 wh=26x32 · grp=groupTarget · gear=XY:area · rel→txtCity
- TextField `txtCity`  · data=text=2126----<autogen-end>---- · xy=1228,240 wh=70x32 · grp=groupTarget
- TextField `n571`  · data=text=8329----<autogen-end>---- · xy=716,225 wh=104x29 · grp=groupTarget
- Group `groupTarget`  · xy=715,222 wh=529x35 · grp=groupTeamInfo
- Group `groupTeamInfo`  · xy=715,222 wh=529x35 · grp=groupTeam
- Image `n513`  · xy=717,216 wh=527x1 · grp=groupTeam
- Group `groupTeam`  · xy=715,182 wh=529x75 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n511`  · data=text=10638----<autogen-end>---- · xy=716,262 wh=100x34 · grp=groupStep
- Image `n514`  · xy=718,300 wh=527x1 · grp=groupStep
- Image `n572`  · xy=715,313 wh=180x26 · grp=groupState · gear=Disp:State[未进行,剿灭贼兵,击败首领]
- Image `n573`  · xy=716,313 wh=180x26 · grp=groupState · gear=Disp:State[攻破寨门]
- Image `n576`  · xy=1069,313 wh=180x26 · grp=groupState · gear=Disp:State[未进行,攻破寨门,剿灭贼兵]
- Image `n574`  · xy=892,313 wh=182x26 · grp=groupState · gear=Disp:State[未进行,攻破寨门,击败首领]
- Image `n575`  · xy=892,313 wh=182x26 · grp=groupState · gear=Disp:State[剿灭贼兵]
- Image `n577`  · xy=1069,313 wh=180x26 · grp=groupState · gear=Disp:State[击败首领]
- TextField `n532`  · data=text=10643----<autogen-end>---- · xy=760,310 wh=84x29 · grp=groupState · gear=Color:State
- TextField `n534`  · data=text=10644----<autogen-end>---- · xy=943,311 wh=84x29 · grp=groupState · gear=Color:State
- TextField `n536`  · data=text=8226----<autogen-end>---- · xy=1119,309 wh=84x29 · grp=groupState · gear=Color:State
- Group `groupState`  · xy=715,309 wh=534x31 · grp=groupStep
- Group `groupStep`  · xy=715,262 wh=534x78 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n539`  · data=text=10645----<autogen-end>---- · xy=716,349 wh=100x34 · grp=groupDetail
- Image `n540`  · xy=718,390 wh=527x1 · grp=groupDetail
- Graph `n541`  · xy=717,400 wh=529x35 · grp=groupDetail
- Graph `n542`  · xy=717,438 wh=529x35 · grp=groupDetail
- TextField `n543`  · data=text=8184----gearText=0,1,2,3-text_8184|text_8184|text_12192… · text=讨伐期限： · xy=719,403 wh=108x29 · grp=groupDetail · gear=Text:State
- TextField `n544`  · data=text=10640----<autogen-end>---- · xy=718,440 wh=145x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=1032,439 wh=131x29 · grp=groupDetail
- TextField `txtScount`  · xy=1148,440 wh=94x29 · grp=groupDetail
- TextField `txtTime`  · xy=1158,402 wh=82x29 · grp=groupDetail · gear=Disp:State[未进行,攻破寨门,剿灭贼兵,击败首领],Color:State
- Group `groupDetail`  · xy=716,349 wh=530x124 · grp=groupMain
- TextField `n564`  · data=text=10626----<autogen-end>---- · xy=894,615 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[否]
- Image `n555`  · xy=808,590 wh=350x1 · grp=groupUnion
- Graph `n556`  · xy=910,576 wh=148x28 · grp=groupUnion
- TextField `n557`  · data=text=10646----<autogen-end>---- · xy=918,576 wh=133x30 · grp=groupUnion
- List `ListLianMeng`  → item: `ui://dx2ulg1zvcqqau25`  · xy=816,610 wh=337x39 · grp=groupUnion
- Group `groupUnion`  · xy=808,576 wh=350x73 · grp=groupMain · gear=Disp:State[攻破寨门,剿灭贼兵,击败首领]
- Image `n578`  · xy=717,595 wh=528x33 · grp=btnFirstReward
- Graph `touchArea`  · xy=717,595 wh=528x33 · grp=btnFirstReward
- TextField `reward`  · data=text=10647----<autogen-end>---- · xy=878,594 wh=256x34 · grp=btnFirstReward
- Image `n567`  · xy=870,611 wh=35x27 · grp=btnFirstReward
- Group `btnFirstReward`  · xy=717,594 wh=528x34 · grp=groupMain · gear=Disp:State[未进行,攻破寨门,剿灭贼兵,击败首领],Disp2:HaveUnion
- Group `groupMain`  · xy=715,99 wh=534x550 · gear=Disp:Page[打城流程],XY:OurUnionFight · rel→
- Image `n522`  · xy=1014,7 wh=233x41 · grp=groupCarnum
- Graph `clickRange`  · xy=1032,11 wh=215x31 · grp=groupCarnum
- TextField `n524`  · data=text=6604----<autogen-end>---- · xy=1066,27 wh=148x32 · grp=n581
- TextField `txtCarCnt`  · data=text=3793----<autogen-end>---- · xy=1229,27 wh=15x32 · grp=n581
- Group `n581`  · xy=1066,11 wh=163x32 · grp=groupCarnum
- Group `groupCarnum`  · xy=1014,7 wh=233x41 · gear=Disp:HaveUnion[是] · rel→

---

## ButtonJiantou  `iizul`

ctrl: `button`[up,down]
- Image `n6`  · xy=12,13 wh=32x32
- Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
- Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]

---

## ButtonJump  `vcqqau23`

ctrl: `button`[up,down,disable]
- Image `n9`  · xy=0,0 wh=10x15 · rel→

---

## ButtonKaiguan  `kh1gu1k`

ctrl: `OnOff`[未选中,已选中] `button`[,]
- Image `n3`  · xy=97,4 wh=120x30
- Image `n0`  · xy=141,5 wh=74x28 · gear=Disp:OnOff[已选中]
- Image `n1`  · xy=99,5 wh=74x28 · gear=Disp:OnOff[未选中]
- TextField `Des`  · data=text=8340----gearText=1-text_8339-text_8340----<autogen-end>… · text=关 · xy=122,5 wh=24x29 · gear=XY:OnOff,Color:OnOff,Text:OnOff
- TextField `title`  · data=text=8326----<autogen-end>---- · xy=42,19 wh=84x29

---

## ButtonListTab  `aapl14`

ctrl: `button`[up,down,reverse]
- TextField `title`  · data=text=1306----<autogen-end>---- · xy=40,18 wh=44x29 · rel→
- Image `icon_01`  · xy=64,14 wh=16x10 · gear=Disp:button[up,reverse] · rel→title
- Image `icon_02`  · xy=64,14 wh=16x10 · gear=Disp:button[down] · rel→title

---

## ButtonRank  `iizup`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=dx2ulg1ziizuq · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]

---

## ButtonRankTitle  `aapl16`

ctrl: `button`[up,down,over,selectedOver]
- Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
- extGLoader `icon`  · icon=dx2ulg1z8ciuau2o · xy=22,16 wh=25x26 · grp=groupTitle
- TextField `title`  · data=text=8358----<autogen-end>---- · xy=38,1 wh=111x29 · grp=groupTitle
- Group `groupTitle`  · xy=0,0 wh=158x32

---

## ButtonRankTitle01  `kazrau1x`

ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n1`  · xy=0,0 wh=170x32 · grp=groupTitle · gear=Size:area
- extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
- TextField `title`  · data=text=8358----<autogen-end>---- · xy=38,1 wh=84x29 · grp=groupTitle
- Group `groupTitle`  · xy=0,0 wh=216x32

---

## ButtonRefresh  `ui4ir`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,4 wh=244x29 · rel→
- TextField `title`  · xy=117,2 wh=10x32 · rel→

---

## ButtonSoldier  `si8xi`

ctrl: `NoTroops`[否,是] `button`[up,down]
- Image `n7`  · xy=0,0 wh=56x84 · gear=Look:NoTroops
- Image `n8`  · xy=0,0 wh=56x84 · gear=Disp:button[down],Disp2:NoTroops
- Image `n10`  · xy=28,31 wh=48x48 · gear=Look:NoTroops
- Label `comSoldierIcon`  · xy=28,31 wh=26x26  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `n13`  · data=text=3797----<autogen-end>---- · xy=28,63 wh=14x29 · gear=Color:NoTroops

---

## ButtonTab  `si8xe`

ctrl: `button`[up,down]
- Image `n4`  · xy=0,0 wh=92x44 · gear=Disp:button[down] · rel→
- Image `n5`  · xy=0,0 wh=92x44 · gear=Disp:button[up,2,3] · rel→
- TextField `title`  · data=text=1581----<autogen-end>---- · xy=46,22 wh=82x29 · rel→

---

## CityRank  `aapl13`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害排行,拆迁排行] `OurUnionFight`[否,是] `HaveUnion`[否,是] `relation`[进攻方,防守方] `FirstReward`[有,无] `State`[未进行,联盟宣战,攻破城门,占领主殿] `Condition`[未满足,已满足]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `mask`  · xy=1280,360 wh=590x720 · rel→
- TextField `labelTitle`  · data=text=8470----<autogen-end>---- · xy=720,64 wh=148x49 · grp=groupName
- Image `imgTitle`  · xy=718,90 wh=528x6 · grp=groupName
- Button `btnGuide`  · data=title=10635----<autogen-end>---- · title=攻城攻略 · xy=1129,51 wh=118x34 · grp=groupName  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,-1 wh=118x40 · gear=Disp:button[] · rel→btnGuide
  - TextField `title`  · text=攻城攻略 · xy=4,3 wh=111x27 · rel→btnGuide
- Group `groupName`  · xy=718,39 wh=529x53 · rel→
- Graph `n442`  · xy=720,148 wh=528x34 · grp=groupTitle
- TextField `n443`  · data=text=2007----<autogen-end>---- · xy=796,165 wh=44x29 · grp=groupTitle
- TextField `n475`  · data=text=2455----<autogen-end>---- · xy=944,165 wh=44x29 · grp=groupTitle
- TextField `n519`  · data=text=2455----gearText=1,2-text_9296|text_13745-text_2455----… · text=成员 · xy=1130,165 wh=24x29 · grp=groupTitle · gear=Text:Page
- Group `groupTitle`  · xy=720,148 wh=528x34 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comList`  · xy=720,184 wh=528x430 · grp=groupRank · gear=Disp:RankInfo[是] · rel→
  - Graph `mask`  · xy=0,0 wh=528x430 · rel→comList
  - List `listRank`  → item: `ui://dx2ulg1zaapl15`  · xy=0,0 wh=528x430 · rel→comList
- Group `groupRank`  · xy=720,148 wh=528x466 · gear=Disp:Page[伤害排行,拆迁排行] · rel→
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=983,650 wh=535x68 · gear=Disp:Page[伤害排行,拆迁排行] · rel→  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=535x68 · gear=Disp:button[disabled] · rel→btnRefresh
  - Image `btn_blue_00`  · xy=0,0 wh=535x68 · gear=Disp:button[up,down] · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=250,14 wh=32x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Component `comWarn`  · xy=966,343 wh=316x229 · grp=groupWarn  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,112 wh=200x184 · gear=Disp:bg[白底] · rel→comWarn
  - Image `n7`  · xy=158,114 wh=388x388 · gear=Color:bg · rel→comWarn
  - Image `n6`  · xy=158,114 wh=210x210 · gear=Color:bg · rel→comWarn
  - Image `n10`  · xy=158,114 wh=388x388 · rel→comWarn
- Image `n479`  · xy=846,408 wh=244x38 · grp=groupWarn · rel→labelNoUnion
- TextField `labelNoUnion`  · data=text=7336----<autogen-end>---- · xy=968,427 wh=148x34 · grp=groupWarn
- Group `groupWarn`  · xy=808,228 wh=316x229 · gear=Disp:RankInfo[否],Disp2:Page · rel→
- Button `btnStep`  · data=title=8467----<autogen-end>---- · title=攻伐详情 · xy=721,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnStep
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnStep
  - TextField `title`  · text=攻伐详情 · xy=51,4 wh=70x32 · gear=Color:button · rel→btnStep
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=898,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnKill
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnKill
  - TextField `title`  · text=伤害承伤 · xy=62,4 wh=48x32 · gear=Color:button · rel→btnKill
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnKill
- Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=1075,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnChaiqian
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnChaiqian
  - TextField `title`  · text=部曲攻城 · xy=40,4 wh=92x32 · gear=Color:button · rel→btnChaiqian
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnChaiqian
- Group `groupTab`  · xy=721,100 wh=527x42 · gear=Disp:OurUnionFight[是] · rel→
- Image `banner`  · xy=715,99 wh=528x80 · grp=groupMain
- TextField `n487`  · data=text=10637----<autogen-end>---- · xy=717,182 wh=100x34 · grp=groupTeam
- Graph `n489`  · xy=752,223 wh=493x35 · grp=groupTarget
- Image `n488`  · xy=735,240 wh=35x36 · grp=groupTarget
- Image `n493`  · xy=723,228 wh=24x24 · grp=groupTarget
- TextField `n490`  · xy=1071,242 wh=43x32 · grp=groupTarget · rel→txtLv
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=1132,242 wh=13x32 · grp=groupTarget · rel→n492
- TextField `n492`  · data=text=1532----<autogen-end>---- · xy=1161,242 wh=26x32 · grp=groupTarget · rel→txtCity
- TextField `txtCity`  · data=text=1380----<autogen-end>---- · xy=1223,242 wh=48x32 · grp=groupTarget
- Button `btnJump`  · xy=1226,228 wh=16x29 · grp=groupTarget  · ctrl: `button`[up,down,disable]
  - Image `n9`  · xy=6,7 wh=10x15 · rel→btnJump
- Group `groupTarget`  · xy=717,222 wh=527x36 · grp=groupTeamInfo
- Group `groupTeamInfo`  · xy=717,222 wh=527x36 · grp=groupTeam
- Image `n513`  · xy=718,216 wh=527x1 · grp=groupTeam
- TextField `n570`  · data=text=12195----<autogen-end>---- · xy=755,225 wh=104x29 · grp=groupTeam
- Group `groupTeam`  · xy=717,182 wh=528x76 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n511`  · data=text=10638----<autogen-end>---- · xy=717,262 wh=100x34 · grp=groupStep
- Image `n514`  · xy=719,300 wh=527x1 · grp=groupStep
- Image `n571`  · xy=718,311 wh=180x26 · grp=groupState · gear=Disp:State[未进行,攻破城门,占领主殿]
- Image `n572`  · xy=718,311 wh=180x26 · grp=groupState · gear=Disp:State[联盟宣战]
- Image `n574`  · xy=894,311 wh=181x26 · grp=groupState · gear=Disp:State[攻破城门]
- Image `n573`  · xy=894,311 wh=181x26 · grp=groupState · gear=Disp:State[未进行,联盟宣战,占领主殿]
- Image `n576`  · xy=1069,311 wh=180x26 · grp=groupState · gear=Disp:State[占领主殿]
- Image `n575`  · xy=1069,311 wh=180x26 · grp=groupState · gear=Disp:State[未进行,联盟宣战,攻破城门]
- TextField `n532`  · data=text=10639----<autogen-end>---- · xy=761,308 wh=84x29 · grp=groupState · gear=Color:State
- TextField `n534`  · data=text=8464----<autogen-end>---- · xy=943,308 wh=84x29 · grp=groupState · gear=Color:State
- TextField `n536`  · data=text=8465----<autogen-end>---- · xy=1122,309 wh=84x29 · grp=groupState · gear=Color:State
- Group `groupState`  · xy=718,308 wh=531x30 · grp=groupStep
- Group `groupStep`  · xy=717,262 wh=532x76 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n539`  · data=text=10636----<autogen-end>---- · xy=717,349 wh=100x34 · grp=groupDetail
- Image `n540`  · xy=719,390 wh=527x1 · grp=groupDetail
- Graph `n541`  · xy=718,400 wh=529x35 · grp=groupDetail
- Graph `n542`  · xy=718,438 wh=529x35 · grp=groupDetail
- TextField `n543`  · data=text=10623----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=719,402 wh=64x29 · grp=groupDetail · gear=Text:State
- TextField `n544`  · data=text=10640----<autogen-end>---- · xy=719,439 wh=144x29 · grp=groupDetail
- TextField `txtCondition`  · data=text=8874----gearText=1-text_10625-text_8874----<autogen-end… · text=未满足 · xy=1180,403 wh=24x29 · grp=groupDetail · gear=Disp:State[未进行],Color:Condition,Text:Condition
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=1033,440 wh=131x29 · grp=groupDetail
- TextField `txtScount`  · xy=1150,440 wh=94x29 · grp=groupDetail
- TextField `txtTime`  · xy=1162,403 wh=82x29 · grp=groupDetail · gear=Disp:State[联盟宣战,攻破城门,占领主殿],Color:State
- Graph `n550`  · xy=718,475 wh=529x35 · grp=groupDetail
- TextField `n551`  · data=text=10641----<autogen-end>---- · xy=719,476 wh=124x29 · grp=groupDetail
- TextField `txtShouJunlv`  · data=text=12194----<autogen-end>---- · xy=995,478 wh=131x29 · grp=groupDetail
- TextField `txtShouJunCount`  · xy=1103,478 wh=125x29 · grp=groupDetail
- Button `btnJump1`  · xy=1227,479 wh=16x29 · grp=groupDetail  · ctrl: `button`[up,down,disable]
  - Image `n9`  · xy=6,7 wh=10x15 · rel→btnJump1
- Group `groupDetail`  · xy=717,349 wh=530x161 · grp=groupMain
- TextField `n564`  · data=text=10626----<autogen-end>---- · xy=895,604 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[否],Disp2:State
- TextField `n557`  · data=text=10646----<autogen-end>---- · xy=919,565 wh=133x30 · grp=groupUnion
- List `ListLianMeng`  → item: `ui://dx2ulg1zvcqqau25`  · xy=817,599 wh=337x39 · grp=groupUnion
- Image `n577`  · xy=728,578 wh=188x8 · grp=groupUnion
- Image `n578`  · xy=1055,578 wh=188x8 · grp=groupUnion
- Group `groupUnion`  · xy=728,565 wh=515x73 · grp=groupMain · gear=Disp:State[联盟宣战,攻破城门,占领主殿]
- Image `n579`  · xy=720,595 wh=528x34 · grp=btnFirstReward · gear=Disp:FirstReward[有,无],Look:FirstReward
- Graph `touchArea`  · xy=720,595 wh=528x33 · grp=btnFirstReward
- TextField `reward`  · data=text=4060----<autogen-end>---- · xy=945,595 wh=125x34 · grp=btnFirstReward · gear=Color:FirstReward
- Image `n567`  · xy=935,612 wh=35x27 · grp=btnFirstReward · gear=Color:FirstReward
- Group `btnFirstReward`  · xy=720,595 wh=528x34 · grp=groupMain · gear=Disp:State[未进行],Disp2:HaveUnion
- Group `groupMain`  · xy=715,99 wh=534x539 · gear=Disp:Page[打城流程],XY:OurUnionFight · rel→
- Image `n522`  · xy=1014,7 wh=233x41 · grp=groupCarnum
- TextField `n524`  · data=text=6604----<autogen-end>---- · xy=1071,27 wh=136x32 · grp=groupCarnum
- TextField `txtCarCnt`  · data=text=3793----<autogen-end>---- · xy=1221,27 wh=15x32 · grp=groupCarnum
- Graph `clickRange`  · xy=1032,11 wh=215x31 · grp=groupCarnum
- Group `groupCarnum`  · xy=1014,7 wh=233x41 · gear=Disp:HaveUnion[是] · rel→

---

## ComAct1015  `xcbcau1w`

ctrl: `state`[未开启,已开启] `hasNext`[无,有] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x232 · rel→n116
- Button `btnTitle`  · data=title=9838----<autogen-end>---- · title=兵临城下 · icon=dx2ulg1zkazrau21 · xy=3,4 wh=170x32  · ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n1`  · xy=0,0 wh=170x32 · grp=groupTitle · gear=Size:area
  - extGLoader `icon`  · icon=dx2ulg1zkazrau21 · xy=22,16 wh=26x24 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=兵临城下 · xy=38,1 wh=64x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=216x32
- Image `n99`  · xy=120,0 wh=50x50 · gear=XY:area
- TextField `n92`  · data=text=9132----<autogen-end>---- · xy=5,38 wh=92x32
- TextField `n94`  · data=text=9414----<autogen-end>---- · xy=6,107 wh=92x32
- Graph `n102`  · xy=6,72 wh=237x26
- TextField `n93`  · data=text=10041----<autogen-end>---- · xy=11,70 wh=225x29
- Graph `n104`  · xy=6,141 wh=238x26 · grp=n114
- TextField `txtNext`  · data=text=10121----<autogen-end>---- · xy=13,139 wh=124x29 · grp=n114
- TextField `txtNextTime`  · text=00:00:00 · xy=240,154 wh=78x29 · grp=n114
- Group `n114`  · xy=6,139 wh=238x29 · grp=n116 · gear=Disp:hasNext[有]
- Graph `n105`  · xy=5,140 wh=238x26 · grp=n108
- TextField `txtTime`  · text=00:00:00 · xy=240,153 wh=78x29 · grp=n108
- TextField `txtTimeDesc`  · data=text=10043----gearText=0,1-text_10043|text_10043----<autogen… · text=挑战剩余时间 · xy=11,139 wh=124x29 · grp=n108 · gear=Text:state
- Group `n108`  · xy=5,139 wh=238x29 · grp=n116
- Graph `n109`  · xy=5,169 wh=238x26 · grp=n112
- TextField `txtSoldier`  · text=12 · xy=239,182 wh=22x29 · grp=n112
- TextField `txtSoldierDesc`  · data=text=10044----<autogen-end>---- · xy=11,168 wh=84x29 · grp=n112
- Group `n112`  · xy=5,168 wh=238x29 · grp=n116
- Graph `n103`  · xy=5,199 wh=238x26 · grp=n113
- TextField `txtMyPoints`  · data=text=7641----<autogen-end>---- · xy=12,197 wh=84x29 · grp=n113
- TextField `txtMyPointsNum`  · text=99999 · xy=239,212 wh=54x29 · grp=n113
- Group `n113`  · xy=5,197 wh=238x29 · grp=n116
- Group `n116`  · xy=5,139 wh=238x87

---

## ComBlackMountain  `si8x0`

ctrl: `StartFight`[否,是] `Page`[讨伐流程,排行详情] `TaskState`[未接壤,破寨门,讨群贼,伐首领] `HaveUnion`[无联盟,有联盟] `ShowBottom`[讨伐奖励,联盟信息,排行页签] `RankInfo`[无,有]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x282 · rel→
- Image `n155`  · xy=0,-2 wh=250x287 · gear=Disp:TaskState[破寨门,讨群贼,伐首领]
- Button `btnTitle`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · icon=dx2ulg1zsi8xd · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=共讨黑山 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n49`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n109`  · xy=11,79 wh=10x10 · grp=n46
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=24,83 wh=13x32 · grp=n46
- TextField `n45`  · data=text=1532----<autogen-end>---- · xy=41,83 wh=26x32 · grp=n46
- TextField `n51`  · data=text=8330----<autogen-end>---- · xy=108,83 wh=114x32 · grp=n46
- Group `n46`  · xy=11,67 wh=154x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n110`  · data=text=10627----<autogen-end>---- · xy=2,101 wh=104x29 · grp=groupState
- Image `n150`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,讨群贼,伐首领]
- Image `n149`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[破寨门]
- Image `n153`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,讨群贼]
- Image `n154`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[伐首领]
- Image `n152`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[讨群贼]
- Image `n151`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,伐首领]
- TextField `n112`  · data=text=10628----<autogen-end>---- · xy=12,126 wh=64x29 · grp=groupState · gear=Color:TaskState
- TextField `n114`  · data=text=10629----<autogen-end>---- · xy=95,127 wh=64x29 · grp=groupState · gear=Color:TaskState
- TextField `n116`  · data=text=10630----<autogen-end>---- · xy=176,127 wh=64x29 · grp=groupState · gear=Color:TaskState
- Group `groupState`  · xy=2,101 wh=249x55 · grp=groupMain
- TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,154 wh=104x29 · grp=groupDetail
- Graph `n56`  · xy=1,181 wh=247x30 · grp=groupTime
- TextField `n55`  · data=text=12192----gearText=2,3-text_12192|text_12192-text_8184--… · text=讨伐期限： · xy=3,183 wh=104x29 · grp=groupTime · gear=Text:TaskState
- TextField `txtTime`  · xy=172,182 wh=72x29 · grp=groupTime · gear=Color:TaskState
- Group `groupTime`  · xy=1,181 wh=247x31 · grp=groupDetail
- Graph `n120`  · xy=1,212 wh=247x28 · grp=groupDetail
- TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,211 wh=104x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=125,212 wh=64x29 · grp=groupDetail · rel→txtScount
- TextField `txtScount`  · xy=190,212 wh=54x29 · grp=groupDetail
- Group `groupDetail`  · xy=1,154 wh=247x87 · grp=groupMain
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnReward
- Image `n128`  · xy=3,256 wh=244x24 · grp=btnReward
- TextField `reward`  · data=text=7290----<autogen-end>---- · xy=105,254 wh=76x26 · grp=btnReward
- Image `n130`  · xy=85,268 wh=23x18 · grp=btnReward
- Group `btnReward`  · xy=3,254 wh=244x26 · grp=groupMain · gear=Disp:HaveUnion[有联盟],Disp2:ShowBottom
- Component `comLianMeng`  · xy=16,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[破寨门,讨群贼,伐首领],Disp2:ShowBottom  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟讨伐 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n133`  · data=text=10626----<autogen-end>---- · xy=33,249 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[无联盟]
- Group `groupMain`  · xy=1,38 wh=250x242 · gear=Disp:Page[讨伐流程]
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,38 wh=244x149 · grp=groupInfo
- Graph `n139`  · xy=3,189 wh=244x26 · grp=groupInfo
- Image `n140`  · xy=125,187 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,202 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,202 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,202 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,38 wh=244x178 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Component `comNoInfo`  · xy=125,110 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,181 wh=124x29 · grp=groupNoInfo
- Image `n147`  · xy=24,162 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-35 wh=316x290 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Button `btnStep`  · data=title=10634----<autogen-end>---- · title=基础信息 · xy=3,244 wh=121x34 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x34 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=121x34 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=基础信息 · xy=60,17 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=126,244 wh=121x33 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x33 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=121x33 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=60,16 wh=82x29 · rel→btnKill
- Group `groupBtn`  · xy=3,244 wh=244x34 · gear=Disp:TaskState[讨群贼,伐首领],Disp2:ShowBottom · rel→

---

## ComCityRank  `n5ggk`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害承伤排行,拆迁排行] `TaskState`[未占领,已宣战,破城门,打主殿] `relation`[是,否] `FirstReward`[有,无] `Condition`[未满足,已满足] `Union`[无联盟,有联盟] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x287 · rel→
- Image `n145`  · xy=0,0 wh=250x287 · gear=Disp:TaskState[已宣战,破城门,打主殿],Size:area
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,40 wh=244x163 · grp=groupInfo
- Graph `n83`  · xy=3,206 wh=244x26 · grp=groupInfo
- Image `n76`  · xy=125,203 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,218 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,218 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,218 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,40 wh=244x192 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comNoInfo`  · xy=125,109 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,180 wh=124x29 · grp=groupNoInfo
- Image `n84`  · xy=24,161 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-36 wh=316x290 · grp=groupRank · gear=Disp:RankInfo[否]
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=125,250 wh=244x40 · grp=groupRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,4 wh=244x29 · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=117,2 wh=10x32 · rel→btnRefresh
- Group `groupRank`  · xy=-33,-36 wh=316x306 · gear=Disp:Page[伤害承伤排行,2,拆迁排行]
- Button `btnTitle`  · data=title=8470----<autogen-end>---- · title=攻城略地 · icon=dx2ulg1zwexcu1c · xy=3,4 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zwexcu1c · xy=22,16 wh=38x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=攻城略地 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n92`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n93`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n99`  · xy=12,78 wh=10x10 · grp=groupTarget
- TextField `txtJian`  · xy=147,83 wh=47x32 · grp=groupTarget · rel→n96
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=17,83 wh=13x32 · grp=n97
- TextField `n95`  · data=text=1532----<autogen-end>---- · xy=30,83 wh=26x32 · grp=n97 · rel→txtLv
- TextField `n96`  · data=text=1380----<autogen-end>---- · xy=75,83 wh=48x32 · grp=n97 · gear=XY:area · rel→n95
- Group `n97`  · xy=17,67 wh=94x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n101`  · data=text=10618----<autogen-end>---- · xy=2,98 wh=104x29 · grp=groupState
- Image `n137`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,破城门,打主殿],Size:area
- Image `n138`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[已宣战],Size:area
- Image `n141`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,打主殿],Size:area
- Image `n140`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[破城门],Size:area
- Image `n143`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[打主殿],Size:area
- Image `n142`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,破城门],Size:area
- TextField `n106`  · data=text=10619----<autogen-end>---- · text=盟宣战 · xy=9,124 wh=64x49 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- TextField `n107`  · data=text=10620----<autogen-end>---- · text=破城门 · xy=96,124 wh=65x29 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- TextField `n108`  · data=text=10621----<autogen-end>---- · text=攻主殿 · xy=180,124 wh=64x54 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- Group `groupState`  · xy=1,98 wh=249x78 · grp=groupMain
- TextField `n109`  · data=text=10622----<autogen-end>---- · xy=4,151 wh=104x29 · grp=groupDetail
- Graph `n110`  · xy=2,178 wh=246x28 · grp=groupDetail
- Graph `n116`  · xy=2,207 wh=246x28 · grp=groupDetail
- TextField `n117`  · data=text=12193----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=5,177 wh=64x29 · grp=groupDetail · gear=Text:TaskState
- TextField `n118`  · data=text=10624----<autogen-end>---- · xy=6,206 wh=104x29 · grp=groupDetail
- TextField `txtCondition`  · data=text=8874----gearText=0-text_8874-text_10625----<autogen-end… · text=未满足 · xy=178,177 wh=71x29 · grp=groupDetail · gear=Disp:TaskState[未占领,4],Color:Condition,Text:Condition
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=111,206 wh=68x29 · grp=groupDetail
- TextField `txtScount`  · xy=176,206 wh=68x29 · grp=groupDetail
- TextField `txtTime`  · xy=146,177 wh=98x29 · grp=groupDetail · gear=Disp:TaskState[已宣战,破城门,打主殿],Color:TaskState
- Group `groupDetail`  · xy=2,151 wh=247x84 · grp=groupMain · gear=XY:area
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnFirstReward
- Image `n144`  · xy=3,256 wh=243x28 · grp=btnFirstReward · gear=Look:FirstReward
- TextField `reward`  · data=text=4060----<autogen-end>---- · xy=105,255 wh=76x26 · grp=btnFirstReward · gear=XY:area,Color:FirstReward
- Image `n122`  · xy=85,269 wh=23x18 · grp=btnFirstReward · gear=XY:area,Color:FirstReward
- Group `btnFirstReward`  · xy=3,255 wh=244x29 · grp=groupMain · gear=Disp:TaskState[未占领,4],Disp2:Union
- Image `n147`  · xy=3,247 wh=244x30 · grp=groupMain · gear=Disp:TaskState[已宣战],XY:area
- Component `comLianMeng`  · xy=13,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[已宣战,破城门,打主殿],XY:area  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟宣战 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n135`  · data=text=10626----<autogen-end>---- · xy=35,247 wh=175x28 · grp=groupMain · gear=Disp:Union[无联盟],XY:area,Disp2:TaskState
- Group `groupMain`  · xy=1,38 wh=249x247 · gear=Disp:Page[打城流程]
- Button `btnStep`  · data=title=9634----<autogen-end>---- · title=攻城进度 · xy=3,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=攻城进度 · xy=40,21 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=85,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=40,21 wh=82x29 · rel→btnKill
- Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=167,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnChaiqian
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnChaiqian
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=部曲攻城 · xy=40,21 wh=82x29 · rel→btnChaiqian
- Group `groupBtn`  · xy=3,240 wh=244x42 · gear=Disp:TaskState[破城门,打主殿],XY:area · rel→

---

## ComCityRankList  `xwgi1b`

- Graph `mask`  · xy=0,0 wh=528x474 · rel→
- List `listRank`  → item: `ui://dx2ulg1zaapl15`  · xy=0,0 wh=528x474 · rel→

---

## ComCityStep  `mnleu1d`

ctrl: `Now`[否,是] `Tips`[否,是]
trans: `t0`
- Graph `line1`  · xy=15,0 wh=2x28
- Graph `line2`  · xy=15,33 wh=2x124 · rel→groupInfo
- extGLoader `imgBg1`  · data=gearIcon=1,0-ui://dx2ulg1zf908u1g|ui://dx2ulg1zf908u1f----<a… · icon=dx2ulg1zf908u1g · xy=16,20 wh=26x26 · gear=Icon:Now
- TextField `label1`  · data=text=3794----<autogen-end>---- · xy=16,5 wh=14x29 · gear=Color:Now
- TextField `txtTitle`  · data=text=8465----<autogen-end>---- · xy=30,5 wh=84x29 · gear=Color:Now
- RichTextField `txtDes`  · data=text=12196----<autogen-end>---- · xy=30,32 wh=202x66 · grp=groupInfo · gear=Color:Now
- List `listTips`  → item: `ui://dx2ulg1zgj92u1p`  · xy=30,101 wh=202x48 · grp=groupInfo · gear=Disp:Tips[是]
- Group `groupInfo`  · xy=30,32 wh=202x117
- Image `n99`  · xy=30,152 wh=202x2 · rel→groupInfo

---

## ComCityStep2  `je5nu1e`

ctrl: `Now`[否,是] `Tips`[无,有]
trans: `t0`
- Graph `line1`  · xy=20,0 wh=2x23
- Graph `line2`  · xy=20,32 wh=2x146 · rel→groupInfo
- extGLoader `imgBg1`  · data=gearIcon=1,0-ui://dx2ulg1zf908u1g|ui://dx2ulg1zf908u1f----<a… · icon=dx2ulg1zf908u1g · xy=21,20 wh=26x26 · gear=Icon:Now
- Image `n105`  · xy=40,8 wh=472x23 · gear=Disp:Now[否]
- Image `n101`  · xy=40,8 wh=472x23 · gear=Disp:Now[是]
- TextField `label1`  · data=text=3794----<autogen-end>---- · xy=14,5 wh=14x29 · gear=Color:Now
- TextField `txtTitle`  · data=text=8465----<autogen-end>---- · xy=40,19 wh=84x29 · gear=Color:Now
- TextField `txtTitle2`  · data=text=12197----<autogen-end>---- · xy=508,19 wh=204x29 · gear=Color:Now
- RichTextField `txtDes`  · data=text=12196----<autogen-end>---- · xy=40,36 wh=470x56 · grp=groupInfo · gear=Color:Now
- List `listTips`  → item: `ui://dx2ulg1zgj92u1q`  · xy=40,97 wh=470x59 · grp=groupInfo · gear=Disp:Tips[有]
- Group `groupInfo`  · xy=40,36 wh=470x120

---

## ComJungleCamp  `hc1xau2m`

ctrl: `CmapState`[Freshing,Idle,Fighting,Locked,Cleaned,ProNotAppear]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x255 · rel→
- Image `n155`  · xy=0,-2 wh=250x257
- Button `btnTitle`  · data=title=11128----<autogen-end>---- · title=肃清四境 · icon=dx2ulg1z8ciuau2o · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1z8ciuau2o · xy=22,16 wh=25x26 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=肃清四境 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n49`  · xy=2,67 wh=246x36 · grp=groupTarget
- TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,40 wh=104x29 · grp=groupTarget
- TextField `n51`  · data=text=10817----<autogen-end>---- · xy=125,85 wh=246x32 · grp=n46
- Group `n46`  · xy=2,69 wh=246x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,40 wh=246x63 · grp=groupMain · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
- TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,104 wh=104x29 · grp=groupDetail
- Graph `n56`  · xy=1,131 wh=247x30 · grp=groupTime
- TextField `n55`  · data=text=10818----<autogen-end>---- · xy=3,133 wh=104x29 · grp=groupTime
- TextField `txtTime`  · xy=108,132 wh=78x29 · grp=groupTime · gear=Disp:CmapState[Freshing] · rel→n166
- TextField `n166`  · data=text=10831----gearText=1,2,3,5-text_9455|text_1490|text_1113… · text=后刷新 · xy=144,132 wh=104x29 · grp=groupTime · gear=Text:CmapState
- Group `groupTime`  · xy=1,131 wh=247x31 · grp=groupDetail
- Graph `n120`  · xy=1,162 wh=247x28 · grp=groupDetail
- TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,161 wh=104x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=109,161 wh=68x29 · grp=groupDetail · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
- TextField `txtScount`  · xy=178,162 wh=68x29 · grp=groupDetail · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
- Graph `n157`  · xy=1,191 wh=247x30 · grp=groupKiller
- TextField `n158`  · data=text=10819----<autogen-end>---- · xy=3,193 wh=104x29 · grp=groupKiller
- RichTextField `txtKillerName`  · data=text=10775----gearText=0,1,2,3-text_1096|text_2073|text_2073… · text=玩家名 · xy=179,192 wh=64x29 · grp=groupKiller · gear=Text:CmapState · rel→n158
- Component `comSide`  · xy=158,194 wh=33x30 · grp=groupKiller · gear=Disp:CmapState[Freshing,Cleaned] · rel→txtKillerName  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- Group `groupKiller`  · xy=1,191 wh=247x33 · grp=groupDetail
- Group `groupDetail`  · xy=1,104 wh=247x120 · grp=groupMain · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
- Graph `touchArea`  · xy=130,227 wh=117x24 · grp=btnReward
- Image `n128`  · xy=126,224 wh=121x27 · grp=btnReward
- TextField `reward`  · data=text=7290----<autogen-end>---- · xy=163,224 wh=76x26 · grp=btnReward
- Image `n130`  · xy=143,238 wh=23x18 · grp=btnReward
- Group `btnReward`  · xy=126,224 wh=121x27 · grp=groupMain
- Graph `touchArea1`  · xy=3,225 wh=117x24 · grp=btnKillHistroy
- Image `n175`  · xy=3,224 wh=120x27 · grp=btnKillHistroy
- TextField `history`  · data=text=14225----<autogen-end>---- · xy=38,224 wh=76x26 · grp=btnKillHistroy
- Image `n180`  · xy=11,228 wh=19x19 · grp=btnKillHistroy
- Group `btnKillHistroy`  · xy=3,224 wh=120x27 · grp=groupMain
- Component `n167`  · xy=2,29 wh=245x174 · grp=n171 · gear=Disp:CmapState[Locked,Cleaned,ProNotAppear]  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=119,85 wh=200x184 · gear=Disp:bg[白底] · rel→n167
  - Image `n7`  · xy=122,87 wh=388x388 · gear=Color:bg · rel→n167
  - Image `n6`  · xy=122,87 wh=210x210 · gear=Color:bg · rel→n167
  - Image `n10`  · xy=122,87 wh=388x388 · rel→n167
- TextField `n168`  · data=text=13275----gearText=5,6-text_13184|text_13275-text_13814-… · text=天下大势开放后,固定时间段刷新 · xy=1,192 wh=248x48 · grp=n171 · gear=XY:CmapState,Text:CmapState
- List `DurationList`  → item: `ui://dx2ulg1zz1vuau2q`  · xy=74,190 wh=101x45 · grp=n171 · gear=Disp:CmapState[Locked]
- Group `n171`  · xy=1,29 wh=248x206 · grp=groupMain · gear=Disp:CmapState[Locked,ProNotAppear]
- Group `groupMain`  · xy=1,29 wh=248x222

---

## ComLianMeng  `l0qhau22`

ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
- Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→
- Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→
- TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
- TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
- Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→
- Group `comLianMeng`  · xy=10,0 wh=204x29
- TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟宣战 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type

---

## ComLM  `vcqqau25`

ctrl: `relation`[友盟,敌盟]
- TextField `txtLM`  · xy=0,0 wh=40x29 · grp=n563 · gear=Color:relation · rel→
- TextField `txtLMname`  · xy=40,0 wh=124x29 · grp=n563 · gear=Color:relation · rel→
- Group `n563`  · xy=0,0 wh=164x29

---

## ComRank  `si8xg`

ctrl: `IfMe`[否,是] `RankIcon`[第一名,第二名,第三名,第四名+] `Type`[杀敌,承伤] `Row`[否,是]
- Graph `n182`  · xy=0,1 wh=244x26 · gear=Disp:Row[否]
- TextField `txtRank`  · xy=16,13 wh=24x29
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=30,13 wh=124x29 · gear=Color:IfMe
- TextField `txtNum`  · xy=242,13 wh=90x29

---

## ComRankBlackMountain  `nzqu18`

ctrl: `IfMe`[否,是] `RankIcon`[第一名,第二名,第三名,第四名+]
- Image `n177`  · xy=0,0 wh=526x74
- Graph `effPointBg`  · xy=46,43 wh=0x0
- Image `n186`  · xy=18,9 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n187`  · xy=18,9 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n188`  · xy=18,9 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=46,39 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=46,43 wh=0x0
- Component `comPlayer`  · xy=144,37 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comPlayer
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comPlayer
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comPlayer
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=180,36 wh=124x29 · gear=Color:IfMe
- TextField `txtNum`  · xy=430,36 wh=93x29

---

## ComRankPanel  `aapl15`

ctrl: `IfMe`[否,是] `RankIcon`[第一名,第二名,第三名,第四名+]
- Image `n177`  · xy=0,0 wh=528x88
- Graph `effPointBg`  · xy=76,43 wh=0x0
- Image `n186`  · xy=49,14 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n187`  · xy=48,14 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n188`  · xy=48,15 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=76,44 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=76,43 wh=0x0
- Component `comPlayer`  · xy=224,38 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comPlayer
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comPlayer
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comPlayer
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=224,68 wh=124x29 · gear=Color:IfMe
- TextField `txtValue`  · data=text=3791----<autogen-end>---- · xy=410,44 wh=14x29

---

## ComStepTips  `gj92u1p`

- Image `n182`  · xy=0,0 wh=202x23 · rel→txtTips
- TextField `txtTips`  · data=text=12199----<autogen-end>---- · xy=0,-2 wh=202x26

---

## ComStepTips2  `gj92u1q`

- Image `n182`  · xy=0,0 wh=470x28 · rel→txtTips
- TextField `txtTips`  · data=text=12199----<autogen-end>---- · xy=2,-1 wh=470x29

---

## en/ButtonRankTitle  `ree7au2v`

ctrl: `button`[up,down,over,selectedOver]
- Image `n1`  · xy=0,0 wh=214x32 · grp=groupTitle
- extGLoader `icon`  · icon=dx2ulg1z8ciuau2o · xy=22,16 wh=25x26 · grp=groupTitle
- TextField `title`  · data=text=8358----<autogen-end>---- · xy=38,1 wh=157x29 · grp=groupTitle
- Group `groupTitle`  · xy=0,0 wh=214x32

---

## en/ComBlackMountain  `ree7au2w`

ctrl: `StartFight`[否,是] `Page`[讨伐流程,排行详情] `TaskState`[未接壤,破寨门,讨群贼,伐首领] `HaveUnion`[无联盟,有联盟] `ShowBottom`[讨伐奖励,联盟信息,排行页签] `RankInfo`[无,有]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x282 · rel→
- Image `n155`  · xy=0,-2 wh=250x287 · gear=Disp:TaskState[破寨门,讨群贼,伐首领]
- Button `btnTitle`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · icon=dx2ulg1zsi8xd · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=共讨黑山 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n49`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n109`  · xy=11,79 wh=10x10 · grp=n46
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=53,83 wh=13x32 · grp=n46
- TextField `n45`  · data=text=1532----<autogen-end>---- · xy=35,83 wh=30x32 · grp=n46
- TextField `n51`  · data=text=8330----<autogen-end>---- · xy=60,69 wh=99x28 · grp=n46
- Group `n46`  · xy=11,67 wh=148x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n110`  · data=text=10627----<autogen-end>---- · xy=2,101 wh=104x29 · grp=groupState
- Image `n150`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,讨群贼,伐首领]
- Image `n149`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[破寨门]
- Image `n153`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,讨群贼]
- Image `n154`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[伐首领]
- Image `n152`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[讨群贼]
- Image `n151`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,伐首领]
- TextField `n112`  · data=text=10628----<autogen-end>---- · xy=10,126 wh=69x29 · grp=groupState · gear=Color:TaskState
- TextField `n114`  · data=text=10629----<autogen-end>---- · xy=93,127 wh=68x29 · grp=groupState · gear=Color:TaskState
- TextField `n116`  · data=text=10630----<autogen-end>---- · xy=175,127 wh=66x29 · grp=groupState · gear=Color:TaskState
- Group `groupState`  · xy=2,101 wh=249x55 · grp=groupMain
- TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,154 wh=104x29 · grp=groupDetail
- Graph `n56`  · xy=1,181 wh=247x30 · grp=groupTime
- TextField `n55`  · data=text=12192----gearText=2,3-text_12192|text_12192-text_8184--… · text=讨伐期限： · xy=3,183 wh=104x29 · grp=groupTime · gear=Text:TaskState
- TextField `txtTime`  · xy=166,182 wh=78x29 · grp=groupTime · gear=Color:TaskState
- Group `groupTime`  · xy=1,181 wh=247x31 · grp=groupDetail
- Graph `n120`  · xy=1,212 wh=247x28 · grp=groupDetail
- TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,211 wh=104x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=125,212 wh=64x29 · grp=groupDetail · rel→txtScount
- TextField `txtScount`  · xy=190,212 wh=54x29 · grp=groupDetail
- Group `groupDetail`  · xy=1,154 wh=247x87 · grp=groupMain
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnReward
- Image `n128`  · xy=3,256 wh=244x24 · grp=btnReward
- TextField `reward`  · data=text=7290----<autogen-end>---- · xy=105,254 wh=76x26 · grp=btnReward
- Image `n130`  · xy=85,268 wh=23x18 · grp=btnReward
- Group `btnReward`  · xy=3,254 wh=244x26 · grp=groupMain · gear=Disp:HaveUnion[有联盟],Disp2:ShowBottom
- Component `comLianMeng`  · xy=16,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[破寨门,讨群贼,伐首领],Disp2:ShowBottom  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟讨伐 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n133`  · data=text=10626----<autogen-end>---- · xy=33,249 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[无联盟]
- Group `groupMain`  · xy=1,38 wh=250x242 · gear=Disp:Page[讨伐流程]
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,38 wh=244x149 · grp=groupInfo
- Graph `n139`  · xy=3,189 wh=244x26 · grp=groupInfo
- Image `n140`  · xy=125,187 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,202 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,202 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,202 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,38 wh=244x178 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Component `comNoInfo`  · xy=125,110 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,181 wh=124x29 · grp=groupNoInfo
- Image `n147`  · xy=24,162 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-35 wh=316x290 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Button `btnStep`  · data=title=10634----<autogen-end>---- · title=基础信息 · xy=3,244 wh=121x34 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x34 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=121x34 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=基础信息 · xy=60,17 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=126,244 wh=121x33 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x33 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=121x33 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=60,16 wh=82x29 · rel→btnKill
- Group `groupBtn`  · xy=3,244 wh=244x34 · gear=Disp:TaskState[讨群贼,伐首领],Disp2:ShowBottom · rel→

---

## en/ComCityRank  `ree7au2u`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害承伤排行,拆迁排行] `TaskState`[未占领,已宣战,破城门,打主殿] `relation`[是,否] `FirstReward`[有,无] `Condition`[未满足,已满足] `Union`[无联盟,有联盟] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x287 · rel→
- Image `n145`  · xy=0,0 wh=250x287 · gear=Disp:TaskState[已宣战,破城门,打主殿],Size:area
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,40 wh=244x163 · grp=groupInfo
- Graph `n83`  · xy=3,206 wh=244x26 · grp=groupInfo
- Image `n76`  · xy=125,203 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,218 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,218 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,218 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,40 wh=244x192 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comNoInfo`  · xy=125,109 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,180 wh=124x29 · grp=groupNoInfo
- Image `n84`  · xy=24,161 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-36 wh=316x290 · grp=groupRank · gear=Disp:RankInfo[否]
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=125,250 wh=244x40 · grp=groupRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,4 wh=244x29 · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=117,2 wh=10x32 · rel→btnRefresh
- Group `groupRank`  · xy=-33,-36 wh=316x306 · gear=Disp:Page[伤害承伤排行,2,拆迁排行]
- Button `btnTitle`  · data=title=8470----<autogen-end>---- · title=攻城略地 · icon=dx2ulg1zwexcu1c · xy=3,4 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zwexcu1c · xy=22,16 wh=38x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=攻城略地 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n92`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n93`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n99`  · xy=12,78 wh=10x10 · grp=groupTarget
- TextField `txtJian`  · xy=152,83 wh=47x32 · grp=groupTarget · rel→n96
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=45,83 wh=15x32 · grp=n97
- TextField `n95`  · data=text=1532----<autogen-end>---- · xy=29,83 wh=30x32 · grp=n97
- TextField `n96`  · data=text=1380----<autogen-end>---- · xy=104,83 wh=48x32 · grp=n97 · rel→txtLv
- Group `n97`  · xy=14,67 wh=114x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n101`  · data=text=10618----<autogen-end>---- · xy=2,98 wh=104x29 · grp=groupState
- Image `n137`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,破城门,打主殿],Size:area
- Image `n138`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[已宣战],Size:area
- Image `n141`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,打主殿],Size:area
- Image `n140`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[破城门],Size:area
- Image `n143`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[打主殿],Size:area
- Image `n142`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,破城门],Size:area
- TextField `n106`  · data=text=10619----<autogen-end>---- · text=盟宣战 · xy=9,124 wh=64x29 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- TextField `n107`  · data=text=10620----<autogen-end>---- · text=破城门 · xy=96,124 wh=68x29 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- TextField `n108`  · data=text=10621----<autogen-end>---- · text=攻主殿 · xy=180,124 wh=64x54 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
- Group `groupState`  · xy=1,98 wh=249x80 · grp=groupMain
- TextField `n109`  · data=text=10622----<autogen-end>---- · xy=4,151 wh=104x29 · grp=groupDetail
- Graph `n110`  · xy=2,178 wh=246x28 · grp=groupDetail
- Graph `n116`  · xy=2,207 wh=246x28 · grp=groupDetail
- TextField `n117`  · data=text=12193----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=5,177 wh=64x29 · grp=groupDetail · gear=Text:TaskState
- TextField `n118`  · data=text=10624----<autogen-end>---- · xy=6,206 wh=104x29 · grp=groupDetail
- TextField `txtCondition`  · data=text=8874----gearText=0-text_8874-text_10625----<autogen-end… · text=未满足 · xy=178,177 wh=71x29 · grp=groupDetail · gear=Disp:TaskState[未占领,4],Color:Condition,Text:Condition
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=111,206 wh=68x29 · grp=groupDetail
- TextField `txtScount`  · xy=176,206 wh=68x29 · grp=groupDetail
- TextField `txtTime`  · xy=146,177 wh=98x29 · grp=groupDetail · gear=Disp:TaskState[已宣战,破城门,打主殿],Color:TaskState
- Group `groupDetail`  · xy=2,151 wh=247x84 · grp=groupMain · gear=XY:area
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnFirstReward
- Image `n144`  · xy=3,256 wh=243x28 · grp=btnFirstReward · gear=Look:FirstReward
- TextField `reward`  · data=text=4060----<autogen-end>---- · xy=105,255 wh=76x26 · grp=btnFirstReward · gear=Color:FirstReward
- Image `n122`  · xy=85,269 wh=23x18 · grp=btnFirstReward · gear=Color:FirstReward
- Group `btnFirstReward`  · xy=3,255 wh=244x29 · grp=groupMain · gear=Disp:TaskState[未占领,4],Disp2:Union
- Image `n147`  · xy=3,247 wh=244x30 · grp=groupMain · gear=Disp:TaskState[已宣战],XY:area
- Component `comLianMeng`  · xy=13,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[已宣战,破城门,打主殿],XY:area  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟宣战 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n135`  · data=text=10626----<autogen-end>---- · xy=35,247 wh=175x28 · grp=groupMain · gear=Disp:Union[无联盟],XY:area,Disp2:TaskState
- Group `groupMain`  · xy=1,38 wh=249x246 · gear=Disp:Page[打城流程]
- Button `btnStep`  · data=title=9634----<autogen-end>---- · title=攻城进度 · xy=3,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=攻城进度 · xy=40,21 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=85,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=40,21 wh=82x29 · rel→btnKill
- Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=167,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnChaiqian
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnChaiqian
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=部曲攻城 · xy=40,21 wh=82x29 · rel→btnChaiqian
- Group `groupBtn`  · xy=3,240 wh=244x42 · gear=Disp:TaskState[破城门,打主殿],XY:area · rel→

---

## kr/ComBlackMountain  `ikz1au33`

ctrl: `StartFight`[否,是] `Page`[讨伐流程,排行详情] `TaskState`[未接壤,破寨门,讨群贼,伐首领] `HaveUnion`[无联盟,有联盟] `ShowBottom`[讨伐奖励,联盟信息,排行页签] `RankInfo`[无,有]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x282 · rel→
- Image `n155`  · xy=0,-2 wh=250x287 · gear=Disp:TaskState[破寨门,讨群贼,伐首领]
- Button `btnTitle`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · icon=dx2ulg1zsi8xd · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=共讨黑山 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n49`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- TextField `n51`  · data=text=8330----<autogen-end>---- · xy=142,83 wh=114x32 · grp=groupTarget
- Graph `n109`  · xy=11,79 wh=10x10 · grp=n46
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=24,83 wh=13x32 · grp=n46
- TextField `n45`  · data=text=1532----<autogen-end>---- · xy=41,83 wh=26x32 · grp=n46
- Group `n46`  · xy=11,67 wh=43x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n110`  · data=text=10627----<autogen-end>---- · xy=2,101 wh=104x29 · grp=groupState
- Image `n150`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,讨群贼,伐首领]
- Image `n149`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[破寨门]
- Image `n153`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,讨群贼]
- Image `n154`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[伐首领]
- Image `n152`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[讨群贼]
- Image `n151`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,伐首领]
- TextField `n112`  · data=text=10628----<autogen-end>---- · xy=12,126 wh=64x29 · grp=groupState · gear=Color:TaskState
- TextField `n114`  · data=text=10629----<autogen-end>---- · xy=95,127 wh=64x29 · grp=groupState · gear=Color:TaskState
- TextField `n116`  · data=text=10630----<autogen-end>---- · xy=176,127 wh=64x29 · grp=groupState · gear=Color:TaskState
- Group `groupState`  · xy=2,101 wh=249x55 · grp=groupMain
- TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,154 wh=104x29 · grp=groupDetail
- Graph `n56`  · xy=1,181 wh=247x30 · grp=groupTime
- TextField `n55`  · data=text=12192----gearText=2,3-text_12192|text_12192-text_8184--… · text=讨伐期限： · xy=3,183 wh=104x29 · grp=groupTime · gear=Text:TaskState
- TextField `txtTime`  · xy=172,182 wh=72x29 · grp=groupTime · gear=Color:TaskState
- Group `groupTime`  · xy=1,181 wh=247x31 · grp=groupDetail
- Graph `n120`  · xy=1,212 wh=247x28 · grp=groupDetail
- TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,211 wh=104x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=125,212 wh=64x29 · grp=groupDetail · rel→txtScount
- TextField `txtScount`  · xy=190,212 wh=54x29 · grp=groupDetail
- Group `groupDetail`  · xy=1,154 wh=247x87 · grp=groupMain
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnReward
- Image `n128`  · xy=3,256 wh=244x24 · grp=btnReward
- TextField `reward`  · data=text=7290----<autogen-end>---- · xy=105,254 wh=76x26 · grp=btnReward
- Image `n130`  · xy=85,268 wh=23x18 · grp=btnReward
- Group `btnReward`  · xy=3,254 wh=244x26 · grp=groupMain · gear=Disp:HaveUnion[有联盟],Disp2:ShowBottom
- Component `comLianMeng`  · xy=16,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[破寨门,讨群贼,伐首领],Disp2:ShowBottom  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟讨伐 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n133`  · data=text=10626----<autogen-end>---- · xy=33,249 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[无联盟]
- Group `groupMain`  · xy=1,38 wh=250x242 · gear=Disp:Page[讨伐流程]
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,38 wh=244x149 · grp=groupInfo
- Graph `n139`  · xy=3,189 wh=244x26 · grp=groupInfo
- Image `n140`  · xy=125,187 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,202 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,202 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,202 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,38 wh=244x178 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Component `comNoInfo`  · xy=125,110 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,181 wh=124x29 · grp=groupNoInfo
- Image `n147`  · xy=24,162 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-35 wh=316x290 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Button `btnStep`  · data=title=10634----<autogen-end>---- · title=基础信息 · xy=3,244 wh=121x34 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x34 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=121x34 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=基础信息 · xy=60,17 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=126,244 wh=121x33 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x33 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=121x33 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=60,16 wh=82x29 · rel→btnKill
- Group `groupBtn`  · xy=3,244 wh=244x34 · gear=Disp:TaskState[讨群贼,伐首领],Disp2:ShowBottom · rel→

---

## listRank  `qudju1a`

- Graph `n458`  · xy=0,0 wh=528x410 · rel→
- List `listRank`  → item: `ui://dx2ulg1znzqu18`  · xy=0,2 wh=526x409 · rel→

---

## Main  `si8xh`

ctrl: `IfCaptain`[否,是] `OpenClose`[开,关] `OurTeamFight`[否,是] `Exchange`[隐藏,显示]
trans: `open` `close`
- Graph `touchRange`  · xy=1193,171 wh=85x380 · rel→listBtn
- Component `comBlackMountain`  · xy=28,150 wh=250x282 · gear=Disp:OpenClose[开] · rel→  · ctrl: `StartFight`[否,是] `Page`[讨伐流程,排行详情] `TaskState`[未接壤,破寨门,讨群贼,伐首领] `HaveUnion`[无联盟,有联盟] `ShowBottom`[讨伐奖励,联盟信息,排行页签] `RankInfo`[无,有]
  - Image `bgTaskbar`  · xy=0,0 wh=250x282 · rel→comBlackMountain
  - Image `n155`  · xy=0,-2 wh=250x287 · gear=Disp:TaskState[破寨门,讨群贼,伐首领]
  - Button `btnTitle`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · icon=dx2ulg1zsi8xd · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
    - extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
    - TextField `title`  · data=text=8358----<autogen-end>---- · text=共讨黑山 · xy=38,1 wh=111x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=158x32
  - Graph `n49`  · xy=2,65 wh=246x36 · grp=groupTarget
  - TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
  - Graph `n109`  · xy=11,79 wh=10x10 · grp=n46
  - TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=24,83 wh=13x32 · grp=n46
  - TextField `n45`  · data=text=1532----<autogen-end>---- · xy=41,83 wh=26x32 · grp=n46
  - TextField `n51`  · data=text=8330----<autogen-end>---- · xy=108,83 wh=114x32 · grp=n46
  - Group `n46`  · xy=11,67 wh=154x32 · grp=groupTarget
  - Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
  - TextField `n110`  · data=text=10627----<autogen-end>---- · xy=2,101 wh=104x29 · grp=groupState
  - Image `n150`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,讨群贼,伐首领]
  - Image `n149`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[破寨门]
  - Image `n153`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,讨群贼]
  - Image `n154`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[伐首领]
  - Image `n152`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[讨群贼]
  - Image `n151`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,伐首领]
  - TextField `n112`  · data=text=10628----<autogen-end>---- · xy=12,126 wh=64x29 · grp=groupState · gear=Color:TaskState
  - TextField `n114`  · data=text=10629----<autogen-end>---- · xy=95,127 wh=64x29 · grp=groupState · gear=Color:TaskState
  - TextField `n116`  · data=text=10630----<autogen-end>---- · xy=176,127 wh=64x29 · grp=groupState · gear=Color:TaskState
  - Group `groupState`  · xy=2,101 wh=249x55 · grp=groupMain
  - TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,154 wh=104x29 · grp=groupDetail
  - Graph `n56`  · xy=1,181 wh=247x30 · grp=groupTime
  - TextField `n55`  · data=text=12192----gearText=2,3-text_12192|text_12192-text_8184--… · text=讨伐期限： · xy=3,183 wh=104x29 · grp=groupTime · gear=Text:TaskState
  - TextField `txtTime`  · xy=172,182 wh=72x29 · grp=groupTime · gear=Color:TaskState
  - Group `groupTime`  · xy=1,181 wh=247x31 · grp=groupDetail
  - Graph `n120`  · xy=1,212 wh=247x28 · grp=groupDetail
  - TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,211 wh=104x29 · grp=groupDetail
  - TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=125,212 wh=64x29 · grp=groupDetail · rel→txtScount
  - TextField `txtScount`  · xy=190,212 wh=54x29 · grp=groupDetail
  - Group `groupDetail`  · xy=1,154 wh=247x87 · grp=groupMain
  - Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnReward
  - Image `n128`  · xy=3,256 wh=244x24 · grp=btnReward
  - TextField `reward`  · data=text=7290----<autogen-end>---- · xy=105,254 wh=76x26 · grp=btnReward
  - Image `n130`  · xy=85,268 wh=23x18 · grp=btnReward
  - Group `btnReward`  · xy=3,254 wh=244x26 · grp=groupMain · gear=Disp:HaveUnion[有联盟],Disp2:ShowBottom
  - Component `comLianMeng`  · xy=16,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[破寨门,讨群贼,伐首领],Disp2:ShowBottom  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
    - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
    - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
    - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
    - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
    - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
    - Group `comLianMeng`  · xy=10,0 wh=204x29
    - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟讨伐 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
  - TextField `n133`  · data=text=10626----<autogen-end>---- · xy=33,249 wh=175x28 · grp=groupMain · gear=Disp:HaveUnion[无联盟]
  - Group `groupMain`  · xy=1,38 wh=250x242 · gear=Disp:Page[讨伐流程]
  - List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,38 wh=244x149 · grp=groupInfo
  - Graph `n139`  · xy=3,189 wh=244x26 · grp=groupInfo
  - Image `n140`  · xy=125,187 wh=244x2 · grp=groupInfo
  - TextField `txtMyRank`  · xy=18,202 wh=24x29 · grp=groupInfo
  - TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,202 wh=124x29 · grp=groupInfo
  - TextField `txtMyNum`  · xy=244,202 wh=83x29 · grp=groupInfo
  - Group `groupInfo`  · xy=3,38 wh=244x178 · gear=Disp:Page[排行详情],Disp2:RankInfo
  - Component `comNoInfo`  · xy=125,110 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
    - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
    - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
    - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
    - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
  - TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,181 wh=124x29 · grp=groupNoInfo
  - Image `n147`  · xy=24,162 wh=202x38 · grp=groupNoInfo
  - Group `groupNoInfo`  · xy=-33,-35 wh=316x290 · gear=Disp:Page[排行详情],Disp2:RankInfo
  - Button `btnStep`  · data=title=10634----<autogen-end>---- · title=基础信息 · xy=3,244 wh=121x34 · grp=groupBtn  · ctrl: `button`[up,down]
    - Image `n4`  · xy=0,0 wh=121x34 · gear=Disp:button[down] · rel→btnStep
    - Image `n5`  · xy=0,0 wh=121x34 · gear=Disp:button[up,2,3] · rel→btnStep
    - TextField `title`  · data=text=1581----<autogen-end>---- · text=基础信息 · xy=60,17 wh=82x29 · rel→btnStep
  - Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=126,244 wh=121x33 · grp=groupBtn  · ctrl: `button`[up,down]
    - Image `n4`  · xy=0,0 wh=121x33 · gear=Disp:button[down] · rel→btnKill
    - Image `n5`  · xy=0,0 wh=121x33 · gear=Disp:button[up,2,3] · rel→btnKill
    - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=60,16 wh=82x29 · rel→btnKill
  - Group `groupBtn`  · xy=3,244 wh=244x34 · gear=Disp:TaskState[讨群贼,伐首领],Disp2:ShowBottom · rel→comBlackMountain
- List `listBtn`  → item: `ui://dx2ulg1zsi8xi`  · xy=1193,170 wh=56x380 · gear=Disp:OurTeamFight[是],Disp2:IfCaptain · rel→
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32
  - Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=dx2ulg1ziizuq · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=dx2ulg1ziizuq · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=168,142 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose · rel→comBlackMountain  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

## MainAct1015  `xcbcau1v`

ctrl: `OpenClose`[开,关] `Exchange`[隐藏,显示]
trans: `open` `close`
- Component `comAct1015`  · xy=28,150 wh=250x233 · gear=Disp:OpenClose[开] · rel→bgTaskbar,  · ctrl: `state`[未开启,已开启] `hasNext`[无,有] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `bgTaskbar`  · xy=0,0 wh=250x232 · rel→n116
  - Button `btnTitle`  · data=title=9838----<autogen-end>---- · title=兵临城下 · icon=dx2ulg1zkazrau21 · xy=3,4 wh=170x32  · ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
    - Image `n1`  · xy=0,0 wh=170x32 · grp=groupTitle · gear=Size:area
    - extGLoader `icon`  · icon=dx2ulg1zkazrau21 · xy=22,16 wh=26x24 · grp=groupTitle
    - TextField `title`  · data=text=8358----<autogen-end>---- · text=兵临城下 · xy=38,1 wh=64x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=216x32
  - Image `n99`  · xy=120,0 wh=50x50 · gear=XY:area
  - TextField `n92`  · data=text=9132----<autogen-end>---- · xy=5,38 wh=92x32
  - TextField `n94`  · data=text=9414----<autogen-end>---- · xy=6,107 wh=92x32
  - Graph `n102`  · xy=6,72 wh=237x26
  - TextField `n93`  · data=text=10041----<autogen-end>---- · xy=11,70 wh=225x29
  - Graph `n104`  · xy=6,141 wh=238x26 · grp=n114
  - TextField `txtNext`  · data=text=10121----<autogen-end>---- · xy=13,139 wh=124x29 · grp=n114
  - TextField `txtNextTime`  · text=00:00:00 · xy=240,154 wh=78x29 · grp=n114
  - Group `n114`  · xy=6,139 wh=238x29 · grp=n116 · gear=Disp:hasNext[有]
  - Graph `n105`  · xy=5,140 wh=238x26 · grp=n108
  - TextField `txtTime`  · text=00:00:00 · xy=240,153 wh=78x29 · grp=n108
  - TextField `txtTimeDesc`  · data=text=10043----gearText=0,1-text_10043|text_10043----<autogen… · text=挑战剩余时间 · xy=11,139 wh=124x29 · grp=n108 · gear=Text:state
  - Group `n108`  · xy=5,139 wh=238x29 · grp=n116
  - Graph `n109`  · xy=5,169 wh=238x26 · grp=n112
  - TextField `txtSoldier`  · text=12 · xy=239,182 wh=22x29 · grp=n112
  - TextField `txtSoldierDesc`  · data=text=10044----<autogen-end>---- · xy=11,168 wh=84x29 · grp=n112
  - Group `n112`  · xy=5,168 wh=238x29 · grp=n116
  - Graph `n103`  · xy=5,199 wh=238x26 · grp=n113
  - TextField `txtMyPoints`  · data=text=7641----<autogen-end>---- · xy=12,197 wh=84x29 · grp=n113
  - TextField `txtMyPointsNum`  · text=99999 · xy=239,212 wh=54x29 · grp=n113
  - Group `n113`  · xy=5,197 wh=238x29 · grp=n116
  - Group `n116`  · xy=5,139 wh=238x87
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32
  - Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=dx2ulg1zkazrau20 · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=dx2ulg1zkazrau20 · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=185,139 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

## MainCity  `n5ggj`

ctrl: `OpenClose`[开,关] `Exchange`[隐藏,显示]
trans: `open` `close`
- Component `comCityRank`  · xy=28,150 wh=250x287 · gear=Disp:OpenClose[开] · rel→  · ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害承伤排行,拆迁排行] `TaskState`[未占领,已宣战,破城门,打主殿] `relation`[是,否] `FirstReward`[有,无] `Condition`[未满足,已满足] `Union`[无联盟,有联盟] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `bgTaskbar`  · xy=0,0 wh=250x287 · rel→comCityRank
  - Image `n145`  · xy=0,0 wh=250x287 · gear=Disp:TaskState[已宣战,破城门,打主殿],Size:area
  - List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,40 wh=244x163 · grp=groupInfo
  - Graph `n83`  · xy=3,206 wh=244x26 · grp=groupInfo
  - Image `n76`  · xy=125,203 wh=244x2 · grp=groupInfo
  - TextField `txtMyRank`  · xy=18,218 wh=24x29 · grp=groupInfo
  - TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,218 wh=124x29 · grp=groupInfo
  - TextField `txtMyNum`  · xy=244,218 wh=83x29 · grp=groupInfo
  - Group `groupInfo`  · xy=3,40 wh=244x192 · grp=groupRank · gear=Disp:RankInfo[是]
  - Component `comNoInfo`  · xy=125,109 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
    - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
    - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
    - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
    - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
  - TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,180 wh=124x29 · grp=groupNoInfo
  - Image `n84`  · xy=24,161 wh=202x38 · grp=groupNoInfo
  - Group `groupNoInfo`  · xy=-33,-36 wh=316x290 · grp=groupRank · gear=Disp:RankInfo[否]
  - Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=125,250 wh=244x40 · grp=groupRank  · ctrl: `button`[up,down]
    - Image `n0`  · xy=0,4 wh=244x29 · rel→btnRefresh
    - TextField `title`  · text=刷新 · xy=117,2 wh=10x32 · rel→btnRefresh
  - Group `groupRank`  · xy=-33,-36 wh=316x306 · gear=Disp:Page[伤害承伤排行,2,拆迁排行]
  - Button `btnTitle`  · data=title=8470----<autogen-end>---- · title=攻城略地 · icon=dx2ulg1zwexcu1c · xy=3,4 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
    - extGLoader `icon`  · icon=dx2ulg1zwexcu1c · xy=22,16 wh=38x30 · grp=groupTitle
    - TextField `title`  · data=text=8358----<autogen-end>---- · text=攻城略地 · xy=38,1 wh=111x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=158x32
  - Graph `n92`  · xy=2,65 wh=246x36 · grp=groupTarget
  - TextField `n93`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
  - Graph `n99`  · xy=12,78 wh=10x10 · grp=groupTarget
  - TextField `txtJian`  · xy=147,83 wh=47x32 · grp=groupTarget · rel→n96
  - TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=17,83 wh=13x32 · grp=n97
  - TextField `n95`  · data=text=1532----<autogen-end>---- · xy=30,83 wh=26x32 · grp=n97 · rel→txtLv
  - TextField `n96`  · data=text=1380----<autogen-end>---- · xy=75,83 wh=48x32 · grp=n97 · gear=XY:area · rel→n95
  - Group `n97`  · xy=17,67 wh=94x32 · grp=groupTarget
  - Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
  - TextField `n101`  · data=text=10618----<autogen-end>---- · xy=2,98 wh=104x29 · grp=groupState
  - Image `n137`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,破城门,打主殿],Size:area
  - Image `n138`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[已宣战],Size:area
  - Image `n141`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,打主殿],Size:area
  - Image `n140`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[破城门],Size:area
  - Image `n143`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[打主殿],Size:area
  - Image `n142`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,破城门],Size:area
  - TextField `n106`  · data=text=10619----<autogen-end>---- · text=盟宣战 · xy=9,124 wh=64x49 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
  - TextField `n107`  · data=text=10620----<autogen-end>---- · text=破城门 · xy=96,124 wh=65x29 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
  - TextField `n108`  · data=text=10621----<autogen-end>---- · text=攻主殿 · xy=180,124 wh=64x54 · grp=groupState · gear=XY:area,Color:TaskState,Text:area
  - Group `groupState`  · xy=1,98 wh=249x78 · grp=groupMain
  - TextField `n109`  · data=text=10622----<autogen-end>---- · xy=4,151 wh=104x29 · grp=groupDetail
  - Graph `n110`  · xy=2,178 wh=246x28 · grp=groupDetail
  - Graph `n116`  · xy=2,207 wh=246x28 · grp=groupDetail
  - TextField `n117`  · data=text=12193----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=5,177 wh=64x29 · grp=groupDetail · gear=Text:TaskState
  - TextField `n118`  · data=text=10624----<autogen-end>---- · xy=6,206 wh=104x29 · grp=groupDetail
  - TextField `txtCondition`  · data=text=8874----gearText=0-text_8874-text_10625----<autogen-end… · text=未满足 · xy=178,177 wh=71x29 · grp=groupDetail · gear=Disp:TaskState[未占领,4],Color:Condition,Text:Condition
  - TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=111,206 wh=68x29 · grp=groupDetail
  - TextField `txtScount`  · xy=176,206 wh=68x29 · grp=groupDetail
  - TextField `txtTime`  · xy=146,177 wh=98x29 · grp=groupDetail · gear=Disp:TaskState[已宣战,破城门,打主殿],Color:TaskState
  - Group `groupDetail`  · xy=2,151 wh=247x84 · grp=groupMain · gear=XY:area
  - Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnFirstReward
  - Image `n144`  · xy=3,256 wh=243x28 · grp=btnFirstReward · gear=Look:FirstReward
  - TextField `reward`  · data=text=4060----<autogen-end>---- · xy=105,255 wh=76x26 · grp=btnFirstReward · gear=XY:area,Color:FirstReward
  - Image `n122`  · xy=85,269 wh=23x18 · grp=btnFirstReward · gear=XY:area,Color:FirstReward
  - Group `btnFirstReward`  · xy=3,255 wh=244x29 · grp=groupMain · gear=Disp:TaskState[未占领,4],Disp2:Union
  - Image `n147`  · xy=3,247 wh=244x30 · grp=groupMain · gear=Disp:TaskState[已宣战],XY:area
  - Component `comLianMeng`  · xy=13,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[已宣战,破城门,打主殿],XY:area  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
    - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
    - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
    - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
    - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
    - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
    - Group `comLianMeng`  · xy=10,0 wh=204x29
    - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟宣战 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
  - TextField `n135`  · data=text=10626----<autogen-end>---- · xy=35,247 wh=175x28 · grp=groupMain · gear=Disp:Union[无联盟],XY:area,Disp2:TaskState
  - Group `groupMain`  · xy=1,38 wh=249x247 · gear=Disp:Page[打城流程]
  - Button `btnStep`  · data=title=9634----<autogen-end>---- · title=攻城进度 · xy=3,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
    - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnStep
    - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnStep
    - TextField `title`  · data=text=1581----<autogen-end>---- · text=攻城进度 · xy=40,21 wh=82x29 · rel→btnStep
  - Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=85,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
    - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnKill
    - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnKill
    - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=40,21 wh=82x29 · rel→btnKill
  - Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=167,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
    - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnChaiqian
    - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnChaiqian
    - TextField `title`  · data=text=1581----<autogen-end>---- · text=部曲攻城 · xy=40,21 wh=82x29 · rel→btnChaiqian
  - Group `groupBtn`  · xy=3,240 wh=244x42 · gear=Disp:TaskState[破城门,打主殿],XY:area · rel→comCityRank
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32
  - Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=dx2ulg1zwexcu1b · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=dx2ulg1zwexcu1b · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=168,140 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose · rel→comCityRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

## MainJungleCamp  `hc1xau2n`

ctrl: `OpenClose`[开,关] `Exchange`[隐藏,显示]
trans: `open` `close`
- Component `comJungleCamp`  · xy=28,150 wh=250x255 · gear=Disp:OpenClose[开]  · ctrl: `CmapState`[Freshing,Idle,Fighting,Locked,Cleaned,ProNotAppear]
  - Image `bgTaskbar`  · xy=0,0 wh=250x255 · rel→comJungleCamp
  - Image `n155`  · xy=0,-2 wh=250x257
  - Button `btnTitle`  · data=title=11128----<autogen-end>---- · title=肃清四境 · icon=dx2ulg1z8ciuau2o · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
    - extGLoader `icon`  · icon=dx2ulg1z8ciuau2o · xy=22,16 wh=25x26 · grp=groupTitle
    - TextField `title`  · data=text=8358----<autogen-end>---- · text=肃清四境 · xy=38,1 wh=111x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=158x32
  - Graph `n49`  · xy=2,67 wh=246x36 · grp=groupTarget
  - TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,40 wh=104x29 · grp=groupTarget
  - TextField `n51`  · data=text=10817----<autogen-end>---- · xy=125,85 wh=246x32 · grp=n46
  - Group `n46`  · xy=2,69 wh=246x32 · grp=groupTarget
  - Group `groupTarget`  · xy=2,40 wh=246x63 · grp=groupMain · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
  - TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,104 wh=104x29 · grp=groupDetail
  - Graph `n56`  · xy=1,131 wh=247x30 · grp=groupTime
  - TextField `n55`  · data=text=10818----<autogen-end>---- · xy=3,133 wh=104x29 · grp=groupTime
  - TextField `txtTime`  · xy=108,132 wh=78x29 · grp=groupTime · gear=Disp:CmapState[Freshing] · rel→n166
  - TextField `n166`  · data=text=10831----gearText=1,2,3,5-text_9455|text_1490|text_1113… · text=后刷新 · xy=144,132 wh=104x29 · grp=groupTime · gear=Text:CmapState
  - Group `groupTime`  · xy=1,131 wh=247x31 · grp=groupDetail
  - Graph `n120`  · xy=1,162 wh=247x28 · grp=groupDetail
  - TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,161 wh=104x29 · grp=groupDetail
  - TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=109,161 wh=68x29 · grp=groupDetail · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
  - TextField `txtScount`  · xy=178,162 wh=68x29 · grp=groupDetail · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
  - Graph `n157`  · xy=1,191 wh=247x30 · grp=groupKiller
  - TextField `n158`  · data=text=10819----<autogen-end>---- · xy=3,193 wh=104x29 · grp=groupKiller
  - RichTextField `txtKillerName`  · data=text=10775----gearText=0,1,2,3-text_1096|text_2073|text_2073… · text=玩家名 · xy=179,192 wh=64x29 · grp=groupKiller · gear=Text:CmapState · rel→n158
  - Component `comSide`  · xy=158,194 wh=33x30 · grp=groupKiller · gear=Disp:CmapState[Freshing,Cleaned] · rel→txtKillerName  · ctrl: `occ`[是,未占领]
    - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
    - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
    - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
    - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
  - Group `groupKiller`  · xy=1,191 wh=247x33 · grp=groupDetail
  - Group `groupDetail`  · xy=1,104 wh=247x120 · grp=groupMain · gear=Disp:CmapState[Freshing,Idle,Fighting,Cleaned]
  - Graph `touchArea`  · xy=130,227 wh=117x24 · grp=btnReward
  - Image `n128`  · xy=126,224 wh=121x27 · grp=btnReward
  - TextField `reward`  · data=text=7290----<autogen-end>---- · xy=163,224 wh=76x26 · grp=btnReward
  - Image `n130`  · xy=143,238 wh=23x18 · grp=btnReward
  - Group `btnReward`  · xy=126,224 wh=121x27 · grp=groupMain
  - Graph `touchArea1`  · xy=3,225 wh=117x24 · grp=btnKillHistroy
  - Image `n175`  · xy=3,224 wh=120x27 · grp=btnKillHistroy
  - TextField `history`  · data=text=14225----<autogen-end>---- · xy=38,224 wh=76x26 · grp=btnKillHistroy
  - Image `n180`  · xy=11,228 wh=19x19 · grp=btnKillHistroy
  - Group `btnKillHistroy`  · xy=3,224 wh=120x27 · grp=groupMain
  - Component `n167`  · xy=2,29 wh=245x174 · grp=n171 · gear=Disp:CmapState[Locked,Cleaned,ProNotAppear]  · ctrl: `bg`[白底,黑底]
    - Image `bg`  · xy=119,85 wh=200x184 · gear=Disp:bg[白底] · rel→n167
    - Image `n7`  · xy=122,87 wh=388x388 · gear=Color:bg · rel→n167
    - Image `n6`  · xy=122,87 wh=210x210 · gear=Color:bg · rel→n167
    - Image `n10`  · xy=122,87 wh=388x388 · rel→n167
  - TextField `n168`  · data=text=13275----gearText=5,6-text_13184|text_13275-text_13814-… · text=天下大势开放后,固定时间段刷新 · xy=1,192 wh=248x48 · grp=n171 · gear=XY:CmapState,Text:CmapState
  - List `DurationList`  → item: `ui://dx2ulg1zz1vuau2q`  · xy=74,190 wh=101x45 · grp=n171 · gear=Disp:CmapState[Locked]
  - Group `n171`  · xy=1,29 wh=248x206 · grp=groupMain · gear=Disp:CmapState[Locked,ProNotAppear]
  - Group `groupMain`  · xy=1,29 wh=248x222
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32
  - Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=dx2ulg1zd338au2s · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=dx2ulg1zd338au2s · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=168,140 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

## progressTime  `aapl17`

- Image `n2`  · xy=0,0 wh=24x8 · rel→
- Image `bar`  · xy=0,0 wh=24x8 · rel→

---

## TimeDuration  `z1vuau2q`

- TextField `endTime`  · text=12:00 · xy=55,2 wh=44x26
- TextField `startTime`  · text=12:00 · xy=2,2 wh=44x26
- TextField `n3`  · text=~ · xy=45,2 wh=12x26

---

## vi/ButtonRankTitle01  `nn5eau32`

ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n1`  · xy=0,0 wh=216x32 · grp=groupTitle
- extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=15,16 wh=30x30 · grp=groupTitle
- TextField `title`  · data=text=8358----<autogen-end>---- · xy=31,4 wh=72x25 · grp=groupTitle
- Group `groupTitle`  · xy=0,0 wh=216x32

---

## vi/CityRank  `c08cau2z`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害排行,拆迁排行] `OurUnionFight`[否,是] `HaveUnion`[否,是] `relation`[进攻方,防守方] `FirstReward`[有,无] `State`[未进行,联盟宣战,攻破城门,占领主殿] `Condition`[未满足,已满足]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `mask`  · xy=1280,360 wh=590x720 · rel→
- TextField `labelTitle`  · data=text=8470----<autogen-end>---- · xy=715,66 wh=124x42 · grp=groupName
- Image `imgTitle`  · xy=717,90 wh=528x6 · grp=groupName
- Button `btnGuide`  · data=title=10635----<autogen-end>---- · title=攻城攻略 · xy=1098,51 wh=146x34 · grp=groupName  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,-1 wh=146x40 · gear=Disp:button[] · rel→btnGuide
  - TextField `title`  · text=攻城攻略 · xy=4,3 wh=139x27 · rel→btnGuide
- Group `groupName`  · xy=715,45 wh=530x48 · rel→
- Graph `n442`  · xy=720,148 wh=528x34 · grp=groupTitle
- TextField `n443`  · data=text=2007----<autogen-end>---- · xy=796,165 wh=44x29 · grp=groupTitle
- TextField `n475`  · data=text=2455----<autogen-end>---- · xy=944,165 wh=44x29 · grp=groupTitle
- TextField `n519`  · data=text=2455----gearText=1-text_9296-text_2455----<autogen-end>… · text=成员 · xy=1130,165 wh=24x29 · grp=groupTitle · gear=Text:Page
- Group `groupTitle`  · xy=720,148 wh=528x34 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comList`  · xy=720,184 wh=528x430 · grp=groupRank · gear=Disp:RankInfo[是] · rel→
  - Graph `mask`  · xy=0,0 wh=528x430 · rel→comList
  - List `listRank`  → item: `ui://dx2ulg1zaapl15`  · xy=0,0 wh=528x430 · rel→comList
- Group `groupRank`  · xy=720,148 wh=528x466 · gear=Disp:Page[伤害排行,拆迁排行] · rel→
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=983,650 wh=535x68 · gear=Disp:Page[伤害排行,拆迁排行] · rel→  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=535x68 · gear=Disp:button[disabled] · rel→btnRefresh
  - Image `btn_blue_00`  · xy=0,0 wh=535x68 · gear=Disp:button[up,down] · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=250,14 wh=32x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Component `comWarn`  · xy=966,343 wh=316x229 · grp=groupWarn  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,112 wh=200x184 · gear=Disp:bg[白底] · rel→comWarn
  - Image `n7`  · xy=158,114 wh=388x388 · gear=Color:bg · rel→comWarn
  - Image `n6`  · xy=158,114 wh=210x210 · gear=Color:bg · rel→comWarn
  - Image `n10`  · xy=158,114 wh=388x388 · rel→comWarn
- Image `n479`  · xy=846,408 wh=244x38 · grp=groupWarn
- TextField `labelNoUnion`  · data=text=7336----<autogen-end>---- · xy=968,427 wh=148x34 · grp=groupWarn
- Group `groupWarn`  · xy=808,228 wh=316x229 · gear=Disp:RankInfo[否],Disp2:Page · rel→
- Button `btnStep`  · data=title=8467----<autogen-end>---- · title=攻伐详情 · xy=721,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnStep
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnStep
  - TextField `title`  · text=攻伐详情 · xy=51,4 wh=70x32 · gear=Color:button · rel→btnStep
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=898,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnKill
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnKill
  - TextField `title`  · text=伤害承伤 · xy=62,4 wh=48x32 · gear=Color:button · rel→btnKill
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnKill
- Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=1075,100 wh=173x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=173x42 · gear=Disp:button[up] · rel→btnChaiqian
  - Image `n0`  · xy=0,-1 wh=173x42 · gear=Disp:button[down,2,3] · rel→btnChaiqian
  - TextField `title`  · text=部曲攻城 · xy=40,4 wh=92x32 · gear=Color:button · rel→btnChaiqian
  - Component `comRedPoint`  · xy=168,5 wh=0x0 · rel→btnChaiqian
- Group `groupTab`  · xy=721,100 wh=527x42 · gear=Disp:OurUnionFight[是] · rel→
- Image `banner`  · xy=715,99 wh=528x80 · grp=groupMain
- TextField `n487`  · data=text=10637----<autogen-end>---- · xy=717,182 wh=100x34 · grp=groupTeam
- Graph `n489`  · xy=752,223 wh=493x35 · grp=groupTarget
- Image `n488`  · xy=735,240 wh=35x36 · grp=groupTarget
- Image `n493`  · xy=723,228 wh=24x24 · grp=groupTarget
- TextField `n490`  · xy=1002,242 wh=43x32 · grp=groupTarget
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=1221,242 wh=13x32 · grp=groupTarget
- TextField `n492`  · data=text=1532----<autogen-end>---- · xy=1205,242 wh=26x32 · grp=groupTarget
- TextField `txtCity`  · data=text=1380----<autogen-end>---- · xy=1164,242 wh=117x32 · grp=groupTarget
- Button `btnJump`  · xy=1226,228 wh=16x29 · grp=groupTarget  · ctrl: `button`[up,down,disable]
  - Image `n9`  · xy=6,7 wh=10x15 · rel→btnJump
- Group `groupTarget`  · xy=717,222 wh=527x36 · grp=groupTeamInfo
- Group `groupTeamInfo`  · xy=717,222 wh=527x36 · grp=groupTeam
- Image `n513`  · xy=718,216 wh=527x1 · grp=groupTeam
- TextField `n570`  · data=text=12195----<autogen-end>---- · xy=755,225 wh=104x29 · grp=groupTeam
- Group `groupTeam`  · xy=717,182 wh=528x76 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n511`  · data=text=10638----<autogen-end>---- · xy=717,262 wh=100x34 · grp=groupStep
- Image `n514`  · xy=719,300 wh=527x1 · grp=groupStep
- Image `n571`  · xy=718,311 wh=180x33 · grp=groupState · gear=Disp:State[未进行,攻破城门,占领主殿]
- Image `n572`  · xy=718,311 wh=180x33 · grp=groupState · gear=Disp:State[联盟宣战]
- Image `n574`  · xy=894,311 wh=181x33 · grp=groupState · gear=Disp:State[攻破城门]
- Image `n573`  · xy=894,311 wh=181x33 · grp=groupState · gear=Disp:State[未进行,联盟宣战,占领主殿]
- Image `n576`  · xy=1069,311 wh=180x33 · grp=groupState · gear=Disp:State[占领主殿]
- Image `n575`  · xy=1069,311 wh=180x33 · grp=groupState · gear=Disp:State[未进行,联盟宣战,攻破城门]
- TextField `n532`  · data=text=10639----<autogen-end>---- · xy=724,315 wh=164x24 · grp=groupState · gear=Color:State
- TextField `n534`  · data=text=8464----<autogen-end>---- · xy=902,315 wh=164x24 · grp=groupState · gear=Color:State
- TextField `n536`  · data=text=8465----<autogen-end>---- · xy=1082,316 wh=164x24 · grp=groupState · gear=Color:State
- Group `groupState`  · xy=718,311 wh=531x33 · grp=groupStep
- Group `groupStep`  · xy=717,262 wh=532x82 · grp=groupMain · gear=Disp:Page[打城流程]
- TextField `n539`  · data=text=10636----<autogen-end>---- · xy=717,349 wh=100x34 · grp=groupDetail
- Image `n540`  · xy=719,390 wh=527x1 · grp=groupDetail
- Graph `n541`  · xy=718,400 wh=529x35 · grp=groupDetail
- Graph `n542`  · xy=718,438 wh=529x35 · grp=groupDetail
- TextField `n543`  · data=text=12191----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=719,402 wh=64x29 · grp=groupDetail · gear=Text:State
- TextField `n544`  · data=text=10640----<autogen-end>---- · xy=719,439 wh=144x29 · grp=groupDetail
- TextField `txtCondition`  · data=text=8874----gearText=1-text_10625-text_8874----<autogen-end… · text=未满足 · xy=1009,403 wh=235x29 · grp=groupDetail · gear=Disp:State[未进行],Color:Condition,Text:Condition
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=1033,440 wh=131x29 · grp=groupDetail
- TextField `txtScount`  · xy=1150,440 wh=94x29 · grp=groupDetail
- TextField `txtTime`  · xy=1162,403 wh=82x29 · grp=groupDetail · gear=Disp:State[联盟宣战,攻破城门,占领主殿],Color:State
- Graph `n550`  · xy=718,475 wh=529x35 · grp=groupDetail
- TextField `n551`  · data=text=10641----<autogen-end>---- · xy=719,476 wh=124x29 · grp=groupDetail
- TextField `txtShouJunlv`  · data=text=12194----<autogen-end>---- · xy=971,478 wh=131x29 · grp=groupDetail
- TextField `txtShouJunCount`  · xy=1103,478 wh=125x29 · grp=groupDetail
- Button `btnJump1`  · xy=1227,479 wh=16x29 · grp=groupDetail  · ctrl: `button`[up,down,disable]
  - Image `n9`  · xy=6,7 wh=10x15 · rel→btnJump1
- Group `groupDetail`  · xy=717,349 wh=530x161 · grp=groupMain
- TextField `n564`  · data=text=10626----<autogen-end>---- · xy=895,604 wh=184x28 · grp=groupMain · gear=Disp:HaveUnion[否],Disp2:State
- TextField `n557`  · data=text=10646----<autogen-end>---- · xy=919,565 wh=133x30 · grp=groupUnion
- List `ListLianMeng`  → item: `ui://dx2ulg1zvcqqau25`  · xy=817,599 wh=337x39 · grp=groupUnion
- Image `n577`  · xy=728,578 wh=188x8 · grp=groupUnion
- Image `n578`  · xy=1055,578 wh=188x8 · grp=groupUnion
- Group `groupUnion`  · xy=728,565 wh=515x73 · grp=groupMain · gear=Disp:State[联盟宣战,攻破城门,占领主殿]
- Image `n579`  · xy=720,595 wh=528x34 · grp=btnFirstReward · gear=Disp:FirstReward[有,无],Look:FirstReward
- Graph `touchArea`  · xy=720,595 wh=528x33 · grp=btnFirstReward
- TextField `reward`  · data=text=4060----<autogen-end>---- · xy=930,595 wh=155x34 · grp=btnFirstReward · gear=Color:FirstReward
- Image `n567`  · xy=905,612 wh=35x27 · grp=btnFirstReward · gear=Color:FirstReward
- Group `btnFirstReward`  · xy=720,595 wh=528x34 · grp=groupMain · gear=Disp:State[未进行],Disp2:HaveUnion
- Group `groupMain`  · xy=715,99 wh=534x539 · gear=Disp:Page[打城流程],XY:OurUnionFight · rel→
- Image `n522`  · xy=978,7 wh=252x41 · grp=groupCarnum
- TextField `n524`  · data=text=6604----<autogen-end>---- · xy=1022,28 wh=165x32 · grp=groupCarnum
- TextField `txtCarCnt`  · data=text=3793----<autogen-end>---- · xy=1207,27 wh=15x32 · grp=groupCarnum
- Graph `clickRange`  · xy=1013,11 wh=215x31 · grp=groupCarnum
- Group `groupCarnum`  · xy=978,7 wh=252x41 · gear=Disp:HaveUnion[是] · rel→

---

## vi/ComAct1015  `nn5eau31`

ctrl: `state`[未开启,已开启] `hasNext`[无,有] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x224 · rel→n116
- Button `btnTitle`  · data=title=9838----<autogen-end>---- · title=兵临城下 · icon=dx2ulg1zkazrau21 · xy=3,4 wh=170x32  · ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `n1`  · xy=0,0 wh=170x32 · grp=groupTitle · gear=Size:area
  - extGLoader `icon`  · icon=dx2ulg1zkazrau21 · xy=22,16 wh=26x24 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=兵临城下 · xy=38,1 wh=64x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=216x32
- Image `n99`  · xy=135,0 wh=50x50 · gear=XY:area
- TextField `n92`  · data=text=9132----<autogen-end>---- · xy=5,38 wh=92x32
- TextField `n94`  · data=text=9414----<autogen-end>---- · xy=6,107 wh=92x32
- Graph `n102`  · xy=6,72 wh=237x26
- TextField `n93`  · data=text=10041----<autogen-end>---- · xy=11,70 wh=225x29
- Graph `n104`  · xy=6,141 wh=238x26 · grp=n114
- TextField `txtNext`  · data=text=10121----<autogen-end>---- · xy=13,139 wh=124x29 · grp=n114
- TextField `txtNextTime`  · text=00:00:00 · xy=240,154 wh=78x29 · grp=n114
- Group `n114`  · xy=6,139 wh=238x29 · grp=n116 · gear=Disp:hasNext[有]
- Graph `n105`  · xy=5,139 wh=238x26 · grp=n108
- TextField `txtTime`  · text=00:00:00 · xy=240,152 wh=67x25 · grp=n108
- TextField `txtTimeDesc`  · data=text=10043----gearText=0,1-text_10043|text_10043----<autogen… · text=挑战剩余时间 · xy=7,142 wh=100x24 · grp=n108 · gear=Text:state
- Group `n108`  · xy=5,139 wh=238x27 · grp=n116
- Graph `n109`  · xy=5,166 wh=238x26 · grp=n112
- TextField `txtSoldier`  · text=12 · xy=239,179 wh=20x26 · grp=n112
- TextField `txtSoldierDesc`  · data=text=10044----<autogen-end>---- · xy=7,168 wh=68x24 · grp=n112
- Group `n112`  · xy=5,166 wh=238x26 · grp=n116
- Graph `n103`  · xy=5,192 wh=238x26 · grp=n113
- TextField `txtMyPoints`  · data=text=7641----<autogen-end>---- · xy=6,193 wh=68x24 · grp=n113
- TextField `txtMyPointsNum`  · text=99999 · xy=239,205 wh=49x26 · grp=n113
- Group `n113`  · xy=5,192 wh=238x26 · grp=n116
- Group `n116`  · xy=5,139 wh=238x79

---

## vi/ComBlackMountain  `snudau2y`

ctrl: `StartFight`[否,是] `Page`[讨伐流程,排行详情] `TaskState`[未接壤,破寨门,讨群贼,伐首领] `HaveUnion`[无联盟,有联盟] `ShowBottom`[讨伐奖励,联盟信息,排行页签] `RankInfo`[无,有]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x282 · rel→
- Image `n155`  · xy=0,-2 wh=250x287 · gear=Disp:TaskState[破寨门,讨群贼,伐首领]
- Button `btnTitle`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · icon=dx2ulg1zsi8xd · xy=3,3 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zsi8xd · xy=22,16 wh=30x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=共讨黑山 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n49`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n48`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n109`  · xy=11,79 wh=10x10 · grp=n46
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=53,83 wh=13x32 · grp=n46
- TextField `n45`  · data=text=1532----<autogen-end>---- · xy=35,83 wh=30x32 · grp=n46
- TextField `n51`  · data=text=8330----<autogen-end>---- · xy=60,69 wh=99x28 · grp=n46
- Group `n46`  · xy=11,67 wh=148x32 · grp=groupTarget
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n110`  · data=text=10627----<autogen-end>---- · xy=2,101 wh=104x29 · grp=groupState
- Image `n150`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,讨群贼,伐首领]
- Image `n149`  · xy=2,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[破寨门]
- Image `n153`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,讨群贼]
- Image `n154`  · xy=165,129 wh=86x26 · grp=groupState · gear=Disp:TaskState[伐首领]
- Image `n152`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[讨群贼]
- Image `n151`  · xy=84,129 wh=87x26 · grp=groupState · gear=Disp:TaskState[未接壤,破寨门,伐首领]
- TextField `n112`  · data=text=10628----<autogen-end>---- · xy=2,126 wh=81x29 · grp=groupState · gear=Color:TaskState
- TextField `n114`  · data=text=10629----<autogen-end>---- · xy=90,127 wh=76x29 · grp=groupState · gear=Color:TaskState
- TextField `n116`  · data=text=10630----<autogen-end>---- · xy=170,127 wh=80x29 · grp=groupState · gear=Color:TaskState
- Group `groupState`  · xy=2,101 wh=249x55 · grp=groupMain
- TextField `n118`  · data=text=10631----<autogen-end>---- · xy=2,154 wh=104x29 · grp=groupDetail
- Graph `n56`  · xy=1,181 wh=247x30 · grp=groupTime
- TextField `n55`  · data=text=12192----gearText=2,3-text_12192|text_12192-text_8184--… · text=讨伐期限： · xy=3,183 wh=104x29 · grp=groupTime · gear=Text:TaskState
- TextField `txtTime`  · xy=161,182 wh=83x29 · grp=groupTime · gear=Color:TaskState
- Group `groupTime`  · xy=1,181 wh=247x31 · grp=groupDetail
- Graph `n120`  · xy=1,212 wh=247x28 · grp=groupDetail
- TextField `n122`  · data=text=10624----<autogen-end>---- · xy=4,211 wh=104x29 · grp=groupDetail
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=125,212 wh=64x29 · grp=groupDetail · rel→txtScount
- TextField `txtScount`  · xy=190,212 wh=54x29 · grp=groupDetail
- Group `groupDetail`  · xy=1,154 wh=247x87 · grp=groupMain
- Graph `touchArea`  · xy=3,256 wh=244x24 · grp=btnReward
- Image `n128`  · xy=3,256 wh=244x24 · grp=btnReward
- TextField `reward`  · data=text=7290----<autogen-end>---- · xy=105,254 wh=76x26 · grp=btnReward
- Image `n130`  · xy=85,268 wh=23x18 · grp=btnReward
- Group `btnReward`  · xy=3,254 wh=244x26 · grp=groupMain · gear=Disp:HaveUnion[有联盟],Disp2:ShowBottom
- Component `comLianMeng`  · xy=16,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[破寨门,讨群贼,伐首领],Disp2:ShowBottom  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟讨伐 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n133`  · data=text=10626----<autogen-end>---- · xy=33,249 wh=184x28 · grp=groupMain · gear=Disp:HaveUnion[无联盟]
- Group `groupMain`  · xy=1,38 wh=250x242 · gear=Disp:Page[讨伐流程]
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,38 wh=244x149 · grp=groupInfo
- Graph `n139`  · xy=3,189 wh=244x26 · grp=groupInfo
- Image `n140`  · xy=125,187 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,202 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,202 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,202 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,38 wh=244x178 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Component `comNoInfo`  · xy=125,110 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,181 wh=124x29 · grp=groupNoInfo
- Image `n147`  · xy=24,162 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-35 wh=316x290 · gear=Disp:Page[排行详情],Disp2:RankInfo
- Button `btnStep`  · data=title=10634----<autogen-end>---- · title=基础信息 · xy=3,244 wh=121x34 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x34 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=121x34 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=基础信息 · xy=60,17 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=126,244 wh=121x33 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=121x33 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=121x33 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=60,16 wh=82x29 · rel→btnKill
- Group `groupBtn`  · xy=3,244 wh=244x34 · gear=Disp:TaskState[讨群贼,伐首领],Disp2:ShowBottom · rel→

---

## vi/ComCityRank  `snudau2x`

ctrl: `RankInfo`[否,是] `Page`[打城流程,伤害承伤排行,拆迁排行] `TaskState`[未占领,已宣战,破城门,打主殿] `relation`[是,否] `FirstReward`[有,无] `Condition`[未满足,已满足] `Union`[无联盟,有联盟] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x287 · rel→
- Image `n145`  · xy=0,0 wh=250x287 · gear=Disp:TaskState[已宣战,破城门,打主殿],Size:area
- List `listRank`  → item: `ui://dx2ulg1zsi8xg`  · xy=3,40 wh=244x163 · grp=groupInfo
- Graph `n83`  · xy=3,206 wh=244x26 · grp=groupInfo
- Image `n76`  · xy=125,203 wh=244x2 · grp=groupInfo
- TextField `txtMyRank`  · xy=18,218 wh=24x29 · grp=groupInfo
- TextField `txtMyName`  · data=text=1041----<autogen-end>---- · xy=36,218 wh=124x29 · grp=groupInfo
- TextField `txtMyNum`  · xy=244,218 wh=83x29 · grp=groupInfo
- Group `groupInfo`  · xy=3,40 wh=244x192 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comNoInfo`  · xy=125,109 wh=316x290 · grp=groupNoInfo  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoInfo
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoInfo
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoInfo
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoInfo
- TextField `labelNoInfo`  · data=text=7336----<autogen-end>---- · xy=125,180 wh=124x29 · grp=groupNoInfo
- Image `n84`  · xy=24,161 wh=202x38 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=-33,-36 wh=316x290 · grp=groupRank · gear=Disp:RankInfo[否]
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=125,250 wh=244x40 · grp=groupRank  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,4 wh=244x29 · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=117,2 wh=10x32 · rel→btnRefresh
- Group `groupRank`  · xy=-33,-36 wh=316x306 · gear=Disp:Page[伤害承伤排行,2,拆迁排行]
- Button `btnTitle`  · data=title=8470----<autogen-end>---- · title=攻城略地 · icon=dx2ulg1zwexcu1c · xy=3,4 wh=158x32  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=0,0 wh=158x32 · grp=groupTitle
  - extGLoader `icon`  · icon=dx2ulg1zwexcu1c · xy=22,16 wh=38x30 · grp=groupTitle
  - TextField `title`  · data=text=8358----<autogen-end>---- · text=攻城略地 · xy=38,1 wh=111x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=158x32
- Graph `n92`  · xy=2,65 wh=246x36 · grp=groupTarget
- TextField `n93`  · data=text=8329----<autogen-end>---- · xy=4,38 wh=104x29 · grp=groupTarget
- Graph `n99`  · xy=12,78 wh=10x10 · grp=groupTarget
- TextField `n95`  · data=text=1532----<autogen-end>---- · xy=35,83 wh=30x32 · grp=n97
- TextField `txtLv`  · data=text=3792----<autogen-end>---- · xy=57,83 wh=15x32 · grp=n97
- Group `n97`  · xy=20,67 wh=45x32 · grp=groupTarget · gear=XY:area
- TextField `n96`  · data=text=1380----<autogen-end>---- · xy=98,83 wh=68x32 · grp=n149
- TextField `txtJian`  · xy=152,83 wh=47x32 · grp=n149
- Group `n149`  · xy=64,67 wh=111x32 · grp=groupTarget · gear=XY:area
- Group `groupTarget`  · xy=2,38 wh=246x63 · grp=groupMain
- TextField `n101`  · data=text=10618----<autogen-end>---- · xy=2,98 wh=104x29 · grp=groupState
- Image `n137`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,破城门,打主殿]
- Image `n138`  · xy=1,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[已宣战]
- Image `n141`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,打主殿]
- Image `n140`  · xy=83,126 wh=87x26 · grp=groupState · gear=Disp:TaskState[破城门]
- Image `n143`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[打主殿]
- Image `n142`  · xy=164,126 wh=86x26 · grp=groupState · gear=Disp:TaskState[未占领,已宣战,破城门]
- TextField `n106`  · data=text=10619----<autogen-end>---- · text=盟宣战 · xy=1,124 wh=78x27 · grp=groupState · gear=Color:TaskState,Text:area
- TextField `n107`  · data=text=10620----<autogen-end>---- · text=破城门 · xy=87,124 wh=75x28 · grp=groupState · gear=Color:TaskState,Text:area
- TextField `n108`  · data=text=10621----<autogen-end>---- · text=攻主殿 · xy=168,125 wh=81x26 · grp=groupState · gear=Color:TaskState,Text:area
- Group `groupState`  · xy=1,98 wh=249x54 · grp=groupMain
- TextField `n109`  · data=text=10622----<autogen-end>---- · xy=4,151 wh=104x29 · grp=groupDetail
- Graph `n110`  · xy=2,178 wh=246x28 · grp=groupDetail
- Graph `n116`  · xy=2,207 wh=246x28 · grp=groupDetail
- TextField `n117`  · data=text=12193----gearText=1,2,3-text_12193|text_12191|text_1219… · text=宣战条件： · xy=5,177 wh=137x29 · grp=groupDetail · gear=Text:TaskState
- TextField `n118`  · data=text=10624----<autogen-end>---- · xy=6,206 wh=104x29 · grp=groupDetail
- TextField `txtCondition`  · data=text=8874----gearText=0-text_8874-text_10625----<autogen-end… · text=未满足 · xy=167,177 wh=82x29 · grp=groupDetail · gear=Disp:TaskState[未占领,4],Color:Condition,Text:Condition
- TextField `txtSlv`  · data=text=12194----<autogen-end>---- · xy=109,209 wh=68x24 · grp=groupDetail
- TextField `txtScount`  · xy=176,206 wh=68x29 · grp=groupDetail
- TextField `txtTime`  · xy=146,177 wh=98x29 · grp=groupDetail · gear=Disp:TaskState[已宣战,破城门,打主殿],Color:TaskState
- Group `groupDetail`  · xy=2,151 wh=247x84 · grp=groupMain
- Graph `touchArea`  · xy=3,260 wh=244x24 · grp=btnFirstReward
- Image `n144`  · xy=3,260 wh=243x28 · grp=btnFirstReward · gear=Look:FirstReward
- TextField `reward`  · data=text=4060----<autogen-end>---- · xy=76,259 wh=122x26 · grp=btnFirstReward · gear=Color:FirstReward
- Image `n122`  · xy=60,273 wh=23x18 · grp=btnFirstReward · gear=Color:FirstReward
- Group `btnFirstReward`  · xy=3,259 wh=244x29 · grp=groupMain · gear=Disp:TaskState[未占领,4],Disp2:Union
- Image `n147`  · xy=3,247 wh=244x30 · grp=groupMain · gear=Disp:TaskState[已宣战]
- Component `comLianMeng`  · xy=13,247 wh=224x29 · grp=groupMain · gear=Disp:TaskState[已宣战,破城门,打主殿]  · ctrl: `relation`[友盟,敌盟] `TeamCount`[否,是] `Type`[攻城,讨贼]
  - Image `n132`  · xy=10,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - Image `n133`  · xy=204,9 wh=10x10 · grp=comLianMeng · rel→comLianMeng
  - TextField `txtLM`  · xy=30,0 wh=40x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - TextField `txtLMname`  · xy=70,0 wh=124x29 · grp=grouptxt · gear=Disp:TeamCount[否],Color:relation
  - Group `grouptxt`  · xy=30,0 wh=164x29 · grp=comLianMeng · rel→comLianMeng
  - Group `comLianMeng`  · xy=10,0 wh=204x29
  - TextField `n134`  · data=text=10632----gearText=1-text_10633-text_10632----<autogen-e… · text=多联盟宣战 · xy=29,-1 wh=165x34 · gear=Disp:TeamCount[是],Color:relation,Text:Type
- TextField `n135`  · data=text=10626----<autogen-end>---- · xy=34,259 wh=184x28 · grp=groupMain · gear=Disp:Union[无联盟],XY:area,Disp2:TaskState
- Group `groupMain`  · xy=1,38 wh=249x250 · gear=Disp:Page[打城流程]
- Button `btnStep`  · data=title=9634----<autogen-end>---- · title=攻城进度 · xy=3,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnStep
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnStep
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=攻城进度 · xy=40,21 wh=82x29 · rel→btnStep
- Button `btnKill`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=85,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnKill
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnKill
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=伤害承伤 · xy=40,21 wh=82x29 · rel→btnKill
- Button `btnChaiqian`  · data=title=13745----<autogen-end>---- · title=部曲攻城 · xy=167,240 wh=80x42 · grp=groupBtn · gear=Disp:relation[是],Size:relation  · ctrl: `button`[up,down]
  - Image `n4`  · xy=0,0 wh=80x42 · gear=Disp:button[down] · rel→btnChaiqian
  - Image `n5`  · xy=0,0 wh=80x42 · gear=Disp:button[up,2,3] · rel→btnChaiqian
  - TextField `title`  · data=text=1581----<autogen-end>---- · text=部曲攻城 · xy=40,21 wh=82x29 · rel→btnChaiqian
- Group `groupBtn`  · xy=3,240 wh=244x42 · gear=Disp:TaskState[破城门,打主殿],XY:area · rel→

---

## vi/MainAct1015  `nn5eau30`

ctrl: `OpenClose`[开,关] `Exchange`[隐藏,显示]
trans: `open` `close`
- Component `comAct1015`  · xy=28,150 wh=250x233 · gear=Disp:OpenClose[开] · rel→bgTaskbar,  · ctrl: `state`[未开启,已开启] `hasNext`[无,有] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `bgTaskbar`  · xy=0,0 wh=250x232 · rel→n116
  - Button `btnTitle`  · data=title=9838----<autogen-end>---- · title=兵临城下 · icon=dx2ulg1zkazrau21 · xy=3,4 wh=170x32  · ctrl: `button`[up,down,over,selectedOver] `area`[cn,zh,vi,th,en,kr,jp]
    - Image `n1`  · xy=0,0 wh=170x32 · grp=groupTitle · gear=Size:area
    - extGLoader `icon`  · icon=dx2ulg1zkazrau21 · xy=22,16 wh=26x24 · grp=groupTitle
    - TextField `title`  · data=text=8358----<autogen-end>---- · text=兵临城下 · xy=38,1 wh=64x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=216x32
  - Image `n99`  · xy=120,0 wh=50x50 · gear=XY:area
  - TextField `n92`  · data=text=9132----<autogen-end>---- · xy=5,38 wh=92x32
  - TextField `n94`  · data=text=9414----<autogen-end>---- · xy=6,107 wh=92x32
  - Graph `n102`  · xy=6,72 wh=237x26
  - TextField `n93`  · data=text=10041----<autogen-end>---- · xy=11,70 wh=225x29
  - Graph `n104`  · xy=6,141 wh=238x26 · grp=n114
  - TextField `txtNext`  · data=text=10121----<autogen-end>---- · xy=13,139 wh=124x29 · grp=n114
  - TextField `txtNextTime`  · text=00:00:00 · xy=240,154 wh=78x29 · grp=n114
  - Group `n114`  · xy=6,139 wh=238x29 · grp=n116 · gear=Disp:hasNext[有]
  - Graph `n105`  · xy=5,140 wh=238x26 · grp=n108
  - TextField `txtTime`  · text=00:00:00 · xy=240,153 wh=78x29 · grp=n108
  - TextField `txtTimeDesc`  · data=text=10043----gearText=0,1-text_10043|text_10043----<autogen… · text=挑战剩余时间 · xy=11,139 wh=124x29 · grp=n108 · gear=Text:state
  - Group `n108`  · xy=5,139 wh=238x29 · grp=n116
  - Graph `n109`  · xy=5,169 wh=238x26 · grp=n112
  - TextField `txtSoldier`  · text=12 · xy=239,182 wh=22x29 · grp=n112
  - TextField `txtSoldierDesc`  · data=text=10044----<autogen-end>---- · xy=11,168 wh=84x29 · grp=n112
  - Group `n112`  · xy=5,168 wh=238x29 · grp=n116
  - Graph `n103`  · xy=5,199 wh=238x26 · grp=n113
  - TextField `txtMyPoints`  · data=text=7641----<autogen-end>---- · xy=12,197 wh=84x29 · grp=n113
  - TextField `txtMyPointsNum`  · text=99999 · xy=239,212 wh=54x29 · grp=n113
  - Group `n113`  · xy=5,197 wh=238x29 · grp=n116
  - Group `n116`  · xy=5,139 wh=238x87
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32
  - Image `n5`  · xy=20,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=dx2ulg1zkazrau20 · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=dx2ulg1zkazrau20 · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=193,139 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

