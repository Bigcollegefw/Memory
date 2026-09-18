# Strength  `h9adscsm`

## Assets

- **Atlas**: ``
- **Image**: `bbtn_qh`, `bg_cs`, `bg_cs01`, `bg_tlsy`, `bgt_cs`, `progress_black3`, `progress_black4`, `progressbar_yghw`

---

## Btn_exchange  `lnv1i`

ctrl: `button`[up,down]
- Image `n0`  · xy=11,11 wh=38x38 · rel→

---

## ComPowerDes  `lrq15`

ctrl: `IfFull`[否,是,无法恢复]
- TextField `labelDes`  · data=text=7455----<autogen-end>---- · xy=-1,42 wh=428x56
- Graph `bg_01`  · xy=1,102 wh=428x34 · grp=groupInfo
- TextField `txtTitle_02`  · data=text=12588----<autogen-end>---- · xy=3,104 wh=124x29 · grp=groupInfo
- TextField `txtSpeed`  · xy=372,119 wh=34x29 · grp=groupSpeed · rel→labelSpeed2
- TextField `labelSpeed2`  · data=text=7456----<autogen-end>---- · xy=424,119 wh=52x29 · grp=groupSpeed
- Group `groupSpeed`  · xy=338,104 wh=86x29 · grp=n15
- Group `n15`  · xy=338,104 wh=86x29 · grp=groupInfo
- Graph `bg_02`  · xy=1,138 wh=428x34 · grp=n14
- TextField `labelFullTime`  · data=text=7454----<autogen-end>---- · xy=3,155 wh=144x29 · grp=n14
- TextField `txtFullTime`  · xy=423,155 wh=70x29 · grp=n14 · gear=Disp:IfFull[否]
- TextField `labelFull`  · data=text=9649----gearText=4-text_9649-text_7457----<autogen-end>… · text=体力已满额 · xy=427,155 wh=278x29 · grp=n14 · gear=Disp:IfFull[是,无法恢复],Text:IfFull
- Group `n14`  · xy=1,138 wh=428x34 · grp=groupInfo
- Graph `bg_03`  · xy=1,174 wh=428x34 · grp=n19
- TextField `n16`  · data=text=8547----<autogen-end>---- · xy=3,192 wh=164x29 · grp=n19
- TextField `txtNext`  · xy=422,192 wh=70x29 · grp=n19 · gear=Disp:IfFull[否]
- Group `n19`  · xy=1,174 wh=428x34 · grp=groupInfo · gear=Disp:IfFull[否]
- Group `groupInfo`  · xy=1,102 wh=428x106

---

## ComStrengthItem  `lrq14`

ctrl: `useTimes`[隐藏,显示]
- Graph `n8`  · xy=-5,1 wh=434x92
- Image `n19`  · xy=0,0 wh=427x87
- Component `comItem`  · xy=-9,-10 wh=106x106  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→comItem
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `txtName`  · text=生力丹·生 · xy=88,3 wh=114x32
- TextField `txtItemInfo`  · text=道具描述道具描具描述道具描述道具描述道具描述道具描述道具描述 · xy=89,32 wh=325x48
- TextField `txtItemUse`  · data=text=10330----<autogen-end>---- · xy=203,4 wh=144x29 · grp=groupUseTimes · rel→txtNumUseNow
- TextField `txtNumUseNow`  · text=999 · xy=342,4 wh=34x29 · grp=groupUseTimes · rel→txtGang
- TextField `txtGang`  · data=text=3221----<autogen-end>---- · xy=376,4 wh=12x29 · grp=groupUseTimes · rel→txtNumUseMax
- TextField `txtNumUseMax`  · text=999 · xy=388,4 wh=34x29 · grp=groupUseTimes
- Group `groupUseTimes`  · xy=203,4 wh=219x29 · gear=Disp:useTimes[显示]

---

## ConfirmBg_M  `kbl37`

ctrl: `Detail`[无,有]
trans: `t0`
- Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
- Image `n7`  · xy=-170,134 wh=1620x450 · rel→
- TextField `title`  · xy=592,86 wh=90x44 · rel→
- Button `close`  · xy=1197,133 wh=50x50 · rel→  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=0,0 wh=50x50 · rel→close
- Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
- Image `line`  · xy=202,121 wh=284x6 · rel→

---

## ItemStrengthUse  `kbl36`

ctrl: `useTimes`[隐藏,显示]
- Label `n33`  · data=title=8579----<autogen-end>---- · title=体力恢复 · xy=-297,-146 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→n33
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=体力恢复 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- ProgressBar `progressStrengObj`  · xy=207,158 wh=393x8
  - Image `n0`  · xy=0,0 wh=393x8 · rel→progressStrengObj
  - Image `bar`  · xy=2,2 wh=388x4
- ProgressBar `progressStrengSrc`  · xy=206,158 wh=393x8
  - Image `n0`  · xy=0,0 wh=394x8 · rel→progressStrengSrc
  - Image `bar`  · xy=3,2 wh=194x4
- TextField `txtTitleTips_01`  · data=text=12585----<autogen-end>---- · xy=119,115 wh=338x34
- TextField `txtPrice`  · data=text=8681----<autogen-end>---- · xy=539,142 wh=29x32 · grp=groupprice
- TextField `txtPriceMax`  · xy=609,142 wh=70x32 · grp=groupprice
- Group `groupprice`  · xy=510,126 wh=99x32
- Component `comItem`  · xy=83,94 wh=106x106  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→comItem
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `txtName`  · data=text=1021----<autogen-end>---- · xy=208,89 wh=108x36
- TextField `txtItemInfo`  · xy=208,126 wh=92x32
- TextField `txtTitleNum`  · data=text=8739----<autogen-end>---- · xy=328,65 wh=116x36 · rel→txtNum
- TextField `txtNum`  · xy=512,65 wh=66x36
- Slider `prgbarNum`  · xy=141,265 wh=405x8
  - Image `Bg`  · xy=0,0 wh=405x8 · rel→prgbarNum
  - Image `bar`  · xy=0,0 wh=0x8 · rel→prgbarNum
  - Button `grip`  · xy=-19,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnNumMinus`  · xy=69,240 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumMinus
- Button `btnNumAdd`  · xy=554,240 wh=62x62  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnNumAdd
  - Component `comRedPoint`  · xy=46,14 wh=0x0 · rel→btnNumAdd
- Button `btnMax`  · data=title=1665----<autogen-end>---- · title=最大 · xy=537,246 wh=91x46  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=91x46 · gear=Disp:button[up] · rel→btnMax
  - Image `n2`  · xy=0,0 wh=91x46 · gear=Disp:button[down,3] · rel→btnMax
  - TextField `title`  · text=最大 · xy=23,8 wh=44x29
- Button `btnUse`  · data=title=1024----<autogen-end>---- · title=使用 · xy=369,321 wh=238x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnUse
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnUse
  - TextField `title`  · text=使用 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnUse
- Button `btnCencel`  · data=title=1003----<autogen-end>---- · title=取消 · xy=77,322 wh=238x68  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=238x68 · gear=Disp:button[disabled] · rel→btnCencel
  - Image `btn_blue_00`  · xy=0,0 wh=238x68 · gear=Disp:button[up,down] · rel→btnCencel
  - TextField `title`  · text=取消 · xy=88,14 wh=60x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- TextField `txtTitleUse`  · data=text=12586----<autogen-end>---- · xy=210,181 wh=180x32
- Image `n6`  · xy=394,177 wh=205x42 · rel→txtTitleUse
- RichTextField `txtItemUseCount`  · text=99 · xy=403,182 wh=26x32 · rel→n6
- TextField `txtItemUse`  · data=text=10330----<autogen-end>---- · xy=416,93 wh=144x29 · grp=groupUseTimes
- TextField `txtNumUseNow`  · data=text=3800----<autogen-end>---- · xy=560,93 wh=14x29 · grp=groupUseTimes
- TextField `txtGang`  · data=text=3221----<autogen-end>---- · xy=574,93 wh=12x29 · grp=groupUseTimes
- TextField `txtNumUseMax`  · data=text=3800----<autogen-end>---- · xy=586,93 wh=14x29 · grp=groupUseTimes
- Group `groupUseTimes`  · xy=416,93 wh=184x29 · gear=Disp:useTimes[显示] · rel→

---

## PeopleGet  `kbl3c`

- Graph `n0`  · xy=0,0 wh=1x1 · rel→
- Image `BG`  · xy=1,2 wh=190x190
- Image `bar`  · xy=1,2 wh=190x190

---

## ProgressStrength_01  `lrq11`

- Image `n0`  · xy=0,0 wh=378x8 · rel→
- Image `bar`  · xy=3,2 wh=372x4

---

## ProgressStrength_02  `kbl3e`

- Image `n0`  · xy=0,0 wh=377x8 · rel→
- Image `bar`  · xy=2,2 wh=372x4

---

## StrengthView  `lb3n0`

ctrl: `StrengDes`[隐藏,显示] `itemList`[隐藏,显示] `switchBtn`[隐藏,显示] `getBtn`[显示,隐藏] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- Label `n12`  · xy=-185,-137 wh=1280x720  · ctrl: `Detail`[无,有]
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Image `n7`  · xy=-170,134 wh=1620x450 · rel→n12
  - TextField `title`  · xy=592,86 wh=90x44 · rel→n12
  - Button `close`  · xy=1197,133 wh=50x50 · rel→n12  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=50x50 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n12  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n12
- Component `ComPowerDes`  · xy=516,8 wh=428x224 · gear=Disp:itemList[隐藏]  · ctrl: `IfFull`[否,是,无法恢复]
  - TextField `labelDes`  · data=text=7455----<autogen-end>---- · xy=-1,42 wh=428x56
  - Graph `bg_01`  · xy=1,102 wh=428x34 · grp=groupInfo
  - TextField `txtTitle_02`  · data=text=12588----<autogen-end>---- · xy=3,104 wh=124x29 · grp=groupInfo
  - TextField `txtSpeed`  · xy=372,119 wh=34x29 · grp=groupSpeed · rel→labelSpeed2
  - TextField `labelSpeed2`  · data=text=7456----<autogen-end>---- · xy=424,119 wh=52x29 · grp=groupSpeed
  - Group `groupSpeed`  · xy=338,104 wh=86x29 · grp=n15
  - Group `n15`  · xy=338,104 wh=86x29 · grp=groupInfo
  - Graph `bg_02`  · xy=1,138 wh=428x34 · grp=n14
  - TextField `labelFullTime`  · data=text=7454----<autogen-end>---- · xy=3,155 wh=144x29 · grp=n14
  - TextField `txtFullTime`  · xy=423,155 wh=70x29 · grp=n14 · gear=Disp:IfFull[否]
  - TextField `labelFull`  · data=text=9649----gearText=4-text_9649-text_7457----<autogen-end>… · text=体力已满额 · xy=427,155 wh=278x29 · grp=n14 · gear=Disp:IfFull[是,无法恢复],Text:IfFull
  - Group `n14`  · xy=1,138 wh=428x34 · grp=groupInfo
  - Graph `bg_03`  · xy=1,174 wh=428x34 · grp=n19
  - TextField `n16`  · data=text=8547----<autogen-end>---- · xy=3,192 wh=164x29 · grp=n19
  - TextField `txtNext`  · xy=422,192 wh=70x29 · grp=n19 · gear=Disp:IfFull[否]
  - Group `n19`  · xy=1,174 wh=428x34 · grp=groupInfo · gear=Disp:IfFull[否]
  - Group `groupInfo`  · xy=1,102 wh=428x106
- Graph `touchRange`  · xy=439,230 wh=481x21
- Image `imgTitleLine`  · xy=-46,35 wh=2x170
- ProgressBar `progressStreng`  · xy=13,390 wh=268x5
  - Graph `n0`  · xy=0,0 wh=268x5 · rel→progressStreng
  - Graph `bar`  · xy=1,1 wh=266x3 · rel→progressStreng
- TextField `txtPrice`  · data=text=5590----<autogen-end>---- · xy=361,372 wh=53x46 · grp=groupprice
- TextField `txtPriceMax`  · xy=411,375 wh=50x34 · grp=groupprice
- Group `groupprice`  · xy=308,349 wh=103x46
- Image `txtTitle`  · data=src=ui/strength/tili_zi.png----<autogen-end>---- · xy=-114,30 wh=66x118 · gear=XY:area
- TextField `n29`  · data=text=12587----<autogen-end>---- · xy=12,357 wh=100x34
- Graph `n31`  · xy=518,227 wh=428x32 · gear=Disp:itemList[隐藏]
- Image `n27`  · xy=922,237 wh=18x14 · grp=groupGet · gear=Disp:itemList[隐藏]
- TextField `txtSkip`  · data=text=7662----<autogen-end>---- · xy=821,228 wh=92x32 · grp=groupGet · gear=Disp:itemList[隐藏]
- Graph `n32`  · xy=518,262 wh=428x138
- Group `groupGet`  · xy=821,228 wh=119x32 · gear=Disp:getBtn[显示]
- Button `btnUse`  · data=title=1024----<autogen-end>---- · title=使用 · xy=520,354 wh=424x44  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=424x44 · gear=Disp:button[up,2] · rel→btnUse
  - Image `n1`  · xy=0,0 wh=424x44 · gear=Disp:button[down,3] · rel→btnUse
  - TextField `title`  · text=使用 · xy=5,0 wh=414x44 · rel→btnUse
- Graph `btnSkip`  · xy=814,225 wh=130x36
- TextField `txtTitle_02`  · data=text=8782----<autogen-end>---- · xy=520,228 wh=92x32 · gear=Disp:itemList[隐藏]
- List `listItem`  → item: `ui://h9adscsmlrq14`  · xy=519,262 wh=430x89
- Graph `effectPoint`  · xy=209,213 wh=0x0
- Graph `Guide1`  · xy=510,41 wh=437x67 · rel→
- Graph `locationGuide1`  · xy=121,45 wh=0x0 · rel→
- Graph `Guide2`  · xy=510,105 wh=441x117 · rel→
- Graph `locationGuide2`  · xy=121,105 wh=0x0 · rel→
- Graph `Guide3`  · xy=510,222 wh=441x136 · rel→
- Graph `locationGuide3`  · xy=121,222 wh=0x0 · rel→
- Button `btnSwitchItem`  · xy=878,277 wh=60x60 · gear=Disp:switchBtn[显示]  · ctrl: `button`[up,down]
  - Image `n0`  · xy=11,11 wh=38x38 · rel→btnSwitchItem
- Graph `imgItemLIstBg`  · xy=518,42 wh=428x215 · grp=comItemList
- List `itemList`  · xy=519,45 wh=429x212 · grp=comItemList
- Group `comItemList`  · xy=518,42 wh=430x215 · gear=Disp:itemList[显示]

---

