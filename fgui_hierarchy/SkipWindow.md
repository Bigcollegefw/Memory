# SkipWindow  `mq30zms5`

## Assets

- **Atlas**: ``
- **Image**: `bg_list`, `bg_name`, `bg_name2`, `bg_num`, `btn_go`, `img_bbz`, `img_bycx`, `img_cq`, `img_daoju_di`, `img_dc`, `img_gmxt`, `img_hjj1`, `img_hsj`, `img_hxbx`, `img_jiantou`, `img_jzjz`, `img_jzxd`, `img_liangjiang`, `img_lmsd`, `img_mingjiang`, `img_mrrw`, `img_ncsd`, `img_neizheng`, `img_qingzhouzei`, `img_qtdl`, `img_sdyw`, `img_top`, `img_wjpy`, `img_wjzm`, `img_xsfj`, `img_yb`, `img_yb2`, `img_yjkj`, `img_yk`, `img_zlcc`, `img_zmsb`, `img_ztby`

---

## Button_jt  `12um64`

ctrl: `button`[up,down]
- Image `n1`  · xy=540,44 wh=13x21 · rel→

---

## Button_jt2  `gp4470`

ctrl: `button`[up,down]
- Image `n1`  · xy=0,0 wh=378x34 · rel→

---

## ComItemSyn  `rvqj6q`

ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
- Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
  - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
  - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
  - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
  - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
  - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
  - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
- Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
  - Image `n23`  · xy=0,0 wh=106x106
  - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
  - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
  - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
- Image `n9`  · xy=3,-1 wh=101x26
- Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
- Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
- TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=将符 · xy=54,11 wh=26x32 · gear=Text:Kind
- TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
- TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
- TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
- Group `n5`  · xy=21,145 wh=67x32 · rel→

---

## ComSkipWaySp  `rvqj6p`

ctrl: `type`[武将招募,图纸招募]
- extGLoader `bg`  · data=gearIcon=2,3-ui://mq30zms5nrw06z|ui://mq30zms5nrw06z----<aut… · icon=mq30zms5nrw06z · xy=0,0 wh=819x70 · gear=Icon:type
- Button `btnSkip`  · data=title=1088----<autogen-end>---- · title=前往 · xy=419,18 wh=378x34  · ctrl: `button`[up,down]
  - Image `n1`  · xy=0,0 wh=378x34 · rel→btnSkip
- TextField `txtWay`  · data=gearText=2,3-none|text_13084----<autogen-end>---- · text=[color=#e0b866]前往招募[/color]可获取… · xy=766,35 wh=224x32 · gear=Text:type

---

## SkipWay  `jmsf1`

ctrl: `type`[孺经,名将聚义招募,神机妙策招募,讨伐青州贼,剿灭黑山军,白波贼,每日任务,黄巾军,联盟商店,陈情,内城商店,打城,充值,每日礼包,月卡,武将招募,武将培养,招募士兵,建造建筑,研究科技,主线任务,焕新宝箱,占领城池,捐赠仙丹,首占城池,七日登陆,霸业初兴,杀敌扬威,征途霸业,功名系统,星石分解]
- extGLoader `bg`  · data=gearIcon=2,3,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28… · icon=mq30zms512um63 · xy=0,0 wh=605x84 · gear=Icon:type
- Button `btnSkip`  · data=title=1088----<autogen-end>---- · title=前往 · xy=31,-1 wh=576x88  · ctrl: `button`[up,down]
  - Image `n1`  · xy=540,44 wh=13x21 · rel→btnSkip
- TextField `txtWay`  · data=text=13490----gearText=0,2,3,12,13,14,15,16,18,19,20,21,22,2… · text=处理游历中的事务 · xy=356,25 wh=196x34 · gear=Text:type

---

## SkipWindow  `jmsf0`

ctrl: `type`[武将兵书,武将将符,武将技能经验,高级武将技能经验,科技加速,建筑加速,募兵加速,累充积分,体力,提升战力,洗练石,玄机,强化石,武将兵书残卷,联盟资源,仙丹,募杰令-主线卡池,船坞图纸,S4+军费,S4+兵种虎符,S6铁砂,陨铁]
- Label `Bg`  · data=title=1198----gearText=14,13,15,16,17,18,19,20,21,22,23,24,3… · title=获取兵书 · xy=-297,-144 wh=1280x720 · gear=Text:type · rel→  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→Bg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=获取兵书 · xy=639,172 wh=94x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=693,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- TextField `txtContent`  · data=text=7455----gearText=14,13,15,16,17,18,19,20,21,22,23,24,35… · text=招募获得后将自动解锁武将兵书。 · xy=42,65 wh=613x32 · gear=Text:type
- List `comWay`  → item: `ui://mq30zms5jmsf1`  · xy=44,100 wh=612x301 · rel→,txtContent

---

## SkipWindowSp  `rvqj6o`

ctrl: `type`[武将将符,专武图纸]
- Label `Bg`  · data=title=7716----gearText=13,24-text_7716|text_12554----<autoge… · title=获取将符 · xy=-185,-75 wh=1280x720 · gear=Text:type · rel→  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-124 wh=1620x600 · rel→Bg
  - Graph `EffBg`  · data=uiEffect=1200191 · xy=581,340 wh=0x0
  - Graph `maskBlockTouch`  · xy=185,75 wh=910x570 · rel→n7
  - Image `n7`  · xy=185,75 wh=910x570 · rel→Bg
  - TextField `title`  · text=获取将符 · xy=592,82 wh=94x42 · rel→Bg
  - Button `close`  · xy=1030,68 wh=68x68 · rel→Bg  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `btnWenhao`  · xy=205,77 wh=56x56 · gear=Disp:Detail[有] · rel→Bg  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→btnWenhao
  - Image `line`  · xy=202,121 wh=284x6 · rel→Bg
- Image `n69`  · xy=46,156 wh=819x204
- List `comWay`  → item: `ui://mq30zms5rvqj6p`  · xy=46,72 wh=819x70 · rel→
- Image `n45`  · xy=434,228 wh=81x65 · grp=groupHero
- TextField `n44`  · xy=44,115 wh=10x32 · grp=groupHero
- TextField `n46`  · xy=474,274 wh=39x32 · grp=groupHero
- Image `n55`  · xy=48,158 wh=50x201 · grp=groupHero
- TextField `txtItemName`  · data=text=12550----<autogen-end>---- · xy=73,262 wh=27x142 · grp=groupHero
- Component `comHItem1`  · xy=256,170 wh=108x176 · grp=groupHero  · ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
  - Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
    - Image `n23`  · xy=0,0 wh=106x106
    - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
  - Image `n9`  · xy=3,-1 wh=101x26
  - Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
  - Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
  - TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=将符碎片 · xy=54,11 wh=26x32 · gear=Text:Kind
  - TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
  - TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
  - TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
  - Group `n5`  · xy=21,145 wh=67x32 · rel→comHItem1
- Component `comHTarget`  · xy=585,170 wh=108x176 · grp=groupHero  · ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
  - Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
    - Image `n23`  · xy=0,0 wh=106x106
    - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
  - Image `n9`  · xy=3,-1 wh=101x26
  - Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
  - Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
  - TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=将符 · xy=54,11 wh=26x32 · gear=Text:Kind
  - TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
  - TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
  - TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
  - Group `n5`  · xy=21,145 wh=67x32 · rel→comHTarget
- Group `groupHero`  · xy=44,115 wh=649x244 · gear=Disp:type[武将将符]
- TextField `n40`  · xy=50,159 wh=10x32 · grp=groupWeapon
- Image `n59`  · xy=48,158 wh=50x201 · grp=groupWeapon
- TextField `txtWeaponName`  · data=text=12551----<autogen-end>---- · xy=73,180 wh=27x169 · grp=groupWeapon
- Image `n26`  · xy=309,228 wh=81x65 · grp=groupWeapon
- TextField `n27`  · xy=599,274 wh=39x32 · grp=groupWeapon
- Image `n28`  · xy=562,226 wh=81x65 · grp=groupWeapon
- Component `comWItem1`  · xy=169,170 wh=108x176 · grp=groupWeapon  · ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
  - Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
    - Image `n23`  · xy=0,0 wh=106x106
    - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
  - Image `n9`  · xy=3,-1 wh=101x26
  - Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
  - Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
  - TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=画稿碎片 · xy=54,11 wh=0x26 · gear=Text:Kind
  - TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
  - TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
  - TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
  - Group `n5`  · xy=21,145 wh=67x32 · rel→comWItem1
- Component `comWItem2`  · xy=421,170 wh=108x176 · grp=groupWeapon  · ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
  - Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
    - Image `n23`  · xy=0,0 wh=106x106
    - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
  - Image `n9`  · xy=3,-1 wh=101x26
  - Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
  - Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
  - TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=画稿 · xy=54,11 wh=0x26 · gear=Text:Kind
  - TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
  - TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
  - TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
  - Group `n5`  · xy=21,145 wh=67x32 · rel→comWItem2
- Component `comWTarget`  · xy=682,170 wh=108x176 · grp=groupWeapon  · ctrl: `Kind`[将符,将符碎片,图纸,画稿,画稿碎片] `Change`[不变,增加,减少,增加且减少]
  - Component `comHeroProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[将符,将符碎片]  · ctrl: `type`[将符,将章,将符碎片] `empty`[武将已确定,武将未确定] `exceed`[未溢出,溢出] `showNum`[隐藏,显示] `Seek`[否,是] `showBg`[不隐藏底,隐藏底] `Grade`[紫阶,橙阶]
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
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comHeroProp
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Image `imgSeek`  · data=src=ui/seasontrends/txt_qxcg.png----<autogen-end>---- · xy=56,-12 wh=70x74 · gear=Disp:Seek[是]
    - Image `n30`  · xy=32,19 wh=60x56 · grp=n31 · gear=Disp:Grade[紫阶]
    - Image `n16`  · xy=30,18 wh=60x56 · grp=n31 · gear=Disp:Grade[橙阶]
    - Group `n31`  · xy=30,18 wh=62x57 · gear=Disp:type[将符],Disp2:empty
  - Component `comWeaponProp`  · xy=1,32 wh=106x106 · gear=Disp:Kind[图纸,画稿,画稿碎片]  · ctrl: `showNum`[隐藏,显示]
    - Image `n23`  · xy=0,0 wh=106x106
    - extGLoader `iconWeapon`  · xy=0,0 wh=106x106
    - TextField `txtNum`  · text=160/200 · xy=12,71 wh=91x36 · gear=Disp:showNum[显示]
    - Graph `effNode`  · xy=53,53 wh=0x0 · rel→comWeaponProp
  - Image `n9`  · xy=3,-1 wh=101x26
  - Image `n11`  · xy=54,145 wh=86x33 · gear=Disp:Change[增加且减少] · rel→n5
  - Image `n8`  · xy=-7,145 wh=123x33 · gear=Disp:Change[不变,增加,减少]
  - TextField `n1`  · data=text=11198----gearText=0,2,3,4-text_9627|text_11194|text_111… · text=图纸 · xy=54,11 wh=48x32 · gear=Text:Kind
  - TextField `txtCntCur`  · data=text=3791----<autogen-end>---- · xy=29,161 wh=15x32 · grp=n5
  - TextField `txtCntChangeAdd`  · text=(+10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[增加,增加且减少]
  - TextField `txtCntChangeSub`  · text=(-10) · xy=88,161 wh=53x32 · grp=n5 · gear=Disp:Change[减少,增加且减少]
  - Group `n5`  · xy=21,145 wh=67x32 · rel→comWTarget
- TextField `n67`  · xy=347,274 wh=39x32 · grp=groupWeapon
- Group `groupWeapon`  · xy=48,158 wh=742x201 · gear=Disp:type[专武图纸]
- Graph `n8`  · xy=47,389 wh=388x40 · grp=groupInput
- TextField `n10`  · data=text=12552----<autogen-end>---- · xy=52,409 wh=144x29 · grp=groupInput
- Image `n9`  · xy=221,389 wh=214x40 · grp=groupInput
- TextField `txtTroopsNow`  · xy=278,394 wh=64x29 · grp=groupInput · rel→labelXiegang
- TextField `txtTroopsLimit`  · xy=350,408 wh=64x29 · grp=groupInput
- TextField `labelXiegang`  · data=text=3221----<autogen-end>---- · xy=346,409 wh=12x29 · grp=groupInput
- RichTextField `textboxNum`  · xy=278,394 wh=64x29 · grp=groupInput · rel→labelXiegang
- Button `n11`  · xy=226,393 wh=198x33 · grp=groupInput · rel→labelXiegang  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=16,6 wh=16x20 · gear=Disp:button[] · rel→n11
- Group `groupInput`  · xy=47,389 wh=388x40
- Button `btnSub`  · xy=480,409 wh=62x62 · grp=groupAddTroop  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=8,8 wh=46x46 · gear=Disp:button[] · rel→btnSub
- Slider `ProgressBarNum`  · xy=522,405 wh=278x8 · grp=groupAddTroop
  - Image `Bg`  · xy=0,0 wh=278x8 · rel→ProgressBarNum
  - Image `bar`  · xy=0,0 wh=278x8 · rel→ProgressBarNum
  - Button `grip`  · xy=259,-29 wh=38x68 · rel→bar  · ctrl: `button`[up,down]
    - Image `n0`  · xy=8,14 wh=21x39 · gear=Disp:button[] · rel→grip
- Button `btnAdd`  · xy=869,407 wh=58x58 · grp=groupAddTroop  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=6,6 wh=46x46 · gear=Disp:button[] · rel→btnAdd
  - Component `comRedPoint`  · xy=44,12 wh=0x0 · rel→btnAdd
- Group `groupAddTroop`  · xy=449,378 wh=420x62
- Button `btnConfirm`  · title=一键合成 · xy=206,459 wh=498x68  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=498x68 · gear=Disp:Button[disable] · rel→btnConfirm
  - Image `btn_yellow_00`  · xy=0,0 wh=498x68 · gear=Disp:Button[up,down] · rel→btnConfirm
  - TextField `title`  · text=一键合成 · xy=249,34 wh=468x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=485,12 wh=0x0 · rel→btnConfirm

---

## vi/SkipWay  `tck87b`

ctrl: `type`[孺经,名将聚义招募,神机妙策招募,讨伐青州贼,剿灭黑山军,白波贼,每日任务,黄巾军,联盟商店,陈情,内城商店,打城,充值,每日礼包,月卡,武将招募,武将培养,招募士兵,建造建筑,研究科技,主线任务,焕新宝箱,占领城池,捐赠仙丹,首占城池,七日登陆,霸业初兴,杀敌扬威,征途霸业,功名系统,星石分解]
- extGLoader `bg`  · data=gearIcon=2,3,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28… · icon=mq30zms512um63 · xy=0,0 wh=605x84 · gear=Icon:type
- Button `btnSkip`  · data=title=1088----<autogen-end>---- · title=前往 · xy=31,-1 wh=576x88  · ctrl: `button`[up,down]
  - Image `n1`  · xy=540,44 wh=13x21 · rel→btnSkip
- TextField `txtWay`  · data=text=13490----gearText=0,2,3,12,13,14,15,16,18,19,20,21,22,2… · text=abdakgjhdsakfdjsfabdakgabdakgj… · xy=287,24 wh=265x34 · gear=Text:type · rel→

---

## vi/SkipWindow  `tck87a`

ctrl: `type`[武将兵书,武将将符,武将技能经验,高级武将技能经验,科技加速,建筑加速,募兵加速,累充积分,体力,提升战力,洗练石,玄机,强化石,武将兵书残卷,联盟资源,仙丹,募杰令-主线卡池,船坞图纸,S4+军费,S4+兵种虎符,S6铁砂,陨铁]
- Label `Bg`  · data=title=1198----gearText=14,13,15,16,17,18,19,20,21,22,23,24,3… · title=获取兵书 · xy=-297,-144 wh=1280x720 · gear=Text:type · rel→  · ctrl: `Detail`[无,有]
  - Image `bg1`  · xy=-170,-122 wh=1620x600 · rel→Bg
  - Graph `maskBlockTouch`  · xy=296,145 wh=688x430 · rel→n7
  - Image `n7`  · xy=296,145 wh=688x430
  - TextField `title`  · text=获取兵书 · xy=639,172 wh=94x42
  - Button `close`  · xy=919,139 wh=68x68  · ctrl: `button`[up,down] `bg`[无,有]
    - Image `bgBtn`  · xy=12,12 wh=44x44 · gear=Disp:bg[有]
    - Image `btnClose`  · xy=14,16 wh=40x36 · rel→close
  - Button `n12`  · xy=693,-6 wh=56x56 · gear=Disp:Detail[有] · rel→title  · ctrl: `button`[up,down]
    - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n12
- TextField `txtContent`  · data=text=7455----gearText=14,13,15,16,17,18,19,20,21,22,23,24,35… · text=招募获得后将自动解锁武将兵书。 · xy=42,65 wh=613x32 · gear=Text:type
- List `comWay`  → item: `ui://mq30zms5jmsf1`  · xy=44,100 wh=612x301 · rel→,txtContent

---

