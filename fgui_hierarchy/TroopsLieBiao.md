# TroopsLieBiao  `up4aydaw`

## Assets

- **Atlas**: ``
- **Image**: `bg_duihua_01`, `bg_duihua_02`, `bg_duihua_03`, `bg_sm_02`, `bg_sm_03`, `bg_xwt`, `bg_zjmgh`, `bg_zjmgh1`, `bg_ztdb`, `bg_zyj_jdt00`, `bg_zyj_jdt01`, `btn_chetui`, `btn_chetui1`, `btn_chetui2`, `btn_chetui3`, `btn_qx`, `hero_bg_1`, `icon_battle_xuetiao_00`, `icon_battle_xuetiao_01`, `icon_battle_xuetiao_02`, `icon_battle_xuetiao_03`, `icon_battle_xuetiao_04`, `icon_battle_xuetiao_ruo`, `icon_bd`, `icon_bd2`, `icon_bd3`, `icon_bjd`, `icon_che`, `icon_dayingbuqu01`, `icon_dayingbuqu02`, `icon_duiwu_00`, `icon_duiwu_01`, `icon_fh`, `icon_hs`, `icon_qwbb`, `icon_renwu_klq_00`, `icon_shenshou_01`, `icon_shenshou_02`, `icon_ship`, `icon_tsc00`, `icon_tsc01`, `icon_yingzhai`, `icon_yubeibing`, `icon_yunshu_00`, `icon_yunshu_01`, `icon_zhiyuan`, `icon_zzc00`, `icon_zzc01`, `progress_troops_skill01`, `progress_troops_skill03`, `progressbar_sx_1`, `soldier_txbg_00`, `soldier_txbg_01`

---

## ButtonAddSoldier  `quujqp`

- Image `imgBg`  · xy=0,0 wh=84x32
- Image `n51`  · xy=30,5 wh=28x20

---

## ButtonAssist  `it2sp8`

- Image `img`  · xy=12,13 wh=30x30

---

## ButtonAssOpTip  `me0tqn`

ctrl: `button`[up,down]
- Image `n48`  · xy=63,16 wh=126x32 · grp=groupGetTip
- TextField `n49`  · data=text=12339----<autogen-end>---- · xy=62,16 wh=104x29 · grp=groupGetTip
- Group `groupGetTip`  · xy=0,0 wh=126x32

---

## ButtonBackCity  `nydsr5`

- Image `imgBg`  · xy=0,0 wh=84x32
- Image `n51`  · xy=29,4 wh=32x24

---

## Buttonche  `voraqa`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=34x34 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=34x34 · gear=Disp:button[down,selectedOver] · rel→

---

## ButtonCheckBox  `jdvpox`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=1,0 wh=84x32 · gear=Disp:button[down]
- Image `n44`  · xy=1,0 wh=84x32 · gear=Disp:button[up]
- Image `imgCheckBox`  · xy=-7,-2 wh=40x40
- Image `imgOn`  · xy=1,1 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · text=@标题 · xy=43,15 wh=58x29 · gear=Color:button

---

## ButtonGain  `x0wqp6`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=72x68 · gear=Disp:button[up] · rel→
- Image `n1`  · xy=0,0 wh=72x68 · gear=Disp:button[down] · rel→
- Image `n2`  · xy=0,0 wh=72x68 · gear=Disp:button[over] · rel→
- Image `n3`  · xy=0,0 wh=72x68 · gear=Disp:button[selectedOver] · rel→

---

## ButtonHome  `m6m4p3`

- Image `imgBg`  · xy=0,0 wh=84x32
- TextField `n50`  · data=text=1043----<autogen-end>---- · xy=21,1 wh=48x32
- Image `n51`  · xy=32,3 wh=24x22

---

## ButtonReback  `oi9gpy`

- Image `imgBg`  · xy=0,0 wh=84x32
- TextField `n50`  · data=text=9518----<autogen-end>---- · xy=18,-1 wh=48x32
- Image `n51`  · xy=30,5 wh=24x22

---

## ButtonTitleTab  `jdvpoy`

ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
- Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
- extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawd08dpq · xy=33,16 wh=20x20 · gear=Disp:button[up],Icon:Type
- extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawd08dpr · xy=33,16 wh=20x20 · gear=Disp:button[down],Icon:Type

---

## Buttonxq  `voraq8`

ctrl: `button`[up,down,over,selectedOver]
- Image `n2`  · xy=0,0 wh=84x32
- Image `n0`  · xy=34,10 wh=20x12

---

## ComListTroops  `nk9mqj`

- List `listTroops`  → item: `ui://up4aydawgpi0of`  · xy=318,0 wh=210x378 · rel→

---

## ComListTSC  `nk9mqk`

- List `listTSC`  → item: `ui://up4aydawoi9gpx`  · xy=319,0 wh=211x378 · rel→

---

## ComPointLeft  `uukjqu`

*(no children)*

---

## ComRageState  `rqomqx`

ctrl: `state`[可使用,不可使用] `progressBar`[隐藏,显示] `size`[小,大] `disabled`[否,是]
- ProgressBar `n2`  · xy=7,7 wh=82x82 · gear=Disp:progressBar[显示],XY:size,Size:size,Disp2:disabled  · ctrl: `state`[常态,使用中]
  - Image `bg`  · xy=0,0 wh=82x82
  - Image `bar`  · xy=0,0 wh=82x82 · gear=Color:state
- Component `n0`  · xy=-38,-38 wh=120x120 · gear=XY:size,Size:size,Look:state  · ctrl: `type`[主动技能,被动技能] `frame`[隐藏,红,黄,蓝]
  - Image `n28`  · xy=22,21 wh=84x84 · gear=Disp:type[被动技能]
  - extGLoader `icon`  · data=gearIcon=0,1-ui://gj0bpf4sh03seh|ui://gj0bpf4sh03seh----<aut… · icon=8j9fnm87oqpfvb3q9j · xy=64,63 wh=128x126 · gear=Size:type,Icon:type
  - Image `n29`  · xy=0,0 wh=128x126 · gear=Disp:frame[红],Disp2:type
  - Image `n30`  · xy=0,0 wh=128x126 · gear=Disp:frame[黄],Disp2:type
  - Image `n31`  · xy=0,0 wh=128x126 · gear=Disp:frame[蓝],Disp2:type
- Image `n4`  · xy=7,7 wh=31x31 · gear=Disp:disabled[是] · rel→n0

---

## ComTroopOperate  `cv7mq0`

ctrl: `MoreSelectBtn`[否,是] `Page`[部曲,投石车,神兽,玄工投石车] `showSelect`[否,是] `Select`[否,是] `AddSoldier`[不显示,有补给点，显示补兵] `BackCity`[否,是]
- Button `btnBackCity`  · xy=171,2 wh=84x32 · grp=n8 · gear=Disp:BackCity[是],Disp2:showSelect
  - Image `imgBg`  · xy=0,0 wh=84x32
  - Image `n51`  · xy=29,4 wh=32x24
- Button `btnAddSoldier`  · xy=262,2 wh=84x32 · grp=n8 · gear=Disp:AddSoldier[有补给点，显示补兵],Disp2:showSelect
  - Image `imgBg`  · xy=0,0 wh=84x32
  - Image `n51`  · xy=30,5 wh=28x20
- Button `btnHome`  · xy=262,2 wh=84x32 · grp=n6 · gear=Disp:Page[部曲]
  - Image `imgBg`  · xy=0,0 wh=84x32
  - TextField `n50`  · data=text=1043----<autogen-end>---- · xy=21,1 wh=48x32
  - Image `n51`  · xy=32,3 wh=24x22
- Button `n3`  · xy=262,2 wh=84x32 · grp=n6 · gear=Disp:Page[投石车,神兽]
  - Image `imgBg`  · xy=0,0 wh=84x32
  - TextField `n50`  · data=text=9518----<autogen-end>---- · xy=18,-1 wh=48x32
  - Image `n51`  · xy=30,5 wh=24x22
- Group `n6`  · xy=262,2 wh=84x32 · grp=n8 · gear=Disp:Select[是]
- Button `btnMoreSelect`  · data=title=5442----<autogen-end>---- · title=多选 · xy=171,2 wh=84x30 · grp=n8 · gear=Disp:showSelect[是]  · ctrl: `button`[up,down]
  - Image `imgBg`  · xy=1,0 wh=84x32 · gear=Disp:button[down]
  - Image `n44`  · xy=1,0 wh=84x32 · gear=Disp:button[up]
  - Image `imgCheckBox`  · xy=-7,-2 wh=40x40
  - Image `imgOn`  · xy=1,1 wh=42x30 · gear=Disp:button[down]
  - TextField `title`  · text=多选 · xy=43,15 wh=44x29 · gear=Color:button
- Group `n8`  · xy=171,2 wh=0x0 · grp=n4 · rel→
- Group `n4`  · xy=171,2 wh=0x0

---

## ComTroopsGroup  `xqw3pz`

ctrl: `c1`[有编组,未编组] `select`[否,是]
- Graph `clickArea`  · xy=0,0 wh=60x60
- Image `n3`  · xy=0,0 wh=48x60 · gear=Disp:select[否,是]
- Image `n7`  · xy=0,0 wh=48x60 · gear=Disp:select[是]
- Image `n13`  · xy=8,34 wh=20x20 · grp=n4 · gear=Disp:select[是]
- Image `n0`  · xy=8,34 wh=20x20 · grp=n4 · gear=Disp:select[否]
- TextField `n1`  · text=组3 · xy=24,15 wh=14x29 · grp=n4 · gear=Color:select
- TextField `txtTroopCnt`  · data=text=3793----<autogen-end>---- · xy=33,44 wh=14x29 · grp=n4 · gear=Color:select
- Group `n4`  · xy=7,0 wh=34x58 · gear=Disp:c1[有编组]
- TextField `n5`  · data=text=1084----<autogen-end>---- · xy=10,14 wh=26x32 · gear=Disp:c1[未编组],Color:select

---

## HeroBubble  `fn5iow`

- Image `imggBubble`  · xy=0,0 wh=159x44 · grp=groupBubble · rel→txtTalk
- TextField `txtTalk`  · xy=1,0 wh=150x43 · grp=groupBubble
- Group `groupBubble`  · xy=0,0 wh=159x44

---

## kr/ButtonCheckBox  `12d1mrd`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=1,0 wh=84x32 · gear=Disp:button[down]
- Image `n44`  · xy=1,0 wh=84x32 · gear=Disp:button[up]
- Image `imgCheckBox`  · xy=-7,-2 wh=40x40
- Image `imgOn`  · xy=1,1 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · text=@标题 · xy=42,15 wh=74x29 · gear=Color:button

---

## prgTroopsHP  `jwibph`

ctrl: `c1`[敌对,联盟成员,自己,同盟成员]
- Image `imgBg`  · xy=0,0 wh=72x72 · rel→
- extGLoader `bar`  · data=gearIcon=0,1,2,3-ui://up4aydawjwibpi|ui://up4aydawjwibpl|ui:… · icon=up4aydawjwibpi · xy=4,4 wh=64x64 · gear=Icon:c1 · rel→

---

## ProgressBar_02  `kqrur4`

ctrl: `state`[常态,使用中]
- Image `bg`  · xy=0,0 wh=82x82
- Image `bar`  · xy=0,0 wh=82x82 · gear=Color:state

---

## ProgressBar_Skill  `rqomqy`

- Image `bg`  · xy=0,0 wh=62x7
- Image `bar`  · xy=2,2 wh=58x3

---

## ScrollBar1  `pts8qf`

- Graph `n0`  · xy=0,0 wh=17x200 · rel→
- Graph `bar`  · xy=0,0 wh=17x200 · rel→
- Button `grip`  · xy=0,20 wh=17x20  · ctrl: `button`[up,down,over,selectedOver]
  - Graph `n0`  · xy=0,0 wh=17x20 · gear=Disp:button[up] · rel→grip
  - Graph `n1`  · xy=0,0 wh=17x20 · gear=Disp:button[over] · rel→grip
  - Graph `n2`  · xy=0,0 wh=17x20 · gear=Disp:button[down,selectedOver] · rel→grip

---

## ScrollBar1_grip  `pts8qe`

ctrl: `button`[up,down,over,selectedOver]
- Graph `n0`  · xy=0,0 wh=17x20 · gear=Disp:button[up] · rel→
- Graph `n1`  · xy=0,0 wh=17x20 · gear=Disp:button[over] · rel→
- Graph `n2`  · xy=0,0 wh=17x20 · gear=Disp:button[down,selectedOver] · rel→

---

## TroopsLieBiao  `hbjv0`

ctrl: `TitleTab`[否,是] `Page`[部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋] `troopGroup`[否,是] `MoreSelect`[否,是] `MoreSelectBtn`[否,是] `Select`[否,是] `GetOpTip`[隐藏,显示] `MapOutIn`[外城,内城] `Jiantou`[关闭,打开] `TroopDetail`[隐藏,显示] `MenuTank`[隐藏,显示] `MenuGB`[隐藏,显示] `MenuXG`[隐藏,显示] `MenuZZC`[隐藏,显示] `MenuAct1101`[隐藏,显示]
- Graph `touchRange`  · xy=1131,147 wh=200x503 · rel→
- List `n56`  → item: `ui://up4aydawxqw3pz`  · xy=1041,174 wh=48x366 · grp=groupTroop
- Group `groupTroop`  · xy=1041,174 wh=48x366 · gear=Disp:MoreSelectBtn[是],Disp2:troopGroup · rel→
- Button `btnAssTeam`  · xy=1250,138 wh=126x32 · grp=n44 · gear=Disp:GetOpTip[显示]  · ctrl: `button`[up,down]
  - Image `n48`  · xy=63,16 wh=126x32 · grp=groupGetTip
  - TextField `n49`  · data=text=12339----<autogen-end>---- · xy=62,16 wh=104x29 · grp=groupGetTip
  - Group `groupGetTip`  · xy=0,0 wh=126x32
- Image `imgTitleBg`  · xy=1284,152 wh=68x34 · grp=imgTitleTab · rel→n61
- Image `imgTitleBg1`  · xy=1251,135 wh=68x34 · grp=imgTitleTab · rel→imgTitleBg
- Button `btnTabTroop`  · xy=1284,152 wh=64x32 · grp=n61  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawd08dpq · xy=33,16 wh=20x20 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawd08dpr · xy=33,16 wh=20x20 · gear=Disp:button[down],Icon:Type
- Button `btnTabTroopAct1101`  · xy=1348,152 wh=64x32 · grp=n61 · gear=Disp:MenuAct1101[显示]  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawl38trc · xy=33,16 wh=28x20 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawl38trd · xy=33,16 wh=28x20 · gear=Disp:button[down],Icon:Type
- Button `btnTabVArmy`  · xy=1348,152 wh=64x32 · grp=n61 · gear=Disp:MenuTank[显示]  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawppiuqb · xy=33,16 wh=28x24 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawppiuqc · xy=33,16 wh=28x24 · gear=Disp:button[down],Icon:Type
- Button `btnTabGB`  · xy=1412,152 wh=64x32 · grp=n61 · gear=Disp:MenuGB[显示]  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawugreqv · xy=33,16 wh=22x22 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawugreqw · xy=33,16 wh=22x22 · gear=Disp:button[down],Icon:Type
- Button `btnTabXG`  · xy=1476,152 wh=64x32 · grp=n61 · gear=Disp:MenuXG[显示]  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawppiuqb · xy=33,16 wh=28x24 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawppiuqc · xy=33,16 wh=28x24 · gear=Disp:button[down],Icon:Type
- Button `btnTabZZC`  · xy=1348,151 wh=64x32 · grp=n61 · gear=Disp:MenuZZC[显示]  · ctrl: `button`[up,down] `Type`[出征部曲,投石车,神兽,玄工投石车,辎重车,部曲-百战夺锋]
  - Image `imgChoose`  · xy=32,16 wh=64x30 · gear=Disp:button[down]
  - extGLoader `imgUp`  · data=gearIcon=0,1-ui://up4aydawd08dpq|ui://up4aydawppiuqb----<aut… · icon=up4aydawf87br9 · xy=33,16 wh=34x24 · gear=Disp:button[up],Icon:Type
  - extGLoader `imgDown`  · data=gearIcon=0,1-ui://up4aydawd08dpr|ui://up4aydawppiuqc----<aut… · icon=up4aydawf87bra · xy=33,16 wh=34x24 · gear=Disp:button[down],Icon:Type
- Group `n61`  · xy=1252,136 wh=64x32 · grp=imgTitleTab
- Group `imgTitleTab`  · xy=1250,135 wh=69x34 · grp=n44 · gear=Disp:TitleTab[是]
- Button `btnTroopDetail`  · xy=1322,137 wh=84x32 · grp=n44 · gear=Disp:TroopDetail[显示],Disp2:MapOutIn  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n2`  · xy=0,0 wh=84x32
  - Image `n0`  · xy=34,10 wh=20x12
- Group `n44`  · xy=1250,135 wh=0x0 · grp=n40 · rel→
- Graph `graphSingle`  · xy=1374,172 wh=12x370 · grp=n48 · rel→
- List `listTroops`  → item: `ui://up4aydawgpi0of`  · xy=1384,172 wh=210x370 · grp=n48 · gear=Disp:Page[部曲,部曲-百战夺锋]
- List `listTSC`  → item: `ui://up4aydawoi9gpx`  · xy=1384,172 wh=211x370 · grp=n48 · gear=Disp:Page[投石车,玄工投石车]
- List `listGB`  → item: `ui://up4aydawoi9gpx`  · xy=1384,172 wh=211x370 · grp=n48 · gear=Disp:Page[神兽]
- List `listZZC`  → item: `ui://up4aydawipq3r7`  · xy=1384,174 wh=211x370 · grp=n48 · gear=Disp:Page[辎重车]
- Graph `graphMore`  · xy=1366,172 wh=19x370 · grp=n48 · rel→
- Group `n48`  · xy=1173,172 wh=211x372 · grp=n40 · rel→
- Group `n40`  · xy=1173,135 wh=211x409 · rel→
- Component `comTroopOperate`  · xy=1143,549 wh=107x36 · grp=n66 · gear=Disp:MapOutIn[外城],Disp2:Jiantou · rel→,n48  · ctrl: `MoreSelectBtn`[否,是] `Page`[部曲,投石车,神兽,玄工投石车] `showSelect`[否,是] `Select`[否,是] `AddSoldier`[不显示,有补给点，显示补兵] `BackCity`[否,是]
  - Button `btnBackCity`  · xy=106,2 wh=84x32 · grp=n8 · gear=Disp:BackCity[是],Disp2:showSelect
    - Image `imgBg`  · xy=0,0 wh=84x32
    - Image `n51`  · xy=29,4 wh=32x24
  - Button `btnAddSoldier`  · xy=197,2 wh=84x32 · grp=n8 · gear=Disp:AddSoldier[有补给点，显示补兵],Disp2:showSelect
    - Image `imgBg`  · xy=0,0 wh=84x32
    - Image `n51`  · xy=30,5 wh=28x20
  - Button `btnHome`  · xy=197,2 wh=84x32 · grp=n6 · gear=Disp:Page[部曲]
    - Image `imgBg`  · xy=0,0 wh=84x32
    - TextField `n50`  · data=text=1043----<autogen-end>---- · xy=21,1 wh=48x32
    - Image `n51`  · xy=32,3 wh=24x22
  - Button `n3`  · xy=197,2 wh=84x32 · grp=n6 · gear=Disp:Page[投石车,神兽]
    - Image `imgBg`  · xy=0,0 wh=84x32
    - TextField `n50`  · data=text=9518----<autogen-end>---- · xy=18,-1 wh=48x32
    - Image `n51`  · xy=30,5 wh=24x22
  - Group `n6`  · xy=197,2 wh=84x32 · grp=n8 · gear=Disp:Select[是]
  - Button `btnMoreSelect`  · data=title=5442----<autogen-end>---- · title=多选 · xy=106,2 wh=84x30 · grp=n8 · gear=Disp:showSelect[是]  · ctrl: `button`[up,down]
    - Image `imgBg`  · xy=1,0 wh=84x32 · gear=Disp:button[down]
    - Image `n44`  · xy=1,0 wh=84x32 · gear=Disp:button[up]
    - Image `imgCheckBox`  · xy=-7,-2 wh=40x40
    - Image `imgOn`  · xy=1,1 wh=42x30 · gear=Disp:button[down]
    - TextField `title`  · text=多选 · xy=43,15 wh=44x29 · gear=Color:button
  - Group `n8`  · xy=106,2 wh=0x0 · grp=n4 · rel→comTroopOperate
  - Group `n4`  · xy=171,2 wh=0x0
- Group `n66`  · xy=1143,549 wh=107x36 · gear=Disp:Page[部曲,投石车,神兽,玄工投石车,部曲-百战夺锋]

---

## TroopsLieBiaoBoss  `oa7wt`

ctrl: `Time`[否,是] `Choose`[否,是] `MoreSelect`[否,是] `LowHP`[正常,残血] `type`[玄武,白虎,麒麟]
trans: `t0`
- Image `imgChoose`  · xy=226,0 wh=324x70 · gear=Disp:Choose[是],XY:MoreSelect,Disp2:MoreSelect
- Image `n55`  · xy=278,36 wh=76x76 · gear=Disp:LowHP[残血] · rel→imgBg
- extGLoader `imgBg`  · icon=up4aydawppiuqd · xy=278,36 wh=58x58 · grp=groupHero
- extGLoader `loaderIcon`  · data=gearIcon=0,1,2-ui://hz0pqm7nkd69lm8a0v|ui://hz0pqm7nkd69lm8a… · icon=hz0pqm7nkd69lm8a0v · xy=278,36 wh=53x53 · grp=groupHero · gear=Icon:type
- Image `imgProgressBg`  · xy=253,59 wh=48x8 · grp=groupHero
- ProgressBar `progressTroops`  · xy=256,61 wh=44x4 · grp=groupHero · gear=Disp:LowHP[正常]
  - Image `bar`  · xy=0,0 wh=44x4 · rel→progressTroops
- TextField `txtTime`  · xy=277,52 wh=42x24 · grp=groupHero · gear=Disp:Time[是]
- ProgressBar `n56`  · xy=256,61 wh=44x4 · grp=groupHero · gear=Disp:LowHP[残血]
  - Image `bar`  · xy=0,0 wh=44x4
- Component `comTroopState`  · xy=290,-2 wh=0x46 · grp=groupHero  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- Group `groupHero`  · xy=249,-2 wh=58x69 · gear=XY:MoreSelect
- Graph `clickArea`  · xy=195,0 wh=117x68
- Button `btnSelect`  · xy=296,38 wh=60x60 · gear=Disp:MoreSelect[是]  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnSelect
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnSelect
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]

---

## TroopsLieBiaoCollection  `fep7p2`

ctrl: `Time`[否,是] `Choose`[否,是] `Progress`[隐藏,显示]
- Image `imgChoose`  · xy=0,3 wh=242x68 · gear=Disp:Choose[是]
- Image `n53`  · xy=69,4 wh=100x102 · grp=groupHead
- Component `comHeroIcon`  · xy=100,36 wh=116x116 · grp=groupHead  · ctrl: `Grade`[橙,紫] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,未派遣武将工作中] `Kind`[政务将（政）,学识将（学）,名声将（魅）,不显示] `Star`[0星,1星,2星,3星,4星,5星] `Name`[显示,不显示] `Situation`[显示星级和等级,不显示星级和等级] `Round`[方形头像,圆形头像] `Choose`[未选中,选中 ] `PolStateIcon`[显示,隐藏] `lock`[已拥有,未有]
  - extGLoader `imgRankKuang`  · data=gearIcon=1-ui://hz0pqm7noeptipkfr8----<autogen-end>---- · icon=hz0pqm7noeptipkfr8 · xy=0,1 wh=116x115 · grp=PolHero · gear=Disp:SlotState[已派遣武将],Icon:Grade
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=58,58 wh=114x114 · grp=PolHero · gear=Disp:SlotState[已派遣武将,未派遣武将工作中]
  - extGLoader `imgFrame`  · data=gearIcon=1,0-ui://hz0pqm7nhwvuipkfgz|ui://hz0pqm7nhwvuipkfgy… · icon=hz0pqm7nhwvuipkfgz · xy=0,0 wh=116x116 · grp=PolHero · gear=Disp:SlotState[已派遣武将,未派遣武将工作中],Icon:Grade
  - Image `imgBg`  · xy=60,62 wh=126x126 · grp=PolHero · gear=Disp:SlotState[未派遣武将,槽位未解锁,未派遣武将工作中]
  - Image `imgEmptyTroop`  · xy=60,62 wh=126x126 · grp=PolHero · gear=Disp:SlotState[未派遣武将工作中]
  - Image `img_kuang`  · xy=0,0 wh=116x116 · grp=PolHero · gear=Disp:Choose[选中 ]
  - Group `PolHero`  · xy=-3,-1 wh=126x126 · gear=Disp:Round[方形头像]
  - Image `n77`  · xy=60,58 wh=106x106 · grp=groupRound · gear=Disp:Choose[选中 ]
  - extGLoader `imgRankRound`  · data=gearIcon=1,0-ui://hz0pqm7nf1f4ipkfp0|ui://hz0pqm7nf1f4ipkfp2… · icon=hz0pqm7nf1f4ipkfp0 · xy=59,59 wh=100x100 · grp=groupRound · gear=Disp:SlotState[已派遣武将],Icon:Grade
  - Component `n76`  · xy=59,59 wh=84x84 · grp=groupRound · gear=Disp:SlotState[已派遣武将]  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=84x84 · rel→n76
    - Graph `imgMask`  · xy=0,1 wh=84x84 · gear=XY:item,Size:item,Look:item · rel→n76
  - extGLoader `imgK2`  · data=gearIcon=0-ui://hz0pqm7na2rqlm8a04----<autogen-end>---- · icon=hz0pqm7na2rqlm8a03 · xy=16,15 wh=88x88 · grp=groupRound · gear=Disp:Round[圆形头像],Icon:Grade
  - Image `n90`  · xy=14,15 wh=122x122 · grp=groupRound · gear=Disp:lock[未有]
  - Image `imgNotHave`  · xy=88,87 wh=28x28 · grp=groupRound · gear=Disp:lock[未有]
  - Image `n88`  · xy=71,66 wh=48x48 · grp=groupLv · gear=Disp:Grade[橙],Disp2:lock
  - Image `n89`  · xy=70,65 wh=50x50 · grp=groupLv · gear=Disp:Grade[紫],Disp2:lock
  - TextField `txtLvRound`  · text=11 · xy=84,73 wh=23x34 · grp=groupLv · gear=Disp:lock[已拥有]
  - Group `groupLv`  · xy=70,65 wh=50x50 · grp=groupRound · gear=Disp:Situation[显示星级和等级]
  - Group `groupRound`  · xy=-23,-24 wh=167x165 · gear=Disp:Round[圆形头像]
  - Image `starBg`  · xy=4,81 wh=108x31 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Image `starBg2`  · xy=4,81 wh=108x31 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - extGLoader `Star_01`  · data=gearIcon=1,2,3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kf… · icon=hz0pqm7nhlyj1z · xy=9,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_02`  · data=gearIcon=2,3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo… · icon=hz0pqm7nhlyj1z · xy=23,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_03`  · data=gearIcon=3,4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo|u… · icon=hz0pqm7nhlyj1z · xy=37,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_04`  · data=gearIcon=4,5-ui://hz0pqm7ndwz1kfeo|ui://hz0pqm7ndwz1kfeo----… · icon=hz0pqm7nhlyj1z · xy=51,94 wh=14x15 · grp=star · gear=Icon:Star
  - extGLoader `Star_05`  · data=gearIcon=5-ui://hz0pqm7ndwz1kfeo----<autogen-end>---- · icon=hz0pqm7nhlyj1z · xy=65,94 wh=14x15 · grp=star · gear=Icon:Star
  - Group `star`  · xy=9,94 wh=70x15 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Image `imgNameBg`  · xy=58,130 wh=114x28 · grp=Shuxing · gear=Disp:Name[显示]
  - TextField `txt_PolHeroName`  · xy=8,116 wh=98x29 · grp=Shuxing · gear=Disp:Name[显示],Color:Grade
  - Image `bgLv`  · xy=84,74 wh=31x50 · grp=Shuxing
  - TextField `txt_dengji`  · data=text=3801----<autogen-end>---- · xy=86,83 wh=24x32 · grp=Shuxing · gear=Disp:Situation[显示星级和等级]
  - Group `Shuxing`  · xy=1,74 wh=114x71 · gear=Disp:SlotState[已派遣武将],Disp2:Round
  - Graph `effPoint`  · xy=59,59 wh=0x0
  - Graph `effReward`  · xy=59,59 wh=0x0
  - extGLoader `Kind`  · data=gearIcon=0,1,2-ui/hero/icon_zheng.png|ui/hero/icon_xue.png|u… · icon=bav2t8sjghbpubin88 · xy=-5,-3 wh=42x42 · gear=Disp:SlotState[已派遣武将],Icon:Kind,Disp2:Kind
  - Image `imgLock`  · xy=58,58 wh=48x30 · gear=Disp:SlotState[槽位未解锁]
  - Image `imgAdd`  · xy=61,59 wh=42x47 · gear=Disp:SlotState[未派遣武将],XY:Round,Size:Round
  - Component `comState`  · xy=89,37 wh=46x46 · grp=n82 · gear=Disp:SlotState[已派遣武将],Disp2:Round  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Group `n82`  · xy=66,14 wh=46x46 · gear=Disp:PolStateIcon[显示]
  - Graph `effUp`  · xy=94,31 wh=0x0 · gear=Disp:lock[已拥有]
  - Graph `n93`  · xy=-1,-1 wh=118x146 · gear=Disp:Round[方形头像],Disp2:lock
  - Image `n94`  · xy=82,82 wh=28x28 · gear=Disp:lock[未有],Disp2:Round
- Group `groupHead`  · xy=42,-22 wh=127x128 · grp=groupHero
- Graph `imgTimeBg`  · xy=102,62 wh=62x14 · grp=groupTime
- TextField `txtTime`  · xy=102,62 wh=59x24 · grp=groupTime
- Group `groupTime`  · xy=71,50 wh=62x24 · grp=groupHero · gear=Disp:Time[是]
- Group `groupHero`  · xy=42,-22 wh=127x128 · rel→imgChoose
- Graph `imgProgressBg`  · xy=71,69 wh=62x6 · gear=Disp:Progress[显示]
- ProgressBar `progressFull`  · xy=71,69 wh=62x6 · gear=Disp:Progress[显示]
  - Graph `bar`  · xy=1,1 wh=30x4 · rel→progressFull
- Graph `rangeBubble`  · xy=70,51 wh=1x1

---

## TroopsLieBiaoHero  `gpi0of`

ctrl: `Injury`[否,是] `SoldierUp`[否,是] `Time`[否,是] `Choose`[否,是] `MoreSelect`[否,是] `Gain`[无,有] `LowHP`[正常,残血] `talk`[隐藏,显示] `LoseOpTip`[隐藏,显示] `MyTroop`[我的部曲,队友托管] `rageSKill`[否,是] `progressSkill`[隐藏,显示]
trans: `t0`
- Image `imgChoose`  · xy=226,0 wh=324x70 · gear=Disp:Choose[是],XY:MoreSelect,Disp2:MoreSelect
- Image `n55`  · xy=285,35 wh=78x78 · grp=groupHero · gear=Disp:LowHP[残血]
- Component `comHeroIcon`  · xy=254,2 wh=108x108 · grp=groupHero  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
  - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
  - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
  - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
  - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
  - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
    - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
  - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
  - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
  - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
  - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
  - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
  - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
  - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
  - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
  - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
  - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
  - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
  - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
  - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
  - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=64,59 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
  - TextField `txtHeroLv`  · xy=94,75 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
  - Group `groupLv`  · xy=64,56 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
  - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
  - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
  - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
  - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
  - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
  - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
  - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
  - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
  - Image `imgAdd`  · xy=54,54 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
  - Image `imgLock`  · xy=55,60 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
  - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
  - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
  - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
  - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
  - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
  - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
  - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
  - Graph `effProUp`  · xy=58,56 wh=0x0
  - Image `imgTroopBg`  · xy=74,13 wh=32x36 · grp=groupTroop
  - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=90,11 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
  - Group `groupTroop`  · xy=74,11 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
  - Component `comTroopState`  · xy=77,7 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
    - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
    - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
    - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
    - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
    - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
    - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
    - Graph `effectPoint`  · xy=23,23 wh=0x0
    - Graph `effectPointTop`  · xy=23,23 wh=0x0
  - Image `imgSoldierBg`  · xy=102,79 wh=46x46 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgSoldierBg01`  · xy=102,79 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
  - Image `imgOSoldierBg`  · xy=102,78 wh=46x46 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
  - Image `imgOSoldierBg01`  · xy=108,83 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
  - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
  - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=102,79 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
  - Graph `effSoldierType`  · xy=102,79 wh=0x0
  - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
  - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
  - Graph `effReward`  · xy=60,59 wh=0x0
  - Graph `effNew2`  · xy=26,29 wh=0x0
  - Graph `effUp`  · xy=19,27 wh=0x0
  - Graph `effNode`  · xy=54,54 wh=0x0
  - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
  - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
  - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
  - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
  - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
  - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
  - List `listStar`  · xy=13,93 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
  - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
  - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
  - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
  - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
  - Component `redPoint`  · xy=100,30 wh=0x0
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
  - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
  - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
  - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
  - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
- Image `imgBgInjury`  · xy=259,10 wh=56x56 · grp=groupInjury
- TextField `labelInjury`  · data=text=1328----<autogen-end>---- · xy=268,10 wh=40x26 · grp=groupInjury
- TextField `txtInjuryTime`  · xy=264,28 wh=47x26 · grp=groupInjury
- Group `groupInjury`  · xy=259,10 wh=56x56 · grp=groupHero · gear=Disp:Injury[是]
- Image `imgSoldierUp`  · xy=258,6 wh=18x26 · grp=groupHero
- ProgressBar `progressSkill`  · xy=261,66 wh=62x7 · grp=groupHero · gear=Disp:progressSkill[显示]
  - Image `bg`  · xy=0,0 wh=62x7
  - Image `bar`  · xy=2,2 wh=58x3
- Image `imgProgressBg`  · xy=260,58 wh=48x8 · grp=groupHero
- ProgressBar `n56`  · xy=262,60 wh=44x4 · grp=groupHero · gear=Disp:LowHP[残血]
  - Image `bar`  · xy=0,0 wh=44x4
- ProgressBar `progressTroops`  · xy=262,60 wh=44x4 · grp=groupHero · gear=Disp:LowHP[正常]
  - Image `bar`  · xy=0,0 wh=44x4 · rel→progressTroops
- Component `pointLeft`  · xy=240,41 wh=0x0 · grp=groupHero
- Group `groupHero`  · xy=240,-4 wh=122x114 · gear=XY:MoreSelect
- Graph `rangeBubble`  · xy=237,54 wh=1x1 · rel→groupHero
- Graph `clickArea`  · xy=207,1 wh=55x68
- Button `btnSelect`  · xy=296,34 wh=60x60 · gear=Disp:MoreSelect[是]  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnSelect
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnSelect
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Button `btnGain`  · xy=166,5 wh=72x68 · gear=Disp:Gain[有] · rel→groupHero  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=72x68 · gear=Disp:button[up] · rel→btnGain
  - Image `n1`  · xy=0,0 wh=72x68 · gear=Disp:button[down] · rel→btnGain
  - Image `n2`  · xy=0,0 wh=72x68 · gear=Disp:button[over] · rel→btnGain
  - Image `n3`  · xy=0,0 wh=72x68 · gear=Disp:button[selectedOver] · rel→btnGain
- Component `comRageState`  · xy=212,14 wh=43x42 · gear=Disp:rageSKill[是] · rel→groupHero  · ctrl: `state`[可使用,不可使用] `progressBar`[隐藏,显示] `size`[小,大] `disabled`[否,是]
  - ProgressBar `n2`  · xy=0,0 wh=82x82 · gear=Disp:progressBar[显示],XY:size,Size:size,Disp2:disabled  · ctrl: `state`[常态,使用中]
    - Image `bg`  · xy=0,0 wh=82x82
    - Image `bar`  · xy=0,0 wh=82x82 · gear=Color:state
  - Component `n0`  · xy=-43,-42 wh=128x126 · gear=XY:size,Size:size,Look:state  · ctrl: `type`[主动技能,被动技能] `frame`[隐藏,红,黄,蓝]
    - Image `n28`  · xy=22,21 wh=84x84 · gear=Disp:type[被动技能]
    - extGLoader `icon`  · data=gearIcon=0,1-ui://gj0bpf4sh03seh|ui://gj0bpf4sh03seh----<aut… · icon=8j9fnm87oqpfvb3q9j · xy=64,63 wh=128x126 · gear=Size:type,Icon:type
    - Image `n29`  · xy=0,0 wh=128x126 · gear=Disp:frame[红],Disp2:type
    - Image `n30`  · xy=0,0 wh=128x126 · gear=Disp:frame[黄],Disp2:type
    - Image `n31`  · xy=0,0 wh=128x126 · gear=Disp:frame[蓝],Disp2:type
  - Image `n4`  · xy=6,6 wh=31x31 · gear=Disp:disabled[是] · rel→n0
- TextField `txtTime`  · xy=284,51 wh=42x24 · gear=Disp:Time[是] · rel→groupHero
- Image `n57`  · xy=255,20 wh=110x30 · grp=groupTalk · rel→n58
- TextField `n58`  · data=text=12340----<autogen-end>---- · xy=241,20 wh=91x29 · grp=groupTalk
- Group `groupTalk`  · xy=145,20 wh=110x30 · gear=Disp:talk[显示] · rel→comHeroIcon
- Image `n64`  · xy=155,20 wh=110x30 · grp=n62
- TextField `n61`  · data=text=12341----<autogen-end>---- · xy=199,33 wh=40x26 · grp=n62 · gear=Color:MyTroop
- TextField `n63`  · text=22:22 · xy=242,33 wh=45x26 · grp=n62 · gear=Color:MyTroop
- Group `n62`  · xy=155,20 wh=110x30 · gear=Disp:LoseOpTip[显示] · rel→comHeroIcon

---

## TroopsLieBiaoTeam  `ccj0oz`

ctrl: `Time`[否,是] `Choose`[否,是] `TeamType`[前往建造地基,建造地基,运兵部曲,孔明灯] `IfAssist`[否,是] `IfDefeat`[否,是]
- Image `imgChoose`  · xy=0,3 wh=242x72 · gear=Disp:Choose[是]
- extGLoader `imgBg`  · data=gearIcon=0,4,1-ui://up4aydawpvdgpg|ui://up4aydawpvdgpg|ui://… · icon=up4aydawpvdgpg · xy=103,36 wh=66x66 · grp=groupHero · gear=Icon:TeamType
- extGLoader `imgIcon`  · data=gearIcon=0,1,5-ui://hz0pqm7ng6fpipkfnd|ui://up4aydawi86qp9|u… · icon=hz0pqm7ng6fpipkfnd · xy=103,36 wh=38x38 · grp=groupHero · gear=Size:TeamType,Look:IfDefeat,Icon:TeamType
- ProgressBar `progressBlood`  · xy=103,36 wh=72x72 · grp=groupHero · gear=Disp:TeamType[运兵部曲]  · ctrl: `c1`[敌对,联盟成员,自己,同盟成员]
  - Image `imgBg`  · xy=0,0 wh=72x72 · rel→progressBlood
  - extGLoader `bar`  · data=gearIcon=0,1,2,3-ui://up4aydawjwibpi|ui://up4aydawjwibpl|ui:… · icon=up4aydawjwibpi · xy=4,4 wh=64x64 · gear=Icon:c1 · rel→progressBlood
- Component `comTroopState`  · xy=117,-2 wh=36x46 · grp=groupHero  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- TextField `txtTime`  · xy=103,68 wh=59x24 · grp=groupHero · gear=Disp:Time[是]
- TextField `txtMoveSoldierNum`  · xy=103,55 wh=47x24 · grp=groupHero · gear=Disp:TeamType[运兵部曲]
- Button `btnAssist`  · xy=103,36 wh=66x66 · grp=groupHero · gear=Disp:IfAssist[是]
  - Image `img`  · xy=12,13 wh=30x30
- Group `groupHero`  · xy=67,-2 wh=86x82
- Graph `rangeBubble`  · xy=70,51 wh=1x1

---

## TroopsLieBiaoTsc  `oi9gpx`

ctrl: `Time`[否,是] `Choose`[否,是] `MoreSelect`[否,是] `LowHP`[正常,残血]
trans: `t0`
- Image `imgChoose`  · xy=226,0 wh=324x70 · gear=Disp:Choose[是],XY:MoreSelect,Disp2:MoreSelect
- Image `n55`  · xy=278,36 wh=76x76 · gear=Disp:LowHP[残血] · rel→imgBg
- extGLoader `imgBg`  · icon=up4aydawppiuqd · xy=278,36 wh=58x58 · grp=groupHero
- extGLoader `imgIcon`  · icon=hz0pqm7nka47lm89zv · xy=278,36 wh=53x53 · grp=groupHero
- Image `imgProgressBg`  · xy=253,59 wh=48x8 · grp=groupHero
- ProgressBar `progressTroops`  · xy=256,61 wh=44x4 · grp=groupHero · gear=Disp:LowHP[正常]
  - Image `bar`  · xy=0,0 wh=44x4 · rel→progressTroops
- TextField `txtTime`  · xy=277,52 wh=42x24 · grp=groupHero · gear=Disp:Time[是]
- ProgressBar `n56`  · xy=256,61 wh=44x4 · grp=groupHero · gear=Disp:LowHP[残血]
  - Image `bar`  · xy=0,0 wh=44x4
- Component `comTroopState`  · xy=290,-2 wh=0x46 · grp=groupHero  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
  - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
  - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
  - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
  - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
  - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
  - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
  - Graph `effectPoint`  · xy=23,23 wh=0x0
  - Graph `effectPointTop`  · xy=23,23 wh=0x0
- Group `groupHero`  · xy=249,-2 wh=58x69 · gear=XY:MoreSelect
- Graph `clickArea`  · xy=189,6 wh=128x68
- Button `btnSelect`  · xy=296,38 wh=60x60 · gear=Disp:MoreSelect[是]  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnSelect
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnSelect
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]

---

## TroopsLieBiaoZzc  `ipq3r7`

ctrl: `Time`[否,是] `Choose`[否,是]
trans: `t0`
- Image `imgChoose`  · xy=226,0 wh=324x70 · gear=Disp:Choose[是]
- extGLoader `imgBg`  · icon=up4aydawppiuqd · xy=278,36 wh=58x58 · grp=groupHero
- extGLoader `imgIcon`  · icon=up4aydawr5hqr8 · xy=278,36 wh=53x53 · grp=groupHero
- TextField `txtTime`  · xy=277,52 wh=42x24 · grp=groupHero · gear=Disp:Time[是]
- Group `groupHero`  · xy=249,7 wh=58x58
- Graph `clickArea`  · xy=189,6 wh=128x68

---

## vi/ButtonCheckBox  `zvegrc`

ctrl: `button`[up,down]
- Image `imgBg`  · xy=0,0 wh=104x32 · gear=Disp:button[down]
- Image `n44`  · xy=0,0 wh=103x32 · gear=Disp:button[up]
- Image `imgCheckBox`  · xy=-7,-2 wh=40x40
- Image `imgOn`  · xy=1,1 wh=42x30 · gear=Disp:button[down]
- TextField `title`  · text=@标题 · xy=6,3 wh=88x24 · gear=Color:button · rel→

---

