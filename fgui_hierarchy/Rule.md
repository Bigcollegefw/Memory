# Rule  `5scqk7rc`

## Assets

- **Atlas**: ``
- **Image**: `bg_hdgz00`, `bg_xx`, `btn_jx`, `icon_kz`, `icon_sf`, `line01`, `line02`

---

## ButtonTips  `ql529`

ctrl: `button`[up,down]
- Image `img`  · xy=32,27 wh=48x48
- TextField `title`  · data=text=1088----<autogen-end>---- · xy=32,48 wh=48x32 · rel→

---

## ComRule  `ep4g0`

- Label `bg`  · data=title=2771----<autogen-end>---- · title=规则说明 · xy=-206,-100 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→bg
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→bg
  - TextField `title`  · text=规则说明 · xy=607,82 wh=64x42 · rel→bg
  - Button `close`  · xy=1030,68 wh=68x68 · rel→bg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→bg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→bg
- Image `n8`  · xy=13,50 wh=838x34
- Button `btnconfirm`  · data=title=14304----<autogen-end>---- · title=我知道了 · xy=315,435 wh=238x68  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnconfirm
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnconfirm
  - TextField `title`  · text=我知道了 · xy=74,14 wh=88x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Label `txttitle`  · xy=26,43 wh=806x48 · rel→
  - Image `n1`  · xy=0,40 wh=806x1 · rel→txttitle
  - Image `n2`  · xy=14,15 wh=4x4 · rel→txttitle,n1
  - TextField `title`  · xy=1,23 wh=782x36 · rel→txttitle,n1
- List `listText`  → item: `ui://8j9fnm87jpuwkfae`  · xy=15,94 wh=832x333

---

## ScreenRule  `buck2`

trans: `in`
- Graph `rangeClose`  · xy=-1,-1 wh=1280x720 · rel→
- Image `img1`  · xy=640,360 wh=1600x360 · grp=groupBg · rel→
- Image `n16`  · xy=529,202 wh=643x6 · grp=groupBg · rel→txtTitle,
- Image `n19`  · xy=750,202 wh=643x6 · grp=groupBg · rel→txtTitle,
- Image `n17`  · xy=640,530 wh=1250x2 · grp=groupBg · rel→
- Group `groupBg`  · xy=-160,180 wh=1600x360
- TextField `txtTitle`  · data=text=7186----<autogen-end>---- · xy=640,195 wh=204x66 · grp=groupMain
- Image `n20`  · xy=148,256 wh=62x62 · grp=groupMain
- TextField `labelTrick`  · data=text=7185----<autogen-end>---- · xy=188,256 wh=108x36 · grp=groupMain
- RichTextField `txtTrick`  · xy=117,287 wh=515x218 · grp=groupMain
- Image `n21`  · xy=770,256 wh=62x62 · grp=groupMain
- TextField `labelResult`  · data=text=7184----<autogen-end>---- · xy=810,256 wh=108x36 · grp=groupMain
- RichTextField `txtResult`  · xy=739,287 wh=495x137 · grp=groupMain
- Group `groupMain`  · xy=117,162 wh=1117x343 · rel→
- TextField `labelTips`  · data=text=6957----<autogen-end>---- · xy=640,570 wh=204x29 · rel→

---

## WildRule  `amed1`

ctrl: `ShowTips`[否,是]
trans: `in`
- Graph `rangeClose`  · xy=0,0 wh=1280x720 · rel→
- Image `imgBg1`  · xy=1360,-120 wh=1620x960 · rel→
- Graph `rangeMask`  · xy=1280,0 wh=602x720 · grp=n14 · rel→
- Image `line`  · xy=698,106 wh=545x6 · grp=n14 · rel→
- TextField `txttitle`  · xy=704,78 wh=101x49 · grp=n14 · rel→
- List `listText`  → item: `ui://8j9fnm87jpuwkfae`  · xy=717,124 wh=516x546 · grp=n14 · rel→
- Button `btnTips`  · data=title=5219----<autogen-end>---- · title=攻略 · xy=1169,46 wh=64x64 · grp=n14 · gear=Disp:ShowTips[是] · rel→  · ctrl: `button`[up,down]
  - Image `img`  · xy=32,27 wh=48x48
  - TextField `title`  · data=text=1088----<autogen-end>---- · text=攻略 · xy=32,48 wh=48x32 · rel→btnTips
- Group `n14`  · xy=678,0 wh=602x720

---

