# Travel  `x8ct275d`

## Assets

- **Atlas**: ``
- **Image**: `bg_title_name`, `bg_union_main`, `bg_wenzizhiyin`, `btn_dh`, `btn_dh_01`, `btn_dh2`, `btn_dh3`, `btn_dh4`, `btn_xg`, `icon_dialogbox_jantou`, `img_next`, `ybb_icon`, `ybb_icon_01`, `ybb_icon_03`, `zysj_btn_00`, `zysj_btn_02`, `zysj_btn_04`

---

## BlackCreateTips  `rdhe7k`

- Graph `eff`  · xy=0,0 wh=0x0
- Image `n13`  · xy=0,-54 wh=300x34
- TextField `labelTips`  · data=text=7340----<autogen-end>---- · xy=0,-54 wh=224x32

---

## btnSkip  `jo04j`

ctrl: `button`[up,down,over,selectedOver]
- Image `n4`  · data=src=ui/travel/img_next.png----<autogen-end>---- · xy=1,-1 wh=98x42 · rel→
- extGLoader `n5`  · data=src=ui/travel/img_next.png----<autogen-end>---- · icon=bav2t8sjkrui1w9zugc · xy=1,0 wh=98x42

---

## ButtonChooseList  `ljyd2b`

ctrl: `Button`[up,down,disabled] `State`[默认,正确,错误,搁置] `Num`[A,B,C,D]
- extGLoader `n12`  · data=gearIcon=1,2,3-ui://x8ct275dukh85t|ui://x8ct275dukh85u|ui://… · icon=x8ct275dljyd2c · xy=0,0 wh=376x52 · gear=Disp:State[默认],Icon:State,Disp2:Num
- extGLoader `n9`  · data=gearIcon=0,1,2,3-ui://x8ct275dljyd2c|ui://x8ct275dukh85t|ui:… · icon=x8ct275dljyd2c · xy=6,0 wh=360x66 · gear=Disp:Button[up,down,disabled],Icon:State,Disp2:State
- TextField `title`  · data=text=12970----<autogen-end>---- · xy=186,33 wh=56x36 · gear=Disp:Button[up,down,2,disabled]
- TextField `labelNum`  · data=text=10114----gearText=1,2,3-text_10113|text_10114|none-text… · text=A · xy=38,31 wh=0x40 · gear=Disp:State[默认,正确,错误],Text:Num

---

## clickEffArea  `onfq4o`

- Graph `clickEff`  · xy=0,0 wh=0x0

---

## ComEventIcon  `jo04l`

ctrl: `Type`[问答,明灯探宝,会武,讨伐黑山,武将拜访] `Event`[未触发,已触发] `IfFight`[否,是]
trans: `t0`
- extGLoader `loadIcon`  · data=gearIcon=1,2,3,4-ui://x8ct275dolj528|ui://x8ct275difeu52|ui:… · icon=x8ct275djo04n · xy=21,23 wh=52x52 · grp=n3 · gear=Icon:Type
- Image `n1`  · xy=-14,-10 wh=70x76 · grp=n3
- Graph `effPoint`  · xy=-5,-12 wh=0x0 · grp=n3
- Group `n3`  · xy=-14,-12 wh=70x78 · gear=Disp:Event[已触发]
- Component `clickEff`  · xy=22,24 wh=0x0
  - Graph `clickEff`  · xy=0,0 wh=0x0

---

## Dialogue  `jo04h`

ctrl: `ifChoose`[否,是] `skip`[显示,隐藏]
- extGLoader `imgBg`  · xy=-170,-120 wh=1620x960 · rel→
- extGLoader `imgRoles`  · icon=hz0pqm7nglk782 · xy=34,-229 wh=1212x1500 · rel→
- Image `n19`  · xy=-170,276 wh=1620x445 · rel→
- extGLoader `imgnextstep`  · icon=x8ct275dcg7f7q · xy=1063,566 wh=120x80 · grp=groupframe
- RichTextField `txtDialogue`  · xy=135,565 wh=933x76 · grp=groupframe
- Image `n21`  · xy=127,667 wh=1016x1 · grp=groupframe
- Group `groupframe`  · xy=127,565 wh=1056x103 · rel→
- Image `n18`  · xy=137,515 wh=160x38 · grp=groupRoleName · rel→txtRoleNameOthers
- TextField `txtRoleNameOwn`  · xy=189,515 wh=56x36 · grp=groupRoleName
- TextField `txtRoleNameOthers`  · xy=189,515 wh=56x36 · grp=groupRoleName
- Group `groupRoleName`  · xy=137,515 wh=160x38 · rel→
- Graph `effNextstep`  · data=uiEffect=10146 · xy=1082,561 wh=80x80 · rel→
- Graph `ClickBg`  · xy=-170,-120 wh=1620x960 · rel→
- List `listChoose`  → item: `ui://x8ct275dljyd2b`  · xy=832,215 wh=376x295 · gear=Disp:ifChoose[是] · rel→
- Button `n4`  · data=title=6706----selectedTitle=6706----<autogen-end>---- · title=跳过 · xy=1061,24 wh=164x42 · gear=Disp:skip[显示] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n4`  · data=src=ui/travel/img_next.png----<autogen-end>---- · xy=33,-1 wh=98x42 · rel→n4
  - extGLoader `n5`  · data=src=ui/travel/img_next.png----<autogen-end>---- · icon=bav2t8sjkrui1w9zugc · xy=1,0 wh=98x42

---

