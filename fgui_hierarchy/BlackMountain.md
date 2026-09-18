# BlackMountain  `nbsbvqh1`

## Assets

- **Atlas**: ``
- **Image**: `bg_battle_00`, `bg_bd_03`, `bg_black3`, `bg_blackdi`, `bg_build_icon`, `bg_cityranking`, `bg_hfz`, `bg_hsbtd`, `bg_jiahao`, `bg_jiaji`, `bg_jiaji2`, `bg_jianshe_xinxi`, `bg_jindutiao_jineng`, `bg_jindutiao_jineng(1)`, `bg_jineng_jindu_02`, `bg_jineng_jindu_02(1)`, `bg_kzz`, `bg_nanme`, `bg_tese`, `bg_tfdjs`, `bg_tfdjs_fenge`, `bg_tips`, `bg_tittle`, `bg_xx`, `btn_change`, `btn_dsb`, `btn_fx`, `btn_guan`, `btn_guan_di`, `btn_kai`, `btn_touxiang_zhanshou_00`, `btn_touxiang_zhanshou_hong`, `icon_box4_0`, `icon_fenghuotai`, `icon_gongchengche`, `icon_guanai`, `icon_heishanjun`, `icon_heishanjun`, `icon_hsxq`, `icon_huangjin`, `icon_main_help`, `icon_shangdui`, `icon_tuoguan`, `icon_yingzhai`, `img_hw`, `img_touxiang1`, `img_touxiang2`, `img_xz_lbx`, `jdt_1`, `jdt_bg`, `line`, `prograss_city_01`, `prograss_city_02`, `prograss_city_03`, `progress_black`, `progress_che0`, `zhiliao_di`

---

## AtkTip  `fuk51w9zo1v`

ctrl: `state`[boss出现,即将结束]
- Image `n0`  · xy=0,-254 wh=306x86 · grp=groupAppear
- Image `n5`  · data=src=ui/blackmountain/title_slcx.png----<autogen-end>---- · xy=-135,-267 wh=154x48 · grp=groupAppear
- Button `btnGo`  · xy=-132,-269 wh=265x50 · grp=groupAppear  · ctrl: `button`[up,down]
  - TextField `n5`  · data=text=12430----<autogen-end>---- · xy=265,50 wh=105x32
- Group `groupAppear`  · xy=-153,-297 wh=306x86 · gear=Disp:state[boss出现]
- Image `n8`  · xy=0,-204 wh=244x228 · grp=groupEnd
- Image `n11`  · xy=-79,-195 wh=158x10 · grp=groupEnd
- TextField `n7`  · data=text=10323----<autogen-end>---- · xy=0,-163 wh=134x36 · grp=groupEnd
- TextField `txtTime`  · data=text=3801----<autogen-end>---- · xy=0,-228 wh=70x94 · grp=groupEnd
- Group `groupEnd`  · xy=-122,-318 wh=244x228 · gear=Disp:state[即将结束]

---

## BossBlood  `125uh1w9zo25`

ctrl: `SoldierType`[盾,弓,骑] `BossType`[小boss,大boss] `Skill`[否,是] `ShouJi`[否,是] `clickOn`[否,是]
- ProgressBar `proHP`  · xy=-7,-21 wh=217x26 · grp=groupMain · gear=Size:BossType
  - Image `n0`  · xy=0,-1 wh=218x28 · rel→proHP
  - Image `bar`  · xy=1,1 wh=215x24 · rel→proHP
- TextField `n23`  · text=123456/123456(100%) · xy=-89,-22 wh=168x26 · grp=groupBlood
- Group `groupBlood`  · xy=-89,-35 wh=168x26 · grp=groupMain · gear=XY:BossType
- Image `n36`  · xy=-126,-58 wh=214x24 · grp=n39
- TextField `txtName`  · data=text=12134----<autogen-end>---- · xy=-100,-46 wh=114x32 · grp=n39
- Group `n39`  · xy=-126,-62 wh=214x32 · grp=groupMain · gear=XY:BossType
- Image `n35`  · xy=-169,-63 wh=72x62 · grp=n38
- extGLoader `imgBoss`  · data=gearIcon=0-ui://nbsbvqh1j0qo1w9zo27----<autogen-end>---- · icon=nbsbvqh1j0qo1w9zo27 · xy=-134,-32 wh=62x50 · grp=n38 · gear=Icon:BossType
- Image `n34`  · xy=-167,-61 wh=70x58 · grp=n38
- Image `n44`  · xy=-165,-58 wh=70x58 · grp=n38 · gear=Disp:clickOn[是]
- Group `n38`  · xy=-169,-63 wh=74x63 · grp=groupMain · gear=XY:BossType
- Group `groupMain`  · xy=-169,-63 wh=270x63
- Image `n40`  · xy=-176,-37 wh=44x44 · grp=n41
- extGLoader `soldier`  · data=gearIcon=0,1,2-ui://hz0pqm7ntib0ipkfrb|ui://hz0pqm7ntib0ipkf… · icon=hz0pqm7ntib0ipkfrb · xy=-158,-19 wh=30x30 · grp=n41 · gear=Icon:SoldierType
- Group `n41`  · xy=-176,-37 wh=44x44 · gear=XY:BossType
- Component `comShouJi`  · xy=-177,-67 wh=88x76 · gear=Disp:ShouJi[是],XY:BossType  · ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
  - Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
  - Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
  - Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
  - Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
  - Group `groupShouji`  · xy=10,3 wh=68x69
- ProgressBar `proSkill`  · xy=-104,-5 wh=188x5 · gear=Disp:Skill[是],Size:BossType · rel→proHP  · ctrl: `State`[准备,读条]
  - Image `bg`  · xy=0,0 wh=188x8 · rel→proSkill
  - Image `bar`  · xy=1,1 wh=93x6 · rel→proSkill
  - TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=46,23 wh=84x29 · grp=n4
  - TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=137,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
  - Group `n4`  · xy=4,8 wh=182x29 · rel→proSkill
- Graph `ClickArea`  · xy=-167,-58 wh=65x53 · rel→n38

---

## BtnGouxuan  `p79l1r`

ctrl: `button`[up,down,disable]
- Image `bg`  · xy=19,19 wh=40x40 · gear=Color:button
- Image `gou`  · xy=7,4 wh=26x26 · gear=Disp:button[down]
- Graph `n6`  · xy=2,2 wh=32x32 · gear=Disp:button[disable]

---

## Button_fanye3  `rv8q1w9zo1y`

ctrl: `button`[up,down]
- TextField `n5`  · data=text=12430----<autogen-end>---- · xy=265,50 wh=105x32

---

## Button2  `10e641w9zo19`

ctrl: `button`[up,down]
- Image `n3`  · xy=1,-1 wh=120x30
- Image `n0`  · xy=2,0 wh=74x28 · gear=Disp:button[up,2] · rel→
- Image `n1`  · xy=45,0 wh=74x28 · gear=Disp:button[down,3] · rel→
- TextField `title`  · data=text=8339----gearText=0,1-text_8340|text_8339----<autogen-en… · text=关 · xy=-21,-3 wh=120x34 · gear=XY:button,Text:button · rel→

---

## ButtonAddTroops  `ex8f49`

- Image `n63`  · xy=105,92 wh=38x38 · rel→
- TextField `title`  · data=text=2356----<autogen-end>---- · xy=105,135 wh=100x34 · rel→

---

## ButtonAssist  `vjfr1w9zo1c`

ctrl: `button`[up,down,disable] `MustAssist`[否,是]
- Image `n0`  · xy=0,0 wh=150x38 · gear=Disp:MustAssist[否] · rel→
- Image `n2`  · xy=0,0 wh=150x38 · gear=Disp:MustAssist[是] · rel→
- TextField `labelAssist`  · data=text=9224----gearText=1-text_9224-text_8327----<autogen-end>… · text=强制托管 · xy=75,19 wh=84x29 · gear=Color:MustAssist,Text:MustAssist · rel→

---

## ButtonCancel  `t47041`

- extGLoader `icon`  · icon=hz0pqm7nmzqripkfs3 · xy=0,0 wh=70x70
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,71 wh=44x29

---

## ButtonChange  `l56vn`

- Image `img`  · xy=0,0 wh=40x40

---

## ButtonCheck  `k2dh46`

- Image `n62`  · xy=20,16 wh=24x25
- TextField `n63`  · data=text=1581----<autogen-end>---- · xy=20,36 wh=44x29

---

## ButtonExit  `84m33z`

- Image `n63`  · xy=25,15 wh=30x30

---

## ButtonFunc  `t47040`

- extGLoader `icon`  · icon=nbsbvqh1nf1g1w9zo0r · xy=0,0 wh=70x70 · rel→
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,65 wh=44x29 · rel→

---

## ButtonHelp  `p79l1s`

ctrl: `button`[up,down] `IsEquipment`[否,是]
- Image `n0`  · xy=0,0 wh=120x38 · gear=Disp:button[up] · rel→
- Image `n2`  · xy=0,0 wh=120x38 · gear=Disp:button[down,3] · rel→
- TextField `n3`  · data=text=12268----gearText=1-text_6686-text_12268----<autogen-en… · text=请求援防 · xy=14,3 wh=48x32 · gear=Text:IsEquipment

---

## ButtonJoin  `t47042`

- extGLoader `icon`  · icon=hz0pqm7nsu1nipkfi2 · xy=0,0 wh=120x120
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=60,103 wh=52x34

---

## ButtonJump  `mqwe26`

- Image `n62`  · xy=0,0 wh=48x48

---

## ButtonKaiguan  `fly51w9zo0y`

ctrl: `OnOff`[未选中,已选中] `button`[,]
- Image `n4`  · xy=4,8 wh=260x32
- Image `n3`  · xy=143,9 wh=120x30
- Image `n0`  · xy=187,10 wh=74x28 · gear=Disp:OnOff[已选中]
- Image `n1`  · xy=145,10 wh=74x28 · gear=Disp:OnOff[未选中]
- TextField `Des`  · data=text=8340----gearText=1-text_8339-text_8340----<autogen-end>… · text=关 · xy=168,8 wh=24x29 · gear=XY:OnOff,Color:OnOff,Text:OnOff
- TextField `title`  · data=text=8326----<autogen-end>---- · xy=30,8 wh=92x32

---

## ButtonListTab  `ukrn1w9zo0m`

ctrl: `button`[up,down,reverse]
- TextField `title`  · data=text=1306----<autogen-end>---- · xy=40,18 wh=44x29 · rel→
- Image `icon_01`  · xy=64,14 wh=16x10 · gear=Disp:button[up,reverse] · rel→title
- Image `icon_02`  · xy=64,14 wh=16x10 · gear=Disp:button[down] · rel→title

---

## ButtonReward  `orgk4c`

- Image `icon`  · xy=0,0 wh=70x70
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=35,65 wh=44x29

---

## ButtonShare  `mqwe27`

- Image `n63`  · xy=24,24 wh=48x48

---

## ButtonStart  `t47043`

- extGLoader `icon`  · icon=hz0pqm7nsu1nipkfi2 · xy=0,0 wh=120x120
- TextField `title`  · data=text=1291----<autogen-end>---- · xy=60,103 wh=52x34

---

## ButtonTeamCancel  `p79l1o`

ctrl: `button`[up,down]
- Image `img`  · xy=17,50 wh=34x100 · rel→
- TextField `n6`  · data=text=1043----<autogen-end>---- · xy=5,21 wh=24x58 · rel→

---

## ButtonTeamKick  `p79l1p`

ctrl: `button`[up,down]
- Image `img`  · xy=0,0 wh=34x100 · rel→
- TextField `n6`  · data=text=7378----<autogen-end>---- · xy=5,20 wh=24x60 · rel→

---

## ChangeCaptain  `b3tj1w9zo0z`

- Label `comBg`  · data=title=8361----<autogen-end>---- · title=更换队长 · xy=-185,-77 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→comBg
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→comBg
  - TextField `title`  · text=更换队长 · xy=592,82 wh=94x42 · rel→comBg
  - Button `close`  · xy=1030,68 wh=68x68 · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→comBg
- Graph `n209`  · xy=455,81 wh=852x36 · grp=groupTitle
- TextField `n210`  · data=text=8362----<autogen-end>---- · xy=35,81 wh=144x29 · grp=groupTitle
- TextField `txtTeamPlayer`  · data=text=3801----<autogen-end>---- · xy=175,81 wh=22x29 · grp=groupTitle
- TextField `n218`  · data=text=7237----<autogen-end>---- · xy=196,81 wh=24x29 · grp=groupTitle · rel→txtTeamPlayer
- TextField `n211`  · data=text=8364----<autogen-end>---- · xy=879,81 wh=164x29 · grp=groupTitle
- Group `groupTitle`  · xy=29,63 wh=852x36
- List `listPlayer`  → item: `ui://nbsbvqh1b3tj1w9zo10`  · xy=455,103 wh=852x370
- Button `n220`  · data=title=6836----<autogen-end>---- · title=更换 · xy=455,519 wh=238x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→n220
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→n220
  - TextField `title`  · text=更换 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→n220

---

## ComBlackMountainList  `o24x4f`

- Image `n87`  · xy=415,48 wh=830x96
- TextField `txtLv`  · data=text=3795----<autogen-end>---- · xy=44,48 wh=17x36 · grp=groupLv
- TextField `n92`  · data=text=1532----<autogen-end>---- · xy=66,48 wh=30x36 · grp=groupLv
- Group `groupLv`  · xy=36,30 wh=45x36
- TextField `txtSuggestSoldier`  · data=text=12427----<autogen-end>---- · xy=186,36 wh=84x29
- TextField `txtSuggestTroops`  · text=24000 · xy=195,61 wh=55x29 · grp=groupSuggestTroops
- TextField `n96`  · data=text=2117----<autogen-end>---- · xy=215,61 wh=44x29 · grp=groupSuggestTroops
- Group `groupSuggestTroops`  · xy=140,46 wh=97x29 · rel→txtSuggestSoldier
- TextField `txtDist`  · text=120 · xy=445,36 wh=32x29 · grp=groupDist
- TextField `n99`  · data=text=5600----<autogen-end>---- · xy=471,36 wh=24x29 · grp=groupDist
- Group `groupDist`  · xy=429,21 wh=54x29 · rel→txtLocation
- RichTextField `txtLocation`  · text=江东(1221,2121) · xy=457,61 wh=137x29
- TextField `txtTime`  · xy=295,48 wh=24x29 · grp=groupTime
- TextField `n103`  · data=text=8174----<autogen-end>---- · xy=327,48 wh=44x29 · grp=groupTime
- Group `groupTime`  · xy=283,33 wh=66x29 · rel→n87
- Image `n105`  · xy=577,48 wh=27x28 · grp=groupJoinLimit
- TextField `n106`  · data=text=8176----<autogen-end>---- · xy=608,48 wh=24x29 · grp=n109 · rel→txtJoinLimit
- TextField `txtJoinLimit`  · data=text=3801----<autogen-end>---- · xy=628,48 wh=22x29 · grp=n109
- TextField `n108`  · data=text=8177----<autogen-end>---- · xy=650,48 wh=24x29 · grp=n109
- Group `n109`  · xy=584,33 wh=66x29 · grp=groupJoinLimit
- Group `groupJoinLimit`  · xy=563,33 wh=87x29 · rel→n87
- Button `btnJump`  · data=title=1088----<autogen-end>---- · title=前往 · xy=743,50 wh=144x48  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnJump
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→btnJump
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→btnJump
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=前往 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnJump
  - Component `comRedPoint`  · xy=142,3 wh=0x0

---

## ComDefendInfo  `p79l1q`

ctrl: `color`[红色,蓝色,绿色,紫色,白色] `InfoType`[我方部队,部队数量,营寨数量,援防部队,兵力总数,屯兵数量] `IsEquipment`[否,是] `MainCamp`[否,是] `TipsBtn`[否,是] `MyTroops`[不展示,展示]
- Graph `imgInfo`  · xy=40,20 wh=490x36 · grp=groupEnter
- Image `imgBg`  · xy=20,20 wh=40x40 · grp=groupEnter
- extGLoader `imgIcon`  · data=gearIcon=2,26-ui://hz0pqm7n6ub2ipkfpb|ui://hz0pqm7nuy8blm8a4… · icon=hz0pqm7ndi2zipkfnz · xy=20,20 wh=27x28 · grp=groupEnter · gear=Icon:InfoType
- TextField `labelTitle`  · data=text=7500----gearText=1,2,4,26-text_5719|text_12423|text_237… · text=我方部曲： · xy=50,20 wh=104x29 · grp=groupEnter · gear=Disp:InfoType[我方部队,部队数量,营寨数量,兵力总数,屯兵数量],Text:InfoType
- TextField `labelTitle1`  · data=text=12424----gearText=1-text_5354-text_12424----<autogen-en… · text=援防部曲： · xy=50,20 wh=84x29 · grp=groupEnter · gear=Disp:InfoType[援防部队],Text:IsEquipment
- TextField `txtNum`  · xy=154,20 wh=54x29 · grp=groupEnter · rel→labelTitle
- TextField `labelMyTroops`  · data=text=6133----<autogen-end>---- · xy=526,20 wh=144x29 · grp=groupMyTroops
- Button `btnMyTroops`  · xy=364,19 wh=36x36 · grp=groupMyTroops  · ctrl: `button`[up,down,disable]
  - Image `bg`  · xy=19,19 wh=40x40 · gear=Color:button
  - Image `gou`  · xy=7,4 wh=26x26 · gear=Disp:button[down]
  - Graph `n6`  · xy=2,2 wh=32x32 · gear=Disp:button[disable]
- Group `groupMyTroops`  · xy=346,1 wh=180x36 · grp=groupEnter · gear=Disp:MyTroops[展示]
- Button `btnHelp`  · data=title=6686----<autogen-end>---- · title=请求进驻 · xy=470,20 wh=120x38 · grp=groupEnter · gear=Disp:InfoType[援防部队]  · ctrl: `button`[up,down] `IsEquipment`[否,是]
  - Image `n0`  · xy=0,0 wh=120x38 · gear=Disp:button[up] · rel→btnHelp
  - Image `n2`  · xy=0,0 wh=120x38 · gear=Disp:button[down,3] · rel→btnHelp
  - TextField `n3`  · data=text=12268----gearText=1-text_6686-text_12268----<autogen-en… · text=请求援防 · xy=14,3 wh=48x32 · gear=Text:IsEquipment
- TextField `txtTroopsLimit1`  · data=text=6604----<autogen-end>---- · xy=223,20 wh=124x29 · grp=groupNum2
- TextField `txtTroopsLimitCount1`  · xy=347,20 wh=30x29 · grp=groupNum2 · rel→txtTroopsLimit1
- Group `groupNum2`  · xy=223,5 wh=157x29 · grp=groupEnter · gear=Disp:InfoType[援防部队],Disp2:MainCamp
- Button `btnTips`  · xy=197,-8 wh=56x56 · grp=groupEnter · gear=Disp:TipsBtn[是] · rel→txtNum  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnTips
- Group `groupEnter`  · xy=0,-8 wh=530x56

---

## ComKillRank  `b5zx1w9zo0l`

ctrl: `IfMe`[否,是] `RankIcon`[第一名,第二名,第三名,第四名+]
- Image `n177`  · xy=260,35 wh=520x70
- Graph `effPointBg`  · xy=50,37 wh=0x0
- Image `n186`  · xy=19,8 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n187`  · xy=18,8 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n188`  · xy=18,9 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=46,38 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=46,37 wh=0x0
- Component `comPlayer`  · xy=110,35 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comPlayer
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comPlayer
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comPlayer
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=139,34 wh=124x29 · gear=Color:IfMe
- TextField `txtKill`  · xy=332,27 wh=91x32
- TextField `txtKillPercent`  · xy=332,47 wh=38x29
- TextField `txtDefend`  · xy=451,27 wh=91x32
- TextField `txtDefendPercent`  · xy=451,47 wh=38x29

---

## ComNpcBanditRewardList  `ihf81w9zo1j`

- List `listResident`  → item: `ui://8j9fnm87d8vw7s`  · xy=0,0 wh=390x108 · rel→
- Graph `n3`  · xy=0,0 wh=276x76 · rel→

---

## ComPlayer  `b3tj1w9zo10`

ctrl: `Choose`[否,是]
- Image `n112`  · xy=426,53 wh=852x104 · gear=Disp:Choose[否]
- Image `n125`  · xy=0,0 wh=852x104 · gear=Disp:Choose[是]
- Component `comPlayer`  · xy=58,52 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comPlayer
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comPlayer
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comPlayer
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=94,52 wh=148x34
- List `listTeam`  → item: `ui://8j9fnm87uszo7v`  · xy=178,0 wh=552x106
- Graph `n116`  · xy=255,52 wh=1x84
- Image `n117`  · xy=668,33 wh=30x30
- TextField `n119`  · data=text=5719----<autogen-end>---- · xy=682,32 wh=104x29
- TextField `txtTeam`  · data=text=3796----<autogen-end>---- · xy=776,33 wh=14x29
- Image `n118`  · xy=668,72 wh=33x32
- TextField `n120`  · data=text=8363----<autogen-end>---- · xy=682,72 wh=104x29
- TextField `txtTroops`  · xy=776,72 wh=64x29
- Graph `rangeClick`  · xy=0,0 wh=852x104

---

## ComProdUStra  `ihf81w9zo1k`

ctrl: `SType`[烽火台保护,城池关隘保护,发预备兵,增加溃败移速,征兵加速,加攻城值,烽火台耐久恢复]
- Image `n16`  · xy=0,0 wh=168x30
- extGLoader `n34`  · data=gearIcon=0,1,2,3,4,12,13-ui://nbsbvqh1ihf81w9zo1m|ui://nbsbv… · icon=nbsbvqh1ihf81w9zo1m · xy=0,0 wh=28x28 · gear=Icon:SType
- TextField `txtName`  · data=text=11680----<autogen-end>---- · xy=34,15 wh=84x29
- TextField `txtCnt`  · data=text=3794----<autogen-end>---- · xy=156,15 wh=14x29

---

## ComRankHead  `w4l41w9zo28`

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

## ComRankItem  `y5dr1w9zo23`

ctrl: `RankIcon`[第一名,第二名,第三名,第四名+] `IfMe`[否,是]
- Image `n180`  · xy=503,42 wh=1006x84
- Graph `effPointBg`  · xy=104,45 wh=0x0
- Image `n188`  · xy=77,15 wh=56x56 · gear=Disp:RankIcon[第三名]
- Image `n189`  · xy=76,15 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n190`  · xy=76,16 wh=56x56 · gear=Disp:RankIcon[第一名]
- TextField `txtRank`  · xy=104,45 wh=28x34 · gear=Color:RankIcon
- Graph `effPoint`  · xy=104,44 wh=0x0
- Component `comHead`  · xy=315,42 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comHead
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHead
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHead
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtPlayer`  · data=text=1041----<autogen-end>---- · xy=350,42 wh=124x29 · gear=Color:IfMe
- TextField `txtFight`  · xy=773,42 wh=93x29 · rel→

---

## ComRankList  `y5dr1w9zo22`

- Graph `n195`  · xy=0,0 wh=1006x390 · rel→
- List `listRank`  → item: `ui://nbsbvqh1y5dr1w9zo23`  · xy=0,0 wh=1006x390 · rel→

---

## ComRankMe  `y5dr1w9zo24`

ctrl: `Rank`[第一名,第二名,第三名,第四名+]
- Image `n203`  · xy=0,0 wh=1006x85
- Graph `effPointBgKill`  · xy=104,45 wh=0x0 · grp=groupRankKill
- Image `n188`  · xy=77,16 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第三名]
- Image `n189`  · xy=76,16 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第二名]
- Image `n190`  · xy=76,17 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第一名]
- TextField `txtRankKill`  · xy=104,46 wh=28x34 · grp=groupRankKill · gear=Color:Rank
- Graph `effPointKill`  · xy=104,45 wh=0x0 · grp=groupRankKill
- Group `groupRankKill`  · xy=76,16 wh=57x57
- Component `comHeadKill`  · xy=313,42 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comHeadKill
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHeadKill
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHeadKill
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=348,42 wh=124x29
- TextField `txtFight`  · xy=772,42 wh=93x29

---

## ComReward  `itqq1w9zo0w`

- Image `n112`  · xy=426,53 wh=852x104
- TextField `txtName`  · xy=116,53 wh=124x34
- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=218,0 wh=686x106

---

## ComShouji  `lvcp1w9zo2f`

ctrl: `teamCnt`[单部曲,多部曲] `type`[我方未参与,我方参与]
- Image `shang`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Disp2:type
- Image `xia`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Disp2:type
- Image `you`  · xy=33,3 wh=22x16 · grp=groupShouji · gear=Disp:teamCnt[单部曲],Look:type,Disp2:type
- Image `zuo`  · xy=10,4 wh=68x68 · grp=groupShouji · gear=Disp:teamCnt[多部曲],Color:type,Disp2:type
- Group `groupShouji`  · xy=10,3 wh=68x69

---

## ComTeamList  `o24x4d`

ctrl: `JoinMax`[否,是] `Captain`[本人,盟友] `IfStart`[组队中,讨伐中,等待中]
- Image `n64`  · xy=415,48 wh=830x96
- TextField `txtLv`  · data=text=3795----<autogen-end>---- · xy=45,48 wh=17x36 · grp=groupLv
- TextField `n69`  · data=text=1532----<autogen-end>---- · xy=67,48 wh=30x36 · grp=groupLv
- Group `groupLv`  · xy=37,30 wh=45x36
- Component `comCaptain`  · xy=170,41 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comCaptain
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comCaptain
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comCaptain
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtCaptain`  · data=text=1041----<autogen-end>---- · xy=170,79 wh=124x29 · gear=Color:Captain
- TextField `txtSuggestSoldier`  · data=text=12427----<autogen-end>---- · xy=305,36 wh=84x29
- TextField `txtSuggestTroops`  · text=24000 · xy=312,61 wh=55x29 · grp=groupSuggestTroops
- TextField `n75`  · data=text=2117----<autogen-end>---- · xy=332,61 wh=44x29 · grp=groupSuggestTroops
- Group `groupSuggestTroops`  · xy=257,46 wh=97x29 · rel→txtSuggestSoldier
- TextField `txtTroopsNow`  · data=text=3801----<autogen-end>---- · xy=580,50 wh=22x29 · grp=groupTroopsNum · gear=Color:JoinMax
- TextField `n79`  · data=text=3221----<autogen-end>---- · xy=595,50 wh=12x29 · grp=groupTroopsNum
- TextField `txtTroopsMax`  · data=text=3801----<autogen-end>---- · xy=610,50 wh=22x29 · grp=groupTroopsNum
- Group `groupTroopsNum`  · xy=569,35 wh=52x29
- TextField `txtDist`  · text=120 · xy=443,36 wh=32x29 · grp=groupDist
- TextField `n83`  · data=text=5600----<autogen-end>---- · xy=469,36 wh=24x29 · grp=groupDist
- Group `groupDist`  · xy=427,21 wh=54x29
- RichTextField `txtLocation`  · text=江东(1221,2121) · xy=455,61 wh=137x29
- Button `btnDetail`  · data=title=1581----<autogen-end>---- · title=详情 · xy=743,60 wh=144x48  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=144x48 · gear=Disp:Button[up,down] · rel→btnDetail
  - TextField `title`  · text=详情 · xy=8,7 wh=129x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnDetail
  - Component `comRedPoint`  · xy=140,3 wh=0x0 · rel→btnDetail
- TextField `n87`  · data=text=6411----gearText=1,3-text_6939|text_6411-text_8200----<… · text=组队中 · xy=671,22 wh=44x29 · gear=Color:IfStart,Text:IfStart
- TextField `txtTime`  · xy=813,22 wh=75x29 · gear=Color:IfStart

---

## ComTeamPanel  `k2dh48`

ctrl: `Join`[否,是] `Relation`[我方,敌方,同盟] `Captain`[本人,盟友,敌对,同盟] `State`[组队中,讨伐中,等待期]
- Image `n175`  · xy=0,0 wh=580x85
- extGLoader `n176`  · icon=hz0pqm7npvh9lm8a3q · xy=76,40 wh=380x492
- Image `n197`  · xy=76,70 wh=122x22 · rel→txtUnionName
- TextField `txtUnionName`  · data=text=1042----<autogen-end>---- · xy=76,68 wh=124x29 · gear=Color:Relation
- TextField `txtCombat`  · data=text=6411----gearText=0,1,2-text_8200|text_6939|text_6411---… · text=组队中 · xy=448,31 wh=44x29 · grp=n199 · gear=Color:State,Text:State
- TextField `txtTime`  · xy=448,52 wh=75x29 · grp=n199 · gear=Color:State
- Group `n199`  · xy=410,17 wh=75x50 · rel→n175
- Image `n182`  · xy=0,0 wh=91x26 · grp=groupJoin
- TextField `n183`  · data=text=8199----<autogen-end>---- · xy=2,-1 wh=76x26 · grp=groupJoin
- Group `groupJoin`  · xy=0,-1 wh=91x27 · gear=Disp:Join[是]
- Component `comCaptain`  · xy=215,34 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
  - Image `bg`  · xy=0,0 wh=110x110 · rel→comCaptain
  - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comCaptain
    - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
    - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
  - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comCaptain
  - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
  - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
  - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
- TextField `txtCaptain`  · data=text=1041----<autogen-end>---- · xy=215,68 wh=124x29 · gear=Color:Captain
- TextField `txtTroopsNow`  · data=text=3801----<autogen-end>---- · xy=320,42 wh=22x29 · grp=groupTroopsNum
- TextField `n188`  · data=text=3221----<autogen-end>---- · xy=335,42 wh=12x29 · grp=groupTroopsNum
- TextField `txtTroopsMax`  · data=text=3801----<autogen-end>---- · xy=350,42 wh=22x29 · grp=groupTroopsNum
- Group `groupTroopsNum`  · xy=309,27 wh=52x29
- Button `btnCheck`  · xy=539,42 wh=40x50 · gear=Disp:Relation[我方]
  - Image `n62`  · xy=20,16 wh=24x25
  - TextField `n63`  · data=text=1581----<autogen-end>---- · xy=20,36 wh=44x29

---

## ComTroopsInfo  `84m33y`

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

## ComUnionReward  `l7pe1w9zo2q`

ctrl: `type`[联盟计策,联盟拍卖道具,联盟气象令] `prodStragem`[隐藏,显示]
- Graph `n0`  · xy=1,0 wh=360x88 · grp=groupProdUStra
- Image `n1`  · xy=181,14 wh=360x28 · grp=groupProdUStra
- TextField `n2`  · data=text=9997----<autogen-end>---- · xy=181,15 wh=124x29 · grp=groupProdUStra
- List `listProdUStra`  → item: `ui://nbsbvqh1ihf81w9zo1k`  · xy=10,32 wh=342x51 · grp=groupProdUStra
- Group `groupProdUStra`  · xy=1,0 wh=360x88 · gear=Disp:type[联盟计策] · rel→
- Graph `n6`  · xy=1,0 wh=360x86 · grp=groupWeather
- Image `n7`  · xy=181,14 wh=360x28 · grp=groupWeather
- Component `ItemWeather`  · xy=133,4 wh=106x106 · grp=groupWeather  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→ItemWeather
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `n9`  · data=text=10735----<autogen-end>---- · xy=181,15 wh=144x29 · grp=groupWeather
- Group `groupWeather`  · xy=1,0 wh=360x110 · gear=Disp:type[联盟气象令] · rel→
- Graph `n11`  · xy=1,-1 wh=360x85 · grp=groupAuction
- Image `n12`  · xy=181,13 wh=360x30 · grp=groupAuction
- TextField `n13`  · data=text=10171----<autogen-end>---- · xy=181,14 wh=184x29 · grp=groupAuction · rel→
- List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=6,33 wh=869x116 · grp=groupAuction
- Group `groupAuction`  · xy=1,-2 wh=874x151 · gear=Disp:type[联盟拍卖道具] · rel→
- Image `n17`  · xy=275,0 wh=70x27 · gear=Disp:prodStragem[显示]
- TextField `n16`  · data=text=13808----<autogen-end>---- · xy=334,13 wh=48x32 · gear=Disp:prodStragem[显示]

---

## CreateTeam  `b4ox44`

ctrl: `Create`[否,是] `NoReward`[否,是]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `clickbg`  · xy=0,0 wh=1280x720 · rel→
- Graph `mask`  · xy=1280,360 wh=590x720 · rel→
- TextField `labelTitle`  · data=text=8167----<autogen-end>---- · xy=731,64 wh=148x49 · grp=groupName
- Image `imgTitle`  · xy=729,90 wh=530x6 · grp=groupName
- TextField `n429`  · data=text=8215----<autogen-end>---- · xy=1144,72 wh=184x29 · grp=groupRewardNum
- TextField `txtRewardNum`  · data=text=3792----<autogen-end>---- · xy=1232,72 wh=12x29 · grp=groupRewardNum · gear=Color:NoReward
- Group `groupRewardNum`  · xy=1052,57 wh=186x29 · grp=groupName · rel→imgTitle
- Group `groupName`  · xy=729,39 wh=530x53 · grp=groupMain
- Image `n337`  · xy=731,102 wh=530x85 · grp=groupBase
- TextField `txtName`  · xy=843,107 wh=136x42 · grp=groupBase
- Image `n327`  · xy=839,164 wh=350x24 · grp=groupSuggest
- Image `n328`  · xy=854,164 wh=30x30 · grp=groupSuggest
- TextField `labelSuggest`  · data=text=8151----<autogen-end>---- · xy=865,164 wh=144x29 · grp=groupSuggest
- TextField `txtSuggestSoldier`  · data=text=12425----<autogen-end>---- · xy=1042,164 wh=84x29 · grp=groupSuggest
- TextField `txtSuggestTroops`  · text=24000 · xy=1117,164 wh=55x29 · grp=groupSuggest
- TextField `n426`  · data=text=2117----<autogen-end>---- · xy=1163,165 wh=44x29 · grp=groupSuggest · rel→txtSuggestTroops
- Group `groupSuggest`  · xy=839,149 wh=350x30 · grp=groupBase
- Image `n433`  · xy=748,104 wh=82x82 · grp=groupBase
- Image `n434`  · xy=757,112 wh=60x60 · grp=groupBase
- TextField `n435`  · data=text=2126----<autogen-end>---- · xy=789,171 wh=64x29 · grp=groupBase
- Group `groupBase`  · xy=731,102 wh=530x85 · grp=groupMain
- TextField `n339`  · data=text=7501----<autogen-end>---- · xy=731,219 wh=124x34 · grp=groupBlack
- Graph `n341`  · xy=731,251 wh=526x1 · grp=groupBlack
- Image `n343`  · xy=749,279 wh=36x36 · grp=groupBoss
- Graph `n345`  · xy=766,262 wh=490x34 · grp=groupBoss
- TextField `n344`  · data=text=8170----<autogen-end>---- · xy=768,279 wh=84x29 · grp=groupBoss
- Label `comSoldierIcon`  · xy=1033,279 wh=26x26 · grp=groupBossAttr  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `txtBossSoldier`  · data=text=5480----<autogen-end>---- · xy=1043,279 wh=84x29 · grp=groupBossAttr
- Image `n350`  · xy=1167,279 wh=33x32 · grp=groupBossAttr
- TextField `txtBossBlood`  · text=999999 · xy=1179,279 wh=64x29 · grp=groupBossAttr
- Group `groupBossAttr`  · xy=1020,263 wh=223x32 · grp=groupBoss
- Group `groupBoss`  · xy=731,261 wh=525x36 · grp=groupBlackInfo
- Image `n353`  · xy=749,320 wh=36x36 · grp=groupPatrol
- Graph `n354`  · xy=766,303 wh=490x34 · grp=groupPatrol
- TextField `n355`  · data=text=8171----<autogen-end>---- · xy=768,320 wh=84x29 · grp=groupPatrol
- Image `n362`  · xy=1033,320 wh=30x30 · grp=groupPatrolAttr
- TextField `txtTroops`  · data=text=3801----<autogen-end>---- · xy=1043,320 wh=22x29 · grp=groupPatrolAttr
- TextField `n363`  · data=text=8177----<autogen-end>---- · xy=1064,320 wh=24x29 · grp=groupPatrolAttr · rel→txtTroops
- Image `n358`  · xy=1167,320 wh=33x32 · grp=groupPatrolAttr
- TextField `txtSoldier`  · text=999999 · xy=1179,320 wh=64x29 · grp=groupPatrolAttr
- Group `groupPatrolAttr`  · xy=1018,304 wh=225x32 · grp=groupPatrol
- Group `groupPatrol`  · xy=731,302 wh=525x36 · grp=groupBlackInfo
- Group `groupBlackInfo`  · xy=731,261 wh=525x77 · grp=groupBlack
- Group `groupBlack`  · xy=731,219 wh=526x119 · grp=groupMain
- TextField `n379`  · data=text=8172----<autogen-end>---- · xy=731,370 wh=100x34 · grp=groupTeam
- Graph `n380`  · xy=731,402 wh=526x1 · grp=groupTeam
- Image `n381`  · xy=749,430 wh=36x36 · grp=groupTime
- Graph `n382`  · xy=766,414 wh=490x34 · grp=groupTime
- TextField `n383`  · data=text=8173----<autogen-end>---- · xy=768,431 wh=84x29 · grp=groupTime
- TextField `txtTime`  · xy=1201,431 wh=24x29 · grp=groupTime
- TextField `n402`  · data=text=8174----<autogen-end>---- · xy=1243,431 wh=44x29 · grp=groupTime
- Image `n438`  · xy=735,415 wh=30x30 · grp=groupTime
- Group `groupTime`  · xy=731,412 wh=525x36 · grp=groupTeamInfo
- Image `n410`  · xy=749,471 wh=36x36 · grp=groupJoinLimit
- Graph `n411`  · xy=766,455 wh=490x34 · grp=groupJoinLimit
- TextField `n412`  · data=text=8175----<autogen-end>---- · xy=768,472 wh=84x29 · grp=groupJoinLimit
- TextField `n416`  · data=text=8176----<autogen-end>---- · xy=1201,472 wh=24x29 · grp=groupJoinLimit · rel→txtJoinLimit
- TextField `txtJoinLimit`  · data=text=3801----<autogen-end>---- · xy=1219,472 wh=22x29 · grp=groupJoinLimit
- TextField `n414`  · data=text=8177----<autogen-end>---- · xy=1243,472 wh=24x29 · grp=groupJoinLimit
- Image `n437`  · xy=734,456 wh=30x30 · grp=groupJoinLimit
- Group `groupJoinLimit`  · xy=731,453 wh=525x36 · grp=groupTeamInfo
- Image `n417`  · xy=749,512 wh=36x36 · grp=groupDist
- Graph `n418`  · xy=766,496 wh=490x34 · grp=groupDist
- TextField `n419`  · data=text=1865----<autogen-end>---- · xy=768,513 wh=44x29 · grp=groupDist
- TextField `n420`  · xy=1201,513 wh=10x29 · grp=groupDist
- TextField `txtDist`  · data=text=3801----<autogen-end>---- · xy=1219,513 wh=22x29 · grp=groupDist
- TextField `n422`  · data=text=5600----<autogen-end>---- · xy=1243,513 wh=24x29 · grp=groupDist
- Image `n436`  · xy=740,500 wh=16x24 · grp=groupDist
- Group `groupDist`  · xy=731,494 wh=525x36 · grp=groupTeamInfo
- Group `groupTeamInfo`  · xy=731,412 wh=525x118 · grp=groupTeam
- Group `groupTeam`  · xy=731,370 wh=526x160 · grp=groupMain
- Group `groupMain`  · xy=729,39 wh=532x490 · rel→
- TextField `n323`  · data=text=8747----<autogen-end>---- · xy=1119,570 wh=264x29 · grp=groupAutoFight · gear=Disp:Create[否]
- Button `btnAutoFight`  · xy=1134,570 wh=60x60 · grp=groupAutoFight · gear=Disp:Create[否]  · ctrl: `button`[up,down] `gray`[正常,变灰]
  - Image `bg`  · xy=10,10 wh=40x40 · rel→n5,btnAutoFight
  - Image `gou`  · xy=12,13 wh=42x30 · gear=Disp:button[down],Look:gray · rel→bg,btnAutoFight
  - Graph `n5`  · xy=0,0 wh=60x60 · gear=Disp:gray[变灰]
- Group `groupAutoFight`  · xy=855,540 wh=309x60 · grp=groupBottom
- Button `btnCreate`  · data=title=8262----<autogen-end>---- · title=发起 · xy=730,590 wh=526x68 · grp=groupBottom · gear=Disp:Create[否]  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=526x68 · gear=Disp:Button[disable] · rel→btnCreate
  - Image `btn_yellow_00`  · xy=0,0 wh=526x68 · gear=Disp:Button[up,down] · rel→btnCreate
  - TextField `title`  · text=发起 · xy=263,34 wh=496x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=513,12 wh=0x0 · rel→btnCreate
- Group `groupBottom`  · xy=730,540 wh=526x118 · rel→

---

## Home  `orgk4b`

ctrl: `Tab`[组队列表,黑山军列表] `NoTeam`[否,是] `NoReward`[否,是] `Unlock`[否,是] `HideTitle`[否,是]
trans: `in`
- Image `imgBg`  · xy=640,400 wh=1600x960
- Label `comTtile`  · data=title=8220----<autogen-end>---- · title=共讨黑山 · xy=640,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→comTtile
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→comTtile
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=共讨黑山 · xy=122,6 wh=88x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=234,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→comTtile
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→comTtile  · ctrl: `button`[up,down,over,selectedOver]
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
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→comTtile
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
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→comTtile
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
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→comTtile
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→comTtile
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→comTtile  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→comTtile  · ctrl: `button`[up,down]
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
  - Group `groupUnion`  · xy=1259,26 wh=0x0 · rel→comTtile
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
  - Group `groupContri`  · xy=707,0 wh=524x56 · gear=Disp:resources[贡献商店] · rel→comTtile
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
  - Group `groupSteel`  · xy=1255,26 wh=0x0 · rel→comTtile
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
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→comTtile
  - Image `n192`  · xy=1104,14 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,-2 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,25 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,6 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,3 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→comTtile
  - Image `n259`  · xy=904,14 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,25 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,3 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,3 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,3 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→comTtile
  - Image `n229`  · xy=1104,14 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,25 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,-2 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,6 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,4 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[赛季商店] · rel→comTtile
  - Image `n242`  · xy=1103,13 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,23 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,9 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,3 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,3 wh=172x44 · gear=Disp:resources[星石] · rel→comTtile
  - Image `n267`  · xy=1060,13 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,4 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,-2 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,8 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,-2 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→comTtile
- Image `n125`  · xy=34,102 wh=376x564 · grp=groupMain
- Image `n225`  · data=src=ui/blackmountain/title_gths.png----<autogen-end>---- · xy=60,435 wh=326x78 · grp=groupMain
- Graph `n133`  · xy=223,532 wh=348x37 · grp=n253
- TextField `n134`  · data=text=8215----<autogen-end>---- · xy=220,532 wh=220x34 · grp=groupRewardNum
- TextField `txtRewardNum`  · data=text=3792----<autogen-end>---- · xy=327,532 wh=14x34 · grp=groupRewardNum · gear=Color:NoReward
- Group `groupRewardNum`  · xy=110,515 wh=224x34 · grp=n253 · rel→n133
- Group `n253`  · xy=49,514 wh=348x37 · grp=groupBase · gear=Disp:Unlock[是]
- Graph `n130`  · xy=49,553 wh=348x90 · grp=groupBase
- Button `btnReward`  · data=title=1886----<autogen-end>---- · title=奖励 · xy=54,562 wh=70x70 · grp=groupBase
  - Image `icon`  · xy=0,0 wh=70x70
  - TextField `title`  · data=text=1291----<autogen-end>---- · text=奖励 · xy=35,65 wh=44x29
- List `listShowReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=128,561 wh=374x106 · grp=groupBase
- Group `groupBase`  · xy=49,514 wh=453x153 · grp=groupMain
- Button `btnTeamList`  · data=title=8221----<autogen-end>---- · title=组队列表 · xy=421,102 wh=410x42 · grp=groupTitle  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=410x42 · gear=Disp:button[up] · rel→btnTeamList
  - Image `n0`  · xy=0,-1 wh=410x42 · gear=Disp:button[down,2,3] · rel→btnTeamList
  - TextField `title`  · text=组队列表 · xy=169,4 wh=70x32 · gear=Color:button · rel→btnTeamList
  - Component `comRedPoint`  · xy=405,5 wh=0x0 · rel→btnTeamList
- Button `btnBlackMountain`  · data=title=8222----<autogen-end>---- · title=黑山军列表 · xy=841,102 wh=410x42 · grp=groupTitle  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=410x42 · gear=Disp:button[up] · rel→btnBlackMountain
  - Image `n0`  · xy=0,-1 wh=410x42 · gear=Disp:button[down,2,3] · rel→btnBlackMountain
  - TextField `title`  · text=黑山军列表 · xy=158,4 wh=92x32 · gear=Color:button · rel→btnBlackMountain
  - Component `comRedPoint`  · xy=405,5 wh=0x0 · rel→btnBlackMountain
- Graph `n144`  · xy=836,170 wh=830x36 · grp=groupTab
- Graph `range`  · xy=422,155 wh=160x30 · grp=groupTab · gear=Size:Tab
- Button `btnLvTab`  · data=title=8223----<autogen-end>---- · title=黑山等级 · xy=470,170 wh=120x36 · grp=groupTab · rel→title  · ctrl: `button`[up,down,reverse] `bg`[无底,有底] `state`[未筛选,降序,升序]
  - Image `bg_list_title`  · xy=0,0 wh=120x36 · gear=Disp:bg[有底] · rel→btnLvTab
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=黑山等级 · xy=28,3 wh=64x29 · gear=Color:button · rel→btnLvTab
  - Image `icon_01`  · xy=94,10 wh=21x18 · gear=Disp:state[未筛选] · rel→title
  - Image `icon_02`  · xy=94,10 wh=21x18 · gear=Disp:state[降序] · rel→title
  - Image `icon_03`  · xy=94,10 wh=21x18 · gear=Disp:state[升序] · rel→title
- TextField `n145`  · data=text=2688----<autogen-end>---- · xy=592,170 wh=64x29 · grp=groupTab · gear=Disp:Tab[组队列表]
- TextField `n146`  · data=text=8225----<autogen-end>---- · xy=726,170 wh=84x29 · grp=groupTab · rel→range
- Button `btnDistTab`  · data=title=8224----<autogen-end>---- · title=坐标距离 · xy=870,170 wh=140x36 · grp=groupTab · rel→title  · ctrl: `button`[up,down,reverse] `bg`[无底,有底] `state`[未筛选,降序,升序]
  - Image `bg_list_title`  · xy=0,0 wh=140x36 · gear=Disp:bg[有底] · rel→btnDistTab
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=坐标距离 · xy=48,3 wh=44x29 · gear=Color:button · rel→btnDistTab
  - Image `icon_01`  · xy=94,10 wh=21x18 · gear=Disp:state[未筛选] · rel→title
  - Image `icon_02`  · xy=94,10 wh=21x18 · gear=Disp:state[降序] · rel→title
  - Image `icon_03`  · xy=94,10 wh=21x18 · gear=Disp:state[升序] · rel→title
- TextField `n148`  · data=text=6473----<autogen-end>---- · xy=1018,170 wh=84x29 · grp=groupTab · gear=Disp:Tab[组队列表]
- TextField `n149`  · data=text=2824----<autogen-end>---- · xy=1162,170 wh=44x29 · grp=groupTab
- TextField `n245`  · data=text=8173----<autogen-end>---- · xy=736,170 wh=84x29 · grp=groupTab · gear=Disp:Tab[黑山军列表]
- TextField `n247`  · data=text=6473----<autogen-end>---- · xy=1026,170 wh=84x29 · grp=groupTab · gear=Disp:Tab[黑山军列表]
- Group `groupTab`  · xy=400,152 wh=851x36 · grp=groupTitle · gear=Disp:HideTitle[否]
- Group `groupTitle`  · xy=400,102 wh=851x86 · grp=groupMain
- List `listBlackMountain`  → item: `ui://nbsbvqh1o24x4f`  · xy=421,194 wh=830x472 · grp=groupMain · gear=Disp:Tab[黑山军列表]
- List `listTeam`  → item: `ui://nbsbvqh1o24x4d`  · xy=421,194 wh=830x472 · grp=groupTeam · gear=Disp:NoTeam[否]
- Component `comNoTeam`  · xy=823,386 wh=316x290 · grp=groupNoTeam  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comNoTeam
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comNoTeam
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comNoTeam
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comNoTeam
- Image `n229`  · xy=718,455 wh=212x38 · grp=groupNoTeam
- TextField `n223`  · data=text=8228----<autogen-end>---- · xy=824,474 wh=124x29 · grp=groupNoTeam
- Group `groupNoTeam`  · xy=665,241 wh=316x290 · grp=groupTeam · gear=Disp:NoTeam[是]
- Group `groupTeam`  · xy=421,194 wh=830x472 · grp=groupMain · gear=Disp:Tab[组队列表],Disp2:Unlock
- Component `comUnlock`  · xy=823,375 wh=316x290 · grp=groupUnlock  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→comUnlock
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→comUnlock
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→comUnlock
  - Image `n10`  · xy=158,145 wh=388x388 · rel→comUnlock
- Image `n250`  · xy=827,463 wh=420x38 · grp=groupUnlock
- TextField `txtUnlock`  · data=text=12428----<autogen-end>---- · xy=827,463 wh=344x29 · grp=groupUnlock
- Group `groupUnlock`  · xy=617,230 wh=420x290 · grp=groupMain · gear=Disp:Unlock[否],Disp2:Tab
- Group `groupMain`  · xy=34,102 wh=1217x565 · rel→
- Graph `effBg1`  · data=uiEffect=3117 · xy=700,400 wh=0x0

---

## KillRank  `o24x4e`

ctrl: `produceItem`[不产出,产出] `page`[个人奖励,联盟奖励,伤害承伤] `HideWeather`[隐藏,显示]
trans: `in`
- Graph `rangeClose`  · xy=0,0 wh=1280x720 · rel→
- Graph `rangeMask`  · xy=0,169 wh=1280x357 · rel→
- Image `n69`  · xy=640,260 wh=1620x520 · grp=groupMain
- Graph `effPoint1`  · data=uiEffect=12291 · xy=640,292 wh=0x0 · grp=groupMain
- Image `n79`  · data=src=ui/blackmountain/title_1.png----<autogen-end>---- · xy=77,327 wh=120x284 · grp=groupMain
- Button `btnClose`  · xy=1194,174 wh=50x50 · grp=groupMain  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→btnClose
- TextField `n72`  · data=text=6957----<autogen-end>---- · xy=630,545 wh=204x29 · grp=groupMain
- Graph `bg`  · xy=799,250 wh=360x243 · grp=n95
- Image `n124`  · xy=881,290 wh=233x178 · grp=groupReward
- Component `comListReward`  · xy=835,322 wh=307x89 · grp=groupReward
  - List `listResident`  → item: `ui://8j9fnm87d8vw7s`  · xy=0,6 wh=421x108 · rel→comListReward
  - Graph `n3`  · xy=0,0 wh=307x89 · rel→comListReward
- Group `groupReward`  · xy=835,290 wh=307x178 · grp=n95 · gear=Disp:page[个人奖励]
- Graph `n136`  · xy=799,250 wh=360x88 · grp=groupProdUStra
- Image `n87`  · xy=979,264 wh=360x28 · grp=groupProdUStra
- TextField `n88`  · data=text=9997----<autogen-end>---- · xy=979,265 wh=124x29 · grp=groupProdUStra
- List `listProdUStra`  → item: `ui://nbsbvqh1ihf81w9zo1k`  · xy=808,282 wh=342x51 · grp=groupProdUStra
- Group `groupProdUStra`  · xy=799,250 wh=360x88 · grp=n111 · gear=Disp:page[联盟奖励]
- Graph `n138`  · xy=799,425 wh=360x82 · grp=groupWeather
- Image `n139`  · xy=979,439 wh=360x28 · grp=groupWeather
- Component `ItemWeather`  · xy=931,428 wh=106x106 · grp=groupWeather  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→ItemWeather
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `n140`  · data=text=10735----<autogen-end>---- · xy=979,440 wh=144x29 · grp=groupWeather
- Group `groupWeather`  · xy=799,425 wh=360x109 · grp=n111 · gear=Disp:HideWeather[显示],Disp2:page
- Graph `n135`  · xy=799,340 wh=360x82 · grp=groupAuction
- Image `n97`  · xy=979,354 wh=360x30 · grp=groupAuction
- TextField `n98`  · data=text=10171----<autogen-end>---- · xy=887,355 wh=184x29 · grp=groupAuction
- List `listItem`  → item: `ui://8j9fnm87d8vw7s`  · xy=804,374 wh=869x111 · grp=groupAuction
- Group `groupAuction`  · xy=799,339 wh=874x145 · grp=n111 · gear=Disp:produceItem[产出],Disp2:page
- Group `n111`  · xy=799,250 wh=874x284 · grp=n95
- List `listUnionReward`  → item: `ui://nbsbvqh1l7pe1w9zo2q`  · xy=799,250 wh=359x244 · grp=n95 · gear=Disp:page[联盟奖励]
- Group `n95`  · xy=799,250 wh=874x284 · grp=groupMain
- Button `btn1`  · data=title=7542----<autogen-end>---- · title=个人奖励 · xy=798,206 wh=118x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=118x42 · gear=Disp:button[up] · rel→btn1
  - Image `n0`  · xy=0,-1 wh=118x42 · gear=Disp:button[down,2,3] · rel→btn1
  - TextField `title`  · text=个人奖励 · xy=12,4 wh=92x32 · gear=Color:button · rel→btn1
  - Component `comRedPoint`  · xy=113,5 wh=0x0 · rel→btn1
- Button `btn2`  · data=title=10309----<autogen-end>---- · title=联盟奖励 · xy=919,206 wh=118x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=118x42 · gear=Disp:button[up] · rel→btn2
  - Image `n0`  · xy=0,-1 wh=118x42 · gear=Disp:button[down,2,3] · rel→btn2
  - TextField `title`  · text=联盟奖励 · xy=12,4 wh=92x32 · gear=Color:button · rel→btn2
  - Component `comRedPoint`  · xy=113,5 wh=0x0 · rel→btn2
- Button `btn3`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=1040,206 wh=118x42 · grp=btnPage  · ctrl: `button`[up,down]
  - Image `n2`  · xy=0,0 wh=118x42 · gear=Disp:button[up] · rel→btn3
  - Image `n0`  · xy=0,-1 wh=118x42 · gear=Disp:button[down,2,3] · rel→btn3
  - TextField `title`  · text=伤害承伤 · xy=34,4 wh=48x32 · gear=Color:button · rel→btn3
  - Component `comRedPoint`  · xy=113,5 wh=0x0 · rel→btn3
- Group `btnPage`  · xy=798,206 wh=360x42 · grp=groupMain
- Image `n113`  · xy=798,189 wh=360x30 · grp=groupBoss
- TextField `n2`  · data=text=10310----<autogen-end>---- · xy=802,174 wh=104x29 · grp=groupBoss
- TextField `txtBossName`  · data=text=12429----<autogen-end>---- · xy=1156,204 wh=104x29 · grp=groupBoss · rel→n113
- Group `groupBoss`  · xy=798,174 wh=360x30 · grp=groupMain
- RichTextField `n118`  · data=text=10311----<autogen-end>---- · xy=936,253 wh=84x29 · grp=groupFirst · rel→
- Image `imgLine`  · xy=803,267 wh=122x3 · grp=groupFirst
- Image `imgLine2`  · xy=1031,267 wh=122x3 · grp=groupFirst
- Button `btnRank2`  · data=title=8704----<autogen-end>---- · title=排行详情 · xy=803,447 wh=350x40 · grp=groupFirst  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=350x40 · gear=Disp:button[up,2] · rel→btnRank2
  - Image `n1`  · xy=0,0 wh=350x40 · gear=Disp:button[down,3] · rel→btnRank2
  - TextField `title`  · text=排行详情 · xy=5,0 wh=340x40 · rel→btnRank2
- Component `n127`  · xy=923,288 wh=110x140 · grp=groupFirst  · ctrl: `IfMe`[否,是]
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
- Group `groupFirst`  · xy=803,253 wh=350x234 · grp=groupMain · gear=Disp:page[伤害承伤]
- Group `groupMain`  · xy=-170,0 wh=1843x559 · rel→

---

## listRank  `g9fh1w9zo0u`

- Graph `n81`  · xy=0,0 wh=520x330
- List `listRank`  → item: `ui://nbsbvqh1b5zx1w9zo0l`  · xy=0,0 wh=520x330

---

## Progress_boss  `125uh1w9zo26`

- Image `n0`  · xy=0,-1 wh=313x28 · rel→
- Image `bar`  · xy=1,1 wh=310x24 · rel→

---

## ProgressBar_Skill  `j3y81w9zo2j`

ctrl: `State`[准备,读条]
- Image `bg`  · xy=0,0 wh=226x8 · rel→
- Image `bar`  · xy=1,1 wh=224x6 · rel→
- TextField `txtSkillName`  · data=text=1630----<autogen-end>---- · xy=65,23 wh=84x29 · grp=n4
- TextField `txtWait`  · data=text=12135----<autogen-end>---- · xy=156,23 wh=98x29 · grp=n4 · gear=Disp:State[准备]
- Group `n4`  · xy=23,8 wh=182x29 · rel→

---

## ProgressBarBlood  `l56vx`

- Image `imgBg`  · xy=0,0 wh=52x8 · rel→
- Image `bar`  · xy=1,1 wh=50x6

---

## ProgressBarWall  `l56vd`

- Image `imgBg`  · xy=0,0 wh=80x8 · rel→
- Image `bar`  · xy=2,2 wh=76x4 · rel→

---

## ProgressBlood  `p79l1u`

- Graph `n0`  · xy=0,0 wh=60x6 · rel→
- Graph `bar`  · xy=1,1 wh=58x4 · rel→

---

## progressWall  `tiri21`

- ProgressBar `progressWall`  · xy=40,4 wh=80x8
  - Image `imgBg`  · xy=0,0 wh=80x8 · rel→progressWall
  - Image `bar`  · xy=2,2 wh=76x4 · rel→progressWall

---

## ProgressWall  `p79l1v`

- Graph `n0`  · xy=0,0 wh=60x6 · rel→
- Graph `bar`  · xy=1,1 wh=58x4 · rel→

---

## RankDetail  `y5dr1w9zo21`

ctrl: `NoRank`[否,是]
- Label `comBg`  · data=title=8704----<autogen-end>---- · title=排行详情 · xy=-85,-55 wh=1280x720  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Image `bg1`  · xy=-170,-120 wh=1620x600 · rel→comBg
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=85,55 wh=1090x610 · rel→n1
  - Image `n1`  · xy=85,55 wh=1110x610 · rel→comBg
  - TextField `title`  · text=排行详情 · xy=592,62 wh=94x42 · rel→comBg
  - Button `close`  · xy=1130,49 wh=68x68 · gear=Disp:Close[有] · rel→comBg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnDetail`  · xy=137,72 wh=56x56 · gear=Disp:Detail[有] · rel→comBg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
  - Image `line`  · xy=102,90 wh=1075x6 · rel→comBg
- Component `comList`  · xy=53,102 wh=1006x385 · gear=Disp:NoRank[否]
  - Graph `n195`  · xy=0,0 wh=1006x385 · rel→comList
  - List `listRank`  → item: `ui://nbsbvqh1y5dr1w9zo23`  · xy=0,0 wh=1006x385 · rel→comList
- Component `comRankMe`  · xy=53,489 wh=1006x85 · gear=Disp:NoRank[否]  · ctrl: `Rank`[第一名,第二名,第三名,第四名+]
  - Image `n203`  · xy=0,0 wh=1006x85
  - Graph `effPointBgKill`  · xy=104,45 wh=0x0 · grp=groupRankKill
  - Image `n188`  · xy=77,16 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第三名]
  - Image `n189`  · xy=76,16 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第二名]
  - Image `n190`  · xy=76,17 wh=56x56 · grp=groupRankKill · gear=Disp:Rank[第一名]
  - TextField `txtRankKill`  · xy=104,46 wh=28x34 · grp=groupRankKill · gear=Color:Rank
  - Graph `effPointKill`  · xy=104,45 wh=0x0 · grp=groupRankKill
  - Group `groupRankKill`  · xy=76,16 wh=57x57
  - Component `comHeadKill`  · xy=313,42 wh=110x110  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→comHeadKill
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→comHeadKill
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→comHeadKill
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=348,42 wh=124x29
  - TextField `txtFight`  · xy=772,42 wh=93x29
- Component `n53`  · xy=397,171 wh=316x290 · grp=groupNoRank  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→n53
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→n53
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→n53
  - Image `n10`  · xy=158,145 wh=388x388 · rel→n53
- Image `n99`  · xy=457,392 wh=196x38 · grp=groupNoRank
- TextField `n100`  · data=text=5080----<autogen-end>---- · xy=509,394 wh=92x32 · grp=groupNoRank
- Group `groupNoRank`  · xy=397,171 wh=316x290 · gear=Disp:NoRank[是] · rel→
- Image `n113`  · xy=53,66 wh=1006x36 · grp=groupTitleUnion
- TextField `txtRank1`  · data=text=2781----<autogen-end>---- · xy=133,68 wh=48x32 · grp=groupTitleUnion
- TextField `txtUnionName1`  · data=text=2455----<autogen-end>---- · xy=420,68 wh=48x32 · grp=groupTitleUnion
- Button `btnFight`  · data=title=9296----<autogen-end>---- · title=伤害承伤 · xy=820,83 wh=140x36 · grp=groupTitleUnion · rel→title  · ctrl: `button`[up,down,reverse] `bg`[无底,有底] `state`[未筛选,降序,升序]
  - Image `bg_list_title`  · xy=0,0 wh=140x36 · gear=Disp:bg[有底] · rel→btnFight
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=伤害承伤 · xy=48,3 wh=44x29 · gear=Color:button · rel→btnFight
  - Image `icon_01`  · xy=94,10 wh=21x18 · gear=Disp:state[未筛选] · rel→title
  - Image `icon_02`  · xy=94,10 wh=21x18 · gear=Disp:state[降序] · rel→title
  - Image `icon_03`  · xy=94,10 wh=21x18 · gear=Disp:state[升序] · rel→title
- Group `groupTitleUnion`  · xy=53,65 wh=1006x37

---

## RewardDetail  `itqq1w9zo0v`

- Label `comBg`  · data=title=2746----<autogen-end>---- · title=奖励详情 · xy=-185,-76 wh=1280x720  · ctrl: `Detail`[无,有]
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
- Graph `n209`  · xy=455,82 wh=852x36
- TextField `n210`  · data=text=1360----<autogen-end>---- · xy=145,82 wh=44x29
- TextField `n211`  · data=text=7290----<autogen-end>---- · xy=590,82 wh=84x29
- List `listReward`  → item: `ui://nbsbvqh1itqq1w9zo0w`  · xy=455,104 wh=852x436

---

## RewardMapShow  `fuk51w9zo1w`

- Label `comBg`  · data=title=2746----<autogen-end>---- · title=奖励详情 · xy=-296,-145 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→comBg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=奖励详情 · xy=639,172 wh=94x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=693,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- TextField `n210`  · data=text=12421----<autogen-end>---- · xy=344,113 wh=136x32
- Image `n209`  · xy=344,217 wh=580x130
- List `listReward`  → item: `ui://8j9fnm87d8vw7s`  · xy=343,217 wh=644x106
- Button `btnClose`  · data=title=4173----<autogen-end>---- · title=关闭 · xy=344,356 wh=300x68  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=300x68 · gear=Disp:button[disabled] · rel→btnClose
  - Image `btn_blue_00`  · xy=0,0 wh=300x68 · gear=Disp:button[up,down] · rel→btnClose
  - TextField `title`  · text=关闭 · xy=133,14 wh=32x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00

---

## TeamDetail  `mqwe25`

ctrl: `Captain`[本人,盟友] `Join`[否,是] `NoReward`[否,是] `IfStart`[组队中,讨伐中,等待期]
trans: `in`
- Image `imgBg`  · xy=-160,-120 wh=1600x960 · rel→
- Label `comTtile`  · data=title=8150----<autogen-end>---- · title=组队详情 · xy=640,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→comTtile
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→comTtile
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=组队详情 · xy=122,6 wh=60x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=206,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→comTtile
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→comTtile  · ctrl: `button`[up,down,over,selectedOver]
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
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→comTtile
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
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→comTtile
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
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→comTtile
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→comTtile
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→comTtile  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→comTtile  · ctrl: `button`[up,down]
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
  - Group `groupUnion`  · xy=1259,26 wh=0x0 · rel→comTtile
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
  - Group `groupContri`  · xy=707,0 wh=524x56 · gear=Disp:resources[贡献商店] · rel→comTtile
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
  - Group `groupSteel`  · xy=1255,26 wh=0x0 · rel→comTtile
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
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→comTtile
  - Image `n192`  · xy=1104,14 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,-2 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,25 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,6 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,3 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→comTtile
  - Image `n259`  · xy=904,14 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,25 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,3 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,3 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,3 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→comTtile
  - Image `n229`  · xy=1104,14 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,25 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,-2 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,6 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,4 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[赛季商店] · rel→comTtile
  - Image `n242`  · xy=1103,13 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,23 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,9 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,3 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,3 wh=172x44 · gear=Disp:resources[星石] · rel→comTtile
  - Image `n267`  · xy=1060,13 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,4 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,-2 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,8 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,-2 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→comTtile
- TextField `n126`  · data=text=8215----<autogen-end>---- · xy=1051,9 wh=185x32 · grp=groupRewardNum
- TextField `txtRewardNum`  · data=text=3792----<autogen-end>---- · xy=1232,25 wh=13x32 · grp=groupRewardNum · gear=Color:NoReward
- Group `groupRewardNum`  · xy=1051,9 wh=188x32 · rel→comTtile
- Graph `range`  · xy=634,386 wh=1232x630 · grp=groupMain
- Image `n77`  · xy=634,143 wh=1220x132 · grp=groupBase
- TextField `txtName`  · xy=48,123 wh=154x46 · grp=groupBase
- Button `btnJump`  · xy=274,123 wh=48x48 · grp=groupBase
  - Image `n62`  · xy=0,0 wh=48x48
- Button `btnShare`  · xy=329,123 wh=48x48 · grp=groupBase
  - Image `n63`  · xy=24,24 wh=48x48
- Graph `bgXx`  · xy=46,154 wh=516x32 · grp=groupSuggest
- TextField `labelSuggest`  · data=text=8151----<autogen-end>---- · xy=48,169 wh=158x32 · grp=groupSuggest
- TextField `txtSuggestSoldier`  · data=text=12426----<autogen-end>---- · xy=201,169 wh=70x32 · grp=groupSuggest
- TextField `txtSuggestTroops`  · text=24000 · xy=276,169 wh=60x32 · grp=groupSuggest · rel→txtSuggestSoldier
- TextField `n124`  · data=text=2117----<autogen-end>---- · xy=334,169 wh=48x32 · grp=groupSuggest · rel→txtSuggestTroops
- TextField `n159`  · data=text=8202----<autogen-end>---- · xy=402,169 wh=115x32 · grp=groupSuggest
- TextField `txtTroopsNow`  · data=text=3801----<autogen-end>---- · xy=514,169 wh=24x32 · grp=groupTroopsNum
- TextField `n92`  · data=text=3221----<autogen-end>---- · xy=531,169 wh=13x32 · grp=groupTroopsNum
- TextField `txtTroopsMax`  · data=text=3801----<autogen-end>---- · xy=547,169 wh=24x32 · grp=groupTroopsNum
- Group `groupTroopsNum`  · xy=502,153 wh=57x32 · grp=groupSuggest
- Group `groupSuggest`  · xy=46,153 wh=516x33 · grp=groupBase
- Group `groupBase`  · xy=24,77 wh=1220x132 · grp=groupMain
- Graph `bgListTroops`  · xy=24,215 wh=1220x410 · grp=groupMain
- List `listTroops`  → item: `ui://nbsbvqh184m33y`  · xy=40,258 wh=1190x356 · grp=groupMain
- Image `n144`  · xy=1080,143 wh=260x32 · grp=groupStartTime
- TextField `n140`  · data=text=8200----gearText=0,2-text_8200|text_6411-text_6939----<… · text=组队中 · xy=1037,143 wh=44x29 · grp=groupStartTime · gear=Color:IfStart,Text:IfStart
- TextField `txtTime`  · xy=1116,143 wh=75x29 · grp=groupStartTime · gear=Color:IfStart
- Group `groupStartTime`  · xy=950,127 wh=260x32 · grp=groupRightTop
- Button `btnChange`  · data=title=8361----<autogen-end>---- · title=更换队长 · xy=1020,169 wh=120x42 · grp=groupFunc · gear=Disp:Captain[本人]  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=120x42 · gear=Look:Button · rel→btnChange
  - TextField `title`  · text=更换队长 · xy=60,20 wh=64x29 · rel→btnChange
- Button `btnCancel`  · data=title=1500----gearText=1-text_1747-text_1500----<autogen-end… · title=解散 · xy=1080,190 wh=120x42 · grp=groupFunc · gear=Text:Captain  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=120x42 · rel→btnCancel
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=解散 · xy=60,21 wh=24x29 · rel→btnCancel
- Group `groupFunc`  · xy=1020,169 wh=120x42 · grp=groupRightTop · gear=Disp:Join[是] · rel→groupStartTime
- Group `groupRightTop`  · xy=950,127 wh=260x32 · grp=groupMain · rel→n77
- Image `n171`  · xy=24,214 wh=1220x36 · grp=groupMain
- Image `n172`  · xy=58,232 wh=36x36 · grp=groupMain
- TextField `n164`  · data=text=8749----<autogen-end>---- · xy=1230,232 wh=324x29 · grp=groupMain
- TextField `n151`  · data=text=8538----<autogen-end>---- · xy=77,232 wh=104x29 · grp=groupMain
- TextField `txtAssistNum`  · text=99 · xy=175,232 wh=24x29 · grp=groupMain
- Image `n173`  · xy=889,232 wh=50x50 · grp=groupMain
- Group `groupMain`  · xy=18,71 wh=1232x630 · rel→
- Button `btnJoin`  · data=title=2696----<autogen-end>---- · title=加入 · xy=1130,670 wh=238x68 · grp=groupRightBtn · gear=Disp:Join[否],Disp2:IfStart  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnJoin
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnJoin
  - TextField `title`  · text=加入 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnJoin
- Image `n176`  · xy=1145,652 wh=260x22 · grp=groupTips
- TextField `n177`  · data=text=8747----gearText=0,1-text_8747|text_8746----<autogen-en… · text=组队全员抵达后自动完成讨伐 · xy=1034,639 wh=184x26 · grp=groupTips · gear=Text:Captain
- Image `n178`  · xy=1016,642 wh=20x20 · grp=groupTips
- Group `groupTips`  · xy=1015,639 wh=260x26 · grp=groupAssist
- Button `btnAssist`  · data=title=8326----<autogen-end>---- · title=开启托管 · xy=1145,682 wh=268x46 · grp=groupAssist · gear=Disp:Captain[盟友]  · ctrl: `OnOff`[未选中,已选中] `button`[,]
  - Image `n4`  · xy=4,8 wh=260x32
  - Image `n3`  · xy=143,9 wh=120x30
  - Image `n0`  · xy=187,10 wh=74x28 · gear=Disp:OnOff[已选中]
  - Image `n1`  · xy=145,10 wh=74x28 · gear=Disp:OnOff[未选中]
  - TextField `Des`  · data=text=8340----gearText=1-text_8339-text_8340----<autogen-end>… · text=关 · xy=168,8 wh=24x29 · gear=XY:OnOff,Color:OnOff,Text:OnOff
  - TextField `title`  · data=text=8326----<autogen-end>---- · text=开启托管 · xy=30,8 wh=92x32
- Button `btnAutoFight`  · data=title=8748----<autogen-end>---- · title=自动讨伐 · xy=1145,682 wh=268x46 · grp=groupAssist · gear=Disp:Captain[本人]  · ctrl: `OnOff`[未选中,已选中] `button`[,]
  - Image `n4`  · xy=4,8 wh=260x32
  - Image `n3`  · xy=143,9 wh=120x30
  - Image `n0`  · xy=187,10 wh=74x28 · gear=Disp:OnOff[已选中]
  - Image `n1`  · xy=145,10 wh=74x28 · gear=Disp:OnOff[未选中]
  - TextField `Des`  · data=text=8340----gearText=1-text_8339-text_8340----<autogen-end>… · text=关 · xy=168,8 wh=24x29 · gear=XY:OnOff,Color:OnOff,Text:OnOff
  - TextField `title`  · data=text=8326----<autogen-end>---- · text=自动讨伐 · xy=30,8 wh=92x32
- Group `groupAssist`  · xy=1011,639 wh=268x66 · grp=groupJoinBtn · rel→btnStart
- Button `btnStart`  · data=title=8153----<autogen-end>---- · title=开启讨伐 · xy=1418,670 wh=238x68 · grp=groupJoinBtn · gear=Disp:Captain[本人],Disp2:IfStart  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnStart
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnStart
  - TextField `title`  · text=开启讨伐 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnStart
- Group `groupJoinBtn`  · xy=1011,636 wh=526x69 · grp=groupRightBtn · gear=Disp:Join[是]
- Group `groupRightBtn`  · xy=1011,636 wh=238x68 · grp=groupBottom · rel→bgListTroops
- Button `btnDetail`  · data=title=8152----<autogen-end>---- · title=黑山详情 · icon=nbsbvqh1nf1g1w9zo0r · xy=25,635 wh=70x70 · grp=groupLeftBtn
  - extGLoader `icon`  · icon=nbsbvqh1nf1g1w9zo0r · xy=0,0 wh=70x70 · rel→btnDetail
  - TextField `title`  · data=text=1291----<autogen-end>---- · text=黑山详情 · xy=35,65 wh=44x29 · rel→btnDetail
- Button `btnAllReward`  · data=title=2746----<autogen-end>---- · title=奖励详情 · icon=nbsbvqh1nf1g1w9zo0q · xy=130,635 wh=70x70 · grp=groupLeftBtn
  - extGLoader `icon`  · icon=nbsbvqh1nf1g1w9zo0q · xy=0,0 wh=70x70 · rel→btnAllReward
  - TextField `title`  · data=text=1291----<autogen-end>---- · text=奖励详情 · xy=35,65 wh=64x29 · rel→btnAllReward
- Group `groupLeftBtn`  · xy=25,635 wh=175x70 · grp=groupBottom · rel→
- Group `groupBottom`  · xy=25,635 wh=1224x70 · rel→

---

## TeamList  `k2dh47`

ctrl: `NoUnion`[否,是]
trans: `in`
- Image `imgBg1`  · xy=-150,-120 wh=1580x960 · rel→
- Graph `clickbg`  · xy=0,0 wh=1280x720 · rel→
- Graph `mask`  · xy=1280,360 wh=640x720 · rel→
- TextField `labelTitle`  · data=text=8221----<autogen-end>---- · xy=668,66 wh=148x49 · grp=groupName
- Image `imgTitle`  · xy=666,92 wh=580x6 · grp=groupName
- Group `groupName`  · xy=666,41 wh=580x53 · rel→
- Graph `n324`  · xy=663,100 wh=582x36 · grp=groupTitle
- TextField `labelTitle1`  · data=text=1050----<autogen-end>---- · xy=742,118 wh=48x32 · grp=groupTitle
- TextField `labelTitle2`  · data=text=2688----<autogen-end>---- · xy=882,118 wh=70x32 · grp=groupTitle
- TextField `labelTitle3`  · data=text=6473----<autogen-end>---- · xy=1003,118 wh=92x32 · grp=groupTitle
- TextField `labelTitle4`  · data=text=1195----<autogen-end>---- · xy=1114,118 wh=48x32 · grp=groupTitle
- Group `groupTitle`  · xy=663,100 wh=582x36 · gear=Disp:NoUnion[否] · rel→
- List `listUnion`  → item: `ui://nbsbvqh1k2dh48`  · xy=666,142 wh=580x480 · gear=Disp:NoUnion[否] · rel→
- Graph `rangeNoTroops`  · xy=691,101 wh=530x520 · grp=groupNoTroops · rel→
- Component `comWarn`  · xy=956,361 wh=316x229 · grp=groupWarn  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,112 wh=200x184 · gear=Disp:bg[白底] · rel→comWarn
  - Image `n7`  · xy=158,114 wh=388x388 · gear=Color:bg · rel→comWarn
  - Image `n6`  · xy=158,114 wh=210x210 · gear=Color:bg · rel→comWarn
  - Image `n10`  · xy=158,114 wh=388x388 · rel→comWarn
- Image `n327`  · xy=836,426 wh=244x38 · grp=groupWarn
- TextField `labelNoUnion`  · data=text=7901----<autogen-end>---- · xy=958,445 wh=148x34 · grp=groupWarn
- Group `groupWarn`  · xy=798,246 wh=316x229 · grp=groupNoTroops · rel→rangeNoTroops
- Group `groupNoTroops`  · xy=691,101 wh=530x520 · gear=Disp:NoUnion[是] · rel→
- Button `btnRefresh`  · data=title=6228----<autogen-end>---- · title=刷新 · xy=780,668 wh=238x68 · rel→  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnRefresh
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnRefresh
  - TextField `title`  · text=刷新 · xy=102,14 wh=32x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Button `btnCreateTeam`  · data=title=8178----<autogen-end>---- · title=发起组队 · xy=1075,668 wh=350x68 · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=350x68 · gear=Disp:Button[disable] · rel→btnCreateTeam
  - Image `btn_yellow_00`  · xy=0,0 wh=350x68 · gear=Disp:Button[up,down] · rel→btnCreateTeam
  - TextField `title`  · text=发起组队 · xy=175,34 wh=320x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=337,12 wh=0x0 · rel→btnCreateTeam

---

## WarTime  `spcn1w9zo1e`

ctrl: `State`[组队中,讨伐中]
- extGLoader `imgBg`  · data=gearIcon=2,3-ui://nbsbvqh1spcn1w9zo1f|ui://nbsbvqh1spcn1w9zo… · icon=nbsbvqh1spcn1w9zo1f · xy=0,-125 wh=117x77 · gear=Icon:State
- TextField `labelTitle`  · data=text=6939----gearText=2,3-text_8200|text_6939----<autogen-en… · text=组队中 · xy=0,-141 wh=44x29 · grp=groupLabel · gear=Color:State,Text:State
- TextField `txtTime`  · xy=0,-122 wh=68x29 · grp=groupLabel · gear=Disp:State[讨伐中],Color:State
- Group `groupLabel`  · xy=-34,-155 wh=68x48 · rel→imgBg

---

