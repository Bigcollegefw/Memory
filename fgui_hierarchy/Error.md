# Error  `ma4kbeq5`

## ComErrorItem  `l2vrd`

- Graph `n2`  · xy=0,0 wh=870x50 · rel→
- TextField `txtError`  · text=1111111 · xy=0,1 wh=870x50

---

## ComTextError  `n299b`

- TextField `txtErrorDetail`  · text=asda sdafsd fsdf sd fsd f  · xy=0,0 wh=866x191

---

## ErrorDetail  `vu5x4`

- Label `n0`  · title=系统信息 · xy=-95,-57 wh=1280x720  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→n0
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→n0
  - TextField `title`  · text=系统信息 · xy=607,62 wh=64x42 · rel→n0
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→n0
- Component `comErrorText`  · xy=73,101 wh=980x478
  - TextField `txtErrorDetail`  · text=asda sdafsd fsdf sd fsd f  · xy=0,0 wh=866x191

---

## ErrorList  `l2vrc`

ctrl: `c`[报错信息,打印信息,c#报错]
- Label `n0`  · title=系统信息 · xy=0,1 wh=918x587  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1258x600 · rel→n0
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=-96,-11 wh=1090x610 · rel→n1
  - Image `n1`  · xy=-96,-11 wh=1110x610 · rel→n0
  - TextField `title`  · text=系统信息 · xy=426,-4 wh=64x42 · rel→n0
  - Button `close`  · xy=949,-17 wh=68x68 · gear=Disp:Close[有] · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=-44,5 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=-79,23 wh=1075x6 · rel→n0
- List `listErrorList`  → item: `ui://ma4kbeq5l2vrd`  · xy=43,111 wh=857x457 · gear=Disp:c[报错信息]
- List `listLogList`  → item: `ui://ma4kbeq5l2vrd`  · xy=40,110 wh=860x458 · gear=Disp:c[打印信息]
- List `listCSErrList`  → item: `ui://ma4kbeq5l2vrd`  · xy=42,111 wh=858x457 · gear=Disp:c[c#报错]
- Button `n15`  · data=title=1386----<autogen-end>---- · title=报错信息 · xy=45,65 wh=220x42  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=220x42 · gear=Disp:button[up] · rel→n15
  - Image `n0`  · xy=0,-1 wh=220x42 · gear=Disp:button[down,2,3] · rel→n15
  - TextField `title`  · text=报错信息 · xy=85,4 wh=48x32 · gear=Color:button · rel→n15
  - Component `comRedPoint`  · xy=215,5 wh=0x0 · rel→n15
- Button `n17`  · title=c#报错 · xy=485,65 wh=220x42  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=220x42 · gear=Disp:button[up] · rel→n17
  - Image `n0`  · xy=0,-1 wh=220x42 · gear=Disp:button[down,2,3] · rel→n17
  - TextField `title`  · text=c#报错 · xy=109,7 wh=0x26 · gear=Color:button · rel→n17
  - Component `comRedPoint`  · xy=215,5 wh=0x0 · rel→n17
- Button `n18`  · data=title=1387----<autogen-end>---- · title=打印信息 · xy=265,65 wh=220x42  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=220x42 · gear=Disp:button[up] · rel→n18
  - Image `n0`  · xy=0,-1 wh=220x42 · gear=Disp:button[down,2,3] · rel→n18
  - TextField `title`  · text=打印信息 · xy=74,4 wh=70x32 · gear=Color:button · rel→n18
  - Component `comRedPoint`  · xy=215,5 wh=0x0 · rel→n18

---

