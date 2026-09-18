# SceneUICommonRes  `1dyq9ofs`

## Assets

- **Atlas**: ``
- **Image**: `bg_building_name_00`, `bg_building_name_02`, `bg_building_namelv`, `bg_building_namelv00`, `bg_buildinginfo_01`, `bg_daojishi`, `bg_di`, `bg_jb`, `bg_tittle`, `bg_xg00`, `bg_xxq`, `bg_yj`, `btn_go`, `btn_xsb`, `icn_nj`, `icon_bl`, `icon_box3_0`, `icon_by`, `icon_caiji2`, `icon_chucun`, `icon_cl`, `icon_dw`, `icon_dyjd`, `icon_dyzlf`, `icon_fs`, `icon_jtdy`, `icon_kongxian`, `icon_liangcaoshangxian`, `icon_mucaishangxian`, `icon_mx`, `icon_naijiu`, `icon_naijiudu`, `icon_nugong`, `icon_occupy2`, `icon_scsd`, `icon_shoujun`, `icon_sk`, `icon_sl`, `icon_sz`, `icon_tb01`, `icon_tb02`, `icon_tb03`, `icon_tb04`, `icon_tb06`, `icon_toushijianmian`, `icon_wd`, `icon_xygs`, `icon_ybbsx`, `icon_yzzz`, `icon_zfsx`, `icon_zl`, `img_dian`, `img_outside_attack2`, `img_outside_attack3`, `img_outside_manwang1`, `img_outside_yg`, `img02`

---

## Button_tanhao2  `dlcj1w9zo1p`

ctrl: `button`[up,down]
- Image `btn_tishi`  · xy=-4,-4 wh=50x50 · gear=Color:button · rel→

---

## ButtonOutside03  `sod8ipkfhz`

ctrl: `button`[up,down,over,selectedOver] `kind`[普通,切换目标] `unable`[正常,文本置灰] `costgold`[否,是] `iconUnable`[正常,变灰] `area`[cn,zh,vi,th,en,kr,jp]
- Image `button`  · xy=0,0 wh=260x58 · gear=Disp:kind[普通]
- Image `button1`  · xy=0,0 wh=260x58 · gear=Disp:kind[切换目标]
- extGLoader `icon`  · xy=4,3 wh=52x52 · gear=Look:iconUnable
- Component `comRedPoint`  · xy=252,10 wh=0x0
- TextField `title`  · data=text=1019----<autogen-end>---- · xy=147,29 wh=0x0 · grp=groupInfo · gear=Color:unable,FontSz:area
- Image `n11`  · xy=214,29 wh=50x50 · grp=groupGold
- TextField `quantity`  · data=text=5973----<autogen-end>---- · xy=232,29 wh=28x34 · grp=groupGold · rel→n11
- Group `groupGold`  · xy=189,4 wh=71x50 · grp=groupInfo · gear=Disp:costgold[是]
- Group `groupInfo`  · xy=100,13 wh=95x32 · rel→button

---

## ButtonReward  `u6z01w9zo6s`

- Image `img`  · xy=-5,0 wh=48x39
- Graph `effFirst`  · xy=20,16 wh=0x0

---

## ComBuildInfoAttr  `lwbv1w9znvj`

ctrl: `InfoType`[空闲兵力,驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源数量,城池仓库-资源上限,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,守军恢复倒计时,连营加成说明,战略物资（联盟）,科研物资（联盟）,部曲总数,联盟旗帜状态,科技加成,采矿负重,屯兵总数,集结数量,联盟积分,武将经验,耐久建造速度,建造速度加成,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,玄工加固,险要之地控制权,控制权城池归属,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分] `IfCheck`[能,否] `ValueLimit`[否,是] `FlagState`[建造中,正常,失效,建造中止] `Repair`[否,是] `isOccupy`[否,是] `Cities`[单,双] `MinXinStage`[阶段1,阶段2,阶段3,阶段4,阶段5]
trans: `repair`
- Graph `range`  · xy=0,0 wh=278x38 · gear=Size:InfoType
- Graph `n97`  · xy=36,0 wh=243x36 · grp=groupMain · gear=Disp:InfoType[空闲兵力,势力值,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源上限,首占奖励,首占联盟,守军恢复倒计时,连营加成说明,联盟旗帜状态,科技加成,联盟积分,武将经验,耐久建造速度,建造速度加成,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,险要之地控制权,控制权城池归属]
- Image `n94`  · xy=0,0 wh=36x36 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤]
- Graph `n93`  · xy=36,0 wh=243x36 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,所需势力值,宣战倒计时,铁矿储量（进度）,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分]
- extGLoader `imgIcon`  · data=gearIcon=0,2,1,4,5,6,7,8,9,16,10,13,17,18,19,20,21,22,25,26,… · icon=1dyq9ofssjc41w9znso · xy=18,18 wh=30x30 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,险要之地控制权,控制权城池归属,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分],Icon:InfoType
- Label `comSoldierIcon`  · xy=18,18 wh=26x26 · grp=groupMain · gear=Disp:InfoType[地块兵力]  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `txtTitle`  · data=text=4069----<autogen-end>---- · xy=38,18 wh=110x29 · grp=groupMain · gear=Disp:InfoType[地块兵力,城池守军,城池仓库-资源数量]
- TextField `txtTitle1`  · data=text=6523----<autogen-end>---- · xy=59,18 wh=84x29 · grp=groupMain · gear=Disp:InfoType[城池仓库-资源上限]
- TextField `labelTitle`  · data=text=15075----gearText=0,2,1,5,6,7,8,9,16,10,17,18,19,20,21,… · text=空闲兵力 · xy=38,18 wh=64x29 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,特殊兵种,势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,险要之地控制权,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分],Text:InfoType
- TextField `labelTitle2`  · data=text=5705----gearText=0,2,1,6,7,8,9,10,11,12,13,14,23,24,25,… · text=空闲兵力 · xy=56,18 wh=64x29 · grp=groupMain · gear=Disp:InfoType[空闲兵力,铁矿-实际速度,等级上限,资源地开发次数,投石车,连营加成说明,联盟旗帜状态,科技加成,联盟积分,耐久建造速度,建造速度加成,摧毁速度,摧毁时间],Text:InfoType
- TextField `labelTitle3`  · data=text=5888----<autogen-end>---- · xy=38,19 wh=104x29 · grp=groupMain · gear=Disp:InfoType[所需势力值]
- TextField `labelTitle4`  · data=text=12512----<autogen-end>---- · xy=38,19 wh=144x29 · grp=groupMain · gear=Disp:InfoType[攻防加成,32]
- TextField `txtRecover`  · xy=59,18 wh=195x29 · grp=groupMain · gear=Disp:InfoType[守军恢复倒计时]
- Image `imgTeam`  · xy=241,18 wh=27x28 · grp=groupTeam · rel→txtTeam
- TextField `txtTeam`  · xy=275,18 wh=24x29 · grp=groupTeam
- Group `groupTeam`  · xy=228,3 wh=47x29 · grp=groupTroopsNum
- Image `imgSoldier`  · xy=288,18 wh=30x30 · grp=groupSoldier · gear=Disp:InfoType[城池守军,部曲总数]
- TextField `txtSoldier`  · xy=357,18 wh=58x26 · grp=groupSoldier · gear=Disp:InfoType[城池守军,部曲总数]
- Group `groupSoldier`  · xy=273,3 wh=0x0 · grp=groupTroopsNum
- Group `groupTroopsNum`  · xy=228,3 wh=47x29 · grp=groupTroops
- Button `btnTroopsInfo`  · xy=357,1 wh=34x34 · grp=groupTroops · gear=Disp:InfoType[]  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-8,-8 wh=50x50 · gear=Color:button · rel→btnTroopsInfo
- Group `groupTroops`  · xy=228,3 wh=47x29 · grp=groupMain · gear=Disp:InfoType[城池守军,部队情况] · rel→n93
- TextField `txtValueNow`  · xy=272,18 wh=0x0 · grp=groupNum · gear=Color:InfoType,FontSz:InfoType · rel→
- TextField `labelXiegang`  · data=text=3221----<autogen-end>---- · xy=176,18 wh=0x0 · grp=groupNum · gear=Disp:ValueLimit[是],FontSz:InfoType
- TextField `txtValueLimit`  · data=text=5973----<autogen-end>---- · xy=200,18 wh=0x0 · grp=groupNum · gear=Disp:ValueLimit[是],FontSz:InfoType
- Button `btnDetail`  · xy=181,18 wh=34x34 · grp=groupNum · gear=Disp:InfoType[攻防加成]  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-8,-8 wh=50x50 · gear=Color:button · rel→btnDetail
- Image `n149`  · xy=164,9 wh=24x20 · grp=groupNum · gear=Disp:InfoType[资源地守军]
- Group `groupNum`  · xy=140,3 wh=132x29 · grp=groupInfo · gear=Disp:InfoType[空闲兵力,驻防情况,耐久度（进度）,地块兵力,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源数量,城池仓库-资源上限,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,首占联盟,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,屯兵总数,集结数量,联盟积分,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,投石车减伤,营地状态,营地归属,营地军团数,营地占领分] · rel→
- ProgressBar `prgBlood`  · xy=121,28 wh=152x6 · grp=groupInfo · gear=Disp:InfoType[耐久度（进度）,铁矿储量（进度）]  · ctrl: `color`[白色,黄色,蓝色]
  - Graph `n0`  · xy=0,0 wh=152x6 · rel→prgBlood
  - Graph `bar`  · xy=1,1 wh=75x4 · gear=Color:color · rel→prgBlood
- Group `groupInfo`  · xy=121,3 wh=152x30 · grp=groupMain · gear=Disp:IfCheck[能]
- TextField `labelNoInfo`  · data=text=5341----<autogen-end>---- · xy=274,18 wh=84x29 · grp=groupMain · gear=Disp:IfCheck[否]
- Button `btnFirstReward`  · xy=238,2 wh=38x30 · grp=groupMain · gear=Disp:InfoType[首占奖励]
  - Image `img`  · xy=-5,0 wh=48x39
  - Graph `effFirst`  · xy=20,16 wh=0x0
- Image `n89`  · xy=40,10 wh=18x18 · grp=groupMain · gear=Disp:InfoType[空闲兵力,铁矿-实际速度,等级上限,城池仓库-资源上限,资源地开发次数,投石车,守军恢复倒计时,连营加成说明,联盟旗帜状态,联盟积分,耐久建造速度,建造速度加成,摧毁速度,摧毁时间]
- TextField `txtFlagState`  · data=text=1020----gearText=0,1,25-text_1020|text_3736|text_7080-t… · text=建造中 · xy=338,18 wh=64x29 · grp=n151 · gear=Disp:InfoType[联盟旗帜状态],Color:FlagState,Text:FlagState · rel→txtFlagBuildTime
- TextField `txtFlagBuildTime`  · data=gearText=0,1,25-none|text_3736|text_7080-text_7610----<autog… · text=22:22:22 · xy=424,19 wh=75x29 · grp=n151 · gear=Disp:InfoType[联盟旗帜状态],Color:FlagState,Text:FlagState,Disp2:FlagState
- Group `n151`  · xy=274,3 wh=0x0 · grp=groupMain · rel→
- Image `n153`  · xy=35,1 wh=241x35 · grp=groupClassic
- TextField `txtTitleClassic`  · data=text=12300----<autogen-end>---- · xy=37,18 wh=50x29 · grp=groupClassic
- TextField `txtTitleClassic_02`  · data=text=12301----<autogen-end>---- · xy=125,4 wh=74x29 · grp=groupClassic · rel→txtValueClassic
- TextField `txtValueClassic`  · text=600.2万 · xy=200,4 wh=71x29 · grp=groupClassic
- Group `groupClassic`  · xy=35,1 wh=241x35 · grp=groupMain · gear=Disp:InfoType[玄工加固]
- Graph `rangeTouch`  · xy=37,1 wh=66x34 · grp=groupMain · gear=Disp:InfoType[所需势力值] · rel→labelTitle
- TextField `n142`  · text=133/小时 · xy=194,4 wh=80x29 · grp=groupMain · gear=Disp:InfoType[科技加成,耐久建造速度]
- TextField `n152`  · text=30% · xy=236,5 wh=38x29 · grp=groupMain · gear=Disp:InfoType[建造速度加成]
- Graph `n143`  · xy=47,13 wh=8x8 · grp=groupMain · gear=Disp:InfoType[科技加成]
- TextField `txtBearing1`  · text=16166 · xy=225,3 wh=50x29 · grp=groupMain · gear=Disp:InfoType[采矿负重]
- TextField `txtBearing2`  · data=text=3221----<autogen-end>---- · xy=209,3 wh=12x29 · grp=groupMain · gear=Disp:InfoType[采矿负重] · rel→txtBearing1
- TextField `txtBearing3`  · text=1616 · xy=166,3 wh=40x29 · grp=groupMain · gear=Disp:InfoType[采矿负重],Color:ValueLimit · rel→txtBearing2
- Image `imgRepair`  · xy=133,18 wh=18x18 · grp=groupMain · gear=Disp:Repair[是],Disp2:InfoType · rel→groupNum
- RichTextField `City1`  · text=啦啦啦 · xy=131,4 wh=0x24 · grp=PemisCities · gear=Disp:Cities[双]
- TextField `And`  · data=text=10830----<autogen-end>---- · xy=196,19 wh=24x29 · grp=PemisCities · gear=Disp:InfoType[险要之地控制权],Disp2:Cities
- RichTextField `City2`  · text=啦啦啦 · xy=212,4 wh=0x24 · grp=PemisCities · gear=Disp:Cities[双]
- RichTextField `City`  · text=啦啦啦 · xy=212,4 wh=0x24 · grp=PemisCities · gear=Disp:InfoType[险要之地控制权],Disp2:Cities
- Group `PemisCities`  · xy=131,4 wh=145x29 · grp=groupMain · gear=Disp:InfoType[险要之地控制权]
- RichTextField `TitleCity`  · text=啦啦啦 · xy=38,4 wh=0x24 · grp=labelTitle5
- TextField `txt153`  · xy=34,19 wh=50x29 · grp=labelTitle5 · rel→TitleCity
- Group `labelTitle5`  · xy=38,4 wh=110x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属]
- TextField `n170`  · data=text=2073----<autogen-end>---- · xy=143,4 wh=131x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属],Disp2:isOccupy
- TextField `UnionName`  · text=城池1 · xy=143,4 wh=131x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属],Disp2:isOccupy
- TextField `txtTopReward`  · xy=221,4 wh=54x29 · grp=groupMain · gear=Disp:InfoType[问鼎名额,霸业名额]
- TextField `txtCampZizhong`  · xy=183,4 wh=93x29 · grp=groupMain · gear=Disp:InfoType[营寨辎重]
- extGLoader `iconMinXin`  · data=gearIcon=0,1,2,3,4-ui://1dyq9ofs8rsa1w9zog0|ui://1dyq9ofs8rs… · icon=1dyq9ofs8rsa1w9zog0 · xy=161,3 wh=25x25 · grp=groupMain · gear=Disp:InfoType[民心系统],Icon:MinXinStage
- RichTextField `n177`  · data=text=14572----gearText=0,2,3,4-text_14572|text_14574|text_14… · text=民心尽失 · xy=190,4 wh=85x29 · grp=groupMain · gear=Disp:InfoType[民心系统],Color:MinXinStage,Text:MinXinStage
- Group `groupMain`  · xy=0,0 wh=279x36

---

## ComBuildInfoDes  `s2r81w9zo6y`

- Graph `imgDesBg`  · xy=0,0 wh=280x60 · rel→txtDes
- RichTextField `txtDes`  · xy=2,2 wh=265x56

---

## ComOutside03  `nd311w9zofh`

- Button `btn`  · xy=0,0 wh=260x58 · grp=n2  · ctrl: `button`[up,down,over,selectedOver] `kind`[普通,切换目标] `unable`[正常,文本置灰] `costgold`[否,是] `iconUnable`[正常,变灰] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `button`  · xy=0,0 wh=260x58 · gear=Disp:kind[普通]
  - Image `button1`  · xy=0,0 wh=260x58 · gear=Disp:kind[切换目标]
  - extGLoader `icon`  · xy=4,3 wh=52x52 · gear=Look:iconUnable
  - Component `comRedPoint`  · xy=252,10 wh=0x0
  - TextField `title`  · data=text=1019----<autogen-end>---- · xy=147,29 wh=0x0 · grp=groupInfo · gear=Color:unable,FontSz:area
  - Image `n11`  · xy=214,29 wh=50x50 · grp=groupGold
  - TextField `quantity`  · data=text=5973----<autogen-end>---- · xy=232,29 wh=28x34 · grp=groupGold · rel→n11
  - Group `groupGold`  · xy=189,4 wh=71x50 · grp=groupInfo · gear=Disp:costgold[是]
  - Group `groupInfo`  · xy=100,13 wh=95x32 · rel→button
- Component `comSub`  · xy=0,58 wh=0x0 · grp=n2
- Group `n2`  · xy=0,0 wh=260x58

---

## vi/ButtonOutside03  `phzu1w9zog4`

ctrl: `button`[up,down,over,selectedOver] `kind`[普通,切换目标] `unable`[正常,文本置灰] `costgold`[否,是] `iconUnable`[正常,变灰]
- Image `button`  · xy=0,0 wh=260x58 · gear=Disp:kind[普通]
- Image `button1`  · xy=0,0 wh=260x58 · gear=Disp:kind[切换目标]
- extGLoader `icon`  · xy=4,3 wh=52x52 · gear=Look:iconUnable
- Component `comRedPoint`  · xy=252,10 wh=0x0
- TextField `title`  · data=text=1019----<autogen-end>---- · xy=57,1 wh=194x54 · grp=groupInfo · gear=Color:unable
- Image `n11`  · xy=187,29 wh=50x50 · grp=groupGold
- TextField `quantity`  · data=text=5973----<autogen-end>---- · xy=206,29 wh=28x34 · grp=groupGold · rel→n11
- Group `groupGold`  · xy=162,4 wh=72x50 · grp=groupInfo · gear=Disp:costgold[是]
- Group `groupInfo`  · xy=57,1 wh=194x54

---

## vi/ComBuildInfoAttr  `l19s1w9zog6`

ctrl: `InfoType`[空闲兵力,驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源数量,城池仓库-资源上限,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,守军恢复倒计时,连营加成说明,战略物资（联盟）,科研物资（联盟）,部曲总数,联盟旗帜状态,科技加成,采矿负重,屯兵总数,集结数量,联盟积分,武将经验,耐久建造速度,建造速度加成,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,玄工加固,险要之地控制权,控制权城池归属,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分] `IfCheck`[能,否] `ValueLimit`[否,是] `FlagState`[建造中,正常,失效,建造中止] `Repair`[否,是] `isOccupy`[否,是] `Cities`[单,双] `MinXinStage`[阶段1,阶段2,阶段3,阶段4,阶段5]
trans: `repair`
- Graph `range`  · xy=0,0 wh=278x38 · gear=Size:InfoType
- Graph `n97`  · xy=36,0 wh=243x36 · grp=groupMain · gear=Disp:InfoType[空闲兵力,势力值,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源上限,首占奖励,首占联盟,守军恢复倒计时,连营加成说明,联盟旗帜状态,科技加成,联盟积分,武将经验,耐久建造速度,建造速度加成,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,险要之地控制权,控制权城池归属]
- Image `n94`  · xy=0,0 wh=36x36 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤]
- Graph `n93`  · xy=36,0 wh=243x36 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,地块兵力,城池守军,特殊兵种,所需势力值,宣战倒计时,铁矿储量（进度）,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分]
- extGLoader `imgIcon`  · data=gearIcon=0,2,1,4,5,6,7,8,9,16,10,13,17,18,19,20,21,22,25,26,… · icon=1dyq9ofssjc41w9znso · xy=18,18 wh=30x30 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,城池守军,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,城池仓库-资源数量,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,险要之地控制权,控制权城池归属,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分],Icon:InfoType
- Label `comSoldierIcon`  · xy=18,18 wh=26x26 · grp=groupMain · gear=Disp:InfoType[地块兵力]  · ctrl: `SoldierType`[盾,弓,枪,骑] `color`[灰色,橙色]
  - extGLoader `imgSoldierBest`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a19|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a19 · xy=0,0 wh=26x26 · gear=Disp:color[橙色],Icon:SoldierType
  - extGLoader `imgSoldierBest1`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nhdillm8a15|ui://hz0pqm7nhdillm… · icon=hz0pqm7nhdillm8a15 · xy=0,0 wh=26x26 · gear=Disp:color[灰色],Icon:SoldierType
  - Graph `effPoint`  · xy=13,13 wh=0x0 · gear=XY:SoldierType
- TextField `txtTitle`  · data=text=4069----<autogen-end>---- · xy=38,18 wh=112x29 · grp=groupMain · gear=Disp:InfoType[地块兵力,城池守军,城池仓库-资源数量]
- TextField `txtTitle1`  · data=text=6523----<autogen-end>---- · xy=59,18 wh=84x29 · grp=groupMain · gear=Disp:InfoType[城池仓库-资源上限]
- TextField `labelTitle`  · data=text=15075----gearText=0,2,1,5,6,7,8,9,16,10,17,18,19,20,21,… · text=空闲兵力 · xy=38,18 wh=187x29 · grp=groupMain · gear=Disp:InfoType[驻防情况,耐久度（进度）,特殊兵种,势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,联盟声望,首占奖励,首占联盟,部队情况,驻卫情况,战略物资（联盟）,科研物资（联盟）,部曲总数,采矿负重,屯兵总数,集结数量,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,险要之地控制权,问鼎名额,霸业名额,营寨辎重,民心系统,投石车减伤,营地状态,营地归属,营地军团数,营地占领分],Text:InfoType · rel→
- TextField `labelTitle2`  · data=text=5705----gearText=0,2,1,6,7,8,9,10,11,12,13,14,23,24,25,… · text=空闲兵力 · xy=56,18 wh=64x29 · grp=groupMain · gear=Disp:InfoType[空闲兵力,铁矿-实际速度,等级上限,资源地开发次数,投石车,连营加成说明,联盟旗帜状态,科技加成,联盟积分,耐久建造速度,建造速度加成,摧毁速度,摧毁时间],Text:InfoType
- TextField `labelTitle3`  · data=text=5888----<autogen-end>---- · xy=38,19 wh=104x29 · grp=groupMain · gear=Disp:InfoType[所需势力值]
- TextField `labelTitle4`  · data=text=12512----<autogen-end>---- · xy=38,19 wh=144x29 · grp=groupMain · gear=Disp:InfoType[攻防加成,32]
- TextField `txtRecover`  · xy=59,18 wh=195x29 · grp=groupMain · gear=Disp:InfoType[守军恢复倒计时]
- Image `imgTeam`  · xy=241,18 wh=27x28 · grp=groupTeam · rel→txtTeam
- TextField `txtTeam`  · xy=275,18 wh=24x29 · grp=groupTeam
- Group `groupTeam`  · xy=228,3 wh=47x29 · grp=groupTroopsNum
- Image `imgSoldier`  · xy=288,18 wh=30x30 · grp=groupSoldier · gear=Disp:InfoType[城池守军,部曲总数]
- TextField `txtSoldier`  · xy=357,18 wh=58x26 · grp=groupSoldier · gear=Disp:InfoType[城池守军,部曲总数]
- Group `groupSoldier`  · xy=273,3 wh=0x0 · grp=groupTroopsNum
- Group `groupTroopsNum`  · xy=228,3 wh=47x29 · grp=groupTroops
- Button `btnTroopsInfo`  · xy=357,1 wh=34x34 · grp=groupTroops · gear=Disp:InfoType[]  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-8,-8 wh=50x50 · gear=Color:button · rel→btnTroopsInfo
- Group `groupTroops`  · xy=228,3 wh=47x29 · grp=groupMain · gear=Disp:InfoType[城池守军,部队情况] · rel→n93
- TextField `txtValueNow`  · xy=272,18 wh=83x29 · grp=groupNum · gear=Color:InfoType,FontSz:InfoType · rel→
- TextField `labelXiegang`  · data=text=3221----<autogen-end>---- · xy=284,18 wh=0x0 · grp=groupNum · gear=Disp:ValueLimit[是],FontSz:InfoType
- TextField `txtValueLimit`  · data=text=5973----<autogen-end>---- · xy=308,18 wh=0x0 · grp=groupNum · gear=Disp:ValueLimit[是],FontSz:InfoType
- Button `btnDetail`  · xy=289,18 wh=34x34 · grp=groupNum · gear=Disp:InfoType[攻防加成]  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=-8,-8 wh=50x50 · gear=Color:button · rel→btnDetail
- Image `n149`  · xy=272,9 wh=24x20 · grp=groupNum · gear=Disp:InfoType[资源地守军]
- Group `groupNum`  · xy=189,3 wh=83x29 · grp=groupInfo · gear=Disp:InfoType[空闲兵力,驻防情况,耐久度（进度）,地块兵力,特殊兵种,势力值,所需势力值,宣战倒计时,铁矿储量（进度）,铁矿-开采速度,铁矿-实际速度,等级上限,城池仓库-资源数量,城池仓库-资源上限,资源地守军,资源地产量,战力值,征兵速度,预备兵上限,部队数,资源地开发次数,投石车,联盟声望,首占联盟,驻卫情况,攻防加成,战略物资（联盟）,科研物资（联盟）,部曲总数,屯兵总数,集结数量,联盟积分,武将经验,联盟成员上限,受击上限,驻防上限,阵营积分,投毒次数,摧毁速度,摧毁时间,投石车减伤,营地状态,营地归属,营地军团数,营地占领分] · rel→
- ProgressBar `prgBlood`  · xy=121,28 wh=152x6 · grp=groupInfo · gear=Disp:InfoType[耐久度（进度）,铁矿储量（进度）]  · ctrl: `color`[白色,黄色,蓝色]
  - Graph `n0`  · xy=0,0 wh=152x6 · rel→prgBlood
  - Graph `bar`  · xy=1,1 wh=75x4 · gear=Color:color · rel→prgBlood
- Group `groupInfo`  · xy=121,3 wh=152x30 · grp=groupMain · gear=Disp:IfCheck[能]
- TextField `labelNoInfo`  · data=text=5341----<autogen-end>---- · xy=274,18 wh=84x29 · grp=groupMain · gear=Disp:IfCheck[否]
- Button `btnFirstReward`  · xy=238,2 wh=38x30 · grp=groupMain · gear=Disp:InfoType[首占奖励]
  - Image `img`  · xy=-5,0 wh=48x39
  - Graph `effFirst`  · xy=20,16 wh=0x0
- Image `n89`  · xy=40,10 wh=18x18 · grp=groupMain · gear=Disp:InfoType[空闲兵力,铁矿-实际速度,等级上限,城池仓库-资源上限,资源地开发次数,投石车,守军恢复倒计时,连营加成说明,联盟旗帜状态,联盟积分,耐久建造速度,建造速度加成,摧毁速度,摧毁时间]
- TextField `txtFlagState`  · data=text=1020----gearText=0,1,25-text_1020|text_3736|text_7080-t… · text=建造中 · xy=338,18 wh=64x29 · grp=n151 · gear=Disp:InfoType[联盟旗帜状态],Color:FlagState,Text:FlagState · rel→txtFlagBuildTime
- TextField `txtFlagBuildTime`  · data=gearText=0,1,25-none|text_3736|text_7080-text_7610----<autog… · text=22:22:22 · xy=424,19 wh=75x29 · grp=n151 · gear=Disp:InfoType[联盟旗帜状态],Color:FlagState,Text:FlagState,Disp2:FlagState
- Group `n151`  · xy=274,3 wh=0x0 · grp=groupMain · rel→
- Image `n153`  · xy=35,1 wh=241x35 · grp=groupClassic
- TextField `txtTitleClassic`  · data=text=12300----<autogen-end>---- · xy=37,18 wh=50x29 · grp=groupClassic
- TextField `txtTitleClassic_02`  · data=text=12301----<autogen-end>---- · xy=125,4 wh=74x29 · grp=groupClassic · rel→txtValueClassic
- TextField `txtValueClassic`  · text=600.2万 · xy=200,4 wh=71x29 · grp=groupClassic
- Group `groupClassic`  · xy=35,1 wh=241x35 · grp=groupMain · gear=Disp:InfoType[玄工加固]
- Graph `rangeTouch`  · xy=37,1 wh=189x34 · grp=groupMain · gear=Disp:InfoType[所需势力值] · rel→labelTitle
- TextField `n142`  · text=133/小时 · xy=194,4 wh=80x29 · grp=groupMain · gear=Disp:InfoType[科技加成,耐久建造速度]
- TextField `n152`  · text=30% · xy=236,5 wh=38x29 · grp=groupMain · gear=Disp:InfoType[建造速度加成]
- Graph `n143`  · xy=47,13 wh=8x8 · grp=groupMain · gear=Disp:InfoType[科技加成]
- TextField `txtBearing1`  · text=16166 · xy=225,3 wh=50x29 · grp=groupMain · gear=Disp:InfoType[采矿负重]
- TextField `txtBearing2`  · data=text=3221----<autogen-end>---- · xy=209,3 wh=12x29 · grp=groupMain · gear=Disp:InfoType[采矿负重] · rel→txtBearing1
- TextField `txtBearing3`  · text=1616 · xy=166,3 wh=40x29 · grp=groupMain · gear=Disp:InfoType[采矿负重],Color:ValueLimit · rel→txtBearing2
- Image `imgRepair`  · xy=182,18 wh=18x18 · grp=groupMain · gear=Disp:Repair[是],Disp2:InfoType · rel→groupNum
- RichTextField `City1`  · text=啦啦啦 · xy=131,4 wh=0x24 · grp=PemisCities · gear=Disp:Cities[双]
- TextField `And`  · data=text=10830----<autogen-end>---- · xy=196,19 wh=24x29 · grp=PemisCities · gear=Disp:InfoType[险要之地控制权],Disp2:Cities
- RichTextField `City2`  · text=啦啦啦 · xy=212,4 wh=0x24 · grp=PemisCities · gear=Disp:Cities[双]
- RichTextField `City`  · text=啦啦啦 · xy=212,4 wh=0x24 · grp=PemisCities · gear=Disp:InfoType[险要之地控制权],Disp2:Cities
- Group `PemisCities`  · xy=131,4 wh=145x29 · grp=groupMain · gear=Disp:InfoType[险要之地控制权]
- RichTextField `TitleCity`  · text=啦啦啦 · xy=38,4 wh=0x24 · grp=labelTitle5
- TextField `txt153`  · xy=34,19 wh=50x29 · grp=labelTitle5 · rel→TitleCity
- Group `labelTitle5`  · xy=38,4 wh=110x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属]
- TextField `n170`  · data=text=2073----<autogen-end>---- · xy=143,4 wh=131x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属],Disp2:isOccupy
- TextField `UnionName`  · text=城池1 · xy=143,4 wh=131x29 · grp=groupMain · gear=Disp:InfoType[控制权城池归属],Disp2:isOccupy
- TextField `txtTopReward`  · xy=221,4 wh=54x29 · grp=groupMain · gear=Disp:InfoType[问鼎名额,霸业名额]
- TextField `txtCampZizhong`  · xy=183,4 wh=93x29 · grp=groupMain · gear=Disp:InfoType[营寨辎重]
- extGLoader `iconMinXin`  · data=gearIcon=0,1,2,3,4-ui://1dyq9ofs8rsa1w9zog0|ui://1dyq9ofs8rs… · icon=1dyq9ofs8rsa1w9zog0 · xy=161,3 wh=25x25 · grp=groupMain · gear=Disp:InfoType[民心系统],Icon:MinXinStage
- RichTextField `n177`  · data=text=14572----gearText=0,2,3,4-text_14572|text_14574|text_14… · text=民心尽失 · xy=190,4 wh=85x29 · grp=groupMain · gear=Disp:InfoType[民心系统],Color:MinXinStage,Text:MinXinStage
- Group `groupMain`  · xy=0,0 wh=279x36

---

## vi/ComOutside03  `phzu1w9zog5`

- Button `btn`  · xy=0,0 wh=260x58 · grp=n2  · ctrl: `button`[up,down,over,selectedOver] `kind`[普通,切换目标] `unable`[正常,文本置灰] `costgold`[否,是] `iconUnable`[正常,变灰] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `button`  · xy=0,0 wh=260x58 · gear=Disp:kind[普通]
  - Image `button1`  · xy=0,0 wh=260x58 · gear=Disp:kind[切换目标]
  - extGLoader `icon`  · xy=4,3 wh=52x52 · gear=Look:iconUnable
  - Component `comRedPoint`  · xy=252,10 wh=0x0
  - TextField `title`  · data=text=1019----<autogen-end>---- · xy=147,29 wh=0x0 · grp=groupInfo · gear=Color:unable,FontSz:area
  - Image `n11`  · xy=214,29 wh=50x50 · grp=groupGold
  - TextField `quantity`  · data=text=5973----<autogen-end>---- · xy=232,29 wh=28x34 · grp=groupGold · rel→n11
  - Group `groupGold`  · xy=189,4 wh=71x50 · grp=groupInfo · gear=Disp:costgold[是]
  - Group `groupInfo`  · xy=100,13 wh=95x32 · rel→button
- Component `comSub`  · xy=0,58 wh=0x0 · grp=n2
- Group `n2`  · xy=0,0 wh=260x58

---

