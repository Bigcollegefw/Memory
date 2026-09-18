# GMTools  `szzky3rp`

## ComText  `or9g1`

- TextField `txtOrderTitle`  · text=指令：   · xy=0,0 wh=70x31
- TextField `txtOrder`  · text=add_hour hours  · xy=70,0 wh=790x31
- TextField `txtDescription`  · text=填小时数  · xy=70,30 wh=791x32
- TextField `txtDescriptionTitle`  · text=备注：  · xy=0,30 wh=70x31

---

## GMTools  `or9g0`

- Label `comBg`  · data=title=1524----<autogen-end>---- · title=指令集 · xy=0,0 wh=1280x720  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→comBg
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→comBg
  - TextField `title`  · text=指令集 · xy=592,62 wh=94x42 · rel→comBg
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→comBg
- List `listOrder`  → item: `ui://szzky3rpor9g1`  · xy=219,184 wh=866x446
- TextField `txtSearch`  · text=搜索  · xy=219,139 wh=37x32
- TextInput `inputGMOrder`  · data=prompt=1526----<autogen-end>---- · xy=290,141 wh=203x27
- Button `btnDumpWiz`  · title=dumpWiz · xy=949,133 wh=144x48  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnDumpWiz
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnDumpWiz
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→btnDumpWiz
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=dumpWiz · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnDumpWiz
  - Component `comRedPoint`  · xy=142,3 wh=0x0

---

