# Chase  `w1kszo2u`

## Assets

- **Atlas**: ``
- **Image**: `bg_list_01`, `bg1`, `btn_close_02`, `ime_db1`, `img_biaoti`, `img_db2`, `img_yiwancheng`

---

## Button6  `uo2n5`

ctrl: `button`[up,down,over,selectedOver]
- Image `n4`  · xy=0,0 wh=50x50 · gear=Disp:button[up] · rel→
- Image `n5`  · xy=0,0 wh=50x50 · gear=Disp:button[down] · rel→
- Image `n6`  · xy=0,0 wh=50x50 · gear=Disp:button[over] · rel→
- Image `n7`  · xy=0,0 wh=50x50 · gear=Disp:button[selectedOver] · rel→

---

## Chase  `uo2n0`

- Graph `imgBg`  · xy=-163,-102 wh=1600x960 · rel→
- Image `bgimg`  · xy=-172,1 wh=1620x720 · rel→
- List `list`  → item: `ui://w1kszo2uuo2n6`  · xy=470,129 wh=900x535 · rel→
- Button `bthClose`  · xy=1198,132 wh=50x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→bthClose
- Image `imgTitle`  · data=src=ui/activity/img_zhuigan.png----<autogen-end>---- · xy=71,164 wh=72x179 · rel→
- TextField `txtTitle1`  · text=当落后于九州服务器标准水平时， · xy=67,472 wh=270x28 · grp=n10
- TextField `txtTitle2`  · text=将激活追赶加成， · xy=68,502 wh=137x28 · grp=n10
- TextField `txtTitle3`  · text=助力玩家追赶九州标准水平 · xy=219,502 wh=232x28 · grp=n10
- Group `n10`  · xy=67,472 wh=384x58 · rel→

---

## Component1  `uo2n6`

ctrl: `chase`[共鸣等级,城建等级,技能经验,专武强化] `state`[激活中,未激活]
- Image `imgDb2`  · xy=91,185 wh=373x78
- Image `bgimg`  · xy=88,65 wh=380x204
- Image `imgDb1`  · xy=94,228 wh=367x31 · gear=Disp:state[未激活]
- TextField `txtTitle`  · data=text=8664----gearText=0,1,2,3-text_8664|none|none|none----<a… · text=共鸣等级 · xy=224,64 wh=108x36 · gear=Text:chase
- TextField `txtTjsm`  · data=gearText=0,1,2-none|none|none----<autogen-end>---- · text=当您的共鸣等级低于服务器标准水平时激活 · xy=91,111 wh=377x66 · gear=Text:chase
- TextField `txtZgzy`  · text=追赶增益 · xy=94,189 wh=73x33
- TextField `txtZysm`  · data=gearText=1,2,3-none|none|none----<autogen-end>---- · text=开荒共鸣经验提升50% · xy=91,214 wh=373x58 · gear=Disp:state[激活中],Text:chase
- TextField `txtZysm2`  · text=已超过服务器标准水平 · xy=91,226 wh=373x38 · gear=Disp:state[未激活]
- Image `imgState`  · xy=378,192 wh=78x27 · grp=n9 · gear=Disp:state[激活中]
- TextField `txtState`  · text=激活中 · xy=376,189 wh=85x33 · grp=n9 · gear=Disp:state[激活中]
- Group `n9`  · xy=376,189 wh=85x33 · gear=Disp:state[激活中]

---

