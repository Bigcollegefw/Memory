# BuildingSoldierLv  `hwcicn46`

## Assets

- **Atlas**: ``
- **Image**: `btn_tab_bubing_00`, `btn_tab_bubing_01`, `btn_tab_gongbing_00`, `btn_tab_gongbing_01`, `btn_tab_qiangbing_00`, `btn_tab_qiangbing_01`, `btn_tab_qibing_00`, `btn_tab_qibing_01`, `icom_wuligongji`, `icon_fangyu`, `icon_gongchengzhi`, `icon_mouluegongji`, `icon_soldier_suo`, `icon_yisu`, `soldier_bg_name`, `soldier_sbtx`, `soldier_txbg_00`, `soldier_txbg_01`, `soldier_txbg_02`

---

## ButtonSoldier  `d4t0e`

ctrl: `lock`[已解锁,未解锁] `button`[up,down]
- Image `n30`  · xy=8,18 wh=82x82 · grp=groupBtn · gear=Disp:button[up]
- Image `n31`  · xy=8,18 wh=82x82 · grp=groupBtn · gear=Disp:button[down]
- Image `imgChoosen`  · xy=5,15 wh=88x88 · grp=groupBtn · gear=Disp:button[down] · rel→n31
- extGLoader `n34`  · icon=hwcicn46htf41h · xy=11,1 wh=76x98 · grp=groupBtn · rel→n31,n30
- Image `imgTittleBg`  · xy=1,83 wh=96x24 · grp=groupBtn
- Image `imgLock`  · xy=37,70 wh=24x24 · grp=groupBtn · gear=Disp:lock[未解锁]
- TextField `txtLv`  · xy=18,80 wh=62x29 · grp=groupBtn · gear=Color:button
- Group `groupBtn`  · xy=1,1 wh=96x108

---

## ButtonTab  `htf412`

ctrl: `button`[up,down] `type`[盾兵,弓兵,枪兵,骑兵]
- extGLoader `loaderUp`  · data=gearIcon=1,2,3-ui://hwcicn46htf415|ui://hwcicn46htf417|ui://… · icon=hwcicn46htf413 · xy=0,0 wh=62x62 · gear=Disp:button[up],Icon:type
- extGLoader `loaderDown`  · data=gearIcon=0,1,2,3-ui://hwcicn46htf414|ui://hwcicn46htf416|ui:… · icon=hwcicn46htf414 · xy=31,31 wh=62x62 · gear=Disp:button[down],Icon:type
- TextField `txtSoldier`  · data=text=2965----gearText=1,2,3-text_2967|text_3492|text_2966-te… · text=盾兵 · xy=4,56 wh=56x36 · gear=Color:button,Text:type

---

## ComponentInformation  `cepz5`

- Image `n7`  · xy=0,0 wh=710x40
- TextField `txtLv`  · text=1 · xy=89,3 wh=52x34
- TextField `txtSpeed`  · text=解锁T1级士兵级外观 · xy=261,3 wh=356x34

---

## ComSoldierAttri  `htf420`

ctrl: `type`[物理攻击,谋略攻击,防御,移速,攻城值]
- Image `imgSoldierAtttriBg1`  · xy=0,0 wh=300x40
- extGLoader `loadIcon`  · data=gearIcon=1,2,3,5-ui://hwcicn46htf41t|ui://hwcicn46htf41r|ui:… · icon=hwcicn46htf41q · xy=6,6 wh=28x28 · gear=Icon:type
- TextField `txtAttri`  · data=gearText=0,1,2,3,5-none|text_5687|text_2177|text_2181|text_6… · text=物理攻击 · xy=40,5 wh=84x29 · gear=Text:type
- TextField `txtNum`  · text=999 · xy=249,5 wh=34x29

---

## Main  `cepz0`

- Label `n29`  · title=兵械所 · xy=0,0 wh=1280x720 · rel→  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n29
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n29
  - TextField `title`  · text=兵械所 · xy=607,82 wh=64x42 · rel→n29
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n29  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n29  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n29
- Image `imgBuilding`  · xy=112,120 wh=220x220
- extGLoader `loaderBuilding`  · icon=hz0pqm7nc7suipkfoc · xy=112,90 wh=220x226
- Image `imgAttri`  · xy=381,97 wh=442x100 · grp=groupBuildingAttri
- Label `txtBuildingAtri`  · data=title=5130----<autogen-end>---- · title=建筑功能加成 · xy=381,48 wh=442x35 · grp=groupBuildingAttri
  - Image `n1`  · xy=0,40 wh=442x1 · rel→txtBuildingAtri
  - Image `n2`  · xy=14,15 wh=4x4 · rel→txtBuildingAtri,n1
  - TextField `title`  · text=建筑功能加成 · xy=1,23 wh=418x36 · rel→txtBuildingAtri,n1
- TextField `txtDes1`  · text=功能描述功能描述功能描述功能描述 · xy=410,108 wh=164x29 · grp=groupBuildingAttri
- Group `groupBuildingAttri`  · xy=381,48 wh=442x149
- TextField `txtDes`  · text=联盟建筑描述描述描述描述描述描述描述描述描述描述描述描述描述 · xy=98,341 wh=252x112
- Label `txtLevel`  · title=等级1 · xy=106,48 wh=138x46
  - Image `n1`  · xy=0,40 wh=138x1 · rel→txtLevel
  - Image `n2`  · xy=14,15 wh=4x4 · rel→txtLevel,n1
  - TextField `title`  · text=等级1 · xy=1,23 wh=114x36 · rel→txtLevel,n1
- Image `n61`  · xy=-194,-106 wh=0x0

---

