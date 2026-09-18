# Activity  `5zj7r8nf`

## Assets

- **Atlas**: ``
- **Image**: `bg`, `bg_activity`, `bg_banner`, `bg_paiming`, `bg_time_00`, `bg_time_01`, `bg_time_03`, `bg_yg`, `btn_3`, `btn_hd_00`, `btn_hd_01`, `btn_jiangli_01`, `btn_jiangli_02`, `button_xiangqing`, `en/button_xiangqing`, `icon_hd_00`, `icon_hd_01`, `icon_junjie`, `icon_suo_01`, `icon_xs_00`, `icon_xs_01`, `img_quan`, `img_title`, `tab_xian`, `tab_xuanzhong`, `tab_xuanzhong0`, `th/button_xiangqing`, `vi/button_xiangqing`

---

## Activity  `oufc0`

ctrl: `ActKind`[活动,限时] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in` `exchange`
- extGLoader `imgBg`  · icon=5zj7r8nfd2hsw · xy=-170,-120 wh=1620x960 · rel→
- Graph `n19`  · xy=300,72 wh=946x610 · grp=groupAct
- Component `comSubParent`  · xy=300,72 wh=946x610 · grp=groupAct
- Group `groupAct`  · xy=300,72 wh=946x610 · rel→groupTabs,
- Image `n31`  · xy=-169,-158 wh=639x1056 · rel→
- List `listKind`  · xy=8,90 wh=96x218 · rel→
- Image `n27`  · xy=265,77 wh=2x613 · grp=groupTabs · rel→listActTabs
- List `listActTabs`  → item: `ui://5zj7r8nfoufc2`  · xy=24,61 wh=244x628 · grp=groupTabs
- Group `groupTabs`  · xy=24,61 wh=244x629 · rel→listKind,
- Label `labelTitlePanel`  · data=title=1014----<autogen-end>---- · title=活动 · xy=642,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→labelTitlePanel
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→labelTitlePanel
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=活动 · xy=122,6 wh=60x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=206,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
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

---

## ButtonActTab  `oufc2`

ctrl: `button`[up,down] `preshow`[不显示,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n8`  · icon=ozq8e26eeh2un · xy=9,8 wh=228x68 · gear=Look:button
- Graph `imgBlackLine`  · xy=9,8 wh=228x68
- Image `n10`  · xy=9,8 wh=228x68 · gear=Disp:button[up]
- Image `n9`  · xy=65,8 wh=172x68 · gear=Disp:button[down]
- TextField `title`  · data=text=10531----<autogen-end>---- · xy=125,27 wh=104x29 · gear=Color:button · rel→
- Graph `effAct`  · xy=121,45 wh=0x0 · gear=Disp:button[down]
- Component `comRedPoint`  · xy=235,11 wh=0x0
- Image `n13`  · xy=9,56 wh=60x20 · gear=Disp:preshow[显示]
- TextField `txtPre`  · data=text=9237----<autogen-end>---- · xy=16,52 wh=40x26 · gear=Disp:preshow[显示]

---

## Buttonchong  `ttvel2h`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=236x55
- TextField `title`  · xy=0,7 wh=232x43
- Graph `effBtn`  · xy=115,32 wh=0x0

---

## Buttonguize  `nd3il2t`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=236x55 · rel→
- TextField `title`  · xy=0,0 wh=236x55 · rel→

---

## ButtonHeroName  `g8i7l3i`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=3,0 wh=44x135 · rel→
- TextField `title`  · data=text=12474----<autogen-end>---- · xy=25,10 wh=30x86

---

## Buttonhuodong  `d2hs15`

ctrl: `Button`[up,down]
- TextField `n3`  · data=text=1014----<autogen-end>---- · xy=22,72 wh=52x34 · gear=Color:Button
- Image `n6`  · xy=8,0 wh=80x80 · gear=Disp:Button[up]
- Image `n7`  · xy=8,0 wh=80x80 · gear=Disp:Button[down]
- Image `n8`  · xy=8,0 wh=80x80 · gear=Disp:Button[down]
- Image `n9`  · xy=8,0 wh=80x80 · gear=Disp:Button[up]
- Component `comRedPoint`  · xy=70,24 wh=0x0

---

## Buttonjiangli  `nd3il2u`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=236x55 · rel→
- TextField `title`  · xy=0,0 wh=236x55 · rel→

---

## ButtonSoldier  `cwzll3m`

ctrl: `button`[up,down,over,selectedOver] `SelectSoldier`[未选中,选中]
- Graph `n27`  · xy=0,0 wh=262x54
- extGLoader `n32`  · icon=hz0pqm7nd2kv1w9zoij · xy=0,0 wh=262x54 · gear=Disp:SelectSoldier[选中]
- TextField `title1`  · data=text=8966----<autogen-end>---- · xy=189,26 wh=114x32 · grp=groupSelectType
- Group `groupSelectType`  · xy=75,10 wh=114x32 · gear=Disp:SelectSoldier[未选中] · rel→
- Button `btnBack`  · xy=29,54 wh=30x54 · grp=groupSwitchSolider  · ctrl: `button`[up,down]
  - Image `n9`  · xy=0,0 wh=30x54 · rel→btnBack
  - Image `n7`  · xy=9,17 wh=12x20 · rel→btnBack
- Button `btnNext`  · xy=233,0 wh=30x54 · grp=groupSwitchSolider  · ctrl: `button`[up,down]
  - Image `n9`  · xy=0,0 wh=30x54 · rel→btnNext
  - Image `n7`  · xy=9,17 wh=12x20 · rel→btnNext
- Group `groupSwitchSolider`  · xy=29,0 wh=234x108 · gear=Disp:SelectSoldier[选中]
- TextField `title`  · data=text=11191----<autogen-end>---- · xy=224,28 wh=84x29 · gear=Disp:SelectSoldier[选中]

---

## ButtonTtlTab  `ry5el32`

ctrl: `button`[up,down,disable] `ActType`[主城等级,武将等级,竞技排行,资源地首占等级,采集数量,野怪攻打数量,个人战力] `ifLocked`[否,是]
- Graph `WideControl`  · xy=64,23 wh=50x47 · gear=Size:button
- Image `n21`  · xy=0,-3 wh=50x50 · gear=Disp:button[up],Disp2:ifLocked
- Image `n24`  · xy=0,-3 wh=50x50 · gear=Disp:button[up,disable]
- Image `n19`  · xy=25,22 wh=50x50 · gear=Disp:button[up],Disp2:ifLocked
- Image `n20`  · xy=65,22 wh=130x50 · gear=Disp:button[down],Disp2:ifLocked
- TextField `title`  · data=text=2717----gearText=0,1,2,3,4,5,6-text_2712|text_2713|text… · text=一 · xy=25,21 wh=50x41 · gear=Disp:button[up,down,2,disable],XY:button,Color:button,Text:ActType · rel→
- TextField `titleBg`  · text=第    天 · xy=24,20 wh=18x41 · gear=Disp:button[down],XY:button,Color:button · rel→
- Component `comRedPoint`  · xy=41,5 wh=0x0 · gear=XY:button
- Image `n17`  · xy=25,39 wh=24x17 · gear=Disp:ifLocked[是]

---

## ButtonTtlTab(1)  `oufc6`

ctrl: `button`[up,down,disable] `ActType`[主城等级,武将等级,竞技排行,资源地首占等级,采集数量,野怪攻打数量,个人战力] `ifLocked`[否,是]
- Image `n11`  · xy=0,0 wh=94x44 · gear=Disp:button[down]
- TextField `title`  · data=text=2712----gearText=0,1,2,3,4,5,6-text_2712|text_10786|tex… · text=一 · xy=0,0 wh=94x44 · gear=Disp:button[up,down,2,disable],XY:button,Color:button,Text:ActType · rel→
- Component `comRedPoint`  · xy=90,5 wh=0x0
- Image `n17`  · xy=9,15 wh=24x17 · gear=Disp:ifLocked[是]

---

## Buttonxianshi  `d2hs14`

ctrl: `Button`[up,down]
- extGLoader `n6`  · icon=5zj7r8nfpsywl2k · xy=8,0 wh=80x80 · gear=Disp:Button[up]
- extGLoader `n7`  · icon=5zj7r8nfd2hsx · xy=8,0 wh=80x80 · gear=Disp:Button[down]
- TextField `n3`  · data=text=9101----<autogen-end>---- · xy=22,72 wh=52x34 · gear=Color:Button
- Image `n8`  · xy=8,0 wh=80x80 · gear=Disp:Button[down]
- Image `n9`  · xy=8,0 wh=80x80 · gear=Disp:Button[up]
- Component `comRedPoint`  · xy=70,24 wh=0x0

---

## ComActType  `i0o9l38`

ctrl: `type`[活动,限时,预告,新春庆典]
- Image `n3`  · xy=8,16 wh=228x4
- TextField `txtType`  · data=text=13417----gearText=0,1,2,3-text_8357|text_8356|text_9209… · text=日常活动 · xy=72,0 wh=108x36 · gear=Text:type
- extGLoader `n5`  · data=gearIcon=0,1,2,3-ui/activity/txt_rchd.png|ui/activity/txt_kf… · icon=bav2t8sjomce1w9zpyi · xy=80,6 wh=82x22 · gear=Icon:type

---

## ComBoxCondition  `7j5n1n`

ctrl: `Condition`[兵力,兵阶,耗时]
- Graph `bg`  · xy=38,0 wh=502x36 · rel→
- Image `bgIcon`  · xy=0,0 wh=36x36
- extGLoader `icon`  · data=gearIcon=0,1,2-ui://hz0pqm7nrio9ipkfmc|ui://5zj7r8nffoepl36|… · icon=hz0pqm7nrio9ipkfmc · xy=3,3 wh=30x30 · gear=Icon:Condition
- TextField `n3`  · data=text=9622----gearText=0,1,2-text_6247|text_9622|text_6285---… · text=士兵数量要求 · xy=46,3 wh=84x29 · gear=Text:Condition
- TextField `n4`  · data=text=12707----gearText=0,1-none|text_12707----<autogen-end>-… · text=5000 · xy=477,3 wh=45x29 · gear=Text:Condition · rel→

---

## ComItemSp  `oufcr`

*(no children)*

---

## ComListRank  `u9o2l35`

ctrl: `ifHas`[有排行,无排行]
- List `listRankInfo`  → item: `ui://upxsnnoxv248l2w`  · xy=0,0 wh=876x438 · gear=Disp:ifHas[有排行] · rel→
- Graph `n2`  · xy=0,0 wh=882x470

---

## ComRankInfo  `oufce`

ctrl: `RankIcon`[第一名,第二名,第三名,第四名+]
- Image `n62`  · xy=0,0 wh=876x88
- Button `PlayerFace`  · xy=184,8 wh=88x88  · ctrl: `button`[up] `ifDel`[否,是] `showHero`[npc部曲,玩家部曲] `online`[否,是] `ShowOnline`[隐藏,显示]
  - Image `n4`  · xy=0,2 wh=91x87
  - Component `n15`  · xy=-10,-10 wh=110x110 · gear=Disp:showHero[npc部曲]  · ctrl: `state`[在线,下线] `Select`[无,选中] `name`[无名称,有名称] `type`[无,盾,弓,骑] `HideFrame`[否,是]
    - Image `bg`  · xy=0,0 wh=110x110 · rel→n15
    - Component `imgHero`  · xy=2,2 wh=106x106 · gear=Look:state · rel→n15
      - extGLoader `icon`  · icon=hz0pqm7nsvsb1w9zos6 · xy=0,0 wh=106x106 · rel→imgHero
      - Graph `imgMask`  · xy=0,0 wh=106x106 · rel→imgHero
    - extGLoader `imgFrame`  · icon=hz0pqm7npfgmipkfoi · xy=55,55 wh=118x118 · gear=Disp:HideFrame[否] · rel→n15
    - Graph `effFrame`  · xy=55,55 wh=0x0 · gear=Disp:HideFrame[否]
    - Image `n7`  · xy=-5,-6 wh=122x122 · gear=Disp:Select[选中]
    - TextField `n8`  · data=text=1968----<autogen-end>---- · xy=18,89 wh=76x34 · gear=Disp:name[有名称]
  - Component `comHeroHead`  · xy=5,5 wh=108x108 · gear=Disp:showHero[玩家部曲]  · ctrl: `Grade`[紫,橙] `SlotState`[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募,可招募,右侧编队头像] `Name`[否,是] `Select`[否,是] `Level`[无,有] `TroopNum`[未上阵,一,二,三,四,五,已派遣] `StateSoldier`[否,是] `RoundHead`[否,是] `SpecialSoldier`[普通,特殊] `Tips`[无提示,新武将,可提升] `IfState`[否,是] `Relationship`[无,我方,友方,敌方,同盟] `IfNPC`[否,是] `Star`[隐藏,显示] `resonance`[非共鸣武将,共鸣武将] `Trap`[否,陷坑,重伤] `Seek`[否,是] `MyTroop`[我的部曲,队友托管] `Tag`[没标签,有标签] `commission`[未委托,委托，未被控,委托，已被控]
    - Graph `imgRelationship`  · xy=-1,-1 wh=110x110 · gear=Disp:Relationship[我方,友方,敌方,同盟],Color:Relationship,Disp2:RoundHead
    - Image `imgBgNpc`  · xy=54,54 wh=100x100 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
    - extGLoader `imgBgRound`  · data=gearIcon=0,1-ui://hz0pqm7nf1f4ipkfp2|ui://hz0pqm7nf1f4ipkfp0… · icon=hz0pqm7nf1f4ipkfp2 · xy=-3,-3 wh=114x114 · grp=groupBg · gear=Disp:SlotState[已派遣武将,武将未招募],Icon:Grade,Disp2:RoundHead
    - extGLoader `n64`  · data=gearIcon=0,1-ui://hz0pqm7noeptipkfr7|ui://hz0pqm7noeptipkfr8… · icon=hz0pqm7noeptipkfr7 · xy=1,1 wh=106x106 · grp=groupBg · gear=Disp:RoundHead[否],Icon:Grade,Disp2:SlotState
    - Group `groupBg`  · xy=-3,-3 wh=114x114 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
    - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=54,54 wh=102x102 · grp=groupBasicInfo · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Look:SlotState,Disp2:RoundHead
    - extGLoader `imgFrame`  · data=gearIcon=0,1-ui://hz0pqm7nhwvuipkfgy|ui://hz0pqm7nhwvuipkfgz… · icon=hz0pqm7nhwvuipkfgy · xy=1,1 wh=106x106 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
    - extGLoader `imgFrameRound`  · data=gearIcon=0,1-ui://hz0pqm7nabaaipkfpx|ui://hz0pqm7nabaaipkfpw… · icon=hz0pqm7nabaaipkfpx · xy=2,2 wh=104x104 · grp=groupFrame · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像],Icon:Grade,Disp2:RoundHead
    - Group `groupFrame`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
    - Component `imgHeroRound`  · xy=54,54 wh=96x96 · grp=groupBasicInfo · gear=Disp:RoundHead[是],Look:SlotState,Disp2:SlotState  · ctrl: `item`[否,是]
      - extGLoader `imgHero`  · icon=hz0pqm7nuszo7j · xy=0,0 wh=96x96 · rel→imgHeroRound
      - Graph `imgMask`  · xy=0,1 wh=96x96 · gear=XY:item,Size:item,Look:item · rel→imgHeroRound
    - Image `n86`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[橙],Disp2:RoundHead
    - Image `n88`  · xy=3,3 wh=102x102 · grp=groupRoundFrame · gear=Disp:Grade[紫],Disp2:RoundHead
    - Group `groupRoundFrame`  · xy=3,3 wh=102x102 · grp=groupBasicInfo · gear=Disp:IfNPC[否]
    - Image `imgFrameNPC`  · xy=54,54 wh=106x106 · grp=groupBasicInfo · gear=Disp:IfNPC[是]
    - Graph `n115`  · xy=54,54 wh=100x100 · grp=groupTrap · gear=Disp:RoundHead[是]
    - Graph `n124`  · xy=2,2 wh=104x104 · grp=groupTrap · gear=Disp:RoundHead[否]
    - TextField `txtTrapTime`  · xy=26,54 wh=56x29 · grp=groupTrap
    - TextField `txtTypeName`  · data=text=1324----gearText=1-text_9674-text_1324----<autogen-end>… · text=重伤中 · xy=20,28 wh=66x29 · grp=groupTrap · gear=Text:Trap
    - Group `groupTrap`  · xy=2,2 wh=104x104 · grp=groupBasicInfo · gear=Disp:Trap[陷坑,重伤]
    - Image `imgNameBg`  · xy=54,122 wh=106x28 · grp=groupHeroName
    - TextField `txtHeroName`  · data=text=1232----<autogen-end>---- · xy=54,121 wh=84x29 · grp=groupHeroName · gear=Color:Grade
    - Group `groupHeroName`  · xy=1,106 wh=106x29 · grp=groupBasicInfo · gear=Disp:Name[是]
    - Image `n92`  · xy=1,1 wh=106x106 · grp=groupBasicInfo · gear=Disp:SlotState[武将未招募],Disp2:RoundHead
    - extGLoader `n66`  · data=gearIcon=0,1-ui://hz0pqm7npjuzipkfrq|ui://hz0pqm7npjuzipkfrq… · icon=hz0pqm7npjuzipkfrq · xy=64,59 wh=43x36 · grp=groupLv · gear=Disp:Level[有],Icon:Grade,Disp2:RoundHead
    - TextField `txtHeroLv`  · xy=94,75 wh=18x39 · grp=groupLv · gear=Disp:Level[有],Color:resonance
    - Group `groupLv`  · xy=64,56 wh=43x39 · grp=groupBasicInfo · gear=XY:RoundHead
    - Group `groupBasicInfo`  · xy=-3,-3 wh=117x138 · gear=Disp:SlotState[已派遣武将,武将未招募,可招募,右侧编队头像]
    - Image `imgSquare`  · xy=54,54 wh=106x106 · grp=groupNoHero · gear=Disp:RoundHead[否]
    - Image `imgRound`  · xy=54,54 wh=134x132 · grp=groupNoHero · gear=Disp:RoundHead[是],Disp2:Select
    - Group `groupNoHero`  · xy=-13,-12 wh=134x132 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将,槽位未解锁]
    - extGLoader `imgBgArround`  · data=gearIcon=0,1-|ui://hz0pqm7nfsf3ipkfun----<autogen-end>---- · xy=9,8 wh=106x106 · grp=groupRound · gear=Disp:RoundHead[是],XY:Select,Icon:Select
    - extGLoader `imgBgSelect`  · icon=hz0pqm7nfsf3ipkfun · xy=59,57 wh=106x106 · grp=groupRound · gear=Disp:SlotState[未派遣武将,槽位未解锁],Disp2:Select
    - Group `groupRound`  · xy=6,4 wh=109x110 · grp=groupSpecialInfo · gear=Disp:RoundHead[是]
    - Image `imgEmptyTroop`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
    - Image `n114`  · xy=1,1 wh=106x106 · grp=groupSpecialInfo · gear=Disp:SlotState[可上阵武将],Disp2:RoundHead
    - Image `imgAdd`  · xy=54,54 wh=44x44 · grp=groupSpecialInfo · gear=Disp:SlotState[未派遣武将],XY:RoundHead
    - Image `imgLock`  · xy=55,60 wh=48x30 · grp=groupSpecialInfo · gear=Disp:SlotState[槽位未解锁],XY:RoundHead
    - Group `groupSpecialInfo`  · xy=-13,-12 wh=134x132
    - Graph `imgBusy1`  · xy=57,54 wh=106x106 · grp=groupBusy · gear=Disp:RoundHead[否]
    - Graph `imgBusy2`  · xy=54,54 wh=100x100 · grp=groupBusy · gear=Disp:RoundHead[是]
    - Graph `imgBusy3`  · xy=54,66 wh=116x24 · grp=groupBusy · gear=Disp:RoundHead[否]
    - TextField `labelBusy`  · data=text=5369----<autogen-end>---- · xy=57,103 wh=64x29 · grp=groupBusy
    - Group `groupBusy`  · xy=-4,1 wh=116x116 · gear=Disp:TroopNum[已派遣],Disp2:SlotState
    - extGLoader `imgSelect`  · icon=hz0pqm7nuubqipkfg7 · xy=0,-1 wh=108x118 · gear=Disp:Select[是],Disp2:RoundHead
    - Graph `effProUp`  · xy=58,56 wh=0x0
    - Image `imgTroopBg`  · xy=74,13 wh=32x36 · grp=groupTroop
    - TextField `txtTroopNum`  · data=text=2714----gearText=1,2,4,5,7-text_2712|text_2713|text_271… · text=三 · xy=90,11 wh=26x32 · grp=groupTroop · gear=Text:TroopNum
    - Group `groupTroop`  · xy=74,11 wh=32x38 · gear=Disp:TroopNum[一,二,三,四,五],XY:RoundHead,Disp2:SlotState
    - Component `comTroopState`  · xy=77,7 wh=0x46 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:IfState  · ctrl: `StateName`[否,是] `StateDes`[否,是] `showZ`[隐藏,显示] `Dynamic`[展示动效,不展示动效] `StateBase`[是,否] `MyState`[否,是]
      - TextField `txtState`  · data=text=1983----<autogen-end>---- · xy=46,23 wh=71x32 · grp=groupState · gear=Disp:StateName[是],Color:MyState
      - TextField `labelMaohao`  · data=text=5467----<autogen-end>---- · xy=116,23 wh=26x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
      - TextField `txtDes`  · data=text=13051----<autogen-end>---- · xy=141,23 wh=333x32 · grp=groupState · gear=Disp:StateDes[是],Color:MyState
      - Group `groupState`  · xy=46,7 wh=428x32 · gear=Disp:StateBase[是]
      - extGLoader `imgState`  · data=gearIcon=0,1-ui://hz0pqm7ndlheipkfpd|ui://hz0pqm7ndlheipkfpd… · icon=hz0pqm7ndlheipkfpd · xy=23,23 wh=46x46 · gear=Icon:Dynamic
      - Image `imgFree1`  · xy=6,20 wh=11x11 · gear=Disp:showZ[显示]
      - Image `imgFree2`  · xy=20,15 wh=11x11 · gear=Disp:showZ[显示]
      - Graph `effectPoint`  · xy=23,23 wh=0x0
      - Graph `effectPointTop`  · xy=23,23 wh=0x0
    - Image `imgSoldierBg`  · xy=102,79 wh=46x46 · grp=n119 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
    - Image `imgSoldierBg01`  · xy=102,79 wh=40x40 · grp=n119 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
    - Group `n119`  · xy=87,67 wh=40x40 · gear=Disp:MyTroop[我的部曲]
    - Image `imgOSoldierBg`  · xy=102,78 wh=46x46 · grp=n122 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:SpecialSoldier
    - Image `imgOSoldierBg01`  · xy=108,83 wh=40x40 · grp=n122 · gear=Disp:SpecialSoldier[特殊],XY:RoundHead,Size:RoundHead,Disp2:StateSoldier
    - Group `n122`  · xy=88,67 wh=40x40 · gear=Disp:MyTroop[队友托管]
    - extGLoader `imgSoldierType`  · icon=hz0pqm7nuyi9ipkfjd · xy=102,79 wh=36x36 · gear=Disp:StateSoldier[是],XY:RoundHead,Size:RoundHead,Disp2:commission
    - Graph `effSoldierType`  · xy=102,79 wh=0x0
    - Graph `effSoldierTypeTop`  · xy=102,79 wh=0x0
    - Graph `effPoint`  · data=uiEffectStencil=12075[copyScale-1] · xy=60,60 wh=0x0
    - Graph `effReward`  · xy=60,59 wh=0x0
    - Graph `effNew2`  · xy=26,29 wh=0x0
    - Graph `effUp`  · xy=19,27 wh=0x0
    - Graph `effNode`  · xy=54,54 wh=0x0
    - extGLoader `n110`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=2,88 wh=104x26 · grp=groupPoint · gear=Icon:Grade
    - TextField `txtPointNum`  · text=7/10 · xy=43,86 wh=40x29 · grp=groupPoint
    - extGLoader `n104`  · icon=hz0pqm7nhtagipkfts · xy=13,85 wh=36x36 · grp=groupPoint · gear=Disp:Grade[紫,橙]
    - Group `groupPoint`  · xy=2,85 wh=104x36 · gear=Disp:SlotState[武将未招募]
    - extGLoader `n99`  · data=gearIcon=0-ui://hz0pqm7nqgi11w9zoe9----<autogen-end>---- · icon=hz0pqm7nqgi11w9zoe9 · xy=5,88 wh=98x26 · grp=groupStar · gear=Disp:SlotState[已派遣武将,未派遣武将,槽位未解锁,可上阵武将,武将未招募],Icon:Grade,Disp2:RoundHead
    - Image `n111`  · xy=1,86 wh=106x23 · grp=groupStar · gear=Disp:RoundHead[否]
    - List `listStar`  · xy=13,93 wh=82x16 · grp=groupStar · gear=Disp:SlotState[已派遣武将,可上阵武将,武将未招募],XY:RoundHead
    - Group `groupStar`  · xy=1,84 wh=106x30 · gear=Disp:SlotState[已派遣武将],Disp2:Star
    - Image `imgSuo`  · xy=69,64 wh=28x28 · gear=Disp:SlotState[武将未招募]
    - Image `n112`  · data=src=ui/hero/card/btn_kezhaomu.png----<autogen-end>---- · xy=11,46 wh=86x37 · gear=Disp:SlotState[可招募]
    - TextField `txtCanLock`  · text=可招募 · xy=24,43 wh=60x29 · gear=Disp:SlotState[可招募]
    - Component `redPoint`  · xy=100,30 wh=0x0
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=57,-11 wh=70x74 · gear=Disp:Seek[是]
    - Image `n125`  · xy=3,2 wh=26x80 · gear=Disp:Tag[有标签]
    - TextField `titleHeroName`  · data=text=5246----<autogen-end>---- · xy=11,2 wh=36x73 · gear=Disp:Tag[有标签]
    - Image `n128`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，未被控]
    - Image `n129`  · xy=87,65 wh=30x30 · grp=n130 · gear=Disp:commission[委托，已被控]
    - Group `n130`  · xy=87,65 wh=30x30 · gear=Disp:MyTroop[我的部曲]
  - TextField `n16`  · data=text=9743----<autogen-end>---- · xy=-20,85 wh=132x29 · rel→n4
  - Component `n18`  · xy=76,21 wh=0x0
  - Button `btnDel`  · xy=50,0 wh=40x40 · gear=Disp:ifDel[是]  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=0,0 wh=40x40 · gear=Disp:button[up,over] · rel→btnDel
    - Image `n1`  · xy=0,0 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnDel
  - Image `n20`  · xy=59,59 wh=26x26 · gear=Disp:ShowOnline[显示]
  - Image `n21`  · xy=59,59 wh=26x26 · gear=Disp:online[是],Disp2:ShowOnline
- TextField `txtName`  · data=text=1180----<autogen-end>---- · xy=261,28 wh=136x32 · rel→PlayerFace
- TextField `txtAllyName`  · xy=456,28 wh=136x32
- TextField `txtActNum`  · xy=718,28 wh=92x32
- Image `n61`  · xy=55,15 wh=56x57
- Graph `effPointBg`  · xy=83,45 wh=0x0
- Image `n58`  · xy=54,15 wh=56x56 · gear=Disp:RankIcon[第一名]
- Image `n60`  · xy=54,14 wh=56x56 · gear=Disp:RankIcon[第二名]
- Image `n59`  · xy=55,14 wh=56x56 · gear=Disp:RankIcon[第三名]
- TextField `txtRank`  · data=text=3792----gearText=1,2-text_3793|text_3794-text_3792----<… · text=1 · xy=75,27 wh=14x34 · gear=Disp:RankIcon[第一名,第二名,第三名],Text:RankIcon
- TextField `txtMoreRank`  · data=text=3795----<autogen-end>---- · xy=73,23 wh=19x42 · gear=Disp:RankIcon[第四名+] · rel→
- Graph `effPoint`  · xy=83,45 wh=0x0

---

## ComSubParent  `fluaf`

*(no children)*

---

## en/ButtonActTab  `f7u5l3l`

ctrl: `button`[up,down] `preshow`[不显示,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n8`  · icon=ozq8e26eeh2un · xy=9,8 wh=228x68 · gear=Look:button
- Graph `imgBlackLine`  · xy=9,8 wh=228x68
- Image `n10`  · xy=9,8 wh=228x68 · gear=Disp:button[up]
- Image `n9`  · xy=65,8 wh=172x68 · gear=Disp:button[down]
- TextField `title`  · data=text=10531----<autogen-end>---- · xy=86,27 wh=104x29 · gear=Color:button · rel→
- Graph `effAct`  · xy=121,45 wh=0x0 · gear=Disp:button[down]
- Component `comRedPoint`  · xy=235,11 wh=0x0
- Image `n13`  · xy=9,56 wh=60x20 · gear=Disp:preshow[显示]
- TextField `txtPre`  · data=text=9237----<autogen-end>---- · xy=16,52 wh=40x26 · gear=Disp:preshow[显示]

---

## en/ButtonHeroName  `avxgl3o`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=7,3 wh=44x118 · rel→title
- TextField `title`  · data=text=12474----<autogen-end>---- · xy=12,8 wh=76x34

---

## Rank  `oufcd`

ctrl: `ActType`[主城等级,武将等级,竞技排行,资源地首占等级,采集数量,野怪攻打数量,个人战力] `ifHas`[有排行,无排行]
- Label `n0`  · title=查看排行 · xy=-186,-76 wh=1280x720  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→n0
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→n0
  - TextField `title`  · text=查看排行 · xy=607,82 wh=64x42 · rel→n0
  - Button `close`  · xy=1030,68 wh=68x68 · rel→n0  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→n0  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→n0
- Component `comListRank`  · xy=17,104 wh=876x438  · ctrl: `ifHas`[有排行,无排行]
  - List `listRankInfo`  → item: `ui://upxsnnoxv248l2w`  · xy=0,0 wh=876x438 · gear=Disp:ifHas[有排行] · rel→comListRank
  - Graph `n2`  · xy=0,0 wh=882x470
- Button `n5`  · data=title=2781----<autogen-end>---- · title=排行 · xy=16,62 wh=160x32 · grp=groupTtl  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=160x36 · gear=Disp:bg[有底] · rel→n5
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=排行 · xy=19,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Button `n6`  · data=title=5855----<autogen-end>---- · title=个人信息 · xy=176,62 wh=236x32 · grp=groupTtl  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=236x36 · gear=Disp:bg[有底] · rel→n6
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=个人信息 · xy=57,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Button `n7`  · data=title=1050----<autogen-end>---- · title=联盟 · xy=412,62 wh=244x32 · grp=groupTtl  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=244x36 · gear=Disp:bg[有底] · rel→n7
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=联盟 · xy=61,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Button `n4`  · data=title=3425----gearText=0,1,2,3,4,5-text_12722|text_3425|text… · title=君主殿等级 · xy=656,62 wh=236x32 · grp=groupTtl · gear=Text:ActType  · ctrl: `button`[up,down] `txt`[有文字,无文字] `bg`[无底,有底]
  - Image `bg_list_title`  · xy=0,18 wh=236x36 · gear=Disp:bg[有底] · rel→n4
  - TextField `title`  · data=text=1306----<autogen-end>---- · text=君主殿等级 · xy=57,3 wh=122x29 · gear=Disp:txt[有文字] · rel→bg_list_title
- Group `groupTtl`  · xy=16,62 wh=876x32 · rel→
- Component `ComNone`  · xy=297,126 wh=316x290 · gear=Disp:ifHas[无排行] · rel→txtTip  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→ComNone
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→ComNone
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→ComNone
  - Image `n10`  · xy=158,145 wh=388x388 · rel→ComNone
- Image `n13`  · xy=355,314 wh=196x38 · gear=Disp:ifHas[无排行] · rel→txtTip
- TextField `txtTip`  · data=text=6288----<autogen-end>---- · xy=403,316 wh=100x34 · gear=Disp:ifHas[无排行] · rel→

---

## th/ButtonActTab  `p5ull3t`

ctrl: `button`[up,down] `preshow`[不显示,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n8`  · icon=ozq8e26eeh2un · xy=9,8 wh=228x68 · gear=Look:button
- Graph `imgBlackLine`  · xy=9,8 wh=228x68
- Image `n10`  · xy=9,8 wh=228x68 · gear=Disp:button[up]
- Image `n9`  · xy=65,8 wh=172x68 · gear=Disp:button[down]
- TextField `title`  · data=text=10531----<autogen-end>---- · xy=86,27 wh=104x29 · gear=Color:button · rel→
- Graph `effAct`  · xy=121,45 wh=0x0 · gear=Disp:button[down]
- Component `comRedPoint`  · xy=235,11 wh=0x0
- Image `n13`  · xy=9,56 wh=60x20 · gear=Disp:preshow[显示]
- TextField `txtPre`  · data=text=9237----<autogen-end>---- · xy=16,52 wh=40x26 · gear=Disp:preshow[显示]

---

## th/ButtonHeroName  `p5ull3u`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=7,3 wh=44x118 · rel→title
- TextField `title`  · data=text=12474----<autogen-end>---- · xy=12,8 wh=76x34

---

## vi/ButtonActTab  `avxgl3p`

ctrl: `button`[up,down] `preshow`[不显示,显示] `area`[cn,zh,vi,th,en,kr,jp]
trans: `in`
- extGLoader `n8`  · icon=ozq8e26eeh2un · xy=9,8 wh=228x68 · gear=Look:button
- Graph `imgBlackLine`  · xy=9,8 wh=228x68
- Image `n10`  · xy=9,8 wh=228x68 · gear=Disp:button[up]
- Image `n9`  · xy=65,8 wh=172x68 · gear=Disp:button[down]
- TextField `title`  · data=text=10531----<autogen-end>---- · xy=82,15 wh=149x53 · gear=Color:button · rel→
- Graph `effAct`  · xy=121,45 wh=0x0 · gear=Disp:button[down]
- Component `comRedPoint`  · xy=235,11 wh=0x0
- Image `n13`  · xy=9,56 wh=60x20 · gear=Disp:preshow[显示]
- TextField `txtPre`  · data=text=9237----<autogen-end>---- · xy=16,52 wh=40x26 · gear=Disp:preshow[显示]

---

## vi/ButtonHeroName  `avxgl3q`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=8,1 wh=125x44 · rel→title
- TextField `title`  · data=text=12474----<autogen-end>---- · xy=19,6 wh=76x34

---

