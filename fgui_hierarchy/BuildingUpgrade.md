# BuildingUpgrade  `xei9xyf5`

## Assets

- **Atlas**: ``
- **Image**: `bg_build`, `bg_build_up`, `bg_dq`, `bg_jianzhushengji`, `bg_jianzhushengji0`, `bg_lv`, `bg_manji_wz`, `bg_yuz`, `btn_jian`, `btn_jianzhu_diban`, `btn_lock`, `btn_mian`, `btn_shuzi_diban`, `btn_xian`, `btn_xuan2`, `btn_xuanzhong_00`, `btn_xuanzhong_01`, `btn_xuanzhong_02`, `btn_yuyue0`, `btn_yuyue1`, `btn_yuyue2`, `btn_zhuxianbiaoqian`, `en/btn_jianzhu_diban`, `en/icon_shengji`, `icon_bg_shuxing`, `icon_bingying`, `icon_building_bingying`, `icon_building_zhucheng`, `icon_dengji`, `icon_di`, `icon_di2`, `icon_guan`, `icon_jianshe`, `icon_jianzaozhi`, `icon_kai`, `icon_manji`, `icon_shengji`, `icon_shengji_bai`, `icon_xiufu`, `icon_yuding`, `icon_zhandouli`, `img_build_0`, `img_duilie`, `img_jdt`, `img_suo`, `img_xuan`, `ixon_shuxing_01`, `ixon_shuxing_02`, `ixon_shuxing_03`, `ixon_shuxing_04`, `ixon_shuxing_05`, `ixon_wt`, `line_build`, `line_build2`, `prg_baoding`, `vi/btn_jianzhu_diban`, `vi/icon_shengji`

---

## BuildingPreview  `q694z6niaf`

trans: `in`
- Image `imgBg`  · xy=-160,-120 wh=1580x960 · rel→
- Image `imgBg1`  · xy=701,-265 wh=718x1251 · rel→
- Label `title`  · data=title=14270----<autogen-end>---- · title=建筑总览 · xy=0,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→title
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→title
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=建筑总览 · xy=122,6 wh=116x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=262,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→title
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→title  · ctrl: `button`[up,down,over,selectedOver]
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
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→title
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
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→title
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
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→title
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→title
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→title  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→title  · ctrl: `button`[up,down]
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
  - Group `groupUnion`  · xy=1259,26 wh=0x0 · rel→title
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
  - Group `groupContri`  · xy=707,0 wh=524x56 · gear=Disp:resources[贡献商店] · rel→title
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
  - Group `groupSteel`  · xy=1255,26 wh=0x0 · rel→title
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
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→title
  - Image `n192`  · xy=1104,14 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,-2 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,25 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,6 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,3 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→title
  - Image `n259`  · xy=904,14 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,25 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,3 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,3 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,3 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→title
  - Image `n229`  · xy=1104,14 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,25 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,-2 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,6 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,4 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[赛季商店] · rel→title
  - Image `n242`  · xy=1103,13 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,23 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,9 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,3 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,3 wh=172x44 · gear=Disp:resources[星石] · rel→title
  - Image `n267`  · xy=1060,13 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,4 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,-2 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,8 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,-2 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→title
- Component `allBuildings`  · xy=8,51 wh=896x646 · rel→
  - Component `comBuilding`  · xy=-29,-43 wh=833x353 · rel→subListBuilding
    - Image `imageLeveBg`  · xy=42,159 wh=315x143 · rel→subListBuilding
    - Button `btnMainCity`  · xy=367,73 wh=177x128  · ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
      - Image `bgSelect`  · xy=7,0 wh=162x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
      - extGLoader `iconBuilding`  · xy=88,66 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→btnMainCity
      - Image `n13`  · xy=27,19 wh=118x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
      - Image `imageSelectSmall`  · xy=9,54 wh=158x70 · grp=groupBuilding · gear=Disp2:select
      - Group `groupBuilding`  · xy=7,-4 wh=162x141 · gear=Disp:type[其他建筑] · rel→btnMainCity
      - Image `bgSelectBig`  · xy=-18,-27 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
      - extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=87,61 wh=188x130 · grp=groupMainCity · rel→btnMainCity
      - Image `imageSelectBig`  · xy=-16,54 wh=204x76 · grp=groupMainCity · gear=Disp2:select
      - Group `groupMainCity`  · xy=-18,-27 wh=212x157 · gear=Disp:type[君主殿] · rel→btnMainCity
      - Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
      - Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
      - Image `bgName`  · xy=20,107 wh=132x28 · gear=XY:type · rel→groupBuilingName,btnMainCity
      - TextField `textName`  · data=text=12140----<autogen-end>---- · xy=36,108 wh=40x26 · grp=groupBuilingName
      - TextField `textLevel`  · xy=76,108 wh=48x26 · grp=groupBuilingName
      - Image `iconUpLevel`  · xy=124,113 wh=12x20 · grp=groupBuilingName · gear=Disp:state[可升级]
      - Group `groupBuilingName`  · xy=36,108 wh=100x26 · gear=XY:type · rel→btnMainCity
      - Component `upTime`  · xy=-16,86 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→btnMainCity  · ctrl: `state`[升级中 ,建造中,预约中]
        - Image `n0`  · xy=18,4 wh=180x28
        - Image `bgIcon`  · xy=9,3 wh=31x31
        - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
        - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
        - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
        - Group `groupupgrade`  · xy=13,7 wh=22x23
        - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
        - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
      - Graph `effectPointFinish`  · xy=84,63 wh=1x1
      - Image `imageTaskTips`  · data=src=ui/buildingupgrade/btn_zhuxianbiaoqian.png----<autogen-e… · xy=-16,28 wh=22x52 · gear=Disp:taskTips[显示],XY:type
      - Component `comBub`  · xy=89,-3 wh=0x0
      - Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=FreeTips
      - Group `FreeTips`  · xy=8,107 wh=26x36 · gear=Disp:freeTips[显示],XY:type · rel→bgName
      - Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=RecommendTips
      - Group `RecommendTips`  · xy=8,107 wh=26x36 · gear=Disp:recommendTips[显示],XY:type · rel→bgName
    - List `subListBuilding`  → item: `ui://xei9xyf5q694z6nias`  · xy=22,236 wh=810x66
- Component `Queue`  · xy=20,615 wh=680x101 · rel→  · ctrl: `state`[空闲中,升级中，预约队列未满,预约队列已满]
  - Image `n3`  · xy=38,10 wh=87x84
  - Image `n4`  · xy=34,61 wh=96x24
  - TextField `n0`  · data=text=11938----<autogen-end>---- · xy=58,24 wh=48x56
  - TextField `txtState`  · data=text=1971----gearText=1,2-text_11244|text_11245-text_1971---… · text=空闲中 · xy=61,59 wh=44x29 · gear=Text:state
  - List `listQueue`  · xy=124,7 wh=546x85
- Component `viewRight`  · xy=790,70 wh=490x639 · rel→  · ctrl: `c1`[未解锁,已解锁(升级),满级,建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足] `freeAccelerate`[免费加速,元宝加速] `bypass`[当前等级,旧等级,前置未建造等级] `showMulti`[显示,隐藏]
  - Image `line`  · xy=13,51 wh=469x6 · grp=n100
  - TextField `txtBuildingTitle`  · xy=13,0 wh=111x52 · grp=n100
  - Group `n100`  · xy=13,0 wh=469x57 · grp=n116 · rel→viewRight
  - Image `n61`  · xy=15,67 wh=26x38 · grp=level_up
  - Graph `n62`  · xy=12,64 wh=470x36 · grp=level_up
  - Component `n63`  · xy=58,65 wh=391x34 · grp=level_up  · ctrl: `max`[未满级,已满级]
    - TextField `n21`  · data=text=1360----<autogen-end>---- · xy=0,2 wh=44x29 · grp=n25 · rel→n63
    - TextField `n22`  · xy=291,2 wh=24x29 · grp=n25 · gear=Disp:max[未满级] · rel→n24
    - Image `n24`  · xy=313,1 wh=32x32 · grp=n25 · gear=Disp:max[未满级] · rel→n23
    - TextField `n23`  · xy=343,2 wh=44x29 · grp=n25 · rel→n63
    - Group `n25`  · xy=0,1 wh=326x32
  - List `listAttr`  → item: `ui://xei9xyf5q694z6niau`  · xy=12,105 wh=470x158 · grp=level_up · gear=Size:bypass
  - Button `btnTanhao`  · xy=440,54 wh=50x56 · grp=level_up  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=25,28 wh=50x50 · gear=Color:button · rel→btnTanhao
  - Group `level_up`  · xy=12,54 wh=478x209 · grp=n116 · gear=Disp:c1[未解锁,已解锁(升级),建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足] · rel→n100
  - TextField `n71`  · data=text=1231----<autogen-end>---- · xy=12,405 wh=100x34 · grp=build_lock
  - Image `n72`  · xy=12,435 wh=470x1 · grp=build_lock
  - List `listConstrain`  → item: `ui://xei9xyf5o8inc`  · xy=12,440 wh=470x203 · grp=build_lock
  - Group `build_lock`  · xy=12,405 wh=470x238 · grp=n148 · gear=Disp:c1[未解锁] · rel→viewRight
  - TextField `n147`  · data=text=8319----<autogen-end>---- · xy=245,550 wh=224x29 · grp=build_lack
  - Button `n76`  · data=title=8318----<autogen-end>---- · title=前往获取资源 · xy=245,601 wh=480x68 · grp=build_lack  · ctrl: `button`[up,down,disabled]
    - Image `n8`  · xy=0,0 wh=480x68 · gear=Disp:button[disabled] · rel→n76
    - Image `btn_blue_00`  · xy=0,0 wh=480x68 · gear=Disp:button[up,down] · rel→n76
    - TextField `title`  · text=前往获取资源 · xy=153,14 wh=172x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
  - Group `build_lack`  · xy=5,536 wh=480x99 · grp=n148 · gear=Disp:c1[资源不足] · rel→viewRight
  - Image `n142`  · xy=274,276 wh=26x26 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
  - TextField `n140`  · data=text=12138----<autogen-end>---- · xy=298,274 wh=184x29 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
  - TextField `n67`  · data=text=2260----gearText=7-text_5092-text_2260----<autogen-end>… · text=升级消耗 · xy=12,272 wh=76x34 · grp=build_cost · gear=Text:c1
  - Image `n68`  · xy=12,302 wh=470x1 · grp=build_cost
  - List `listCost`  → item: `ui://xei9xyf5q694z6niav`  · xy=12,313 wh=470x80 · grp=build_cost
  - Group `build_cost`  · xy=12,272 wh=470x121 · grp=n148 · gear=Disp:c1[未解锁,已解锁(升级),资源不足,已解锁（建造）,已解锁（可预约）,繁荣度不足],Disp2:bypass
  - Image `n78`  · xy=179,540 wh=26x26 · grp=groupupdate · rel→n79
  - TextField `n79`  · xy=202,535 wh=90x34 · grp=groupupdate
  - Group `groupupdate`  · xy=179,535 wh=111x34 · grp=build_upgrade
  - Image `imageCost_upgrade`  · xy=-11,551 wh=50x50 · grp=groupGold_upgrade
  - TextField `txtCost_upgrade`  · data=text=5973----<autogen-end>---- · xy=10,551 wh=24x29 · grp=groupGold_upgrade · rel→imageCost_upgrade
  - Group `groupGold_upgrade`  · xy=-36,526 wh=70x50 · grp=build_upgrade · gear=Disp:freeAccelerate[元宝加速]
  - Button `btnFinished`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=245,598 wh=218x68 · grp=build_upgrade  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=218x68 · gear=Disp:Button[disable] · rel→btnFinished
    - Image `btn_yellow_00`  · xy=0,0 wh=218x68 · gear=Disp:Button[up,down] · rel→btnFinished
    - TextField `title`  · text=立即完成 · xy=109,34 wh=188x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=205,12 wh=0x0 · rel→btnFinished
  - Button `btnSpeed`  · data=title=1077----gearText=16-text_11254-text_1077----<autogen-e… · title=升级 · xy=245,598 wh=480x68 · grp=build_upgrade · gear=Text:c1  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→btnSpeed
    - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→btnSpeed
    - TextField `title`  · text=升级 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→btnSpeed
  - TextField `txtFree`  · xy=245,550 wh=246x29 · grp=build_upgrade · gear=Disp:freeAccelerate[免费加速]
  - Group `build_upgrade`  · xy=-36,526 wh=521x106 · grp=n148 · gear=Disp:c1[已解锁(升级),已解锁（可预约）] · rel→viewRight
  - Image `n84`  · xy=13,336 wh=470x1 · grp=build_update
  - Graph `n193`  · xy=14,387 wh=470x36 · grp=n200
  - Image `n194`  · xy=12,387 wh=36x36 · grp=n200
  - TextField `n195`  · data=text=2786----<autogen-end>---- · xy=51,390 wh=84x29 · grp=n200
  - Graph `n196`  · xy=21,398 wh=18x2 · grp=n200
  - Graph `n197`  · xy=21,404 wh=18x2 · grp=n200
  - Graph `n198`  · xy=21,410 wh=18x2 · grp=n200
  - TextField `n199`  · xy=434,391 wh=30x29 · grp=n200
  - Group `n200`  · xy=12,387 wh=472x36 · grp=build_update
  - Graph `n87`  · xy=14,346 wh=470x36 · grp=build_update
  - Image `n85`  · xy=12,346 wh=36x36 · grp=build_update
  - TextField `n88`  · data=text=5987----<autogen-end>---- · xy=51,349 wh=84x29 · grp=build_update
  - Image `n86`  · xy=14,348 wh=32x32 · grp=build_update
  - TextField `n89`  · xy=388,350 wh=76x29 · grp=build_update
  - TextField `n83`  · data=text=5847----gearText=1,8-text_5846|text_5846-text_5847----<… · text=建造时间 · xy=12,299 wh=100x34 · grp=build_update · gear=Text:c1
  - Group `build_update`  · xy=12,299 wh=472x124 · grp=n148 · gear=Disp:c1[建造中,升级中],Disp2:bypass
  - Image `imageCost_update`  · xy=118,550 wh=50x50 · grp=groupGold_update
  - TextField `txtCost_update`  · data=text=5973----<autogen-end>---- · xy=139,550 wh=24x29 · grp=groupGold_update · rel→imageCost_update
  - Group `groupGold_update`  · xy=93,525 wh=70x50 · grp=build_Btnupdate · gear=Disp:freeAccelerate[元宝加速]
  - TextField `txtFree_update`  · xy=245,549 wh=246x29 · grp=build_Btnupdate · gear=Disp:freeAccelerate[免费加速]
  - Button `btnSpeed_update`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=244,598 wh=480x68 · grp=groupSpped · gear=Size:freeAccelerate  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→btnSpeed_update
    - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→btnSpeed_update
    - TextField `title`  · text=立即完成 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→btnSpeed_update
  - Button `btnSpeed2`  · data=title=9267----<autogen-end>---- · title=加速完成 · xy=356,599 wh=218x68 · grp=groupSpped · gear=Disp:freeAccelerate[元宝加速]  · ctrl: `button`[up,down,disabled]
    - Image `n8`  · xy=0,0 wh=218x68 · gear=Disp:button[disabled] · rel→btnSpeed2
    - Image `btn_blue_00`  · xy=0,0 wh=218x68 · gear=Disp:button[up,down] · rel→btnSpeed2
    - TextField `title`  · text=加速完成 · xy=50,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
  - Group `groupSpped`  · xy=4,564 wh=480x68 · grp=build_Btnupdate · rel→viewRight
  - Group `build_Btnupdate`  · xy=4,525 wh=480x107 · grp=n148 · gear=Disp:c1[升级中],Disp2:bypass · rel→viewRight
  - Button `n135`  · data=title=8617----<autogen-end>---- · title=取消预约 · xy=245,600 wh=480x68 · grp=build_Reserve  · ctrl: `button`[up,down,disabled]
    - Image `n8`  · xy=0,0 wh=480x68 · gear=Disp:button[disabled] · rel→n135
    - Image `btn_blue_00`  · xy=0,0 wh=480x68 · gear=Disp:button[up,down] · rel→n135
    - TextField `title`  · text=取消预约 · xy=181,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
  - Group `build_Reserve`  · xy=5,566 wh=480x68 · grp=n148 · gear=Disp:c1[预约中]
  - Image `n149`  · xy=13,336 wh=470x1 · grp=build_yuyue
  - Graph `n150`  · xy=14,346 wh=470x36 · grp=build_yuyue
  - Image `n151`  · xy=12,346 wh=36x36 · grp=build_yuyue
  - TextField `n153`  · data=text=9279----<autogen-end>---- · xy=51,349 wh=84x29 · grp=build_yuyue
  - Image `n176`  · xy=15,349 wh=30x30 · grp=build_yuyue
  - TextField `n154`  · data=text=9283----<autogen-end>---- · xy=404,349 wh=64x29 · grp=build_yuyue
  - Graph `n159`  · xy=14,388 wh=470x36 · grp=build_yuyue
  - Image `n160`  · xy=12,388 wh=36x36 · grp=build_yuyue
  - TextField `n162`  · data=text=2786----<autogen-end>---- · xy=51,391 wh=84x29 · grp=build_yuyue
  - Graph `n171`  · xy=21,399 wh=18x2 · grp=build_yuyue
  - Graph `n172`  · xy=21,405 wh=18x2 · grp=build_yuyue
  - Graph `n173`  · xy=21,411 wh=18x2 · grp=build_yuyue
  - TextField `n163`  · xy=438,391 wh=30x29 · grp=build_yuyue
  - Graph `n165`  · xy=14,430 wh=470x36 · grp=build_yuyue
  - Image `n166`  · xy=12,430 wh=36x36 · grp=build_yuyue
  - Image `n167`  · xy=14,432 wh=32x32 · grp=build_yuyue
  - TextField `n168`  · data=text=5846----<autogen-end>---- · xy=51,433 wh=84x29 · grp=build_yuyue
  - TextField `n169`  · xy=392,433 wh=76x29 · grp=build_yuyue
  - TextField `n156`  · data=text=5847----gearText=1,8,17-text_5846|text_5846|text_8500-t… · text=建造时间 · xy=12,299 wh=100x34 · grp=build_yuyue · gear=Text:c1
  - Group `build_yuyue`  · xy=12,299 wh=472x167 · grp=n148 · gear=Disp:c1[预约中],Disp2:bypass
  - TextField `n137`  · data=text=8744----<autogen-end>---- · xy=13,409 wh=469x29 · grp=no_clout
  - List `listClout`  → item: `ui://xei9xyf5pixkz6nibg`  · xy=13,440 wh=470x192 · grp=no_clout
  - Group `no_clout`  · xy=13,409 wh=470x223 · grp=n148 · gear=Disp:c1[繁荣度不足],Disp2:bypass · rel→viewRight
  - Group `n148`  · xy=-36,272 wh=521x371 · grp=n116 · gear=Disp:bypass[当前等级]
  - Image `n143`  · xy=173,442 wh=144x27 · grp=n146
  - Image `n144`  · xy=197,404 wh=96x35 · grp=n146
  - TextField `n145`  · data=text=12141----<autogen-end>---- · xy=245,455 wh=104x29 · grp=n146
  - Group `n146`  · xy=173,404 wh=144x66 · grp=n116 · gear=Disp:c1[未解锁,已解锁(升级),建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足],Disp2:bypass
  - Button `n123`  · data=title=1059----<autogen-end>---- · title=建造 · xy=245,596 wh=480x68 · grp=build_building  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→n123
    - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→n123
    - TextField `title`  · text=建造 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→n123
  - Image `n120`  · xy=187,537 wh=26x26 · grp=groupbuildtxt · rel→n121
  - TextField `n121`  · xy=210,532 wh=90x34 · grp=groupbuildtxt
  - Group `groupbuildtxt`  · xy=187,532 wh=113x34 · grp=groupBuilding
  - TextField `txtBuildingFree`  · xy=434,548 wh=266x29 · grp=groupBuilding
  - Group `groupBuilding`  · xy=187,532 wh=113x34 · grp=build_building · rel→n123
  - Group `build_building`  · xy=5,532 wh=480x98 · grp=n116 · gear=Disp:c1[已解锁（建造）],Disp2:bypass · rel→viewRight
  - Image `n92`  · xy=140,230 wh=210x210 · grp=build_max
  - Image `n93`  · xy=140,230 wh=210x210 · grp=build_max
  - Image `n94`  · xy=143,337 wh=202x33 · grp=build_max · rel→txtBuildingMax
  - Image `n95`  · xy=197,297 wh=96x35 · grp=build_max
  - TextField `txtBuildingMax`  · data=text=5673----<autogen-end>---- · xy=245,353 wh=158x32 · grp=build_max
  - Group `build_max`  · xy=140,230 wh=210x210 · grp=n116 · gear=Disp:c1[满级]
  - Group `n116`  · xy=-36,0 wh=526x643
  - ComboBox `n141`  · title=标题字 · xy=312,7 wh=170x42  · ctrl: `button`[up,down] `lock`[已解锁,未解锁] `empty`[否,是] `Enable`[多目标可选（显示）,一个生产目标（隐藏）]
    - Image `n0`  · xy=0,1 wh=170x40 · gear=Disp:button[] · rel→n141
    - Image `icon_01`  · xy=132,16 wh=16x9 · gear=Disp:button[down],Disp2:Enable · rel→n0
    - Image `icon_02`  · xy=132,16 wh=16x9 · gear=Disp:button[up],Look:button,Disp2:Enable · rel→n0
    - TextField `title`  · text=标题字 · xy=73,20 wh=70x32 · gear=Disp:empty[否] · rel→n141
    - Image `imgLock`  · xy=20,22 wh=24x24 · gear=Disp:lock[未解锁]
    - TextField `txtEmpty`  · data=text=11214----<autogen-end>---- · xy=73,20 wh=76x34 · gear=Disp:empty[是] · rel→n141
  - Component `comUpgradeLevel`  · xy=245,508 wh=446x30 · gear=Disp:c1[已解锁(升级),已解锁（可预约）],Disp2:showMulti
    - Image `n0`  · xy=0,0 wh=446x30
    - List `n1`  → item: `ui://xei9xyf5f57vz6nibs`  · xy=111,2 wh=320x26
    - TextField `n2`  · data=text=9277----<autogen-end>---- · xy=14,0 wh=84x29
- Graph `Guide1`  · xy=320,75 wh=212x154 · rel→allBuildings
- Graph `locationGuide1`  · xy=205,292 wh=0x0 · rel→allBuildings
- Graph `Guide2`  · xy=8,653 wh=785x102 · rel→allBuildings
- Graph `locationGuide2`  · xy=104,556 wh=0x0 · rel→allBuildings
- Component `n127`  · xy=7,645 wh=142x42 · rel→  · ctrl: `state`[开启,关闭]
  - TextField `n0`  · data=gearText=0,1-none|none----<autogen-end>---- · xy=43,6 wh=0x0 · gear=Text:state
  - Button `n2`  · xy=1,1 wh=142x42  · ctrl: `button`[up,down,over,selectedOver]
    - TextField `n2`  · data=text=8340----gearText=1,3-text_8339|text_8339-text_8340----<… · text=关 · xy=55,4 wh=26x32 · gear=XY:button,Color:button,Text:button
    - Image `n0`  · xy=0,0 wh=142x42 · gear=Disp:button[up,over] · rel→n2
    - Image `n1`  · xy=0,0 wh=142x42 · gear=Disp:button[down,selectedOver] · rel→n2
    - TextField `n3`  · data=text=9757----<autogen-end>---- · xy=45,6 wh=84x29 · gear=XY:button,Color:button

---

## BuildingUpgrade  `b5f91h`

ctrl: `c1`[未解锁,已解锁（可升级）,满级,建造中,升级中,资源不足,已解锁（可预约）,预约中,繁荣度不足] `freeAccelerate`[免费加速,元宝加速] `model`[隐藏,显示] `bypass`[当前等级,旧等级,前置未建造等级]
trans: `in`
- Graph `n118`  · xy=640,0 wh=658x720 · rel→
- Image `imgBg1`  · xy=-172,-120 wh=1620x960 · rel→
- Label `title`  · xy=1,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→title
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→title
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · xy=122,6 wh=80x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=226,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=40,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Group `leftPanel`  · xy=94,-2 wh=213x56 · gear=Disp:showLeftPanel[展示,背包]
  - Component `ybBig`  · xy=1026,-1 wh=150x44 · gear=Disp:resources[仅主界面元宝] · rel→title
    - Image `n1`  · xy=32,22 wh=522x44
    - Image `btnAdd`  · xy=98,0 wh=46x46
    - TextField `quantity`  · text=30000 · xy=34,7 wh=63x29
  - Button `btnItemBought`  · xy=893,8 wh=164x34 · gear=Disp:resources[跨服拍卖活动界面] · rel→title  · ctrl: `button`[up,down,over,selectedOver]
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
  - Group `n49`  · xy=1281,4 wh=0x0 · grp=n50 · rel→title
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
  - Group `n50`  · xy=1281,3 wh=0x1 · gear=Disp:resources[] · rel→title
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
  - Group `groupZB`  · xy=1259,2 wh=0x0 · gear=Disp:resources[预备兵和粮草（征兵）,粮草(募兵所),S4+征兵,仅显示预备兵] · rel→title
  - Component `exp_neizheng`  · xy=1117,4 wh=150x36 · gear=Disp:resources[仅内政经验] · rel→title
    - TextField `quantity`  · text=9999999 · xy=147,18 wh=80x32 · rel→exp_neizheng
    - extGLoader `Icon`  · icon=hz0pqm7nsw9lipkful · xy=49,18 wh=36x36 · rel→quantity
  - TextField `n23`  · data=text=11232----<autogen-end>---- · xy=447,9 wh=0x29 · grp=n29
  - TextField `n26`  · data=text=11233----<autogen-end>---- · xy=1175,8 wh=0x29 · grp=n29
  - TextField `n30`  · data=text=11215----<autogen-end>----text=4154 · xy=1092,14 wh=0x32 · grp=n29
  - TextField `n31`  · xy=1194,14 wh=26x34 · grp=n29
  - Group `n29`  · xy=447,8 wh=365x40 · gear=Disp:resources[不显示] · rel→ls
  - Button `Return2`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→title  · ctrl: `button`[up,down]
    - Image `return_00`  · xy=2,2 wh=84x38
  - Button `Return`  · xy=27,3 wh=170x80 · gear=Disp:showLeftPanel[展示,背包] · rel→title  · ctrl: `button`[up,down]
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
  - Group `groupUnion`  · xy=1259,26 wh=0x0 · rel→title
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
  - Group `groupContri`  · xy=707,0 wh=524x56 · gear=Disp:resources[贡献商店] · rel→title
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
  - Group `groupSteel`  · xy=1255,26 wh=0x0 · rel→title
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
  - Group `groupCeShu`  · xy=890,-3 wh=353x198 · gear=Disp:resources[屯田] · rel→title
  - Image `n192`  · xy=1104,14 wh=140x24 · grp=groupPVPPoint
  - Button `btnPointTips`  · xy=1212,-2 wh=56x56 · grp=groupPVPPoint  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnPointTips
  - TextField `txtPointCnt`  · text=99999999 · xy=1181,25 wh=83x29 · grp=groupPVPPoint
  - extGLoader `iconPoint`  · icon=hz0pqm7nsw9lipkful · xy=1103,6 wh=40x40 · grp=groupPVPPoint
  - Graph `guidePoint`  · xy=1086,3 wh=172x43 · grp=groupPVPPoint · rel→btnPointTips
  - Group `groupPVPPoint`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[武勋商店,武勋商店（S5+）] · rel→title
  - Image `n259`  · xy=904,14 wh=150x24 · grp=groupPVPPoint2
  - TextField `txtPointCnt2`  · text=99999999 · xy=981,25 wh=93x29 · grp=groupPVPPoint2
  - extGLoader `iconPoint2`  · icon=gylc95zpiffx2c · xy=903,3 wh=40x40 · grp=groupPVPPoint2
  - Graph `guidePoint2`  · xy=886,3 wh=172x43 · grp=groupPVPPoint2
  - Group `groupPVPPoint2`  · xy=886,3 wh=172x43 · gear=Disp:resources[武勋商店（S5+）] · rel→title
  - Image `n229`  · xy=1104,14 wh=140x24 · grp=groupSeason
  - TextField `txtSeason`  · text=99999999 · xy=1182,25 wh=83x29 · grp=groupSeason
  - Button `btnSeason`  · xy=1212,-2 wh=56x56 · grp=groupSeason  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnSeason
  - extGLoader `iconSeason`  · icon=hz0pqm7n9bl11w9zon1 · xy=1103,6 wh=40x40 · grp=groupSeason
  - Graph `guideSeason`  · xy=1086,4 wh=172x43 · grp=groupSeason
  - Group `groupSeason`  · xy=1086,-2 wh=182x56 · gear=Disp:resources[赛季商店] · rel→title
  - Image `n242`  · xy=1103,13 wh=140x24 · grp=groupJewelMoney
  - TextField `txtJewelMoneyNum`  · text=99999999 · xy=1187,23 wh=83x29 · grp=groupJewelMoney
  - extGLoader `iconJewelMoneyNum`  · icon=hz0pqm7nekxw1w9zona · xy=1102,9 wh=38x38 · grp=groupJewelMoney
  - Graph `guideJewelMoneyNum`  · xy=1085,3 wh=172x43 · grp=groupJewelMoney
  - Group `groupJewelMoney`  · xy=1085,3 wh=172x44 · gear=Disp:resources[星石] · rel→title
  - Image `n267`  · xy=1060,13 wh=170x24 · grp=groupVote
  - extGLoader `n280`  · xy=1057,4 wh=144x144 · grp=groupVote · gear=Disp:resources[称谓评定-指挥,称谓评定-政务],Icon:resources
  - Button `btnVoteiTips`  · xy=1190,-2 wh=56x56 · grp=groupVote  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnVoteiTips
  - TextField `txtVoteCnt`  · text=99999999 · xy=1097,8 wh=99x34 · grp=groupVote
  - Group `groupVote`  · xy=1057,-2 wh=189x150 · gear=Disp:resources[称谓评定-指挥,称谓评定-政务] · rel→title
- Graph `effName`  · xy=772,149 wh=0x0 · rel→n84
- Graph `effBuild`  · xy=194,362 wh=0x0
- Image `n109`  · xy=883,291 wh=210x210 · grp=builid_max
- Image `n110`  · xy=883,291 wh=210x210 · grp=builid_max
- Image `n112`  · xy=875,396 wh=226x38 · grp=builid_max
- Image `n113`  · xy=940,358 wh=96x35 · grp=builid_max · gear=Disp2:c1
- TextField `txtBuildingMax`  · data=text=5673----<autogen-end>---- · xy=881,394 wh=214x42 · grp=builid_max · gear=Disp:c1[满级]
- Group `builid_max`  · xy=875,291 wh=226x210 · grp=n93 · gear=Disp:c1[满级]
- Image `n85`  · xy=710,130 wh=32x38 · grp=level_up
- Graph `n84`  · xy=746,131 wh=510x36 · grp=level_up
- Component `n6`  · xy=1094,132 wh=150x34 · grp=level_up  · ctrl: `max`[未满级,已满级]
  - TextField `n21`  · data=text=1360----<autogen-end>---- · xy=-336,2 wh=44x29
  - TextField `n22`  · text=99 · xy=19,2 wh=24x29 · gear=Disp:max[未满级] · rel→n24
  - TextField `n23`  · text=9999 · xy=74,2 wh=44x29
  - Image `n24`  · xy=41,1 wh=32x32 · gear=Disp:max[未满级] · rel→n23
- List `listAttr`  → item: `ui://xei9xyf5o8ina`  · xy=708,172 wh=548x152 · grp=level_up · gear=Size:bypass
- Button `btnTanhao`  · xy=1206,121 wh=56x56 · grp=level_up  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnTanhao
- Group `level_up`  · xy=708,121 wh=554x203 · grp=n93 · gear=Disp:c1[未解锁,已解锁（可升级）,建造中,升级中,资源不足,已解锁（可预约）,预约中,繁荣度不足]
- TextField `n73`  · data=text=5847----gearText=1,4-text_5846|text_5846-text_5847----<… · text=建造时间 · xy=709,329 wh=100x34 · grp=build_update · gear=Text:c1
- Image `n90`  · xy=708,363 wh=548x1 · grp=build_update
- Image `n91`  · xy=708,370 wh=36x36 · grp=build_update
- Image `n92`  · xy=710,372 wh=32x32 · grp=build_update
- Graph `n89`  · xy=746,370 wh=510x36 · grp=build_update
- TextField `n76`  · data=text=5987----<autogen-end>---- · xy=760,373 wh=84x29 · grp=build_update
- TextField `n78`  · xy=1167,373 wh=76x29 · grp=build_update
- Group `build_update`  · xy=708,329 wh=548x77 · grp=n183 · gear=Disp:c1[建造中,升级中],Disp2:bypass
- TextField `n28`  · data=text=1231----<autogen-end>---- · xy=709,455 wh=92x32 · grp=build_lock
- Image `n88`  · xy=711,489 wh=548x1 · grp=build_lock
- List `listConstrain`  → item: `ui://xei9xyf5o8inc`  · xy=709,497 wh=550x203 · grp=build_lock
- Group `build_lock`  · xy=709,455 wh=550x245 · grp=n183 · gear=Disp:c1[未解锁]
- TextField `n147`  · data=text=8319----<autogen-end>---- · xy=716,589 wh=536x34 · grp=build_lack
- Button `n145`  · data=title=8318----<autogen-end>---- · title=前往获取资源 · xy=706,619 wh=557x68 · grp=build_lack  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=557x68 · gear=Disp:button[disabled] · rel→n145
  - Image `btn_blue_00`  · xy=0,0 wh=557x68 · gear=Disp:button[up,down] · rel→n145
  - TextField `title`  · text=前往获取资源 · xy=191,14 wh=172x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Group `build_lack`  · xy=706,589 wh=557x98 · grp=n183 · gear=Disp:c1[资源不足]
- TextField `n27`  · data=text=8600----gearText=0,1,3-text_8600|text_6820|text_5092-te… · text=建造需求 · xy=709,329 wh=76x34 · grp=build_cost · gear=Text:c1
- Image `n184`  · xy=1045,334 wh=26x26 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
- TextField `n185`  · data=text=12138----<autogen-end>---- · xy=1071,332 wh=184x29 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
- Image `n87`  · xy=708,363 wh=548x1 · grp=build_cost
- List `listCost`  → item: `ui://xei9xyf5ir861j`  · xy=708,370 wh=548x80 · grp=build_cost
- Group `build_cost`  · xy=708,329 wh=548x121 · grp=n183 · gear=Disp:c1[未解锁,已解锁（可升级）,资源不足,已解锁（可预约）,繁荣度不足]
- Image `imageCost_upgrade`  · xy=973,606 wh=50x50 · grp=groupGold_upgrade
- TextField `txtCost_upgrade`  · data=text=5973----<autogen-end>---- · xy=994,606 wh=24x29 · grp=groupGold_upgrade · rel→imageCost_upgrade
- Group `groupGold_upgrade`  · xy=948,581 wh=70x50 · grp=build_upgrade · gear=Disp:c1[已解锁（可升级）,已解锁（可预约）],Disp2:freeAccelerate
- Image `n128`  · xy=928,595 wh=26x26 · grp=groupupdate · rel→n80
- TextField `n80`  · xy=951,590 wh=90x34 · grp=groupupdate
- Group `groupupdate`  · xy=928,590 wh=113x34 · grp=build_upgrade · gear=Disp:c1[已解锁（可升级）,已解锁（可预约）]
- Button `btnSpeed`  · data=title=1077----gearText=7-text_11254-text_1077----<autogen-en… · title=升级 · xy=706,619 wh=557x68 · grp=build_upgrade · gear=Text:c1  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=557x68 · gear=Disp:Button[disable] · rel→btnSpeed
  - Image `btn_yellow_00`  · xy=0,0 wh=557x68 · gear=Disp:Button[up,down] · rel→btnSpeed
  - TextField `title`  · text=升级 · xy=278,34 wh=527x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=544,12 wh=0x0 · rel→btnSpeed
- TextField `txtFree_upgrade`  · xy=985,592 wh=278x29 · grp=build_upgrade · gear=Disp:c1[已解锁（可升级）,已解锁（可预约）],Disp2:freeAccelerate
- Button `n47`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=850,619 wh=275x68 · grp=build_upgrade  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=275x68 · gear=Disp:Button[disable] · rel→n47
  - Image `btn_yellow_00`  · xy=0,0 wh=275x68 · gear=Disp:Button[up,down] · rel→n47
  - TextField `title`  · text=立即完成 · xy=137,34 wh=245x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=262,12 wh=0x0 · rel→n47
- Group `build_upgrade`  · xy=706,581 wh=557x106 · grp=n183 · gear=Disp:c1[已解锁（可升级）,已解锁（可预约）]
- Image `imageCost_update`  · xy=838,603 wh=50x50 · grp=groupGold_update
- TextField `txtCost_construction`  · data=text=5973----<autogen-end>---- · xy=859,603 wh=24x29 · grp=groupGold_update · rel→imageCost_update
- Group `groupGold_update`  · xy=813,578 wh=70x50 · grp=build_Btnupdate · gear=Disp:c1[建造中,升级中],Disp2:freeAccelerate
- TextField `txtFree`  · xy=989,590 wh=278x29 · grp=build_Btnupdate · gear=Disp2:freeAccelerate
- Button `btnSpeed1`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=706,619 wh=557x68 · grp=groupSpeed · gear=Size:freeAccelerate,Disp2:freeAccelerate  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=557x68 · gear=Disp:Button[disable] · rel→btnSpeed1
  - Image `btn_yellow_00`  · xy=0,0 wh=557x68 · gear=Disp:Button[up,down] · rel→btnSpeed1
  - TextField `title`  · text=立即完成 · xy=278,34 wh=527x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=544,12 wh=0x0 · rel→btnSpeed1
- Button `btnSpeed2`  · data=title=9267----<autogen-end>---- · title=加速完成 · xy=981,619 wh=275x68 · grp=groupSpeed · gear=Disp:freeAccelerate[元宝加速]  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=275x68 · gear=Disp:button[disabled] · rel→btnSpeed2
  - Image `btn_blue_00`  · xy=0,0 wh=275x68 · gear=Disp:button[up,down] · rel→btnSpeed2
  - TextField `title`  · text=加速完成 · xy=78,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Group `groupSpeed`  · xy=706,619 wh=557x68 · grp=build_Btnupdate
- Group `build_Btnupdate`  · xy=706,578 wh=557x109 · grp=n183 · gear=Disp:c1[升级中],Disp2:bypass
- Button `btnReserve1`  · data=title=8617----<autogen-end>---- · title=取消预约 · xy=706,618 wh=557x68 · grp=n183 · gear=Disp:c1[预约中]  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=557x68 · gear=Disp:button[disabled] · rel→btnReserve1
  - Image `btn_blue_00`  · xy=0,0 wh=557x68 · gear=Disp:button[up,down] · rel→btnReserve1
  - TextField `title`  · text=取消预约 · xy=219,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- TextField `n171`  · data=text=8743----<autogen-end>---- · xy=709,466 wh=549x29 · grp=no_clout
- List `listClout`  → item: `ui://xei9xyf5pixkz6nibg`  · xy=709,497 wh=550x192 · grp=no_clout
- Group `no_clout`  · xy=709,466 wh=550x223 · grp=n183 · gear=Disp:c1[繁荣度不足]
- Group `n183`  · xy=706,329 wh=557x371 · grp=n93 · gear=Disp:bypass[当前等级]
- Image `line`  · xy=708,116 wh=548x6 · grp=n117
- TextField `txtBuildingTitle`  · xy=708,65 wh=111x52 · grp=n117
- Group `n117`  · xy=708,65 wh=548x57 · grp=n93
- Image `n178`  · xy=906,476 wh=144x27 · grp=n181
- Image `n179`  · xy=930,438 wh=96x35 · grp=n181
- TextField `n180`  · data=text=12139----<autogen-end>---- · xy=946,475 wh=64x29 · grp=n181
- Group `n181`  · xy=906,438 wh=144x66 · grp=n93 · gear=Disp:c1[未解锁,已解锁（可升级）,建造中,升级中,资源不足,已解锁（可预约）,预约中,繁荣度不足],Disp2:bypass
- ComboBox `n177`  · title=标题字 · xy=1084,67 wh=170x42 · grp=n93  · ctrl: `button`[up,down] `lock`[已解锁,未解锁] `empty`[否,是] `Enable`[多目标可选（显示）,一个生产目标（隐藏）]
  - Image `n0`  · xy=0,1 wh=170x40 · gear=Disp:button[] · rel→n177
  - Image `icon_01`  · xy=132,16 wh=16x9 · gear=Disp:button[down],Disp2:Enable · rel→n0
  - Image `icon_02`  · xy=132,16 wh=16x9 · gear=Disp:button[up],Look:button,Disp2:Enable · rel→n0
  - TextField `title`  · text=标题字 · xy=73,20 wh=70x32 · gear=Disp:empty[否] · rel→n177
  - Image `imgLock`  · xy=20,22 wh=24x24 · gear=Disp:lock[未解锁]
  - TextField `txtEmpty`  · data=text=11214----<autogen-end>---- · xy=73,20 wh=76x34 · gear=Disp:empty[是] · rel→n177
- Group `n93`  · xy=706,65 wh=557x635 · rel→
- Graph `guide1`  · xy=710,116 wh=558x176 · rel→
- Graph `guide2`  · xy=710,342 wh=557x88 · rel→
- Graph `locationGuide1`  · xy=302,124 wh=0x0 · rel→guide1
- Graph `locationGuide2`  · xy=302,344 wh=0x0 · rel→guide2
- List `listModel`  → item: `ui://xei9xyf5gkx8z6nia4`  · xy=18,530 wh=682x146 · gear=Disp:model[显示] · rel→
- Graph `guide3`  · xy=703,243 wh=567x44 · rel→
- Graph `locationGuide3`  · xy=343,250 wh=0x0 · rel→guide3
- Graph `guide4`  · xy=706,612 wh=557x78 · rel→
- Graph `locationGuide4`  · xy=343,581 wh=0x0 · rel→guide4

---

## Button_kaiguan  `e37qz6nic0`

ctrl: `button`[up,down,over,selectedOver]
- TextField `n2`  · data=text=8340----gearText=1,3-text_8339|text_8339-text_8340----<… · text=关 · xy=55,4 wh=26x32 · gear=XY:button,Color:button,Text:button
- Image `n0`  · xy=0,0 wh=142x42 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=142x42 · gear=Disp:button[down,selectedOver] · rel→
- TextField `n3`  · data=text=9757----<autogen-end>---- · xy=45,6 wh=84x29 · gear=XY:button,Color:button

---

## ButtonBuildingPreview  `q694z6nian`

ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0` `t1`
- Image `bgSelect`  · xy=7,0 wh=162x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuilding`  · xy=88,66 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→
- Image `n13`  · xy=27,19 wh=118x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
- Image `imageSelectSmall`  · xy=9,54 wh=158x70 · grp=groupBuilding · gear=Disp2:select
- Group `groupBuilding`  · xy=7,-4 wh=162x141 · gear=Disp:type[其他建筑] · rel→
- Image `bgSelectBig`  · xy=-18,-27 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=87,61 wh=188x130 · grp=groupMainCity · rel→
- Image `imageSelectBig`  · xy=-16,54 wh=204x76 · grp=groupMainCity · gear=Disp2:select
- Group `groupMainCity`  · xy=-18,-27 wh=212x157 · gear=Disp:type[君主殿] · rel→
- Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Image `bgName`  · xy=20,100 wh=132x28 · gear=XY:type · rel→groupBuilingName,
- TextField `textName`  · data=text=12140----<autogen-end>---- · xy=35,101 wh=40x26 · grp=groupBuilingName
- TextField `textLevel`  · xy=75,101 wh=48x26 · grp=groupBuilingName
- Image `iconUpLevel`  · xy=123,106 wh=12x20 · grp=groupBuilingName · gear=Disp:state[可升级]
- Group `groupBuilingName`  · xy=35,101 wh=100x26 · gear=XY:type · rel→
- Component `upTime`  · xy=-16,68 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→  · ctrl: `state`[升级中 ,建造中,预约中]
  - Image `n0`  · xy=18,4 wh=180x28
  - Image `bgIcon`  · xy=9,3 wh=31x31
  - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
  - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
  - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
  - Group `groupupgrade`  · xy=13,7 wh=22x23
  - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
  - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
- Graph `effectPointFinish`  · xy=84,63 wh=1x1
- Image `imageTaskTips`  · data=src=ui/buildingupgrade/btn_zhuxianbiaoqian.png----<autogen-e… · xy=7,24 wh=22x52 · gear=Disp:taskTips[显示],XY:type
- Component `comBub`  · xy=89,-3 wh=0x0
- Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=7,100 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=7,100 wh=26x36 · gear=Disp:freeTips[显示],XY:type · rel→bgName
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=7,100 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=7,100 wh=26x36 · gear=Disp:recommendTips[显示],XY:type · rel→bgName

---

## ButtonState  `f57vz6nibs`

ctrl: `button`[up,down]
- Image `n2`  · xy=1,1 wh=97x24 · gear=Disp:button[up]
- Image `n0`  · xy=0,0 wh=99x26 · gear=Disp:button[down]
- TextField `n1`  · text=3级 · xy=49,-2 wh=34x29 · gear=Color:button

---

## Buttontanhao  `p05h10`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=40x40 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→

---

## ComboBox2  `i3fiz6nibj`

ctrl: `button`[up,down] `lock`[已解锁,未解锁] `empty`[否,是] `Enable`[多目标可选（显示）,一个生产目标（隐藏）]
- Image `n0`  · xy=0,1 wh=170x40 · gear=Disp:button[] · rel→
- Image `icon_01`  · xy=132,16 wh=16x9 · gear=Disp:button[down],Disp2:Enable · rel→n0
- Image `icon_02`  · xy=132,16 wh=16x9 · gear=Disp:button[up],Look:button,Disp2:Enable · rel→n0
- TextField `title`  · text=标题字 · xy=73,20 wh=70x32 · gear=Disp:empty[否] · rel→
- Image `imgLock`  · xy=20,22 wh=24x24 · gear=Disp:lock[未解锁]
- TextField `txtEmpty`  · data=text=11214----<autogen-end>---- · xy=73,20 wh=76x34 · gear=Disp:empty[是] · rel→

---

## ComboBox2_item  `pwxuz6nibn`

ctrl: `btn`[up,down] `now`[否,是]
- Image `n5`  · xy=0,0 wh=156x38 · gear=Disp:now[否] · rel→
- Image `n7`  · xy=0,0 wh=156x38 · gear=Disp:now[是] · rel→
- Graph `n8`  · xy=0,0 wh=156x38 · gear=Disp:btn[down,4,5] · rel→
- TextField `title`  · xy=0,4 wh=156x29 · gear=Color:btn · rel→

---

## ComboBox2_popup  `pwxuz6nibm`

- Image `n0`  · xy=0,0 wh=166x187 · rel→list
- List `list`  → item: `ui://xei9xyf5pwxuz6nibn`  · xy=0,0 wh=166x187

---

## ComBuildingPreview  `q694z6niar`

- Image `imageLeveBg`  · xy=42,159 wh=315x143 · rel→subListBuilding
- Button `btnMainCity`  · xy=367,73 wh=177x128  · ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
  - Image `bgSelect`  · xy=7,0 wh=162x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
  - extGLoader `iconBuilding`  · xy=88,66 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→btnMainCity
  - Image `n13`  · xy=27,19 wh=118x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
  - Image `imageSelectSmall`  · xy=9,54 wh=158x70 · grp=groupBuilding · gear=Disp2:select
  - Group `groupBuilding`  · xy=7,-4 wh=162x141 · gear=Disp:type[其他建筑] · rel→btnMainCity
  - Image `bgSelectBig`  · xy=-18,-27 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
  - extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=87,61 wh=188x130 · grp=groupMainCity · rel→btnMainCity
  - Image `imageSelectBig`  · xy=-16,54 wh=204x76 · grp=groupMainCity · gear=Disp2:select
  - Group `groupMainCity`  · xy=-18,-27 wh=212x157 · gear=Disp:type[君主殿] · rel→btnMainCity
  - Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
  - Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
  - Image `bgName`  · xy=20,107 wh=132x28 · gear=XY:type · rel→groupBuilingName,btnMainCity
  - TextField `textName`  · data=text=12140----<autogen-end>---- · xy=36,108 wh=40x26 · grp=groupBuilingName
  - TextField `textLevel`  · xy=76,108 wh=48x26 · grp=groupBuilingName
  - Image `iconUpLevel`  · xy=124,113 wh=12x20 · grp=groupBuilingName · gear=Disp:state[可升级]
  - Group `groupBuilingName`  · xy=36,108 wh=100x26 · gear=XY:type · rel→btnMainCity
  - Component `upTime`  · xy=-16,86 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→btnMainCity  · ctrl: `state`[升级中 ,建造中,预约中]
    - Image `n0`  · xy=18,4 wh=180x28
    - Image `bgIcon`  · xy=9,3 wh=31x31
    - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
    - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
    - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
    - Group `groupupgrade`  · xy=13,7 wh=22x23
    - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
    - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
  - Graph `effectPointFinish`  · xy=84,63 wh=1x1
  - Image `imageTaskTips`  · data=src=ui/buildingupgrade/btn_zhuxianbiaoqian.png----<autogen-e… · xy=-16,28 wh=22x52 · gear=Disp:taskTips[显示],XY:type
  - Component `comBub`  · xy=89,-3 wh=0x0
  - Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=FreeTips
  - Group `FreeTips`  · xy=8,107 wh=26x36 · gear=Disp:freeTips[显示],XY:type · rel→bgName
  - Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=RecommendTips
  - Group `RecommendTips`  · xy=8,107 wh=26x36 · gear=Disp:recommendTips[显示],XY:type · rel→bgName
- List `subListBuilding`  → item: `ui://xei9xyf5q694z6nias`  · xy=22,236 wh=810x66

---

## ComBuildingQueues  `hdhi2c`

ctrl: `reserve`[升级队列,预约队列] `canAcc`[不可加速,可以加速]
- Image `n5`  · xy=0,0 wh=837x90
- Image `n0`  · xy=24,24 wh=36x36
- ProgressBar `n1`  · xy=258,34 wh=220x20 · gear=Disp:reserve[升级队列]
  - Graph `n0`  · xy=0,0 wh=220x20 · rel→n1
  - Graph `bar`  · xy=2,2 wh=108x16 · rel→n1
  - TextField `txt`  · text=00:00:00 · xy=73,-3 wh=71x26 · rel→n1
- TextField `labelTips`  · xy=65,26 wh=167x32
- Button `n9`  · data=title=8617----<autogen-end>---- · title=取消预约 · xy=670,21 wh=144x48 · gear=Disp:reserve[预约队列]  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=144x48 · gear=Disp:Button[up,down] · rel→n9
  - TextField `title`  · text=取消预约 · xy=8,7 wh=129x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→n9
  - Component `comRedPoint`  · xy=140,3 wh=0x0 · rel→n9
- Button `n3`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=500,33 wh=144x48 · grp=groupGold  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n3
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n3
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→n3
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=立即完成 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→n3
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- Image `n6`  · xy=554,19 wh=50x50 · grp=groupGold
- TextField `quantity`  · data=text=5973----<autogen-end>---- · xy=575,19 wh=24x29 · grp=groupGold · rel→n6
- Button `btnSpeed2`  · data=title=9267----<autogen-end>---- · title=加速完成 · xy=670,33 wh=144x48 · grp=groupGold  · ctrl: `Button`[up,down,disable]
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:Button[disable]
  - Image `btn_blue_00`  · xy=0,0 wh=144x48 · gear=Disp:Button[up,down] · rel→btnSpeed2
  - TextField `title`  · text=加速完成 · xy=8,7 wh=129x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→btnSpeed2
  - Component `comRedPoint`  · xy=140,3 wh=0x0 · rel→btnSpeed2
- Group `groupGold`  · xy=500,-6 wh=314x87 · gear=Disp:reserve[升级队列],Disp2:canAcc

---

## ComBuildingUpRight  `cozuz6niaw`

ctrl: `c1`[未解锁,已解锁(升级),满级,建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足] `freeAccelerate`[免费加速,元宝加速] `bypass`[当前等级,旧等级,前置未建造等级] `showMulti`[显示,隐藏]
- Image `line`  · xy=13,51 wh=469x6 · grp=n100
- TextField `txtBuildingTitle`  · xy=13,0 wh=111x52 · grp=n100
- Group `n100`  · xy=13,0 wh=469x57 · grp=n116 · rel→
- Image `n61`  · xy=15,67 wh=26x38 · grp=level_up
- Graph `n62`  · xy=12,64 wh=470x36 · grp=level_up
- Component `n63`  · xy=58,65 wh=391x34 · grp=level_up  · ctrl: `max`[未满级,已满级]
  - TextField `n21`  · data=text=1360----<autogen-end>---- · xy=0,2 wh=44x29 · grp=n25 · rel→n63
  - TextField `n22`  · xy=291,2 wh=24x29 · grp=n25 · gear=Disp:max[未满级] · rel→n24
  - Image `n24`  · xy=313,1 wh=32x32 · grp=n25 · gear=Disp:max[未满级] · rel→n23
  - TextField `n23`  · xy=343,2 wh=44x29 · grp=n25 · rel→n63
  - Group `n25`  · xy=0,1 wh=326x32
- List `listAttr`  → item: `ui://xei9xyf5q694z6niau`  · xy=12,105 wh=470x158 · grp=level_up · gear=Size:bypass
- Button `btnTanhao`  · xy=440,54 wh=50x56 · grp=level_up  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=25,28 wh=50x50 · gear=Color:button · rel→btnTanhao
- Group `level_up`  · xy=12,54 wh=478x209 · grp=n116 · gear=Disp:c1[未解锁,已解锁(升级),建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足] · rel→n100
- TextField `n71`  · data=text=1231----<autogen-end>---- · xy=12,405 wh=100x34 · grp=build_lock
- Image `n72`  · xy=12,435 wh=470x1 · grp=build_lock
- List `listConstrain`  → item: `ui://xei9xyf5o8inc`  · xy=12,440 wh=470x203 · grp=build_lock
- Group `build_lock`  · xy=12,405 wh=470x238 · grp=n148 · gear=Disp:c1[未解锁] · rel→
- TextField `n147`  · data=text=8319----<autogen-end>---- · xy=245,550 wh=224x29 · grp=build_lack
- Button `n76`  · data=title=8318----<autogen-end>---- · title=前往获取资源 · xy=245,601 wh=480x68 · grp=build_lack  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=480x68 · gear=Disp:button[disabled] · rel→n76
  - Image `btn_blue_00`  · xy=0,0 wh=480x68 · gear=Disp:button[up,down] · rel→n76
  - TextField `title`  · text=前往获取资源 · xy=153,14 wh=172x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Group `build_lack`  · xy=5,536 wh=480x99 · grp=n148 · gear=Disp:c1[资源不足] · rel→
- Image `n142`  · xy=274,276 wh=26x26 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
- TextField `n140`  · data=text=12138----<autogen-end>---- · xy=298,274 wh=184x29 · grp=build_cost · gear=Disp:bypass[前置未建造等级]
- TextField `n67`  · data=text=2260----gearText=7-text_5092-text_2260----<autogen-end>… · text=升级消耗 · xy=12,272 wh=76x34 · grp=build_cost · gear=Text:c1
- Image `n68`  · xy=12,302 wh=470x1 · grp=build_cost
- List `listCost`  → item: `ui://xei9xyf5q694z6niav`  · xy=12,313 wh=470x80 · grp=build_cost
- Group `build_cost`  · xy=12,272 wh=470x121 · grp=n148 · gear=Disp:c1[未解锁,已解锁(升级),资源不足,已解锁（建造）,已解锁（可预约）,繁荣度不足],Disp2:bypass
- Image `n78`  · xy=179,540 wh=26x26 · grp=groupupdate · rel→n79
- TextField `n79`  · xy=202,535 wh=90x34 · grp=groupupdate
- Group `groupupdate`  · xy=179,535 wh=111x34 · grp=build_upgrade
- Image `imageCost_upgrade`  · xy=-11,551 wh=50x50 · grp=groupGold_upgrade
- TextField `txtCost_upgrade`  · data=text=5973----<autogen-end>---- · xy=10,551 wh=24x29 · grp=groupGold_upgrade · rel→imageCost_upgrade
- Group `groupGold_upgrade`  · xy=-36,526 wh=70x50 · grp=build_upgrade · gear=Disp:freeAccelerate[元宝加速]
- Button `btnFinished`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=245,598 wh=218x68 · grp=build_upgrade  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=218x68 · gear=Disp:Button[disable] · rel→btnFinished
  - Image `btn_yellow_00`  · xy=0,0 wh=218x68 · gear=Disp:Button[up,down] · rel→btnFinished
  - TextField `title`  · text=立即完成 · xy=109,34 wh=188x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=205,12 wh=0x0 · rel→btnFinished
- Button `btnSpeed`  · data=title=1077----gearText=16-text_11254-text_1077----<autogen-e… · title=升级 · xy=245,598 wh=480x68 · grp=build_upgrade · gear=Text:c1  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→btnSpeed
  - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→btnSpeed
  - TextField `title`  · text=升级 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→btnSpeed
- TextField `txtFree`  · xy=245,550 wh=246x29 · grp=build_upgrade · gear=Disp:freeAccelerate[免费加速]
- Group `build_upgrade`  · xy=-36,526 wh=521x106 · grp=n148 · gear=Disp:c1[已解锁(升级),已解锁（可预约）] · rel→
- Image `n84`  · xy=13,336 wh=470x1 · grp=build_update
- Graph `n193`  · xy=14,387 wh=470x36 · grp=n200
- Image `n194`  · xy=12,387 wh=36x36 · grp=n200
- TextField `n195`  · data=text=2786----<autogen-end>---- · xy=51,390 wh=84x29 · grp=n200
- Graph `n196`  · xy=21,398 wh=18x2 · grp=n200
- Graph `n197`  · xy=21,404 wh=18x2 · grp=n200
- Graph `n198`  · xy=21,410 wh=18x2 · grp=n200
- TextField `n199`  · xy=434,391 wh=30x29 · grp=n200
- Group `n200`  · xy=12,387 wh=472x36 · grp=build_update
- Graph `n87`  · xy=14,346 wh=470x36 · grp=build_update
- Image `n85`  · xy=12,346 wh=36x36 · grp=build_update
- TextField `n88`  · data=text=5987----<autogen-end>---- · xy=51,349 wh=84x29 · grp=build_update
- Image `n86`  · xy=14,348 wh=32x32 · grp=build_update
- TextField `n89`  · xy=388,350 wh=76x29 · grp=build_update
- TextField `n83`  · data=text=5847----gearText=1,8-text_5846|text_5846-text_5847----<… · text=建造时间 · xy=12,299 wh=100x34 · grp=build_update · gear=Text:c1
- Group `build_update`  · xy=12,299 wh=472x124 · grp=n148 · gear=Disp:c1[建造中,升级中],Disp2:bypass
- Image `imageCost_update`  · xy=118,550 wh=50x50 · grp=groupGold_update
- TextField `txtCost_update`  · data=text=5973----<autogen-end>---- · xy=139,550 wh=24x29 · grp=groupGold_update · rel→imageCost_update
- Group `groupGold_update`  · xy=93,525 wh=70x50 · grp=build_Btnupdate · gear=Disp:freeAccelerate[元宝加速]
- TextField `txtFree_update`  · xy=245,549 wh=246x29 · grp=build_Btnupdate · gear=Disp:freeAccelerate[免费加速]
- Button `btnSpeed_update`  · data=title=1019----<autogen-end>---- · title=立即完成 · xy=244,598 wh=480x68 · grp=groupSpped · gear=Size:freeAccelerate  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→btnSpeed_update
  - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→btnSpeed_update
  - TextField `title`  · text=立即完成 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→btnSpeed_update
- Button `btnSpeed2`  · data=title=9267----<autogen-end>---- · title=加速完成 · xy=356,599 wh=218x68 · grp=groupSpped · gear=Disp:freeAccelerate[元宝加速]  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=218x68 · gear=Disp:button[disabled] · rel→btnSpeed2
  - Image `btn_blue_00`  · xy=0,0 wh=218x68 · gear=Disp:button[up,down] · rel→btnSpeed2
  - TextField `title`  · text=加速完成 · xy=50,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Group `groupSpped`  · xy=4,564 wh=480x68 · grp=build_Btnupdate · rel→
- Group `build_Btnupdate`  · xy=4,525 wh=480x107 · grp=n148 · gear=Disp:c1[升级中],Disp2:bypass · rel→
- Button `n135`  · data=title=8617----<autogen-end>---- · title=取消预约 · xy=245,600 wh=480x68 · grp=build_Reserve  · ctrl: `button`[up,down,disabled]
  - Image `n8`  · xy=0,0 wh=480x68 · gear=Disp:button[disabled] · rel→n135
  - Image `btn_blue_00`  · xy=0,0 wh=480x68 · gear=Disp:button[up,down] · rel→n135
  - TextField `title`  · text=取消预约 · xy=181,14 wh=116x39 · gear=Disp:button[up,down,2,disabled],Color:button · rel→btn_blue_00
- Group `build_Reserve`  · xy=5,566 wh=480x68 · grp=n148 · gear=Disp:c1[预约中]
- Image `n149`  · xy=13,336 wh=470x1 · grp=build_yuyue
- Graph `n150`  · xy=14,346 wh=470x36 · grp=build_yuyue
- Image `n151`  · xy=12,346 wh=36x36 · grp=build_yuyue
- TextField `n153`  · data=text=9279----<autogen-end>---- · xy=51,349 wh=84x29 · grp=build_yuyue
- Image `n176`  · xy=15,349 wh=30x30 · grp=build_yuyue
- TextField `n154`  · data=text=9283----<autogen-end>---- · xy=404,349 wh=64x29 · grp=build_yuyue
- Graph `n159`  · xy=14,388 wh=470x36 · grp=build_yuyue
- Image `n160`  · xy=12,388 wh=36x36 · grp=build_yuyue
- TextField `n162`  · data=text=2786----<autogen-end>---- · xy=51,391 wh=84x29 · grp=build_yuyue
- Graph `n171`  · xy=21,399 wh=18x2 · grp=build_yuyue
- Graph `n172`  · xy=21,405 wh=18x2 · grp=build_yuyue
- Graph `n173`  · xy=21,411 wh=18x2 · grp=build_yuyue
- TextField `n163`  · xy=438,391 wh=30x29 · grp=build_yuyue
- Graph `n165`  · xy=14,430 wh=470x36 · grp=build_yuyue
- Image `n166`  · xy=12,430 wh=36x36 · grp=build_yuyue
- Image `n167`  · xy=14,432 wh=32x32 · grp=build_yuyue
- TextField `n168`  · data=text=5846----<autogen-end>---- · xy=51,433 wh=84x29 · grp=build_yuyue
- TextField `n169`  · xy=392,433 wh=76x29 · grp=build_yuyue
- TextField `n156`  · data=text=5847----gearText=1,8,17-text_5846|text_5846|text_8500-t… · text=建造时间 · xy=12,299 wh=100x34 · grp=build_yuyue · gear=Text:c1
- Group `build_yuyue`  · xy=12,299 wh=472x167 · grp=n148 · gear=Disp:c1[预约中],Disp2:bypass
- TextField `n137`  · data=text=8744----<autogen-end>---- · xy=13,409 wh=469x29 · grp=no_clout
- List `listClout`  → item: `ui://xei9xyf5pixkz6nibg`  · xy=13,440 wh=470x192 · grp=no_clout
- Group `no_clout`  · xy=13,409 wh=470x223 · grp=n148 · gear=Disp:c1[繁荣度不足],Disp2:bypass · rel→
- Group `n148`  · xy=-36,272 wh=521x371 · grp=n116 · gear=Disp:bypass[当前等级]
- Image `n143`  · xy=173,442 wh=144x27 · grp=n146
- Image `n144`  · xy=197,404 wh=96x35 · grp=n146
- TextField `n145`  · data=text=12141----<autogen-end>---- · xy=245,455 wh=104x29 · grp=n146
- Group `n146`  · xy=173,404 wh=144x66 · grp=n116 · gear=Disp:c1[未解锁,已解锁(升级),建造中,升级中,资源不足,已解锁（建造）,已解锁（可预约）,预约中,繁荣度不足],Disp2:bypass
- Button `n123`  · data=title=1059----<autogen-end>---- · title=建造 · xy=245,596 wh=480x68 · grp=build_building  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=480x68 · gear=Disp:Button[disable] · rel→n123
  - Image `btn_yellow_00`  · xy=0,0 wh=480x68 · gear=Disp:Button[up,down] · rel→n123
  - TextField `title`  · text=建造 · xy=240,34 wh=450x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=467,12 wh=0x0 · rel→n123
- Image `n120`  · xy=187,537 wh=26x26 · grp=groupbuildtxt · rel→n121
- TextField `n121`  · xy=210,532 wh=90x34 · grp=groupbuildtxt
- Group `groupbuildtxt`  · xy=187,532 wh=113x34 · grp=groupBuilding
- TextField `txtBuildingFree`  · xy=434,548 wh=266x29 · grp=groupBuilding
- Group `groupBuilding`  · xy=187,532 wh=113x34 · grp=build_building · rel→n123
- Group `build_building`  · xy=5,532 wh=480x98 · grp=n116 · gear=Disp:c1[已解锁（建造）],Disp2:bypass · rel→
- Image `n92`  · xy=140,230 wh=210x210 · grp=build_max
- Image `n93`  · xy=140,230 wh=210x210 · grp=build_max
- Image `n94`  · xy=143,337 wh=202x33 · grp=build_max · rel→txtBuildingMax
- Image `n95`  · xy=197,297 wh=96x35 · grp=build_max
- TextField `txtBuildingMax`  · data=text=5673----<autogen-end>---- · xy=245,353 wh=158x32 · grp=build_max
- Group `build_max`  · xy=140,230 wh=210x210 · grp=n116 · gear=Disp:c1[满级]
- Group `n116`  · xy=-36,0 wh=526x643
- ComboBox `n141`  · title=标题字 · xy=312,7 wh=170x42  · ctrl: `button`[up,down] `lock`[已解锁,未解锁] `empty`[否,是] `Enable`[多目标可选（显示）,一个生产目标（隐藏）]
  - Image `n0`  · xy=0,1 wh=170x40 · gear=Disp:button[] · rel→n141
  - Image `icon_01`  · xy=132,16 wh=16x9 · gear=Disp:button[down],Disp2:Enable · rel→n0
  - Image `icon_02`  · xy=132,16 wh=16x9 · gear=Disp:button[up],Look:button,Disp2:Enable · rel→n0
  - TextField `title`  · text=标题字 · xy=73,20 wh=70x32 · gear=Disp:empty[否] · rel→n141
  - Image `imgLock`  · xy=20,22 wh=24x24 · gear=Disp:lock[未解锁]
  - TextField `txtEmpty`  · data=text=11214----<autogen-end>---- · xy=73,20 wh=76x34 · gear=Disp:empty[是] · rel→n141
- Component `comUpgradeLevel`  · xy=245,508 wh=446x30 · gear=Disp:c1[已解锁(升级),已解锁（可预约）],Disp2:showMulti
  - Image `n0`  · xy=0,0 wh=446x30
  - List `n1`  → item: `ui://xei9xyf5f57vz6nibs`  · xy=111,2 wh=320x26
  - TextField `n2`  · data=text=9277----<autogen-end>---- · xy=14,0 wh=84x29

---

## ComBuildPreviewList  `cozuz6niax`

- Component `comBuilding`  · xy=-29,-43 wh=833x353 · rel→subListBuilding
  - Image `imageLeveBg`  · xy=42,159 wh=315x143 · rel→subListBuilding
  - Button `btnMainCity`  · xy=367,73 wh=177x128  · ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
    - Image `bgSelect`  · xy=7,0 wh=162x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
    - extGLoader `iconBuilding`  · xy=88,66 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→btnMainCity
    - Image `n13`  · xy=27,19 wh=118x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
    - Image `imageSelectSmall`  · xy=9,54 wh=158x70 · grp=groupBuilding · gear=Disp2:select
    - Group `groupBuilding`  · xy=7,-4 wh=162x141 · gear=Disp:type[其他建筑] · rel→btnMainCity
    - Image `bgSelectBig`  · xy=-18,-27 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
    - extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=87,61 wh=188x130 · grp=groupMainCity · rel→btnMainCity
    - Image `imageSelectBig`  · xy=-16,54 wh=204x76 · grp=groupMainCity · gear=Disp2:select
    - Group `groupMainCity`  · xy=-18,-27 wh=212x157 · gear=Disp:type[君主殿] · rel→btnMainCity
    - Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
    - Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
    - Image `bgName`  · xy=20,107 wh=132x28 · gear=XY:type · rel→groupBuilingName,btnMainCity
    - TextField `textName`  · data=text=12140----<autogen-end>---- · xy=36,108 wh=40x26 · grp=groupBuilingName
    - TextField `textLevel`  · xy=76,108 wh=48x26 · grp=groupBuilingName
    - Image `iconUpLevel`  · xy=124,113 wh=12x20 · grp=groupBuilingName · gear=Disp:state[可升级]
    - Group `groupBuilingName`  · xy=36,108 wh=100x26 · gear=XY:type · rel→btnMainCity
    - Component `upTime`  · xy=-16,86 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→btnMainCity  · ctrl: `state`[升级中 ,建造中,预约中]
      - Image `n0`  · xy=18,4 wh=180x28
      - Image `bgIcon`  · xy=9,3 wh=31x31
      - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
      - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
      - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
      - Group `groupupgrade`  · xy=13,7 wh=22x23
      - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
      - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
    - Graph `effectPointFinish`  · xy=84,63 wh=1x1
    - Image `imageTaskTips`  · data=src=ui/buildingupgrade/btn_zhuxianbiaoqian.png----<autogen-e… · xy=-16,28 wh=22x52 · gear=Disp:taskTips[显示],XY:type
    - Component `comBub`  · xy=89,-3 wh=0x0
    - Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=FreeTips
    - Group `FreeTips`  · xy=8,107 wh=26x36 · gear=Disp:freeTips[显示],XY:type · rel→bgName
    - Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=8,107 wh=26x36 · grp=RecommendTips
    - Group `RecommendTips`  · xy=8,107 wh=26x36 · gear=Disp:recommendTips[显示],XY:type · rel→bgName
  - List `subListBuilding`  → item: `ui://xei9xyf5q694z6nias`  · xy=22,236 wh=810x66

---

## ComBuildProgress  `f73pz6nib0`

ctrl: `state`[升级中 ,建造中,预约中]
- Image `n0`  · xy=18,4 wh=180x28
- Image `bgIcon`  · xy=9,3 wh=31x31
- Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
- Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
- Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
- Group `groupupgrade`  · xy=13,7 wh=22x23
- TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
- TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state

---

## ComLine  `azc4z6nib9`

- Image `n0`  · xy=-8,-4 wh=136x28

---

## ComListMainCityModel  `gkx8z6nia4`

- ProgressBar `progressbar`  · xy=60,83 wh=564x8 · rel→listBtn
  - Image `n0`  · xy=0,0 wh=564x8 · rel→progressbar
  - Graph `bar`  · xy=0,2 wh=282x4 · rel→progressbar
- List `listBtn`  → item: `ui://xei9xyf5gkx8z6nia5`  · xy=0,0 wh=683x146

---

## ComLocBub  `10agrz6nib5`

*(no children)*

---

## ComMainCityModelIcon  `gkx8z6nia5`

ctrl: `Lock`[已解锁,未解锁] `Now`[否,当前等级]
trans: `t0`
- Image `n11`  · xy=2,37 wh=100x100
- extGLoader `Icon`  · icon=xei9xyf55i4vz6niad · xy=52,84 wh=110x102
- Graph `n3`  · xy=8,43 wh=88x88 · gear=Disp:Lock[未解锁]
- Image `n4`  · xy=28,71 wh=46x34 · gear=Disp:Lock[未解锁]
- Image `n14`  · xy=0,35 wh=104x104 · gear=Disp:Now[当前等级]
- Image `n12`  · xy=5,119 wh=94x26
- TextField `title`  · xy=51,131 wh=67x26 · gear=Color:Now
- Image `n15`  · xy=9,0 wh=87x35 · grp=n17 · gear=Disp:Now[当前等级]
- TextField `n16`  · data=text=8522----<autogen-end>---- · xy=10,0 wh=84x29 · grp=n17 · gear=Disp:Now[当前等级]
- Group `n17`  · xy=9,0 wh=87x35

---

## ComNotice  `e37qz6nibz`

ctrl: `state`[开启,关闭]
- TextField `n0`  · data=gearText=0,1-none|none----<autogen-end>---- · xy=43,6 wh=0x0 · gear=Text:state
- Button `n2`  · xy=1,1 wh=142x42  · ctrl: `button`[up,down,over,selectedOver]
  - TextField `n2`  · data=text=8340----gearText=1,3-text_8339|text_8339-text_8340----<… · text=关 · xy=55,4 wh=26x32 · gear=XY:button,Color:button,Text:button
  - Image `n0`  · xy=0,0 wh=142x42 · gear=Disp:button[up,over] · rel→n2
  - Image `n1`  · xy=0,0 wh=142x42 · gear=Disp:button[down,selectedOver] · rel→n2
  - TextField `n3`  · data=text=9757----<autogen-end>---- · xy=45,6 wh=84x29 · gear=XY:button,Color:button

---

## Component_kuang_cost  `ir861i`

ctrl: `color`[资源充足,资源不足]
- Image `n30`  · xy=-9,-6 wh=40x40
- TextField `n37`  · text=900000 · xy=23,0 wh=66x29 · gear=Color:color
- TextField `n56`  · data=text=3221----<autogen-end>---- · xy=91,0 wh=13x29 · rel→n37
- TextField `n57`  · text=999999 · xy=107,0 wh=64x29 · rel→n56

---

## Component_resource_scost  `ir861j`

ctrl: `Type`[资源,繁荣度,道具] `Clout`[未达成,已达成]
- Graph `n65`  · xy=38,0 wh=510x36
- Image `n63`  · xy=0,0 wh=36x36
- TextField `n66`  · data=text=8382----gearText=1-text_8574-text_8382----<autogen-end>… · text=资源需求 · xy=52,18 wh=64x29 · gear=Text:Type
- extGLoader `iconRes`  · data=gearIcon=1-ui://hz0pqm7nn2441w9zoid----<autogen-end>---- · icon=hz0pqm7ndizz1w9zoh9 · xy=3,3 wh=30x30 · gear=Icon:Type
- List `listResCost`  → item: `ui://xei9xyf5dizzz6niae`  · xy=207,2 wh=333x32 · gear=Disp:Type[资源,道具]
- TextField `txtCloutNow`  · text=900009 · xy=468,18 wh=65x29 · grp=groupClout · gear=Color:Clout · rel→n61
- TextField `n61`  · data=text=3221----<autogen-end>---- · xy=472,19 wh=12x29 · grp=groupClout · rel→txtCloutLimit
- TextField `txtCloutLimit`  · text=999999 · xy=540,33 wh=64x29 · grp=groupClout
- Group `groupClout`  · xy=403,3 wh=137x30 · gear=Disp:Type[繁荣度] · rel→n65

---

## Component_resource_scostNarrow  `q694z6niav`

ctrl: `Type`[资源,繁荣度,道具] `Clout`[未达成,已达成]
- Graph `n65`  · xy=0,0 wh=470x36
- Image `n63`  · xy=0,0 wh=36x36
- TextField `n66`  · data=text=8382----gearText=1-text_8574-text_8382----<autogen-end>… · text=资源需求 · xy=44,18 wh=129x29 · gear=Text:Type
- extGLoader `iconRes`  · data=gearIcon=1-ui://hz0pqm7nn1ltlm8a1n----<autogen-end>---- · icon=hz0pqm7ndizz1w9zoh9 · xy=3,3 wh=30x30 · gear=Icon:Type
- List `listResCost`  → item: `ui://xei9xyf5dizzz6niae`  · xy=123,3 wh=340x29 · gear=Disp:Type[资源,道具]
- TextField `txtCloutNow`  · text=900009 · xy=390,18 wh=65x29 · grp=groupClout · gear=Color:Clout · rel→n79
- TextField `n79`  · data=text=3221----<autogen-end>---- · xy=394,19 wh=12x29 · grp=groupClout · rel→txtCloutLimit
- TextField `txtCloutLimit`  · text=999999 · xy=462,33 wh=64x29 · grp=groupClout
- Group `groupClout`  · xy=325,3 wh=137x30 · gear=Disp:Type[繁荣度] · rel→n65

---

## ComponentStudylist  `f57vz6nibq`

- Image `n0`  · xy=0,0 wh=446x30
- List `n1`  → item: `ui://xei9xyf5f57vz6nibs`  · xy=111,2 wh=320x26
- TextField `n2`  · data=text=9277----<autogen-end>---- · xy=14,0 wh=84x29

---

## ComProgress  `azc4z6nib6`

ctrl: `queue`[升级队列,预约队列,无队列] `line`[右边线,无]
- Image `n7`  · xy=15,17 wh=212x58 · gear=Disp:line[右边线]
- Image `n5`  · xy=15,17 wh=198x58 · gear=Disp:line[无]
- extGLoader `n13`  · xy=-6,-25 wh=140x140 · gear=Disp:queue[升级队列,预约队列]
- Button `btnCancel`  · xy=86,6 wh=40x40 · gear=Disp:queue[预约队列]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=-1,-1 wh=39x37 · rel→btnCancel
- ProgressBar `barTime`  · xy=30,75 wh=64x6 · grp=n6 · gear=Disp:queue[升级队列]
  - Image `n0`  · xy=0,0 wh=64x6 · rel→barTime
  - Image `bar`  · xy=1,1 wh=62x4 · rel→barTime
- Image `n11`  · xy=118,49 wh=70x20 · grp=n6 · gear=Disp:queue[预约队列]
- TextField `n9`  · data=text=9283----<autogen-end>---- · xy=121,44 wh=64x29 · grp=n6 · gear=Disp:queue[预约队列]
- TextField `txtBuildName`  · data=text=12142----<autogen-end>---- · xy=121,21 wh=64x29 · grp=n6 · gear=Disp:queue[升级队列,预约队列]
- TextField `txtTime`  · xy=114,43 wh=78x29 · grp=n6 · gear=Disp:queue[升级队列]
- TextField `n12`  · data=text=2073----<autogen-end>---- · xy=91,32 wh=44x29 · grp=n6 · gear=Disp:queue[无队列]
- Group `n6`  · xy=30,21 wh=162x60
- Image `n14`  · xy=81,57 wh=23x13 · gear=Disp:queue[升级队列,预约队列]
- TextField `txtLv`  · data=text=3793----<autogen-end>---- · xy=86,48 wh=14x29 · gear=Disp:queue[升级队列,预约队列]

---

## ComQueue  `azc4z6nib5`

ctrl: `state`[空闲中,升级中，预约队列未满,预约队列已满]
- Image `n3`  · xy=38,10 wh=87x84
- Image `n4`  · xy=34,61 wh=96x24
- TextField `n0`  · data=text=11938----<autogen-end>---- · xy=58,24 wh=48x56
- TextField `txtState`  · data=text=1971----gearText=1,2-text_11244|text_11245-text_1971---… · text=空闲中 · xy=61,59 wh=44x29 · gear=Text:state
- List `listQueue`  · xy=124,7 wh=546x85

---

## ComResReq  `dizzz6niae`

ctrl: `kind`[木头,铜币,石料,图纸] `color`[资源不足,资源充足]
- extGLoader `n47`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7ncrib4n… · icon=hz0pqm7nssacipkfkj · xy=-4,-2 wh=32x32 · grp=groupMain · gear=Icon:kind
- TextField `n2`  · xy=23,0 wh=83x29 · grp=groupMain · gear=Color:color
- Group `groupMain`  · xy=-4,-2 wh=110x32

---

## comSoldierUnlock  `sw0mm`

- TextField `txtUl`  · data=text=12143----<autogen-end>---- · xy=4,121 wh=92x29
- TextField `txtUnlock`  · text=+3 · xy=21,95 wh=58x24
- extGLoader `n7`  · icon=xei9xyf5sjf31d · xy=2,-1 wh=97x91

---

## comUpgradeDes1  `sw0ml`

- TextField `txtNextNum`  · text=+200 · xy=50,100 wh=45x29
- TextField `txtNowNum`  · data=text=5020----<autogen-end>---- · xy=50,123 wh=10x4
- extGLoader `n8`  · icon=xei9xyf5sjf31e · xy=30,35 wh=40x46

---

## comUpgradeDes2  `sjf31g`

- TextField `txtNextNum`  · text=+200 · xy=50,100 wh=45x29
- TextField `txtNowNum`  · data=text=2012----<autogen-end>---- · xy=50,123 wh=10x4
- extGLoader `n8`  · icon=xei9xyf5sjf31f · xy=30,36 wh=40x46

---

## ComWindow  `hdhi2b`

ctrl: `state`[预约功能未开启,预约功能已开启]
- Label `n0`  · data=title=2786----<autogen-end>---- · title=建筑队列 · xy=-297,-145 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→n0
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=建筑队列 · xy=639,172 wh=124x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=708,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- Label `n12`  · data=title=2786----<autogen-end>---- · title=建筑队列 · xy=-186,-75 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n12
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n12
  - TextField `title`  · text=建筑队列 · xy=577,82 wh=124x42 · rel→n12
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n12  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n12  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n12
- Image `n6`  · xy=39,105 wh=832x1
- TextField `labelTips`  · data=text=7212----<autogen-end>---- · xy=39,71 wh=180x32
- List `n9`  → item: `ui://xei9xyf5hdhi2c`  · xy=36,115 wh=837x99
- TextField `labelTips1`  · data=text=8616----<autogen-end>---- · xy=39,214 wh=136x32 · gear=Disp:state[预约功能已开启]
- List `n10`  → item: `ui://xei9xyf5hdhi2c`  · xy=36,256 wh=837x263 · gear=Disp:state[预约功能已开启]
- Image `n13`  · xy=37,249 wh=832x1 · gear=Disp:state[预约功能已开启]

---

## en/ButtonBuildingPreview  `mrdtz6nic4`

ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0` `t1`
- Image `bgSelect`  · xy=-36,4 wh=270x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuilding`  · xy=101,70 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→
- Image `n13`  · xy=-16,23 wh=226x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
- Image `imageSelectSmall`  · xy=-34,58 wh=266x70 · grp=groupBuilding · gear=Disp2:select
- Group `groupBuilding`  · xy=-36,0 wh=270x141 · gear=Disp:type[其他建筑] · rel→
- Image `bgSelectBig`  · xy=-18,-20 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=98,69 wh=188x130 · grp=groupMainCity · rel→
- Image `imageSelectBig`  · xy=-16,58 wh=204x76 · grp=groupMainCity · gear=Disp2:select
- Group `groupMainCity`  · xy=-18,-20 wh=212x155 · gear=Disp:type[君主殿] · rel→
- Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Image `bgName`  · xy=3,120 wh=208x28 · grp=groupBuilingName
- TextField `textName`  · data=text=12140----<autogen-end>---- · xy=17,120 wh=125x26 · grp=groupBuilingName
- TextField `textLevel`  · xy=148,121 wh=48x26 · grp=groupBuilingName
- Image `iconUpLevel`  · xy=136,125 wh=17x20 · grp=groupBuilingName · gear=Disp:state[可升级]
- Group `groupBuilingName`  · xy=3,120 wh=208x28 · gear=XY:type · rel→
- Component `upTime`  · xy=-16,72 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→  · ctrl: `state`[升级中 ,建造中,预约中]
  - Image `n0`  · xy=18,4 wh=180x28
  - Image `bgIcon`  · xy=9,3 wh=31x31
  - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
  - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
  - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
  - Group `groupupgrade`  · xy=13,7 wh=22x23
  - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
  - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
- Graph `effectPointFinish`  · xy=84,63 wh=1x1
- Image `imageTaskTips`  · xy=7,24 wh=22x52 · gear=Disp:taskTips[显示],XY:type
- Component `comBub`  · xy=89,-3 wh=0x0
- Image `imgFreeTips`  · xy=-7,110 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=-7,110 wh=26x36 · gear=Disp:freeTips[显示],XY:type
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=-6,109 wh=0x0 · grp=RecommendTips
- Group `RecommendTips`  · xy=-6,109 wh=26x36 · gear=Disp:recommendTips[显示],XY:type

---

## en/ComBuildProgress  `9td5z6nic8`

ctrl: `state`[升级中 ,建造中,预约中]
- Image `n0`  · xy=18,4 wh=130x28 · rel→txtTime
- Image `bgIcon`  · xy=9,3 wh=31x31
- Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
- Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
- Image `n11`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
- Group `groupupgrade`  · xy=13,7 wh=22x23
- TextField `txtTime`  · text= 00:00:00 · xy=56,3 wh=90x29 · gear=Disp:state[升级中 ,建造中] · rel→n2
- TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text= dadadaddadadada · xy=40,3 wh=14x29 · gear=Text:state

---

## en/icon_building_clout  `mrdtz6nic5`

ctrl: `recommendTips`[隐藏,显示] `freeTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n48`  · xy=1,1 wh=310x192 · grp=n40
- TextField `txtBuildingName`  · data=text=12137----<autogen-end>---- · xy=13,19 wh=149x32 · grp=n40
- extGLoader `n46`  · xy=105,29 wh=110x110 · grp=n40
- TextField `txtLvNow`  · data=text=5973----<autogen-end>---- · xy=223,2 wh=26x32 · grp=n40
- Image `n54`  · xy=259,19 wh=32x32 · grp=n40
- TextField `txtLvNext`  · data=text=5973----<autogen-end>---- · xy=270,2 wh=26x32 · grp=n40
- Button `n53`  · data=title=1088----<autogen-end>---- · title=前往 · xy=7,148 wh=298x39 · grp=n40  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=298x39 · gear=Look:Button · rel→n53
  - TextField `title`  · text=前往 · xy=149,18 wh=44x29 · rel→n53
- Graph `n56`  · xy=156,132 wh=296x30 · grp=n40
- Image `n57`  · xy=21,131 wh=28x28 · grp=n40
- TextField `n58`  · data=text=8742----<autogen-end>---- · xy=31,131 wh=120x29 · grp=n40
- TextField `n60`  · data=text=2969----<autogen-end>---- · xy=236,131 wh=14x29 · grp=n40 · rel→txtClout
- TextField `txtClout`  · xy=301,131 wh=69x32 · grp=n40
- Group `n40`  · xy=1,1 wh=310x192
- Image `imgFreeTips`  · xy=4,35 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=4,35 wh=26x36 · gear=Disp:freeTips[显示]
- Image `imgRecommendTips`  · xy=4,35 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=4,35 wh=26x36 · gear=Disp:recommendTips[显示]

---

## fenge  `g88k1o`

- Image `n58`  · xy=0,0 wh=204x45 · rel→
- Image `n59`  · xy=22,20 wh=4x4

---

## icon_building_clout  `pixkz6nibg`

ctrl: `recommendTips`[隐藏,显示] `freeTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n48`  · xy=0,0 wh=180x192 · grp=n40
- TextField `txtBuildingName`  · data=text=12137----<autogen-end>---- · xy=8,20 wh=70x32 · grp=n40 · gear=XY:area,Size:area
- extGLoader `n46`  · xy=35,36 wh=110x110 · grp=n40
- TextField `txtLvNow`  · data=text=5973----<autogen-end>---- · xy=109,4 wh=26x32 · grp=n40 · gear=XY:area
- Image `n54`  · xy=143,21 wh=32x32 · grp=n40 · gear=XY:area
- TextField `txtLvNext`  · data=text=5973----<autogen-end>---- · xy=149,4 wh=26x32 · grp=n40 · gear=XY:area
- Button `n53`  · data=title=1088----<autogen-end>---- · title=前往 · xy=6,148 wh=168x39 · grp=n40  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=168x39 · gear=Look:Button · rel→n53
  - TextField `title`  · text=前往 · xy=84,18 wh=44x29 · rel→n53
- Graph `n56`  · xy=90,131 wh=166x30 · grp=n40
- Image `n57`  · xy=21,131 wh=28x28 · grp=n40
- TextField `n58`  · data=text=8742----<autogen-end>---- · xy=31,131 wh=64x29 · grp=n40
- TextField `n60`  · data=text=2969----<autogen-end>---- · xy=107,131 wh=14x29 · grp=n40 · rel→txtClout
- TextField `txtClout`  · xy=172,131 wh=69x32 · grp=n40
- Group `n40`  · xy=0,0 wh=180x192
- Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=5,33 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=5,33 wh=26x36 · gear=Disp:freeTips[显示]
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=5,33 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=5,33 wh=26x36 · gear=Disp:recommendTips[显示]

---

## icon_building_level  `o8inc`

ctrl: `unlock`[未解锁,已解锁] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n48`  · xy=0,0 wh=152x192 · grp=n40
- TextField `txtBuildingName`  · data=text=1288----<autogen-end>---- · xy=6,4 wh=100x32 · grp=n40
- extGLoader `n46`  · xy=13,38 wh=126x106 · grp=n40
- TextField `txtLv`  · text=5级 · xy=108,4 wh=37x32 · grp=n40 · gear=XY:unlock,Color:unlock · rel→
- Button `n53`  · data=title=1088----<autogen-end>---- · title=前往 · xy=5,148 wh=142x39 · grp=n40  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=142x39 · gear=Look:Button · rel→n53
  - TextField `title`  · text=前往 · xy=71,18 wh=44x29 · rel→n53
- Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=3,34 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=3,34 wh=26x36 · grp=n40 · gear=Disp:freeTips[显示]
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=3,34 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=3,34 wh=26x36 · grp=n40 · gear=Disp:recommendTips[显示]
- Group `n40`  · xy=0,0 wh=152x192 · gear=Disp:unlock[未解锁,已解锁]

---

## ItemBuilding  `q694z6nias`

- Image `bgLevelNum`  · xy=6,44 wh=38x38 · rel→listBuildingBtn
- TextField `textLevel`  · data=text=3792----<autogen-end>---- · xy=23,62 wh=14x34
- List `listBuildingBtn`  → item: `ui://xei9xyf5q694z6nian`  · xy=35,-14 wh=793x172 · rel→

---

## level_upgrade  `o8inb`

ctrl: `max`[未满级,已满级]
- TextField `n21`  · data=text=1360----<autogen-end>---- · xy=-336,2 wh=44x29
- TextField `n22`  · text=99 · xy=19,2 wh=24x29 · gear=Disp:max[未满级] · rel→n24
- TextField `n23`  · text=9999 · xy=74,2 wh=44x29
- Image `n24`  · xy=41,1 wh=32x32 · gear=Disp:max[未满级] · rel→n23

---

## level_upgradeNarrow  `q694z6niat`

ctrl: `max`[未满级,已满级]
- TextField `n21`  · data=text=1360----<autogen-end>---- · xy=0,2 wh=44x29 · grp=n25 · rel→
- TextField `n22`  · xy=230,2 wh=24x29 · grp=n25 · gear=Disp:max[未满级] · rel→n24
- Image `n24`  · xy=252,1 wh=32x32 · grp=n25 · gear=Disp:max[未满级] · rel→n23
- TextField `n23`  · xy=282,2 wh=44x29 · grp=n25 · rel→
- Group `n25`  · xy=0,1 wh=326x32

---

## Limit  `ornao`

ctrl: `isReady`[条件未达成,条件已达成]
- TextField `txtBuildingName`  · data=text=1086----<autogen-end>---- · xy=0,8 wh=49x29 · gear=Disp:isReady[条件未达成,条件已达成],Color:isReady
- TextField `txtLv`  · xy=73,8 wh=36x29 · gear=Disp:isReady[条件未达成,条件已达成],Color:isReady · rel→txtBuildingName
- Button `btnGo1`  · data=title=1088----<autogen-end>---- · title=前往 · xy=434,2 wh=44x44 · gear=Disp:isReady[条件未达成]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `btn_other_qianwang00`  · xy=7,7 wh=30x30 · gear=Disp:button[up,over]
  - Image `btn_other_qianwang01`  · xy=9,9 wh=30x30 · gear=Disp:button[down,selectedOver]

---

## LimitSmith  `nmufn`

ctrl: `ctrlColor`[有可用工匠,无可用工匠]
- TextField `txtGongjiang`  · data=text=1089----<autogen-end>---- · xy=35,9 wh=49x29 · gear=Color:ctrlColor
- TextField `txtUpgrade`  · xy=102,9 wh=152x29 · gear=Color:ctrlColor
- TextField `txtTime`  · text=剩余:01:05:16 · xy=278,9 wh=130x32 · gear=Color:ctrlColor · rel→txtUpgrade
- Button `btnGo1`  · xy=434,2 wh=44x44  · ctrl: `button`[up,down,over,selectedOver]
  - Image `btn_other_qianwang00`  · xy=7,7 wh=30x30 · gear=Disp:button[up,over]
  - Image `btn_other_qianwang01`  · xy=9,9 wh=30x30 · gear=Disp:button[down,selectedOver]
- Image `n7`  · xy=3,9 wh=30x30

---

## LimitTotal  `rtg8p`

ctrl: `isReady`[条件未达成,条件已达成]
- TextField `txtBuildingName`  · xy=0,11 wh=419x31 · gear=Disp:isReady[条件未达成,条件已达成],Color:isReady
- Button `btnGo1`  · data=title=1088----<autogen-end>---- · title=前往 · xy=434,4 wh=44x44 · gear=Disp:isReady[条件未达成]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `btn_other_qianwang00`  · xy=7,7 wh=30x30 · gear=Disp:button[up,over]
  - Image `btn_other_qianwang01`  · xy=9,9 wh=30x30 · gear=Disp:button[down,selectedOver]
- Image `GreenYes`  · xy=434,10 wh=44x32 · gear=Disp:isReady[条件已达成]

---

## Progress_chapter  `gkx8z6nia6`

- Image `n0`  · xy=0,0 wh=60x8 · rel→
- Graph `bar`  · xy=0,2 wh=60x4 · rel→

---

## ProgressBar1  `azc4z6nib7`

- Image `n0`  · xy=0,0 wh=64x6 · rel→
- Image `bar`  · xy=1,1 wh=62x4 · rel→

---

## shuxing_text_upgrade  `o8ina`

ctrl: `type`[,,,,] `state`[默认,显示文本,繁荣度,繁荣度文本]
- Image `n21`  · xy=0,0 wh=36x36
- extGLoader `n20`  · data=gearIcon=0,6,7,8-ui://xei9xyf5tjw21z|ui://xei9xyf5tjw221|ui:… · icon=xei9xyf5tjw21z · xy=0,0 wh=36x36 · gear=Icon:type
- Graph `n18`  · xy=38,0 wh=510x36
- TextField `txtAttr`  · data=text=5088----<autogen-end>---- · xy=52,3 wh=84x29
- TextField `txtNow`  · xy=472,3 wh=64x29 · gear=Disp:state[显示文本]
- TextField `txtCur`  · text=999999 · xy=378,3 wh=64x29 · grp=n23 · gear=Disp:state[默认,繁荣度] · rel→n16
- Image `n16`  · xy=441,2 wh=32x32 · grp=n23 · gear=Disp:state[默认] · rel→txtNext
- TextField `n24`  · data=text=2969----<autogen-end>---- · xy=441,3 wh=14x29 · grp=n23 · gear=Disp:state[繁荣度,繁荣度文本]
- TextField `txtNext`  · text=999999 · xy=472,3 wh=64x29 · grp=n23
- Group `n23`  · xy=378,2 wh=158x32 · gear=Disp:state[默认,繁荣度,繁荣度文本] · rel→n18

---

## shuxing_text_upgradeNarrow  `q694z6niau`

ctrl: `type`[,,,] `state`[默认,显示文本,繁荣度,繁荣度文本]
- Image `n21`  · xy=0,0 wh=36x36
- extGLoader `n20`  · data=gearIcon=0,6,7-ui://xei9xyf5tjw21z|ui://xei9xyf5tjw221|ui://… · icon=xei9xyf5tjw21z · xy=0,0 wh=36x36 · gear=Icon:type
- Graph `n18`  · xy=0,0 wh=470x36
- TextField `txtAttr`  · data=text=5088----<autogen-end>---- · xy=44,3 wh=84x29
- TextField `txtNow`  · xy=390,3 wh=64x29 · gear=Disp:state[显示文本]
- TextField `txtCur`  · text=999999 · xy=390,3 wh=64x29 · grp=n23 · gear=Disp:state[默认,繁荣度] · rel→n16
- Image `n16`  · xy=453,2 wh=32x32 · grp=n23 · gear=Disp:state[默认] · rel→txtNext
- TextField `n24`  · data=text=2969----<autogen-end>---- · xy=453,3 wh=14x29 · grp=n23 · gear=Disp:state[繁荣度]
- TextField `txtNext`  · text=999999 · xy=390,3 wh=64x29 · grp=n23
- Group `n23`  · xy=390,3 wh=64x29 · gear=Disp:state[默认,繁荣度,繁荣度文本] · rel→n18

---

## vi/ButtonBuildingPreview  `g0ovz6nice`

ctrl: `type`[其他建筑,君主殿] `select`[非选中,选中] `lock`[已解锁,未解锁] `state`[不可升级,可升级,升级中,预约中] `taskTips`[隐藏,显示] `freeTips`[隐藏,显示] `recommendTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `t0` `t1`
- Image `bgSelect`  · xy=17,0 wh=162x110 · grp=groupBuilding · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuilding`  · xy=98,66 wh=140x140 · grp=groupBuilding · gear=Disp:type[其他建筑] · rel→
- Image `n13`  · xy=37,19 wh=118x118 · grp=groupBuilding · gear=Disp:lock[未解锁]
- Image `imageSelectSmall`  · xy=19,54 wh=158x70 · grp=groupBuilding · gear=Disp2:select
- Group `groupBuilding`  · xy=17,-4 wh=162x141 · gear=Disp:type[其他建筑] · rel→
- Image `bgSelectBig`  · xy=-8,-27 wh=212x130 · grp=groupMainCity · gear=Disp:select[选中],Disp2:type
- extGLoader `iconBuildingMainCity`  · icon=xei9xyf5q694z6niaq · xy=97,61 wh=188x130 · grp=groupMainCity · rel→
- Image `imageSelectBig`  · xy=-6,54 wh=204x76 · grp=groupMainCity · gear=Disp2:select
- Group `groupMainCity`  · xy=-8,-27 wh=212x157 · gear=Disp:type[君主殿] · rel→
- Graph `effectMainBuilding`  · xy=88,75 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Graph `effectOtherBuilding`  · xy=88,70 wh=1x1 · gear=Disp:state[升级中],Disp2:type
- Image `bgName`  · xy=30,100 wh=120x28 · gear=XY:type · rel→groupBuilingName,
- TextField `textName`  · data=text=12140----<autogen-end>---- · xy=45,101 wh=40x26 · grp=groupBuilingName
- TextField `textLevel`  · xy=85,101 wh=48x26 · grp=groupBuilingName
- Image `iconUpLevel`  · xy=133,106 wh=12x20 · grp=groupBuilingName · gear=Disp:state[可升级]
- Group `groupBuilingName`  · xy=45,101 wh=100x26 · gear=XY:type · rel→
- Component `upTime`  · xy=-16,68 wh=210x34 · gear=Disp:state[升级中,预约中],XY:type · rel→  · ctrl: `state`[升级中 ,建造中,预约中]
  - Image `n0`  · xy=18,4 wh=180x28
  - Image `bgIcon`  · xy=9,3 wh=31x31
  - Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
  - Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
  - Image `(unnamed)`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
  - Group `groupupgrade`  · xy=13,7 wh=22x23
  - TextField `txtTime`  · text= 00:00:00 · xy=106,3 wh=90x29 · gear=Disp:state[升级中 ,建造中]
  - TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text=升级中 · xy=40,3 wh=64x29 · gear=Text:state
- Graph `effectPointFinish`  · xy=84,63 wh=1x1
- Image `imageTaskTips`  · data=src=ui/buildingupgrade/btn_zhuxianbiaoqian.png----<autogen-e… · xy=7,24 wh=22x52 · gear=Disp:taskTips[显示],XY:type
- Component `comBub`  · xy=89,-3 wh=0x0
- Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=5,24 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=5,24 wh=26x36 · gear=Disp:freeTips[显示],Size:type
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=5,24 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=5,24 wh=26x36 · gear=Disp:recommendTips[显示],XY:type

---

## vi/ComBuildProgress  `84huz6nicb`

ctrl: `state`[升级中 ,建造中,预约中]
- Image `n0`  · xy=18,4 wh=130x28 · rel→txtTime
- Image `bgIcon`  · xy=9,3 wh=31x31
- Image `n4`  · xy=18,7 wh=14x23 · grp=groupupgrade · gear=Disp:state[升级中 ]
- Image `n5`  · xy=17,23 wh=22x18 · grp=groupupgrade · gear=Disp:state[建造中]
- Image `n11`  · xy=17,9 wh=14x19 · grp=groupupgrade · gear=Disp:state[预约中]
- Group `groupupgrade`  · xy=13,7 wh=22x23
- TextField `txtTime`  · text= 00:00:00 · xy=56,3 wh=90x29 · gear=Disp:state[升级中 ,建造中] · rel→n2
- TextField `n2`  · data=text=12136----gearText=2,3-text_1020|text_12136-text_2989---… · text= dadadaddadadada · xy=40,3 wh=14x29 · gear=Text:state

---

## vi/ComResReq  `n9xjz6nicg`

ctrl: `kind`[木头,铜币,石料,图纸] `color`[资源不足,资源充足]
- extGLoader `n47`  · data=gearIcon=0,1,2,3-ui://hz0pqm7nssacipkfkj|ui://hz0pqm7ncrib4n… · icon=hz0pqm7nssacipkfkj · xy=-4,-2 wh=32x32 · grp=groupMain · gear=Icon:kind
- TextField `n2`  · xy=23,3 wh=68x24 · grp=groupMain · gear=Color:color
- Group `groupMain`  · xy=-4,-2 wh=95x32

---

## vi/icon_building_clout  `84huz6nica`

ctrl: `recommendTips`[隐藏,显示] `freeTips`[隐藏,显示] `area`[cn,zh,vi,th,en,kr,jp]
- Image `n48`  · xy=1,1 wh=310x192 · grp=n40
- TextField `txtBuildingName`  · data=text=12137----<autogen-end>---- · xy=13,19 wh=149x32 · grp=n40
- extGLoader `n46`  · xy=105,29 wh=110x110 · grp=n40
- TextField `txtLvNow`  · data=text=5973----<autogen-end>---- · xy=223,2 wh=26x32 · grp=n40
- Image `n54`  · xy=259,19 wh=32x32 · grp=n40
- TextField `txtLvNext`  · data=text=5973----<autogen-end>---- · xy=270,2 wh=26x32 · grp=n40
- Button `n53`  · data=title=1088----<autogen-end>---- · title=前往 · xy=7,148 wh=298x39 · grp=n40  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=298x39 · gear=Look:Button · rel→n53
  - TextField `title`  · text=前往 · xy=149,18 wh=44x29 · rel→n53
- Graph `n56`  · xy=156,132 wh=296x30 · grp=n40
- Image `n57`  · xy=21,131 wh=28x28 · grp=n40
- TextField `n58`  · data=text=8742----<autogen-end>---- · xy=31,131 wh=120x29 · grp=n40
- TextField `n60`  · data=text=2969----<autogen-end>---- · xy=236,131 wh=14x29 · grp=n40 · rel→txtClout
- TextField `txtClout`  · xy=301,131 wh=69x32 · grp=n40
- Group `n40`  · xy=1,1 wh=310x192
- Image `imgFreeTips`  · data=src=ui/buildingupgrade/btn_mian.png----<autogen-end>---- · xy=4,35 wh=26x36 · grp=FreeTips
- Group `FreeTips`  · xy=4,35 wh=26x36 · gear=Disp:freeTips[显示]
- Image `imgRecommendTips`  · data=src=ui/buildingupgrade/btn_jian.png----<autogen-end>---- · xy=4,35 wh=26x36 · grp=RecommendTips
- Group `RecommendTips`  · xy=4,35 wh=26x36 · gear=Disp:recommendTips[显示]

---

## vi/ItemBuilding  `g0ovz6nicf`

- Image `bgLevelNum`  · xy=6,44 wh=38x38 · rel→listBuildingBtn
- TextField `textLevel`  · data=text=3792----<autogen-end>---- · xy=23,62 wh=14x34
- List `listBuildingBtn`  → item: `ui://xei9xyf5q694z6nian`  · xy=49,-14 wh=793x172 · rel→

---

