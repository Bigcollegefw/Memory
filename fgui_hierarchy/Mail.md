# Mail  `2720q6fd`

## Assets

- **Atlas**: ``
- **Image**: `bg_01`, `bg_02`, `bg_05`, `bg_tip_zd`, `bg_yj`, `btn_bianji`, `btn_chehui`, `btn_fy`, `btn_fy0`, `btn_jz`, `btn_xiexin`, `btn_yeqian`, `btn_zhiding`, `btn_zhiding02`, `icon_jiasuqi`, `icon_mail_lianmeng`, `icon_mail_libao`, `icon_mail_shijian`, `icon_mail_xitong`, `icon_shanchu`, `icon_tiaozhuan`, `icon_xiexing`, `icon_yidu`, `icon_yingzhai`, `icon_zhucheng`, `img_fs1`, `img_jg1`, `img_qw1`, `img_xin`, `img_zb1`, `line01`, `main_icon_zuobiao`, `tab_mail_xinxi1`, `tab_mail_xinxidi`, `tab_mail_xuanzhong`

---

## Button_bianji  `vn8f1w`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=24,24 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→

---

## Button_chehui  `rql725`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=4,4 wh=40x40 · rel→

---

## Button_zhiding  `vn8f20`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→

---

## ButtonCommon_Special_03  `upps1n`

ctrl: `button`[up,down,disable]
- Image `n0`  · xy=0,0 wh=80x38 · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=26,4 wh=48x29 · rel→
- Image `n2`  · xy=12,8 wh=20x20 · rel→

---

## ButtonCommon_Special_duqu  `gyulu`

ctrl: `Button`[up,down,disable]
- Image `n0`  · xy=0,0 wh=80x38 · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=26,4 wh=44x29 · rel→
- Image `n2`  · xy=10,8 wh=22x22 · rel→

---

## Buttontab  `qt5c12`

ctrl: `button`[up,down]
- Image `n1`  · xy=0,0 wh=123x44 · gear=Disp:button[down,3] · rel→
- Image `n3`  · xy=0,0 wh=123x44 · gear=Disp:button[down] · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=0,0 wh=123x44 · gear=Color:button · rel→

---

## ButtonTab_com_01  `k71p1u`

ctrl: `button`[up,down]
trans: `in`
- Image `n8`  · xy=0,0 wh=180x60 · gear=Disp:button[up]
- Image `n2`  · xy=0,0 wh=180x60 · gear=Disp:button[down,3]
- Graph `effPoint1`  · data=uiEffect=12121 · xy=90,30 wh=0x0 · gear=Disp:button[down] · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=64,13 wh=52x34 · gear=Color:button · rel→n8
- Component `comRedPoint`  · xy=173,4 wh=0x0 · rel→

---

## Buttontiaozhuan  `skwe2e`

ctrl: `button`[up,down]
- TextField `title`  · text=点击跳转 · xy=0,0 wh=92x32 · rel→
- Graph `n3`  · xy=2,28 wh=112x2
- Image `n0`  · xy=94,9 wh=19x16 · gear=Disp:button[up,2]
- Image `n1`  · xy=94,9 wh=19x16 · gear=Disp:button[down,3]

---

## ButtonWrite  `qt5cz`

ctrl: `Button`[up,down,disable]
- Image `n0`  · xy=0,0 wh=86x38 · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=26,0 wh=50x38 · rel→
- Image `n2`  · xy=12,9 wh=22x22
- Image `n3`  · xy=10,13 wh=19x12 · rel→

---

## ButtonWrite2  `u6p91t`

ctrl: `button`[up,down,over,selectedOver]
- Image `n3`  · xy=0,0 wh=120x36
- TextField `n4`  · data=text=8726----<autogen-end>---- · xy=77,18 wh=48x32
- Image `n5`  · xy=32,19 wh=27x17

---

## ComMailDetail  `8rnd6`

ctrl: `Format`[普通文字,图文模板] `item`[无,有,合并,仅有按钮] `state`[未领取,已领取,立即前往,攻城排行] `MailType`[系统,联盟,法令,联盟分组] `collect`[未收藏,已收藏] `coordinate`[无,有] `Button`[无按钮,披沙沥金,前往查看,更新维护] `MailFrom`[隐藏,显示] `SetTopAuth`[无权限,有权限] `SetTop`[未置顶,已置顶] `sea`[否,是]
- Graph `n26`  · xy=-1,0 wh=876x572 · rel→
- extGLoader `n29`  · data=gearIcon=2,43-ui://2720q6fds07nv|ui://2720q6fdvn8f1v----<aut… · icon=2720q6fds07nw · xy=-1,0 wh=876x90 · gear=Icon:MailType
- Image `n36`  · xy=4,2 wh=88x84
- TextField `txtTitle`  · xy=84,13 wh=164x32
- TextField `txtDate`  · xy=86,46 wh=188x29
- TextField `n25`  · xy=692,14 wh=156x29 · gear=Disp:collect[未收藏],Disp2:MailType · rel→txtTitle
- Graph `clickBg`  · xy=308,58 wh=198x117 · grp=Coordinate · rel→
- TextField `txtCoordinate`  · xy=295,44 wh=133x33 · grp=Coordinate
- Group `Coordinate`  · xy=295,44 wh=211x131 · gear=Disp:coordinate[有]
- TextField `txtFrom`  · data=text=8807----<autogen-end>---- · xy=290,45 wh=84x29 · grp=groupFrom · rel→txtDate
- TextField `txtName`  · text=玩家名字23 · xy=376,45 wh=104x29 · grp=groupFrom · rel→txtFrom
- TextField `txtOffice`  · data=text=8808----<autogen-end>---- · xy=506,45 wh=64x29 · grp=groupFrom · rel→txtName
- TextField `txtOfficeName`  · data=text=12784----<autogen-end>---- · xy=571,45 wh=84x29 · grp=groupFrom · rel→txtOffice
- Group `groupFrom`  · xy=290,45 wh=365x29 · gear=Disp:MailType[联盟,法令,联盟分组],Disp2:MailFrom
- Button `BtnCollect`  · xy=753,36 wh=50x50 · grp=n42 · gear=Disp:state[未领取,已领取],Disp2:MailType  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=4,4 wh=40x40 · gear=Disp:button[up,over] · rel→BtnCollect
  - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→BtnCollect
- Button `BtnDelete`  · xy=803,36 wh=50x50 · grp=n42 · gear=Disp:collect[未收藏],Disp2:MailType  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=5,5 wh=40x40 · gear=Disp:button[up,over] · rel→BtnDelete
  - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver]
- Button `BtnFb`  · icon=hz0pqm7neet0ipkfso · xy=903,40 wh=44x44 · grp=n54  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=40x40 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→BtnFb
  - Graph `n5`  · xy=9,8 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=7,3 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Button `BtnDc`  · icon=hz0pqm7neet0ipkfso · xy=853,40 wh=44x44 · grp=n54  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
  - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=40x40 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→BtnDc
  - Graph `n5`  · xy=9,8 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
  - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=7,3 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
  - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
  - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
  - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
- Group `n54`  · xy=853,40 wh=94x44 · grp=n42 · gear=Disp:sea[是]
- Group `n42`  · xy=753,36 wh=100x50 · rel→
- List `ListText`  · xy=13,107 wh=850x424 · gear=Size:item · rel→
- Image `n40`  · xy=4,97 wh=877x388 · gear=Disp:item[合并] · rel→
- List `listMerge`  → item: `ui://2720q6fdg05w1p`  · xy=17,165 wh=850x281 · gear=Disp:item[合并] · rel→
- Button `n8`  · data=title=2737----gearText=1,2,4-text_2737|text_2001|text_8704-t… · title=领取 · xy=700,494 wh=144x48 · gear=Disp:item[有,合并,仅有按钮],Look:state,Text:state · rel→  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
  - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
  - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
  - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→n8
  - Graph `effGet`  · xy=72,24 wh=1x1
  - TextField `title`  · text=领取 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→n8
  - Component `comRedPoint`  · xy=142,3 wh=0x0
- TextField `n4`  · data=text=2734----<autogen-end>---- · xy=21,412 wh=113x36 · grp=Item · gear=Disp:item[有]
- List `n6`  · xy=21,456 wh=720x106 · grp=Item · gear=Disp:item[有],Look:state
- Image `n24`  · xy=21,447 wh=838x2 · grp=Item
- Group `Item`  · xy=21,412 wh=838x150 · gear=Disp:item[有,合并] · rel→
- extGLoader `iconType`  · data=gearIcon=1,2-ui://2720q6fdb5bta|ui://2720q6fdb5bt8----<autog… · icon=2720q6fdb5bta · xy=21,27 wh=38x38 · gear=Icon:MailType
- Button `btn`  · title=前往兑换 · xy=168,481 wh=542x68 · gear=Disp:Button[披沙沥金] · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=542x68 · gear=Disp:Button[disable] · rel→btn
  - Image `btn_yellow_00`  · xy=0,0 wh=542x68 · gear=Disp:Button[up,down] · rel→btn
  - TextField `title`  · text=前往兑换 · xy=271,34 wh=512x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=529,12 wh=0x0 · rel→btn
- Button `btnCheck`  · data=title=6050----<autogen-end>---- · title=前往查看 · xy=631,481 wh=238x68 · gear=Disp:Button[前往查看] · rel→  · ctrl: `Button`[up,down,disable]
  - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnCheck
  - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnCheck
  - TextField `title`  · text=前往查看 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
  - Graph `graphEff`  · xy=112,33 wh=0x0
  - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnCheck
- Button `btnSetTop`  · data=title=6392----<autogen-end>---- · title=设为置顶 · xy=696,37 wh=50x50 · grp=n45 · gear=Disp:SetTop[未置顶]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnSetTop
  - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnSetTop
- Button `btnCancelTop`  · data=title=5609----<autogen-end>---- · title=取消置顶 · xy=696,37 wh=50x50 · grp=n45 · gear=Disp:SetTop[已置顶]  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnCancelTop
  - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnCancelTop
- Button `btnEdit`  · data=title=1113----<autogen-end>---- · title=编辑 · xy=750,37 wh=50x50 · grp=n45  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnEdit
  - Image `n1`  · xy=24,24 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnEdit
- Button `BtnReturn`  · xy=804,37 wh=50x50 · grp=n45  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n0`  · xy=4,4 wh=40x40 · rel→BtnReturn
- Group `n45`  · xy=696,37 wh=158x50 · gear=Disp:SetTopAuth[有权限],Disp2:MailType
- Button `n49`  · data=title=13460----<autogen-end>---- · title=点击跳转 · xy=240,199 wh=116x34 · grp=n51  · ctrl: `button`[up,down]
  - TextField `title`  · text=点击跳转 · xy=0,0 wh=91x34 · rel→n49
  - Graph `n3`  · xy=2,28 wh=112x2
  - Image `n0`  · xy=94,9 wh=19x16 · gear=Disp:button[up,2]
  - Image `n1`  · xy=94,9 wh=19x16 · gear=Disp:button[down,3]
- TextField `n50`  · data=text=13459----<autogen-end>---- · xy=13,202 wh=224x29 · grp=n51
- Group `n51`  · xy=13,199 wh=343x34 · gear=Disp:Button[更新维护] · rel→

---

## ComMailList  `dm4ao`

- Graph `n1`  · xy=0,0 wh=310x455 · rel→
- List `n0`  · xy=0,0 wh=310x455 · rel→

---

## ComMailMerge  `g05w1p`

ctrl: `receive`[未领取,已领取]
- Graph `n4`  · xy=0,0 wh=850x80
- TextField `txtDate`  · xy=150,25 wh=188x29
- List `n1`  · xy=-35,-13 wh=220x106
- Button `n8`  · data=title=2737----gearText=0-text_2864-text_2737----<autogen-end… · title=领取 · xy=696,21 wh=116x38 · gear=Look:receive,Text:receive  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=116x38 · gear=Look:Button · rel→n8
  - TextField `title`  · text=领取 · xy=58,18 wh=44x29 · rel→n8

---

## ComMailSummary  `8rnd5`

ctrl: `MailType`[系统,联盟,法令,分组] `Unread`[未选中未读,选中已读,未选中已读] `item`[无,有] `state`[未领取,已领取] `SetTop`[否,是]
trans: `t0`
- Image `bg`  · xy=0,0 wh=310x90 · grp=n5 · gear=Disp:Unread[未选中未读]
- Image `n12`  · xy=0,0 wh=310x90 · grp=n5 · gear=Disp:Unread[未选中已读],Look:Unread
- Image `imgSelect`  · xy=0,0 wh=310x90 · grp=n5 · gear=Disp:Unread[选中已读]
- Image `n16`  · xy=4,3 wh=88x84 · grp=n5
- TextField `txtTitle`  · xy=71,13 wh=137x32 · grp=n5 · gear=Color:Unread
- TextField `txtTime`  · xy=197,17 wh=105x29 · grp=n5 · gear=Color:Unread
- TextField `txtInfo`  · xy=71,46 wh=188x29 · grp=n5 · gear=Color:Unread
- extGLoader `iconType`  · data=gearIcon=1,2,6-ui://2720q6fdb5bta|ui://2720q6fdb5bt8|ui://27… · icon=2720q6fdb5bta · xy=23,30 wh=34x34 · grp=n5 · gear=Look:Unread,Color:Unread,Icon:MailType
- Image `n10`  · xy=280,71 wh=34x26 · grp=n5 · gear=Disp:item[有],Look:state
- Image `n14`  · xy=280,71 wh=34x26 · grp=n5 · gear=Disp:item[有],Look:state
- Graph `effPoint`  · xy=281,63 wh=2x0 · grp=n5
- Image `n18`  · xy=4,4 wh=51x21 · grp=n19
- TextField `n17`  · data=text=1272----<autogen-end>---- · xy=7,-1 wh=44x29 · grp=n19
- Group `n19`  · xy=4,-1 wh=51x29 · grp=n5 · gear=Disp:SetTop[是],Disp2:MailType
- Group `n5`  · xy=0,-1 wh=310x91

---

## ComPositionRec0  `tyhv18`

ctrl: `Personal`[地基,营寨,连营,其他收藏] `Union`[坐标,进攻,防守,前往] `Type`[个人,联盟]
- Image `n23`  · xy=0,0 wh=305x63 · rel→
- TextField `txtPositionState`  · xy=117,29 wh=105x29
- TextField `txtPositionPoint`  · data=text=6289----<autogen-end>---- · xy=73,31 wh=55x29
- extGLoader `imgIconPersonal`  · data=gearIcon=0,1,2,3-ui://2720q6fdtyhv1c|ui://2720q6fdtyhv1b|ui:… · icon=2720q6fdtyhv1c · xy=43,29 wh=60x60 · gear=Disp:Type[个人],Icon:Personal
- extGLoader `iconUnion`  · data=gearIcon=0,1,2,3-ui://2720q6fdtyhv1h|ui://2720q6fdtyhv1f|ui:… · icon=2720q6fdtyhv1h · xy=41,30 wh=48x48 · gear=Disp:Type[联盟],Icon:Union
- TextField `txtName`  · data=text=1041----<autogen-end>---- · xy=75,17 wh=124x29
- Graph `ClickArea`  · xy=0,0 wh=305x63 · rel→

---

## ComText  `jutte`

- RichTextField `n0`  · data=text=11491----<autogen-end>---- · xy=0,0 wh=850x32

---

## ComTip  `pdweh`

- Image `n3`  · xy=37,0 wh=12x16
- Image `n2`  · xy=-211,-33 wh=258x34 · rel→n1
- TextField `n1`  · data=text=6101----<autogen-end>---- · xy=-204,-31 wh=244x29

---

## Comtrans  `njo02i`

ctrl: `state`[未翻译,已翻译]
- Image `n419`  · xy=0,0 wh=120x36
- Image `n417`  · xy=31,20 wh=22x18 · gear=Disp:state[未翻译] · rel→
- Image `n418`  · xy=31,20 wh=22x18 · gear=Disp:state[已翻译]
- TextField `n420`  · text=翻译 · xy=77,18 wh=0x26

---

## MailMain  `8rnd3`

ctrl: `MailSort`[系统,联盟,法令,收藏,联盟分组] `Empty`[有邮件,无邮件] `WriteMail`[隐藏,显示] `canGet`[,] `uniongroup`[有,无] `Trans`[隐藏,显示]
trans: `in`
- Image `imgBg`  · xy=-160,-120 wh=1600x960 · rel→
- Label `labelTitlePanel`  · data=title=3908----<autogen-end>---- · title=邮件 · xy=21,0 wh=1280x54 · rel→  · ctrl: `Question`[隐藏,显示] `Transparency`[建筑界面,非建筑界面,科技升级界面,募兵所界面,编队界面,悬赏界面] `showLeftPanel`[展示,隐藏,背包] `resources`[全资源,仅元宝,仅主界面元宝,仅资源,仅联盟资源,大卡池卷和元宝,小卡池卷和元宝,不显示,仅内政经验,武将装备-强化装备,据城守坚玩法,贡献商店,武将装备-打造专武,钱庄,新手卷和元宝,联盟科技,武将装备专武强化,屯田,心愿招募,特效抽取,主城外观抽取,大卡池专武卷和元宝,小卡池专武卷和元宝,武勋商店,福利商城,预备兵和粮草（征兵）,粮草(募兵所),武将装备-详情,建造烽火台（征工令）,建造地基,建造烽火台眼,礼赠月卡,赛季商店,图纸兑换,星石,精力相关,主线卡池和元宝,赛季卡池和元宝,S4+征兵,仅显示预备兵,福利商店每日礼包页面,bp兑换商店,战意技洗练,武勋商店（S5+）,步定乾坤活动,台湾限定商店1088,称谓评定-指挥,称谓评定-政务,cg皮肤抽取,战船部件改造,战船图纸洗练,士兵装备打造积分,星石抽取,钓鱼鱼饵,洗炼道具,跨服拍卖活动界面] `background`[长标题-全屏背景,短标题-透明背景] `accelerateType`[不显示,建筑加速,科技加速,征兵加速] `isShowCeShu`[否,是] `rechargeCost`[否,是] `Juntuan`[否,是] `showZizhong`[否,是]
  - Image `bg_01`  · xy=-151,0 wh=632x48 · gear=Disp:background[短标题-透明背景],Disp2:showLeftPanel · rel→labelTitlePanel
  - Image `bg_02`  · xy=-210,0 wh=1700x48 · gear=Disp:background[长标题-全屏背景] · rel→labelTitlePanel
  - Image `bgHw`  · xy=94,0 wh=112x48 · grp=leftPanel
  - RichTextField `title`  · text=邮件 · xy=122,6 wh=32x39 · grp=leftPanel
  - Button `btnWenhao`  · xy=178,-2 wh=81x56 · grp=leftPanel · gear=Disp:Question[显示] · rel→title  · ctrl: `button`[up,down]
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
- Button `btnUnionOrder`  · data=title=8622----<autogen-end>---- · title=法令 · xy=30,70 wh=220x60 · grp=n3  · ctrl: `button`[up,down] `season`[普通赛季,逐鹿赛季]
  - Image `n8`  · xy=0,0 wh=220x60 · gear=Disp:button[up]
  - Image `n2`  · xy=0,0 wh=220x60 · gear=Disp:button[down,3]
  - Graph `effPoint1`  · data=uiEffect=12121 · xy=110,30 wh=0x0 · gear=Disp:button[down] · rel→btnUnionOrder
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=法令 · xy=5,13 wh=207x34 · gear=Color:button · rel→n8
  - Component `comRedPoint`  · xy=212,4 wh=0x0 · rel→btnUnionOrder
  - Image `n11`  · xy=163,-1 wh=62x24 · grp=groupZhulu · rel→n10
  - TextField `n10`  · text=逐鹿 · xy=172,-5 wh=44x29 · grp=groupZhulu
  - Group `groupZhulu`  · xy=163,-5 wh=62x29 · gear=Disp:season[逐鹿赛季]
- Button `n6`  · data=title=1050----<autogen-end>---- · title=联盟 · xy=262,70 wh=220x60 · grp=n3  · ctrl: `button`[up,down] `season`[普通赛季,逐鹿赛季]
  - Image `n8`  · xy=0,0 wh=220x60 · gear=Disp:button[up]
  - Image `n2`  · xy=0,0 wh=220x60 · gear=Disp:button[down,3]
  - Graph `effPoint1`  · data=uiEffect=12121 · xy=110,30 wh=0x0 · gear=Disp:button[down] · rel→n6
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=联盟 · xy=5,13 wh=207x34 · gear=Color:button · rel→n8
  - Component `comRedPoint`  · xy=212,4 wh=0x0 · rel→n6
  - Image `n11`  · xy=163,-1 wh=62x24 · grp=groupZhulu · rel→n10
  - TextField `n10`  · text=逐鹿 · xy=172,-5 wh=44x29 · grp=groupZhulu
  - Group `groupZhulu`  · xy=163,-5 wh=62x29 · gear=Disp:season[逐鹿赛季]
- Button `btnUnionGroup`  · data=title=4156----<autogen-end>---- · title=分组 · xy=494,70 wh=220x60 · grp=n3 · gear=Disp:uniongroup[有]  · ctrl: `button`[up,down] `season`[普通赛季,逐鹿赛季]
  - Image `n8`  · xy=0,0 wh=220x60 · gear=Disp:button[up]
  - Image `n2`  · xy=0,0 wh=220x60 · gear=Disp:button[down,3]
  - Graph `effPoint1`  · data=uiEffect=12121 · xy=110,30 wh=0x0 · gear=Disp:button[down] · rel→btnUnionGroup
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=分组 · xy=5,13 wh=207x34 · gear=Color:button · rel→n8
  - Component `comRedPoint`  · xy=212,4 wh=0x0 · rel→btnUnionGroup
  - Image `n11`  · xy=163,-1 wh=62x24 · grp=groupZhulu · rel→n10
  - TextField `n10`  · text=逐鹿 · xy=172,-5 wh=44x29 · grp=groupZhulu
  - Group `groupZhulu`  · xy=163,-5 wh=62x29 · gear=Disp:season[逐鹿赛季]
- Button `n5`  · data=title=1739----<autogen-end>---- · title=系统 · xy=726,70 wh=220x60 · grp=n3  · ctrl: `button`[up,down] `season`[普通赛季,逐鹿赛季]
  - Image `n8`  · xy=0,0 wh=220x60 · gear=Disp:button[up]
  - Image `n2`  · xy=0,0 wh=220x60 · gear=Disp:button[down,3]
  - Graph `effPoint1`  · data=uiEffect=12121 · xy=110,30 wh=0x0 · gear=Disp:button[down] · rel→n5
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=系统 · xy=5,16 wh=207x28 · gear=Color:button · rel→n8
  - Component `comRedPoint`  · xy=212,4 wh=0x0 · rel→n5
  - Image `n11`  · xy=163,-1 wh=62x24 · grp=groupZhulu · rel→n10
  - TextField `n10`  · text=逐鹿 · xy=172,-5 wh=44x29 · grp=groupZhulu
  - Group `groupZhulu`  · xy=163,-5 wh=62x29 · gear=Disp:season[逐鹿赛季]
- Button `n7`  · data=title=5301----<autogen-end>---- · title=收藏 · xy=958,70 wh=220x60 · grp=n3  · ctrl: `button`[up,down] `season`[普通赛季,逐鹿赛季]
  - Image `n8`  · xy=0,0 wh=220x60 · gear=Disp:button[up]
  - Image `n2`  · xy=0,0 wh=220x60 · gear=Disp:button[down,3]
  - Graph `effPoint1`  · data=uiEffect=12121 · xy=110,30 wh=0x0 · gear=Disp:button[down] · rel→n7
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=收藏 · xy=5,13 wh=207x34 · gear=Color:button · rel→n8
  - Component `comRedPoint`  · xy=212,4 wh=0x0 · rel→n7
  - Image `n11`  · xy=163,-1 wh=62x24 · grp=groupZhulu · rel→n10
  - TextField `n10`  · text=逐鹿 · xy=172,-5 wh=44x29 · grp=groupZhulu
  - Group `groupZhulu`  · xy=163,-5 wh=62x29 · gear=Disp:season[逐鹿赛季]
- Group `n3`  · xy=30,70 wh=1148x60 · rel→,comMailList
- Component `n53`  · xy=482,225 wh=316x290 · grp=right2  · ctrl: `bg`[白底,黑底]
  - Image `bg`  · xy=155,143 wh=200x184 · gear=Disp:bg[白底] · rel→n53
  - Image `n7`  · xy=158,145 wh=388x388 · gear=Color:bg · rel→n53
  - Image `n6`  · xy=158,145 wh=210x210 · gear=Color:bg · rel→n53
  - Image `n10`  · xy=158,145 wh=388x388 · rel→n53
- Image `n48`  · xy=544,439 wh=183x38 · grp=right2 · rel→n14
- TextField `n14`  · data=text=6104----<autogen-end>---- · xy=594,442 wh=92x32 · grp=right2 · rel→n53
- Group `right2`  · xy=482,225 wh=316x290 · gear=Disp:Empty[无邮件] · rel→
- Component `comMailList`  · xy=30,142 wh=310x440 · gear=Disp:Empty[有邮件] · rel→
  - Graph `n1`  · xy=0,0 wh=310x440 · rel→comMailList
  - List `n0`  · xy=0,0 wh=310x440 · rel→comMailList
- Component `n22`  · xy=374,141 wh=876x575 · gear=Disp:Empty[有邮件] · rel→  · ctrl: `Format`[普通文字,图文模板] `item`[无,有,合并,仅有按钮] `state`[未领取,已领取,立即前往,攻城排行] `MailType`[系统,联盟,法令,联盟分组] `collect`[未收藏,已收藏] `coordinate`[无,有] `Button`[无按钮,披沙沥金,前往查看,更新维护] `MailFrom`[隐藏,显示] `SetTopAuth`[无权限,有权限] `SetTop`[未置顶,已置顶] `sea`[否,是]
  - Graph `n26`  · xy=-1,0 wh=876x572 · rel→n22
  - extGLoader `n29`  · data=gearIcon=2,43-ui://2720q6fds07nv|ui://2720q6fdvn8f1v----<aut… · icon=2720q6fds07nw · xy=-1,0 wh=876x90 · gear=Icon:MailType
  - Image `n36`  · xy=4,2 wh=88x84
  - TextField `txtTitle`  · xy=84,13 wh=164x32
  - TextField `txtDate`  · xy=86,46 wh=188x29
  - TextField `n25`  · xy=692,14 wh=156x29 · gear=Disp:collect[未收藏],Disp2:MailType · rel→txtTitle
  - Graph `clickBg`  · xy=308,58 wh=198x117 · grp=Coordinate · rel→n22
  - TextField `txtCoordinate`  · xy=295,44 wh=133x33 · grp=Coordinate
  - Group `Coordinate`  · xy=295,44 wh=211x131 · gear=Disp:coordinate[有]
  - TextField `txtFrom`  · data=text=8807----<autogen-end>---- · xy=290,45 wh=84x29 · grp=groupFrom · rel→txtDate
  - TextField `txtName`  · text=玩家名字23 · xy=376,45 wh=104x29 · grp=groupFrom · rel→txtFrom
  - TextField `txtOffice`  · data=text=8808----<autogen-end>---- · xy=506,45 wh=64x29 · grp=groupFrom · rel→txtName
  - TextField `txtOfficeName`  · data=text=12784----<autogen-end>---- · xy=571,45 wh=84x29 · grp=groupFrom · rel→txtOffice
  - Group `groupFrom`  · xy=290,45 wh=365x29 · gear=Disp:MailType[联盟,法令,联盟分组],Disp2:MailFrom
  - Button `BtnCollect`  · xy=753,36 wh=50x50 · grp=n42 · gear=Disp:state[未领取,已领取],Disp2:MailType  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=4,4 wh=40x40 · gear=Disp:button[up,over] · rel→BtnCollect
    - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→BtnCollect
  - Button `BtnDelete`  · xy=803,36 wh=50x50 · grp=n42 · gear=Disp:collect[未收藏],Disp2:MailType  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=5,5 wh=40x40 · gear=Disp:button[up,over] · rel→BtnDelete
    - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver]
  - Button `BtnFb`  · icon=hz0pqm7neet0ipkfso · xy=903,40 wh=44x44 · grp=n54  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
    - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=40x40 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→BtnFb
    - Graph `n5`  · xy=9,8 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
    - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=7,3 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
    - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
    - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
    - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
  - Button `BtnDc`  · icon=hz0pqm7neet0ipkfso · xy=853,40 wh=44x44 · grp=n54  · ctrl: `button`[up,down] `shareType`[游戏内,qq聊天,微信聊天,ios分享,下载,facebook,DC,Naver]
    - extGLoader `icon`  · icon=hz0pqm7neet0ipkfso · xy=0,0 wh=40x40 · gear=Disp:shareType[游戏内,qq聊天,微信聊天,ios分享,DC,Naver],Icon:shareType · rel→BtnDc
    - Graph `n5`  · xy=9,8 wh=21x22 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载] · rel→icon
    - extGLoader `shareTypeIcon`  · data=gearIcon=1,2,4,5-ui://hz0pqm7nn9sr1w9zoo8|ui://hz0pqm7nn9sr1… · icon=8q4pgk8hm63g1qgnzt7 · xy=7,3 wh=27x33 · gear=Disp:shareType[qq聊天,微信聊天,ios分享,下载],Icon:shareType · rel→icon
    - Image `n6`  · xy=0,0 wh=46x46 · gear=Disp:shareType[下载]
    - Image `n7`  · xy=0,0 wh=46x46 · gear=Disp:shareType[facebook]
    - Image `n8`  · xy=0,0 wh=46x46 · gear=Disp:shareType[DC]
  - Group `n54`  · xy=853,40 wh=94x44 · grp=n42 · gear=Disp:sea[是]
  - Group `n42`  · xy=753,36 wh=100x50 · rel→n22
  - List `ListText`  · xy=13,107 wh=850x424 · gear=Size:item · rel→n22
  - Image `n40`  · xy=4,97 wh=877x388 · gear=Disp:item[合并] · rel→n22
  - List `listMerge`  → item: `ui://2720q6fdg05w1p`  · xy=17,165 wh=850x281 · gear=Disp:item[合并] · rel→n22
  - Button `n8`  · data=title=2737----gearText=1,2,4-text_2737|text_2001|text_8704-t… · title=领取 · xy=700,494 wh=144x48 · gear=Disp:item[有,合并,仅有按钮],Look:state,Text:state · rel→n22  · ctrl: `Button`[up,down,disable] `style`[黄,灰]
    - Image `btn_yellow_00`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
    - Image `n7`  · xy=0,0 wh=144x48 · gear=Disp:style[黄],Disp2:Button · rel→n8
    - Image `n8`  · xy=0,0 wh=144x48 · gear=Disp:style[灰],Disp2:Button · rel→n8
    - Graph `effGet`  · xy=72,24 wh=1x1
    - TextField `title`  · text=领取 · xy=8,7 wh=128x34 · gear=Disp:Button[up,down,2,disable],Color:Button · rel→n8
    - Component `comRedPoint`  · xy=142,3 wh=0x0
  - TextField `n4`  · data=text=2734----<autogen-end>---- · xy=21,412 wh=113x36 · grp=Item · gear=Disp:item[有]
  - List `n6`  · xy=21,456 wh=720x106 · grp=Item · gear=Disp:item[有],Look:state
  - Image `n24`  · xy=21,447 wh=838x2 · grp=Item
  - Group `Item`  · xy=21,412 wh=838x150 · gear=Disp:item[有,合并] · rel→n22
  - extGLoader `iconType`  · data=gearIcon=1,2-ui://2720q6fdb5bta|ui://2720q6fdb5bt8----<autog… · icon=2720q6fdb5bta · xy=21,27 wh=38x38 · gear=Icon:MailType
  - Button `btn`  · title=前往兑换 · xy=168,481 wh=542x68 · gear=Disp:Button[披沙沥金] · rel→n22  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=542x68 · gear=Disp:Button[disable] · rel→btn
    - Image `btn_yellow_00`  · xy=0,0 wh=542x68 · gear=Disp:Button[up,down] · rel→btn
    - TextField `title`  · text=前往兑换 · xy=271,34 wh=512x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=529,12 wh=0x0 · rel→btn
  - Button `btnCheck`  · data=title=6050----<autogen-end>---- · title=前往查看 · xy=631,481 wh=238x68 · gear=Disp:Button[前往查看] · rel→n22  · ctrl: `Button`[up,down,disable]
    - Image `n9`  · xy=0,0 wh=238x68 · gear=Disp:Button[disable] · rel→btnCheck
    - Image `btn_yellow_00`  · xy=0,0 wh=238x68 · gear=Disp:Button[up,down] · rel→btnCheck
    - TextField `title`  · text=前往查看 · xy=119,34 wh=208x46 · gear=Disp:Button[up,down,disable],Color:Button · rel→btn_yellow_00
    - Graph `graphEff`  · xy=112,33 wh=0x0
    - Component `comRedPoint`  · xy=225,12 wh=0x0 · rel→btnCheck
  - Button `btnSetTop`  · data=title=6392----<autogen-end>---- · title=设为置顶 · xy=696,37 wh=50x50 · grp=n45 · gear=Disp:SetTop[未置顶]  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnSetTop
    - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnSetTop
  - Button `btnCancelTop`  · data=title=5609----<autogen-end>---- · title=取消置顶 · xy=696,37 wh=50x50 · grp=n45 · gear=Disp:SetTop[已置顶]  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnCancelTop
    - Image `n1`  · xy=4,4 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnCancelTop
  - Button `btnEdit`  · data=title=1113----<autogen-end>---- · title=编辑 · xy=750,37 wh=50x50 · grp=n45  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=24,24 wh=40x40 · gear=Disp:button[up,over] · rel→btnEdit
    - Image `n1`  · xy=24,24 wh=40x40 · gear=Disp:button[down,selectedOver] · rel→btnEdit
  - Button `BtnReturn`  · xy=804,37 wh=50x50 · grp=n45  · ctrl: `button`[up,down,over,selectedOver]
    - Image `n0`  · xy=4,4 wh=40x40 · rel→BtnReturn
  - Group `n45`  · xy=696,37 wh=158x50 · gear=Disp:SetTopAuth[有权限],Disp2:MailType
  - Button `n49`  · data=title=13460----<autogen-end>---- · title=点击跳转 · xy=240,199 wh=116x34 · grp=n51  · ctrl: `button`[up,down]
    - TextField `title`  · text=点击跳转 · xy=0,0 wh=91x34 · rel→n49
    - Graph `n3`  · xy=2,28 wh=112x2
    - Image `n0`  · xy=94,9 wh=19x16 · gear=Disp:button[up,2]
    - Image `n1`  · xy=94,9 wh=19x16 · gear=Disp:button[down,3]
  - TextField `n50`  · data=text=13459----<autogen-end>---- · xy=13,202 wh=224x29 · grp=n51
  - Group `n51`  · xy=13,199 wh=343x34 · gear=Disp:Button[更新维护] · rel→n22
- Image `n34`  · xy=30,589 wh=310x40 · grp=tip
- TextField `n27`  · data=text=6105----<autogen-end>---- · xy=40,594 wh=64x29 · grp=tip
- TextField `n28`  · xy=105,594 wh=51x29 · grp=tip · rel→n27
- Button `n31`  · xy=281,582 wh=56x56 · grp=tip  · ctrl: `button`[up,down]
  - Image `btn_tishi`  · xy=28,28 wh=50x50 · gear=Color:button · rel→n31
- Image `n32`  · xy=27,585 wh=302x1 · grp=tip
- Group `tip`  · xy=27,582 wh=313x56 · gear=Disp:Empty[有邮件] · rel→,comMailList
- Button `n8`  · data=title=6102----<autogen-end>---- · title=一键读取 · xy=33,638 wh=140x44 · gear=Disp:Empty[有邮件],Disp2:MailSort · rel→,comMailList  · ctrl: `Button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=140x44 · rel→n8
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=一键读取 · xy=26,4 wh=104x35 · rel→n8
  - Image `n2`  · xy=10,11 wh=22x22 · rel→n8
- Button `n21`  · data=title=8138----<autogen-end>---- · title=全部删除 · xy=200,638 wh=140x44 · gear=Disp:Empty[有邮件],Disp2:MailSort · rel→,comMailList  · ctrl: `button`[up,down,disable]
  - Image `n0`  · xy=0,0 wh=140x44 · rel→n21
  - TextField `title`  · data=text=1321----<autogen-end>---- · text=全部删除 · xy=26,4 wh=108x35 · rel→n21
  - Image `n2`  · xy=12,11 wh=20x20 · rel→n21
- Graph `effSun`  · data=uiEffect=3091 · xy=0,0 wh=0x0
- Button `btnWrite`  · xy=1128,6 wh=120x36 · gear=Disp:WriteMail[显示],Disp2:MailSort · rel→,n22  · ctrl: `button`[up,down,over,selectedOver]
  - Image `n3`  · xy=0,0 wh=120x36
  - TextField `n4`  · data=text=8726----<autogen-end>---- · xy=77,18 wh=48x32
  - Image `n5`  · xy=32,19 wh=27x17
- Button `btnTrans`  · xy=988,6 wh=120x36 · gear=Disp:Trans[显示] · rel→n22,  · ctrl: `state`[未翻译,已翻译]
  - Image `n419`  · xy=0,0 wh=120x36
  - Image `n417`  · xy=31,20 wh=22x18 · gear=Disp:state[未翻译] · rel→btnTrans
  - Image `n418`  · xy=31,20 wh=22x18 · gear=Disp:state[已翻译]
  - TextField `n420`  · text=翻译 · xy=77,18 wh=0x26

---

## vi/ButtonCommon_Special_duqu  `otx22f`

ctrl: `Button`[up,down,disable]
- Image `n0`  · xy=0,0 wh=80x38 · rel→
- TextField `title`  · data=text=1321----<autogen-end>---- · xy=31,4 wh=44x29 · rel→
- Image `n2`  · xy=10,8 wh=22x22 · rel→

---

## vi/ComText  `fzjk2g`

- RichTextField `n0`  · data=text=11491----<autogen-end>---- · xy=0,0 wh=850x34

---

## vi/Comtrans  `njo02h`

ctrl: `state`[未翻译,已翻译]
- Image `n419`  · xy=0,0 wh=120x36
- Image `n417`  · xy=32,21 wh=22x18 · gear=Disp:state[未翻译] · rel→
- Image `n418`  · xy=32,21 wh=22x18 · gear=Disp:state[已翻译]
- TextField `n420`  · text=翻译 · xy=77,18 wh=0x26

---

