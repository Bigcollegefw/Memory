# ScriptS05  `dgs161p5`

## Assets

- **Atlas**: ``
- **Image**: `bg_name_00`, `bg_sjyg_01`, `bg_sjyg_02`, `bg_sjyg_03`, `bg_sjyg_04`, `bg_xspxwj`, `bg_ygdb04`, `btn_tab_01`, `btn_tab_02`, `btn_yydb2`, `btn_yydb3`, `img_diehei`, `img_gou`, `img_saiji`, `img_yytubiao2`, `txt_yxwf`

---

## ButtonReservation  `dy9rd`

ctrl: `button`[up,down] `State`[未预约,已预约]
- Image `n16`  · xy=3,0 wh=80x80
- Image `n15`  · xy=24,18 wh=43x41
- Image `n20`  · xy=-14,55 wh=115x38 · gear=Disp:State[已预约],XY:State,Size:State
- Image `n19`  · xy=-12,53 wh=117x42 · gear=Disp:State[未预约],XY:State,Size:State
- Image `n18`  · xy=3,0 wh=81x81 · gear=Disp:State[已预约]
- Image `n17`  · xy=9,6 wh=66x65 · gear=Disp:State[已预约]
- TextField `title`  · data=gearText=0,1-none|none----<autogen-end>---- · text=预约提醒 · xy=-8,57 wh=106x32 · gear=Color:button,Text:State · rel→

---

## ButtonTab  `dy9r5`

ctrl: `button`[up,down]
- Image `n1`  · xy=0,0 wh=250x44 · gear=Disp:button[down,3] · rel→
- TextField `title`  · xy=8,5 wh=232x32 · gear=Color:button · rel→

---

## Label1  `dy9r9`

- Image `n1`  · xy=-1,-25 wh=34x120 · rel→title
- TextField `title`  · xy=7,4 wh=23x71 · rel→

---

## S05  `dy9r0`

ctrl: `predict`[预告1,预告2,预告3] `time`[显示,屏蔽] `type`[预告,前瞻] `Season`[赛季2,赛季3]
trans: `in`
- extGLoader `imgBg`  · data=gearIcon=0,1,2-ui://dgs161p5dy9r3|ui://dgs161p5dy9r2|ui://dg… · icon=dgs161p5dy9r3 · xy=26,-78 wh=1122x840 · gear=XY:predict,Icon:predict · rel→
- Graph `effBg`  · data=uiEffect=12084 · xy=298,59 wh=0x0
- Label `n100`  · data=title=13988----<autogen-end>---- · title=张春华 · xy=1071,154 wh=36x62 · grp=groupSoldierName
  - Image `n1`  · xy=-1,-22 wh=34x115 · rel→title
  - TextField `title`  · text=张春华 · xy=7,6 wh=23x66 · rel→n100
- Label `n102`  · data=title=13190----<autogen-end>---- · title=白马义从 · xy=1114,333 wh=36x105 · grp=groupSoldierName
  - Image `n1`  · xy=-1,-22 wh=34x115 · rel→title
  - TextField `title`  · text=白马义从 · xy=7,28 wh=23x66 · rel→n102
- Label `n103`  · data=title=2722----<autogen-end>---- · title=姜维 · xy=694,178 wh=36x82 · grp=groupSoldierName
  - Image `n1`  · xy=-1,-1 wh=34x73 · rel→title
  - TextField `title`  · text=姜维 · xy=7,37 wh=23x24 · rel→n103
- Group `groupSoldierName`  · xy=694,154 wh=456x284 · gear=Disp:predict[预告2] · rel→
- Label `n104`  · data=title=2722----<autogen-end>---- · title=姜维 · xy=560,183 wh=36x62 · grp=groupHeroName
  - Image `n1`  · xy=-1,-1 wh=34x73 · rel→title
  - TextField `title`  · text=姜维 · xy=7,27 wh=23x24 · rel→n104
- Label `n106`  · data=title=13988----<autogen-end>---- · title=张春华 · xy=934,146 wh=36x82 · grp=groupHeroName
  - Image `n1`  · xy=-1,-22 wh=34x115 · rel→title
  - TextField `title`  · text=张春华 · xy=7,16 wh=23x66 · rel→n106
- Group `groupHeroName`  · xy=560,146 wh=410x99 · gear=Disp:predict[预告1] · rel→
- extGLoader `n52`  · data=gearIcon=0,1,2-ui/activity/txt_titles5_01.png|ui/activity/tx… · icon=bav2t8sjn7xx1w9zsoy · xy=-12,-10 wh=668x198 · gear=XY:predict,Icon:predict · rel→
- Image `n121`  · xy=26,123 wh=248x82 · grp=n126
- TextField `n122`  · data=text=14062----<autogen-end>---- · xy=41,142 wh=180x32 · grp=n126
- Group `n126`  · xy=26,123 wh=248x82 · rel→
- TextField `n1`  · data=text=8235----<autogen-end>---- · xy=406,142 wh=143x32 · grp=groupTime
- TextField `txtTime`  · xy=397,142 wh=91x32 · grp=groupTime
- TextField `n123`  · text=Z5 · xy=102,128 wh=22x49 · grp=groupTime
- TextField `n124`  · data=text=10474----<autogen-end>---- · xy=143,141 wh=48x32 · grp=groupTime
- Group `groupTime`  · xy=102,128 wh=386x49 · gear=Disp:time[显示] · rel→
- Image `n112`  · xy=282,471 wh=361x26 · grp=n114 · gear=Disp:predict[预告3]
- Image `n113`  · xy=439,480 wh=9x9 · grp=n114 · gear=Disp:predict[预告3]
- TextField `n58`  · data=text=12845----<autogen-end>---- · xy=458,470 wh=124x29 · grp=n114 · gear=Disp:predict[预告3]
- TextField `n61`  · data=text=12846----<autogen-end>---- · xy=304,470 wh=124x29 · grp=n114 · gear=Disp:predict[预告3]
- Group `n114`  · xy=282,470 wh=361x29 · rel→
- Button `bthReservation`  · title=预约提醒 · xy=862,503 wh=85x85 · gear=Disp:type[预告] · rel→  · ctrl: `button`[up,down] `State`[未预约,已预约]
  - Image `n16`  · xy=3,0 wh=80x80
  - Image `n15`  · xy=24,18 wh=43x41
  - Image `n20`  · xy=-14,55 wh=115x38 · gear=Disp:State[已预约],XY:State,Size:State
  - Image `n19`  · xy=-12,53 wh=117x42 · gear=Disp:State[未预约],XY:State,Size:State
  - Image `n18`  · xy=3,0 wh=81x81 · gear=Disp:State[已预约]
  - Image `n17`  · xy=9,6 wh=66x65 · gear=Disp:State[已预约]
  - TextField `title`  · data=gearText=0,1-none|none----<autogen-end>---- · text=预约提醒 · xy=-8,57 wh=106x32 · gear=Color:button,Text:State · rel→bthReservation
- Graph `n118`  · xy=86,529 wh=760x44 · grp=groupBtn
- Graph `n119`  · xy=337,530 wh=2x43 · grp=groupBtn
- Graph `n120`  · xy=592,530 wh=2x43 · grp=groupBtn
- Button `pre1`  · data=title=13187----<autogen-end>---- · title=新沙盘 新武将 · xy=87,530 wh=250x44 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=0,0 wh=250x44 · gear=Disp:button[down,3] · rel→pre1
  - TextField `title`  · text=新沙盘 新武将 · xy=8,5 wh=232x32 · gear=Color:button · rel→pre1
- Button `pre2`  · data=title=13188----<autogen-end>---- · title=新增玩法 · xy=342,530 wh=250x44 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=0,0 wh=250x44 · gear=Disp:button[down,3] · rel→pre2
  - TextField `title`  · text=新增玩法 · xy=8,5 wh=232x32 · gear=Color:button · rel→pre2
- Button `pre3`  · data=title=13370----<autogen-end>---- · title=策论争锋 · xy=597,530 wh=250x44 · grp=groupBtn  · ctrl: `button`[up,down]
  - Image `n1`  · xy=0,0 wh=250x44 · gear=Disp:button[down,3] · rel→pre3
  - TextField `title`  · text=策论争锋 · xy=8,5 wh=232x32 · gear=Color:button · rel→pre3
- Group `groupBtn`  · xy=86,529 wh=761x45 · grp=n125
- Group `n125`  · xy=86,529 wh=761x45 · rel→

---

