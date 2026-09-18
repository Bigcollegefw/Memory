# ScriptS04  `04v2djxt`

## Assets

- **Atlas**: ``, ``, ``
- **Image**: `bg_name_00`, `bg_sjyg_01`, `bg_sjyg_02`, `bg_sjyg_03`, `bg_sjyg_04`, `bg_tab_02`, `bg_xspxwj`, `bg_ygdb04`, `btn_tab_01`, `btn_tab_02`, `btn_yydb2`, `btn_yydb3`, `img_diehei`, `img_fbt`, `img_gou`, `img_ss01`, `img_ss02`, `img_ss03`, `img_ss04`, `img_xian`, `img_yytubiao2`, `txt_yxwf`

---

## ButtonReservation  `thcqd`

ctrl: `button`[up,down] `State`[未预约,已预约]
- Image `n16`  · xy=3,0 wh=80x79
- Image `n15`  · xy=24,19 wh=38x36
- Image `n20`  · xy=-14,55 wh=112x37 · gear=Disp:State[已预约],XY:State,Size:State
- Image `n19`  · xy=-12,53 wh=112x40 · gear=Disp:State[未预约],XY:State,Size:State
- Image `n18`  · xy=3,0 wh=80x79 · gear=Disp:State[已预约]
- Image `n17`  · xy=12,6 wh=61x60 · gear=Disp:State[已预约]
- TextField `title`  · data=gearText=0,1-none|none----<autogen-end>---- · text=预约提醒 · xy=-8,55 wh=106x32 · gear=Color:button,Text:State · rel→

---

## ButtonTab  `thcq5`

ctrl: `button`[up,down]
- Image `n1`  · xy=-2,3 wh=190x45 · gear=Disp:button[down,3] · rel→
- TextField `title`  · data=text=12844----<autogen-end>---- · xy=69,10 wh=48x32 · gear=Color:button · rel→

---

## Label1  `thcq9`

- Image `n1`  · xy=0,0 wh=36x72 · rel→title
- TextField `title`  · data=text=1315----<autogen-end>---- · xy=6,10 wh=23x71 · rel→

---

## S04  `thcq0`

ctrl: `predict`[预告1,预告2,预告3,预告4] `time`[显示,屏蔽] `type`[预告,前瞻] `Season`[赛季2,赛季3]
trans: `in`
- Image `imgSs04`  · xy=31,171 wh=879x319 · gear=Disp:predict[预告4] · rel→
- Image `imgSs03`  · xy=31,171 wh=882x319 · gear=Disp:predict[预告3] · rel→
- Image `imgSs02`  · xy=31,11 wh=879x479 · gear=Disp:predict[预告2] · rel→
- Image `n126`  · xy=31,-15 wh=934x596 · gear=Disp:predict[预告1] · rel→
- extGLoader `imgBg`  · data=gearIcon=0,1,2-ui://04v2djxtthcq2|ui://04v2djxtthcq3|ui://04… · icon=04v2djxtthcq2 · xy=-461,-195 wh=1620x960 · gear=Icon:predict · rel→
- Graph `effBg`  · data=uiEffect=12084 · xy=295,53 wh=0x0
- extGLoader `n52`  · data=gearIcon=0,1,2,3-ui/activity/txt_titles4_01.png|ui/activity/… · icon=bav2t8sjzxr91w9zshq · xy=-36,-41 wh=638x202 · gear=XY:predict,Icon:predict · rel→
- Image `n120`  · xy=85,524 wh=763x54 · grp=groupBtn
- Image `imgXian3`  · xy=657,533 wh=1x29 · grp=groupBtn
- Image `imgXian2`  · xy=468,533 wh=1x29 · grp=groupBtn
- Image `imgXian`  · xy=279,533 wh=1x29 · grp=groupBtn
- Button `pre1`  · data=title=13187----<autogen-end>---- · title=新沙盘 新武将 · xy=94,522 wh=188x52 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=-2,3 wh=190x45 · gear=Disp:button[down,3] · rel→pre1
  - TextField `title`  · data=text=12844----<autogen-end>---- · text=新沙盘 新武将 · xy=41,10 wh=103x32 · gear=Color:button · rel→pre1
- Button `pre2`  · data=title=13645----<autogen-end>---- · title=水上战船 · xy=281,522 wh=188x52 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=-2,3 wh=190x45 · gear=Disp:button[down,3] · rel→pre2
  - TextField `title`  · data=text=12844----<autogen-end>---- · text=水上战船 · xy=58,10 wh=70x32 · gear=Color:button · rel→pre2
- Button `pre3`  · data=title=13188----<autogen-end>---- · title=新增玩法 · xy=470,522 wh=188x52 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=-2,3 wh=190x45 · gear=Disp:button[down,3] · rel→pre3
  - TextField `title`  · data=text=12844----<autogen-end>---- · text=新增玩法 · xy=69,10 wh=48x32 · gear=Color:button · rel→pre3
- Button `n111`  · data=title=13646----<autogen-end>---- · title=赤壁阵营 · xy=659,521 wh=188x52 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=-2,3 wh=190x45 · gear=Disp:button[down,3] · rel→n111
  - TextField `title`  · data=text=12844----<autogen-end>---- · text=赤壁阵营 · xy=47,10 wh=92x32 · gear=Color:button · rel→n111
- Group `groupBtn`  · xy=85,521 wh=763x57 · rel→
- Label `n100`  · data=title=12583----<autogen-end>---- · title=巨盾兵 · xy=600,41 wh=36x82 · grp=groupSoldierName
  - Image `n1`  · xy=0,0 wh=36x93 · rel→title
  - TextField `title`  · data=text=1315----<autogen-end>---- · text=巨盾兵 · xy=6,10 wh=23x92 · rel→n100
- Label `n102`  · data=title=13190----<autogen-end>---- · title=白马义从 · xy=465,239 wh=36x105 · grp=groupSoldierName
  - Image `n1`  · xy=0,0 wh=36x67 · rel→title
  - TextField `title`  · data=text=1315----<autogen-end>---- · text=白马义从 · xy=6,10 wh=23x66 · rel→n102
- Label `n103`  · data=title=12584----<autogen-end>---- · title=飞鸢射手 · xy=59,186 wh=36x82 · grp=groupSoldierName
  - Image `n1`  · xy=0,0 wh=36x72 · rel→title
  - TextField `title`  · data=text=1315----<autogen-end>---- · text=飞鸢射手 · xy=6,10 wh=23x71 · rel→n103
- Group `groupSoldierName`  · xy=59,41 wh=577x303 · gear=Disp:predict[预告2] · rel→
- Label `n104`  · data=title=13647----<autogen-end>---- · title=陈宫 · xy=556,123 wh=36x82 · grp=groupHeroName
  - Image `n1`  · xy=0,0 wh=36x51 · rel→title
  - TextField `title`  · data=text=1315----<autogen-end>---- · text=陈宫 · xy=6,10 wh=23x50 · rel→n104
- Label `n106`  · data=title=13648----<autogen-end>---- · title=貂蝉 · xy=825,83 wh=36x82 · grp=groupHeroName
  - Image `n1`  · xy=0,0 wh=36x25 · rel→title
  - TextField `title`  · data=text=1315----<autogen-end>---- · text=貂蝉 · xy=6,10 wh=23x24 · rel→n106
- Group `groupHeroName`  · xy=556,83 wh=305x122 · gear=Disp:predict[预告1] · rel→
- TextField `n1`  · data=text=8235----<autogen-end>---- · xy=419,131 wh=143x32 · grp=groupTime
- Image `n110`  · xy=260,138 wh=18x18 · grp=groupTime
- TextField `txtTime`  · xy=410,131 wh=91x32 · grp=groupTime
- Group `groupTime`  · xy=260,131 wh=241x32 · gear=Disp:time[显示] · rel→
- TextField `n58`  · data=text=11128----<autogen-end>---- · xy=650,180 wh=92x32 · grp=n114 · gear=Disp:predict[预告3]
- TextField `n61`  · data=text=11158----<autogen-end>---- · xy=198,180 wh=92x32 · grp=n114 · gear=Disp:predict[预告3]
- Group `n114`  · xy=198,180 wh=544x32 · rel→
- Button `bthReservation`  · title=预约提醒 · xy=861,498 wh=85x85 · gear=Disp:type[预告] · rel→  · ctrl: `button`[up,down] `State`[未预约,已预约]
  - Image `n16`  · xy=3,0 wh=80x79
  - Image `n15`  · xy=24,19 wh=38x36
  - Image `n20`  · xy=-14,55 wh=112x37 · gear=Disp:State[已预约],XY:State,Size:State
  - Image `n19`  · xy=-12,53 wh=112x40 · gear=Disp:State[未预约],XY:State,Size:State
  - Image `n18`  · xy=3,0 wh=80x79 · gear=Disp:State[已预约]
  - Image `n17`  · xy=12,6 wh=61x60 · gear=Disp:State[已预约]
  - TextField `title`  · data=gearText=0,1-none|none----<autogen-end>---- · text=预约提醒 · xy=-8,55 wh=106x32 · gear=Color:button,Text:State · rel→bthReservation
- Image `titleFubiaoti`  · xy=31,126 wh=238x38 · grp=n128
- TextInput `n127`  · data=text=14063----<autogen-end>---- · xy=39,128 wh=180x32 · grp=n128
- Group `n128`  · xy=31,126 wh=238x38 · rel→

---

