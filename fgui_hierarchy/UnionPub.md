# UnionPub  `csytggts`

## Assets

- **Atlas**: ``
- **Image**: `bg_djs`, `bg_js`, `bg_jssl`, `bg_list_00`, `bg_list_01`, `bg_list_02`, `bg_lmsd`, `bg_reward_title01`, `bg_reward_title02`, `bg_reward_title03`, `bg_time`, `btn_jiangli_01`, `btn_jiangli_02`, `btn_jiasu`, `btn_jieshi`, `btn_quxiao`, `icon_djs`, `icon_jiangli_gl_00`, `icon_jiu`, `icon_jl`, `img_di_`, `img_di1`, `img_green_`, `img_jd_0`, `img_jd_1`, `img_jd_2`, `img_tip_00`, `img_tip_01`, `img_tip_02`, `img_tip_03`, `img_tip_04`, `img_yellow_`, `img_yingzhang`, `tab_xuanzhong`

---

## Button1  `bv7q1c`

ctrl: `Button`[up,down]
- Image `btn_yellow_00`  · xy=0,0 wh=230x60 · gear=Disp:Button[up,down] · rel→
- TextField `title`  · xy=118,28 wh=208x46 · gear=Disp:Button[up,down,2],Color:Button · rel→btn_yellow_00
- Image `n8`  · xy=0,0 wh=34x60
- TextField `n9`  · data=text=12084----<autogen-end>---- · xy=3,-1 wh=29x57

---

## Button2  `bv7q1e`

ctrl: `Button`[up,down]
- Image `btn_yellow_00`  · xy=0,0 wh=230x60 · gear=Disp:Button[up,down] · rel→
- TextField `title`  · xy=118,28 wh=208x46 · gear=Disp:Button[up,down,2],Color:Button · rel→btn_yellow_00

---

## ButtonProbability  `lyu7h`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=50x50 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=50x50 · gear=Disp:button[down,selectedOver] · rel→
- TextField `title`  · data=text=5213----<autogen-end>---- · xy=59,8 wh=100x34 · rel→n1

---

## ButtonTab  `fllb27`

ctrl: `button`[收起,展开]
- Image `n2`  · xy=0,0 wh=274x42 · gear=Disp:button[收起,展开] · rel→
- TextField `title`  · text=@标题 · xy=1,-1 wh=244x44 · gear=Disp:button[收起,展开],Color:button · rel→
- Image `icon_01`  · xy=245,16 wh=16x9 · gear=Disp:button[展开]
- Image `icon_02`  · xy=245,16 wh=16x9 · gear=Disp:button[收起]

---

## Cancel  `bv7q1f`

ctrl: `button`[up,down]
- Image `n0`  · xy=33,12 wh=36x80 · rel→
- TextField `title`  · data=text=1003----<autogen-end>---- · xy=34,12 wh=35x78 · gear=Disp:button[up,down]

---

## ChooseNotice  `oycta`

ctrl: `button`[up,down]
- Image `n0`  · xy=10,11 wh=40x40 · rel→
- Image `n2`  · xy=13,13 wh=42x30 · gear=Disp:button[down,3] · rel→

---

## CityList  `ho1z22`

- Label `bg`  · data=title=8932----<autogen-end>---- · title=酒肆城池 · xy=-85,-80 wh=1280x720 · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→bg
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→bg
  - TextField `title`  · text=酒肆城池 · xy=607,62 wh=64x42 · rel→bg
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→bg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→bg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→bg
- List `CityList`  → item: `ui://csytggts6pxu1h`  · xy=138,74 wh=842x440 · grp=groupNoInfo
- Image `tips_tishi`  · xy=282,35 wh=558x33 · grp=groupNoInfo
- TextField `labelTips`  · data=text=8111----<autogen-end>---- · xy=562,52 wh=400x32 · grp=groupNoInfo
- TextField `Tips`  · data=text=8933----<autogen-end>---- · xy=543,549 wh=444x32 · grp=groupNoInfo
- Group `groupNoInfo`  · xy=138,35 wh=842x530 · rel→

---

## ComCityPubItem  `6pxu1h`

- Image `n171`  · xy=0,0 wh=274x154
- Image `n173`  · xy=10,13 wh=21x20
- TextField `txtName`  · data=text=2115----<autogen-end>---- · xy=11,66 wh=68x44
- TextField `txtLevel`  · data=text=3801----<autogen-end>---- · xy=11,24 wh=24x32
- Image `n167`  · xy=86,117 wh=14x21
- TextField `n168`  · data=text=12086----<autogen-end>---- · xy=92,24 wh=70x32 · rel→txtLevel
- RichTextField `txtLocation`  · text=司隶(9999,9999) · xy=264,126 wh=137x32
- TextField `txtPub`  · xy=185,65 wh=70x70

---

## ComCityPubItem1  `nd6t26`

ctrl: `c1`[已占领,未占领]
- Image `n176`  · xy=0,0 wh=274x154
- Image `n177`  · xy=10,13 wh=21x20
- Image `n167`  · xy=86,118 wh=14x21 · rel→txtLocation
- TextField `n168`  · data=text=12086----<autogen-end>---- · xy=36,67 wh=86x40 · rel→txtLevel
- TextField `txtLevel`  · data=text=3801----<autogen-end>---- · xy=11,67 wh=24x32
- RichTextField `txtLocation`  · xy=264,126 wh=159x32
- TextField `txtPub`  · data=text=12087----<autogen-end>---- · xy=185,84 wh=124x34 · gear=Disp:c1[已占领]
- TextField `txtName`  · data=text=1380----<autogen-end>---- · xy=185,55 wh=124x36 · gear=XY:c1

---

## ComDetail  `h6in21`

- TextField `n25`  · text=【王侯将相】现已开启。  · xy=0,1 wh=1006x34

---

## ComHeroCard  `h6in20`

- Component `n0`  · xy=-18,-30 wh=190x300  · ctrl: `Grade`[紫色,橙色,紫色背面,橙色背面] `Zhaomu`[否,是,可招募] `Select`[无,选中] `Level`[不显示等级,显示等级] `Belong`[魏,蜀,吴,群] `detail`[无,有] `TavernItem`[整卡,将符或将章（转化）,将符（抽取）,将符碎片] `Location`[未上阵,主城,重伤,连营,城池,关隘,在外,破贼平寇,乌巢之战,征兵中,守城部队,奇门遁甲,内政,军团] `ShowPower`[否,是] `IsACT`[否,是-可挑战,是-已挑战] `wake`[未觉醒,已觉醒,满觉醒] `Stype`[隐藏,显示] `HeroType`[盾,弓,骑,综合,隐藏,隐藏兵种+阵营] `PanelDiff`[非武将详情界面,武将详情界面] `resonance`[非共鸣武将,共鸣武将] `Seek`[否,是] `isHave`[不显示,显示已拥有] `soldierGrade`[S,A,B,C] `season`[S1,S2,S3,Ex] `SkillLevel`[否,是] `WeaponLevel`[否,是] `Pinjie`[显示,不显示] `Recommend`[不显示,显示,置灰] `alive`[已冷却,冷却中] `area`[cn,zh,vi,th,en,kr,jp] `HideName`[否,是] `HideStar`[否,是]
  - extGLoader `n83`  · data=gearIcon=5-ui://hz0pqm7noeptipkfr6----<autogen-end>---- · icon=hz0pqm7noeptipkfr5 · xy=0,0 wh=190x300 · grp=n107 · gear=Disp:Grade[紫色背面,橙色背面],Icon:Grade · rel→n0
  - Graph `effBack`  · xy=2,0 wh=0x0 · grp=n107
  - Component `Hero_pic`  · xy=3,3 wh=184x294 · grp=n107 · gear=Look:Zhaomu · rel→n0  · ctrl: `Grade`[白色,绿色,蓝色,紫色,橙色] `Busy`[正常,忙碌中] `Star`[0星,1星,2星,3星,4星,5星,6星]
    - Image `n39`  · xy=0,0 wh=187x294 · rel→Hero_pic
    - extGLoader `Hero_pic`  · icon=hz0pqm7nglk782 · xy=0,0 wh=184x294 · rel→Hero_pic
  - extGLoader `CardTop_grade`  · data=gearIcon=4,5-ui://hz0pqm7nhlyj28|ui://hz0pqm7njfl8ipkfgp----… · icon=hz0pqm7nhlyj28 · xy=0,-1 wh=190x302 · grp=n107 · gear=Disp:TavernItem[整卡,将符或将章（转化）],Icon:Grade · rel→n0
  - Image `n170`  · xy=1,265 wh=186x34 · grp=n107 · gear=Disp:TavernItem[将符（抽取）,将符碎片],Disp2:season
  - Image `n176`  · xy=0,-1 wh=190x302 · grp=n206 · gear=Disp:TavernItem[将符（抽取）,将符碎片],Disp2:Grade
  - Image `n169`  · xy=0,-1 wh=190x302 · grp=n206 · gear=Disp:TavernItem[将符（抽取）,将符碎片],Disp2:Grade
  - Group `n206`  · xy=0,-1 wh=190x302 · grp=n107
  - Graph `effectCard`  · xy=109,136 wh=0x0 · grp=n107
  - Graph `effectGraph`  · xy=14,0 wh=0x0 · grp=n107
  - Graph `effectXin`  · xy=178,23 wh=0x0 · grp=n107
  - Image `n58`  · xy=-4,-4 wh=198x308 · grp=n107 · gear=Disp:Select[选中] · rel→n0
  - Graph `Effglow`  · xy=14,0 wh=0x0 · grp=n107 · gear=Disp:Grade[橙色]
  - Graph `effReward1`  · xy=2,0 wh=0x0 · grp=n107 · rel→n0
  - Graph `effNew2`  · xy=175,18 wh=0x0 · grp=n107
  - Button `btnDetail`  · xy=142,-8 wh=56x56 · grp=n107 · gear=Disp:detail[有]  · ctrl: `button`[up,down,over,selectedOver]
    - Image `img`  · xy=3,3 wh=50x50 · rel→btnDetail
  - Image `imgPowerBg`  · xy=118,200 wh=126x22 · grp=groupPower
  - Image `imgPower`  · xy=76,200 wh=18x18 · grp=groupPower · rel→groupPowerNum
  - TextField `txtPowerValue`  · data=text=5973----<autogen-end>---- · xy=117,200 wh=24x29 · grp=groupPowerNum
  - TextField `txtXieGang`  · data=text=3221----<autogen-end>---- · xy=135,200 wh=12x29 · grp=groupPowerNum
  - TextField `txtPowerMax`  · xy=153,200 wh=32x29 · grp=groupPowerNum
  - Group `groupPowerNum`  · xy=105,185 wh=58x29 · grp=groupPower
  - Group `groupPower`  · xy=55,185 wh=126x29 · grp=n107 · gear=Disp:ShowPower[是] · rel→n0
  - Graph `n120`  · xy=2,126 wh=186x53 · grp=groupTroop · gear=XY:PanelDiff,Size:PanelDiff
  - TextField `txtLocation`  · data=text=15099----gearText=1,2,3,4,5,7,60,61,62,63,64,65-text_13… · text=主城 · xy=95,141 wh=44x29 · grp=groupTroop · gear=Disp:Location[主城,重伤,连营,在外,破贼平寇,乌巢之战,征兵中,守城部队,奇门遁甲,内政,军团],Color:Location,Text:Location
  - TextField `txtCityGate`  · data=text=11186----<autogen-end>---- · xy=95,140 wh=94x29 · grp=groupTroop · gear=Disp:Location[城池,关隘]
  - TextField `txtTroop`  · data=text=11188----<autogen-end>---- · xy=95,164 wh=84x29 · grp=groupTroop
  - Group `groupTroop`  · xy=2,125 wh=186x53 · grp=n107 · gear=Disp:Location[主城,重伤,连营,城池,关隘,在外,破贼平寇,乌巢之战,征兵中,守城部队,奇门遁甲,内政,军团]
  - Graph `effNew`  · xy=92,130 wh=0x0 · grp=n107
  - Graph `eff10273`  · xy=95,150 wh=1x1 · grp=n107
  - List `listStar`  → item: `ui://8j9fnm87a41yipkffu`  · xy=4,231 wh=182x40 · grp=n107 · gear=Disp:HideStar[否] · rel→n0
  - Group `n107`  · xy=-4,-8 wh=202x312 · gear=Disp:Grade[紫色,橙色]
  - Component `comSkillLevel`  · xy=118,211 wh=65x31 · grp=groupLevel · gear=Disp:SkillLevel[是]  · ctrl: `Level`[,,,,,] `Type`[兵书,专武]
    - extGLoader `bgType`  · data=gearIcon=0,1-ui://8j9fnm87j1o4vb3q7z|ui://8j9fnm87j1o4vb3q7r… · icon=8j9fnm87j1o4vb3q7z · xy=4,5 wh=50x22 · gear=Icon:Type
    - TextField `txtType`  · data=text=11230----gearText=0,1-text_11229|text_11230----<autogen… · text=觉 · xy=8,1 wh=0x24 · gear=Text:Type
    - Image `n4`  · xy=34,1 wh=30x30 · gear=Disp:Type[兵书]
    - Image `n5`  · xy=35,1 wh=30x30 · gear=Disp:Type[专武]
    - extGLoader `iconLevel`  · data=gearIcon=0,1,2,3,4,6-ui://8j9fnm87j1o4vb3q7s|ui://8j9fnm87j1… · icon=8j9fnm87j1o4vb3q7w · xy=36,3 wh=26x26 · gear=Disp:Level[,,,,],Icon:Level
    - Image `n8`  · xy=15,4 wh=16x22 · gear=Disp:Type[专武]
    - Image `n9`  · xy=15,5 wh=16x22 · gear=Disp:Type[兵书]
  - Component `comWeaponLevel`  · xy=118,180 wh=65x31 · grp=groupLevel · gear=Disp:WeaponLevel[是]  · ctrl: `Level`[,,,,,] `Type`[兵书,专武]
    - extGLoader `bgType`  · data=gearIcon=0,1-ui://8j9fnm87j1o4vb3q7z|ui://8j9fnm87j1o4vb3q7r… · icon=8j9fnm87j1o4vb3q7r · xy=4,5 wh=50x22 · gear=Icon:Type
    - TextField `txtType`  · data=text=11230----gearText=0,1-text_11229|text_11230----<autogen… · text=武 · xy=8,1 wh=24x29 · gear=Text:Type
    - Image `n4`  · xy=34,1 wh=30x30 · gear=Disp:Type[兵书]
    - Image `n5`  · xy=35,1 wh=30x30 · gear=Disp:Type[专武]
    - extGLoader `iconLevel`  · data=gearIcon=0,1,2,3,4,6-ui://8j9fnm87j1o4vb3q7s|ui://8j9fnm87j1… · icon=8j9fnm87j1o4vb3q7s · xy=36,3 wh=30x30 · gear=Disp:Level[,,,,],Icon:Level
    - Image `n8`  · xy=15,4 wh=16x22 · gear=Disp:Type[专武]
    - Image `n9`  · xy=15,5 wh=16x22 · gear=Disp:Type[兵书]
  - Group `groupLevel`  · xy=118,180 wh=65x62 · gear=Disp:Pinjie[显示]
  - Graph `n149`  · xy=0,-1 wh=188x300 · grp=groupAdaptStype · gear=Disp:Stype[显示],Size:Location
  - Image `n156`  · xy=4,109 wh=20x20 · grp=groupAdaptStype
  - Image `n157`  · xy=159,104 wh=30x30 · grp=groupAdaptStype
  - TextField `n152`  · data=text=8322----<autogen-end>---- · xy=95,119 wh=144x29 · grp=groupAdaptStype
  - Group `groupAdaptStype`  · xy=0,-1 wh=189x300 · gear=Disp:Stype[显示]
  - Image `n159`  · xy=4,3 wh=26x96 · grp=n161 · gear=Disp:HeroType[盾,弓,骑]
  - Image `n196`  · xy=4,3 wh=26x78 · grp=n161 · gear=Disp:HeroType[综合]
  - Image `n197`  · xy=4,3 wh=26x52 · grp=n161 · gear=Disp:HeroType[综合,隐藏]
  - extGLoader `Belong`  · data=gearIcon=1,2,3-ui/hero/icon_wjzy_shu.png|ui/hero/icon_wjzy_w… · icon=bav2t8sjutulubin64 · xy=5,9 wh=24x32 · grp=n161 · gear=Disp:Grade[紫色,橙色],Icon:Belong
  - extGLoader `n160_dun`  · data=gearIcon=0,1,2,3-ui://8j9fnm87mkultdbu44|ui://8j9fnm87mkultd… · icon=8j9fnm87mkultdbu44 · xy=6,45 wh=22x22 · grp=groupHeroSoldierGrade · gear=Disp:HeroType[盾],Icon:soldierGrade
  - extGLoader `n160_qi`  · data=gearIcon=0,1,2,3-ui://8j9fnm87mkultdbu4c|ui://8j9fnm87mkultd… · icon=8j9fnm87mkultdbu4c · xy=5,45 wh=24x22 · grp=groupHeroSoldierGrade · gear=Disp:HeroType[骑],Icon:soldierGrade
  - extGLoader `n160_gong`  · data=gearIcon=0,1,2,3-ui://8j9fnm87mkultdbu48|ui://8j9fnm87mkultd… · icon=8j9fnm87mkultdbu48 · xy=6,45 wh=22x22 · grp=groupHeroSoldierGrade · gear=Icon:soldierGrade,Disp2:HeroType
  - TextField `txtSoldierGrade`  · data=text=10111----gearText=0,1,2,3-text_10111|text_10112|text_10… · text=S · xy=17,76 wh=15x29 · grp=groupHeroSoldierGrade · gear=Color:soldierGrade,Text:soldierGrade
  - Group `groupHeroSoldierGrade`  · xy=5,45 wh=24x45 · grp=n161 · gear=Disp:HeroType[盾,弓,骑]
  - Group `n161`  · xy=4,3 wh=26x96 · gear=Disp:Grade[紫色,橙色],Disp2:HeroType · rel→n0
  - Graph `n166`  · xy=1,0 wh=188x299 · grp=groupHero · gear=Disp:TavernItem[将符（抽取）,将符碎片]
  - Graph `n179`  · xy=2,109 wh=186x82 · grp=groupExchange
  - TextField `txtComment`  · data=text=6973----<autogen-end>---- · xy=62,114 wh=64x27 · grp=groupExchange
  - Group `groupExchange`  · xy=2,109 wh=186x82 · grp=groupHero · gear=Disp:TavernItem[将符或将章（转化）]
  - Image `bgTxt2`  · xy=24,155 wh=142x53 · grp=n167
  - TextField `txtItem`  · data=text=13034----<autogen-end>---- · xy=45,167 wh=100x29 · grp=n167
  - Group `n167`  · xy=24,155 wh=142x53 · grp=groupHero
  - Component `comItemIcon`  · xy=42,91 wh=106x106 · grp=n178  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
    - extGLoader `bg`  · data=gearIcon=0-ui://hz0pqm7naywo4t----<autogen-end>---- · icon=hz0pqm7naywo4t · xy=0,0 wh=106x106 · gear=Disp:showBg[不隐藏底],Icon:Grade
    - extGLoader `bgRound`  · data=gearIcon=0,1-ui://hz0pqm7ni0tz1w9zolb|ui://hz0pqm7nhut31w9zo… · icon=hz0pqm7ni0tz1w9zolb · xy=29,18 wh=63x59 · gear=Disp:type[将符,将符碎片],Icon:Grade,Disp2:empty
    - Image `n9`  · xy=-2,-2 wh=114x114 · gear=Disp:type[将章],Disp2:empty
    - Image `n13`  · xy=-8,2 wh=114x114 · gear=Disp:type[将章],Disp2:empty
    - Component `imgHeroHead`  · xy=50,55 wh=191x174 · gear=Disp:type[将章]  · ctrl: `item`[否,是]
      - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=191x174 · rel→imgHeroHead
      - Graph `imgMask`  · xy=-13,27 wh=190x158 · gear=XY:item,Size:item,Look:item · rel→imgHeroHead
    - Component `imgHeroHead01`  · xy=60,46 wh=238x238 · gear=Disp:type[将符,将符碎片],Disp2:empty
      - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=238x238
      - Graph `imgMask`  · xy=0,6 wh=238x226 · rel→imgHeroHead01
    - Image `n10`  · xy=1,1 wh=114x114 · gear=Disp:empty[武将已确定,武将未确定],Disp2:type
    - extGLoader `iconBg`  · data=gearIcon=1-ui://hz0pqm7no65elm8a2k----<autogen-end>---- · icon=hz0pqm7no65elm8a2i · xy=53,53 wh=106x106 · gear=Disp:empty[武将已确定],Icon:type,Disp2:type
    - extGLoader `iconBgHero`  · data=gearIcon=0-ui://hz0pqm7ni0tz1w9zolf----<autogen-end>---- · icon=hz0pqm7ni0tz1w9zolf · xy=53,53 wh=106x106 · gear=Icon:Grade,Disp2:type
    - extGLoader `iconEmptyBg`  · icon=hz0pqm7no65elm8a2k · xy=53,53 wh=106x106 · gear=Disp:empty[武将未确定],Disp2:type
    - extGLoader `iconZz`  · icon=hz0pqm7no65elm8a2l · xy=53,53 wh=106x106 · gear=Disp:empty[武将已确定,武将未确定],Disp2:type
    - Image `n12`  · xy=26,17 wh=65x54 · gear=Disp:type[将符],Disp2:empty
    - Image `imgExceed`  · xy=4,4 wh=34x34 · grp=groupExceed
    - Group `groupExceed`  · xy=4,4 wh=34x34 · gear=Disp:exceed[溢出]
    - Image `n20`  · xy=0,0 wh=106x106 · gear=Disp:type[将符碎片]
    - Image `n21`  · xy=4,4 wh=38x40 · gear=Disp:type[将符碎片]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comItemIcon
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - TextField `txtItemCnt`  · data=text=3801----<autogen-end>---- · xy=100,146 wh=24x32 · grp=n178
  - Group `n178`  · xy=42,91 wh=106x106 · grp=groupHero · gear=XY:TavernItem
  - Group `groupHero`  · xy=1,0 wh=188x299 · gear=Disp:TavernItem[将符或将章（转化）,将符（抽取）,将符碎片]
  - TextField `txt_dengjiS2`  · data=text=11008----<autogen-end>---- · xy=65,272 wh=32x0 · gear=Disp:Level[显示等级],Color:resonance · rel→txt_HeroNameS2
  - TextField `txt_HeroNameS2`  · data=text=1968----<autogen-end>---- · xy=95,272 wh=0x0 · gear=Disp:HideName[否],XY:Level,Color:Grade,FontSz:area
  - extGLoader `CardBack`  · data=gearIcon=6,7-ui://8j9fnm87mq3zlm89ov|ui://8j9fnm87mq3zlm89ox… · xy=1,1 wh=187x299 · gear=Disp:Grade[紫色背面,橙色背面],Icon:Grade
  - Graph `effStar`  · xy=-2,2 wh=0x0
  - Graph `effAppear`  · xy=0,0 wh=0x0
  - Graph `effAppear2`  · xy=0,0 wh=0x0
  - Graph `effLoop`  · xy=0,0 wh=0x0
  - Graph `eff10273011`  · xy=0,0 wh=0x0
  - Graph `effUp`  · xy=169,22 wh=0x0
  - Graph `imgZz`  · xy=2,1 wh=186x298 · gear=Disp:Zhaomu[否,可招募]
  - Image `n125`  · xy=33,91 wh=125x28 · grp=n127
  - TextField `n126`  · data=text=10921----<autogen-end>---- · xy=42,89 wh=106x34 · grp=n127
  - Group `n127`  · xy=33,89 wh=125x34 · gear=Disp:IsACT[是-可挑战]
  - Image `n131`  · xy=33,91 wh=125x28 · grp=n133
  - TextField `n132`  · data=text=10922----<autogen-end>---- · xy=42,89 wh=106x32 · grp=n133
  - Group `n133`  · xy=33,89 wh=125x32 · gear=Disp:IsACT[是-已挑战]
  - TextField `txtCanLock`  · data=text=11189----<autogen-end>---- · xy=62,114 wh=60x29 · gear=Disp:Zhaomu[可招募]
  - Component `redPoint`  · xy=179,11 wh=0x0
  - Image `n163`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=52,131 wh=86x37 · gear=Disp:Zhaomu[可招募]
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=133,-13 wh=70x74 · gear=Disp:Seek[是],Disp2:Grade
  - Image `n184`  · xy=3,211 wh=220x27 · grp=n186
  - TextField `n185`  · data=text=5441----<autogen-end>---- · xy=97,222 wh=58x34 · grp=n186 · gear=Size:area
  - Group `n186`  · xy=3,205 wh=220x34 · gear=Disp:isHave[显示已拥有]
  - Image `n198`  · xy=5,101 wh=26x36 · grp=n201 · gear=Disp:season[Ex],Look:Zhaomu
  - Image `n199`  · xy=5,101 wh=28x36 · grp=n201 · gear=Disp:season[S2],Look:Zhaomu
  - Image `n200`  · xy=5,101 wh=26x36 · grp=n201 · gear=Disp:season[S3],Look:Zhaomu
  - Group `n201`  · xy=5,101 wh=28x36 · gear=Disp:Grade[紫色,橙色],XY:HeroType
  - Button `n218`  · xy=4,141 wh=34x34 · gear=Disp:Recommend[显示,置灰],Look:Recommend  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n4`  · xy=4,3 wh=27x28
  - Image `n222`  · xy=26,94 wh=138x38 · grp=n221
  - RichTextField `n220`  · xy=37,99 wh=116x29 · grp=n221
  - Group `n221`  · xy=26,94 wh=138x38 · gear=Disp:alive[冷却中]

---

## ComRewardList  `h6in1v`

- Graph `n1`  · xy=0,0 wh=1006x490 · rel→
- List `list`  → item: `ui://csytggtsohi72d`  · xy=0,0 wh=1006x490 · rel→

---

## ComRewardTitle  `ohi72d`

ctrl: `c1`[橙,紫]
- Image `bg01`  · xy=1,0 wh=1006x34
- extGLoader `bg02`  · data=gearIcon=1-ui://csytggtsh6in1y----<autogen-end>---- · icon=csytggtsh6in1z · xy=1,0 wh=111x34 · gear=Icon:c1 · rel→n27
- TextField `n27`  · data=text=12081----gearText=1-text_12082-text_12081----<autogen-e… · text=传说武将 · xy=19,2 wh=64x29 · gear=Color:c1,Text:c1

---

## ComSkillCard  `f2th2c`

- Component `comSkill`  · xy=-18,-30 wh=190x300  · ctrl: `kind`[技能整卡,技能碎片,整卡转碎片] `front`[正面,背面] `Grade`[紫卡,橙卡] `Seek`[否,是] `Huawen`[否,是] `isHave`[不显示,显示已拥有] `tag`[无标签,新手卡池-豪杰] `season`[S1,S2,S3,Ex] `area`[cn,zh,vi,th,en,kr,jp]
  - extGLoader `imgFront`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr5|ui://hz0pqm7noeptipkfr6… · icon=hz0pqm7noeptipkfr5 · xy=3,1 wh=184x260 · grp=groupBg · gear=Icon:Grade
  - extGLoader `imgSkill`  · xy=95,150 wh=190x300 · grp=groupBg
  - Image `n186`  · xy=0,-1 wh=190x302 · grp=groupBg · gear=Disp:Grade[紫卡]
  - Image `n165`  · xy=0,-1 wh=190x301 · grp=groupBg · gear=Disp:Grade[橙卡]
  - Image `n228_TH`  · xy=4,3 wh=80x26 · grp=n230 · rel→titleHeroName_TH
  - TextField `titleHeroName_TH`  · data=text=5246----<autogen-end>---- · xy=4,1 wh=64x29 · grp=n230
  - Group `n230`  · xy=4,1 wh=80x29 · grp=groupBg · gear=Disp:area[vi,th,en]
  - Image `n167`  · xy=4,3 wh=26x80 · grp=n227
  - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=-1,3 wh=36x73 · grp=n227
  - Group `n227`  · xy=-1,3 wh=36x80 · grp=groupBg · gear=Disp:area[cn,zh,kr,jp]
  - Graph `n191`  · xy=2,109 wh=186x82 · grp=n193
  - Component `n188`  · xy=42,97 wh=106x106 · grp=n193  · ctrl: `type`[技能整卡,技能碎片] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `Grade`[紫,橙] `showBg`[显示,不显示] `HideHero`[否,是] `hasHero`[已拥有,未拥有]
    - extGLoader `bg`  · data=gearIcon=0-ui://hz0pqm7naywo4t----<autogen-end>---- · icon=hz0pqm7naywo4t · xy=0,0 wh=106x106 · gear=Disp:showBg[显示],Icon:Grade,Disp2:type
    - Component `comSkillHead`  · xy=53,53 wh=110x110  · ctrl: `item`[否,是]
      - extGLoader `imgHero`  · icon=hz0pqm7nihu3ipkfnl · xy=52,47 wh=110x110 · gear=XY:item,Size:item
      - Graph `imgMask`  · xy=52,47 wh=110x110 · gear=XY:item,Size:item
    - extGLoader `imgFull`  · data=gearIcon=1-ui://hz0pqm7ni0tz1w9zole----<autogen-end>---- · icon=hz0pqm7ni0tz1w9zold · xy=53,53 wh=114x114 · gear=Disp:type[技能整卡],Icon:Grade
    - extGLoader `iconBg`  · icon=hz0pqm7ni0tz1w9zolc · xy=53,53 wh=106x106 · gear=Disp:type[技能碎片]
    - extGLoader `frame`  · data=gearIcon=1-ui://hz0pqm7nhwvuipkfgz----<autogen-end>---- · icon=hz0pqm7nhwvuipkfgy · xy=0,0 wh=106x106 · gear=Disp:showBg[显示],Icon:Grade,Disp2:type
    - Image `n38`  · xy=53,59 wh=72x23 · grp=groupHero
    - TextField `txtHero`  · data=text=5246----<autogen-end>---- · xy=53,57 wh=54x26 · grp=groupHero · gear=Disp:hasHero[已拥有],Color:Grade
    - TextField `txtHero01`  · data=text=5246----<autogen-end>---- · xy=53,57 wh=54x26 · grp=groupHero · gear=Disp2:hasHero
    - Group `groupHero`  · xy=17,57 wh=72x26 · gear=Disp:HideHero[否]
    - Image `imgExceed`  · xy=0,0 wh=34x34 · gear=Disp:exceed[溢出]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→n188
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Graph `effPoint`  · xy=59,59 wh=0x0 · rel→n188
  - TextField `txtItemCnt1`  · data=text=3801----<autogen-end>---- · xy=100,152 wh=24x32 · grp=n193
  - TextField `txtComment`  · data=text=6973----<autogen-end>---- · xy=62,173 wh=64x29 · grp=n193
  - Group `n193`  · xy=2,97 wh=186x106 · grp=groupBg · gear=Disp:kind[整卡转碎片]
  - TextField `txtName`  · data=text=11208----<autogen-end>---- · xy=95,277 wh=0x0 · grp=groupBg · gear=Disp:front[正面],Color:Grade,FontSz:area
  - Graph `n180`  · xy=1,0 wh=188x299 · grp=groupBg · gear=Disp:kind[技能碎片]
  - Component `comItemCnt`  · xy=42,97 wh=106x106 · grp=groupBg · gear=Disp:kind[技能碎片,2]  · ctrl: `type`[技能整卡,技能碎片] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `Grade`[紫,橙] `showBg`[显示,不显示] `HideHero`[否,是] `hasHero`[已拥有,未拥有]
    - extGLoader `bg`  · data=gearIcon=0-ui://hz0pqm7naywo4t----<autogen-end>---- · icon=hz0pqm7naywo4t · xy=0,0 wh=106x106 · gear=Disp:showBg[显示],Icon:Grade,Disp2:type
    - Component `comSkillHead`  · xy=53,53 wh=110x110  · ctrl: `item`[否,是]
      - extGLoader `imgHero`  · icon=hz0pqm7nihu3ipkfnl · xy=52,47 wh=110x110 · gear=XY:item,Size:item
      - Graph `imgMask`  · xy=52,47 wh=110x110 · gear=XY:item,Size:item
    - extGLoader `imgFull`  · data=gearIcon=1-ui://hz0pqm7ni0tz1w9zole----<autogen-end>---- · icon=hz0pqm7ni0tz1w9zold · xy=53,53 wh=114x114 · gear=Disp:type[技能整卡],Icon:Grade
    - extGLoader `iconBg`  · icon=hz0pqm7ni0tz1w9zolc · xy=53,53 wh=106x106 · gear=Disp:type[技能碎片]
    - extGLoader `frame`  · data=gearIcon=1-ui://hz0pqm7nhwvuipkfgz----<autogen-end>---- · icon=hz0pqm7nhwvuipkfgy · xy=0,0 wh=106x106 · gear=Disp:showBg[显示],Icon:Grade,Disp2:type
    - Image `n38`  · xy=53,59 wh=72x23 · grp=groupHero
    - TextField `txtHero`  · data=text=5246----<autogen-end>---- · xy=53,57 wh=54x26 · grp=groupHero · gear=Disp:hasHero[已拥有],Color:Grade
    - TextField `txtHero01`  · data=text=5246----<autogen-end>---- · xy=53,57 wh=54x26 · grp=groupHero · gear=Disp2:hasHero
    - Group `groupHero`  · xy=17,57 wh=72x26 · gear=Disp:HideHero[否]
    - Image `imgExceed`  · xy=0,0 wh=34x34 · gear=Disp:exceed[溢出]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comItemCnt
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Graph `effPoint`  · xy=59,59 wh=0x0 · rel→comItemCnt
  - TextField `txtItemCnt`  · data=text=3801----<autogen-end>---- · xy=100,153 wh=24x32 · grp=groupBg · gear=Disp:kind[技能碎片]
  - Group `groupBg`  · xy=-1,-1 wh=191x302 · gear=Disp:front[正面]
  - extGLoader `imgBack`  · data=gearIcon=0-ui://8j9fnm87mq3zlm89ou----<autogen-end>---- · icon=8j9fnm87mq3zlm89ou · xy=0,0 wh=187x299 · gear=Disp:front[背面],Icon:Grade
  - Graph `effAppear`  · xy=0,0 wh=0x0 · rel→comSkill
  - Graph `effAppear2`  · xy=0,0 wh=0x0 · rel→comSkill
  - Graph `effLoop`  · xy=0,0 wh=0x0 · rel→comSkill
  - Graph `eff10273011`  · xy=0,0 wh=0x0 · gear=Disp:kind[技能整卡]
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=133,-13 wh=70x74 · gear=Disp:Seek[是],Disp2:front
  - extGLoader `imgHuawen1`  · data=gearIcon=0,1-ui://hz0pqm7n9rdk7t|ui://hz0pqm7n9rdk7r----<aut… · icon=hz0pqm7n9rdk7t · xy=-30,-32 wh=84x80 · grp=groupHuawen · gear=Icon:Grade
  - extGLoader `imgHuawen2`  · data=gearIcon=1-ui://hz0pqm7n9rdk7s----<autogen-end>---- · icon=hz0pqm7n9rdk7u · xy=138,214 wh=102x108 · grp=groupHuawen · gear=Icon:Grade
  - Group `groupHuawen`  · xy=-30,-32 wh=270x354 · gear=Disp:Huawen[是]
  - List `listStar`  → item: `ui://8j9fnm87ofl4tdbu3c`  · xy=-34,235 wh=187x23
  - Graph `eff1`  · xy=96,249 wh=0x0 · grp=groupEff
  - Graph `eff2`  · xy=110,249 wh=0x0 · grp=groupEff
  - Graph `eff3`  · xy=123,249 wh=0x0 · grp=groupEff
  - Graph `eff4`  · xy=137,249 wh=0x0 · grp=groupEff
  - Graph `eff5`  · xy=149,249 wh=0x0 · grp=groupEff
  - Group `groupEff`  · xy=96,249 wh=53x0
  - Image `n218`  · xy=4,209 wh=219x27 · grp=n220
  - TextField `n219`  · data=text=5441----<autogen-end>---- · xy=98,220 wh=58x34 · grp=n220
  - Group `n220`  · xy=4,203 wh=219x34 · gear=Disp:isHave[显示已拥有]
  - Image `iconNewbie`  · data=src=ui/tavern/icon_hj.png----<autogen-end>---- · xy=121,160 wh=46x66 · gear=Disp:tag[新手卡池-豪杰]
  - Image `n223`  · xy=6,86 wh=26x36 · grp=n226 · gear=Disp:season[Ex]
  - Image `n224`  · xy=6,86 wh=28x36 · grp=n226 · gear=Disp:season[S2]
  - Image `n225`  · xy=6,86 wh=26x36 · grp=n226 · gear=Disp:season[S3]
  - Group `n226`  · xy=6,86 wh=28x36 · gear=Disp:front[正面]

---

## ComText  `n50n2b`

- TextField `n25`  · text=【王侯将相】现已开启。  · xy=0,1 wh=510x34

---

## ComtxtProbability  `llyqc`

- TextField `txtReward`  · data=text=12083----<autogen-end>---- · xy=47,6 wh=124x29
- TextField `txtProbablity`  · text=0.05% · xy=348,5 wh=55x29
- Image `n4`  · xy=20,39 wh=410x1

---

## ComWeaponCard  `sig028`

- Component `n0`  · xy=-18,-30 wh=190x300  · ctrl: `kind`[图纸,画稿,画稿碎片] `front`[正面,背面] `Name`[显示,隐藏]
  - Image `n164`  · xy=2,1 wh=186x298 · grp=groupBg
  - extGLoader `imgWeapon`  · xy=95,150 wh=190x300 · grp=groupBg
  - Graph `n180`  · xy=4,97 wh=182x94 · grp=groupBg · gear=Disp:kind[画稿,画稿碎片]
  - Image `n166`  · xy=2,264 wh=186x34 · grp=groupBg
  - Image `n165`  · xy=0,-1 wh=190x302 · grp=groupBg
  - Image `n167`  · xy=5,3 wh=26x103 · grp=groupBg · gear=Size:kind
  - Image `n168`  · xy=4,12 wh=26x24 · grp=groupBg · gear=Disp:Name[隐藏]
  - TextField `title`  · data=text=11194----gearText=1,2-text_11197|text_11198-text_11194-… · text=图纸 · xy=0,39 wh=36x51 · grp=groupBg · gear=Disp:Name[隐藏],Text:kind
  - Component `comItemCnt`  · xy=42,91 wh=106x106 · grp=groupBg · gear=Disp:kind[画稿,画稿碎片]  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
    - extGLoader `Bg`  · data=gearIcon=0,1,2,3,4,9-ui://hz0pqm7naywo4q|ui://hz0pqm7naywo4r… · icon=hz0pqm7naywo4q · xy=53,53 wh=106x106 · gear=Disp:showBg[显示],Look:accept,Icon:Rank
    - Image `n55`  · xy=0,0 wh=116x116 · gear=Disp:Rank[紫],Disp2:SkillDebris
    - Image `n56`  · xy=0,0 wh=106x106 · gear=Disp:Rank[橙],Disp2:SkillDebris
    - Component `propNode`  · xy=0,0 wh=0x0 · gear=Disp:Heroprop[是]
    - extGLoader `loaderIcon`  · icon=8j9fnm87nrpwipkfl9 · xy=3,3 wh=100x100 · gear=Disp:Heroprop[否],Look:accept
    - extGLoader `loaderHFrame`  · icon=hz0pqm7njkyq1w9zokc · xy=53,53 wh=106x106 · gear=Disp:hero[武将碎片],Look:accept
    - extGLoader `imgSkillDebris`  · data=gearIcon=2-ui://hz0pqm7nhtagipkfts----<autogen-end>---- · icon=hz0pqm7nhtagipkftr · xy=22,23 wh=32x32 · gear=Disp:SkillDebris[紫碎片,橙碎片],Icon:SkillDebris
    - Image `n8`  · xy=21,21 wh=76x76
    - Image `n31`  · xy=3,3 wh=30x28 · grp=n29
    - TextField `txtNumLevel`  · text=25 · xy=1,3 wh=22x26 · grp=n29
    - Image `n30`  · xy=21,7 wh=22x20 · grp=n29 · rel→txtNumLevel
    - Group `n29`  · xy=1,3 wh=42x28 · gear=Disp:ShowLevel[显示等级]
    - Image `bgJilvhuode`  · xy=81,0 wh=26x60 · gear=Disp:weareward[几率获得奖励]
    - TextField `txtJilvhuode`  · data=text=3291----<autogen-end>---- · xy=83,0 wh=25x54 · gear=Disp:weareward[几率获得奖励]
    - Image `skillBg`  · xy=14,58 wh=78x20 · grp=groupSkillName
    - TextField `txtSkillName`  · data=text=9910----<autogen-end>---- · xy=28,51 wh=51x34 · grp=groupSkillName
    - Group `groupSkillName`  · xy=14,51 wh=78x34 · gear=Disp:SkillName[显示] · rel→Bg
    - Image `ItemBg`  · xy=9,77 wh=88x24 · grp=groupItemName
    - TextField `txtItemName`  · xy=18,73 wh=70x32 · grp=groupItemName
    - Group `groupItemName`  · xy=9,73 wh=88x32 · gear=Disp:ItemName[是] · rel→Bg
    - Image `n17`  · xy=4,76 wh=99x27 · grp=n19
    - TextField `txtNum2`  · data=text=3801----<autogen-end>---- · xy=63,71 wh=28x36 · grp=n19 · rel→txtXieGang
    - TextField `txtNum1`  · data=text=3801----<autogen-end>---- · xy=73,71 wh=28x36 · grp=n19
    - TextField `txtXieGang`  · data=text=3221----<autogen-end>---- · xy=61,71 wh=14x36 · grp=n19 · rel→txtNum1
    - Group `n19`  · xy=4,71 wh=99x36 · gear=Disp:Number[两个数量且变色]
    - Image `n53`  · xy=-1,-1 wh=67x30 · gear=Disp:First[首胜]
    - TextField `n54`  · data=text=11199----<autogen-end>---- · xy=7,-3 wh=48x32 · gear=Disp:First[首胜]
    - Graph `n25`  · xy=3,3 wh=100x100 · gear=Disp:lock[锁定]
    - Graph `n26`  · xy=3,3 wh=100x100 · gear=Disp:accept[已领取]
    - Image `n24`  · xy=31,37 wh=44x32 · gear=Disp:accept[已领取]
    - Image `imgWearIcon`  · xy=-16,-11 wh=60x60 · grp=groupWear
    - Image `imgWearBg`  · xy=3,79 wh=100x24 · grp=groupWear
    - TextField `txtWearHero`  · data=text=1232----<autogen-end>---- · xy=3,91 wh=84x29 · grp=groupWear
    - Group `groupWear`  · xy=-16,-11 wh=119x116 · gear=Disp:EquipWear[是],Disp2:EquipLimit
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · grp=n4
    - Group `n4`  · xy=12,71 wh=91x36 · gear=Disp:Number[显示数量],Disp2:ItemName
    - Image `n5`  · xy=0,0 wh=106x106 · gear=Disp:Button[down],Look:accept
    - Graph `imgMask`  · xy=53,53 wh=106x106 · grp=groupWearLimit
    - Image `imgLimitBg`  · xy=0,77 wh=106x29 · grp=groupWearLimit
    - TextField `txtLimit`  · data=text=11202----<autogen-end>---- · xy=103,90 wh=96x26 · grp=groupWearLimit
    - Group `groupWearLimit`  · xy=0,0 wh=106x106 · gear=Disp:EquipLimit[否]
    - Image `n85`  · xy=2,2 wh=22x76 · grp=groupJewel · gear=Disp:isEquip[是] · rel→titleHeroName
    - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=1,-1 wh=22x92 · grp=groupJewel · gear=Disp:isEquip[是]
    - extGLoader `soldierDun`  · data=gearIcon=0,1,2,3,4,9-||ui://8j9fnm87lbrgtdbu40|ui://8j9fnm87… · xy=21,23 wh=50x50 · grp=groupJewel · gear=Disp:type[盾],Icon:Rank
    - extGLoader `soldierGong`  · data=gearIcon=0,1,2,3,4,9-||ui://8j9fnm87lbrgtdbu41|ui://8j9fnm87… · xy=21,23 wh=50x50 · grp=groupJewel · gear=Disp:type[弓],Icon:Rank
    - extGLoader `soldierQi`  · data=gearIcon=0,1,2,3,4,9-||ui://8j9fnm87lbrgtdbu42|ui://8j9fnm87… · xy=46,48 wh=50x50 · grp=groupJewel · gear=Disp:type[骑],Icon:Rank
    - Group `groupJewel`  · xy=1,-1 wh=70x92 · gear=Disp:type[盾,弓,骑]
    - Graph `effNode`  · xy=53,53 wh=0x0
    - Graph `effNew`  · xy=103,15 wh=0x0
    - Graph `graphAni`  · xy=59,59 wh=0x0
    - Graph `effPoint`  · xy=59,59 wh=0x0
    - Graph `effReward`  · xy=53,53 wh=0x0
    - Component `ComItemRp`  · xy=97,7 wh=0x0 · gear=Disp:accept[可领取]
    - extGLoader `loaderTxtIcon`  · icon=bav2t8sjytlhubio72 · xy=-2,-1 wh=70x28 · gear=Disp:txtIcon[显示]
    - Graph `n59`  · xy=3,3 wh=100x100 · grp=groupRob
    - Graph `n61`  · xy=35,30 wh=36x36 · grp=groupRob
    - TextField `n60`  · data=text=11204----<autogen-end>---- · xy=40,32 wh=28x34 · grp=groupRob
    - Group `groupRob`  · xy=3,3 wh=100x100 · gear=Disp:Robber[是]
    - TextField `n63`  · data=text=1021----<autogen-end>---- · xy=53,106 wh=78x29 · gear=Disp:Name[是]
    - Image `n94`  · xy=49,3 wh=54x28 · grp=n96
    - TextField `n95`  · data=text=11238----<autogen-end>---- · xy=57,-1 wh=44x29 · grp=n96
    - Group `n96`  · xy=49,-1 wh=54x32 · gear=Disp:Costumeup[是]
    - Image `n6`  · xy=70,-3 wh=42x44 · gear=Disp:New[新获取]
    - Image `imgExceed`  · xy=68,4 wh=34x34 · grp=groupExceed
    - Group `groupExceed`  · xy=68,4 wh=34x34 · gear=Disp:exceed[显示]
    - Image `n66`  · xy=-3,-2 wh=31x60 · grp=n68 · gear=Disp:Time[限时]
    - TextField `n67`  · data=text=11205----<autogen-end>---- · xy=0,-2 wh=24x53 · grp=n68 · gear=Disp:Time[限时]
    - Group `n68`  · xy=-3,-2 wh=31x60
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n103`  · xy=0,0 wh=24x76 · grp=groupUnionHis · gear=Disp:UnionHis[未绑定]
    - Image `n100`  · xy=0,0 wh=24x76 · grp=groupUnionHis · gear=Disp:UnionHis[已绑定]
    - TextField `n101`  · data=text=14447----gearText=0,1-text_14447|text_14448----<autogen… · text=未绑定 · xy=-1,-2 wh=26x71 · grp=groupUnionHis · gear=Color:UnionHis,Text:UnionHis
    - Group `groupUnionHis`  · xy=-1,-2 wh=26x78 · gear=Disp:Tag[联盟史卷]
    - Image `n70`  · xy=1,1 wh=26x51 · grp=n72
    - TextField `n71`  · data=text=8020----<autogen-end>---- · xy=2,-2 wh=22x71 · grp=n72 · gear=Disp:ResGround[资源地上限]
    - TextField `n73`  · data=text=9463----<autogen-end>---- · xy=1,-2 wh=22x71 · grp=n72 · gear=Disp:ResGround[内城资源地]
    - Group `n72`  · xy=1,-2 wh=26x87 · gear=Disp:ResGround[资源地上限,内城资源地],Size:area
    - Image `n74`  · xy=1,1 wh=23x53 · grp=groupTagLeft · gear=Disp:area[cn,zh,kr,jp] · rel→n75
    - Image `n109`  · xy=1,24 wh=23x73 · grp=groupTagLeft · gear=Disp:area[vi,th,en]
    - TextField `n75`  · data=text=1014----gearText=2,3-text_11206|none-text_1014----<auto… · text=活动 · xy=0,1 wh=26x51 · grp=groupTagLeft · gear=Size:area,Text:Tag
    - Group `groupTagLeft`  · xy=0,1 wh=26x96 · gear=Disp:Tag[活动,头奖,自定义文本]
    - Graph `n78`  · xy=0,0 wh=106x106 · grp=groupExchange
    - Graph `n79`  · xy=0,36 wh=106x27 · grp=groupExchange
    - extGLoader `iconExchange`  · icon=8j9fnm87hc9mtdbu1f · xy=25,34 wh=31x33 · grp=groupExchange
    - TextField `txtCnt`  · data=text=3792----<autogen-end>---- · xy=61,50 wh=13x32 · grp=groupExchange
    - Group `groupExchange`  · xy=0,0 wh=106x106 · gear=Disp:Exchange[是]
    - Graph `effClaim`  · xy=52,52 wh=0x0
    - Graph `n108`  · xy=3,81 wh=100x22 · gear=Disp:GemSkill[一个特技,两个特技]
    - TextField `txtGemSkill1`  · xy=53,78 wh=44x29 · grp=groupGemSkill1 · gear=Color:GemSkillColor
    - Group `groupGemSkill1`  · xy=53,78 wh=44x29 · grp=groupGemSkillName · gear=Disp:GemSkill[一个特技,两个特技]
    - TextField `txtGemSkill2`  · xy=97,78 wh=44x29 · grp=groupGemSkill2 · gear=Color:GemSkillColor
    - Group `groupGemSkill2`  · xy=97,78 wh=44x29 · grp=groupGemSkillName · gear=Disp:GemSkill[两个特技]
    - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→comItemCnt
    - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
    - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
    - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
    - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
    - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
    - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
    - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
    - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
    - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
  - TextField `titleHeroName`  · data=text=11203----gearText=0,1,2-text_11203|text_11197|text_1119… · text=吕布 · xy=1,16 wh=36x51 · grp=groupBg · gear=Disp:Name[显示],Text:kind
  - Group `groupBg`  · xy=0,-1 wh=190x302 · gear=Disp:front[正面]
  - TextField `txtName`  · data=text=11209----<autogen-end>---- · xy=60,263 wh=70x32 · gear=Disp:front[正面]
  - Image `n179`  · xy=1,0 wh=187x299 · gear=Disp:front[背面]
  - Graph `effAppear`  · xy=0,0 wh=0x0 · rel→n0
  - Graph `effAppear2`  · xy=0,0 wh=0x0 · rel→n0
  - Graph `effLoop`  · xy=0,0 wh=0x0 · rel→n0
  - Graph `eff10273011`  · xy=0,0 wh=0x0 · gear=Disp:kind[图纸]

---

## FinalGet  `ezjvj`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=132x122 · rel→
- Graph `effEndAbove`  · data=uiEffect=1216201 · xy=64,63 wh=0x0
- Image `n4`  · xy=15,96 wh=100x34
- TextField `title`  · data=text=10287----<autogen-end>----text=10287 · xy=19,93 wh=92x40

---

## Getting  `ezjvk`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=86x86 · rel→
- TextField `title`  · data=text=1003----<autogen-end>---- · xy=11,4 wh=63x78 · gear=Disp:button[up,down]

---

## kr/ComCityPubItem1  `bjug2h`

ctrl: `c1`[已占领,未占领]
- Image `n176`  · xy=0,0 wh=274x154
- Image `n177`  · xy=10,13 wh=21x20
- Image `n167`  · xy=86,118 wh=14x21 · rel→txtLocation
- TextField `n168`  · data=text=12086----<autogen-end>---- · xy=34,67 wh=86x40 · rel→txtLevel
- TextField `txtLevel`  · data=text=3801----<autogen-end>---- · xy=10,67 wh=24x32 · rel→n178
- RichTextField `txtLocation`  · xy=264,126 wh=159x32
- TextField `txtPub`  · data=text=12087----<autogen-end>---- · xy=185,84 wh=124x34 · gear=Disp:c1[已占领]
- TextField `txtName`  · data=text=1380----<autogen-end>---- · xy=185,55 wh=124x36 · gear=XY:c1
- TextField `n178`  · data=text=2133----<autogen-end>---- · text=Lv. · xy=2,51 wh=11x32

---

## listItem  `llyqb`

- Graph `n21`  · xy=0,0 wh=997x539 · rel→
- List `listItem`  → item: `ui://8j9fnm87uszo7v`  · xy=0,0 wh=997x539 · rel→

---

## Probability  `oyct4`

- Label `n0`  · data=title=4015----<autogen-end>---- · title=奖励预览 · xy=-185,-75 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n0
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n0
  - TextField `title`  · text=奖励预览 · xy=577,82 wh=124x42 · rel→n0
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n0
- Component `listItem`  · xy=66,72 wh=806x427
  - Graph `n21`  · xy=0,0 wh=1003x535 · rel→listItem
  - List `listItem`  → item: `ui://8j9fnm87uszo7v`  · xy=0,0 wh=1003x535 · rel→listItem
- Button `btnProbability`  · data=title=5213----<autogen-end>---- · title=查看概率 · xy=709,505 wh=150x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · gear=Disp:button[up,over] · rel→btnProbability
  - Image `n1`  · xy=0,0 wh=50x50 · gear=Disp:button[down,selectedOver] · rel→btnProbability
  - TextField `title`  · data=text=5213----<autogen-end>---- · text=查看概率 · xy=159,12 wh=0x26 · rel→n1

---

## Pub  `cjve0`

ctrl: `state`[可寻访,冷却中,未寻访,未解锁] `citylist`[展开,收起]
trans: `in`
- Image `imgBg`  · xy=-170,-120 wh=1620x960 · rel→
- Label `labelTitlePanel`  · data=title=3374----<autogen-end>---- · title=酒肆 · xy=0,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→labelTitlePanel
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→labelTitlePanel
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=酒肆 · xy=122,6 wh=0x32 · grp=leftPanel
  - Button `btnWenhao`  · xy=146,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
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
- TextField `n157`  · data=text=9016----<autogen-end>---- · xy=24,62 wh=274x53 · grp=TotalNum
- Image `n227`  · xy=28,118 wh=260x2 · grp=TotalNum
- Group `TotalNum`  · xy=24,62 wh=274x58 · grp=unlock · rel→
- Component `PubSlot`  · xy=24,125 wh=276x554 · grp=unlock · rel→
  - List `n2`  → item: `ui://csytggtscjve2`  · xy=0,0 wh=276x553 · rel→PubSlot
- extGLoader `HeroImage`  · xy=1055,508 wh=494x503 · grp=unlock
- Button `ShowReward`  · icon=csytggtsihbfw · xy=980,90 wh=274x40 · grp=unlock · rel→  · ctrl: `button`[up,down]
  - extGLoader `icon`  · icon=csytggtsihbfw · xy=0,0 wh=273x40
  - TextField `title`  · data=text=4015----<autogen-end>---- · xy=113,5 wh=92x32
- Image `n257`  · xy=440,500 wh=402x30 · grp=n253
- TextField `n250`  · data=text=13452----<autogen-end>---- · xy=541,500 wh=144x29 · grp=n261
- TextField `txtCumulativeNumber`  · data=text=3791----<autogen-end>---- · xy=685,500 wh=14x29 · grp=n261
- TextField `n262`  · data=text=3221----<autogen-end>---- · xy=699,500 wh=12x29 · grp=n261
- TextField `txtLimitNumber`  · data=text=3793----<autogen-end>---- · xy=711,500 wh=14x29 · grp=n261
- TextField `n252`  · data=text=2652----<autogen-end>---- · xy=725,500 wh=24x29 · grp=n261
- Group `n261`  · xy=541,500 wh=208x29 · grp=n253 · rel→n257
- Group `n253`  · xy=440,500 wh=402x30 · grp=n256
- Group `n256`  · xy=440,500 wh=402x30 · grp=Searching · gear=Disp:state[可寻访,冷却中]
- Image `n204`  · xy=408,563 wh=466x83 · grp=Searching · gear=Disp:state[可寻访]
- Image `n205`  · xy=408,563 wh=466x84 · grp=Searching · gear=Disp:state[冷却中]
- Image `n241`  · xy=408,563 wh=466x84 · grp=Searching · gear=Disp:state[未解锁]
- Image `n207`  · xy=541,597 wh=30x18 · grp=Searching · gear=Disp:state[可寻访]
- Image `n208`  · xy=745,615 wh=30x18 · grp=Searching · gear=Disp:state[可寻访]
- Image `n209`  · xy=571,614 wh=30x18 · grp=Searching · gear=Disp:state[冷却中]
- Image `n210`  · xy=714,597 wh=30x18 · grp=Searching · gear=Disp:state[冷却中]
- Graph `effFinding`  · xy=643,605 wh=0x0 · grp=CooldownTime
- Image `n206`  · xy=605,525 wh=94x116 · grp=CooldownTime
- Image `n187`  · xy=599,624 wh=15x15 · grp=CooldownTime
- TextField `labelCooldown`  · data=text=3412----<autogen-end>----text=3412 · xy=569,612 wh=64x29 · grp=n263
- TextField `n188`  · text=02:02:02 · xy=633,611 wh=77x29 · grp=n263
- Image `n230`  · xy=562,609 wh=158x34 · grp=n263 · rel→n188,labelCooldown
- Group `n263`  · xy=562,609 wh=158x34 · grp=CooldownTime
- Group `CooldownTime`  · xy=562,525 wh=158x118 · grp=Searching · gear=Disp:state[冷却中]
- Graph `effEndBelow`  · xy=643,605 wh=0x0 · grp=Info
- Button `btnGet`  · xy=579,542 wh=126x126 · grp=Info · gear=Disp:state[可寻访]  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=132x122 · rel→btnGet
  - Graph `effEndAbove`  · data=uiEffect=1216201 · xy=64,63 wh=0x0
  - Image `n4`  · xy=15,96 wh=100x34
  - TextField `title`  · data=text=10287----<autogen-end>----text=10287 · xy=19,93 wh=92x40
- Graph `effEndAbove`  · xy=643,604 wh=0x0 · grp=Info
- Group `Info`  · xy=579,542 wh=126x126 · grp=Searching · gear=Disp:state[冷却中,可寻访]
- TextField `TextTips3`  · xy=641,605 wh=454x72 · grp=Searching · gear=Disp:state[未解锁]
- Group `Searching`  · xy=408,500 wh=466x168 · grp=unlock · rel→
- Group `unlock`  · xy=24,62 wh=1525x949
- Graph `n249`  · xy=979,144 wh=276x552 · gear=Disp:citylist[展开] · rel→,n243
- List `n243`  → item: `ui://csytggtsnd6t26`  · xy=980,190 wh=276x506 · gear=Disp:citylist[展开] · rel→
- Button `n248`  · title=@标题 · xy=980,144 wh=274x42 · gear=Disp:citylist[展开,收起] · rel→  · ctrl: `button`[收起,展开]
  - Image `n2`  · xy=0,0 wh=274x42 · gear=Disp:button[收起,展开] · rel→n248
  - TextField `title`  · text=@标题 · xy=1,-1 wh=244x44 · gear=Disp:button[收起,展开],Color:button · rel→n248
  - Image `icon_01`  · xy=245,16 wh=16x9 · gear=Disp:button[展开]
  - Image `icon_02`  · xy=245,16 wh=16x9 · gear=Disp:button[收起]

---

## ShowProbability  `n50n2a`

- Image `n0`  · xy=0,0 wh=540x476
- Label `n6`  · xy=0,0 wh=540x38
  - Image `n5`  · xy=0,1 wh=540x36 · rel→n6
  - TextField `title`  · xy=265,4 wh=10x29 · rel→n6
- TextField `n2`  · data=text=9313----<autogen-end>---- · xy=202,3 wh=136x32 · rel→n6
- List `listText`  → item: `ui://csytggtsn50n2b`  · xy=15,42 wh=510x420

---

## ShowReward  `cjve3`

ctrl: `button`[up,down]
- extGLoader `icon`  · icon=csytggtsihbfw · xy=0,0 wh=273x40
- TextField `title`  · data=text=4015----<autogen-end>---- · xy=113,5 wh=92x32

---

## Slot  `cjve2`

ctrl: `state`[可寻访,冷却中,寻访完成,未解锁] `choose`[未选中,已选中] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n26`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[可寻访,冷却中]
- Image `n33`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[寻访完成]
- Image `n38`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[未解锁]
- TextField `n2`  · xy=85,42 wh=100x34 · grp=n6 · gear=XY:state,Color:state
- Image `n30`  · xy=82,49 wh=107x20 · grp=Getting · rel→n10
- Image `n9`  · xy=88,52 wh=14x14 · grp=Getting
- TextField `n10`  · text=12:12:12 · xy=106,44 wh=70x29 · grp=Getting
- Group `Getting`  · xy=82,44 wh=107x29 · grp=n6 · gear=Disp:state[冷却中]
- Group `n6`  · xy=0,0 wh=274x84
- Image `n27`  · xy=234,0 wh=40x84 · gear=Disp:state[寻访完成]
- Image `n28`  · xy=234,0 wh=40x84 · gear=Disp:state[可寻访,冷却中]
- Image `n29`  · xy=234,0 wh=40x84 · gear=Disp:state[可寻访,冷却中]
- Image `n36`  · xy=234,0 wh=40x84 · gear=Disp:state[未解锁]
- TextField `Free`  · data=text=3412----gearText=0,1,2,5-text_12079|text_3412|text_3744… · text=可寻访 · xy=234,1 wh=39x82 · gear=Disp:state[可寻访,冷却中,寻访完成,未解锁],Color:state,Text:state
- Image `n25`  · xy=-2,-2 wh=281x88 · gear=Disp:choose[已选中]
- Component `comRedNode`  · xy=267,7 wh=0x0 · rel→
- Image `n42`  · xy=4,4 wh=38x26 · gear=Disp:state[未解锁]

---

## SlotsList  `cjve1`

- List `n2`  → item: `ui://csytggtscjve2`  · xy=0,0 wh=278x429 · rel→

---

## TavernReward  `h6in1u`

ctrl: `ShowRate`[否,是]
- Image `n23`  · xy=-260,0 wh=1606x433 · rel→
- Label `comBg`  · data=title=4015----<autogen-end>---- · title=奖励预览 · xy=-96,-58 wh=1280x720  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→comBg
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→comBg
  - TextField `title`  · text=奖励预览 · xy=577,62 wh=124x42 · rel→comBg
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→comBg
- Button `btn1`  · data=title=1193----<autogen-end>---- · title=武将 · xy=44,70 wh=240x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=240x42 · gear=Disp:button[up] · rel→btn1
  - Image `n0`  · xy=0,-1 wh=240x42 · gear=Disp:button[down,2,3] · rel→btn1
  - TextField `title`  · text=武将 · xy=95,4 wh=48x32 · gear=Color:button · rel→btn1
  - Component `comRedPoint`  · xy=235,5 wh=0x0 · rel→btn1
- Button `btn2`  · data=title=9379----<autogen-end>---- · title=兵书 · xy=300,70 wh=240x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=240x42 · gear=Disp:button[up] · rel→btn2
  - Image `n0`  · xy=0,-1 wh=240x42 · gear=Disp:button[down,2,3] · rel→btn2
  - TextField `title`  · text=兵书 · xy=106,4 wh=26x32 · gear=Color:button · rel→btn2
  - Component `comRedPoint`  · xy=235,5 wh=0x0 · rel→btn2
- Button `btn3`  · data=title=9627----<autogen-end>---- · title=将符 · xy=556,70 wh=240x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=240x42 · gear=Disp:button[up] · rel→btn3
  - Image `n0`  · xy=0,-1 wh=240x42 · gear=Disp:button[down,2,3] · rel→btn3
  - TextField `title`  · text=将符 · xy=106,4 wh=26x32 · gear=Color:button · rel→btn3
  - Component `comRedPoint`  · xy=235,5 wh=0x0 · rel→btn3
- Button `btn4`  · data=title=9628----<autogen-end>---- · title=残卷 · xy=812,70 wh=240x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=240x42 · gear=Disp:button[up] · rel→btn4
  - Image `n0`  · xy=0,-1 wh=240x42 · gear=Disp:button[down,2,3] · rel→btn4
  - TextField `title`  · text=残卷 · xy=106,4 wh=26x32 · gear=Color:button · rel→btn4
  - Component `comRedPoint`  · xy=235,5 wh=0x0 · rel→btn4
- Group `btnPage`  · xy=44,70 wh=1008x42
- Component `rewardList`  · xy=45,119 wh=1006x430
  - Graph `n1`  · xy=0,0 wh=1006x430 · rel→rewardList
  - List `list`  → item: `ui://csytggtsohi72d`  · xy=0,0 wh=1006x430 · rel→rewardList
- Button `btnShowRate`  · xy=3,550 wh=150x50  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · gear=Disp:button[up,over] · rel→btnShowRate
  - Image `n1`  · xy=0,0 wh=50x50 · gear=Disp:button[down,selectedOver] · rel→btnShowRate
  - TextField `title`  · data=text=5213----<autogen-end>---- · xy=59,8 wh=100x34 · rel→n1
- Graph `RewardTouch`  · xy=-352,-356 wh=1588x1323 · gear=Disp:ShowRate[是] · rel→
- Component `comShowProbability`  · xy=11,80 wh=540x476 · gear=Disp:ShowRate[是]
  - Image `n0`  · xy=0,0 wh=540x476
  - Label `n6`  · xy=0,0 wh=540x38
    - Image `n5`  · xy=0,1 wh=540x36 · rel→n6
    - TextField `title`  · xy=265,4 wh=10x29 · rel→n6
  - TextField `n2`  · data=text=9313----<autogen-end>---- · xy=202,3 wh=136x32 · rel→n6
  - List `listText`  → item: `ui://csytggtsn50n2b`  · xy=15,42 wh=510x420

---

## vi/ComCityPubItem1  `k9bb2j`

ctrl: `c1`[已占领,未占领]
- Image `n176`  · xy=0,0 wh=274x154
- Image `n177`  · xy=10,13 wh=21x20
- Image `n167`  · xy=86,118 wh=14x21 · rel→txtLocation
- TextField `n168`  · data=text=12086----<autogen-end>---- · xy=57,67 wh=71x40 · rel→txtLevel
- TextField `txtLevel`  · data=text=3801----<autogen-end>---- · xy=31,67 wh=24x32
- RichTextField `txtLocation`  · xy=264,126 wh=159x32
- TextField `txtPub`  · data=text=12087----<autogen-end>---- · xy=185,84 wh=124x34 · gear=Disp:c1[已占领]
- TextField `txtName`  · data=text=1380----<autogen-end>---- · xy=185,55 wh=124x36 · gear=XY:c1
- TextField `n178`  · data=text=1532----<autogen-end>---- · xy=2,67 wh=30x32

---

## vi/Slot  `g0ov2f`

ctrl: `state`[可寻访,冷却中,寻访完成,未解锁] `choose`[未选中,已选中] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n26`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[可寻访,冷却中]
- Image `n33`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[寻访完成]
- Image `n38`  · xy=0,0 wh=274x84 · grp=n6 · gear=Disp:state[未解锁]
- TextField `n2`  · xy=135,42 wh=100x34 · grp=n6 · gear=XY:state,Color:state
- Image `n30`  · xy=82,59 wh=107x20 · grp=Getting
- Image `n9`  · xy=88,62 wh=14x14 · grp=Getting
- TextField `n10`  · text=12:12:12 · xy=106,54 wh=70x29 · grp=Getting
- Group `Getting`  · xy=82,54 wh=107x29 · grp=n6 · gear=Disp:state[冷却中]
- Group `n6`  · xy=0,0 wh=274x84
- Image `n27`  · xy=234,0 wh=40x84 · gear=Disp:state[寻访完成]
- Image `n28`  · xy=234,0 wh=40x84 · gear=Disp:state[可寻访,冷却中]
- Image `n29`  · xy=234,0 wh=40x84 · gear=Disp:state[可寻访,冷却中]
- Image `n36`  · xy=234,0 wh=40x84 · gear=Disp:state[未解锁]
- TextField `Free`  · data=text=3412----gearText=0,1,2,5-text_12079|text_3412|text_3744… · text=可寻访 · xy=124,0 wh=24x29 · gear=Disp:state[可寻访,冷却中,寻访完成,未解锁],Color:state,Text:state
- Image `n25`  · xy=-2,-2 wh=281x88 · gear=Disp:choose[已选中]
- Component `comRedNode`  · xy=267,7 wh=0x0 · rel→
- Image `n42`  · xy=4,4 wh=38x26 · gear=Disp:state[未解锁]

---

