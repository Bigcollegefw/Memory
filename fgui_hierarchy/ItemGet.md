# ItemGet  `sjw1r1vd`

## Assets

- **Atlas**: ``
- **Image**: `bg_chatu_1`, `bg_fangfamingcheng`, `bg_zhiyin_di`, `bg_zhiyin_tuteng`, `btn_icon_tanhao`

---

## Button  `db951`

ctrl: `button`[up,down,disable]
- extGLoader `Loader`  · icon=sjw1r1vdxup53 · xy=0,0 wh=206x292
- Image `n9`  · xy=-3,0 wh=36x190
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=-1,3 wh=32x53 · gear=Disp:button[up,down,2,disable],Color:button
- Image `n14`  · xy=33,256 wh=170x34
- TextField `n13`  · data=text=1088----<autogen-end>---- · xy=138,259 wh=49x29

---

## ButtonChangeJunshi  `xup58`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=0x0 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=0x0 · gear=Disp:button[down,selectedOver] · rel→

---

## ItemGet  `db950`

ctrl: `c1`[一个道具,多个道具]
- Label `n13`  · title=指引 · xy=-96,-85 wh=1280x720 · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→n13
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→n13
  - TextField `title`  · text=指引 · xy=622,62 wh=34x42 · rel→n13
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→n13  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→n13  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→n13
- Image `n15`  · xy=667,104 wh=854x172
- Graph `n16`  · xy=77,53 wh=854x172 · rel→n13
- Image `n14`  · xy=504,54 wh=530x170 · rel→n13
- List `GetList`  → item: `ui://sjw1r1vddb951`  · xy=504,253 wh=806x295 · rel→n13
- TextField `txtGuide`  · text=%s可从以下途径获取，请选择一项： · xy=503,124 wh=293x32 · gear=XY:c1 · rel→n13
- List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=503,159 wh=489x102 · gear=Disp:c1[多个道具] · rel→txtGuide

---

