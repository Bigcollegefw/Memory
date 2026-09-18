# SceneUIInner  `ps2q46li`

## Assets

- **Atlas**: ``
- **Image**: `baoku_icon`, `btn_mllm1`, `cbjy_icon`, `cq_icon`, `cqsj_icon`, `gg_icon`, `icon_bangzhu`, `icon_bujidian`, `icon_diaodong`, `icon_fht`, `icon_js`, `icon_js2`, `icon_qiuzhu`, `icon_shangbing`, `icon_shengji`, `icon_shijian1`, `icon_shijian2`, `icon_shijian3`, `icon_shuxingtd_3`, `icon_tjp`, `icon_upgrade02`, `icon_weituo`, `icon_xiufu`, `icon_yanjiu`, `icon_yanjiu2`, `icon_zhaoji`, `icon_zhengbing`, `icon_zhiliao`, `img_gdts`, `img_ljbh`, `jiaofei_icon`, `jiaoyi_icon`, `jw_icon`, `kc_icon`, `kjyj_icon`, `lgsc_icon`, `neizheng_icon`, `scdk_icon`, `shouhuocunming_icon`, `sjls_icon`, `sjmt_icon`, `sjyk_icon`, `sjyl_icon`, `wd_icon`, `wdsj_icon`, `ybb_icon`, `ywc_icon`, `yysj_icon`, `zhaojicunming_icon`, `zysj_btn_00`, `zysj_btn_01`, `zysj_btn_02`, `zysj_btn_03`, `zysj_btn_04`, `zysj_btn_05_arrow`, `zysj_btn_06`

---

## BuildInterior  `ft231w9zoap`

- Image `n0`  · xy=-86,-228 wh=185x28 · grp=buildInterior · rel→n2
- Image `bgIcon`  · xy=-98,-229 wh=31x31 · grp=buildInterior · rel→n0
- Image `n4`  · xy=-93,-226 wh=22x26 · grp=buildInterior · rel→bgIcon
- TextField `num`  · text=1/3  · xy=52,-229 wh=36x30 · grp=buildInterior · rel→n2
- TextField `n2`  · data=text=14832----<autogen-end>---- · text=当前武将委任aaa · xy=-72,-229 wh=124x29 · grp=buildInterior
- Group `buildInterior`  · xy=-113,-229 wh=226x31 · rel→

---

## BuildName  `rmkl1w9zns5`

ctrl: `c1`[1.未选中建筑,2.1.选中建筑] `growth`[无等级,有等级] `upgrade`[不可升级,可升级,可升级-资源不足,可升级-无建筑队列] `ButtonDetail`[显示,不显示]
trans: `in`
- extGLoader `n6`  · data=gearIcon=1-ui://1dyq9ofssod81w9znsn----<autogen-end>---- · icon=1dyq9ofsny591w9zo3k · xy=-75,-65 wh=150x36 · grp=groupName · gear=Look:c1,Icon:c1 · rel→txtBuildNameWxz
- Group `groupName`  · xy=-75,-65 wh=150x36 · gear=XY:c1
- TextField `txtBuildNameWxz`  · xy=-42,-62 wh=84x29 · grp=groupName · gear=Color:c1
- Image `n37`  · xy=42,-62 wh=18x26 · grp=groupName · gear=Disp:upgrade[可升级-无建筑队列],Disp2:c1 · rel→txtBuildNameWxz
- Image `iconUpgrade`  · xy=43,-60 wh=18x26 · grp=groupName · gear=Disp:upgrade[可升级],Disp2:c1 · rel→txtBuildNameWxz
- extGLoader `n5`  · data=gearIcon=1-ui://1dyq9ofssod81w9znsl----<autogen-end>---- · icon=1dyq9ofssod81w9znsm · xy=-91,-71 wh=44x44 · grp=Level · gear=Icon:c1
- TextField `txtBuildLvWxz`  · xy=-85,-64 wh=32x32 · grp=Level · gear=Color:c1
- Group `Level`  · xy=-91,-71 wh=44x44 · gear=Disp:growth[有等级] · rel→txtBuildNameWxz,groupName
- Button `n9`  · xy=39,-137 wh=56x56 · gear=Disp:c1[2.1.选中建筑],Disp2:ButtonDetail · rel→txtBuildNameWxz  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n9
- Image `iconUpgrade2`  · xy=44,-58 wh=18x26 · gear=Disp:upgrade[可升级-资源不足],Disp2:c1 · rel→txtBuildNameWxz
- Graph `touchBg`  · xy=-116,-292 wh=231x369
- Graph `effFree`  · xy=0,-165 wh=0x0 · gear=Disp:c1[1.未选中建筑]

---

## BuildProgress  `r8sr1w9zo9b`

- List `listProgress`  → item: `ui://ps2q46lif5bg1w9zo40`  · xy=0,15 wh=210x34

---

## BuildTips  `pkzy1w9zo98`

trans: `t1`
- Graph `n38`  · xy=-35,-19 wh=70x34 · grp=n41 · rel→labelTip
- Graph `n39`  · xy=0,5 wh=10x10 · grp=n41
- TextField `labelTip`  · data=text=3551----<autogen-end>---- · xy=0,-2 wh=64x42 · grp=n41
- Group `n41`  · xy=-35,-23 wh=70x42

---

## ButtonBubble  `iw791w9zns3`

ctrl: `button`[up,down,over,selectedOver] `type`[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底] `res`[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,建造加速,修复耐久,问答,沙场夺魁可挑战,储备经验,补给点补兵,黑山军奖励,神兽挑战]
trans: `t0` `t2`
- Image `n42`  · xy=62,84 wh=8x5 · grp=n45 · gear=Disp:type[36]
- Image `n26`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底]
- Image `n33`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[收获进度,通用气泡底]
- Image `n25`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[收获已满/科技气泡底]
- Image `n36`  · xy=29,10 wh=67x67 · grp=n45 · gear=Disp:type[伤病气泡底]
- Group `n45`  · xy=28,9 wh=67x79 · grp=n43 · gear=Disp:res[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,修复耐久,问答,沙场夺魁可挑战,储备经验,黑山军奖励,神兽挑战]
- ProgressBar `Progress`  · xy=28,8 wh=68x68 · grp=n43 · gear=Disp:type[收获进度],Disp2:res
  - Image `n0`  · xy=0,0 wh=68x68 · rel→Progress
  - Image `bar`  · xy=-1,-1 wh=69x69 · rel→Progress
- extGLoader `res`  · data=gearIcon=0,1,2,3,34,30,31,32,33,35,36,37,38,39,40,41,42,44,4… · icon=ps2q46lisfivp · xy=62,43 wh=67x67 · grp=resBubble · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底],Icon:res
- Group `resBubble`  · xy=28,9 wh=67x67 · grp=n43
- Image `n23`  · xy=61,48 wh=76x86 · grp=n43 · gear=Disp:res[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,修复耐久,问答,沙场夺魁可挑战,储备经验,黑山军奖励,神兽挑战]
- Graph `eff_01`  · data=uiEffect=12282 · xy=61,38 wh=1x1 · grp=n43 · gear=Disp:res[储备经验]
- Graph `Effglow`  · xy=63,42 wh=0x0 · grp=n43 · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底],Disp2:res
- Group `n43`  · xy=23,5 wh=76x86 · rel→

---

## ComAddSoldierTime  `jwry3a`

- Image `Bg`  · xy=-1,-1 wh=278x36
- TextField `txtShuxing`  · data=text=9998----<autogen-end>---- · xy=34,3 wh=84x29 · rel→Bg
- RichTextField `txtNum`  · xy=193,0 wh=78x29
- Image `n6`  · xy=2,2 wh=36x36
- Graph `n5`  · xy=144,25 wh=128x8
- extGLoader `n3`  · icon=hz0pqm7nnqie1w9zopd · xy=1,1 wh=34x34
- ProgressBar `n4`  · xy=147,27 wh=122x4
  - Graph `bar`  · xy=0,0 wh=61x4 · rel→n4

---

## ComBtnList  `sb0cipkfi0`

- List `listBtn`  → item: `ui://1dyq9ofssod8ipkfhz`  · xy=68,29 wh=261x303

---

## ComBubble  `tn2r1w9zo46`

ctrl: `Clicked`[建筑未选中,建筑选中,士兵模型气泡,村民气泡]
- Button `btnBubble`  · xy=9,-71 wh=148x125 · gear=XY:Clicked  · ctrl: `button`[up,down,over,selectedOver] `type`[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底] `res`[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,建造加速,修复耐久,问答,沙场夺魁可挑战,储备经验,补给点补兵,黑山军奖励,神兽挑战]
  - Image `n42`  · xy=62,84 wh=8x5 · grp=n45 · gear=Disp:type[36]
  - Image `n26`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底]
  - Image `n33`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[收获进度,通用气泡底]
  - Image `n25`  · xy=62,43 wh=67x67 · grp=n45 · gear=Disp:type[收获已满/科技气泡底]
  - Image `n36`  · xy=29,10 wh=67x67 · grp=n45 · gear=Disp:type[伤病气泡底]
  - Group `n45`  · xy=28,9 wh=67x79 · grp=n43 · gear=Disp:res[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,修复耐久,问答,沙场夺魁可挑战,储备经验,黑山军奖励,神兽挑战]
  - ProgressBar `Progress`  · xy=28,8 wh=68x68 · grp=n43 · gear=Disp:type[收获进度],Disp2:res
    - Image `n0`  · xy=0,0 wh=68x68 · rel→Progress
    - Image `bar`  · xy=-1,-1 wh=69x69 · rel→Progress
  - extGLoader `res`  · data=gearIcon=0,1,2,3,34,30,31,32,33,35,36,37,38,39,40,41,42,44,4… · icon=ps2q46lisfivp · xy=62,43 wh=67x67 · grp=resBubble · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底],Icon:res
  - Group `resBubble`  · xy=28,9 wh=67x67 · grp=n43
  - Image `n23`  · xy=61,48 wh=76x86 · grp=n43 · gear=Disp:res[粮草,铜币,铁矿,木材,预备兵,公告,帮助,伤病,科技,求助,治疗收取,演武堂-讲武,冶炼坊-强化石,收获村民,募集村民,云游事件,木牛流马任务,内政官可升级,考工坊科技研究,龙骨水车任务,矿船任务,演武堂-沙场夺魁,免费加速,新功能解锁,外城门加速,塔防挂机奖励,云游宝库,陈情,剿匪,交易,陈情-叹号,清理,盗贼,恶霸,修复耐久,问答,沙场夺魁可挑战,储备经验,黑山军奖励,神兽挑战]
  - Graph `eff_01`  · data=uiEffect=12282 · xy=61,38 wh=1x1 · grp=n43 · gear=Disp:res[储备经验]
  - Graph `Effglow`  · xy=63,42 wh=0x0 · grp=n43 · gear=Disp:type[通用气泡底,收获进度,收获已满/科技气泡底,伤病气泡底],Disp2:res
  - Group `n43`  · xy=23,5 wh=94x86 · rel→btnBubble
- Graph `freeAccelerate`  · xy=-2,-100 wh=1x1

---

## ComBuildProgress  `f5bg1w9zo40`

ctrl: `state`[升级中 ,建造中,治疗中,修复中,训练中,召集中,太学院研究中,考工坊研究中,升级预约中] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n0`  · xy=10,4 wh=194x28 · rel→txtTime
- Image `bgIcon`  · xy=9,3 wh=31x31
- Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
- Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
- Image `n6`  · xy=17,7 wh=14x21 · grp=groupupgrade · gear=Disp:state[治疗中]
- Image `n7`  · xy=16,8 wh=19x20 · grp=groupupgrade · gear=Disp:state[训练中]
- Image `n8`  · xy=14,7 wh=20x23 · grp=groupupgrade · gear=Disp:state[召集中]
- Image `n9`  · xy=14,7 wh=22x21 · grp=groupupgrade · gear=Disp:state[太学院研究中]
- Image `n10`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[修复中]
- Image `n11`  · xy=14,12 wh=22x15 · grp=groupupgrade · gear=Disp:state[考工坊研究中]
- Image `n21`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级预约中]
- Group `groupupgrade`  · xy=13,7 wh=22x23
- TextField `txtTime`  · text=00:00:00 · xy=115,3 wh=78x29 · gear=Disp:state[升级中 ,建造中,治疗中,修复中,训练中,召集中,太学院研究中,考工坊研究中],XY:area · rel→n2
- TextField `n2`  · data=text=6682----gearText=2,3,4,5,6,7,8,18-text_1020|text_5947|t… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state

---

## ComDrillAuto  `t6ks1w9zoae`

ctrl: `isAuto`[否,是]
- Image `n0`  · xy=-166,-20 wh=334x32 · grp=n2 · rel→n1
- TextField `n1`  · data=text=8839----<autogen-end>---- · xy=-166,-20 wh=334x32 · grp=n2
- Group `n2`  · xy=-166,-20 wh=334x32 · gear=Disp:isAuto[是]

---

## en/InsideBuildingInfo  `auqt1w9zob9`

- Image `Bg`  · xy=0,0 wh=304x421 · rel→,ShuxingList
- TextField `txtInfo`  · xy=9,5 wh=291x245 · rel→Bg
- Image `Line`  · xy=9,252 wh=288x1 · rel→txtInfo
- List `ShuxingList`  → item: `ui://ps2q46lirtrj1w9znst`  · xy=11,261 wh=280x147 · rel→txtInfo

---

## InsideBuildingInfo  `rtrj1w9znss`

- Image `Bg`  · xy=0,0 wh=304x336 · rel→,ShuxingList
- TextField `txtInfo`  · xy=9,3 wh=286x164 · grp=n7 · rel→Bg
- Image `Line`  · xy=7,171 wh=288x1 · grp=n7 · rel→txtInfo
- List `ShuxingList`  → item: `ui://ps2q46lirtrj1w9znst`  · xy=11,176 wh=280x147 · grp=n7
- Group `n7`  · xy=7,3 wh=288x320

---

## MenuBase  `6fkt0`

- Component `comBtn`  · xy=41,-123 wh=0x0
  - List `listBtn`  → item: `ui://1dyq9ofssod8ipkfhz`  · xy=68,29 wh=261x303
- Component `infoContainer`  · xy=-427,-130 wh=0x0

---

## NewBuildName  `a2n31w9zo9a`

trans: `in` `out`
- Component `buildName`  · xy=0,0 wh=0x0  · ctrl: `c1`[1.未选中建筑,2.1.选中建筑] `growth`[无等级,有等级] `upgrade`[不可升级,可升级,可升级-资源不足,可升级-无建筑队列] `ButtonDetail`[显示,不显示]
  - extGLoader `n6`  · data=gearIcon=1-ui://1dyq9ofssod81w9znsn----<autogen-end>---- · icon=1dyq9ofsny591w9zo3k · xy=-75,-65 wh=150x36 · grp=groupName · gear=Look:c1,Icon:c1 · rel→txtBuildNameWxz
  - Group `groupName`  · xy=-75,-65 wh=150x36 · gear=XY:c1
  - TextField `txtBuildNameWxz`  · xy=-42,-62 wh=84x29 · grp=groupName · gear=Color:c1
  - Image `n37`  · xy=42,-62 wh=18x26 · grp=groupName · gear=Disp:upgrade[可升级-无建筑队列],Disp2:c1 · rel→txtBuildNameWxz
  - Image `iconUpgrade`  · xy=43,-60 wh=18x26 · grp=groupName · gear=Disp:upgrade[可升级],Disp2:c1 · rel→txtBuildNameWxz
  - extGLoader `n5`  · data=gearIcon=1-ui://1dyq9ofssod81w9znsl----<autogen-end>---- · icon=1dyq9ofssod81w9znsm · xy=-91,-71 wh=44x44 · grp=Level · gear=Icon:c1
  - TextField `txtBuildLvWxz`  · xy=-85,-64 wh=32x32 · grp=Level · gear=Color:c1
  - Group `Level`  · xy=-91,-71 wh=44x44 · gear=Disp:growth[有等级] · rel→txtBuildNameWxz,groupName
  - Button `n9`  · xy=39,-137 wh=56x56 · gear=Disp:c1[2.1.选中建筑],Disp2:ButtonDetail · rel→txtBuildNameWxz  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n9
  - Image `iconUpgrade2`  · xy=44,-58 wh=18x26 · gear=Disp:upgrade[可升级-资源不足],Disp2:c1 · rel→txtBuildNameWxz
  - Graph `touchBg`  · xy=-116,-292 wh=231x369
  - Graph `effFree`  · xy=0,-165 wh=0x0 · gear=Disp:c1[1.未选中建筑]

---

## prgSoldiernum0  `qgqm1w9zoao`

- Graph `bar`  · xy=0,0 wh=58x8 · rel→

---

## ProgressBar_shouyi  `loiy1w9znsc`

- Image `n0`  · xy=0,0 wh=68x68 · rel→
- Image `bar`  · xy=-1,-1 wh=69x69 · rel→

---

## Shuxing_show  `rtrj1w9znst`

- Image `Bg`  · xy=0,0 wh=278x36
- TextField `txtShuxing`  · data=text=1603----<autogen-end>---- · xy=41,3 wh=44x29 · rel→Bg
- RichTextField `txtNum`  · xy=207,4 wh=64x29
- extGLoader `n14`  · icon=ps2q46lisjb11w9znsx · xy=0,1 wh=34x34

---

## vi/ComAddSoldierTime  `frh81w9zobc`

- Image `Bg`  · xy=-1,0 wh=278x36
- TextField `txtShuxing`  · data=text=9998----<autogen-end>---- · xy=34,5 wh=143x26 · rel→Bg
- RichTextField `txtNum`  · xy=193,0 wh=78x29
- Image `n6`  · xy=2,2 wh=36x36
- Graph `n5`  · xy=170,25 wh=102x8
- extGLoader `n3`  · icon=hz0pqm7nnqie1w9zopd · xy=1,1 wh=34x34
- ProgressBar `n4`  · xy=173,27 wh=96x4
  - Graph `bar`  · xy=0,0 wh=48x4 · rel→n4

---

## vi/InsideBuildingInfo  `frh81w9zoba`

- Image `Bg`  · xy=0,0 wh=304x429 · rel→,ShuxingList
- TextField `txtInfo`  · xy=9,5 wh=291x253 · rel→Bg
- Image `Line`  · xy=9,260 wh=288x1 · rel→txtInfo
- List `ShuxingList`  → item: `ui://ps2q46lifrh81w9zobb`  · xy=11,269 wh=280x147 · rel→txtInfo

---

## vi/Shuxing_show  `frh81w9zobb`

- Image `Bg`  · xy=0,0 wh=278x36
- TextField `txtShuxing`  · data=text=1603----<autogen-end>---- · xy=35,5 wh=149x26 · rel→Bg
- RichTextField `txtNum`  · xy=181,4 wh=90x26
- extGLoader `n14`  · icon=ps2q46lisjb11w9znsx · xy=0,1 wh=34x34

---

