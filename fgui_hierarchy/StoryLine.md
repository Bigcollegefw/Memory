# StoryLine  `g7okycxd`

## Assets

- **Atlas**: ``
- **Image**: `btn_gongwen`, `btn_gongwen_zhankai`, `btn_qiuzhu`, `btn_qiuzhu_zhankai`, `btn_yinzhang`, `btn_yupei`

---

## Letter  `r9kp5`

ctrl: `Open`[关闭,展开]
trans: `open` `in`
- Graph `clickMask`  · xy=-260,-240 wh=1800x1200 · grp=groupUnExpand · rel→
- Image `n1`  · xy=567,94 wh=138x498 · grp=groupUnExpand · rel→
- Group `groupUnExpand`  · xy=-260,-240 wh=1800x1200 · gear=Disp:Open[关闭]
- Graph `closeMask`  · xy=-270,-176 wh=1800x1200 · grp=groupExpand · rel→n2
- Image `n2`  · xy=176,96 wh=950x498 · grp=groupExpand · rel→
- TextField `n7`  · data=text=12977----<autogen-end>---- · xy=352,603 wh=600x32 · grp=groupExpand · gear=Disp:Open[展开] · rel→
- Group `groupExpand`  · xy=-270,-176 wh=1800x1200 · gear=Disp:Open[展开]
- Graph `graphEff`  · xy=640,360 wh=0x0 · rel→

---

## Report  `r9kp6`

ctrl: `State`[关闭,展开,批阅]
trans: `open` `ok` `in`
- Graph `clickMask`  · xy=-260,-239 wh=1800x1200 · grp=groupUnExpand · rel→
- Image `n0`  · xy=585,82 wh=154x512 · grp=n14
- Image `n12`  · xy=589,387 wh=150x214 · grp=n14
- Group `n14`  · xy=585,82 wh=154x519 · grp=groupUnExpand · rel→
- Group `groupUnExpand`  · xy=-260,-239 wh=1800x1200 · gear=Disp:State[关闭]
- Graph `closeMask`  · xy=-259,-240 wh=1800x1200 · grp=groupExpand · gear=Disp:State[批阅] · rel→
- Image `n1`  · xy=147,74 wh=970x512 · grp=n9
- TextField `txtContent`  · data=text=12978----<autogen-end>---- · xy=307,183 wh=743x170 · grp=n9
- Button `btnRead`  · title=批阅 · xy=537,450 wh=238x68 · grp=n9 · gear=Disp:State[展开]  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnRead
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnRead
  - TextField `title`  · text=批阅 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnRead
- Image `n5`  · xy=854,375 wh=118x108 · grp=n9 · gear=Disp:State[批阅]
- Image `n13`  · xy=147,386 wh=150x214 · grp=n9
- Group `n9`  · xy=147,74 wh=970x526 · grp=groupExpand · rel→
- TextField `txt`  · data=text=12977----<autogen-end>---- · xy=538,584 wh=236x36 · grp=groupExpand · gear=Disp:State[批阅] · rel→
- Group `groupExpand`  · xy=-259,-240 wh=1800x1200 · gear=Disp:State[展开,批阅]
- Graph `spine`  · xy=663,338 wh=100x100 · rel→
- Graph `eff12142`  · xy=658,284 wh=100x100 · gear=Disp:State[展开,批阅] · rel→

---

