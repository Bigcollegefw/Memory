# VipWindow  `9jgb1akx`

## Assets

- **Atlas**: ``, ``, ``
- **Image**: `bg_ewm`, `bg_ewm2`, `bg_jldi_0`, `bg_tc`, `bg_tc2`, `bg_tc3`, `bg_tc4`, `bg_tips_02`, `bg_xx`, `btn_gz`, `fb`, `icon_discord`, `icon_dy`, `icon_facebook`, `icon_kf`, `icon_wx`, `icon_xcx`, `img_jldb`, `line`

---

## Btnbangding  `oikpm`

ctrl: `button`[up,down] `state`[未激活,已激活]
- Image `btn_blue_00`  · xy=1,1 wh=319x68 · gear=Disp:state[未激活] · rel→
- Image `btn_yellow_00`  · xy=160,35 wh=319x68 · gear=Disp:state[已激活] · rel→
- TextField `title`  · xy=158,35 wh=297x51 · rel→btn_yellow_00
- Graph `graphEff`  · xy=128,35 wh=0x0
- Component `comRedPoint`  · xy=193,35 wh=0x0 · rel→

---

## BtnGuanZhu  `oikpd`

ctrl: `button`[up,down]
- Image `n0`  · xy=0,0 wh=315x92 · rel→
- TextField `title`  · data=text=14415----<autogen-end>---- · xy=92,24 wh=132x44 · rel→

---

## Component1  `oikp7`

ctrl: `channel`[官方公众号,官方客服,官方抖音,小程序社区]
- Image `bgImg`  · xy=2,0 wh=224x360 · grp=groupImg1
- TextField `txt03`  · data=text=14411----gearText=1,2,3-text_14411|text_14414|text_1441… · text=[/color]版本爆料、活动资讯、关注＆每周礼包 · xy=24,180 wh=188x56 · grp=groupImg1 · gear=Text:channel
- TextField `txtTitle01`  · data=text=14410----gearText=1,2,3-text_14410|text_14413|text_1441… · text=官方公众号  · xy=27,28 wh=182x42 · grp=groupImg1 · gear=Text:channel
- Component `btnLnk1_item`  · xy=63,221 wh=108x107 · grp=groupImg1  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - TextField `txtGemSkill1`  · xy=54,78 wh=44x29 · grp=groupGemSkill1 · gear=Color:GemSkillColor
  - Group `groupGemSkill1`  · xy=54,78 wh=44x29 · grp=groupGemSkillName · gear=Disp:GemSkill[一个特技,两个特技]
  - TextField `txtGemSkill2`  · xy=98,78 wh=44x29 · grp=groupGemSkill2 · gear=Color:GemSkillColor
  - Group `groupGemSkill2`  · xy=98,78 wh=44x29 · grp=groupGemSkillName · gear=Disp:GemSkill[两个特技]
  - Group `groupGemSkillName`  · xy=54,78 wh=0x0 · rel→btnLnk1_item
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- extGLoader `n147`  · data=gearIcon=1,2,3-ui://9jgb1akxoikp9|ui://9jgb1akxoikpa|ui://9j… · icon=9jgb1akxoikpc · xy=52,61 wh=130x130 · grp=groupImg1 · gear=Icon:channel
- Button `btnLnk1`  · data=title=14412----gearText=1,2,3-text_14412|text_14415|text_144… · title=前往订阅 · xy=-41,291 wh=316x92 · grp=groupImg1 · gear=Text:channel  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=315x92 · rel→btnLnk1
  - TextField `title`  · data=text=14415----<autogen-end>---- · text=前往订阅 · xy=92,24 wh=132x44 · rel→btnLnk1
- Group `groupImg1`  · xy=-41,0 wh=316x383

---

## Component2  `oikpf`

ctrl: `channel`[台湾FB,台湾Line]
- Image `bgImg2`  · xy=9,0 wh=290x491 · grp=groupLeft
- extGLoader `n155`  · data=gearIcon=1,2-ui://9jgb1akxoikph|ui://9jgb1akxoikpi----<autog… · icon=9jgb1akxoikph · xy=67,153 wh=182x183 · grp=groupLeft · gear=Icon:channel
- Image `bgImg3`  · xy=27,113 wh=262x262 · grp=groupLeft
- Button `btnLnk1`  · data=title=14487----<autogen-end>---- · title=立即添加 · xy=0,431 wh=316x92 · grp=groupLeft  · ctrl: `button`[up,down]
  - Image `n0`  · xy=0,0 wh=315x92 · rel→btnLnk1
  - TextField `title`  · data=text=14415----<autogen-end>---- · text=立即添加 · xy=92,24 wh=132x44 · rel→btnLnk1
- TextField `txt03`  · data=text=9593----gearText=-none-text_9593----<autogen-end>---- · text=[color=#ff4200]资讯[/color]爆料丨[c… · xy=55,105 wh=182x34 · grp=groupLeft · gear=Text:channel
- TextField `txtTitle01`  · data=text=9590----gearText=2-text_9591-text_9590----<autogen-end>… · text=添加专属客服 · xy=30,47 wh=256x42 · grp=groupLeft · gear=Text:channel
- Component `btnLnk1_item`  · xy=102,353 wh=106x106 · grp=n148  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→btnLnk1_item
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `n150`  · data=text=10524----gearText=2-text_10525-text_10524----<autogen-e… · text=首月添加双倍！ · xy=114,341 wh=92x32 · grp=n148 · gear=Text:channel
- Group `n148`  · xy=81,341 wh=158x118 · grp=groupLeft
- Group `groupLeft`  · xy=0,0 wh=316x523

---

## Component4  `oikpk`

ctrl: `area`[东南亚FB,东南亚DC]
- Image `bgImg2`  · xy=9,0 wh=290x493
- extGLoader `n155`  · data=gearIcon=1,2-ui://9jgb1akxoikph|ui://9jgb1akxoikpi----<autog… · icon=9jgb1akxoikph · xy=67,153 wh=182x185 · gear=Icon:area
- Image `bgImg3`  · xy=27,113 wh=262x264
- TextField `txt03`  · data=text=9593----gearText=-none-text_9593----<autogen-end>---- · text=[color=#ff4200]资讯[/color]爆料丨[c… · xy=55,105 wh=182x34 · gear=Text:area
- Image `n160`  · xy=21,26 wh=276x180
- Button `btnLnk1`  · data=gearText=1,2-none|none----<autogen-end>---- · title=Facebook · xy=21,202 wh=274x69 · gear=Text:area  · ctrl: `button`[up,down] `state`[未激活,已激活]
  - Image `btn_blue_00`  · xy=1,1 wh=273x68 · gear=Disp:state[未激活] · rel→btnLnk1
  - Image `btn_yellow_00`  · xy=137,35 wh=273x68 · gear=Disp:state[已激活] · rel→btnLnk1
  - TextField `title`  · text=Facebook · xy=135,35 wh=251x51 · rel→btn_yellow_00
  - Graph `graphEff`  · xy=128,35 wh=0x0
  - Component `comRedPoint`  · xy=147,35 wh=0x0 · rel→btnLnk1
- TextField `txtTitle01`  · data=gearText=1,2-none|none----<autogen-end>---- · text=关注好礼 · xy=88,38 wh=143x36 · gear=Text:area
- Component `btnLnk1_item`  · xy=104,82 wh=106x108 · grp=n148  · ctrl: `Rank`[白,绿,蓝,紫,橙,红] `Button`[up,down] `Number`[显示数量,不显示,两个数量且变色] `New`[新获取,无] `hero`[无,武将碎片] `weareward`[固定奖励,几率获得奖励] `accept`[未领取,可领取,已领取] `lock`[未锁定,锁定] `ShowLevel`[不显示等级,显示等级] `EquipWear`[否,是] `EquipLimit`[是,否] `SkillDebris`[不展示,紫碎片,橙碎片] `First`[无,首胜] `txtIcon`[隐藏,显示] `Heroprop`[否,是] `Robber`[否,是] `Name`[否,是] `exceed`[隐藏,显示] `Time`[永久,限时] `Seek`[否,是] `ResGround`[隐藏,资源地上限,内城资源地] `Tag`[隐藏,活动,头奖,自定义文本,联盟史卷] `Exchange`[否,是] `type`[不显示星石兵种,盾,弓,骑] `isEquip`[否,是] `showBg`[显示,不显示] `SkillName`[不显示,显示] `Costumeup`[否,是] `ItemName`[否,是] `UnionHis`[未绑定,已绑定] `GemSkill`[不显示,一个特技,两个特技] `GemSkillColor`[未激活（灰）,紫,橙,红] `area`[cn,zh,vi,th,en,kr,jp] `belonging`[无,有] `EquipSoldier`[否,是] `IsWish`[否,是]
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
  - Group `groupGemSkillName`  · xy=53,78 wh=0x0 · rel→btnLnk1_item
  - Image `n110`  · xy=8,72 wh=91x23 · grp=n111 · rel→n112
  - TextField `n112`  · data=text=12579----<autogen-end>---- · xy=10,68 wh=84x29 · grp=n111
  - Group `n111`  · xy=8,68 wh=91x29 · gear=Disp:belonging[有]
  - Image `n114`  · xy=59,4 wh=44x44 · gear=Disp:EquipSoldier[是]
  - extGLoader `EquipSoldier`  · xy=64,8 wh=34x34 · gear=Disp:EquipSoldier[是]
  - Image `n121`  · data=src=ui/seasontrends/txt_qycg.png----<autogen-end>---- · xy=49,-17 wh=66x68 · gear=Disp:IsWish[是]
  - Image `n122`  · xy=0,-1 wh=70x28 · grp=n124
  - TextField `txtLeft`  · xy=4,-1 wh=55x26 · grp=n124
  - Group `n124`  · xy=0,-1 wh=70x28 · gear=Disp:txtIcon[显示]
- TextField `n150`  · data=text=10525----gearText=2-text_10525-text_10524----<autogen-e… · text=首月添加双倍！ · xy=111,70 wh=92x32 · grp=n148 · gear=Text:area
- Group `n148`  · xy=78,70 wh=158x120
- Image `n156`  · xy=90,224 wh=26x26 · gear=Disp:area[东南亚FB]
- Image `n157`  · xy=101,225 wh=26x26 · gear=Disp:area[东南亚DC]

---

## ConfirmBg_L  `oikp3`

ctrl: `Detail`[无,有] `Close`[有,无]
- Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
- Graph `maskBlockTouch`  · xy=251,137 wh=1016x774 · rel→imgGzh
- Image `imgGzh`  · xy=251,137 wh=1104x700 · rel→
- TextField `title`  · xy=742,182 wh=115x42 · rel→
- Button `close`  · xy=1271,276 wh=50x50 · gear=Disp:Close[有] · rel→  · ctrl: `button`[up,down] `bg`[无,有]
  - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
  - Image `btnClose`  · xy=-2,-1 wh=55x52
- Button `btnDetail`  · xy=294,230 wh=56x56 · gear=Disp:Detail[有] · rel→  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail

---

## ConfirmBg_L2  `oikp1`

ctrl: `Detail`[无,有] `Close`[有,无]
- Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
- Graph `maskBlockTouch`  · xy=248,137 wh=1016x774 · rel→imgGzh
- Image `imgGzh`  · xy=248,137 wh=1104x700 · rel→
- TextField `title`  · xy=742,182 wh=115x42 · rel→
- Button `close`  · xy=1271,276 wh=50x50 · gear=Disp:Close[有] · rel→  · ctrl: `button`[up,down] `bg`[无,有]
  - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
  - Image `btnClose`  · xy=-2,-1 wh=55x52
- Button `btnDetail`  · xy=294,230 wh=56x56 · gear=Disp:Detail[有] · rel→  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail

---

## ConfirmBg_L3  `oikp5`

ctrl: `Detail`[无,有] `Close`[有,无]
- Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
- Graph `maskBlockTouch`  · xy=180,112 wh=1016x774 · rel→imgGzh
- Image `n16`  · xy=232,117 wh=1245x736 · rel→
- Image `imgGzh`  · xy=180,112 wh=1282x758 · rel→
- TextField `title`  · xy=742,182 wh=115x42 · rel→
- Button `close`  · xy=1281,243 wh=50x50 · gear=Disp:Close[有] · rel→  · ctrl: `button`[up,down] `bg`[无,有]
  - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
  - Image `btnClose`  · xy=-2,-1 wh=55x52
- Button `btnDetail`  · xy=372,230 wh=56x56 · gear=Disp:Detail[有] · rel→  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail

---

## vipMain  `oikp0`

trans: `in`
- Label `n177`  · xy=-33,11 wh=1600x960 · rel→  · ctrl: `Detail`[无,有] `Close`[有,无]
  - Graph `BgEff`  · data=uiEffect=1200192 · xy=600,360 wh=0x0
  - Graph `maskBlockTouch`  · xy=180,112 wh=1016x774 · rel→imgGzh
  - Image `n16`  · xy=232,117 wh=1245x736 · rel→n177
  - Image `imgGzh`  · xy=180,112 wh=1282x758 · rel→n177
  - TextField `title`  · xy=742,182 wh=115x42 · rel→n177
  - Button `close`  · xy=1281,243 wh=50x50 · gear=Disp:Close[有] · rel→n177  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=-2,-1 wh=55x52 · gear=Disp:bg[有] · rel→close
    - Image `btnClose`  · xy=-2,-1 wh=55x52
  - Button `btnDetail`  · xy=372,230 wh=56x56 · gear=Disp:Detail[有] · rel→n177  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnDetail
- Image `imgJldb`  · xy=779,443 wh=487x229 · rel→
- List `listDonaya`  → item: `ui://8j9fnm87d8vw7s`  · xy=782,522 wh=488x106 · rel→
- Image `n186`  · data=src=ui/activity/title_vipmain.png----<autogen-end>---- · xy=756,254 wh=520x170 · grp=n181
- TextField `txtTitle01`  · data=text=15002----<autogen-end>---- · xy=703,403 wh=645x44 · grp=n181
- Group `n181`  · xy=703,254 wh=645x193 · rel→
- Button `n182`  · data=title=9590----<autogen-end>---- · title=添加专属客服 · xy=862,669 wh=320x69 · rel→  · ctrl: `button`[up,down] `state`[未激活,已激活]
  - Image `btn_blue_00`  · xy=1,1 wh=319x68 · gear=Disp:state[未激活] · rel→n182
  - Image `btn_yellow_00`  · xy=160,35 wh=319x68 · gear=Disp:state[已激活] · rel→n182
  - TextField `title`  · text=添加专属客服 · xy=158,35 wh=297x51 · rel→btn_yellow_00
  - Graph `graphEff`  · xy=128,35 wh=0x0
  - Component `comRedPoint`  · xy=193,35 wh=0x0 · rel→n182
- Button `n183`  · title=前往官网浏览 · xy=1154,800 wh=234x69 · grp=n187  · ctrl: `button`[up,down] `state`[未激活,已激活]
  - Image `btn_blue_00`  · xy=1,1 wh=233x68 · gear=Disp:state[未激活] · rel→n183
  - Image `btn_yellow_00`  · xy=117,35 wh=233x68 · gear=Disp:state[已激活] · rel→n183
  - TextField `title`  · text=前往官网浏览 · xy=115,35 wh=211x51 · rel→btn_yellow_00
  - Graph `graphEff`  · xy=128,35 wh=0x0
  - Component `comRedPoint`  · xy=107,35 wh=0x0 · rel→n183
- Group `n187`  · xy=1154,800 wh=234x69 · rel→
- TextField `n188`  · data=text=14694----<autogen-end>---- · xy=967,463 wh=108x36 · rel→imgJldb

---

