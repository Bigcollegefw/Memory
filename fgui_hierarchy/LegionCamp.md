# LegionCamp  `90ivlkwg`

## Assets

- **Atlas**: ``, ``
- **Image**: `bar_00`, `bar_01`, `bar_02`, `bar_03`, `bg_act_name`, `bg_bb_blue`, `bg_bb_jin`, `bg_bb_jin02`, `bg_bb_jin03`, `bg_bb_red`, `bg_black`, `bg_blue`, `bg_cg`, `bg_paiming_00`, `bg_paiming_01`, `bg_qizhi_00`, `bg_qizhi_01`, `bg_qizhi_02`, `bg_qizhi_03`, `bg_red`, `bg_renshu_01`, `bg_renshu_02`, `bg_renshu_03`, `bg_rwlb_1`, `bg_sbmc`, `bg_sbxq_diban`, `bg_sbzd`, `bg_sbzd_chatu`, `bg_shibai`, `bg_shijian_diban`, `bg_tc_xlxf`, `bg_title`, `bg_tongbao_lan`, `bg_tongbao_zi`, `bg_wu01`, `bg_xian`, `bg_xian_pm`, `bg_xx`, `bg_xx2`, `bg_yuandi_hong`, `bg_zc`, `bg_zdz`, `bg_zhanling_01`, `bg_zhanling_02`, `bg_zhanling_03`, `bg_zhanling_bb_01`, `bg_zhanling_bb_02`, `bg_zhanling_bb_03`, `bg_zi`, `btn_db_01`, `btn_ddb`, `btn_ddb_02`, `btn_ddb_04`, `btn_ddb_05`, `btn_mw`, `btn_pm`, `btn_qwd`, `btn_sb`, `btn_sq`, `btn_tb`, `btn_xlxf`, `btn_xq`, `btn_zk`, `button_qw`, `icon_dby`, `icon_dby_01`, `icon_gr`, `icon_hong`, `icon_hs`, `icon_lan`, `icon_lc`, `icon_lm`, `icon_pm`, `icon_sb`, `icon_task1`, `icon_techlv_00`, `icon_techlv_01`, `icon_weikongzhi`, `icon_wfsm`, `icon_xlxf`, `icon_xlxf_01`, `icon_zi`, `icon_zljl`, `icon_zlxg`, `icon_zs`, `img_cg`, `img_db_01`, `img_db_02`, `img_db_03`, `img_db_04`, `img_db_05`, `img_db_06`, `img_db_07`, `img_db_08`, `img_db_09`, `img_hw`, `img_jy`, `img_sb`, `img_tmdb`, `img_xian`, `img_zyzy`, `line`, `lite_tc2`, `progressbar_jdt_01`, `progressbar_jdt_02`, `tips_01`, `tips_02`

---

## Broadcast  `9bjd23`

ctrl: `relation`[敌方获取,我方获取,友方获取] `type`[占领广播,进度值广播,倒计时广播]
- Image `n18`  · xy=464,129 wh=364x27 · grp=n19 · gear=Disp:type[倒计时广播]
- Image `n16`  · xy=468,38 wh=356x134 · grp=n19 · gear=Disp:relation[友方获取],Disp2:type
- Image `n15`  · xy=468,38 wh=356x134 · grp=n19 · gear=Disp:relation[我方获取],Disp2:type
- Image `n14`  · xy=468,38 wh=356x134 · grp=n19 · gear=Disp:relation[敌方获取],Disp2:type
- Image `n13`  · xy=468,113 wh=356x58 · grp=n19 · gear=Disp:relation[友方获取],Disp2:type
- Image `n12`  · xy=468,113 wh=356x58 · grp=n19 · gear=Disp:relation[我方获取],Disp2:type
- Image `n11`  · xy=468,113 wh=356x58 · grp=n19 · gear=Disp:relation[敌方获取],Disp2:type
- Image `n17`  · xy=621,61 wh=58x68 · grp=n19 · gear=Disp:type[占领广播]
- TextField `txtUnionName`  · xy=579,117 wh=152x29 · grp=n19 · gear=Disp:type[占领广播,进度值广播],Color:relation
- TextField `txtOccupy`  · text=已占领%s · xy=613,141 wh=82x29 · grp=n19 · gear=Disp:type[占领广播],Color:relation
- TextField `txtOccupyProgress`  · text=占领进度达%s · xy=604,139 wh=101x29 · grp=n19 · gear=Disp:type[进度值广播],Color:relation
- TextField `txtCountDown`  · text=距圣碑争夺结束还有%s分钟 · xy=576,128 wh=139x29 · grp=n19 · gear=Disp:type[倒计时广播]
- Image `n24`  · xy=740,116 wh=52x52 · grp=n19 · gear=Disp:relation[敌方获取],Disp2:type
- Image `n25`  · xy=740,116 wh=52x52 · grp=n19 · gear=Disp:relation[我方获取],Disp2:type
- Image `n26`  · xy=740,116 wh=52x52 · grp=n19 · gear=Disp:relation[友方获取],Disp2:type
- Image `n20`  · xy=518,116 wh=52x52 · grp=n19 · gear=Disp:relation[敌方获取],Disp2:type
- Image `n21`  · xy=518,116 wh=52x52 · grp=n19 · gear=Disp:relation[我方获取],Disp2:type
- Image `n22`  · xy=518,116 wh=52x52 · grp=n19 · gear=Disp:relation[友方获取],Disp2:type
- Image `n23`  · xy=744,111 wh=58x68 · grp=n19 · gear=Disp:type[进度值广播]
- Group `n19`  · xy=464,38 wh=364x141 · rel→
- extGLoader `picFlag`  · xy=509,89 wh=80x80 · gear=Disp:type[占领广播,进度值广播],XY:type,Size:type · rel→

---

## ButtonGameplay  `qkwws3a`

ctrl: `button`[up]
- Image `n3`  · xy=2,-4 wh=80x80
- Image `n4`  · xy=0,61 wh=85x21
- TextField `n5`  · text=玩法介绍 · xy=3,57 wh=24x29

---

## ButtonJiantou  `9bjd0`

ctrl: `button`[up,down]
- Image `n6`  · xy=12,13 wh=32x32 · gear=Disp:button[up]
- Image `n5`  · xy=23,19 wh=12x20 · gear=Disp:button[down]
- Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]

---

## ButtonRank(1)  `9bjd1`

ctrl: `button`[up,down,over,selectedOver]
- extGLoader `icon`  · icon=90ivlkwgqkwws3i · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]

---

## ButtonRankTitle  `9bjd3`

ctrl: `button`[up,down,over,selectedOver] `State`[中立,我方,敌方]
- Image `n1`  · xy=0,0 wh=134x32 · grp=groupTitle
- extGLoader `bg`  · xy=0,0 wh=132x32 · grp=groupTitle
- Image `icon`  · xy=21,16 wh=30x27 · grp=groupTitle
- TextField `title`  · xy=38,1 wh=10x29 · grp=groupTitle
- Group `groupTitle`  · xy=0,0 wh=134x32

---

## ButtonTab  `9bjd2`

ctrl: `button`[up,down]
- Image `n8`  · xy=0,0 wh=124x32 · gear=Disp:button[down] · rel→
- Image `n7`  · xy=0,0 wh=124x32 · gear=Disp:button[up] · rel→
- TextField `title`  · text=@标题 · xy=62,16 wh=58x29 · gear=Color:button · rel→

---

## ButtonXiangQing  `9bjd4`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=288x54
- TextField `n4`  · xy=70,10 wh=148x34

---

## ComAddSolPDetail1  `aizds3l`

ctrl: `Relation`[我,盟友] `S4+`[否,是] `Kind`[联盟补给点,同盟补给点]
- Image `n0`  · xy=0,0 wh=530x84 · grp=n9 · gear=Size:S4+ · rel→
- Component `comTouXiang`  · xy=44,8 wh=110x110 · grp=n9 · gear=XY:S4+  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comTouXiang
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comTouXiang
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comTouXiang
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=10775----<autogen-end>---- · xy=72,69 wh=119x29 · grp=n9 · gear=XY:S4+,Color:Relation
- TextField `n5`  · data=text=12290----gearText=1-text_14110-text_12290----<autogen-e… · text=本日剩余补给数量 · xy=140,63 wh=144x29 · grp=n8 · gear=Text:Kind
- TextField `txtSoldierCnt`  · xy=516,63 wh=123x29 · grp=n8
- Button `btnDetail`  · xy=283,48 wh=34x34 · grp=n8 · gear=Disp:Kind[联盟补给点] · rel→n5  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=34x34 · rel→btnDetail
- Group `n8`  · xy=140,48 wh=376x34 · grp=n9 · gear=XY:S4+
- Graph `n10`  · xy=133,42 wh=388x3 · grp=n9 · gear=XY:S4+
- TextField `n11`  · data=text=13544----<autogen-end>---- · xy=140,44 wh=84x29 · grp=n13
- TextField `txtSpSolCnt`  · text=9999911111 · xy=422,29 wh=93x29 · grp=n13
- Group `n13`  · xy=140,29 wh=375x29 · grp=n9 · gear=Disp:S4+[是]
- TextField `n1`  · data=text=5068----<autogen-end>---- · xy=140,25 wh=64x29 · grp=n14
- TextField `txtSolCnt`  · text=99999 · xy=461,11 wh=54x29 · grp=n14
- Group `n14`  · xy=140,10 wh=375x29 · grp=n9 · gear=XY:S4+
- Group `n9`  · xy=0,0 wh=530x118 · rel→

---

## ComCityRankList  `9bjdb`

ctrl: `Join`[参与,未参与]
- Graph `mask`  · xy=0,0 wh=528x388 · rel→
- List `listRank`  → item: `ui://90ivlkwg9bjdc`  · xy=0,0 wh=527x289 · gear=Size:Join · rel→
- Component `n185`  · xy=0,297 wh=528x82 · gear=Disp:Join[参与] · rel→  · ctrl: `RankIcon`[第一名,第二名,第三名,第四名+] `IfMe`[否,是]
  - Image `n201`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[是]
  - Image `n177`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[否]
  - Graph `effPointBg`  · xy=76,43 wh=0x0
  - Image `n186`  · xy=49,14 wh=56x56 · gear=Disp:RankIcon[第三名]
  - Image `n187`  · xy=48,14 wh=56x56 · gear=Disp:RankIcon[第二名]
  - Image `n188`  · xy=48,15 wh=56x56 · gear=Disp:RankIcon[第一名]
  - TextField `txtRank`  · xy=76,44 wh=28x34 · gear=Color:RankIcon
  - Graph `effPoint`  · xy=76,43 wh=0x0
  - TextField `txtName`  · xy=207,40 wh=160x29 · gear=Color:IfMe
  - TextField `txtNum`  · xy=363,44 wh=24x29
  - TextField `txtProgress`  · xy=481,44 wh=38x29

---

## ComIconLevel  `9bjde`

ctrl: `state`[选中,未选中]
- extGLoader `Level1`  · data=gearIcon=1-ui://90ivlkwg9bjdm----<autogen-end>---- · icon=90ivlkwg9bjdn · xy=4,0 wh=22x22 · grp=Level · gear=Icon:state
- Group `Level`  · xy=4,0 wh=22x22 · rel→

---

## ComJuntuanReward  `hzngs3o`

ctrl: `type`[阵营积分,获得奖励]
- Image `n38`  · xy=0,0 wh=339x218 · grp=groupWeather
- Image `n6`  · xy=0,0 wh=339x218 · grp=groupWeather
- Image `n36`  · xy=135,13 wh=64x68 · grp=groupWeather
- Image `n37`  · xy=167,118 wh=118x4 · grp=groupWeather
- TextField `n9`  · data=text=2734----<autogen-end>---- · xy=167,103 wh=92x32 · grp=groupWeather
- List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=9,131 wh=460x107 · grp=groupWeather
- Image `n39`  · xy=139,29 wh=55x36 · grp=groupWeather
- Group `groupWeather`  · xy=0,0 wh=470x238 · gear=Disp:type[获得奖励] · rel→
- Image `n11`  · xy=89,1 wh=156x230 · grp=groupAuction
- Image `n18`  · xy=136,22 wh=64x68 · grp=groupAuction
- Image `n12`  · xy=168,127 wh=118x4 · grp=groupAuction
- TextField `n13`  · data=text=10701----<autogen-end>---- · xy=168,112 wh=92x32 · grp=groupAuction
- Image `n35`  · xy=146,29 wh=44x48 · grp=groupAuction
- TextField `n32`  · data=text=2969----<autogen-end>---- · xy=129,157 wh=15x32 · grp=n33
- TextField `txtAddPoint`  · text=1234567 · xy=175,157 wh=78x32 · grp=n33
- Group `n33`  · xy=121,141 wh=93x32 · grp=groupAuction · rel→
- Group `groupAuction`  · xy=89,1 wh=156x230 · gear=Disp:type[阵营积分]

---

## ComJuntuanReward2  `q8t9s4a`

ctrl: `type`[] `联盟失败类型`[最终占领,占领联盟]
- Image `n40`  · xy=90,-1 wh=156x230 · grp=groupOccupy
- Image `n41`  · xy=137,21 wh=64x68 · grp=groupOccupy
- Image `n42`  · xy=169,126 wh=118x4 · grp=groupOccupy
- TextField `n43`  · xy=169,111 wh=138x32 · grp=groupOccupy
- Image `n44`  · xy=142,28 wh=54x48 · grp=groupOccupy
- TextField `n45`  · data=text=2969----<autogen-end>---- · xy=130,156 wh=15x32 · grp=n47
- TextField `txtAddPoint1`  · text=1234567 · xy=176,156 wh=78x32 · grp=n47
- Group `n47`  · xy=122,140 wh=93x32 · grp=groupOccupy · rel→
- Group `groupOccupy`  · xy=90,-1 wh=156x230 · gear=Disp:联盟失败类型[最终占领]
- Image `n49`  · xy=90,-1 wh=156x230 · grp=groupAlliance
- Image `n50`  · xy=137,21 wh=64x68 · grp=groupAlliance
- Image `n51`  · xy=169,126 wh=118x4 · grp=groupAlliance
- TextField `n52`  · xy=169,111 wh=92x32 · grp=groupAlliance
- Image `n53`  · xy=142,30 wh=54x48 · grp=groupAlliance
- TextField `n54`  · data=text=2969----<autogen-end>---- · xy=130,156 wh=15x32 · grp=n56
- TextField `txtAddPoint2`  · text=1234567 · xy=176,156 wh=78x32 · grp=n56
- Group `n56`  · xy=122,140 wh=93x32 · grp=groupAlliance · rel→
- Group `groupAlliance`  · xy=90,-1 wh=156x230 · gear=Disp:联盟失败类型[占领联盟]

---

## ComNumLeft  `9bjdf`

ctrl: `relation`[敌方,我方,友方] `single`[两个盟,一个盟]
- Image `n33`  · xy=-10,3 wh=119x28 · gear=Disp:relation[我方],Disp2:single
- Image `n31`  · xy=-10,3 wh=119x28 · gear=Disp:single[一个盟],Disp2:relation
- Image `n32`  · xy=-10,3 wh=119x28 · gear=Disp:relation[友方],Disp2:single
- Image `n27`  · xy=-36,3 wh=140x28 · gear=Disp:relation[友方],Disp2:single
- Image `n26`  · xy=-36,3 wh=140x28 · gear=Disp:relation[我方],Disp2:single
- Image `n25`  · xy=-36,3 wh=140x28 · gear=Disp:relation[敌方],Disp2:single
- TextField `txtUnion1`  · xy=81,18 wh=40x32 · gear=Color:relation
- TextField `txtNum1`  · xy=42,16 wh=41x32 · gear=Color:relation
- Image `n28`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[敌方]
- Image `n29`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[我方]
- Image `n30`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[友方]
- Group `n34`  · xy=-1,6 wh=20x22

---

## ComNumRight  `9bjdg`

ctrl: `relation`[敌方,我方,友方]
- Image `n29`  · xy=-3,3 wh=140x28 · gear=Disp:relation[友方]
- Image `n28`  · xy=-3,3 wh=140x28 · gear=Disp:relation[敌方]
- Image `n27`  · xy=-3,3 wh=140x28 · gear=Disp:relation[我方]
- TextField `txtUnion2`  · xy=19,18 wh=40x32 · gear=Color:relation
- TextField `txtNum2`  · xy=57,16 wh=41x32 · gear=Color:relation
- Image `n30`  · xy=83,6 wh=20x22 · gear=Disp:relation[友方]
- Image `n31`  · xy=83,6 wh=20x22 · gear=Disp:relation[敌方]
- Image `n32`  · xy=83,6 wh=20x22 · gear=Disp:relation[我方]

---

## Component1  `qkwws3c`

- Image `n0`  · xy=0,0 wh=263x378
- Image `n1`  · xy=4,98 wh=254x35 · grp=n6
- Image `n2`  · xy=4,136 wh=254x35 · grp=n6
- Image `n3`  · xy=4,174 wh=254x35 · grp=n6
- Image `n4`  · xy=4,212 wh=254x35 · grp=n6
- Image `n5`  · xy=4,250 wh=254x35 · grp=n6
- Group `n6`  · xy=4,98 wh=254x187
- TextField `n7`  · text=汉江地道西大营 · xy=51,27 wh=114x32
- TextField `n8`  · text=（1234,1234） · xy=64,50 wh=125x29
- TextField `n9`  · text=激活条件： · xy=7,101 wh=64x29
- TextField `n10`  · text=占领酒域 · xy=169,101 wh=64x29
- TextField `n19`  · text=占领速度： · xy=5,253 wh=104x29
- TextField `n20`  · text=+5% · xy=218,253 wh=38x29
- TextField `n17`  · text=占领情况： · xy=5,216 wh=84x29
- TextField `n18`  · text=XX阵营占领[color=#E0B866]20% · xy=117,216 wh=118x29
- TextField `n15`  · text=大营状态： · xy=5,177 wh=104x29
- TextField `n16`  · text=袁绍阵营占领 · xy=131,177 wh=84x29
- TextField `n13`  · text=大营归属： · xy=5,139 wh=104x29
- TextField `n14`  · text=联盟名称六字 · xy=131,139 wh=124x29

---

## ComPreview  `11sas2f`

- Image `n4`  · xy=-170,-122 wh=1620x850 · rel→
- Button `btnClose`  · xy=1021,14 wh=50x50 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- List `n2`  → item: `ui://90ivlkwg11sas2e`  · xy=40,97 wh=1318x644 · rel→
- TextField `n0`  · text=峡谷状态预览 · xy=536,17 wh=154x42 · grp=n5
- Image `n3`  · xy=81,72 wh=1075x6 · grp=n5
- Group `n5`  · xy=81,17 wh=1075x61 · rel→

---

## ComPreviewList  `11sas2e`

ctrl: `CampState`[未开通,争夺中,免战期,有结果]
- Image `n9`  · xy=1,0 wh=1314x157
- Component `ComCampLeft`  · xy=43,-3 wh=450x160  · ctrl: `CityState`[无联盟占领,我方阵营激活,敌方阵营激活] `CampActivate`[未激活,已激活] `Position`[左侧,右侧]
  - extGLoader `camp1`  · icon=90ivlkwgqkwws3d · xy=3,2 wh=180x150 · grp=n32
  - Image `n27`  · xy=0,130 wh=188x27 · grp=n8
  - TextField `txtCampName1`  · text=江汉峡谷西营地 · xy=8,127 wh=124x34 · grp=n8
  - Image `n25`  · xy=40,100 wh=113x34 · grp=n8
  - RichTextField `txtPostion1`  · text=（1234,1234) · xy=35,103 wh=113x29 · grp=n8
  - Group `n8`  · xy=0,100 wh=188x61 · grp=n32
  - Image `n31`  · xy=194,25 wh=255x28 · grp=n32
  - TextField `n11`  · data=text=15074----<autogen-end>---- · xy=207,24 wh=84x29 · grp=n32
  - TextField `n14`  · data=text=12645----<autogen-end>---- · xy=348,24 wh=44x29 · grp=n16
  - RichTextField `txtCityName1`  · data=text=1380----<autogen-end>---- · xy=392,24 wh=44x29 · grp=n16
  - Group `n16`  · xy=348,24 wh=88x29 · grp=n32
  - Image `n29`  · xy=194,61 wh=255x28 · grp=n32
  - TextField `n12`  · text=城池归属 · xy=207,59 wh=84x29 · grp=n32
  - TextField `txtUnionName`  · text=联盟名称六字 · xy=315,59 wh=124x29 · grp=n19 · gear=Color:CityState
  - Group `n19`  · xy=315,59 wh=124x29 · grp=n32 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
  - TextField `n24`  · text=无联盟占领 · xy=330,60 wh=104x29 · grp=n32 · gear=Disp:CityState[无联盟占领]
  - Image `n30`  · xy=194,97 wh=255x28 · grp=n32
  - TextField `n13`  · data=text=13992----<autogen-end>---- · xy=207,96 wh=84x29 · grp=n32
  - TextField `txtState`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=372,95 wh=64x29 · grp=n32 · gear=Text:CampActivate
  - Group `n32`  · xy=0,2 wh=449x159 · gear=Disp:Position[左侧]
  - extGLoader `camp2`  · icon=90ivlkwgqkwws3e · xy=270,3 wh=180x150 · grp=n58
  - Image `n34`  · xy=261,131 wh=188x27 · grp=n40
  - TextField `txtCampName2`  · text=江汉峡谷西营地 · xy=269,128 wh=124x34 · grp=n40
  - Image `n37`  · xy=301,101 wh=113x34 · grp=n40
  - RichTextField `txtPostion2`  · text=（1234,1234) · xy=296,104 wh=113x29 · grp=n40
  - Group `n40`  · xy=261,101 wh=188x61 · grp=n58
  - Image `n41`  · xy=1,26 wh=255x28 · grp=n58
  - TextField `n42`  · data=text=15074----<autogen-end>---- · xy=14,25 wh=84x29 · grp=n58
  - TextField `n43`  · data=text=12645----<autogen-end>---- · xy=155,25 wh=44x29 · grp=n45
  - RichTextField `txtCityName2`  · data=text=1380----<autogen-end>---- · xy=199,25 wh=44x29 · grp=n45
  - Group `n45`  · xy=155,25 wh=88x29 · grp=n58
  - Image `n47`  · xy=1,62 wh=255x28 · grp=n58
  - TextField `n48`  · text=城池归属 · xy=14,60 wh=84x29 · grp=n58
  - TextField `txtUnionName2`  · text=联盟名称六字 · xy=120,62 wh=124x29 · grp=n51 · gear=Disp:CityState[我方阵营激活,敌方阵营激活],Color:CityState
  - Group `n51`  · xy=120,62 wh=124x29 · grp=n58 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
  - TextField `n52`  · text=无联盟占领 · xy=137,61 wh=104x29 · grp=n58 · gear=Disp:CityState[无联盟占领]
  - Image `n54`  · xy=1,98 wh=255x28 · grp=n58
  - TextField `n55`  · data=text=13992----<autogen-end>---- · xy=14,97 wh=84x29 · grp=n58
  - TextField `txtState2`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=179,98 wh=44x29 · grp=n58 · gear=Text:CampActivate
  - Group `n58`  · xy=1,3 wh=449x159 · gear=Disp:Position[右侧]
- Component `ComCampRight`  · xy=823,-3 wh=450x160  · ctrl: `CityState`[无联盟占领,我方阵营激活,敌方阵营激活] `CampActivate`[未激活,已激活] `Position`[左侧,右侧]
  - extGLoader `camp1`  · icon=90ivlkwgqkwws3d · xy=3,2 wh=180x150 · grp=n32
  - Image `n27`  · xy=0,130 wh=188x27 · grp=n8
  - TextField `txtCampName1`  · text=江汉峡谷西营地 · xy=8,127 wh=124x34 · grp=n8
  - Image `n25`  · xy=40,100 wh=113x34 · grp=n8
  - RichTextField `txtPostion1`  · text=（1234,1234) · xy=35,103 wh=113x29 · grp=n8
  - Group `n8`  · xy=0,100 wh=188x61 · grp=n32
  - Image `n31`  · xy=194,25 wh=255x28 · grp=n32
  - TextField `n11`  · data=text=15074----<autogen-end>---- · xy=207,24 wh=84x29 · grp=n32
  - TextField `n14`  · data=text=12645----<autogen-end>---- · xy=348,24 wh=44x29 · grp=n16
  - RichTextField `txtCityName1`  · data=text=1380----<autogen-end>---- · xy=392,24 wh=44x29 · grp=n16
  - Group `n16`  · xy=348,24 wh=88x29 · grp=n32
  - Image `n29`  · xy=194,61 wh=255x28 · grp=n32
  - TextField `n12`  · text=城池归属 · xy=207,59 wh=84x29 · grp=n32
  - TextField `txtUnionName`  · text=联盟名称六字 · xy=315,59 wh=124x29 · grp=n19 · gear=Color:CityState
  - Group `n19`  · xy=315,59 wh=124x29 · grp=n32 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
  - TextField `n24`  · text=无联盟占领 · xy=330,60 wh=104x29 · grp=n32 · gear=Disp:CityState[无联盟占领]
  - Image `n30`  · xy=194,97 wh=255x28 · grp=n32
  - TextField `n13`  · data=text=13992----<autogen-end>---- · xy=207,96 wh=84x29 · grp=n32
  - TextField `txtState`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=372,95 wh=64x29 · grp=n32 · gear=Text:CampActivate
  - Group `n32`  · xy=0,2 wh=449x159 · gear=Disp:Position[左侧]
  - extGLoader `camp2`  · icon=90ivlkwgqkwws3e · xy=270,3 wh=180x150 · grp=n58
  - Image `n34`  · xy=261,131 wh=188x27 · grp=n40
  - TextField `txtCampName2`  · text=江汉峡谷西营地 · xy=269,128 wh=124x34 · grp=n40
  - Image `n37`  · xy=301,101 wh=113x34 · grp=n40
  - RichTextField `txtPostion2`  · text=（1234,1234) · xy=296,104 wh=113x29 · grp=n40
  - Group `n40`  · xy=261,101 wh=188x61 · grp=n58
  - Image `n41`  · xy=1,26 wh=255x28 · grp=n58
  - TextField `n42`  · data=text=15074----<autogen-end>---- · xy=14,25 wh=84x29 · grp=n58
  - TextField `n43`  · data=text=12645----<autogen-end>---- · xy=155,25 wh=44x29 · grp=n45
  - RichTextField `txtCityName2`  · data=text=1380----<autogen-end>---- · xy=199,25 wh=44x29 · grp=n45
  - Group `n45`  · xy=155,25 wh=88x29 · grp=n58
  - Image `n47`  · xy=1,62 wh=255x28 · grp=n58
  - TextField `n48`  · text=城池归属 · xy=14,60 wh=84x29 · grp=n58
  - TextField `txtUnionName2`  · text=联盟名称六字 · xy=120,62 wh=124x29 · grp=n51 · gear=Disp:CityState[我方阵营激活,敌方阵营激活],Color:CityState
  - Group `n51`  · xy=120,62 wh=124x29 · grp=n58 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
  - TextField `n52`  · text=无联盟占领 · xy=137,61 wh=104x29 · grp=n58 · gear=Disp:CityState[无联盟占领]
  - Image `n54`  · xy=1,98 wh=255x28 · grp=n58
  - TextField `n55`  · data=text=13992----<autogen-end>---- · xy=14,97 wh=84x29 · grp=n58
  - TextField `txtState2`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=179,98 wh=44x29 · grp=n58 · gear=Text:CampActivate
  - Group `n58`  · xy=1,3 wh=449x159 · gear=Disp:Position[右侧]
- TextField `txtPassageName`  · text=江汉峡谷 · xy=596,57 wh=94x42
- extGLoader `ststeBg`  · data=gearIcon=0,1,2,3-ui://90ivlkwgqkwws34|ui://90ivlkwgqkwws32|u… · icon=90ivlkwgqkwws34 · xy=618,100 wh=75x27 · grp=n5 · gear=Icon:CampState
- TextField `state`  · data=text=15258----gearText=0,1,2,3-text_3638|text_15257|text_152… · text=未激活 · xy=620,97 wh=48x32 · grp=n5 · gear=Color:CampState,Text:CampState
- Group `n5`  · xy=618,97 wh=75x32 · rel→
- TextField `TimeExplain`  · data=text=15265----gearText=1,2,3-none|text_15265|text_15266----<… · text=剩余传送时间: · xy=558,129 wh=81x26 · grp=n8 · gear=Text:CampState
- TextField `txtTime`  · text=00:00:00 · xy=688,129 wh=71x26 · grp=n8
- Group `n8`  · xy=558,129 wh=201x26 · gear=Disp:CampState[争夺中,免战期,有结果] · rel→

---

## ComPreviewUnit  `11sas2d`

ctrl: `CityState`[无联盟占领,我方阵营激活,敌方阵营激活] `CampActivate`[未激活,已激活] `Position`[左侧,右侧]
- extGLoader `camp1`  · icon=90ivlkwgqkwws3d · xy=3,2 wh=180x150 · grp=n32
- Image `n27`  · xy=0,130 wh=188x27 · grp=n8
- TextField `txtCampName1`  · text=江汉峡谷西营地 · xy=8,127 wh=124x34 · grp=n8
- Image `n25`  · xy=40,100 wh=113x34 · grp=n8
- RichTextField `txtPostion1`  · text=（1234,1234) · xy=35,103 wh=113x29 · grp=n8
- Group `n8`  · xy=0,100 wh=188x61 · grp=n32
- Image `n31`  · xy=194,25 wh=255x28 · grp=n32
- TextField `n11`  · data=text=15074----<autogen-end>---- · xy=207,24 wh=84x29 · grp=n32
- TextField `n14`  · data=text=12645----<autogen-end>---- · xy=348,24 wh=44x29 · grp=n16
- RichTextField `txtCityName1`  · data=text=1380----<autogen-end>---- · xy=392,24 wh=44x29 · grp=n16
- Group `n16`  · xy=348,24 wh=88x29 · grp=n32
- Image `n29`  · xy=194,61 wh=255x28 · grp=n32
- TextField `n12`  · text=城池归属 · xy=207,59 wh=84x29 · grp=n32
- TextField `txtUnionName`  · text=联盟名称六字 · xy=315,59 wh=124x29 · grp=n19 · gear=Color:CityState
- Group `n19`  · xy=315,59 wh=124x29 · grp=n32 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
- TextField `n24`  · text=无联盟占领 · xy=330,60 wh=104x29 · grp=n32 · gear=Disp:CityState[无联盟占领]
- Image `n30`  · xy=194,97 wh=255x28 · grp=n32
- TextField `n13`  · data=text=13992----<autogen-end>---- · xy=207,96 wh=84x29 · grp=n32
- TextField `txtState`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=372,95 wh=64x29 · grp=n32 · gear=Text:CampActivate
- Group `n32`  · xy=0,2 wh=449x159 · gear=Disp:Position[左侧]
- extGLoader `camp2`  · icon=90ivlkwgqkwws3e · xy=270,3 wh=180x150 · grp=n58
- Image `n34`  · xy=261,131 wh=188x27 · grp=n40
- TextField `txtCampName2`  · text=江汉峡谷西营地 · xy=269,128 wh=124x34 · grp=n40
- Image `n37`  · xy=301,101 wh=113x34 · grp=n40
- RichTextField `txtPostion2`  · text=（1234,1234) · xy=296,104 wh=113x29 · grp=n40
- Group `n40`  · xy=261,101 wh=188x61 · grp=n58
- Image `n41`  · xy=1,26 wh=255x28 · grp=n58
- TextField `n42`  · data=text=15074----<autogen-end>---- · xy=14,25 wh=84x29 · grp=n58
- TextField `n43`  · data=text=12645----<autogen-end>---- · xy=155,25 wh=44x29 · grp=n45
- RichTextField `txtCityName2`  · data=text=1380----<autogen-end>---- · xy=199,25 wh=44x29 · grp=n45
- Group `n45`  · xy=155,25 wh=88x29 · grp=n58
- Image `n47`  · xy=1,62 wh=255x28 · grp=n58
- TextField `n48`  · text=城池归属 · xy=14,60 wh=84x29 · grp=n58
- TextField `txtUnionName2`  · text=联盟名称六字 · xy=120,62 wh=124x29 · grp=n51 · gear=Disp:CityState[我方阵营激活,敌方阵营激活],Color:CityState
- Group `n51`  · xy=120,62 wh=124x29 · grp=n58 · gear=Disp:CityState[我方阵营激活,敌方阵营激活]
- TextField `n52`  · text=无联盟占领 · xy=137,61 wh=104x29 · grp=n58 · gear=Disp:CityState[无联盟占领]
- Image `n54`  · xy=1,98 wh=255x28 · grp=n58
- TextField `n55`  · data=text=13992----<autogen-end>---- · xy=14,97 wh=84x29 · grp=n58
- TextField `txtState2`  · data=text=3643----gearText=0,4-text_3638|text_3643----<autogen-en… · text=未激活 · xy=179,98 wh=44x29 · grp=n58 · gear=Text:CampActivate
- Group `n58`  · xy=1,3 wh=449x159 · gear=Disp:Position[右侧]

---

## ComRankDetail  `9bjd9`

ctrl: `CampState`[未激活,争夺中,免战期,有结果] `FightState`[大营占领分为0,大营占领分在增加,大营占领分在减少] `ResultState`[无结果,正常结果]
trans: `t0`
- Image `bgTaskbar`  · xy=0,0 wh=250x270
- TextField `n92`  · data=text=11685----<autogen-end>---- · xy=5,57 wh=84x29 · grp=n118
- Image `n105`  · xy=9,75 wh=18x18 · grp=n118
- Graph `n101`  · xy=5,71 wh=240x26 · grp=n118
- TextField `txtSteleName`  · data=text=15101----<autogen-end>---- · xy=29,83 wh=184x26 · grp=n118
- Group `n118`  · xy=5,42 wh=240x54 · grp=groupDetail · gear=Disp:CampState[未激活,争夺中,免战期],Disp2:FightState
- Graph `n104`  · xy=5,214 wh=240x26 · grp=n121
- TextField `txtTime`  · data=text=15114----<autogen-end>---- · xy=9,227 wh=117x26 · grp=n121
- TextField `txtUseTime`  · xy=241,227 wh=70x26 · grp=n121
- Group `n121`  · xy=5,214 wh=240x26 · grp=groupDetail · gear=Disp:CampState[争夺中],Disp2:FightState
- ProgressBar `n132`  · xy=6,136 wh=239x11 · grp=n145
  - Image `n0`  · xy=0,0 wh=239x11 · rel→n132
  - Image `bar`  · xy=0,-1 wh=120x12
- Graph `n133`  · xy=6,186 wh=240x26 · grp=n136
- TextField `txtKind`  · data=text=15115----gearText=1,2-text_15113|text_15115----<autogen… · text=占领值增加速度 · xy=10,199 wh=112x26 · grp=n136 · gear=Text:FightState
- TextField `txtAdd`  · data=text=4037----gearText=1-text_2969-text_4037----<autogen-end>… · text=- · xy=208,199 wh=13x26 · grp=n144 · gear=Text:FightState
- TextField `txtSpeed`  · data=text=3796----<autogen-end>---- · xy=221,199 wh=13x26 · grp=n144
- TextField `n11`  · data=text=15178----<autogen-end>---- · xy=240,199 wh=19x26 · grp=n144
- Group `n144`  · xy=195,186 wh=45x26 · grp=n136
- Group `n136`  · xy=6,186 wh=240x26 · grp=n145
- Graph `n137`  · xy=6,154 wh=240x26 · grp=n140
- TextField `txtState`  · data=text=15112----<autogen-end>---- · xy=10,167 wh=130x26 · grp=n140
- TextField `txtPoint`  · xy=194,166 wh=41x26 · grp=n154
- TextField `n63`  · data=text=3221----<autogen-end>---- · xy=205,167 wh=11x26 · grp=n154
- TextField `txtWinPoint`  · xy=246,166 wh=41x26 · grp=n154
- Group `n154`  · xy=153,153 wh=93x27 · grp=n140
- Group `n140`  · xy=6,153 wh=240x27 · grp=n145
- Group `n145`  · xy=6,136 wh=240x76 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少],Disp2:CampState
- Graph `n162`  · xy=5,215 wh=240x26 · grp=n165
- TextField `txtMianzhan`  · data=text=15265----<autogen-end>---- · xy=9,228 wh=130x26 · grp=n165
- TextField `txtTruceTime`  · xy=241,228 wh=70x26 · grp=n165
- Group `n165`  · xy=5,215 wh=240x26 · grp=groupDetail · gear=Disp:CampState[免战期]
- Component `comTxt`  · xy=5,101 wh=240x130 · grp=groupDetail · gear=Disp:FightState[大营占领分为0,3],Size:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
  - Graph `n0`  · xy=0,0 wh=240x130 · rel→comTxt
  - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=当前峡谷未激活，主公所在联盟占领对应的城池且到达对应时间可激… · xy=0,0 wh=240x122 · gear=Text:txtKind
- Component `comTxt2`  · xy=5,101 wh=240x110 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少,11],Disp2:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
  - Graph `n0`  · xy=0,0 wh=240x110 · rel→comTxt2
  - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=本轮峡谷争夺胜负已分，峡谷进入休整期，双方军团在此倒计时结束… · xy=0,0 wh=240x50 · gear=Text:txtKind
- Graph `n166`  · xy=5,215 wh=240x26 · grp=n169
- TextField `txtChangtong`  · data=text=15266----<autogen-end>---- · xy=9,228 wh=130x26 · grp=n169
- TextField `txtPassTime`  · xy=241,228 wh=70x26 · grp=n169
- Group `n169`  · xy=5,215 wh=240x26 · grp=groupDetail · gear=Disp:CampState[有结果]
- TextField `n172`  · data=text=15268----<autogen-end>---- · xy=5,57 wh=124x29 · grp=n176
- Image `n173`  · xy=9,75 wh=18x18 · grp=n176
- Graph `n174`  · xy=5,71 wh=240x26 · grp=n176
- TextField `txtWinUnion`  · data=text=2068----<autogen-end>---- · xy=29,84 wh=76x26 · grp=n176
- Group `n176`  · xy=5,42 wh=240x54 · grp=groupDetail · gear=Disp2:CampState
- Graph `n146`  · xy=5,241 wh=240x26 · grp=n149
- TextField `txtShuoming`  · data=text=15120----<autogen-end>---- · xy=9,254 wh=94x26 · grp=n151
- RichTextField `txtStateXiagu`  · data=text=15257----gearText=0,1,2,3-text_3638|text_15257|text_152… · text=未激活 · xy=98,241 wh=40x26 · grp=n151 · gear=Color:CampState,Text:CampState
- Group `n151`  · xy=9,241 wh=147x26 · grp=n149
- Group `n149`  · xy=5,241 wh=240x26 · grp=groupDetail
- Graph `n183`  · xy=5,100 wh=240x26 · grp=n187
- RichTextField `txtCampName`  · data=gearText=0,1,2,3-text_3638|none|text_15110|text_15111----<au… · text=未激活 · xy=9,100 wh=40x26 · grp=n186 · gear=Text:CampState
- TextField `txtDaYing`  · data=text=15274----<autogen-end>---- · xy=85,113 wh=112x26 · grp=n186
- Group `n186`  · xy=9,100 wh=188x26 · grp=n187
- Group `n187`  · xy=5,100 wh=240x26 · grp=groupDetail · gear=Disp:CampState[争夺中],Disp2:FightState
- Component `comTxt3`  · xy=5,101 wh=240x110 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少,11],Disp2:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
  - Graph `n0`  · xy=0,0 wh=240x110 · rel→comTxt3
  - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=每日16:00-19:00为峡谷争夺期，军团仅可在此时出击。… · xy=0,0 wh=240x98 · gear=Text:txtKind
- Group `groupDetail`  · xy=5,42 wh=241x225
- Button `btnTitle`  · data=title=15100----<autogen-end>---- · title=狭路相逢 · xy=3,4 wh=134x32  · ctrl: `button`[up,down,over,selectedOver] `State`[中立,我方,敌方]
  - Image `n1`  · xy=0,0 wh=134x32 · grp=groupTitle
  - extGLoader `bg`  · xy=0,0 wh=132x32 · grp=groupTitle
  - Image `icon`  · xy=21,16 wh=30x27 · grp=groupTitle
  - TextField `title`  · text=狭路相逢 · xy=38,1 wh=84x29 · grp=groupTitle
  - Group `groupTitle`  · xy=0,0 wh=134x32

---

## ComRankMem  `9bjda`

ctrl: `IfMe`[否,是] `relation`[敌方,我方,友方] `speed`[否,是]
- Graph `n182`  · xy=0,1 wh=244x26
- TextField `txtRank`  · data=text=3792----<autogen-end>---- · xy=20,13 wh=12x29
- TextField `txtName`  · xy=50,13 wh=40x29 · gear=Color:relation
- TextField `txtNum`  · xy=141,12 wh=24x29
- TextField `txtProgress`  · xy=212,13 wh=38x29
- Image `n184`  · xy=172,4 wh=16x18 · gear=Disp:speed[是]

---

## ComRankPanel  `9bjdc`

ctrl: `RankIcon`[第一名,第二名,第三名,第四名+] `IfMe`[否,是]
- Image `n201`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[是]
- Image `n177`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[否]
- Graph `effPointBg`  · xy=76,43 wh=0x0
- Image `n186`  · xy=49,14 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n187`  · xy=48,14 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n188`  · xy=48,15 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=76,44 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=76,43 wh=0x0
- TextField `txtName`  · xy=207,40 wh=160x29 · gear=Color:IfMe
- TextField `txtNum`  · xy=363,44 wh=24x29
- TextField `txtProgress`  · xy=481,44 wh=38x29

---

## ComResultPanel  `9bjdd`

ctrl: `RankIcon`[第一名,第二名,第三名,第四名+] `IfMe`[否,是]
- Image `n202`  · xy=0,0 wh=438x46 · gear=Disp:RankIcon[第二名,第三名,第四名+]
- Image `n201`  · xy=0,0 wh=438x46 · gear=Disp:RankIcon[第一名]
- Graph `effPointBg`  · xy=47,23 wh=0x0
- Image `n186`  · xy=20,-6 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n187`  · xy=19,-6 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n188`  · xy=19,-5 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=46,23 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=76,43 wh=0x0
- TextField `txtName`  · xy=208,24 wh=160x29 · gear=Color:IfMe
- TextField `txtProgress`  · xy=392,23 wh=38x29

---

## ComSteleInfo  `9bjd8`

ctrl: `own`[有主,无主] `relation`[我方,敌方,友方]
- Image `n210`  · xy=0,15 wh=190x428 · grp=n218
- Image `n228`  · xy=4,171 wh=182x30 · grp=n218
- extGLoader `picStele`  · icon=90ivlkwg9bjdu · xy=27,13 wh=136x165 · grp=n218
- TextField `txtSteleName`  · text=圣碑名称 · xy=95,186 wh=48x32 · grp=n218
- TextField `txtBuffDes`  · text=圣碑buff描述圣碑buff描述圣碑buff描述圣碑buff… · xy=7,202 wh=178x106 · grp=n218
- TextField `n102`  · data=text=2430----<autogen-end>---- · xy=73,310 wh=44x29 · grp=n218
- TextField `txtLocation`  · xy=33,335 wh=125x29 · grp=n218
- Graph `jumpClickArea`  · xy=32,333 wh=126x30 · grp=n218
- TextField `n103`  · data=text=5097----<autogen-end>---- · xy=73,368 wh=44x29 · grp=n218
- TextField `txtUnionOwn`  · text=[简]联盟名称六字 · xy=15,398 wh=160x29 · grp=n218 · gear=Disp:own[有主],Color:relation
- TextField `n104`  · data=text=11693----<autogen-end>---- · xy=53,401 wh=84x29 · grp=n218 · gear=Disp:own[无主]
- Group `n218`  · xy=0,13 wh=190x430

---

## ComText  `9bjdh`

- RichTextField `n0`  · data=text=11687----<autogen-end>---- · xy=0,0 wh=242x122

---

## ComTroopsList  `aizds3m`

ctrl: `Enter`[未进入,已进入]
- List `iconHero`  → item: `ui://8j9fnm87uszo7v`  · xy=7,25 wh=341x106
- TextField `n3`  · data=text=3793----<autogen-end>---- · xy=32,0 wh=14x29 · grp=n5
- TextField `n4`  · text=阶 · xy=46,0 wh=24x29 · grp=n5
- Group `n5`  · xy=32,0 wh=38x29
- Label `iconSolider`  · xy=3,0 wh=26x26  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `txtSoliderNumber`  · text=10000 · xy=121,0 wh=54x29
- Button `n8`  · data=gearText=0,1-none|none----<autogen-end>---- · title=进入军团 · xy=217,18 wh=168x48 · gear=Text:Enter  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=168x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
  - Image `n7`  · xy=0,0 wh=168x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
  - Image `n8`  · xy=0,0 wh=168x48 · gear=Disp:style[灰],Disp2:Button · rel→n8
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=进入军团 · xy=20,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→n8
  - Component `comRedPoint`  · xy=142,3 wh=0x0

---

## ComTxtList  `ag8y2c`

ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
- Graph `n0`  · xy=0,0 wh=240x170 · rel→
- TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=当前峡谷未激活，主公所在联盟占领对应的城池且到达对应时间可激… · xy=0,0 wh=240x122 · gear=Text:txtKind

---

## JuntuanAddSolPoint  `aizds3k`

ctrl: `AddSet`[关,开]
- Graph `mask`  · xy=675,0 wh=785x720 · rel→
- Image `n129`  · xy=640,360 wh=1620x960 · rel→
- TextField `labelTitle`  · xy=709,75 wh=148x49 · grp=groupTitle
- Image `imgTitle`  · xy=707,101 wh=530x6 · grp=groupTitle
- TextField `n131`  · xy=932,68 wh=304x29 · grp=groupTitle
- Group `groupTitle`  · xy=707,50 wh=530x53 · rel→
- Button `btnAllReturn`  · data=title=13306----<autogen-end>---- · title=全部回城 · xy=700,605 wh=238x68 · grp=n128  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnAllReturn
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnAllReturn
  - TextField `title`  · text=全部回城 · xy=60,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Button `btnAllAdd`  · title=军团编队 · xy=946,605 wh=296x68 · grp=n128  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=296x68 · gear=Disp:Button[disable] · rel→btnAllAdd
  - Image `btn_yellow_00`  · xy=0,0 wh=296x68 · gear=Disp:Button[up,down] · rel→btnAllAdd
  - TextField `title`  · text=军团编队 · xy=148,34 wh=266x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=283,12 wh=0x0 · rel→btnAllAdd
- Group `n128`  · xy=700,605 wh=542x68 · rel→
- Label `labelTitlePanel`  · data=title=14518----<autogen-end>---- · title=补给点详情 · xy=0,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→labelTitlePanel
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→labelTitlePanel
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=补给点详情 · xy=122,6 wh=88x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=234,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→labelTitlePanel
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→labelTitlePanel  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n9`  · xy=1,1 wh=162x32 · rel→title
    - TextField `title`  · data=text=15395----<autogen-end>---- · xy=54,1 wh=92x32
    - Image `n8`  · xy=23,4 wh=28x24
  - Button `ls`  · icon=hz0pqm7nmono39 · xy=1281,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,17],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7ncrib49 · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `mt`  · xy=1281,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,建造地基],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7nssacipkfkj · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `tk`  · icon=hz0pqm7nmono3a · xy=1401,5 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - Image `icon`  · xy=19,22 wh=40x40 · gear=XY:State,Size:State
    - TextField `quantity`  · data=text=4037----gearText=1,6-text_4037|none----<autogen-end>---… · text=- · xy=36,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,20 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State · rel→icon
  - Button `coin`  · icon=hz0pqm7ncrib4n · xy=1521,4 wh=120x44 · grp=groupPersonalRes · gear=Disp:resources[全资源,仅资源,建造地基],Disp2:Transparency  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[个人资源,联盟资源]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `icon`  · data=gearIcon=1-ui://hz0pqm7nwxwtlm8a0e----<autogen-end>---- · icon=hz0pqm7ncrib4n · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:Type
    - TextField `quantity`  · data=text=4037----gearText=1,4-text_4037|none----<autogen-end>---… · text=- · xy=37,23 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Component `ybtec`  · xy=1641,5 wh=150x50 · grp=groupPersonalRes · gear=Disp:resources[仅资源],Disp2:Transparency  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=142x24 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→ybtec
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yu_reak`  · xy=1281,5 wh=150x50 · grp=groupPersonalRes · gear=Disp:resources[仅资源,S4+征兵],Disp2:Transparency  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=1,22 wh=142x24 · gear=Size:add
    - Image `n1`  · xy=15,19 wh=50x50 · rel→yu_reak
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `acc`  · xy=1281,7 wh=150x43 · grp=groupPersonalRes · gear=Disp:accelerateType[建筑加速,科技加速,征兵加速],Disp2:Transparency  · ctrl: `accelerateType`[建筑加速,科技加速,征兵加速]
    - Image `n140`  · xy=1,8 wh=146x24 · grp=groupAcce
    - TextField `n133`  · text=00:00:00 · xy=34,5 wh=78x29 · grp=groupAcce
    - Image `n138`  · xy=8,10 wh=20x20 · grp=groupAcce
    - Group `groupAcce`  · xy=1,5 wh=146x29 · grp=n156 · gear=Disp:accelerateType[建筑加速,科技加速,征兵加速]
    - Group `n156`  · xy=1,5 wh=146x29
    - Button `n153`  · xy=110,-1 wh=43x43 · rel→n133  · ctrl: `button`[up,down,over,selectedOver]
      - Image `n0`  · xy=6,6 wh=31x31 · rel→n153
      - Component `comRedPoint`  · xy=33,10 wh=0x0 · rel→n153
  - Group `groupPersonalRes`  · xy=1281,4 wh=0x0 · grp=n50 · rel→n49
  - Component `Fangshi`  · xy=1281,4 wh=150x44 · grp=n50 · gear=Disp:resources[钱庄]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7ntt0dipkffg · xy=14,20 wh=40x40
  - Component `db`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[福利商城],Disp2:rechargeCost
    - Image `n6`  · xy=65,22 wh=126x24
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7ni0e11w9zonj · xy=16,20 wh=40x40
  - Component `wjj`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[大卡池卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nmxawlm8a2y · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `zwd`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[大卡池专武卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=34,22 wh=86x32 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7n9s6u1w9zok9 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `zwx`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[小卡池专武卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=34,22 wh=86x32 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nngo41w9zokk · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `chapterpool`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[主线卡池和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7np2pw1w9zoo3 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `seasonpool`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[赛季卡池和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=8j9fnm87og0qvb3q71 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `sbj`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[小卡池卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n8`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - Image `n9`  · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
    - TextField `quantity`  · text=9999999999 · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
  - Component `zxl`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[新手卷和元宝]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=103x29 · gear=Disp:cost[显示]
    - extGLoader `n1`  · icon=hz0pqm7nc6gi1w9zoh2 · xy=14,20 wh=40x40 · gear=Disp:cost[显示]
  - Component `jinqi`  · xy=1281,4 wh=150x50 · grp=n49 · gear=Disp:resources[福利商店每日礼包页面]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→jinqi
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yb`  · xy=1281,4 wh=150x50 · grp=n49 · gear=Disp:resources[全资源,仅元宝,大卡池卷和元宝,小卡池卷和元宝,新手卷和元宝,特效抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,福利商城,主线卡池和元宝,赛季卡池和元宝,福利商店每日礼包页面,bp兑换商店,步定乾坤活动,台湾限定商店1088]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=0,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=17,20 wh=50x50 · rel→yb
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `yb_reak`  · xy=1431,4 wh=150x50 · grp=n49 · gear=Disp:resources[全资源,仅元宝,大卡池卷和元宝,小卡池卷和元宝,新手卷和元宝,特效抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,福利商城,主线卡池和元宝,赛季卡池和元宝,福利商店每日礼包页面,bp兑换商店,步定乾坤活动,台湾限定商店1088,cg皮肤抽取,星石抽取]  · ctrl: `add`[无加号,有加号]
    - Image `n5`  · xy=1,22 wh=128x22 · gear=Size:add
    - Image `n1`  · xy=15,19 wh=50x50 · rel→yb_reak
    - Button `btnAdd`  · xy=-8,2 wh=152x50 · gear=Disp:add[有加号] · rel→n1  · ctrl: `button`[up,down]
      - Image `n0`  · xy=123,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=74,7 wh=73x29 · rel→n1
  - Component `jfjf`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[心愿招募]  · ctrl: `c1`[将符积分,专武积分] `add`[无加号,有加号]
    - Image `n6`  · xy=65,22 wh=144x24
    - Button `btnAdd`  · xy=-18,8 wh=154x36 · gear=Disp:add[有加号] · rel→jfjf  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,4 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7nv6dm1w9zokb----<autogen-end>---- · icon=hz0pqm7nwni81w9zok1 · xy=7,21 wh=52x52 · gear=Icon:c1
    - Button `btnWeaponStore`  · xy=99,-6 wh=56x56 · gear=Disp:c1[专武积分]  · ctrl: `button`[up,down]
      - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWeaponStore
  - Component `lcjf`  · xy=1731,4 wh=150x44 · grp=n49 · gear=Disp:resources[福利商城,福利商店每日礼包页面]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7npp8s1w9zoit · xy=15,25 wh=40x40
  - Component `givegift_s`  · xy=1281,5 wh=150x44 · grp=n49 · gear=Disp:resources[礼赠月卡]  · ctrl: `type`[小月卡,大月卡]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=81,21 wh=73x29
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7ncia71w9zomm----<autogen-end>---- · icon=hz0pqm7ncia71w9zoml · xy=17,20 wh=40x40 · gear=Icon:type
  - Component `givegift_l`  · xy=1431,5 wh=150x44 · grp=n49 · gear=Disp:resources[礼赠月卡]  · ctrl: `type`[小月卡,大月卡]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=0,0 wh=150x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=81,21 wh=73x29
    - extGLoader `n1`  · data=gearIcon=1-ui://hz0pqm7ncia71w9zomm----<autogen-end>---- · icon=hz0pqm7ncia71w9zomm · xy=17,20 wh=40x40 · gear=Icon:type
  - Component `jl`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[精力相关]
    - Image `n6`  · xy=65,22 wh=126x24
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nh03s1w9zonm · xy=16,22 wh=40x40
    - Button `btnWeaponStore`  · xy=97,-6 wh=56x56  · ctrl: `button`[up,down]
      - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWeaponStore
  - Component `comyy`  · xy=1581,4 wh=150x44 · grp=n49 · gear=Disp:resources[bp兑换商店]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=-6,0 wh=40x40
  - Component `comjy`  · xy=1731,6 wh=150x44 · grp=n49 · gear=Disp:resources[bp兑换商店]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=75,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=-6,-1 wh=40x40
  - Component `zyj`  · xy=1281,6 wh=150x44 · grp=n49 · gear=Disp:resources[战意技洗练]  · ctrl: `cost`[显示,隐藏] `type`[隐身,陷坑,无敌护盾,穿透矛,禁锢箭,英魂附体,无畏冲锋,治愈]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nigbc1w9zorj · xy=5,5 wh=114x114 · gear=Icon:type
  - Component `n265`  · xy=1581,4 wh=150x44 · grp=n49 · gear=Disp:resources[步定乾坤活动]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=0,5 wh=36x34
  - Component `n266`  · xy=1581,3 wh=150x44 · grp=n49 · gear=Disp:resources[台湾限定商店1088]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - Image `n7`  · xy=0,5 wh=114x114
  - Component `shipGZ`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[战船部件改造]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nigbc1w9zorr · xy=5,5 wh=114x114 · gear=Disp:cost[显示]
  - Component `n284`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[士兵装备打造积分]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7nleeu1w9zorw · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `shipRageXL`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[战船图纸洗练]  · ctrl: `cost`[显示,隐藏] `type`[贯日刃,定军矢,战魂引,巨石,反伤盾,火箭,毒雾,加速盾]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `quantity`  · xy=76,22 wh=73x29 · gear=Disp:cost[显示]
    - extGLoader `icon`  · icon=hz0pqm7nh5ln1w9zos8 · xy=5,5 wh=114x114 · gear=Icon:type
  - Component `n287`  · xy=1281,4 wh=150x44 · grp=n49 · gear=Disp:resources[钓鱼鱼饵]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7niigj1w9zos7 · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `comRefine`  · xy=1281,3 wh=150x44 · grp=n49 · gear=Disp:resources[洗炼道具]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=hz0pqm7nigbc1w9zorq · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
  - Component `comJewelRaffle`  · xy=1431,4 wh=150x44 · grp=n49 · gear=Disp:resources[星石抽取]  · ctrl: `cost`[显示,隐藏]
    - Image `n6`  · xy=65,22 wh=126x24 · gear=Disp:cost[显示]
    - TextField `txtNum`  · text=9999 · xy=37,4 wh=52x34
    - extGLoader `n1`  · icon=8j9fnm87nfyb1sefwfo · xy=13,22 wh=44x46 · gear=Disp:cost[显示]
    - Button `btnAdd`  · xy=-19,4 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→labelTitlePanel
  - Component `GiftRes_2`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[特效抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok2 · xy=14,20 wh=40x40
  - Component `GiftRes_1`  · xy=1451,3 wh=150x44 · grp=n185 · gear=Disp:resources[特效抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok5 · xy=11,21 wh=40x40
  - Component `GiftRes_3`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[主城外观抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7niob61w9zok3 · xy=17,20 wh=40x40
  - Component `GiftRes_4`  · xy=1451,3 wh=150x44 · grp=n185 · gear=Disp:resources[主城外观抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nsx651w9zori · xy=19,20 wh=40x40
  - Component `GiftRes_5`  · xy=1281,3 wh=150x44 · grp=n185 · gear=Disp:resources[cg皮肤抽取]
    - Image `n6`  · xy=65,22 wh=126x24
    - Button `btnAdd`  · xy=-22,5 wh=154x44  · ctrl: `button`[up,down]
      - Image `n0`  · xy=124,8 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=34,22 wh=86x32
    - extGLoader `n1`  · icon=hz0pqm7nsx651w9zori · xy=19,20 wh=40x40
  - Group `n185`  · xy=1281,3 wh=0x0 · grp=n50
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→labelTitlePanel
  - Button `btbJuntuan`  · icon=hz0pqm7nmono39 · xy=1259,2 wh=120x45 · grp=groupZB · gear=Disp:resources[S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[盾兵虎符,弓兵兵符,骑兵兵符,军团虎符]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=65,23 wh=14x29 · gear=Color:enough,Text:State
    - Image `n7`  · xy=-4,8 wh=33x32 · gear=Disp:Type[盾兵虎符]
    - Image `n9`  · xy=-4,8 wh=33x32 · gear=Disp:Type[弓兵兵符]
    - Image `n11`  · xy=-4,8 wh=33x32 · gear=Disp:Type[骑兵兵符]
    - Image `n12`  · xy=0,7 wh=33x32 · gear=Disp:Type[军团虎符]
  - Button `btbBingFu`  · icon=hz0pqm7nmono39 · xy=1259,2 wh=120x45 · grp=groupZB · gear=Disp:resources[S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚] `Type`[盾兵虎符,弓兵兵符,骑兵兵符,军团虎符]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=65,23 wh=14x29 · gear=Color:enough,Text:State
    - Image `n7`  · xy=-4,8 wh=33x32 · gear=Disp:Type[盾兵虎符]
    - Image `n9`  · xy=-4,8 wh=33x32 · gear=Disp:Type[弓兵兵符]
    - Image `n11`  · xy=-4,8 wh=33x32 · gear=Disp:Type[骑兵兵符]
    - Image `n12`  · xy=0,7 wh=33x32 · gear=Disp:Type[军团虎符]
  - Button `btbZizhong`  · icon=hz0pqm7nmono39 · xy=1259,3 wh=120x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵],Disp2:showZizhong  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=8j9fnm87clac1sefwe1 · xy=18,24 wh=32x32 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `btbFood`  · icon=hz0pqm7nmono39 · xy=1379,2 wh=120x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7ncrib49 · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `btbLeftYbb`  · xy=1499,2 wh=121x45 · grp=groupZB · gear=Disp:resources[预备兵和粮草（征兵）,S4+征兵,仅显示预备兵],Disp2:Juntuan  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - TextField `quantity`  · data=text=4037----gearText=1,8-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
    - Image `n6`  · xy=5,9 wh=28x28
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→labelTitlePanel
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→labelTitlePanel
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→labelTitlePanel  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→labelTitlePanel  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Component `n248`  · xy=1259,27 wh=150x44 · grp=groupUnion · gear=Disp:resources[建造烽火台（征工令）]  · ctrl: `cost`[显示,隐藏]
    - Image `n5`  · xy=67,22 wh=114x24 · gear=Disp:cost[显示]
    - Image `n6`  · xy=20,21 wh=40x40 · gear=Disp:cost[显示]
    - TextField `quantity`  · text=1/3 · xy=107,22 wh=30x29 · gear=Disp:cost[显示]
  - Button `lmlc`  · xy=1259,26 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟资源] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=1-ui://hz0pqm7no6x8ipkfuu----<autogen-end>---- · icon=hz0pqm7no6x8ipkfuu · xy=18,22 wh=38x38 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=gearText=1,8-text_4037|none----<autogen-end>---- · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `lmmc`  · xy=1409,26 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源,建造烽火台（征工令）,建造烽火台眼]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7no6x8ipkfuv · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Button `lmtb`  · xy=1499,26 wh=120x44 · grp=groupUnion · gear=Disp:resources[仅联盟资源]  · ctrl: `enough`[资源充足,资源不足,资源增益] `type`[个人资源,联盟木材,联盟铜币] `bg`[有底,无底] `State`[标题界面,主界面,据城守坚]
    - Image `bgNumTitle`  · xy=0,11 wh=110x24 · gear=Disp:bg[有底]
    - extGLoader `loaderIcon`  · data=gearIcon=0,1,9-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7no6x8ipkf… · icon=hz0pqm7nwxwtlm8a0e · xy=18,22 wh=40x40 · gear=XY:State,Size:State,Icon:type
    - TextField `quantity`  · data=text=4037----gearText=1,2-text_4037|none----<autogen-end>---… · text=- · xy=35,22 wh=14x29 · gear=XY:State,Color:enough,Text:State
    - TextField `speed`  · xy=35,11 wh=0x0 · gear=Disp:State[主界面],Color:enough,FontSz:State
  - Group `groupUnion`  · xy=1259,26 wh=0x0 · rel→labelTitlePanel
  - Image `n74`  · xy=708,15 wh=170x24 · grp=n214
  - Button `btnContriTips`  · xy=834,0 wh=56x56 · grp=n214  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnContriTips
  - TextField `txtContriCnt`  · text=99999999 · xy=795,27 wh=99x34 · grp=n214
  - extGLoader `iconContri`  · icon=hz0pqm7nytlhlm89zr · xy=707,6 wh=40x40 · grp=n214
  - Graph `guide1`  · xy=708,5 wh=172x43 · grp=n214 · rel→btnContriTips
  - Group `n214`  · xy=707,0 wh=183x56 · grp=groupContri
  - ProgressBar `proDailyLimit`  · xy=1082,13 wh=149x26 · grp=groupContri
    - Graph `imgBlueBg`  · xy=0,0 wh=149x26 · rel→proDailyLimit
    - Graph `bar`  · xy=1,1 wh=74x24 · rel→proDailyLimit
  - TextField `n218`  · data=text=11234----<autogen-end>---- · xy=1079,26 wh=92x32 · grp=groupContri
  - TextField `txtDailyLimit`  · text=15000/15000 · xy=1156,26 wh=141x32 · grp=groupContri
  - Group `groupContri`  · xy=707,0 wh=524x56 · gear=Disp:resources[贡献商店] · rel→labelTitlePanel
  - extGLoader `n226`  · icon=25tg4wtvoczvipkfmx · xy=1255,61 wh=106x106 · grp=n223 · rel→n222
  - TextField `n222`  · data=text=11235----<autogen-end>---- · xy=1540,78 wh=246x32 · grp=n223
  - Group `n223`  · xy=1255,61 wh=285x106 · grp=groupSpStr
  - TextField `txtOwnCnt4`  · text=999999 · xy=1600,94 wh=69x32 · grp=groupSpStr
  - Group `groupSpStr`  · xy=1255,61 wh=345x106 · grp=groupSteel · gear=Disp:resources[武将装备-打造专武,武将装备专武强化]
  - Component `comStrStone`  · xy=1255,26 wh=193x44 · grp=groupSteel · gear=Disp:resources[武将装备-强化装备,武将装备-详情]
    - Image `n6`  · xy=-9,22 wh=200x24 · rel→n1
    - extGLoader `n1`  · icon=hz0pqm7nvvnv1w9zog9 · xy=-6,21 wh=40x40 · rel→n8
    - TextField `txtOwnCnt`  · text=9999999 · xy=160,22 wh=80x32
    - TextField `n8`  · data=text=8370----<autogen-end>---- · xy=4,22 wh=70x32 · rel→txtOwnCnt
    - Button `btnAdd`  · xy=41,2 wh=150x50  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,11 wh=20x20 · gear=Color:button · rel→btnAdd
  - Component `comChangeStone`  · xy=1468,26 wh=220x44 · grp=groupSteel · gear=Disp:resources[武将装备-详情]
    - Image `n6`  · xy=2,22 wh=211x24
    - extGLoader `n1`  · icon=hz0pqm7nwts21w9zogy · xy=11,21 wh=40x40
    - TextField `n8`  · data=text=8371----<autogen-end>---- · xy=33,22 wh=70x32
    - Button `btnAdd`  · xy=66,2 wh=150x50  · ctrl: `button`[up,down]
      - Image `n0`  · xy=122,11 wh=20x20 · gear=Color:button · rel→btnAdd
    - TextField `quantity`  · xy=190,22 wh=80x32
  - Group `groupSteel`  · xy=1255,26 wh=0x0 · rel→labelTitlePanel
  - Image `n177`  · xy=1117,25 wh=236x30 · grp=n162 · rel→n160
  - Image `n179`  · xy=1008,5 wh=40x40 · grp=n160 · rel→txtCeShu
  - TextField `txtCeShu`  · data=text=8581----<autogen-end>---- · xy=1138,25 wh=92x32 · grp=n160 · rel→txttxtCeShuNum
  - TextField `txttxtCeShuNum`  · data=text=3792----<autogen-end>---- · xy=1151,25 wh=13x32 · grp=n160 · rel→txtCeShuLine
  - TextField `txtCeShuLine`  · data=text=3221----<autogen-end>---- · xy=1159,25 wh=13x32 · grp=n160 · rel→txtCeShuLimit
  - TextField `txtCeShuLimit`  · data=text=5973----<autogen-end>---- · xy=1191,25 wh=26x32 · grp=n160
  - Group `n160`  · xy=1008,5 wh=183x40 · grp=n162
  - Button `btnCeShu`  · xy=1187,-3 wh=56x56 · grp=n162  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnCeShu
  - Group `n162`  · xy=999,-3 wh=244x56 · grp=groupCeShu
  - Image `n163`  · xy=1064,49 wh=348x146 · grp=groupTipsCeShu
  - Image `n164`  · xy=902,85 wh=322x1 · grp=groupTipsCeShu
  - TextField `n165`  · data=text=8426----<autogen-end>---- · xy=1064,70 wh=70x32 · grp=groupTipsCeShu
  - TextField `n166`  · data=text=8441----<autogen-end>---- · xy=1064,102 wh=324x29 · grp=groupTipsCeShu
  - Graph `n167`  · xy=897,120 wh=334x33 · grp=groupCdCeShu
  - TextField `n168`  · data=text=8582----<autogen-end>---- · xy=903,136 wh=224x29 · grp=groupCdCeShu
  - TextField `n169`  · text=01:00:00 · xy=1227,137 wh=76x29 · grp=groupCdCeShu
  - Group `groupCdCeShu`  · xy=897,120 wh=334x33 · grp=groupTipsCeShu
  - Graph `n171`  · xy=897,157 wh=334x33 · grp=groupTimeCountCeShu
  - TextField `n172`  · data=text=8583----<autogen-end>---- · xy=903,173 wh=232x29 · grp=groupTimeCountCeShu
  - TextField `n173`  · text=01:00:00 · xy=1227,173 wh=76x29 · grp=groupTimeCountCeShu
  - Group `groupTimeCountCeShu`  · xy=897,157 wh=334x33 · grp=groupTipsCeShu
  - Group `groupTipsCeShu`  · xy=890,49 wh=348x146 · grp=groupCeShu · gear=Disp:isShowCeShu[是]
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→labelTitlePanel
  - Image `n192`  · xy=1104,14 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,-2 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,25 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,6 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,3 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→labelTitlePanel
  - Image `n259`  · xy=904,14 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,25 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,3 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,3 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,3 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→labelTitlePanel
  - Image `n229`  · xy=1104,14 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,25 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,-2 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,6 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,4 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[赛季商店] · rel→labelTitlePanel
  - Image `n242`  · xy=1103,13 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,23 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,9 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,3 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,3 wh=172x44 · gear=Disp:resources[星石] · rel→labelTitlePanel
  - Image `n267`  · xy=1060,13 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,4 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,-2 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,8 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,-2 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→labelTitlePanel
- Graph `n168`  · xy=705,568 wh=531x35 · grp=groupZdbb
- Image `n161`  · xy=708,568 wh=34x34 · grp=groupZdbb · gear=Disp:AddSet[关,开]
- Image `n162`  · xy=708,568 wh=34x34 · grp=groupZdbb · gear=Disp:AddSet[关]
- Graph `effPoint2`  · xy=726,586 wh=0x0 · grp=groupZdbb
- TextField `n164`  · data=text=13849----<autogen-end>---- · xy=740,571 wh=124x29 · grp=groupZdbb
- TextField `n165`  · data=text=14132----<autogen-end>---- · xy=860,573 wh=288x26 · grp=groupZdbb
- Button `btnAutoSoldiers`  · title=关 · xy=1143,567 wh=90x36 · grp=groupZdbb  · ctrl: `button`[up,down] `文本显示`[显示,不显示]
  - Image `n0`  · xy=4,4 wh=82x28 · gear=Disp:button[down]
  - Image `n1`  · xy=4,4 wh=82x28 · gear=Disp:button[up]
  - extGLoader `icon`  · xy=4,4 wh=90x36 · rel→btnAutoSoldiers
  - TextField `title`  · data=text=8340----gearText=0-text_8340-text_8339----<autogen-end>… · text=关 · xy=30,19 wh=24x29 · gear=Disp:文本显示[显示],XY:button,Color:button,Text:button,FontSz:button
- Group `groupZdbb`  · xy=705,567 wh=531x36 · rel→
- Component `buj`  · xy=708,113 wh=530x84 · rel→n0  · ctrl: `Relation`[我,盟友] `S4+`[否,是] `Kind`[联盟补给点,同盟补给点]
  - Image `n0`  · xy=0,0 wh=530x84 · grp=n9 · gear=Size:S4+ · rel→buj
  - Component `comTouXiang`  · xy=44,8 wh=110x110 · grp=n9 · gear=XY:S4+  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comTouXiang
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comTouXiang
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comTouXiang
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=10775----<autogen-end>---- · xy=72,69 wh=119x29 · grp=n9 · gear=XY:S4+,Color:Relation
  - TextField `n5`  · data=text=12290----gearText=1-text_14110-text_12290----<autogen-e… · text=本日剩余补给数量 · xy=140,63 wh=144x29 · grp=n8 · gear=Text:Kind
  - TextField `txtSoldierCnt`  · xy=516,63 wh=123x29 · grp=n8
  - Button `btnDetail`  · xy=283,48 wh=34x34 · grp=n8 · gear=Disp:Kind[联盟补给点] · rel→n5  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=34x34 · rel→btnDetail
  - Group `n8`  · xy=140,48 wh=376x34 · grp=n9 · gear=XY:S4+
  - Graph `n10`  · xy=133,42 wh=388x3 · grp=n9 · gear=XY:S4+
  - TextField `n11`  · data=text=13544----<autogen-end>---- · xy=140,44 wh=84x29 · grp=n13
  - TextField `txtSpSolCnt`  · text=9999911111 · xy=422,29 wh=93x29 · grp=n13
  - Group `n13`  · xy=140,29 wh=375x29 · grp=n9 · gear=Disp:S4+[是]
  - TextField `n1`  · data=text=5068----<autogen-end>---- · xy=140,25 wh=64x29 · grp=n14
  - TextField `txtSolCnt`  · text=99999 · xy=461,11 wh=54x29 · grp=n14
  - Group `n14`  · xy=140,10 wh=375x29 · grp=n9 · gear=XY:S4+
  - Group `n9`  · xy=0,0 wh=530x118 · rel→buj
- List `listTroops`  → item: `ui://90ivlkwgaizds3m`  · xy=755,241 wh=461x300
- TextField `n173`  · text=军团容量： · xy=719,203 wh=70x32 · grp=n177
- TextField `txtJuntuan`  · data=text=3791----<autogen-end>---- · xy=833,203 wh=15x32 · grp=n177
- TextField `n175`  · data=text=3221----<autogen-end>---- · xy=848,204 wh=13x32 · grp=n177
- TextField `txtJuntuanLimit`  · data=text=3794----<autogen-end>---- · xy=861,203 wh=15x32 · grp=n177
- Group `n177`  · xy=719,203 wh=157x33

---

## LegionProgress  `9bjd2b`

- Image `n2`  · xy=0,0 wh=243x10 · grp=n4
- Image `n3`  · xy=1,0 wh=241x10 · grp=n4 · rel→
- Group `n4`  · xy=0,0 wh=243x10

---

## Main  `9bjd24`

ctrl: `OpenClose`[开,关] `Exchange`[隐藏,显示]
trans: `close` `open`
- Component `Main`  · xy=28,150 wh=250x270 · gear=Disp:OpenClose[开] · rel→  · ctrl: `CampState`[未激活,争夺中,免战期,有结果] `FightState`[大营占领分为0,大营占领分在增加,大营占领分在减少] `ResultState`[无结果,正常结果]
  - Image `bgTaskbar`  · xy=0,0 wh=250x270
  - TextField `n92`  · data=text=11685----<autogen-end>---- · xy=5,57 wh=84x29 · grp=n118
  - Image `n105`  · xy=9,75 wh=18x18 · grp=n118
  - Graph `n101`  · xy=5,71 wh=240x26 · grp=n118
  - TextField `txtSteleName`  · data=text=15101----<autogen-end>---- · xy=29,83 wh=184x26 · grp=n118
  - Group `n118`  · xy=5,42 wh=240x54 · grp=groupDetail · gear=Disp:CampState[未激活,争夺中,免战期],Disp2:FightState
  - Graph `n104`  · xy=5,214 wh=240x26 · grp=n121
  - TextField `txtTime`  · data=text=15114----<autogen-end>---- · xy=9,227 wh=117x26 · grp=n121
  - TextField `txtUseTime`  · xy=241,227 wh=70x26 · grp=n121
  - Group `n121`  · xy=5,214 wh=240x26 · grp=groupDetail · gear=Disp:CampState[争夺中],Disp2:FightState
  - ProgressBar `n132`  · xy=6,136 wh=239x11 · grp=n145
    - Image `n0`  · xy=0,0 wh=239x11 · rel→n132
    - Image `bar`  · xy=0,-1 wh=120x12
  - Graph `n133`  · xy=6,186 wh=240x26 · grp=n136
  - TextField `txtKind`  · data=text=15115----gearText=1,2-text_15113|text_15115----<autogen… · text=占领值增加速度 · xy=10,199 wh=112x26 · grp=n136 · gear=Text:FightState
  - TextField `txtAdd`  · data=text=4037----gearText=1-text_2969-text_4037----<autogen-end>… · text=- · xy=208,199 wh=13x26 · grp=n144 · gear=Text:FightState
  - TextField `txtSpeed`  · data=text=3796----<autogen-end>---- · xy=221,199 wh=13x26 · grp=n144
  - TextField `n11`  · data=text=15178----<autogen-end>---- · xy=240,199 wh=19x26 · grp=n144
  - Group `n144`  · xy=195,186 wh=45x26 · grp=n136
  - Group `n136`  · xy=6,186 wh=240x26 · grp=n145
  - Graph `n137`  · xy=6,154 wh=240x26 · grp=n140
  - TextField `txtState`  · data=text=15112----<autogen-end>---- · xy=10,167 wh=130x26 · grp=n140
  - TextField `txtPoint`  · xy=194,166 wh=41x26 · grp=n154
  - TextField `n63`  · data=text=3221----<autogen-end>---- · xy=205,167 wh=11x26 · grp=n154
  - TextField `txtWinPoint`  · xy=246,166 wh=41x26 · grp=n154
  - Group `n154`  · xy=153,153 wh=93x27 · grp=n140
  - Group `n140`  · xy=6,153 wh=240x27 · grp=n145
  - Group `n145`  · xy=6,136 wh=240x76 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少],Disp2:CampState
  - Graph `n162`  · xy=5,215 wh=240x26 · grp=n165
  - TextField `txtMianzhan`  · data=text=15265----<autogen-end>---- · xy=9,228 wh=130x26 · grp=n165
  - TextField `txtTruceTime`  · xy=241,228 wh=70x26 · grp=n165
  - Group `n165`  · xy=5,215 wh=240x26 · grp=groupDetail · gear=Disp:CampState[免战期]
  - Component `comTxt`  · xy=5,101 wh=240x130 · grp=groupDetail · gear=Disp:FightState[大营占领分为0,3],Size:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
    - Graph `n0`  · xy=0,0 wh=240x130 · rel→comTxt
    - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=当前峡谷未激活，主公所在联盟占领对应的城池且到达对应时间可激… · xy=0,0 wh=240x122 · gear=Text:txtKind
  - Component `comTxt2`  · xy=5,101 wh=240x110 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少,11],Disp2:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
    - Graph `n0`  · xy=0,0 wh=240x110 · rel→comTxt2
    - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=本轮峡谷争夺胜负已分，峡谷进入休整期，双方军团在此倒计时结束… · xy=0,0 wh=240x50 · gear=Text:txtKind
  - Graph `n166`  · xy=5,215 wh=240x26 · grp=n169
  - TextField `txtChangtong`  · data=text=15266----<autogen-end>---- · xy=9,228 wh=130x26 · grp=n169
  - TextField `txtPassTime`  · xy=241,228 wh=70x26 · grp=n169
  - Group `n169`  · xy=5,215 wh=240x26 · grp=groupDetail · gear=Disp:CampState[有结果]
  - TextField `n172`  · data=text=15268----<autogen-end>---- · xy=5,57 wh=124x29 · grp=n176
  - Image `n173`  · xy=9,75 wh=18x18 · grp=n176
  - Graph `n174`  · xy=5,71 wh=240x26 · grp=n176
  - TextField `txtWinUnion`  · data=text=2068----<autogen-end>---- · xy=29,84 wh=76x26 · grp=n176
  - Group `n176`  · xy=5,42 wh=240x54 · grp=groupDetail · gear=Disp2:CampState
  - Graph `n146`  · xy=5,241 wh=240x26 · grp=n149
  - TextField `txtShuoming`  · data=text=15120----<autogen-end>---- · xy=9,254 wh=94x26 · grp=n151
  - RichTextField `txtStateXiagu`  · data=text=15257----gearText=0,1,2,3-text_3638|text_15257|text_152… · text=未激活 · xy=98,241 wh=40x26 · grp=n151 · gear=Color:CampState,Text:CampState
  - Group `n151`  · xy=9,241 wh=147x26 · grp=n149
  - Group `n149`  · xy=5,241 wh=240x26 · grp=groupDetail
  - Graph `n183`  · xy=5,100 wh=240x26 · grp=n187
  - RichTextField `txtCampName`  · data=gearText=0,1,2,3-text_3638|none|text_15110|text_15111----<au… · text=未激活 · xy=9,100 wh=40x26 · grp=n186 · gear=Text:CampState
  - TextField `txtDaYing`  · data=text=15274----<autogen-end>---- · xy=85,113 wh=112x26 · grp=n186
  - Group `n186`  · xy=9,100 wh=188x26 · grp=n187
  - Group `n187`  · xy=5,100 wh=240x26 · grp=groupDetail · gear=Disp:CampState[争夺中],Disp2:FightState
  - Component `comTxt3`  · xy=5,101 wh=240x110 · grp=groupDetail · gear=Disp:FightState[大营占领分在增加,大营占领分在减少,11],Disp2:CampState  · ctrl: `txtKind`[未激活,可争夺,免战期,正常结果,同阵营结果,单边激活倒计时结束]
    - Graph `n0`  · xy=0,0 wh=240x110 · rel→comTxt3
    - TextField `txtEmpty`  · data=text=15254----gearText=0,1,2,3,4,8-text_15253|text_15254|tex… · text=每日16:00-19:00为峡谷争夺期，军团仅可在此时出击。… · xy=0,0 wh=240x98 · gear=Text:txtKind
  - Group `groupDetail`  · xy=5,42 wh=241x225
  - Button `btnTitle`  · data=title=15100----<autogen-end>---- · title=狭路相逢 · xy=3,4 wh=134x32  · ctrl: `button`[up,down,over,selectedOver] `State`[中立,我方,敌方]
    - Image `n1`  · xy=0,0 wh=134x32 · grp=groupTitle
    - extGLoader `bg`  · xy=0,0 wh=132x32 · grp=groupTitle
    - Image `icon`  · xy=21,16 wh=30x27 · grp=groupTitle
    - TextField `title`  · text=狭路相逢 · xy=38,1 wh=84x29 · grp=groupTitle
    - Group `groupTitle`  · xy=0,0 wh=134x32
- Button `btnArrow`  · xy=230,141 wh=58x58 · gear=XY:OpenClose · rel→btnRank  · ctrl: `button`[up,down]
  - Image `n6`  · xy=12,13 wh=32x32 · gear=Disp:button[up]
  - Image `n5`  · xy=23,19 wh=12x20 · gear=Disp:button[down]
  - Image `n4`  · xy=23,19 wh=12x20 · gear=Disp:button[up,2,3]
- Button `btnRank`  · icon=90ivlkwgqkwws3i · xy=32,146 wh=62x60 · gear=Disp:OpenClose[关] · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - extGLoader `icon`  · icon=90ivlkwgqkwws3i · xy=0,0 wh=62x60 · gear=Disp:button[up,down,over,selectedOver]
- Button `btnExchange`  · xy=168,139 wh=60x60 · gear=Disp:Exchange[显示],Disp2:OpenClose · rel→Main  · ctrl: `button`[up,down]
  - Image `n0`  · xy=7,7 wh=46x46 · rel→btnExchange

---

## ProgressBar_enemies  `9bjd6`

- Image `n0`  · xy=0,0 wh=86x64
- Image `bar`  · xy=0,0 wh=86x64

---

## ProgressBar_friend  `9bjd7`

- Image `n0`  · xy=0,0 wh=86x64
- Image `bar`  · xy=0,0 wh=86x64

---

## ProgressBar_mine  `9bjd5`

- Image `n0`  · xy=0,0 wh=86x64 · rel→
- Image `bar_v`  · xy=0,0 wh=86x64

---

## ProgressBarJuntuan  `lx4gs3j`

- Image `n0`  · xy=0,0 wh=255x10 · rel→
- Image `bar`  · xy=0,-1 wh=255x12

---

## ProgressControl  `9bjd25`

ctrl: `ControlState`[我方阵营尝试控制,敌方阵营尝试控制,友方阵营尝试控制,我方阵营已控制,敌方阵营已控制,友方阵营已控制] `single`[两个联盟以上,一个联盟]
- Image `n29`  · xy=-33,-145 wh=72x70 · gear=Disp:ControlState[友方阵营尝试控制,友方阵营已控制]
- Image `n28`  · xy=-33,-145 wh=72x70 · gear=Disp:ControlState[敌方阵营尝试控制,敌方阵营已控制]
- Image `n30`  · xy=-33,-145 wh=72x70 · gear=Disp:ControlState[我方阵营尝试控制,敌方阵营尝试控制,友方阵营尝试控制]
- Image `n27`  · xy=-33,-145 wh=72x70 · gear=Disp:ControlState[我方阵营已控制]
- TextField `txtControl`  · xy=3,-114 wh=47x34 · gear=Disp:ControlState[我方阵营已控制,敌方阵营已控制,友方阵营已控制],Color:ControlState
- ProgressBar `n31`  · xy=-41,-132 wh=86x64 · gear=Disp:ControlState[友方阵营尝试控制,友方阵营已控制]
  - Image `n0`  · xy=0,0 wh=86x64
  - Image `bar`  · xy=0,0 wh=86x64
- ProgressBar `n21`  · xy=-41,-132 wh=86x64 · gear=Disp:ControlState[敌方阵营尝试控制,敌方阵营已控制]
  - Image `n0`  · xy=0,0 wh=86x64
  - Image `bar`  · xy=0,0 wh=86x64
- ProgressBar `n22`  · xy=-41,-132 wh=86x64 · gear=Disp:ControlState[我方阵营尝试控制,我方阵营已控制]
  - Image `n0`  · xy=0,0 wh=86x64 · rel→n22
  - Image `bar_v`  · xy=0,0 wh=86x64
- Component `txtUnion1`  · xy=-108,-70 wh=98x35 · gear=XY:single  · ctrl: `relation`[敌方,我方,友方] `single`[两个盟,一个盟]
  - Image `n33`  · xy=-10,3 wh=119x28 · gear=Disp:relation[我方],Disp2:single
  - Image `n31`  · xy=-10,3 wh=119x28 · gear=Disp:single[一个盟],Disp2:relation
  - Image `n32`  · xy=-10,3 wh=119x28 · gear=Disp:relation[友方],Disp2:single
  - Image `n27`  · xy=-36,3 wh=140x28 · gear=Disp:relation[友方],Disp2:single
  - Image `n26`  · xy=-36,3 wh=140x28 · gear=Disp:relation[我方],Disp2:single
  - Image `n25`  · xy=-36,3 wh=140x28 · gear=Disp:relation[敌方],Disp2:single
  - TextField `txtUnion1`  · xy=81,18 wh=40x32 · gear=Color:relation
  - TextField `txtNum1`  · xy=42,16 wh=41x32 · gear=Color:relation
  - Image `n28`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[敌方]
  - Image `n29`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[我方]
  - Image `n30`  · xy=-1,6 wh=20x22 · grp=n34 · gear=Disp:relation[友方]
  - Group `n34`  · xy=-1,6 wh=20x22
- Component `txtUnion2`  · xy=7,-70 wh=103x34 · gear=Disp:single[两个联盟以上]  · ctrl: `relation`[敌方,我方,友方]
  - Image `n29`  · xy=-3,3 wh=140x28 · gear=Disp:relation[友方]
  - Image `n28`  · xy=-3,3 wh=140x28 · gear=Disp:relation[敌方]
  - Image `n27`  · xy=-3,3 wh=140x28 · gear=Disp:relation[我方]
  - TextField `txtUnion2`  · xy=19,18 wh=40x32 · gear=Color:relation
  - TextField `txtNum2`  · xy=57,16 wh=41x32 · gear=Color:relation
  - Image `n30`  · xy=83,6 wh=20x22 · gear=Disp:relation[友方]
  - Image `n31`  · xy=83,6 wh=20x22 · gear=Disp:relation[敌方]
  - Image `n32`  · xy=83,6 wh=20x22 · gear=Disp:relation[我方]
- Image `n32`  · xy=-14,-127 wh=32x30 · gear=Disp:ControlState[我方阵营尝试控制,敌方阵营尝试控制,友方阵营尝试控制]
- Image `n12`  · xy=3,-163 wh=220x24 · grp=n14 · rel→n13
- TextField `n13`  · data=gearText=3,0,1,2,5-text_11683|text_11683|none|none|none-text… · text=天枢台争夺中 · xy=3,-163 wh=124x29 · grp=n14 · gear=Color:ControlState,Text:ControlState
- Group `n14`  · xy=-135,-177 wh=276x29

---

## RankPointDetail  `9bjd26`

ctrl: `RankInfo`[否,是] `Page`[详情,排行] `relation`[敌方,我方,友方,中立] `open`[开启前,开启后] `timeHide`[不隐藏,隐藏]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `mask`  · xy=1278,358 wh=590x720 · rel→
- TextField `labelTitle`  · xy=721,67 wh=148x49 · grp=groupName
- Button `btnGuide`  · data=title=8886----<autogen-end>---- · title=玩法攻略 · xy=1129,45 wh=118x34 · grp=groupName  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,-1 wh=118x40 · gear=Disp:button[] · rel→btnGuide
  - TextField `title`  · text=玩法攻略 · xy=4,3 wh=111x27 · rel→btnGuide
- Image `imgTitle`  · xy=719,90 wh=535x6 · grp=groupName
- Group `groupName`  · xy=719,42 wh=535x50 · rel→
- Button `btnDetail`  · data=title=1581----<autogen-end>---- · title=详情 · xy=717,97 wh=262x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=262x42 · gear=Disp:button[up] · rel→btnDetail
  - Image `n0`  · xy=0,-1 wh=262x42 · gear=Disp:button[down,2,3] · rel→btnDetail
  - TextField `title`  · text=详情 · xy=117,4 wh=26x32 · gear=Color:button · rel→btnDetail
  - Component `comRedPoint`  · xy=257,5 wh=0x0 · rel→btnDetail
- Button `btnHarm`  · data=title=2007----<autogen-end>---- · title=排名 · xy=984,97 wh=261x42 · grp=groupTab  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=261x42 · gear=Disp:button[up] · rel→btnHarm
  - Image `n0`  · xy=0,-1 wh=261x42 · gear=Disp:button[down,2,3] · rel→btnHarm
  - TextField `title`  · text=排名 · xy=106,4 wh=48x32 · gear=Color:button · rel→btnHarm
  - Component `comRedPoint`  · xy=256,5 wh=0x0 · rel→btnHarm
- Group `groupTab`  · xy=717,97 wh=528x42 · grp=groupMain
- TextField `n487`  · data=text=9132----<autogen-end>---- · xy=717,156 wh=100x34 · grp=groupTarget
- Image `n598`  · xy=718,168 wh=527x1 · grp=groupTarget
- Graph `n489`  · xy=717,174 wh=529x35 · grp=groupTarget1
- Image `n488`  · xy=732,192 wh=18x18 · grp=groupTarget1
- TextField `txtTarget1`  · data=text=11686----<autogen-end>---- · xy=746,177 wh=104x29 · grp=groupTarget1
- Group `groupTarget1`  · xy=717,174 wh=529x35 · grp=groupT
- Group `groupT`  · xy=717,174 wh=529x35 · grp=groupTarget
- Group `groupTarget`  · xy=717,139 wh=529x70 · grp=groupDetail · gear=Disp:Page[详情]
- TextField `n530`  · data=text=15053----<autogen-end>---- · xy=717,204 wh=100x34 · grp=groupInfo
- Image `n599`  · xy=719,239 wh=527x1 · grp=groupInfo
- Graph `n532`  · xy=717,244 wh=529x35 · grp=groupInfo1
- TextField `n531`  · data=text=11690----<autogen-end>---- · xy=726,262 wh=144x29 · grp=groupInfo1
- TextField `txtPoint`  · data=text=11681----<autogen-end>---- · xy=1239,262 wh=92x29 · grp=groupInfo1
- Group `groupInfo1`  · xy=717,244 wh=529x35 · grp=groupInfoAll
- Graph `n548`  · xy=717,283 wh=529x35 · grp=groupActTime
- TextField `txtActTime`  · data=text=11691----gearText=1-text_9238-text_11691----<autogen-en… · text=开始倒计时： · xy=726,286 wh=104x29 · grp=groupActTime · gear=Text:open
- TextField `txtActTimeCnt`  · xy=1239,286 wh=78x29 · grp=groupActTime
- Group `groupActTime`  · xy=717,283 wh=529x35 · grp=groupInfoAll
- Group `groupInfoAll`  · xy=717,244 wh=529x74 · grp=groupInfo
- Group `groupInfo`  · xy=717,204 wh=529x114 · grp=groupDetail · gear=Disp:Page[详情],Disp2:timeHide
- TextField `n552`  · text=当前天枢台归属  · xy=898,600 wh=172x66 · grp=groupStele
- Image `n595`  · xy=1061,614 wh=188x8 · grp=groupStele
- Image `n596`  · xy=720,614 wh=188x8 · grp=groupStele
- TextField `txtUnionName`  · xy=893,632 wh=183x34 · grp=groupStele · gear=Disp:relation[敌方,我方,友方],Color:relation
- TextField `n555`  · data=text=11693----<autogen-end>---- · xy=937,636 wh=97x34 · grp=groupStele · gear=Disp:relation[中立],Color:relation
- Group `groupStele`  · xy=720,600 wh=529x70 · grp=groupDetail · gear=Disp:Page[详情]
- List `n603`  · xy=717,322 wh=535x392 · grp=groupDetail
- Group `groupDetail`  · xy=717,139 wh=535x575 · grp=groupMain · gear=Disp:Page[详情]
- Graph `n442`  · xy=717,139 wh=528x34 · grp=groupTitle
- TextField `n443`  · data=text=2007----<autogen-end>---- · xy=793,156 wh=44x29 · grp=groupTitle
- TextField `n475`  · data=text=1050----<autogen-end>---- · xy=920,156 wh=44x29 · grp=groupTitle
- TextField `n519`  · data=text=2455----gearText=1-text_6521-text_2455----<autogen-end>… · text=成员 · xy=1080,156 wh=24x29 · grp=groupTitle · gear=Text:Page
- TextField `n593`  · data=text=8463----<autogen-end>---- · xy=1196,157 wh=44x29 · grp=groupTitle
- Group `groupTitle`  · xy=717,139 wh=528x34 · grp=groupRank · gear=Disp:RankInfo[是]
- Component `comList`  · xy=717,173 wh=531x479 · grp=groupRank · gear=Disp:RankInfo[是] · rel→  · ctrl: `Join`[参与,未参与]
  - Graph `mask`  · xy=0,0 wh=531x479 · rel→comList
  - List `listRank`  → item: `ui://90ivlkwg9bjdc`  · xy=0,0 wh=527x380 · gear=Size:Join · rel→comList
  - Component `n185`  · xy=0,388 wh=528x82 · gear=Disp:Join[参与] · rel→comList  · ctrl: `RankIcon`[第一名,第二名,第三名,第四名+] `IfMe`[否,是]
    - Image `n201`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[是]
    - Image `n177`  · xy=-1,0 wh=528x82 · gear=Disp:IfMe[否]
    - Graph `effPointBg`  · xy=76,43 wh=0x0
    - Image `n186`  · xy=49,14 wh=56x56 · gear=Disp:RankIcon[第三名]
    - Image `n187`  · xy=48,14 wh=56x56 · gear=Disp:RankIcon[第二名]
    - Image `n188`  · xy=48,15 wh=56x56 · gear=Disp:RankIcon[第一名]
    - TextField `txtRank`  · xy=76,44 wh=28x34 · gear=Color:RankIcon
    - Graph `effPoint`  · xy=76,43 wh=0x0
    - TextField `txtName`  · xy=207,40 wh=160x29 · gear=Color:IfMe
    - TextField `txtNum`  · xy=363,44 wh=24x29
    - TextField `txtProgress`  · xy=481,44 wh=38x29
- Group `groupRank`  · xy=717,139 wh=531x513 · grp=groupMain · gear=Disp:Page[排行,3]
- Group `groupMain`  · xy=717,97 wh=535x617 · rel→
- Component `comWarn`  · xy=986,363 wh=316x229 · grp=groupWarn  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,112 wh=200x184 · gear=Disp:bg[白底] · rel→comWarn
  - Image `n7`  · xy=158,114 wh=388x388 · gear=Color:bg · rel→comWarn
  - Image `n6`  · xy=158,114 wh=210x210 · gear=Color:bg · rel→comWarn
  - Image `n10`  · xy=158,114 wh=388x388 · rel→comWarn
- Image `n479`  · xy=866,428 wh=244x38 · grp=groupWarn
- TextField `labelNoUnion`  · data=text=7336----<autogen-end>---- · xy=988,447 wh=148x34 · grp=groupWarn
- Group `groupWarn`  · xy=828,248 wh=316x229 · gear=Disp:RankInfo[否],Disp2:Page · rel→

---

## Settlement  `9bjd27`

ctrl: `result`[胜利,失败]
trans: `in`
- Image `n70`  · xy=-170,29 wh=1618x720 · grp=n35 · gear=Disp:result[胜利,17]
- Image `n69`  · xy=-170,29 wh=1618x720 · grp=n35 · gear=Disp:result[失败,18]
- Graph `effPoint1`  · data=uiEffect=12273 · xy=640,316 wh=0x0 · grp=n35 · gear=Disp:result[胜利,17] · rel→
- Graph `effPoint2`  · data=uiEffect=1227301 · xy=640,274 wh=0x0 · grp=n35 · gear=Disp:result[失败,18] · rel→
- TextField `n95`  · data=gearText=1,0-none|none----<autogen-end>---- · text=我方已成功占领天枢台名称 · xy=920,217 wh=340x39 · grp=n35 · gear=Color:result,Text:result
- Image `n31`  · xy=748,246 wh=450x13 · grp=n35 · gear=Disp:result[失败]
- Graph `n33`  · xy=923,255 wh=438x28 · grp=groupBoss
- TextField `n2`  · data=text=11684----<autogen-end>---- · xy=705,239 wh=136x32 · grp=groupBoss · gear=Color:result
- TextField `txtSteleName`  · xy=1140,271 wh=114x32 · grp=groupBoss · gear=Color:result
- Group `groupBoss`  · xy=704,239 wh=438x32 · grp=groupInfo
- Graph `n34`  · xy=923,285 wh=438x28 · grp=groupTime
- TextField `n3`  · data=text=11694----<autogen-end>---- · xy=705,269 wh=114x32 · grp=groupTime
- TextField `txtTime`  · xy=1140,301 wh=136x32 · grp=groupTime
- Group `groupTime`  · xy=704,269 wh=438x32 · grp=groupInfo · gear=Disp:result[胜利]
- Group `groupInfo`  · xy=704,239 wh=438x62 · grp=n35
- TextField `n32`  · data=text=11662----<autogen-end>---- · xy=342,487 wh=316x34 · grp=n35 · gear=Disp:result[失败]
- Group `n35`  · xy=-170,29 wh=1620x520 · rel→
- Button `btnLeft`  · xy=3,423 wh=42x62 · grp=n78  · ctrl: `button`[up,down,disable]
  - Image `n4`  · xy=6,10 wh=30x42 · gear=Look:button · rel→btnLeft
- Button `btnRight`  · xy=1236,413 wh=42x62 · grp=n78  · ctrl: `button`[up,down,disable]
  - Image `n4`  · xy=6,10 wh=30x42 · gear=Look:button · rel→btnRight
- Button `btnClose`  · xy=1208,279 wh=50x50 · grp=n78  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- Image `n72`  · data=src=ui/activity/img_shengbei_sb.png----<autogen-end>---- · xy=97,437 wh=108x286 · grp=n78 · gear=Disp:result[失败]
- Image `n73`  · data=src=ui/activity/img_shengbei_cg.png----<autogen-end>---- · xy=97,437 wh=108x286 · grp=n78 · gear=Disp:result[胜利]
- Group `n78`  · xy=3,279 wh=1275x301 · rel→

---

## SettlementJuntuan  `hzngs3n`

ctrl: `result`[胜利,失败] `Point`[是,否]
- Graph `rangeMask`  · xy=-1,177 wh=1282x327 · rel→n70
- Image `n70`  · xy=-168,-17 wh=1618x720 · grp=n35 · gear=Disp:result[胜利,17]
- Image `n33`  · xy=488,205 wh=505x40 · grp=n35
- Image `n69`  · xy=-168,-17 wh=1618x720 · grp=n35 · gear=Disp:result[失败,18]
- TextField `n90`  · data=text=9114----<autogen-end>---- · xy=640,591 wh=158x32 · grp=n35
- TextField `n930`  · data=text=1763----gearText=1,0-text_1763|text_1763----<autogen-en… · text=我方 · xy=618,223 wh=52x34 · grp=n104 · gear=Color:result,Text:result
- TextField `txtDaying`  · xy=706,223 wh=124x34 · grp=n104 · gear=Color:result
- TextField `txtShibai`  · data=text=15309----gearText=1-text_15310-text_15309----<autogen-e… · text=占领分已满 · xy=830,223 wh=100x34 · grp=n104 · gear=Color:result,Text:result
- Group `n104`  · xy=592,206 wh=300x34 · grp=n35 · rel→n91
- Image `n83`  · xy=296,256 wh=48x180 · grp=n35
- TextField `n89`  · data=text=15100----<autogen-end>---- · xy=304,266 wh=31x160 · grp=n35
- Image `n107`  · data=src=ui/activity/img_shengbei_cg.png----<autogen-end>---- · xy=186,164 wh=108x286 · grp=n35 · gear=Disp:result[胜利]
- Image `n108`  · data=src=ui/activity/img_shengbei_sb.png----<autogen-end>---- · xy=186,164 wh=108x286 · grp=n35 · gear=Disp:result[失败]
- Graph `CloseBg`  · xy=-101,-53 wh=1292x755 · grp=n35
- Image `n110`  · xy=635,244 wh=210x210 · grp=n115
- TextField `n112`  · data=text=15340----<autogen-end>---- · xy=547,333 wh=388x34 · grp=n115 · gear=Disp:result[失败]
- Image `n91`  · xy=487,205 wh=505x40 · grp=n115
- Graph `n109`  · xy=489,207 wh=502x268 · grp=n115
- Group `n115`  · xy=487,205 wh=505x270 · grp=n96 · gear=Disp:result[失败]
- Group `n96`  · xy=487,205 wh=505x270 · grp=n117 · gear=Disp:result[失败]
- Component `comJIfen`  · xy=401,244 wh=339x232 · grp=n101 · gear=Disp:Point[是]  · ctrl: `type`[阵营积分,获得奖励]
  - Image `n38`  · xy=0,0 wh=339x218 · grp=groupWeather
  - Image `n6`  · xy=0,0 wh=339x218 · grp=groupWeather
  - Image `n36`  · xy=135,13 wh=64x68 · grp=groupWeather
  - Image `n37`  · xy=167,118 wh=118x4 · grp=groupWeather
  - TextField `n9`  · data=text=2734----<autogen-end>---- · xy=167,103 wh=92x32 · grp=groupWeather
  - List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=9,131 wh=460x107 · grp=groupWeather
  - Image `n39`  · xy=139,29 wh=55x36 · grp=groupWeather
  - Group `groupWeather`  · xy=0,0 wh=470x238 · gear=Disp:type[获得奖励] · rel→comJIfen
  - Image `n11`  · xy=89,1 wh=156x230 · grp=groupAuction
  - Image `n18`  · xy=136,22 wh=64x68 · grp=groupAuction
  - Image `n12`  · xy=168,127 wh=118x4 · grp=groupAuction
  - TextField `n13`  · data=text=10701----<autogen-end>---- · xy=168,112 wh=92x32 · grp=groupAuction
  - Image `n35`  · xy=146,29 wh=44x48 · grp=groupAuction
  - TextField `n32`  · data=text=2969----<autogen-end>---- · xy=129,157 wh=15x32 · grp=n33
  - TextField `txtAddPoint`  · text=1234567 · xy=175,157 wh=78x32 · grp=n33
  - Group `n33`  · xy=121,141 wh=93x32 · grp=groupAuction · rel→comJIfen
  - Group `groupAuction`  · xy=89,1 wh=156x230 · gear=Disp:type[阵营积分]
- Component `comReward`  · xy=652,247 wh=339x232 · grp=n101 · gear=XY:Point  · ctrl: `type`[阵营积分,获得奖励]
  - Image `n38`  · xy=0,0 wh=339x218 · grp=groupWeather
  - Image `n6`  · xy=0,0 wh=339x218 · grp=groupWeather
  - Image `n36`  · xy=135,13 wh=64x68 · grp=groupWeather
  - Image `n37`  · xy=167,118 wh=118x4 · grp=groupWeather
  - TextField `n9`  · data=text=2734----<autogen-end>---- · xy=167,103 wh=92x32 · grp=groupWeather
  - List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=9,131 wh=460x107 · grp=groupWeather
  - Image `n39`  · xy=139,29 wh=55x36 · grp=groupWeather
  - Group `groupWeather`  · xy=0,0 wh=470x238 · gear=Disp:type[获得奖励] · rel→comReward
  - Image `n11`  · xy=89,1 wh=156x230 · grp=groupAuction
  - Image `n18`  · xy=136,22 wh=64x68 · grp=groupAuction
  - Image `n12`  · xy=168,127 wh=118x4 · grp=groupAuction
  - TextField `n13`  · data=text=10701----<autogen-end>---- · xy=168,112 wh=92x32 · grp=groupAuction
  - Image `n35`  · xy=146,29 wh=44x48 · grp=groupAuction
  - TextField `n32`  · data=text=2969----<autogen-end>---- · xy=129,157 wh=15x32 · grp=n33
  - TextField `txtAddPoint`  · text=1234567 · xy=175,157 wh=78x32 · grp=n33
  - Group `n33`  · xy=121,141 wh=93x32 · grp=groupAuction · rel→comReward
  - Group `groupAuction`  · xy=89,1 wh=156x230 · gear=Disp:type[阵营积分]
- Group `n101`  · xy=401,244 wh=590x235 · grp=n117 · gear=Disp:result[胜利]
- Group `n117`  · xy=401,205 wh=591x274 · grp=n35
- Group `n35`  · xy=-168,-53 wh=1618x756

---

## SteleDetails  `9bjd28`

trans: `in`
- Label `comBg`  · data=title=9877----<autogen-end>---- · title=天枢台详情 · xy=-185,-75 wh=1280x720 · rel→
  - Image `n3`  · xy=-160,-120 wh=1600x960 · rel→comBg
  - Image `bg1`  · xy=-160,-461 wh=1600x958 · rel→comBg
  - TextField `title`  · text=天枢台详情 · xy=422,67 wh=436x46 · rel→comBg
  - Image `n1`  · xy=153,114 wh=974x6
  - Button `close`  · xy=1067,59 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
- List `n403`  → item: `ui://90ivlkwg9bjd8`  · xy=41,63 wh=827x451 · rel→

---

## StelePopup  `9bjd29`

ctrl: `state`[免战中,争夺中] `Point`[不得分,得分]
trans: `in`
- Graph `imgBg`  · xy=0,0 wh=1600x960 · rel→
- Image `n28`  · xy=763,506 wh=1066x529 · grp=groupTitle
- Graph `effBg`  · xy=818,378 wh=0x0 · grp=groupTitle
- Image `n2`  · data=src=ui/activity/txt_xlxf.png----<autogen-end>---- · xy=860,290 wh=507x171 · grp=groupTitle
- Button `btnClose`  · xy=1160,218 wh=50x50 · grp=groupTitle  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- Button `btnGameplay`  · xy=1143,586 wh=85x82 · grp=groupTitle  · ctrl: `button`[up]
  - Image `n3`  · xy=2,-4 wh=80x80
  - Image `n4`  · xy=0,61 wh=85x21
  - TextField `n5`  · text=玩法介绍 · xy=3,57 wh=24x29
- Button `btnSteleList`  · title=峡谷状态详情 · xy=659,684 wh=294x68 · grp=groupTitle  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=294x68 · gear=Disp:Button[disable] · rel→btnSteleList
  - Image `btn_yellow_00`  · xy=0,0 wh=294x68 · gear=Disp:Button[up,down] · rel→btnSteleList
  - TextField `title`  · text=峡谷状态详情 · xy=147,34 wh=264x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=281,12 wh=0x0 · rel→btnSteleList
- Image `n52`  · xy=616,629 wh=324x42 · grp=groupTitle
- TextField `n50`  · data=text=15258----gearText=0,1-text_15258|text_15257----<autogen… · text=封锁期 · xy=718,639 wh=52x34 · grp=n57 · gear=Text:state
- TextField `n53`  · text=00:00:00 · xy=799,639 wh=93x34 · grp=n57
- Group `n57`  · xy=718,639 wh=174x34 · grp=groupTitle
- Image `n51`  · xy=704,371 wh=459x32 · grp=groupTitle
- TextField `n3`  · xy=912,372 wh=432x29 · grp=groupTitle
- Image `n59`  · xy=525,776 wh=519x27 · grp=n60
- TextField `n58`  · data=gearText=0,1-none|none----<autogen-end>---- · text=今日狭路相逢胜利仅获得宝箱奖励 · xy=657,774 wh=268x32 · grp=n60 · gear=Text:Point · rel→
- Group `n60`  · xy=525,774 wh=519x32 · grp=groupTitle · rel→n28
- Group `groupTitle`  · xy=230,204 wh=1066x601 · rel→

---

## TimeCounter  `9bjd2a`

- Image `n5`  · xy=-161,-18 wh=322x37
- TextField `n0`  · data=text=14383----<autogen-end>---- · xy=-11,-17 wh=130x34
- TextField `Counter`  · text=HH:MM:SS · xy=-119,-17 wh=111x34

---

