# Truck  `pw578g7h`

## Assets

- **Atlas**: ``
- **Image**: `bg_bl`, `bg_black2`, `bg_cs`, `bg_list`, `bg_shuzi`, `bg_soldier_fenpei`, `bg_title1`, `bg_xinxi`, `bg_yubeibing3`, `bg_zc`, `btn_down`, `btn_max`, `btn_title0`, `btn_turn`, `btn_yunshu`, `icon_bl`, `icon_chufadi`, `icon_dd`, `icon_jiantou`, `icon_sj`, `icon_star`, `icon_task`, `icon_yubeibing_bg`, `icon_yubeibing1`, `img_hw`, `img_yubeibing1`, `img_yubeibing2`, `img_yubeibing3`, `line_xinxi`

---

## ButtonChange  `kd7y1a`

ctrl: `button`[up,down,over,selectedOver]
- Image `n10`  · xy=0,0 wh=126x32
- TextField `n11`  · data=text=7433----<autogen-end>---- · xy=78,16 wh=84x29

---

## ButtonMax  `kd7y1b`

ctrl: `button`[up,down,over,selectedOver]
- Image `n10`  · xy=0,0 wh=118x46

---

## ButtonStart  `kd7y19`

ctrl: `button`[up,down,over,selectedOver] `up`[up,down]
- Image `n7`  · xy=0,0 wh=293x34
- Image `n9`  · xy=268,18 wh=16x9 · gear=Look:up

---

## ComBuildIcon  `jbm3o`

ctrl: `BuildType`[主城,营寨,关隘,连营] `GateType`[关隘,渡口] `Name`[否,是]
- Graph `range`  · xy=0,0 wh=180x180 · gear=Size:Name
- extGLoader `imgIcon`  · data=gearIcon=0,1,2,5-ui://hz0pqm7numf2lm8a09|ui://hz0pqm7nnfg9ip… · icon=hz0pqm7numf2lm8a09 · xy=0,0 wh=180x180 · gear=Disp:BuildType[主城,营寨,连营],Icon:BuildType,Disp2:Name
- extGLoader `imgGate`  · data=gearIcon=0,1-ui://hz0pqm7nmo4wipkfsp|ui://hz0pqm7nmo4wipkfsp… · icon=hz0pqm7nmo4wipkfsp · xy=0,0 wh=180x180 · gear=Disp:BuildType[关隘],Icon:GateType,Disp2:Name
- extGLoader `imgName`  · data=gearIcon=0-ui://pw578g7hnq0sw----<autogen-end>---- · icon=pw578g7hnq0sw · xy=28,12 wh=56x24 · grp=groupName · gear=Icon:BuildType
- TextField `labelName`  · data=text=6450----gearText=1,2,5-text_5633|text_3375|text_6450-te… · text=主城 · xy=28,12 wh=44x29 · grp=groupName · gear=Disp:BuildType[主城,营寨,连营],Color:BuildType,Text:BuildType
- TextField `labelGate`  · data=text=3375----gearText=1-text_6410-text_3375----<autogen-end>… · text=关隘 · xy=28,12 wh=24x29 · grp=groupName · gear=Disp:BuildType[关隘],Text:GateType
- Group `groupName`  · xy=0,-2 wh=56x29 · gear=Disp:Name[是]

---

## ComBuildInfo  `vbhw8`

ctrl: `Choose`[否,是] `State`[默认,无预备兵,非相邻州]
- Image `imgBg`  · xy=0,0 wh=286x68
- Component `n142`  · xy=37,20 wh=56x24 · rel→range  · ctrl: `BuildType`[主城,营寨,关隘,连营] `GateType`[关隘,渡口] `Name`[否,是]
  - Graph `range`  · xy=0,0 wh=56x24 · gear=Size:Name
  - extGLoader `imgIcon`  · data=gearIcon=0,1,2,5-ui://hz0pqm7numf2lm8a09|ui://hz0pqm7nnfg9ip… · icon=hz0pqm7numf2lm8a09 · xy=0,0 wh=180x180 · gear=Disp:BuildType[主城,营寨,连营],Icon:BuildType,Disp2:Name
  - extGLoader `imgGate`  · data=gearIcon=0,1-ui://hz0pqm7nmo4wipkfsp|ui://hz0pqm7nmo4wipkfsp… · icon=hz0pqm7nmo4wipkfsp · xy=0,0 wh=180x180 · gear=Disp:BuildType[关隘],Icon:GateType,Disp2:Name
  - extGLoader `imgName`  · data=gearIcon=0-ui://pw578g7hnq0sw----<autogen-end>---- · icon=pw578g7hnq0sw · xy=28,12 wh=56x24 · grp=groupName · gear=Icon:BuildType
  - TextField `labelName`  · data=text=6450----gearText=1,2,5-text_5633|text_3375|text_6450-te… · text=主城 · xy=28,12 wh=44x29 · grp=groupName · gear=Disp:BuildType[主城,营寨,连营],Color:BuildType,Text:BuildType
  - TextField `labelGate`  · data=text=3375----gearText=1-text_6410-text_3375----<autogen-end>… · text=关隘 · xy=28,12 wh=24x29 · grp=groupName · gear=Disp:BuildType[关隘],Text:GateType
  - Group `groupName`  · xy=0,-2 wh=56x29 · gear=Disp:Name[是]
- TextField `txtName`  · data=text=1315----<autogen-end>---- · xy=65,20 wh=44x29
- Image `n138`  · xy=20,50 wh=32x32
- TextField `txtSoldier`  · xy=32,50 wh=60x29 · gear=Color:State
- Image `imgChoose`  · xy=-3,-3 wh=292x74 · gear=Disp:Choose[是]

---

## ComMoveProgress  `vbhw6`

- Slider `ProgressBarNum`  · xy=77,20 wh=510x8 · grp=groupProgress
  - Image `Bg`  · xy=0,0 wh=510x8 · rel→ProgressBarNum
  - Image `bar`  · xy=0,0 wh=510x8 · rel→ProgressBarNum
  - Button `grip`  · xy=491,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnSub`  · xy=31,24 wh=62x62 · grp=groupProgress  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnSub
- Button `btnAdd`  · xy=635,24 wh=62x62 · grp=groupProgress  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnAdd
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnAdd
- Group `groupProgress`  · xy=2,-5 wh=662x58 · grp=groupSoldierInfo
- Button `btnMax`  · xy=727,24 wh=118x46 · grp=groupSoldierInfo  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n10`  · xy=0,0 wh=118x46
- Group `groupSoldierInfo`  · xy=2,-5 wh=784x58

---

## ComSoldierProgress  `vbhw1`

- Image `imgBg`  · xy=67,67 wh=134x134 · grp=groupAddTroop
- Image `n183`  · xy=29,32 wh=74x46 · grp=groupAddTroop
- extGLoader `imgIcon`  · icon=pw578g7htgr8n · xy=66,64 wh=30x28 · grp=groupAddTroop
- Image `imgBgNum`  · xy=-4,106 wh=142x20 · grp=groupAddTroop · rel→txtValue
- ProgressBar `progressDisable`  · xy=-1,-9 wh=134x134 · grp=groupAddTroop
  - Image `bar`  · xy=0,0 wh=134x134
- ProgressBar `progressUse`  · xy=-1,-9 wh=134x134 · grp=groupAddTroop
  - Image `bar`  · xy=0,0 wh=134x134
- TextField `labelTitle`  · data=text=5133----<autogen-end>---- · xy=67,88 wh=64x29 · grp=groupAddTroop
- TextField `txtValue`  · xy=67,116 wh=133x29 · grp=groupAddTroop
- Group `groupAddTroop`  · xy=-4,-9 wh=142x143

---

## ComTip  `kwvcr`

- Image `n3`  · xy=8,-32 wh=12x16
- Image `n2`  · xy=-72,-112 wh=270x81
- TextField `txtTopLimit`  · data=text=7388----<autogen-end>---- · xy=-61,-104 wh=144x29
- TextField `txtTopLimitNum`  · xy=133,-104 wh=54x29
- TextField `txtOutside`  · data=text=7389----<autogen-end>---- · xy=-61,-69 wh=144x29
- TextField `txtOutsideNum`  · xy=142,-69 wh=45x29

---

## ProgressTroopsLimit  `kwvcq`

- Image `bar`  · xy=0,0 wh=134x134

---

## ProgressTroopsNum  `vbhw4`

- Image `bar`  · xy=0,0 wh=134x134

---

## Transport  `vbhw0`

ctrl: `IfMax`[否,是] `showTip`[否,是] `IfYbbChange`[否,是] `ChangeStart`[否,是] `cd`[否,是]
- Label `comBg`  · title=运兵 · xy=0,0 wh=1280x720 · rel→  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→comBg
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→comBg
  - TextField `title`  · text=运兵 · xy=607,82 wh=64x42 · rel→comBg
  - Button `close`  · xy=1030,68 wh=68x68 · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→comBg
- Image `n221`  · xy=217,138 wh=847x284 · grp=Main
- Image `n149`  · xy=217,138 wh=323x285 · grp=groupStart
- Image `n215`  · xy=274,344 wh=209x32 · grp=groupStart
- Button `btnChangeStart`  · xy=231,148 wh=293x34 · grp=groupStart  · ctrl: `button`[up,down,over,selectedOver] `up`[up,down]
  - Image `n7`  · xy=0,0 wh=293x34
  - Image `n9`  · xy=268,18 wh=16x9 · gear=Look:up
- Image `n151`  · xy=230,148 wh=34x34 · grp=groupStart
- TextField `labelStart`  · data=text=7431----<autogen-end>---- · xy=247,164 wh=26x32 · grp=groupStart
- TextField `txtStart`  · data=text=2392----<autogen-end>---- · xy=377,165 wh=52x34 · grp=groupStart
- Image `n153`  · xy=364,266 wh=148x148 · grp=groupStart
- Component `comBuildStart`  · xy=372,265 wh=180x180 · grp=groupStart · rel→range  · ctrl: `BuildType`[主城,营寨,关隘,连营] `GateType`[关隘,渡口] `Name`[否,是]
  - Graph `range`  · xy=0,0 wh=180x180 · gear=Size:Name
  - extGLoader `imgIcon`  · data=gearIcon=0,1,2,5-ui://hz0pqm7numf2lm8a09|ui://hz0pqm7nnfg9ip… · icon=hz0pqm7numf2lm8a09 · xy=0,0 wh=180x180 · gear=Disp:BuildType[主城,营寨,连营],Icon:BuildType,Disp2:Name
  - extGLoader `imgGate`  · data=gearIcon=0,1-ui://hz0pqm7nmo4wipkfsp|ui://hz0pqm7nmo4wipkfsp… · icon=hz0pqm7nmo4wipkfsp · xy=0,0 wh=180x180 · gear=Disp:BuildType[关隘],Icon:GateType,Disp2:Name
  - extGLoader `imgName`  · data=gearIcon=0-ui://pw578g7hnq0sw----<autogen-end>---- · icon=pw578g7hnq0sw · xy=28,12 wh=56x24 · grp=groupName · gear=Icon:BuildType
  - TextField `labelName`  · data=text=6450----gearText=1,2,5-text_5633|text_3375|text_6450-te… · text=主城 · xy=28,12 wh=44x29 · grp=groupName · gear=Disp:BuildType[主城,营寨,连营],Color:BuildType,Text:BuildType
  - TextField `labelGate`  · data=text=3375----gearText=1-text_6410-text_3375----<autogen-end>… · text=关隘 · xy=28,12 wh=24x29 · grp=groupName · gear=Disp:BuildType[关隘],Text:GateType
  - Group `groupName`  · xy=0,-2 wh=56x29 · gear=Disp:Name[是]
- Image `n156`  · xy=295,360 wh=20x22 · grp=groupStart
- TextField `txtStartYbb`  · xy=473,359 wh=59x32 · grp=groupStartYbb
- TextField `n158`  · data=text=4037----<autogen-end>---- · xy=485,359 wh=15x32 · grp=groupStartYbb · gear=Disp:IfYbbChange[是]
- TextField `txtYbbSub`  · xy=530,359 wh=48x32 · grp=groupStartYbb · gear=Disp:IfYbbChange[是]
- Group `groupStartYbb`  · xy=414,343 wh=59x32 · grp=groupStart · rel→n215
- Image `n154`  · xy=293,391 wh=20x22 · grp=groupStart
- TextField `txtStartPos`  · xy=472,390 wh=151x32 · grp=groupStart
- Group `groupStart`  · xy=217,138 wh=323x285 · grp=Main
- Image `n162`  · xy=743,138 wh=323x286 · grp=groupEnd
- Image `n217`  · xy=799,344 wh=209x32 · grp=groupEnd
- Image `n163`  · xy=903,165 wh=293x34 · grp=groupEnd
- TextField `txtEnd`  · data=text=5633----<autogen-end>---- · xy=903,165 wh=52x34 · grp=groupEnd
- Image `n164`  · xy=756,148 wh=34x34 · grp=groupEnd
- TextField `labelEnd`  · data=text=7432----<autogen-end>---- · xy=774,165 wh=26x32 · grp=groupEnd
- Image `n166`  · xy=908,265 wh=148x148 · grp=groupEnd
- Component `comBuildEnd`  · xy=915,265 wh=180x180 · grp=groupEnd · rel→range  · ctrl: `BuildType`[主城,营寨,关隘,连营] `GateType`[关隘,渡口] `Name`[否,是]
  - Graph `range`  · xy=0,0 wh=180x180 · gear=Size:Name
  - extGLoader `imgIcon`  · data=gearIcon=0,1,2,5-ui://hz0pqm7numf2lm8a09|ui://hz0pqm7nnfg9ip… · icon=hz0pqm7numf2lm8a09 · xy=0,0 wh=180x180 · gear=Disp:BuildType[主城,营寨,连营],Icon:BuildType,Disp2:Name
  - extGLoader `imgGate`  · data=gearIcon=0,1-ui://hz0pqm7nmo4wipkfsp|ui://hz0pqm7nmo4wipkfsp… · icon=hz0pqm7nmo4wipkfsp · xy=0,0 wh=180x180 · gear=Disp:BuildType[关隘],Icon:GateType,Disp2:Name
  - extGLoader `imgName`  · data=gearIcon=0-ui://pw578g7hnq0sw----<autogen-end>---- · icon=pw578g7hnq0sw · xy=28,12 wh=56x24 · grp=groupName · gear=Icon:BuildType
  - TextField `labelName`  · data=text=6450----gearText=1,2,5-text_5633|text_3375|text_6450-te… · text=主城 · xy=28,12 wh=44x29 · grp=groupName · gear=Disp:BuildType[主城,营寨,连营],Color:BuildType,Text:BuildType
  - TextField `labelGate`  · data=text=3375----gearText=1-text_6410-text_3375----<autogen-end>… · text=关隘 · xy=28,12 wh=24x29 · grp=groupName · gear=Disp:BuildType[关隘],Text:GateType
  - Group `groupName`  · xy=0,-2 wh=56x29 · gear=Disp:Name[是]
- Image `n168`  · xy=821,360 wh=20x22 · grp=groupEnd
- TextField `txtEndYbb`  · xy=998,358 wh=59x32 · grp=groupEndYbb
- TextField `n170`  · data=text=2969----<autogen-end>---- · xy=1010,358 wh=15x32 · grp=groupEndYbb · gear=Disp:IfYbbChange[是]
- TextField `txtYbbAdd`  · xy=1055,358 wh=48x32 · grp=groupEndYbb · gear=Disp:IfYbbChange[是]
- Group `groupEndYbb`  · xy=939,342 wh=59x32 · grp=groupEnd · rel→n217
- Image `n167`  · xy=819,391 wh=20x22 · grp=groupEnd
- TextField `txtEndPos`  · xy=997,389 wh=151x32 · grp=groupEnd
- Group `groupEnd`  · xy=743,138 wh=323x286 · grp=Main
- Image `n174`  · xy=641,270 wh=148x148 · grp=groupChange
- Image `n120`  · xy=645,268 wh=61x47 · grp=groupChange
- Button `btnChange`  · data=title=7433----<autogen-end>---- · title=转换方向 · xy=641,340 wh=126x32 · grp=groupChange  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n10`  · xy=0,0 wh=126x32
  - TextField `n11`  · data=text=7433----<autogen-end>---- · xy=78,16 wh=84x29
- Group `groupChange`  · xy=567,196 wh=148x159 · grp=Main
- Image `imgBg`  · xy=217,425 wh=847x127 · grp=groupMain
- Graph `n220`  · xy=641,431 wh=1x42 · grp=groupMain
- Graph `n218`  · xy=222,474 wh=838x1 · grp=groupMain
- TextField `labelTransport`  · data=text=6583----<autogen-end>---- · xy=239,452 wh=104x29 · grp=groupTransport
- Button `buttonLimit`  · xy=350,453 wh=56x56 · grp=groupTransport  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→buttonLimit
- Graph `imgTextBoxBg`  · xy=522,452 wh=212x37 · grp=groupTransport
- RichTextField `textboxNum`  · xy=459,438 wh=74x29 · grp=groupTransport
- Button `n142`  · xy=522,453 wh=212x30 · grp=groupTransport  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=16,5 wh=16x20 · gear=Disp:button[] · rel→n142
- TextField `n177`  · data=text=3221----<autogen-end>---- · xy=536,452 wh=12x29 · grp=groupTransport
- TextField `txtYbbMax`  · xy=539,452 wh=73x29 · grp=groupTransport
- Graph `rangeMask`  · xy=426,437 wh=214x34 · grp=groupTransport · gear=Disp:IfMax[是] · rel→imgTextBoxBg
- Group `groupTransport`  · xy=239,425 wh=401x56 · grp=groupMain
- Component `comMoveProgress`  · xy=243,487 wh=794x48 · grp=groupMain · gear=Look:IfMax
  - Slider `ProgressBarNum`  · xy=77,20 wh=510x8 · grp=groupProgress
    - Image `Bg`  · xy=0,0 wh=510x8 · rel→ProgressBarNum
    - Image `bar`  · xy=0,0 wh=510x8 · rel→ProgressBarNum
    - Button `grip`  · xy=491,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
      - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
  - Button `btnSub`  · xy=31,24 wh=62x62 · grp=groupProgress  · ctrl: `button`[up,down,disable]
    - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnSub
  - Button `btnAdd`  · xy=635,24 wh=62x62 · grp=groupProgress  · ctrl: `button`[up,down,disable]
    - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnAdd
    - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnAdd
  - Group `groupProgress`  · xy=2,-5 wh=662x58 · grp=groupSoldierInfo
  - Button `btnMax`  · xy=727,24 wh=118x46 · grp=groupSoldierInfo  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n10`  · xy=0,0 wh=118x46
  - Group `groupSoldierInfo`  · xy=2,-5 wh=784x58
- TextField `labelCd`  · data=text=7744----<autogen-end>---- · xy=660,452 wh=104x29 · grp=groupCd
- RichTextField `txtCd`  · text=每8小时可进行一次兵力部署 · xy=762,452 wh=254x29 · grp=groupCd
- Group `groupCd`  · xy=660,437 wh=356x29 · grp=groupMain
- Group `groupMain`  · xy=217,425 wh=847x127 · grp=Main
- Button `btnComfirm`  · data=title=6584----<autogen-end>---- · title=确认运输 · xy=641,595 wh=428x68 · grp=Main · gear=Look:cd  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=428x68 · gear=Disp:Button[disable] · rel→btnComfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=428x68 · gear=Disp:Button[up,down] · rel→btnComfirm
  - TextField `title`  · text=确认运输 · xy=214,34 wh=398x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=415,12 wh=0x0 · rel→btnComfirm
- Group `Main`  · xy=217,138 wh=849x491 · rel→
- Graph `rangeTouch`  · xy=0,0 wh=1280x720 · gear=Disp:showTip[是] · rel→
- Component `ComTip`  · xy=350,454 wh=0x0 · gear=Disp:showTip[是] · rel→buttonLimit
  - Image `n3`  · xy=8,-32 wh=12x16
  - Image `n2`  · xy=-72,-112 wh=270x81
  - TextField `txtTopLimit`  · data=text=7388----<autogen-end>---- · xy=-61,-104 wh=144x29
  - TextField `txtTopLimitNum`  · xy=133,-104 wh=54x29
  - TextField `txtOutside`  · data=text=7389----<autogen-end>---- · xy=-61,-69 wh=144x29
  - TextField `txtOutsideNum`  · xy=142,-69 wh=45x29
- Graph `rangeClose`  · xy=0,0 wh=1280x720 · gear=Disp:ChangeStart[是] · rel→
- Image `n190`  · xy=378,184 wh=292x291 · grp=groupChangeStart · rel→listBuild
- List `listBuild`  → item: `ui://pw578g7hvbhw8`  · xy=378,188 wh=286x245 · grp=groupChangeStart
- Image `n191`  · xy=235,436 wh=286x36 · grp=groupYbbOutside
- TextField `labelOutYbb`  · data=text=7436----<autogen-end>---- · xy=239,455 wh=124x29 · grp=groupYbbOutside
- TextField `txtOutYbbNow`  · xy=439,454 wh=73x29 · grp=groupOutYbb
- TextField `n196`  · data=text=3221----<autogen-end>---- · xy=442,454 wh=12x29 · grp=groupOutYbb
- TextField `txtOutYbbMax`  · xy=518,454 wh=73x29 · grp=groupOutYbb
- Group `groupOutYbb`  · xy=366,439 wh=152x29 · grp=groupYbbOutside · rel→n191
- Group `groupYbbOutside`  · xy=235,436 wh=286x36 · grp=groupChangeStart · rel→n190
- Group `groupChangeStart`  · xy=232,184 wh=292x291 · gear=Disp:ChangeStart[是] · rel→btnChangeStart

---

