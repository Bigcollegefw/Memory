# JungleCamp  `uk4y69pt`

## Assets

- **Atlas**: ``
- **Image**: `bg_battle_00`, `bg_black3`, `bg_blackdi`, `bg_build_icon`, `bg_cityranking`, `bg_hfz`, `bg_hsbtd`, `bg_item_04`, `bg_jiahao`, `bg_jiaji`, `bg_jiaji2`, `bg_jianshe_xinxi`, `bg_jindutiao_jineng`, `bg_jindutiao_jineng(1)`, `bg_jineng_jindu_02`, `bg_jineng_jindu_02(1)`, `bg_kzz`, `bg_nanme`, `bg_tese`, `bg_tfdjs`, `bg_tfdjs_fenge`, `bg_tips`, `bg_title_00`, `bg_title_01`, `bg_title_03`, `bg_title_04`, `bg_title_05`, `bg_tittle`, `bg_tittle1`, `bg_tittle2`, `bg_xq2`, `bg_xx`, `bg_zhyj`, `bg_zhyj2`, `btn_change`, `btn_fx`, `btn_guan`, `btn_guan_di`, `btn_hd`, `btn_kai`, `btn_touxiang_zhanshou_00`, `btn_touxiang_zhanshou_hong`, `btn_xhd`, `icon_box4_0`, `icon_fenghuotai`, `icon_gongchengche`, `icon_gou`, `icon_guanai`, `icon_heishanjun`, `icon_heishanjun`, `icon_hsxq`, `icon_huangjin`, `icon_main_help`, `icon_shangdui`, `icon_StarStone`, `icon_stoneBox`, `icon_touxiang_di`, `icon_touxiang_k`, `icon_tuoguan`, `icon_x`, `icon_yingzhai`, `img_hw`, `img_touxiang1`, `img_touxiang2`, `img_touxiang3`, `img_xian_01`, `img_xian_02`, `img_xz_lbx`, `img_zhyj`, `img_zhyj2`, `jdt_1`, `jdt_bg`, `line`, `prograss_city_01`, `prograss_city_02`, `prograss_city_03`, `zhiliao_di`

---

## AttackTips  `10f0t3j`

ctrl: `Reach`[否,是]
- Label `n85`  · data=title=11133----<autogen-end>---- · title=大营调动条件详情 · xy=-85,-55 wh=1280x720 · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→n85
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→n85
  - TextField `title`  · text=大营调动条件详情 · xy=562,62 wh=154x42 · rel→n85
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→n85  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→n85  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→n85
- Image `n86`  · xy=553,103 wh=915x98 · grp=groupTitle
- TextField `n90`  · data=text=11140----gearText=0,1-text_11140|text_13220----<autogen… · text=暂未达成大营调动条件 · xy=555,107 wh=158x32 · grp=groupTitle · gear=Color:Reach,Text:Reach
- Group `groupTitle`  · xy=95,54 wh=915x98
- Component `n93`  · xy=256,151 wh=249x416  · ctrl: `Type`[加入势力,天下大势] `Reach`[否,是,无条件]
  - Image `n26`  · xy=0,0 wh=249x416 · grp=groupCondition
  - extGLoader `n18`  · data=gearIcon=2,3-ui://uk4y69pt10f0t3f|ui://uk4y69pt10f0t3e----<a… · icon=uk4y69pt10f0t3f · xy=7,6 wh=235x255 · grp=groupCondition · gear=Icon:Type
  - TextField `n13`  · data=text=13218----gearText=2,3-text_13218|text_3312----<autogen-… · text=加入势力 · xy=124,21 wh=84x29 · grp=groupCondition · gear=Text:Type
  - Image `n25`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[否],Disp2:Type
  - Image `n17`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[是]
  - TextField `n14`  · data=text=2944----gearText=0-text_2944-text_8592----<autogen-end>… · text=未达成 · xy=124,382 wh=52x34 · grp=groupCondition · gear=Disp:Reach[否,是],Color:Reach,Text:Reach,Disp2:Type
  - List `listCondition`  → item: `ui://uk4y69pt10f0t3b`  · xy=125,254 wh=234x106 · grp=groupCondition · gear=Disp:Reach[否,是]
  - Image `n16`  · xy=16,37 wh=217x1 · grp=groupCondition
  - Image `n20`  · xy=81,296 wh=87x84 · grp=groupNoInfo
  - TextField `n21`  · data=text=12164----<autogen-end>---- · xy=125,340 wh=64x29 · grp=groupNoInfo
  - Group `groupNoInfo`  · xy=81,296 wh=87x84 · grp=groupCondition · gear=Disp:Reach[无条件]
  - TextField `n23`  · text=2天 23:55:33后解锁 · xy=127,382 wh=192x32 · grp=groupCondition · gear=Disp:Type[天下大势],Disp2:Reach
  - TextField `n24`  · data=text=8592----<autogen-end>---- · xy=124,383 wh=76x34 · grp=groupCondition · gear=Disp:Reach[是],Disp2:Type
  - Group `groupCondition`  · xy=0,0 wh=249x416
- Component `n94`  · xy=604,152 wh=249x416  · ctrl: `Type`[加入势力,天下大势] `Reach`[否,是,无条件]
  - Image `n26`  · xy=0,0 wh=249x416 · grp=groupCondition
  - extGLoader `n18`  · data=gearIcon=2,3-ui://uk4y69pt10f0t3f|ui://uk4y69pt10f0t3e----<a… · icon=uk4y69pt10f0t3e · xy=7,6 wh=235x255 · grp=groupCondition · gear=Icon:Type
  - TextField `n13`  · data=text=13218----gearText=2,3-text_13218|text_3312----<autogen-… · text=天下大势 · xy=124,21 wh=84x29 · grp=groupCondition · gear=Text:Type
  - Image `n25`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[否],Disp2:Type
  - Image `n17`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[是]
  - TextField `n14`  · data=text=2944----gearText=0-text_2944-text_8592----<autogen-end>… · text=未达成 · xy=124,382 wh=52x34 · grp=groupCondition · gear=Disp:Reach[否,是],Color:Reach,Text:Reach,Disp2:Type
  - List `listCondition`  → item: `ui://uk4y69pt10f0t3b`  · xy=125,254 wh=234x106 · grp=groupCondition · gear=Disp:Reach[否,是]
  - Image `n16`  · xy=16,37 wh=217x1 · grp=groupCondition
  - Image `n20`  · xy=81,296 wh=87x84 · grp=groupNoInfo
  - TextField `n21`  · data=text=12164----<autogen-end>---- · xy=125,340 wh=64x29 · grp=groupNoInfo
  - Group `groupNoInfo`  · xy=81,296 wh=87x84 · grp=groupCondition · gear=Disp:Reach[无条件]
  - TextField `n23`  · text=2天 23:55:33后解锁 · xy=127,382 wh=192x32 · grp=groupCondition · gear=Disp:Type[天下大势],Disp2:Reach
  - TextField `n24`  · data=text=8592----<autogen-end>---- · xy=124,383 wh=76x34 · grp=groupCondition · gear=Disp:Reach[是],Disp2:Type
  - Group `groupCondition`  · xy=0,0 wh=249x416

---

## BossBlood  `xa1v2l`

ctrl: `SoldierType`[盾,弓,骑] `BossType`[小boss,大boss] `Skill`[否,是] `ShouJi`[否,是] `clickOn`[否,是]
- ProgressBar `proHP`  · xy=-7,-21 wh=217x26 · grp=groupMain · gear=Size:BossType
  - Image `n0`  · xy=0,-1 wh=218x28 · rel→proHP
  - Image `bar`  · xy=1,1 wh=215x24 · rel→proHP
- TextField `n23`  · text=123456/123456(100%) · xy=-89,-22 wh=168x26 · grp=groupBlood
- Group `groupBlood`  · xy=-89,-35 wh=168x26 · grp=groupMain · gear=XY:BossType
- Image `n36`  · xy=-126,-58 wh=214x24 · grp=n39
- TextField `txtName`  · data=text=12910----<autogen-end>---- · xy=-100,-46 wh=92x32 · grp=n39
- Group `n39`  · xy=-126,-62 wh=214x32 · grp=groupMain · gear=XY:BossType
- Image `n35`  · xy=-169,-63 wh=72x62 · grp=n38
- extGLoader `imgBoss`  · data=gearIcon=0-ui://uk4y69ptxa1v27----<autogen-end>---- · icon=uk4y69ptxa1v27 · xy=-134,-32 wh=62x50 · grp=n38 · gear=Icon:BossType
- Image `n34`  · xy=-167,-61 wh=70x58 · grp=n38
- Image `n44`  · xy=-165,-58 wh=70x58 · grp=n38 · gear=Disp:clickOn[是]
- Group `n38`  · xy=-169,-63 wh=74x63 · grp=groupMain · gear=XY:BossType
- Group `groupMain`  · xy=-169,-63 wh=270x63
- Graph `n40`  · xy=-161,-22 wh=25x25 · grp=n41
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-148,-9 wh=30x30 · grp=n41 · gear=Icon:SoldierType
- Group `n41`  · xy=-163,-24 wh=30x30 · gear=XY:BossType
- Component `comShouJi`  · xy=-177,-67 wh=88x76 · gear=Disp:ShouJi[是],XY:BossType  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- Component `proSkill`  · xy=-136,-4 wh=220x5 · gear=Disp:Skill[是],Size:BossType · rel→proHP

---

## BtnGouxuan  `xa1v3`

ctrl: `button`[up,down,disable]
- Image `bg`  · xy=19,19 wh=40x40 · gear=Color:button
- Image `gou`  · xy=7,4 wh=26x26 · gear=Disp:button[down]
- Graph `n6`  · xy=2,2 wh=32x32 · gear=Disp:button[disable]

---

## Button_fanye3  `xa1vj`

ctrl: `button`[up,down]
- TextField `n5`  · data=text=12430----<autogen-end>---- · xy=265,50 wh=105x32

---

## Button2  `xa1vh`

ctrl: `button`[up,down]
- Image `n3`  · xy=1,-1 wh=120x30
- Image `n0`  · xy=2,0 wh=74x28 · gear=Disp:button[up,2] · rel→
- Image `n1`  · xy=45,0 wh=74x28 · gear=Disp:button[down,3] · rel→
- TextField `title`  · data=text=8339----gearText=0,1-text_8340|text_8339----<autogen-en… · text=关 · xy=-21,-3 wh=120x34 · gear=XY:button,Text:button · rel→

---

## ButtonAddTroops  `xa1vd`

- Image `n63`  · xy=105,92 wh=38x38 · rel→
- TextField `title`  · data=text=2356----<autogen-end>---- · xy=105,135 wh=100x34 · rel→

---

## ButtonAssist  `xa1vi`

ctrl: `button`[up,down,disable] `MustAssist`[否,是]
- Image `n0`  · xy=0,0 wh=150x38 · gear=Disp:MustAssist[否] · rel→
- Image `n2`  · xy=0,0 wh=150x38 · gear=Disp:MustAssist[是] · rel→
- TextField `labelAssist`  · data=text=9224----gearText=1-text_9224-text_8327----<autogen-end>… · text=强制托管 · xy=75,19 wh=84x29 · gear=Color:MustAssist,Text:MustAssist · rel→

---

## ButtonCancel  `xa1v9`

- extGLoader `icon`  · icon=hz0pqm7nmzqripkfs3 · xy=0,0 wh=70x70
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,71 wh=44x29

---

## ButtonChange  `xa1v0`

- Image `img`  · xy=0,0 wh=40x40

---

## ButtonCheck  `xa1vc`

- Image `n62`  · xy=20,16 wh=24x25
- TextField `n63`  · data=text=1581----<autogen-end>---- · xy=20,36 wh=44x29

---

## ButtonExit  `xa1v7`

- Image `n63`  · xy=25,15 wh=30x30

---

## ButtonFunc  `xa1v8`

- extGLoader `icon`  · icon=uk4y69ptxa1v1l · xy=0,0 wh=70x70 · rel→
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,65 wh=44x29 · rel→

---

## ButtonHelp  `xa1v4`

ctrl: `button`[up,down] `IsEquipment`[否,是]
- Image `n0`  · xy=0,0 wh=120x38 · gear=Disp:button[up] · rel→
- Image `n2`  · xy=0,0 wh=120x38 · gear=Disp:button[down,3] · rel→
- TextField `n3`  · data=text=12268----gearText=1-text_6686-text_12268----<autogen-en… · text=请求援防 · xy=14,3 wh=48x32 · gear=Text:IsEquipment

---

## ButtonJoin  `xa1va`

- extGLoader `icon`  · icon=hz0pqm7nsu1nipkfi2 · xy=0,0 wh=120x120
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=60,103 wh=52x34

---

## ButtonJump  `xa1v5`

- Image `n62`  · xy=0,0 wh=48x48

---

## ButtonKaiguan  `xa1vg`

ctrl: `OnOff`[未选中,已选中] `button`[,]
- Image `n4`  · xy=4,8 wh=260x32
- Image `n3`  · xy=143,9 wh=120x30
- Image `n0`  · xy=187,10 wh=74x28 · gear=Disp:OnOff[已选中]
- Image `n1`  · xy=145,10 wh=74x28 · gear=Disp:OnOff[未选中]
- TextField `Des`  · data=text=8340----gearText=1-text_8339-text_8340----<autogen-end>… · text=关 · xy=168,8 wh=24x29 · gear=XY:OnOff,Color:OnOff,Text:OnOff
- TextField `title`  · data=text=8326----<autogen-end>---- · xy=30,8 wh=92x32

---

## ButtonListTab  `xa1vf`

ctrl: `button`[up,down,reverse]
- TextField `title`  · data=text=1306----<autogen-end>---- · xy=40,18 wh=44x29 · rel→
- Image `icon_01`  · xy=64,14 wh=16x10 · gear=Disp:button[up,reverse] · rel→title
- Image `icon_02`  · xy=64,14 wh=16x10 · gear=Disp:button[down] · rel→title

---

## ButtonReward  `xa1ve`

- Image `icon`  · xy=0,0 wh=70x70
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,65 wh=44x29

---

## ButtonShare  `xa1v6`

- Image `n63`  · xy=24,24 wh=48x48

---

## ButtonStart  `xa1vb`

- extGLoader `icon`  · icon=hz0pqm7nsu1nipkfi2 · xy=0,0 wh=120x120
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=60,103 wh=52x34

---

## ButtonTeamCancel  `xa1v1`

ctrl: `button`[up,down]
- Image `img`  · xy=17,50 wh=34x100 · rel→
- TextField `n6`  · data=text=1043----<autogen-end>---- · xy=5,21 wh=24x58 · rel→

---

## ButtonTeamKick  `xa1v2`

ctrl: `button`[up,down]
- Image `img`  · xy=0,0 wh=34x100 · rel→
- TextField `n6`  · data=text=7378----<autogen-end>---- · xy=5,20 wh=24x60 · rel→

---

## ComAttackTips  `10f0t3a`

ctrl: `Type`[加入势力,天下大势] `Reach`[否,是,无条件]
- Image `n26`  · xy=0,0 wh=249x416 · grp=groupCondition
- extGLoader `n18`  · data=gearIcon=2,3-ui://uk4y69pt10f0t3f|ui://uk4y69pt10f0t3e----<a… · icon=uk4y69pt10f0t3f · xy=7,6 wh=235x255 · grp=groupCondition · gear=Icon:Type
- TextField `n13`  · data=text=13218----gearText=2,3-text_13218|text_3312----<autogen-… · text=加入势力 · xy=124,21 wh=84x29 · grp=groupCondition · gear=Text:Type
- Image `n25`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[否],Disp2:Type
- Image `n17`  · xy=79,366 wh=90x33 · grp=groupCondition · gear=Disp:Reach[是]
- TextField `n14`  · data=text=2944----gearText=0-text_2944-text_8592----<autogen-end>… · text=未达成 · xy=124,382 wh=52x34 · grp=groupCondition · gear=Disp:Reach[否,是],Color:Reach,Text:Reach,Disp2:Type
- List `listCondition`  → item: `ui://uk4y69pt10f0t3b`  · xy=125,254 wh=234x106 · grp=groupCondition · gear=Disp:Reach[否,是]
- Image `n16`  · xy=16,37 wh=217x1 · grp=groupCondition
- Image `n20`  · xy=81,296 wh=87x84 · grp=groupNoInfo
- TextField `n21`  · data=text=12164----<autogen-end>---- · xy=125,340 wh=64x29 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=81,296 wh=87x84 · grp=groupCondition · gear=Disp:Reach[无条件]
- TextField `n23`  · text=2天 23:55:33后解锁 · xy=127,382 wh=192x32 · grp=groupCondition · gear=Disp:Type[天下大势],Disp2:Reach
- TextField `n24`  · data=text=8592----<autogen-end>---- · xy=124,383 wh=76x34 · grp=groupCondition · gear=Disp:Reach[是],Disp2:Type
- Group `groupCondition`  · xy=0,0 wh=249x416

---

## ComAttackTipsItem  `10f0t3b`

ctrl: `Reach`[否,是]
- Graph `n16`  · xy=0,0 wh=234x24 · rel→txtCastle
- TextField `txtCastle`  · data=text=12165----<autogen-end>---- · xy=2,-3 wh=199x29
- extGLoader `n18`  · data=gearIcon=0,1-ui://uk4y69pt10f0t3i|ui://uk4y69pt10f0t3h----<a… · icon=uk4y69pt10f0t3i · xy=220,12 wh=25x21 · gear=Icon:Reach · rel→

---

## ComCamReward  `xa1v30`

- Image `n5`  · xy=0,0 wh=420x400
- Image `n6`  · xy=1,1 wh=418x55

---

## ComHistoryWindow  `t8tjt5x`

ctrl: `hasRecord`[无,有]
- Label `n0`  · data=title=14230----<autogen-end>---- · title=本戍营清剿历史 · xy=-185,-75 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n0
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n0
  - TextField `title`  · text=本戍营清剿历史 · xy=592,82 wh=94x42 · rel→n0
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n0
- List `historyList`  → item: `ui://uk4y69ptt8tjt5y`  · xy=18,126 wh=874x401 · gear=Disp:hasRecord[有]
- Image `n17`  · xy=19,81 wh=873x33 · grp=n13 · rel→
- TextField `n2`  · data=text=7765----<autogen-end>---- · xy=66,81 wh=80x32 · grp=n13
- TextField `n10`  · data=text=1050----<autogen-end>---- · xy=250,82 wh=82x32 · grp=n13
- TextField `n11`  · data=text=9323----<autogen-end>---- · xy=480,82 wh=98x32 · grp=n13
- TextField `n12`  · data=text=4166----<autogen-end>---- · xy=720,81 wh=98x32 · grp=n13
- Group `n13`  · xy=19,81 wh=873x33 · gear=Disp:hasRecord[有]
- Component `n14`  · xy=332,188 wh=245x174 · grp=n16  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=119,85 wh=200x184 · gear=Disp:bg[白底] · rel→n14
  - Image `n7`  · xy=122,87 wh=388x388 · gear=Color:bg · rel→n14
  - Image `n6`  · xy=122,87 wh=210x210 · gear=Color:bg · rel→n14
  - Image `n10`  · xy=122,87 wh=388x388 · rel→n14
- TextField `n15`  · data=text=14244----<autogen-end>---- · xy=345,391 wh=220x34 · grp=n16
- Group `n16`  · xy=332,188 wh=245x237 · gear=Disp:hasRecord[无]

---

## ComKillHistroy  `t8tjt5y`

ctrl: `type`[nor,desc]
- Image `n13`  · xy=0,0 wh=875x78 · rel→
- Image `n3`  · xy=0,0 wh=875x75 · gear=Disp:type[nor]
- Component `comSide`  · xy=66,13 wh=32x30 · grp=histroyInfo  · ctrl: `occ`[是,未占领]
  - Image `n5`  · xy=-2,0 wh=34x34 · gear=Disp:occ[未占领]
  - extGLoader `icon`  · xy=-1,0 wh=34x34 · grp=n7
  - TextField `txtSideName`  · xy=16,16 wh=26x32 · grp=n7
  - Group `n7`  · xy=-1,0 wh=34x34 · gear=Disp:occ[是]
- TextField `unionName`  · text=[一]一二三四 · xy=197,19 wh=153x32 · grp=histroyInfo
- TextField `playerName`  · text=六六六六六六 · xy=427,21 wh=162x32 · grp=histroyInfo
- TextField `txtTimeYMD`  · text=2026-01-01 · xy=675,8 wh=156x32 · grp=histroyInfo
- TextField `txtTimeHMS`  · text=hh:mm:ss · xy=676,36 wh=155x34 · grp=histroyInfo
- TextField `playerName`  · text=（0000,0000） · xy=718,20 wh=146x32 · grp=histroyInfo
- Group `histroyInfo`  · xy=66,8 wh=798x62 · gear=Disp:type[nor]
- TextField `n10`  · text=每个营地最多保留10条清剿记录 · xy=209,1 wh=456x57 · gear=Disp:type[desc]

---

## ComNpcBanditRewardList  `xa1vv`

- List `listResident`  → item: `ui://8j9fnm87d8vw7s`  · xy=0,0 wh=390x108 · rel→
- Graph `n3`  · xy=0,0 wh=276x76 · rel→

---

## ComProdUStra  `xa1vw`

ctrl: `SType`[烽火台保护,城池关隘保护,发预备兵,增加溃败移速,征兵加速,加攻城值,烽火台耐久恢复]
- Image `n16`  · xy=0,0 wh=168x30
- extGLoader `n34`  · data=gearIcon=0,1,2,3,4,12,13-ui://uk4y69ptxa1v11|ui://uk4y69ptxa… · icon=uk4y69ptxa1v11 · xy=0,0 wh=28x28 · gear=Icon:SType
- TextField `txtName`  · data=text=11680----<autogen-end>---- · xy=34,15 wh=84x29
- TextField `txtCnt`  · data=text=3794----<autogen-end>---- · xy=156,15 wh=14x29

---

## ComRankHead  `xa1v2n`

ctrl: `IfMe`[否,是]
- Component `comHead`  · xy=55,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=55,103 wh=124x29 · gear=Color:IfMe

---

## ComReward  `xa1vt`

- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=-11,-1 wh=245x106

---

## ComShouji  `xa1v2o`

ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
- Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
- Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
- Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
- Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
- Group `groupShouji`  · xy=10,3 wh=68x69

---

## ComTroopsInfo  `xa1vo`

ctrl: `Player`[本人,盟友] `Captain`[否,是] `canKickOut`[否,是] `AddTroops`[否,是] `IfAssist`[否,是] `State`[前往中,已到达,讨伐中,已阵亡] `MustAssist`[否,是]
- Image `n177`  · xy=0,0 wh=230x174
- Image `n189`  · xy=39,18 wh=30x30 · grp=groupMain · gear=Disp:Captain[是] · rel→txtPlayer
- TextField `txtPlayer`  · data=text=1041----<autogen-end>---- · xy=115,18 wh=124x29 · grp=groupMain · gear=Color:Player
- List `listHero`  → item: `ui://8j9fnm87uszo7v`  · xy=115,75 wh=336x122 · grp=groupMain
- Button `btnExit`  · xy=190,0 wh=40x40 · grp=groupMain · gear=Disp:canKickOut[是]
  - Image `n63`  · xy=25,15 wh=30x30
- Label `comSoldierIcon`  · xy=18,120 wh=26x26 · grp=groupMain  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `txtSoldier`  · data=text=12422----<autogen-end>---- · xy=27,120 wh=116x29 · grp=groupMain
- Image `n183`  · xy=155,120 wh=33x32 · grp=groupMain · rel→txtTroops
- TextField `txtTroops`  · xy=220,120 wh=55x29 · grp=groupMain
- Image `n198`  · xy=23,4 wh=36x36 · grp=groupMain · gear=Disp:IfAssist[是] · rel→txtPlayer
- Graph `n192`  · xy=0,0 wh=230x174 · grp=groupMain · gear=Disp:State[已阵亡]
- Graph `n185`  · xy=10,136 wh=210x1 · grp=groupMain
- Image `n195`  · xy=85,156 wh=30x30 · grp=groupDead
- TextField `n196`  · data=text=8269----<autogen-end>---- · xy=127,155 wh=64x29 · grp=groupDead
- Group `groupDead`  · xy=70,140 wh=89x30 · grp=groupMain · gear=Disp:State[已阵亡]
- Image `n199`  · xy=65,140 wh=30x30 · grp=groupTime
- TextField `txtTime`  · text=20:21:21 · xy=129,154 wh=72x29 · grp=groupTime
- Group `groupTime`  · xy=65,139 wh=100x30 · grp=groupMain · gear=Disp:State[前往中]
- TextField `n202`  · data=text=8324----<autogen-end>---- · xy=115,154 wh=104x29 · grp=groupMain · gear=Disp:State[已到达]
- TextField `n203`  · data=text=8323----<autogen-end>---- · xy=115,154 wh=104x29 · grp=groupMain · gear=Disp:State[讨伐中],Disp2:IfAssist
- Button `btnMustAssist`  · xy=115,154 wh=270x40 · grp=groupMain · gear=Disp:MustAssist[是]  · ctrl: `button`[up,down,disable] `MustAssist`[否,是]
  - Image `n0`  · xy=0,0 wh=270x40 · gear=Disp:MustAssist[否] · rel→btnMustAssist
  - Image `n2`  · xy=0,0 wh=270x40 · gear=Disp:MustAssist[是] · rel→btnMustAssist
  - TextField `labelAssist`  · data=text=9224----gearText=1-text_9224-text_8327----<autogen-end>… · text=强制托管 · xy=135,20 wh=84x29 · gear=Color:MustAssist,Text:MustAssist · rel→btnMustAssist
- Group `groupMain`  · xy=-53,0 wh=336x174 · gear=Disp:AddTroops[否]
- Button `btnAddTroops`  · data=title=2356----<autogen-end>---- · title=添加部曲 · xy=0,0 wh=230x174 · gear=Disp:AddTroops[是] · rel→
  - Image `n63`  · xy=115,84 wh=38x38 · rel→btnAddTroops
  - TextField `title`  · data=text=2356----<autogen-end>---- · text=添加部曲 · xy=115,127 wh=100x34 · rel→btnAddTroops

---

## KillReport  `xa1v2k`

ctrl: `state`[EnemyKill,TeamKill]
- Image `bgRed`  · xy=439,164 wh=380x64 · grp=groupAppear · gear=Disp:state[EnemyKill]
- Image `bgBule`  · xy=439,164 wh=380x64 · grp=groupAppear · gear=Disp:state[TeamKill]
- Component `killer`  · xy=479,169 wh=110x110 · grp=groupAppear  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→killer
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→killer
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→killer
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- Image `n14`  · xy=742,170 wh=110x110 · grp=n18
- extGLoader `imgBoss`  · icon=uk4y69ptopzc36 · xy=770,197 wh=102x102 · grp=n18
- Image `n16`  · xy=739,168 wh=118x118 · grp=n18
- Image `n23`  · xy=741,169 wh=56x57 · grp=n18
- Group `n18`  · xy=719,146 wh=138x140 · grp=groupAppear
- TextField `n20`  · data=text=9323----<autogen-end>---- · xy=595,195 wh=84x29 · grp=groupAppear
- TextField `txtPlayerName`  · text=玩家名字玩家名字 · xy=548,168 wh=180x32 · grp=groupAppear · gear=Color:state
- RichTextField `enemyCoord`  · text=(1234,1234) · xy=718,198 wh=101x34 · grp=groupAppear
- Group `groupAppear`  · xy=439,146 wh=418x140 · rel→

---

## Progress_boss  `xa1v10`

- Image `n0`  · xy=0,-1 wh=313x28 · rel→
- Image `bar`  · xy=1,1 wh=310x24 · rel→

---

## ProgressBarBlood  `xa1vl`

- Image `imgBg`  · xy=0,0 wh=52x8 · rel→
- Image `bar`  · xy=1,1 wh=50x6

---

## ProgressBarWall  `xa1vk`

- Image `imgBg`  · xy=0,0 wh=80x8 · rel→
- Image `bar`  · xy=2,2 wh=76x4 · rel→

---

## progressWall  `xa1vn`

- ProgressBar `progressWall`  · xy=40,4 wh=80x8
  - Image `imgBg`  · xy=0,0 wh=80x8 · rel→progressWall
  - Image `bar`  · xy=2,2 wh=76x4 · rel→progressWall

---

## RewardDetail  `xa1v2u`

ctrl: `campType`[normal,pro] `hasNorReward`[yes,no] `showDesc`[,]
- Label `comBg`  · data=title=2746----<autogen-end>---- · title=奖励详情 · xy=-185,-75 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→comBg
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→comBg
  - TextField `title`  · text=奖励详情 · xy=592,82 wh=94x42 · rel→comBg
  - Button `close`  · xy=1030,68 wh=68x68 · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→comBg
- Image `n279`  · xy=26,123 wh=858x114
- TextField `n288`  · data=text=12238----<autogen-end>---- · xy=699,164 wh=84x29
- Component `norBossReward`  · xy=354,132 wh=220x104
  - List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=-11,-1 wh=245x106
- TextField `n221`  · data=text=14036----<autogen-end>---- · xy=69,163 wh=148x34
- Image `n278`  · xy=26,252 wh=858x114
- TextField `n289`  · data=text=12238----<autogen-end>---- · xy=699,295 wh=84x29
- Component `proReward`  · xy=354,262 wh=224x104
  - List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=-11,-1 wh=245x106
- TextField `n230`  · data=text=14038----<autogen-end>---- · xy=69,291 wh=148x34
- Image `n277`  · xy=23,381 wh=858x114
- Component `proBossReward`  · xy=354,391 wh=219x104
  - List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=-11,-1 wh=245x106
- TextField `n254`  · data=text=14037----<autogen-end>---- · xy=69,421 wh=148x34
- Image `n262`  · xy=730,399 wh=86x86 · grp=n263
- Image `n264`  · xy=733,402 wh=81x82 · grp=n263
- TextField `txtItemNum`  · xy=806,464 wh=38x29 · grp=n263
- Image `n261`  · xy=646,399 wh=86x86 · grp=n263
- Image `n265`  · xy=648,402 wh=82x82 · grp=n263
- TextField `txtItemNum2`  · data=text=5974----<autogen-end>---- · xy=721,464 wh=24x29 · grp=n263
- Group `n263`  · xy=646,399 wh=170x86
- extGLoader `click`  · xy=634,392 wh=185x91
- Image `n276`  · xy=24,72 wh=857x38
- TextField `n256`  · data=text=7542----<autogen-end>---- · xy=403,74 wh=100x34
- TextField `n258`  · data=text=10309----<autogen-end>---- · xy=680,74 wh=100x34
- TextField `n260`  · data=text=8229----<autogen-end>---- · xy=93,74 wh=100x34
- Image `n280`  · xy=277,75 wh=1x32
- Image `n287`  · xy=589,75 wh=1x32
- Image `n281`  · xy=277,141 wh=1x77
- Image `n282`  · xy=278,271 wh=1x77
- Image `n283`  · xy=278,401 wh=1x77
- Image `n284`  · xy=588,141 wh=1x77
- Image `n285`  · xy=588,270 wh=1x77
- Image `n286`  · xy=588,400 wh=1x77
- Image `n290`  · xy=539,295 wh=332x91 · grp=n293
- RichTextField `txtDesc`  · data=text=13200----<autogen-end>---- · xy=542,303 wh=330x82 · grp=n293 · gear=Disp:showDesc[]
- Image `n292`  · xy=687,385 wh=12x16 · grp=n293
- Group `n293`  · xy=539,295 wh=333x106 · gear=Disp:showDesc[]

---

## TimeCounter  `xa1v31`

- Image `n2`  · xy=-129,0 wh=258x36
- TextField `n0`  · data=text=10815----<autogen-end>---- · xy=-129,1 wh=130x34
- TextField `Counter`  · text=HH:MM:SS · xy=-31,1 wh=159x34

---

