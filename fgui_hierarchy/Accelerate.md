# Accelerate  `8hg64y3v`

## Assets

- **Atlas**: ``
- **Image**: `1006`, `1007`, `1010`, `1013`, `1016`, `1018`, `icon_jiasu`, `icon_jiusi`, `icon_qianwang`, `icon_shijian`, `img_di`, `img_jiasu03`, `img_jiasu04`, `img_jiusi`, `img_list`, `img_yubeibing`, `img_yubeibing2`, `jiantou_icon`, `jiantou_icon2`, `soldier_cunmin`, `soldier_duanzao`, `soldier_sbtx`, `soldier_shangbing`

---

## Accelerate  `uy4z0`

ctrl: `Type`[建筑加速,科研加速,募兵加速,治疗加速,村民招募加速,打造装备加速,建筑加速免费加速,建筑加速备份,外城门加速,酒肆加速,酒肆十连] `UseGold`[否,是] `GoldNum`[为0,大于0] `LackGold`[否,是] `FreeSpd`[未达免费加速,已达免费加速]
- Label `n0`  · data=title=6075----gearText=0,1,2,3,4,5,7,6,8,9,10-text_6074|text… · title=建筑加速 · xy=-185,-76 wh=1280x720 · gear=Text:Type  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n0
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n0
  - TextField `title`  · text=建筑加速 · xy=577,82 wh=124x42 · rel→n0
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n0
- Image `n8`  · xy=23,67 wh=849x133 · grp=groupLeft
- Image `n134`  · xy=484,86 wh=303x31 · grp=groupLeft
- ProgressBar `Bar1`  · xy=131,66 wh=134x134 · grp=groupLeft
  - Image `n5`  · xy=6,7 wh=122x122
  - Image `bar`  · xy=8,9 wh=118x118
- extGLoader `BarIcon1`  · data=gearIcon=0,1,2,3,4,5,7,6,8,9,10-ui://8hg64y3v91d2z|ui://8hg6… · icon=8hg64y3v91d2z · xy=197,134 wh=350x350 · grp=groupLeft · gear=Icon:Type
- TextField `n122`  · data=text=8513----<autogen-end>---- · xy=724,101 wh=70x32 · grp=groupLeft
- TextField `n121`  · data=text=8512----<autogen-end>---- · xy=552,101 wh=70x32 · grp=groupLeft
- TextField `txtSpecialSpd`  · data=text=8501----gearText=0,1,2,3,4,5,6,9,10-text_8503|text_8501… · text=剩余建筑加速： · xy=476,135 wh=158x32 · grp=groupLeft · gear=Text:Type
- TextField `txtSpdTime1`  · xy=551,135 wh=137x32 · grp=groupLeft
- TextField `txtSpdTime2`  · xy=725,134 wh=82x32 · grp=groupLeft
- Image `n135`  · xy=625,130 wh=30x10 · grp=groupLeft
- Group `groupLeft`  · xy=22,-41 wh=850x350
- Graph `n92`  · xy=40,208 wh=257x234
- Label `n91`  · xy=40,206 wh=256x34
  - Image `n5`  · xy=0,-1 wh=256x36 · rel→n91
  - TextField `title`  · xy=123,2 wh=10x29 · rel→n91
- TextField `txtName`  · data=text=3464----<autogen-end>---- · xy=120,207 wh=114x32
- List `n87`  · xy=46,245 wh=250x170
- Component `ComQueue`  · xy=299,204 wh=577x241  · ctrl: `type`[建筑,科技,募兵,伤兵,村民招募,装备打造,寻访,十连寻访]
  - Graph `n22`  · xy=0,0 wh=575x238
  - Label `n21`  · xy=0,1 wh=574x36
    - Image `n5`  · xy=0,0 wh=574x36 · rel→n21
    - TextField `title`  · xy=282,3 wh=10x29 · rel→n21
  - Image `n20`  · xy=24,51 wh=84x84
  - extGLoader `BuildIcon`  · icon=hz0pqm7nc7suipkfoc · xy=-295,-268 wh=723x723 · gear=Disp:type[建筑]
  - extGLoader `TechIcon`  · icon=hz0pqm7nyvtsipkfky · xy=30,58 wh=60x60 · gear=Disp:type[科技]
  - Button `SolIcon`  · xy=20,40 wh=92x103 · gear=Disp:type[募兵]
    - extGLoader `n34`  · icon=8hg64y3vuy4z8 · xy=13,16 wh=68x74
  - TextField `txtName`  · data=text=6156----gearText=0,1,2,3,6,7,9,8-text_6156|text_6158|te… · text=建筑升级中 · xy=11,3 wh=550x32 · gear=Text:type
  - Image `n15`  · xy=33,57 wh=69x74 · gear=Disp:type[伤兵]
  - Image `n16`  · xy=32,56 wh=70x74 · gear=Disp:type[村民招募]
  - Image `iconWeaponMaking`  · xy=29,63 wh=72x65 · gear=Disp:type[装备打造]
  - Graph `effPoint`  · xy=66,92 wh=0x0 · rel→BuildIcon
  - Image `n23`  · xy=31,69 wh=71x55 · gear=Disp:type[寻访,十连寻访]
  - Graph `n13`  · xy=165,52 wh=393x38 · grp=n24
  - TextField `txtQueueTime`  · data=text=8507----gearText=0,1,2,9,8-text_8507|text_8509|text_850… · text=剩余升级时间 · xy=168,55 wh=136x32 · grp=n24 · gear=Text:type
  - TextField `txtTime`  · xy=433,55 wh=115x32 · grp=n24
  - Image `n14`  · xy=129,53 wh=36x36 · grp=n24
  - Group `n24`  · xy=129,52 wh=429x38
- Graph `n95`  · xy=463,299 wh=395x36 · grp=groupSelectNum
- TextField `txtDes`  · data=text=8510----gearText=0,1,2,3,7-text_8511|text_8510|text_108… · text=升级建筑名称 · xy=470,302 wh=136x32 · grp=groupName · gear=Text:Type
- TextField `txtMatter`  · data=text=10877----gearText=0,7-text_5858|text_5858-text_10877---… · text=君主殿 · xy=706,300 wh=70x32 · grp=groupName · gear=Text:Type · rel→txtMatterLv
- TextField `txtMatterLv`  · xy=775,300 wh=73x32 · grp=groupName
- Group `groupName`  · xy=470,300 wh=378x34 · grp=groupSelectNum · gear=Disp:Type[建筑加速,科研加速,建筑加速免费加速]
- TextField `txtSol`  · data=text=10878----gearText=2,3-text_6089|text_6090-text_10878---… · text=伤兵治疗数 · xy=466,302 wh=70x32 · grp=groupSol · gear=Disp:Type[募兵加速,治疗加速],Text:Type
- TextField `txtSolNum`  · xy=799,301 wh=49x32 · grp=groupSol · gear=Disp:Type[募兵加速,治疗加速]
- Group `groupSol`  · xy=466,301 wh=382x33 · grp=groupSelectNum · gear=Disp:Type[募兵加速,治疗加速,建筑加速免费加速]
- Image `n138`  · xy=428,299 wh=36x36 · grp=groupSelectNum
- Group `groupSelectNum`  · xy=428,299 wh=430x36 · gear=Disp:Type[建筑加速,科研加速,募兵加速,治疗加速,建筑加速免费加速]
- Graph `n93`  · xy=312,346 wh=547x36 · grp=groupUseTime · gear=Size:Type
- TextField `txtUse`  · data=text=6088----<autogen-end>---- · xy=315,348 wh=136x32 · grp=groupUseTime
- TextField `txtUseTime`  · xy=722,348 wh=128x32 · grp=goupCal · gear=XY:Type
- TextField `txtFree`  · data=text=8519----gearText=0-text_8519-text_8518----<autogen-end>… · text=（扣除5分钟免费加速） · xy=725,349 wh=134x29 · grp=goupCal · gear=Disp:Type[建筑加速免费加速],Text:FreeSpd
- Image `n139`  · xy=700,356 wh=20x20 · grp=goupCal · gear=XY:Type · rel→txtUseTime
- Group `goupCal`  · xy=645,348 wh=214x32 · grp=groupUseTime
- Graph `n140`  · xy=633,345 wh=227x36 · grp=groupUseTime · gear=Disp:Type[募兵加速]
- TextField `n141`  · data=text=10879----<autogen-end>---- · xy=639,348 wh=92x32 · grp=groupUseTime · gear=Disp:Type[募兵加速]
- Group `groupUseTime`  · xy=312,345 wh=548x37 · gear=Disp:FreeSpd[未达免费加速]
- RichTextField `SelectNum`  · xy=799,347 wh=49x32 · grp=groupNum
- Group `groupNum`  · xy=799,347 wh=49x32 · gear=Disp:Type[募兵加速]
- Slider `barSol`  · xy=372,408 wh=385x8 · grp=groupChooseNum
  - Image `Bg`  · xy=0,0 wh=385x8 · rel→barSol
  - Image `bar`  · xy=0,0 wh=385x8 · rel→barSol
  - Button `grip`  · xy=366,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `n96`  · xy=304,381 wh=62x62 · grp=groupChooseNum  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→n96
- Button `n97`  · xy=807,381 wh=57x57 · grp=groupChooseNum  · ctrl: `button`[up,down,disable]
  - Image `n1`  · xy=0,0 wh=57x57
- Button `n98`  · xy=738,381 wh=62x62 · grp=groupChooseNum  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→n98
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→n98
- Group `groupChooseNum`  · xy=304,381 wh=560x62 · gear=Disp:Type[建筑加速,科研加速,募兵加速,治疗加速,村民招募加速,建筑加速免费加速],Disp2:FreeSpd
- Button `btnFinished`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=335,455 wh=238x68 · grp=groupBtn · gear=Disp:Type[建筑加速备份]  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnFinished
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnFinished
  - TextField `title`  · text=立即完成 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnFinished
- Button `btnSpeed`  · data=title=1018----gearText=1-text_5261-text_1018----<autogen-end… · title=加速 · xy=335,455 wh=238x68 · grp=groupBtn · gear=Text:FreeSpd  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnSpeed
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnSpeed
  - TextField `title`  · text=加速 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnSpeed
- Group `groupBtn`  · xy=335,455 wh=238x68 · gear=XY:UseGold · rel→n0
- Image `n42`  · xy=382,432 wh=50x50 · grp=groupCost
- TextField `labelNoGold`  · data=text=8070----<autogen-end>---- · xy=478,458 wh=92x32 · grp=groupCost · gear=Disp:GoldNum[为0]
- TextField `txtCost`  · xy=432,440 wh=44x36 · grp=groupCost · gear=Disp:GoldNum[大于0],Color:LackGold
- Group `groupCost`  · xy=382,432 wh=142x50 · gear=Disp:Type[建筑加速备份,酒肆加速,酒肆十连],Disp2:UseGold · rel→btnFinished
- Graph `guide1`  · xy=39,64 wh=833x138
- Graph `guide2`  · xy=296,202 wh=581x243
- Graph `locationGuide1`  · xy=40,214 wh=0x0
- Graph `locationGuide2`  · xy=-47,207 wh=0x0

---

## Button_qianwang  `i5ujx`

ctrl: `button`[up,down]
- Image `n0`  · xy=151,6 wh=50x50

---

## ButtonSoldier  `uy4z7`

- extGLoader `n34`  · icon=8hg64y3vuy4z8 · xy=13,16 wh=68x74

---

## ComQueue  `uy4z4`

ctrl: `type`[建筑,科技,募兵,伤兵,村民招募,装备打造,寻访,十连寻访]
- Graph `n22`  · xy=0,0 wh=575x238
- Label `n21`  · xy=0,1 wh=574x36
  - Image `n5`  · xy=0,0 wh=574x36 · rel→n21
  - TextField `title`  · xy=282,3 wh=10x29 · rel→n21
- Image `n20`  · xy=24,51 wh=84x84
- extGLoader `BuildIcon`  · icon=hz0pqm7nc7suipkfoc · xy=-295,-268 wh=723x723 · gear=Disp:type[建筑]
- extGLoader `TechIcon`  · icon=hz0pqm7nyvtsipkfky · xy=30,58 wh=60x60 · gear=Disp:type[科技]
- Button `SolIcon`  · xy=20,40 wh=92x103 · gear=Disp:type[募兵]
  - extGLoader `n34`  · icon=8hg64y3vuy4z8 · xy=13,16 wh=68x74
- TextField `txtName`  · data=text=6156----gearText=0,1,2,3,6,7,9,8-text_6156|text_6158|te… · text=建筑升级中 · xy=11,3 wh=550x32 · gear=Text:type
- Image `n15`  · xy=33,57 wh=69x74 · gear=Disp:type[伤兵]
- Image `n16`  · xy=32,56 wh=70x74 · gear=Disp:type[村民招募]
- Image `iconWeaponMaking`  · xy=29,63 wh=72x65 · gear=Disp:type[装备打造]
- Graph `effPoint`  · xy=66,92 wh=0x0 · rel→BuildIcon
- Image `n23`  · xy=31,69 wh=71x55 · gear=Disp:type[寻访,十连寻访]
- Graph `n13`  · xy=165,52 wh=393x38 · grp=n24
- TextField `txtQueueTime`  · data=text=8507----gearText=0,1,2,9,8-text_8507|text_8509|text_850… · text=剩余升级时间 · xy=168,55 wh=136x32 · grp=n24 · gear=Text:type
- TextField `txtTime`  · xy=433,55 wh=115x32 · grp=n24
- Image `n14`  · xy=129,53 wh=36x36 · grp=n24
- Group `n24`  · xy=129,52 wh=429x38

---

## ComSource  `kr3ao`

- Image `n6`  · xy=1,0 wh=244x65
- Button `n0`  · data=title=1088----<autogen-end>---- · title=前往 · xy=32,1 wh=202x62  · ctrl: `button`[up,down]
  - Image `n0`  · xy=151,6 wh=50x50
- TextField `txtUse`  · data=text=10867----<autogen-end>---- · xy=11,17 wh=136x32

---

## ProgressAccTime  `uy4z9`

- Image `n5`  · xy=6,7 wh=122x122
- Image `bar`  · xy=8,9 wh=118x118

---

