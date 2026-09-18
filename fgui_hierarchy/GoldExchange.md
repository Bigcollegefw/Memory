# GoldExchange  `swrixcv0`

## Assets

- **Atlas**: ``
- **Image**: `bg_jiantou`, `bg_qh`, `bg_wudi`, `en/bg_qh`, `vi/bg_qh`

---

## Btn_exchange  `arct4`

ctrl: `button`[up,down,over,selectedOver]
- Image `n1`  · xy=16,32 wh=28x106
- Image `n0`  · xy=7,10 wh=46x46

---

## en/Btn_exchange  `ltyz6`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=23,17 wh=106x28
- Image `n0`  · xy=1,8 wh=46x46

---

## GoldExchange  `q3ua0`

ctrl: `type`[翠玉,珠宝] `area`[cn,zh,vi,th,en,kr,jp]
- Label `comBg`  · data=title=2947----<autogen-end>---- · title=元宝兑换 · xy=-296,-145 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→comBg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=元宝兑换 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `n28`  · xy=156,71 wh=122x132
- Image `imgRealGold_01`  · xy=164,82 wh=114x114 · gear=Disp:type[翠玉]
- Image `imgZhuBao_01`  · xy=166,80 wh=114x114 · gear=Disp:type[珠宝]
- TextField `txtRealGoldNum`  · data=text=8681----<autogen-end>---- · xy=218,169 wh=29x32
- Image `n27`  · xy=402,71 wh=122x132
- Image `imgGold_01`  · xy=419,89 wh=112x112
- TextField `txtGoldNum`  · data=text=8681----<autogen-end>---- · xy=450,170 wh=29x32
- Image `imgArrow`  · xy=305,122 wh=78x42
- TextField `txtExchangeRate`  · data=text=1702----<autogen-end>---- · xy=328,156 wh=32x36
- Graph `n35`  · xy=94,215 wh=496x40
- TextField `txtExchangeTips`  · data=text=2950----<autogen-end>---- · xy=106,219 wh=158x32
- Image `bgCnt`  · xy=435,215 wh=155x40
- RichTextField `inputCnt`  · xy=514,235 wh=111x34
- Slider `prgbarNum`  · xy=157,280 wh=372x8
  - Image `Bg`  · xy=0,0 wh=372x8 · rel→prgbarNum
  - Image `bar`  · xy=0,0 wh=193x8 · rel→prgbarNum
  - Button `grip`  · xy=174,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnNumMinus`  · xy=87,255 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumMinus
- Button `btnNumAdd`  · xy=538,255 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumAdd
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnNumAdd
- Button `btnConfirm`  · data=title=1647----<autogen-end>---- · title=确认兑换 · xy=184,336 wh=320x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=320x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=320x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=确认兑换 · xy=160,34 wh=290x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=307,12 wh=0x0 · rel→btnConfirm
- RichTextField `txtCost`  · data=text=1560----<autogen-end>---- · xy=273,309 wh=70x32 · grp=groupCost
- extGLoader `imgZhuBao`  · data=gearIcon=0-ui://hz0pqm7nq3ua1w9zoja----<autogen-end>---- · icon=hz0pqm7nq3ua1w9zoja · xy=347,308 wh=35x35 · grp=groupCost · gear=Icon:type
- RichTextField `txtCostNum`  · data=text=8681----<autogen-end>---- · xy=385,325 wh=29x32 · grp=groupCost
- Group `groupCost`  · xy=273,308 wh=141x35
- Button `btnEx`  · xy=107,62 wh=60x140 · grp=groupEx · gear=XY:area  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=16,32 wh=28x106
  - Image `n0`  · xy=7,10 wh=46x46
- TextField `itemName`  · data=text=8880----gearText=0,1-text_8880|text_10998----<autogen-e… · text=翠玉 · xy=124,110 wh=26x94 · grp=groupEx · gear=XY:area,Size:area,Text:type
- Group `groupEx`  · xy=107,62 wh=60x140

---

## StrengthView  `q3ua1`

ctrl: `StrengDes`[隐藏,显示]
- Label `comBg`  · data=title=1198----<autogen-end>---- · title=体力 · xy=-240,-60 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→comBg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=体力 · xy=639,172 wh=64x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=678,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `imgIcon`  · xy=178,173 wh=30x30
- ProgressBar `progressStreng`  · xy=207,185 wh=420x10
  - Image `n0`  · xy=0,0 wh=421x10 · rel→progressStreng
  - Image `bar`  · xy=3,2 wh=415x4
- TextField `txtPrice`  · data=text=8681----<autogen-end>---- · xy=395,166 wh=31x34 · grp=groupprice
- TextField `txtPriceMax`  · data=text=8711----<autogen-end>---- · xy=435,166 wh=40x34 · grp=groupprice
- Group `groupprice`  · xy=364,149 wh=71x34
- List `listItem`  → item: `ui://h9adscsmlrq14`  · xy=107,230 wh=604x257
- Component `ComPowerDes`  · xy=57,220 wh=280x192 · gear=Disp:StrengDes[显示]  · ctrl: `IfFull`[否,是,无法恢复]
  - TextField `labelDes`  · data=text=7455----<autogen-end>---- · xy=-1,42 wh=428x56
  - Graph `bg_01`  · xy=1,102 wh=428x34 · grp=groupInfo
  - TextField `txtTitle_02`  · data=text=12588----<autogen-end>---- · xy=3,104 wh=124x29 · grp=groupInfo
  - TextField `txtSpeed`  · xy=372,119 wh=34x29 · grp=groupSpeed · rel→labelSpeed2
  - TextField `labelSpeed2`  · data=text=7456----<autogen-end>---- · xy=424,119 wh=52x29 · grp=groupSpeed
  - Group `groupSpeed`  · xy=338,104 wh=86x29 · grp=n15
  - Group `n15`  · xy=338,104 wh=86x29 · grp=groupInfo
  - Graph `bg_02`  · xy=1,138 wh=428x34 · grp=n14
  - TextField `labelFullTime`  · data=text=7454----<autogen-end>---- · xy=3,155 wh=144x29 · grp=n14
  - TextField `txtFullTime`  · xy=423,155 wh=70x29 · grp=n14 · gear=Disp:IfFull[否]
  - TextField `labelFull`  · data=text=9649----gearText=4-text_9649-text_7457----<autogen-end>… · text=体力已满额 · xy=427,155 wh=278x29 · grp=n14 · gear=Disp:IfFull[是,无法恢复],Text:IfFull
  - Group `n14`  · xy=1,138 wh=428x34 · grp=groupInfo
  - Graph `bg_03`  · xy=1,174 wh=428x34 · grp=n19
  - TextField `n16`  · data=text=8547----<autogen-end>---- · xy=3,192 wh=164x29 · grp=n19
  - TextField `txtNext`  · xy=422,192 wh=70x29 · grp=n19 · gear=Disp:IfFull[否]
  - Group `n19`  · xy=1,174 wh=428x34 · grp=groupInfo · gear=Disp:IfFull[否]
  - Group `groupInfo`  · xy=1,102 wh=428x106

---

## vi/Btn_exchange  `84hu9`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=23,17 wh=150x28
- Image `n0`  · xy=1,8 wh=46x46

---

## vi/GoldExchange  `84hua`

ctrl: `type`[翠玉,珠宝] `area`[cn,zh,vi,th,en,kr,jp]
- Label `comBg`  · data=title=2947----<autogen-end>---- · title=元宝兑换 · xy=-296,-145 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→comBg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=元宝兑换 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Image `n28`  · xy=156,71 wh=122x132
- Image `imgRealGold_01`  · xy=164,82 wh=114x114 · gear=Disp:type[翠玉]
- Image `imgZhuBao_01`  · xy=166,80 wh=114x114 · gear=Disp:type[珠宝]
- TextField `txtRealGoldNum`  · data=text=8681----<autogen-end>---- · xy=218,169 wh=29x32
- Image `n27`  · xy=402,71 wh=122x132
- Image `imgGold_01`  · xy=419,89 wh=112x112
- TextField `txtGoldNum`  · data=text=8681----<autogen-end>---- · xy=450,170 wh=29x32
- Image `imgArrow`  · xy=305,122 wh=78x42
- TextField `txtExchangeRate`  · data=text=1702----<autogen-end>---- · xy=328,156 wh=32x36
- Graph `n35`  · xy=94,215 wh=496x40
- TextField `txtExchangeTips`  · data=text=2950----<autogen-end>---- · xy=106,219 wh=158x32
- Image `bgCnt`  · xy=435,215 wh=155x40
- RichTextField `inputCnt`  · xy=514,235 wh=111x34
- Slider `prgbarNum`  · xy=157,280 wh=372x8
  - Image `Bg`  · xy=0,0 wh=372x8 · rel→prgbarNum
  - Image `bar`  · xy=0,0 wh=193x8 · rel→prgbarNum
  - Button `grip`  · xy=174,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnNumMinus`  · xy=87,255 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumMinus
- Button `btnNumAdd`  · xy=538,255 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumAdd
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnNumAdd
- Button `btnConfirm`  · data=title=1647----<autogen-end>---- · title=确认兑换 · xy=184,336 wh=320x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=320x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=320x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=确认兑换 · xy=160,34 wh=290x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=307,12 wh=0x0 · rel→btnConfirm
- RichTextField `txtCost`  · data=text=1560----<autogen-end>---- · xy=273,309 wh=70x32 · grp=groupCost
- extGLoader `imgZhuBao`  · data=gearIcon=0-ui://hz0pqm7nq3ua1w9zoja----<autogen-end>---- · icon=hz0pqm7nq3ua1w9zoja · xy=347,308 wh=35x35 · grp=groupCost · gear=Icon:type
- RichTextField `txtCostNum`  · data=text=8681----<autogen-end>---- · xy=385,325 wh=29x32 · grp=groupCost
- Group `groupCost`  · xy=273,308 wh=141x35
- Button `btnEx`  · xy=107,57 wh=173x53 · grp=groupEx  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n1`  · xy=16,32 wh=28x106
  - Image `n0`  · xy=7,10 wh=46x46
- TextField `itemName`  · data=text=8880----gearText=0,1-text_8880|text_10998----<autogen-e… · text=翠玉 · xy=149,73 wh=48x32 · grp=groupEx · gear=XY:area,Size:area,Text:type
- Group `groupEx`  · xy=107,57 wh=173x70

---

