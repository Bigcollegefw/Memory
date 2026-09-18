# Search  `oi9730oa`

## Assets

- **Atlas**: ``
- **Image**: `img_baibozei`

---

## ComChangeMap  `os1r1`

ctrl: `Newguide`[正常,隐藏] `button`[up,down]
- Image `n464`  · xy=11,-4 wh=120x120 · grp=n465 · gear=Disp:button[up]
- Group `n465`  · xy=11,-4 wh=138x140 · gear=Disp:Newguide[正常]
- Image `n462`  · xy=35,98 wh=96x24 · gear=Disp:button[up]
- Image `btnTask`  · xy=11,-4 wh=120x120 · gear=Disp:button[down]
- Image `n466`  · xy=35,98 wh=96x24 · gear=Disp:button[down]
- TextField `n467`  · data=gearText=1-none----<autogen-end>---- · text=外城  · xy=58,94 wh=44x29 · gear=Text:button

---

## ComMapPointer  `vsip2`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=13,-6 wh=120x121
- Image `n469`  · xy=37,97 wh=96x24
- Image `pointer`  · xy=84,63 wh=120x120
- TextField `km`  · text=46里 · xy=84,107 wh=48x32

---

## Search  `f2hj0`

ctrl: `limit`[可攻打等级,不可攻打等级] `mapOutIn`[无指针,有指针]
- Button `btnSearch`  · data=title=1525----<autogen-end>---- · title=搜索 · xy=838,630 wh=419x68 · grp=groupSearchInfo  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=419x68 · gear=Disp:Button[disable] · rel→btnSearch
  - Image `btn_yellow_00`  · xy=0,0 wh=419x68 · gear=Disp:Button[up,down] · rel→btnSearch
  - TextField `title`  · text=搜索 · xy=209,34 wh=389x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=406,12 wh=0x0 · rel→btnSearch
- Image `bg`  · xy=844,480 wh=411x107 · grp=n24
- Image `n22`  · xy=845,378 wh=408x102 · grp=n24
- TextField `n23`  · data=text=1356----<autogen-end>---- · xy=1154,432 wh=76x34 · grp=n24
- Image `line`  · xy=848,547 wh=401x1 · grp=n24
- Button `btnClose`  · xy=1213,409 wh=50x50 · grp=n24  · ctrl: `button`[up,down]
  - Image `close_00`  · xy=10,10 wh=30x30 · gear=Disp:button[],Color:button
- Slider `ProgressBar`  · xy=930,510 wh=236x8 · grp=groupProgress
  - Image `Bg`  · xy=0,0 wh=236x8 · rel→ProgressBar
  - Image `bar`  · xy=0,0 wh=0x8 · rel→ProgressBar
  - Button `grip`  · xy=-19,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnAdd`  · xy=1178,486 wh=58x58 · grp=groupProgress  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=6,6 wh=46x46 · gear=Disp:button[] · rel→btnAdd
  - Component `comRedPoint`  · xy=44,12 wh=0x0 · rel→btnAdd
- Button `btnDel`  · xy=862,486 wh=58x58 · grp=groupProgress  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=6,6 wh=46x46 · gear=Disp:button[] · rel→btnDel
- Group `groupProgress`  · xy=862,486 wh=374x58 · grp=n24
- TextField `txtInfo1`  · data=text=7220----<autogen-end>---- · xy=907,550 wh=196x34 · grp=n24
- TextField `txtChooseLevel`  · data=text=3800----<autogen-end>---- · xy=1104,550 wh=16x34 · grp=n24 · rel→txtInfo1
- TextField `txtFuhao`  · data=text=3221----<autogen-end>---- · xy=1121,550 wh=14x34 · grp=n24 · rel→txtChooseLevel
- TextField `txtMax`  · data=text=11008----<autogen-end>---- · xy=1140,550 wh=50x34 · grp=n24 · rel→txtFuhao
- Group `n24`  · xy=844,378 wh=419x209 · grp=groupSearchInfo
- Image `n20`  · xy=845,595 wh=406x36 · grp=n25 · gear=Disp:limit[不可攻打等级]
- Image `n26`  · xy=845,595 wh=406x36 · grp=n25 · gear=Disp:limit[不可攻打等级]
- TextField `txtInfo2`  · data=text=11885----<autogen-end>---- · xy=941,598 wh=164x29 · grp=groupLimitLevel
- TextField `txtLimitLevel`  · data=text=3801----<autogen-end>---- · xy=1106,598 wh=22x29 · grp=groupLimitLevel · rel→txtInfo2
- TextField `txtJi`  · data=text=1532----<autogen-end>---- · xy=1130,598 wh=24x29 · grp=groupLimitLevel · rel→txtLimitLevel
- Group `groupLimitLevel`  · xy=941,598 wh=213x29 · grp=n25 · gear=Disp:limit[不可攻打等级]
- Group `n25`  · xy=845,595 wh=406x36 · grp=groupSearchInfo · rel→btnSearch
- Group `groupSearchInfo`  · xy=838,378 wh=425x320 · rel→
- Button `btnPointer`  · xy=8,565 wh=153x132 · gear=Disp:mapOutIn[有指针] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n2`  · xy=13,-6 wh=120x121
  - Image `n469`  · xy=37,97 wh=96x24
  - Image `pointer`  · xy=84,63 wh=120x120
  - TextField `km`  · text=46里 · xy=84,107 wh=48x32

---

