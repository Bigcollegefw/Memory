# Loading  `z6l1ajxk`

## Assets

- **Atlas**: ``
- **Image**: `bg_loading`, `bg_loading_di`, `bg_loading_page`, `btn_loading_fanye`, `progressbar_loading_00`, `progressbar_loading_01`

---

## Age-appropriateTips  `xb861b`

- Label `n0`  · data=title=5844----<autogen-end>---- · title=适龄提示 · xy=0,-2 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n0
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n0
  - TextField `title`  · text=适龄提示 · xy=592,82 wh=94x42 · rel→n0
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n0
- List `listText`  → item: `ui://8j9fnm87jpuwkfae`  · xy=237,136 wh=807x438

---

## ButtonLastPage  `b2qh11`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=84x30 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=84x30 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · data=text=1353----<autogen-end>---- · xy=0,0 wh=84x30 · rel→

---

## ButtonNextPage  `b2qh14`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=84x30 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=84x30 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · data=text=12768----<autogen-end>---- · xy=-2,0 wh=84x30 · rel→

---

## Loading  `t2kq7`

ctrl: `type`[主场景,演武场,其他界面]
trans: `transDot` `out`
- extGLoader `imgBg`  · icon=z6l1ajxk7vgl5 · xy=-160,-120 wh=1600x960 · rel→
- Graph `node`  · xy=640,360 wh=0x0 · rel→
- Image `imgPic`  · xy=-170,509 wh=1620x216 · rel→
- ProgressBar `prgLoading`  · xy=116,643 wh=1056x10 · grp=n78
  - Image `n3`  · xy=-23,0 wh=1103x10 · rel→prgLoading
  - Image `bar`  · xy=-13,3 wh=314x4
  - TextField `title`  · text=29% · xy=0,0 wh=1056x19 · rel→prgLoading
  - Graph `graphEff`  · xy=298,-3 wh=0x0 · rel→bar
  - Graph `effBarHead`  · xy=292,-3 wh=0x0 · rel→bar
- TextField `txtText2`  · data=text=12769----gearText=0,1,2-text_12769|text_12770|text_4158… · text=tips：记得做主线任务哦 · xy=634,656 wh=214x29 · grp=n78 · gear=Text:type
- TextField `txtDots`  · text=…… · xy=700,656 wh=44x29 · grp=n78
- Group `n78`  · xy=116,643 wh=1056x42 · rel→
- TextField `txtTipsDes`  · text=测试用文本 · xy=586,559 wh=114x32 · grp=gourpTips · rel→n78
- Group `gourpTips`  · xy=586,559 wh=114x32
- extGLoader `logo`  · icon=hz0pqm7nvl991w9zokg · xy=97,55 wh=170x100 · rel→
- Image `n88`  · data=src=ui/common_img/img_logo_02.png----<autogen-end>---- · xy=271,94 wh=596x326

---

## LoadingPage  `nrdc1d`

trans: `out`
- Image `imgBg`  · xy=-163,-121 wh=1620x960 · rel→

---

## LoadingSwitch  `oni819`

- extGLoader `imgBg`  · xy=-160,-120 wh=1600x960 · rel→
- Graph `node`  · xy=640,360 wh=0x0 · rel→
- extGLoader `logo`  · icon=hz0pqm7nvl991w9zokg · xy=97,55 wh=170x100 · rel→
- TextField `txtTips`  · data=text=5864----<autogen-end>---- · xy=578,651 wh=124x34 · rel→
- ProgressBar `prgLoading`  · xy=112,643 wh=1056x10 · rel→
  - Image `n3`  · xy=-23,0 wh=1103x10 · rel→prgLoading
  - Image `bar`  · xy=-13,3 wh=314x4
  - TextField `title`  · text=29% · xy=0,0 wh=1056x19 · rel→prgLoading
  - Graph `graphEff`  · xy=298,-3 wh=0x0 · rel→bar
  - Graph `effBarHead`  · xy=292,-3 wh=0x0 · rel→bar
- Image `n91`  · data=src=ui/common_img/img_logo_02.png----<autogen-end>---- · xy=253,82 wh=596x326

---

## PatchUpdate  `aygu15`

ctrl: `PanelState`[下载服务器列表,下载热更列表,下载热更文件,下载fileInfo,下载补丁文件,解压文件进度,检验资源合法性,复制文件进度]
trans: `transDot`
- extGLoader `imgBg`  · icon=z6l1ajxk7vgl5 · xy=-170,-120 wh=1620x960 · rel→
- Image `imgPic`  · xy=-170,509 wh=1620x216 · rel→
- ProgressBar `prgPatch`  · xy=116,648 wh=1016x10 · gear=Disp:PanelState[下载热更文件,下载补丁文件,解压文件进度,检验资源合法性,复制文件进度] · rel→
  - Image `n3`  · xy=-23,0 wh=1063x10 · rel→prgPatch
  - Image `bar`  · xy=-13,3 wh=522x4
  - TextField `title`  · text=50% · xy=0,0 wh=1016x19 · rel→prgPatch
  - Graph `graphEff`  · xy=506,-3 wh=0x0 · rel→bar
  - Graph `effBarHead`  · xy=500,-3 wh=0x0 · rel→bar
- TextField `txtDownSize`  · text=100.00MB/100.00MB · xy=556,659 wh=174x29 · grp=n25 · gear=Disp:PanelState[下载热更文件,下载补丁文件]
- TextField `txtDowning`  · data=text=1934----gearText=2-text_12771-text_1934----<autogen-end… · text=正在下载补丁文件： · xy=376,659 wh=184x29 · grp=n25 · gear=Disp:PanelState[下载热更文件,下载补丁文件],Text:PanelState · rel→txtDownSize
- TextField `txtNetSpeed`  · text=0.0KB/S · xy=821,659 wh=71x29 · grp=n25 · gear=Disp:PanelState[下载热更文件,下载补丁文件] · rel→txtSpeed
- TextField `txtSpeed`  · data=text=1937----<autogen-end>---- · xy=759,659 wh=64x29 · grp=n25 · gear=Disp:PanelState[下载热更文件,下载补丁文件] · rel→txtDownSize
- TextField `txtDots`  · text=... · xy=727,661 wh=52x26 · grp=n25 · gear=Disp:PanelState[下载服务器列表,下载热更列表,下载fileInfo,解压文件进度,检验资源合法性,复制文件进度] · rel→txtDes
- TextField `txtDes`  · data=text=11174----gearText=0,1,2,3,5,6,7-text_1930|text_1931|tex… · text=正在下载服务器列表 · xy=630,660 wh=184x29 · grp=n25 · gear=Disp:PanelState[下载服务器列表,下载热更列表,下载fileInfo,解压文件进度,检验资源合法性,复制文件进度],Text:PanelState
- Group `n25`  · xy=376,659 wh=516x30 · rel→

---

## ProgressBar1  `t2kq8`

- Image `n3`  · xy=-23,0 wh=109x10 · rel→
- Image `bar`  · xy=-13,3 wh=89x4
- TextField `title`  · xy=0,0 wh=62x19 · rel→
- Graph `graphEff`  · xy=73,-3 wh=0x0 · rel→bar
- Graph `effBarHead`  · xy=67,-3 wh=0x0 · rel→bar

---

